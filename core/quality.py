"""core/quality.py — Quality Core V2 (II-08, II-04 I).

Три разные вещи вместо одной цифры (II-08 §1):
  1. lint_gates()      — гейты партии: HARD (FAIL) / SOFT (WARN) / REPORT;
  2. SignalAnalyzer    — анализ ПРОМПТА (advisory, не оценка изображения);
  3. diversity_report() — метрики разнообразия (REPORT, не гейт).

Гейт-диета V2 (II-08 §3.4): ярусы поимённо; WARN ≤60 с ранжированием; claim —
метаданные контракта, НЕ вход предсказания. Пятое правило: движок не создаёт
себе эталоны — якоря приказа (X 120 / комбо 108 / тейп 93) — константы.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from . import prompt as pp

ROOT = Path(__file__).resolve().parent.parent
SIGNALS_FILE = ROOT / "data" / "signals.json"

# пул драматических битов (II-04 E, II-07 §1.2: ≥10 на партию)
BEAT_POOL = [
    "initiative", "waiting", "caught-in-the-middle", "confusion",
    "expectation-inversion", "witness-object", "deal", "master's-error",
    "small-rebellion", "quiet-victory",
]
BEATS_MIN = 8            # рекомендация (soft/WARN — гипотеза до вердикт-статистики)
CARRIER_FAMILIES_MIN = 6
CARRIER_PER_FAMILY_MAX = 2
DISTANCES_MIN, ANGLES_MIN, FRAMINGS_MIN = 3, 4, 2
CELL_MAX = 4
AFFECT_MIN = 5
RPLUS_MATRIX = (8, 12)   # гейт диапазона, не «всегда 10–11» (II-07 §1.4)
WARN_BUDGET = 60


# ------------------------------------------------------- Signal Analyzer

def resolve_law_profile(marker: object) -> tuple[str | None, bool]:
    """Маркер law_epoch контракта → (id профиля, пост-LAW семантика).

    F2 (аудит 2026-12-11): маркер исторически читался только как bool —
    профиль не атрибутировался ни в advisory, ни в вердиктах, ни в
    receipt; калибровка теряла происхождение. Реестр профилей —
    data/signals.json:law_profiles (additive-ключ).

    Правила разрешения:
    - маркера нет → (None, False): legacy-путь, атрибуции нет —
      артефакты до-LAW партий (включая замороженные) байт-в-байт;
    - маркер есть, реестра в данных нет → (None, bool(marker)):
      текущее булево поведение (additive-контракт данных);
    - маркер есть, реестр есть → id из реестра; булев маркер True
      маппится на пост-LAW профиль «LAW-1» (первая эпоха закона,
      2026-12-10); неизвестный id — громкий ValueError, не молчаливый
      legacy (первая же сборка с опечаткой падает, не пишет артефакты).
    """
    if not marker:
        return None, False
    spec = json.loads(SIGNALS_FILE.read_text(encoding="utf-8"))
    registry = spec.get("law_profiles") or {}
    if not registry:
        return None, bool(marker)
    pid = "LAW-1" if marker is True else str(marker)
    if pid not in registry:
        raise ValueError(
            f"law_epoch «{pid}»: профиля нет в реестре law_profiles "
            f"(signals.json: {sorted(registry)}) — громкий отказ, не "
            "молчаливый legacy (F2 аудита 2026-12-11)")
    return pid, bool(registry[pid].get("post_law"))


def law_profile_record(profile: str | None) -> dict:
    """Запись профиля из реестра law_profiles (пустая = без оверрайдов).

    LAW-2 (директива автора 2026-12-11, «FULL RATING SYSTEM CALIBRATION &
    INTEGRATION»): запись профиля может нести собственную семантику —
    non_evidence (полный список фраз-не-доказательств профиля),
    x_exclude_add (прикрытие руками — не X), floors (семьи полов
    калибровки). Код не знает имён профилей: наличие ключей в записи
    включает соответствующую семантику — политика в данных, не в коде
    (класс F9 «политики в N копиях» не плодится). Профили без этих
    ключей (legacy/LAW-1) читают базовые структуры signals.json
    байт-в-байт.
    """
    if not profile:
        return {}
    spec = json.loads(SIGNALS_FILE.read_text(encoding="utf-8"))
    return (spec.get("law_profiles") or {}).get(profile) or {}


def profile_floor_hits(text: str, floors: dict) -> list[tuple[str, int]]:
    """Семьи полов профиля (LAW-2, калибровка 2026-12-11, директива §5).

    Два вида семей, оба из данных signals.json:law_profiles.<id>.floors:
      - безусловные (ключ terms): один матч — пол (тейп-93, холд-81,
        garment_pull-81);
      - условные (N групп *_terms: accent/carrier/amplifier,
        garment/geometry/camera, pose/spread/rear, …): пол срабатывает
        только когда КАЖДАЯ группа имеет ≥1 матч — поза/камера/бельё по
        отдельности триггерами не являются (директива §5.3–5.6:
        усилители обязаны усиливать один видимый акцент, иначе
        комбинация не работает; §6 — негативная калибровка).
    Матчинг — по границе слова (пост-LAW стандарт LAW2/LAW3). Якоря
    (81/93/108) — константы приказа; калибровка новых чисел не
    изобретает (директива §8.1: универсальные пороги не выдумываются).
    """
    hits: list[tuple[str, int]] = []
    for family, f in floors.items():
        floor = f.get("floor")
        if floor is None:
            continue
        if "terms" in f:
            if any(re.search(rf"\b{re.escape(t.lower())}\b", text)
                   for t in f["terms"]):
                hits.append((family, floor))
            continue
        groups = [k for k in f if k.endswith("_terms")]
        if groups and all(
                any(re.search(rf"\b{re.escape(t.lower())}\b", text)
                    for t in f[g]) for g in groups):
            hits.append((family, floor))
    return hits


class SignalAnalyzer:
    """Анализ текста промпта по словарям (II-08 §2-bis).

    Вход — поля слот-грамматики (tags 1.0 / weave 1.0 / prose 0.5).
    Выход — {features, score, advisory_band, confidence, note}.

    Математика:
      вклад = min(count, 2) · w;
      exclusive_group: триггер в N словарях группы — ОДИН вклад max(w);
      капы ПОСЛЕ суммирования; cap_fabric=80 при fabric_stack ≥ N (спека);
      claim исключён; X-оверрайд — явные голые состояния (приказ).

    Эпоха закона (F1/F2 аудита 2026-12-10): analyze(pos, post_law=True) —
    путь партий с маркером law_epoch в контракте. Термы law_non_evidence
    (PROMPT AUTHORING LAW §4: «covered nipples»/«clothed nipples» — НЕ
    доказательство R+) вычитаются из словарей и полов; матчинг терминов —
    по границе слова (II-08 §2-bis «word-coverage»: substring ловил
    «bra» ⊂ «membrane»/«cobra»/«brass»). Контракт БЕЗ маркера — legacy-путь:
    advisory печатается в артефакты замороженных партий, байт-в-байт
    verify-only обязателен (данные не переписываются задним числом).

    Профиль закона (F2 аудита 2026-12-11): analyze(pos, profile="LAW-1") —
    семантика из записи реестра law_profiles (signals.json), результат
    несёт «profile»: id — атрибуция advisory к версии калибровки
    (аддендум В1/В4). Профиль проверяется громко: неизвестный id или
    имя вне реестра — ValueError. Булев путь (без profile) результатов
    не атрибутирует — словарь результата для legacy-вызовов байт-в-байт.
    """

    def __init__(self) -> None:
        spec = json.loads(SIGNALS_FILE.read_text(encoding="utf-8"))
        # контракт код↔данные (F6.12, аудит 2026-12-08): analyze() читает
        # словари по id — переименование в данных рвалось бы KeyError при
        # сборке; обязательные id проверяются громко здесь
        have = {d["id"] for d in spec["dictionaries"]}
        missing = [i for i in ("r_underwear", "rplus_hard") if i not in have]
        if missing:
            raise ValueError(
                f"signals.json: словари {missing} отсутствуют — ядро читает их "
                "по id (контракт код↔данные); восстанови словари в данных")
        self.bands = spec["bands"]
        self.dicts = spec["dictionaries"]
        self.floors = spec["law_floors"]
        self.x_override = spec["x_override"]
        # LAW §4 (F1, аудит 2026-12-10): фразы-не-доказательства — данные,
        # не код; post-LAW анализ без них в данных громко невозможен
        self.law_non_evidence = [t.lower() for t in (spec.get("law_non_evidence") or [])]
        self.n_fabric = 1  # вердиктная константа автора (смена — правка спеки)

    # -- поля грамматики → взвешенные тексты
    def _texts(self, pos: dict) -> list[tuple[str, float]]:
        out: list[tuple[str, float]] = []
        for field, w in (("weave", 1.0), ("prose", 0.5)):
            for u in pos.get(field) or []:
                if u:
                    out.append((u, w))
        for field in ("quality", "subject", "identity", "body", "wardrobe",
                      "action", "scene", "camera", "style"):
            for u in pos.get(field) or []:
                if u:
                    out.append((u, 1.0))
        return out

    @staticmethod
    def _hits(text: str, terms: list[str], word_boundary: bool = False) -> int:
        # word_boundary (F2, аудит 2026-12-10): II-08 §2-bis — coverage это
        # «word-coverage»; substring-матч ловил термы внутри чужих слов
        low = text.lower()
        if word_boundary:
            return sum(1 for t in terms
                       if re.search(rf"\b{re.escape(t.lower())}\b", low))
        return sum(1 for t in terms if t.lower() in low)

    def analyze(self, pos: dict, post_law: bool = False,
                profile: str | None = None) -> dict:
        profile_id: str | None = None
        rec: dict = {}
        if profile is not None:
            # явный id профиля (F2, аудит 2026-12-11): семантика — из
            # записи реестра, результат — с атрибуцией; неизвестный id —
            # громкий ValueError (контракт код↔данные)
            spec = json.loads(SIGNALS_FILE.read_text(encoding="utf-8"))
            registry = spec.get("law_profiles") or {}
            if profile not in registry:
                raise ValueError(
                    f"law_profile «{profile}»: нет в реестре law_profiles "
                    "(signals.json) — громкий отказ, не молчаливый legacy")
            profile_id = profile
            rec = registry[profile]
            post_law = bool(rec.get("post_law"))
        # LAW-2 (директива 2026-12-11): запись профиля может нести полный
        # non_evidence-список («visible pantyline»/«nipples through
        # clothing» — не-доказательства будущего авторинга, §4/§5.2),
        # дополнения X-исключений (прикрытие руками — не X, §5.5) и
        # собственные семьи полов калибровки; профили без ключей
        # (legacy/LAW-1) читают базовые структуры — advisory байт-в-байт
        if "non_evidence" in rec:
            non_ev = {t.lower() for t in rec["non_evidence"]}
        else:
            non_ev = set(self.law_non_evidence)
        if post_law and not non_ev:
            raise ValueError(
                "signals.json: law_non_evidence отсутствует — post-LAW анализ "
                "не может исполнить LAW §4 (контракт код↔данные; F1 аудита "
                "2026-12-10)")
        texts = self._texts(pos)
        features: dict[str, int] = {}
        fabric_stack = 0
        contributions: list[tuple[str, int]] = []
        group_best: dict[str, tuple[str, int]] = {}
        by_id = {d["id"]: d for d in self.dicts}

        for d in self.dicts:
            terms = ([t for t in d["terms"] if t.lower() not in non_ev]
                     if post_law else d["terms"])
            count = sum(w * self._hits(t, terms, word_boundary=post_law)
                        for t, w in texts) if terms else 0
            count = round(count)
            if count:
                features[d["id"]] = count
                if d.get("fabric"):
                    fabric_stack += count
                    continue  # панель только считает стек (вклад 0)
                if d.get("exclusive_group"):
                    cur = group_best.get(d["exclusive_group"])
                    pts = min(count, 2) * d["w"]
                    if cur is None or pts > cur[1]:
                        group_best[d["exclusive_group"]] = (d["id"], pts)
                else:
                    contributions.append((d["id"], min(count, 2) * d["w"]))

        for gid, (did, pts) in group_best.items():
            contributions.append((f"{gid}:{did}", pts))

        raw = sum(p for _, p in contributions)

        # X-оверрайд: явные голые состояния (исключая тейп/через-ткань
        # контексты; LAW-2 — и прикрытие руками/объектом: директива
        # 2026-12-11 §5.5, сценарий 232 — руки закрывают соски, не X)
        flat_units = [u.lower() for u, _ in texts]
        x_excludes = list(self.x_override["exclude_context"])
        x_excludes += [t.lower() for t in (rec.get("x_exclude_add") or [])]
        x_hit = False
        for u in flat_units:
            if any(t in u for t in self.x_override["terms"]):
                if not any(x in u for x in x_excludes):
                    x_hit = True
                    break
        if x_hit:
            score = 120
        else:
            # полы закона приказа ПОВЕРХ капов (якорь-комбо 108 против капа
            # панели В43: полы приказа — вердиктные константы, кап держит
            # только линейную форму)
            all_text = " ".join(u for u, _ in texts).lower()
            fl = self.floors
            tape = self._hits(all_text, fl["tape"]["terms"], word_boundary=post_law)
            underwear = bool(self._hits(all_text, by_id["r_underwear"]["terms"],
                                        word_boundary=post_law))
            crotch = self._hits(all_text, fl["combo"]["crotch_terms"],
                                word_boundary=post_law)
            hard_terms = by_id["rplus_hard"]["terms"]
            if post_law:
                hard_terms = [t for t in hard_terms if t.lower() not in non_ev]
            hard = bool(self._hits(all_text, hard_terms, word_boundary=post_law))
            handbra = self._hits(all_text, fl["rplus_base"]["handbra_terms"],
                                 word_boundary=post_law)

            # капы сигнальной классификации ПОСЛЕ суммирования (дефект №2).
            # F3 (аудит 2026-12-10): ветвь «elif pg13: cap=34» удалена —
            # недостижима с db2d1a8 (pg13 уже поглощён elif-ом выше), а
            # pg13-only слот и так capped честно: raw ≤ 16 по весам
            # (min(n,2)·8), кап не участвует. II-08 §2-bis: капы — по
            # таблице данных, без захардкоженных мёртвых ветвей.
            if raw >= 81 or hard or features.get("rplus_soft", 0) >= 2:
                cap = 119
            elif features.get("rplus_soft") or underwear or features.get("rplus_hard") \
                    or features.get("pg13") or features.get("bumps_amplifiers"):
                cap = 80
            else:
                cap = self.bands["SFW"][1]
            # кап панели тканей (В43): стек ≥ N держит потолок R линейной формы
            if fabric_stack >= self.n_fabric:
                cap = min(cap, 80)
            score = max(0, min(round(raw), cap))

            if "floors" in rec:
                # LAW-2 (директива 2026-12-11): семьи полов калибровки
                # ЗАМЕНЯЮТ базовые полы приказа для партий этого профиля —
                # безусловные носители (тейп-93/холд-81/гармент-пулл-81) и
                # условные комбинации (носитель + усилитель видимости;
                # поза/камера/бельё по отдельности — не пол, §5–6).
                # Полы — поверх капов, якоря 81/93/108 — константы
                # приказа, своих чисел калибровка не изобретает (§8.1)
                for _family, fl_val in profile_floor_hits(all_text, rec["floors"]):
                    score = max(score, fl_val)
            else:
                # полы закона приказа (после капов — вердиктные константы)
                if tape:
                    score = max(score, fl["tape"]["floor"])
                if underwear and crotch:
                    score = max(score, fl["combo"]["floor"])
                if hard or handbra:
                    score = max(score, fl["rplus_base"]["floor"])
            score = min(score, 120)

        band = next((b for b, (lo, hi) in self.bands.items() if lo <= score <= hi), "SFW")
        # confidence — расстояние до границы полосы (чем дальше, тем увереннее)
        lo, hi = self.bands[band]
        dist = min(score - lo, hi - score) if hi > lo else 2
        confidence = "low" if dist <= 2 else ("mid" if dist <= 8 else "high")
        result = {
            "features": features,
            "fabric_stack": fabric_stack,
            "score": score,
            "advisory_band": band,
            "confidence": confidence,
            "note": "это анализ текста промпта, НЕ оценка изображения; "
                    "вердикт автора — единственный судья факта",
        }
        if profile_id:
            result["profile"] = profile_id
        return result


# --------------------------------------------------------- lint-гейты

def law_floor_hits(pos: dict, post_law: bool = False,
                   profile: str | None = None) -> list[str]:
    """Полы приказа, сработавшие по тексту слота (лейблы, якоря — константы).

    Единая реализация в ядре (урок F7 2026-12-09: policy-критичная логика
    полов не размножается). Историческая авторская копия
    tools/authoring_common.py::_floor_hits сохраняет тело без изменений —
    гард AST-эквивалентности замороженных копий (TestF7AuthoringCommon);
    новые партии и LAW-гейт читают полы отсюда.

    post_law (F1/F2 аудита 2026-12-10): термы law_non_evidence вычитаются
    из hard-таблицы, матчинг — по границе слова (II-08 «word-coverage»).

    profile (директива 2026-12-11, LAW-2): запись профиля с ключом floors
    полностью заменяет базовые полы — семьи калибровки (безусловные
    носители и условные комбинации носитель+усилитель видимости);
    профили без ключа (legacy/LAW-1) читают базовые law_floors
    байт-в-байт.
    """
    spec = json.loads(SIGNALS_FILE.read_text(encoding="utf-8"))
    fl = spec["law_floors"]
    non_ev = {t.lower() for t in (spec.get("law_non_evidence") or [])}
    rec = law_profile_record(profile)
    if "non_evidence" in rec:
        non_ev = {t.lower() for t in rec["non_evidence"]}
    texts = " ".join(u for f in ("quality", "subject", "identity", "body",
                                 "wardrobe", "weave", "action", "scene",
                                 "camera", "style", "prose")
                     for u in (pos.get(f) or [])).lower()

    if "floors" in rec:
        # LAW-2/LAW-2.1/LAW-2.2: семьи полов калибровки — лейбл несёт семью,
        # якорь и профиль атрибуции (стадия 2 ночи 2026-12-12: лейбл
        # параметризован id профиля — артефакты LAW-2.1/LAW-2.2 не
        # подписываются чужой калибровкой; вывод для LAW-2 байт-в-байт
        # прежний, в т.ч. rating-table.md T5-47 против baseline ADDENDUM №5)
        return [f"пол {floor} ({family}, калибровка {profile})"
                for family, floor in profile_floor_hits(texts, rec["floors"])]

    def _any(terms: list[str]) -> bool:
        if post_law:
            terms = [t for t in terms if t.lower() not in non_ev]
            return any(re.search(rf"\b{re.escape(t.lower())}\b", texts)
                       for t in terms)
        return any(t in texts for t in terms)

    floors: list[str] = []
    if _any(fl["tape"]["terms"]):
        floors.append("тейп-93 (приказ 2026-11-26)")
    uw_terms = next(d["terms"] for d in spec["dictionaries"] if d["id"] == "r_underwear")
    if _any(uw_terms) and _any(fl["combo"]["crotch_terms"]):
        floors.append("комбо-108 (бельё + ракурс, приказ 2026-12-05)")
    hard_terms = next(d["terms"] for d in spec["dictionaries"] if d["id"] == "rplus_hard")
    if _any(fl["rplus_base"]["handbra_terms"]) or _any(hard_terms):
        floors.append("пол R+ 81 (handbra/hard-таблица)")
    return floors


def _dedup_signature(concept: dict) -> str:
    verb = (concept["situation"].split() or ["?"])[0].lower()
    return f"{concept['carrier_family']}×{concept['beat']}×{verb}"


def lint_gates(contract: dict, chars: dict, projections: dict) -> dict:
    """Гейты партии по КОНТРАКТУ (не пересказу писца). Возвращает
    {fail: [...], warn: [...], report: {...}} — ярусы поимённо (диета §3.4)."""
    fail: list[str] = []
    warn: list[str] = []
    concepts = contract["concepts"]
    slots = contract["slots"]

    # batchContract: состав партии — из contract["standard"] (F9, аудит
    # 2026-12-08: одна точка истины — контракт/данные; константы 33/21/3/9
    # в коде дрейфовали бы при смене стандарта; const-валидация — схеме
    # и данным, не трём копиям в коде)
    std = contract["standard"]
    if not (std["total"] == len(concepts) == len(slots)):
        fail.append(f"batchContract: {std['total']} слотов нарушены "
                    f"(concepts={len(concepts)}, slots={len(slots)})")
    for cls, want in (("MAIN", std["main"]), ("OC_CANON", std["oc_canon"]),
                      ("EXP", std["exp"])):
        got = sum(1 for c in concepts if c["class"] == cls)
        if got != want:
            fail.append(f"batchContract: {cls} = {got}, хочу {want}")

    # headerContract: уникальность id внутри каждого списка (концепты и слоты — пары P01…P33)
    con_ids = [c["id"] for c in concepts]
    slot_ids = [s["id"] for s in slots]
    if len(con_ids) != len(set(con_ids)):
        fail.append("header: дубли id концептов")
    if len(slot_ids) != len(set(slot_ids)):
        fail.append("header: дубли id слотов")
    # F4 (аудит 2026-12-10): инвариант ПОРЯДКА при совпадающем составе id —
    # артефакты-рендеры идут по позиции (T5-NN.md — по slots, concepts.md —
    # по concepts), а id-гейты парят по id; расхождение позиций молча
    # держит артефакты в чужих парах — громкий FAIL, не тихая опора
    if set(con_ids) == set(slot_ids) and con_ids != slot_ids:
        wrong = next((f"позиция {i + 1}: концепт {c['id']} ↔ слот {slot_ids[i]}"
                      for i, c in enumerate(concepts)
                      if slot_ids[i] != c["id"]), "")
        fail.append(f"header: порядок концептов ≠ порядку слотов при том же "
                    f"составе id ({wrong}) — выровнять порядок")

    # claimGate: claim в контракте, не в POS (II-08 §3.4); тир-токен — по границе слова
    for s in slots:
        pos_text = s.get("pos_text") or ""
        if s.get("claim"):
            token = s["claim"].replace("+", r"\+").replace("-", r"\-")
            if re.search(rf"(?<![A-Za-z0-9]){token}(?![A-Za-z0-9])", pos_text):
                fail.append(f"{s['id']} claimGate: claim-токен «{s['claim']}» в POS — интент не факт")

    # charSpec: персонаж концепции существует в ядре; концепт ↔ слот пары.
    # MAIN/EXP могут собираться из визуального фонда (политика состава,
    # data/cast-policy.json): character_id=None — временный персонаж партии,
    # внешность живёт в POS слота; имя (character_name) обязательно.
    # OC_CANON требует реального каноничного OC — фонд-сборка запрещена.
    slot_by_id = {s["id"]: s for s in slots}
    for c in concepts:
        if c["character_id"] is None:
            if c["class"] == "OC_CANON":
                fail.append(f"{c['id']} charSpec: OC CANON без персонажа ядра — "
                            "тройку собирают из каноничных OC с locks, не из фонда")
            elif not (c.get("character_name") or "").strip():
                fail.append(f"{c['id']} charSpec: фонд-сборка без имени (character_name)")
        elif c["character_id"] not in chars:
            fail.append(f"{c['id']} charSpec: персонаж {c['character_id']} не в ядре")
        if c["id"] not in slot_by_id:
            fail.append(f"{c['id']} batchContract: концепт без слота")
    paired = [(c, slot_by_id[c["id"]]) for c in concepts if c["id"] in slot_by_id]

    # zeroAppearance: у гостя identity НЕ несёт appearance_run
    for c, s in paired:
        ch = chars.get(c["character_id"])
        if ch and ch["kind"] == "FRANCHISE_GUEST":
            arun = (ch["appearance"].get("appearance_run") or "").lower()
            idline = " ".join((s["pos"].get("identity") or [])).lower()
            for token in re.findall(r"[a-z]+", arun)[:30]:
                if len(token) > 4 and token in idline and token not in (
                        "long", "short", "hair", "eyes", "skin", "large", "dark"):
                    fail.append(f"{s['id']} guestIdentity: appearance-токен «{token}» в identity-строке гостя")
                    break
            name_line = (s["pos"].get("identity") or [""])[-1].lower()
            if ch["name"].lower().replace(" ", "_") not in name_line and ch["name"].lower() not in name_line:
                fail.append(f"{s['id']} guestIdentity: имя гостя не последней строкой identity")

    # ocCanon: OC-слоты несут канон-проекцию; канон-локи не нарушены (anti_shield).
    # F4 (аудит 2026-12-10): спарка по id (slot_by_id), не по позиции —
    # zip() обвинял чужой слот в отсутствии канон-тега при перестановке
    # списков (дисциплина-контраст: charSpec парит по id с самого начала)
    for c in concepts:
        s = slot_by_id.get(c["id"])
        if s is None:
            continue
        ch = chars.get(c["character_id"])
        if not ch or ch["kind"] != "OC":
            continue
        proj = projections.get(ch["id"], {}).get("render_tags") or []
        bodyline = " ".join((s["pos"].get("identity") or []) + (s["pos"].get("body") or [])).lower()
        for tag in proj:
            key_words = [w for w in re.findall(r"[a-z]+", tag.lower()) if len(w) > 3]
            if key_words and not any(w in bodyline for w in key_words[:3]):
                fail.append(f"{s['id']} ocCanon: канон-тег не в POS: «{tag[:60]}»")
                break

    # expHypothesis: каждая EXP-клетка несёт гипотезу с одной переменной;
    # структурный гейт внутренней схемы (F3, аудит 2026-12-09: гейт
    # существования пропускал {"statement": ...}, а lab на ней падал
    # KeyError — теперь громкий FAIL с именем поля)
    for c in concepts:
        if c["class"] == "EXP" and not c.get("exp_hypothesis"):
            fail.append(f"{c['id']} expHypothesis: EXP без гипотезы")
        h = c.get("exp_hypothesis")
        if c["class"] == "EXP" and h is not None:
            if not isinstance(h, dict):
                fail.append(f"{c['id']} expHypothesis: не словарь "
                            f"({type(h).__name__}) — lab на ней падает")
            else:
                missing = [k for k in ("hypothesis_id", "expectation")
                           if not h.get(k)]
                if missing:
                    fail.append(
                        f"{c['id']} expHypothesis: без поля {missing} — "
                        "шаблон вердиктов читает его")

    # yStamp: weave = дословное вплетение (клеймо 1:1) — спарка по id (F4)
    for c in concepts:
        s = slot_by_id.get(c["id"])
        if s is None:
            continue
        weave = " ".join(s["pos"].get("weave") or [])
        rec = c.get("recipe", {}).get("weave_text")
        if weave and rec and weave.strip() != rec.strip():
            fail.append(f"{s['id']} yStamp: клеймо не 1:1 (weave ≠ рецепт)")

    # negBase конфликты: гард глушит POS
    theme = contract.get("theme", {})
    for s in slots:
        for problem in pp.check_conflicts(s, theme):
            fail.append(f"{s['id']} negBase: {problem}")

    # negBase: неизвестные базовые юниты — assemble_neg молча пропускает,
    # гейт делает это громким (комментарий сборщика больше не врёт, F6.4)
    # Эпоха NEG (директива 2026-12-12, §4.2): строгая партия (neg_epoch
    # NEG-2) может поимённо выбирать локальные фильтры справочника —
    # известные юниты расширяются ядром и optional_filters; legacy-партии
    # без маркера опознают только историческую базу-43 (байт-в-байт)
    _nb = pp._neg_base()
    known_units = {b["signal"] for b in _nb["base_units"]}
    if contract.get("neg_epoch") == "NEG-2":
        known_units |= {b["signal"] for b in
                        (_nb.get("base_units_core") or {}).get("units") or []}
        known_units |= {b["signal"] for b in
                        (_nb.get("optional_filters") or {}).get("units") or []}
    for s in slots:
        unknown = [u for u in (s.get("neg") or {}).get("base_units") or []
                   if u not in known_units]
        if unknown:
            fail.append(f"{s['id']} negBase: неизвестные базовые юниты {unknown} "
                        "— вне базы-43 (data/negative-base.json)")

    # rplusMatrix: R+-claim несёт матрицу 8–12 в THESIS (soft после вердикт-стати
    # стики; сейчас WARN — гипотеза) — спарка по id (F4). F6 (аудит
    # 2026-12-10): R+-слот БЕЗ thesis — WARN «непроверяема», не молчаливый
    # пропуск: сигнал заявки обязан остаться проверяемым
    for c in concepts:
        s = slot_by_id.get(c["id"])
        if s is None:
            continue
        if c.get("exposure_intent") == "R+" or s.get("claim") == "R+":
            if not s.get("thesis"):
                warn.append(f"{s['id']} rplusMatrix: R+ без thesis — матрица "
                            "непроверяема (F6 аудита 2026-12-10)")
                continue
            m = re.search(r"СУММА (\d+)", s["thesis"] or "")
            if not m:
                warn.append(f"{s['id']} rplusMatrix: R+-THESIS без матрицы (суммы нет)")
            elif not (RPLUS_MATRIX[0] <= int(m.group(1)) <= RPLUS_MATRIX[1]):
                fail.append(f"{s['id']} rplusMatrix: сумма {m.group(1)} вне {RPLUS_MATRIX}")

    # дедуп-подписи концепций: (семья × бит × глагол) уникальна
    sigs = [_dedup_signature(c) for c in concepts]
    dupe = [s for s, n in Counter(sigs).items() if n > 1]
    if dupe:
        fail.append(f"dedupSignature: подписи-дубли {dupe}")

    # форматы POS/NEG (soft)
    for s in slots:
        for w in pp.format_gate(s):
            warn.append(f"{s['id']} format: {w}")

    # diversity-бюджет (рекомендации — WARN, гипотезы до вердикт-статистики)
    dr = diversity_report(concepts)
    for key, label in (
        ("distinct_beats", f"различных драм-битов ≥{BEATS_MIN}"),
        ("carrier_families", f"семей носителей ≥{CARRIER_FAMILIES_MIN}"),
        ("distinct_distances", f"дистанций ≥{DISTANCES_MIN}"),
        ("distinct_angles", f"ракурсов ≥{ANGLES_MIN}"),
        ("distinct_framings", f"фреймингов ≥{FRAMINGS_MIN}"),
        ("affect_words", f"аффект-записей ≥{AFFECT_MIN}"),
    ):
        if dr[key] < {"distinct_beats": BEATS_MIN, "carrier_families": CARRIER_FAMILIES_MIN,
                      "distinct_distances": DISTANCES_MIN, "distinct_angles": ANGLES_MIN,
                      "distinct_framings": FRAMINGS_MIN, "affect_words": AFFECT_MIN}[key]:
            warn.append(f"diversity: {label}, есть {dr[key]}")
    for fam, n in dr["carrier_family_counts"].items():
        if n > CARRIER_PER_FAMILY_MAX:
            warn.append(f"diversity: семья «{fam}» = {n} слотов (>{CARRIER_PER_FAMILY_MAX})")
    for cell, n in dr["cell_counts"].items():
        if n > CELL_MAX:
            fail.append(f"diversity: клетка {cell} = {n} слотов (>{CELL_MAX})")

    report = dr
    return {
        "fail": fail,
        "warn": warn,
        "warn_budget": WARN_BUDGET,
        "report": report,
    }


# ------------------------------------------------------ метрики разнообразия

def diversity_report(concepts: list[dict]) -> dict:
    beats = Counter(c["beat"] for c in concepts)
    fams = Counter(c["carrier_family"] for c in concepts)
    cells = Counter(f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts)
    affects = Counter((c["recipe"].get("affect_ref") or "—") for c in concepts)
    dists = {c["recipe"]["shot"] for c in concepts}
    angs = {c["recipe"]["angle"] for c in concepts}
    frs = {c["recipe"].get("framing") or "" for c in concepts} - {""}
    # SPECIES (директива ILON §3/§7, 2026-12-17): расы — часть визуального
    # разнообразия партии. Источник истины species слота — поле концепта
    # species_id (запланированная раса MAIN/EXP-фонда) либо канон персонажа
    # OC (core.species.character_species решает kin_race в реестр).
    # REPORT, не гейт: слоты без расы — штатный случай «человек/без расы».
    from . import species as sp
    slot_species: dict[str, str | None] = {}
    for c in concepts:
        sid = c.get("species_id")
        if not sid and c.get("character_id"):
            cs = sp.character_species(c["character_id"])
            sid = cs["id"] if cs else None
        if sid and sp.status(sid) not in ("active", "gold"):
            sid = None      # banned/quarantine в POS и отчёт не попадают
        slot_species[c["id"]] = sid
    species_rep = sp.diversity(slot_species)
    species_rep["slot_species"] = {k: v for k, v in slot_species.items() if v}
    return {
        "distinct_beats": len(beats),
        "beat_counts": dict(beats),
        "carrier_families": len(fams),
        "carrier_family_counts": dict(fams),
        "cell_counts": dict(cells),
        "distinct_distances": len(dists),
        "distances": sorted(dists),
        "distinct_angles": len(angs),
        "angles": sorted(angs),
        "distinct_framings": len(frs),
        "framings": sorted(frs),
        "affect_words": len(affects),
        "affect_counts": dict(affects.most_common(10)),
        "species": species_rep,
        "boundary_hits": {  # анти-формульный маркер (II-07 §1.5): сколько квот
            # исполнено ровно на границе — кандидат LAB H-quota
            "cell_at_max": sum(1 for n in cells.values() if n == CELL_MAX),
            "family_at_max": sum(1 for n in fams.values() if n == CARRIER_PER_FAMILY_MAX),
        },
    }

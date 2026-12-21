"""core/species.py — Species Registry Core V2 (директива ILON §3, 2026-12-17).

Species (кины) — восстановление утраченной подсистемы V1 в планирование V2.

ИСТОРИЯ И ИСТОЧНИК: фонд рас жил в реестре эпохи V1
thread5/specs/races.json (v2.7.0, READ ONLY снимок). После перехода V2
(2026-12-06) расы выпали из производственного маршрута: данные остались
в снимке, но planning/rotation/diversity V2 их не читали. Директива
ILON «FULL INTEGRATION» §3: вернуть Species как полноценную часть
визуального и персонажного планирования — без выдумывания нового списка,
на восстановлении существующего фонда.

РЕШЕНИЯ (директива §3):
  - реестр: data/species.json — байт-в-байт перенос races[] из снимка
    (без клонов и новых имён; происхождение — в source);
  - единая точка истины расы персонажа: data/characters.json
    appearance.kin_race (сырая строка канона);Species-слой только
    РЕШАЕТ строку в id реестра — данных не дублирует;
  - Species не навязывается каждой картинке: раса в слоте появляется
    только когда запланирована (concept.species_id); без расы — штатно;
  - канон персонажа не подменяется: раса OC приходит из его канона,
    слот её наследует, а не выбирает;
  - BAN-01..04 (dwarves/goblins/trolls/orcs) и карантин R30 Frog-kin
    не назначаются никогда (законы реестра V1, сохранены).

Использование:
  sp.load()                      — реестр (74 записи);
  sp.get("R37")                  — запись расы или None;
  sp.resolve("R37 Succubus-kin…")— id расы из сырой kin_race строки;
  sp.character_species(cid)      — раса персонажа ядра (id + запись);
  sp.pos_tags(["R03"], …)        — анатомические POS-теги для сборки
                                   (анатомия в identity/body, не в
                                   wardrobe: раса — не одежда и не
                                   аксессуар);
  sp.plannable()                 — активные расы для планирования слотов;
  sp.diversity(slot_species)     — сводка разнообразия Species партии.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from .characters import (appearance_locks, character_neg_guards,
                         locked_pos_units)

ROOT = Path(__file__).resolve().parent.parent          # thread5.1/
SPECIES_FILE = ROOT / "data" / "species.json"
CORE_FILE = ROOT / "data" / "characters.json"

_RACE_ID_RE = re.compile(r"\bR(\d{1,3})\b")
_CACHE: dict | None = None
_CHARS_CACHE: dict | None = None


def _load() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = json.loads(SPECIES_FILE.read_text(encoding="utf-8"))
    return _CACHE


def races() -> list[dict]:
    """Полный фонд (включая banned/quarantine — для аудита и UI)."""
    return _load()["races"]


def get(race_id: str) -> dict | None:
    for r in races():
        if r["id"] == race_id:
            return r
    return None


def by_name(name: str) -> dict | None:
    low = name.strip().lower()
    for r in races():
        if r["name"].strip().lower() == low:
            return r
    return None


def status(race_id: str) -> str | None:
    r = get(race_id)
    return r["status"] if r else None


def plannable() -> list[dict]:
    """Расы, доступные планированию: active + gold.
    banned (BAN-01..04) и quarantine (R30) не назначаются никогда."""
    return [r for r in races() if r["status"] in ("active", "gold")]


def resolve(raw: str | None) -> str | None:
    """Id расы из сырой kin_race-строки канона («R37 Succubus-kin (…)» → R37).

    Канон персонажа — единая точка истины: строка сохраняется дословно,
    реестр решается по коду. Отсутствие кода (человек/«—») → None —
    штатный случай «без расы»."""
    if not raw:
        return None
    m = _RACE_ID_RE.search(raw)
    if not m:
        return None
    rid = f"R{int(m.group(1)):02d}"
    # нормализация: в реестре коды двузначные (R01..R70); расширение
    # трёхзначными кодами не предвидится, но решаем одинаково
    return rid if get(rid) else (m.group(0) if get(m.group(0)) else None)


def _core() -> dict:
    global _CHARS_CACHE
    if _CHARS_CACHE is None:
        data = json.loads(CORE_FILE.read_text(encoding="utf-8"))
        _CHARS_CACHE = {c["id"]: c for c in data["characters"]}
    return _CHARS_CACHE


def character_species(cid: str) -> dict | None:
    """Раса персонажа ядра: {'id': 'R37', 'race': {...}, 'raw': …} | None.

    Данные не дублируются: kin_race канона решается в реестр на чтении.
    Персонажи без расы (человек, «—», null) → None — это не дефект."""
    c = _core().get(cid)
    if not c:
        return None
    raw = (c.get("appearance") or {}).get("kin_race")
    rid = resolve(raw)
    if not rid:
        return None
    return {"id": rid, "race": get(rid), "raw": raw}


def pos_tags(race_ids: list[str], max_tags: int = 6) -> list[str]:
    """Анатомические POS-теги рас для сборки слота.

    Теги идут в identity/body (раса — анатомия идентичности, НЕ wardrobe
    и НЕ аксессуар — директива §3 «не смешивать с тегами/аксессуарами»).
    Порядок — реестр; бюджет max_tags бережёт POS от floods; дубликаты
    между расами снимаются."""
    out: list[str] = []
    for rid in race_ids:
        r = get(rid)
        if not r or r["status"] not in ("active", "gold"):
            continue   # banned/quarantine в POS не попадают никогда
        for t in r.get("pos_tags") or []:
            if t not in out:
                out.append(t)
    return out[:max_tags]


def clarifier(race_ids: list[str]) -> str | None:
    """Дополнительный clarify-тег («kitsune, fox ears, fox tail, human face»).
    Один на слот: первый по порядку рас; склейки дифференциалов не создаём."""
    for rid in race_ids:
        r = get(rid)
        if not r or r["status"] not in ("active", "gold"):
            continue
        cl = r.get("clarifiers") or []
        if cl:
            return cl[0]
    return None


def wardrobe_hook(race_id: str) -> str | None:
    r = get(race_id)
    return (r or {}).get("wardrobe_hook")


def light_hook(race_id: str) -> str | None:
    r = get(race_id)
    return (r or {}).get("light_hook")


# ------------------------------------------------- разнообразие партии

def diversity(slot_species: dict[str, str]) -> dict:
    """Сводка Species партии: slot → race_id.

    Читается в отчёте разнообразия (quality.py): сколько слотов несут
    расу, сколько различных рас, повтор «одна раса на всё» — маркер
    монотонности. Слоты без расы — штатные, в дефекты не идут."""
    from collections import Counter
    used = [v for v in slot_species.values() if v]
    counts = Counter(used)
    return {
        "slots_with_species": len(used),
        "distinct_species": len(counts),
        "species_counts": dict(counts.most_common()),
        "human_or_plain_slots": len(slot_species) - len(used),
        "note": "Species — часть визуального разнообразия: расы не "
                "навязываются каждому слоту; повторы одной расы без "
                "исследовательской причины — маркер монотонности",
    }


def validate() -> list[str]:
    """Инварианты реестра: уникальность id, статусы, BAN-квота."""
    problems: list[str] = []
    ids = [r["id"] for r in races()]
    if len(ids) != len(set(ids)):
        dupes = {i for i in ids if ids.count(i) > 1}
        problems.append(f"дубли id рас: {sorted(dupes)}")
    allowed = {"active", "gold", "banned", "quarantine"}
    for r in races():
        if r.get("status") not in allowed:
            problems.append(f"{r['id']}: неизвестный статус {r.get('status')}")
    banned = [r["id"] for r in races() if r.get("status") == "banned"]
    if len(banned) != 4:
        problems.append(f"BAN-квота реестра изменилась: {banned} (закон BAN-01..04)")
    quar = [r["id"] for r in races() if r.get("status") == "quarantine"]
    if quar != ["R30"]:
        problems.append(f"карантин изменился: {quar} (закон R30 Frog-kin)")
    return problems


def audit() -> dict:
    """Машинная сводка для отчётов: фонд, статусы, покрытие персонажей."""
    from collections import Counter
    core = _core()
    with_race = {}
    for cid, c in core.items():
        rid = resolve((c.get("appearance") or {}).get("kin_race"))
        if rid:
            with_race[cid] = rid
    st = Counter(r["status"] for r in races())
    return {
        "fund_total": len(races()),
        "statuses": dict(st),
        "plannable": len(plannable()),
        "characters_total": len(core),
        "characters_with_species": len(with_race),
        "character_species": with_race,
    }


# ------------------------------------- Species в производственном пути (PART III)

# Маркер POS-проводки (директива «CONSOLIDATION + REAL VISUAL RECIPE
# WIRING» PART III, 2026-12-20): контракт НОВОЙ партии несёт
# species_pos_wiring=true — build() вписывает анатомию вида в
# identity/body слота и гарды в NEG ДО assemble_pos/assemble_neg.
# T5-55 (расы вписаны его билдером вручную) и вся история маркера не
# несут: их артефакты байт-в-байт (прецедент species_epoch-гейта).
SPECIES_POS_MARKER = "species_pos_wiring"

# Ориентир баланса партии (директива PART III §4): Species — примерно у
# ПОЛОВИНЫ слотов (15–17 из 33) — целевой баланс разнообразия, а не
# принудительная квота; раса назначается осмысленно. Advisory-число:
SPECIES_BALANCE_TARGET = (15, 17)

# Фильтр анатомии для проводки: метафоры LAW1 («like a») и wardrobe-
# дрейф не идут в POS-анатомию (централизация фильтров билдеров
# T5-53/T5-55 в реестровой проводке — второй параллельный механизм не
# создаётся, стоп-слова те же).
_ANATOMY_FILTER = ("like a", "dress", "wardrobe", "cuffs", "collar high",
                   "gold bell", "kimono", "tail-slit",
                   "wet-look knitwear")


def slot_species_bundle(race_id: str, max_tags: int = 4) -> dict | None:
    """Производственный пакет Species для слота.

    Системный фикс класса P16 (постмортем T5-55 §3.3: «предусмотренный
    уточнитель человеческого лица не попал в производственный путь»):
    у видов с границей «human face» в clarifier — телесный fur-тег
    снимается (fur остаётся только на видовых ушах/хвосте — граница
    описана самим clarifier), а NEG получает анти-морда гарды
    («animal muzzle, furry face, animal snout»). Реестр не меняется;
    граница «звериное = уши/хвост, лицо — человеческое» читается из
    ДАННЫХ реестра (clarifiers), не придумывается.
    """
    r = get(race_id)
    if not r or r.get("status") not in ("active", "gold"):
        return None
    tags = [t for t in (r.get("pos_tags") or [])
            if not any(w in t for w in _ANATOMY_FILTER)]
    cl = (r.get("clarifiers") or [None])[0] if r.get("clarifiers") else None
    neg_guards: list[str] = []
    if cl and "human face" in cl.lower():
        # видовая граница «лицо — человеческое»: телесный fur в анатомии
        # противоречит границе (P16: «Фурри-лицо»). Держим видовые
        # ушные/хвостовые теги и теги без fur; телесный fur-тег снят
        # (fur остаётся только на ушах — по границе clarifier)
        def _keeps_anatomy_boundary(t: str) -> bool:
            low = t.lower()
            return "ear" in low or "tail" in low or "fur" not in low
        tags = [t for t in tags if _keeps_anatomy_boundary(t)]
        neg_guards = ["animal muzzle", "furry face", "animal snout"]
    return {
        "race": r["id"],
        "race_name": r["name"],
        "tags": tags[:max_tags],          # анатомия → body (не wardrobe!)
        "clarifier": cl,                  # уточнение вида → identity
        "neg_guards": neg_guards,         # анти-морда → neg.extra
    }


def wire_slot_species(slot: dict, concept: dict | None) -> dict | None:
    """Species POS-проводка СЛОТА (PART III): анатомия вида → body,
    clarifier → identity, анти-морда гарды → neg.extra.

    H3.1 (CORE HARDENING, 2026-12-21): приоритет источника расы —
    КАНОН ПЕРСОНАЖА. Если слот ссылается на персонажа Character Core,
    canonical kin_race этого персонажа — источник истины:
      - концепт задаёт ТУ ЖЕ Species — штатная проводка (допустимо);
      - концепт задаёт ДРУГУЮ Species — явный КОНФЛИКТ, не молчаливое
        переопределение: плановая раса НЕ применяется, канон НЕ
        подменяется, диагностика уходит в NEEDS AUTHOR REVIEW
        (approved override-механизма в схеме нет — молча не выдумываем);
      - канонический персонаж БЕЗ расы (human/«—») + запланированная
        nonhuman Species — вид НЕ назначается автоматически: author
        review (раса навязывается не каждому слоту — директива PART III).
    Анонимный/фондовый персонаж (без character_id): поле species_id
    задаёт плановую расу согласно действующим правилам.
    Banned/quarantine остаются blocked (законы реестра V1).

    Идемпотентно (юнит уже в поле — no-op), append-only, существующие
    авторские юниты никогда не изменяются. Возвращает отчёт проводки
    для gate-report или blocked-диагностику (конфликт/запрещённая раса).
    """
    rid = None
    origin = None
    if concept:
        char_id = concept.get("character_id")
        planned = concept.get("species_id")
        if char_id:
            cs = character_species(char_id)
            if cs is not None:
                # канон персонажа — источник истины (H3.1)
                if planned and planned != cs["id"]:
                    return {
                        "slot": slot.get("id"), "race": cs["id"],
                        "planned": planned, "blocked":
                        f"Species конфликт: канон {char_id} — "
                        f"{cs['id']} ({cs['raw'][:30]}…), плановая "
                        f"{planned} — плановая НЕ применяется, канон НЕ "
                        "подменяется молча; NEEDS AUTHOR REVIEW "
                        "(approved override механизма в схеме нет — "
                        "CORE HARDENING H3.1)",
                    }
                rid = cs["id"]
                origin = f"канон OC ({cs['raw'][:40]}…)"
            elif planned:
                # канонический персонаж без расы + плановая nonhuman
                return {
                    "slot": slot.get("id"), "race": None,
                    "planned": planned, "blocked":
                    f"канонический персонаж {char_id} без расы "
                    f"(human), плановая {planned} — вид НЕ назначается "
                    "автоматически; NEEDS AUTHOR REVIEW (CORE HARDENING "
                    "H3.1)",
                }
        elif planned:
            # анонимный/фондовый персонаж — плановая раса по правилам
            rid = planned
            origin = "concept.species_id (планирование)"
    if not rid:
        return None
    if status(rid) not in ("active", "gold"):
        return {"slot": slot.get("id"), "race": rid, "blocked":
                f"раса {rid} — статус {status(rid)}: назначение запрещено "
                "(BAN-01..04 / карантин R30 — законы реестра V1)"}
    bundle = slot_species_bundle(rid)
    if bundle is None:
        return None
    pos = slot.setdefault("pos", {})
    applied_tags: list[str] = []
    body = pos.setdefault("body", [])
    for t in bundle["tags"]:
        if t in body:
            continue
        body.append(t)
        applied_tags.append(t)
    applied_clarifier = None
    if bundle["clarifier"]:
        identity = pos.setdefault("identity", [])
        if bundle["clarifier"] not in identity:
            identity.append(bundle["clarifier"])
            applied_clarifier = bundle["clarifier"]
    applied_guards: list[str] = []
    neg = slot.setdefault("neg", {})
    for g in bundle["neg_guards"]:
        extra = neg.setdefault("extra", [])
        if g not in extra:
            extra.append(g)
            applied_guards.append(g)
    note = []
    if applied_clarifier and "human face" in applied_clarifier.lower():
        note.append("граница вида из clarifier: звериное — уши/хвост, "
                   "лицо — человеческое (системный фикс класса P16)")
    return {
        "slot": slot.get("id"),
        "race": rid,
        "race_name": bundle["race_name"],
        "origin": origin,
        "body_tags": applied_tags,
        "identity_clarifier": applied_clarifier,
        "neg_guards": applied_guards,
        "note": "; ".join(note),
    }


# ------------------------------------------------ финальный canon-audit (H3.2)

# Маркер активации финального канон-аудита (CORE HARDENING H3.2): контракт
# НОВОЙ партии эпохи проводки — species_pos_wiring (аудит подготовленного
# prompt после ВСЕЙ проводки; исторические контракты без маркера —
# инертны, артефакты байт-в-байт).
CANON_AUDIT_MARKER = SPECIES_POS_MARKER

# Слова-инверсии: «no horns» против обязательных horns — базовый
# стоп-набор канонических анатомических признаков (расширение — данными
# реестра, не кодом: анализируются locked_pos_units персонажей).
_NEG_INV_RE_TMPL = r"\b(no|without|not any|neither)\s+(?:a\s+|an\s+|any\s+)?{w}\b"


def final_canon_audit(contract: dict) -> list[str]:
    """Финальная проверка КАНОНА ПЕРСОНАЖА на ПОДГОТОВЛЕННОМ prompt
    (CORE HARDENING H3.2, 2026-12-21).

    Вызывается на подготовленном контракте (после recipe+species wiring,
    POS/NEG собраны — prepare_contract): проверяет по ДАННЫМ
    core/characters.py (appearance_locks / locked_pos_units /
    character_neg_guards — копий канона не создаётся):
      1. обязательные locked_pos_units персонажа присутствуют в
         финальном pos_text (буквально);
      2. обязательные NEG-гарды персонажа (character_neg_guards)
         присутствуют в финальном neg_text;
      3. прямые инверсии «no <обязательный признак>» в финальном NEG
         против обязательных признаков (horns/tail/... из locked units)
         — громкая диагностика конфликта POS↔NEG.

    Возвращает список WARN-строк «canonAudit: …» (громко, до сборки
    квитка; инверсия/потеря лока —候选 HOLD-причина H8, здесь —
    диагностика). Конфликт, не классифицируемый машиной надёжно,
    НЕ «доказывается отсутствующим»: формулировка диагностики честно
    ссылается на буквальную семантику.
    Инертность: контракт без CANON_AUDIT_MARKER — пустой список
    (история байт-в-байт; T5-56 не пересобирается — §2.2-4).
    """
    if not (contract.get(CANON_AUDIT_MARKER)
            or contract.get("visual_recipe_apply")):
        return []
    problems: list[str] = []
    for s in contract.get("slots") or []:
        cid = s.get("character_id")
        if not cid:
            continue
        locks = appearance_locks(cid)
        if locks is None:
            continue
        pos_text = (s.get("pos_text") or "").lower()
        neg_text = (s.get("neg_text") or "").lower()
        sid = s.get("id")
        guards_raw = character_neg_guards(cid) or []
        for field, units in (locked_pos_units(cid) or {}).items():
            for u in units:
                if u.lower() not in pos_text:
                    problems.append(
                        f"canonAudit: {sid}: обязательный lock "
                        f"«{u}» ({field}, {cid}) отсутствует в финальном "
                        "POS — канонический признак потерян проводкой/"
                        "компактизацией (H3.2)")
        for g in guards_raw:
            if g.lower() not in neg_text:
                problems.append(
                    f"canonAudit: {sid}: обязательный NEG-гард «{g}» "
                    f"({cid}) отсутствует в финальном NEG (H3.2)")
        # прямые инверсии обязательных признаков в NEG: «no <признак>»
        # против lock. ИСКЛЮЧЕНИЕ: найденный оборот сам является частью
        # обязательного guard'а персонажа (у hana «no horns» в NEG —
        # ЗАЩИТА лока «horns», не инверсия; «horns gone» оборота не
        # содержит). Оборот, входящий в guard-юнит — легален; прочие
        # вхождения того же паттерна (например «without horns») — конфликт
        for field, units in (locked_pos_units(cid) or {}).items():
            for u in units:
                words = [w for w in re.findall(r"[a-z]+", u.lower())
                         if len(w) > 3]
                for w in words:
                    pattern = _NEG_INV_RE_TMPL.format(w=re.escape(w))
                    for m in re.finditer(pattern, neg_text):
                        if any(m.group(0) in g.lower()
                               for g in guards_raw):
                            continue
                        problems.append(
                            f"canonAudit: {sid}: инверсия обязательного "
                            f"признака «{m.group(0)}» в финальном NEG "
                            f"против lock «{u}» ({cid}) — конфликт "
                            "POS↔NEG (H3.2; HOLD-кандидат H8)")
    return problems


def wiring_balance_report(slot_species: dict) -> dict:
    """Advisory-сводка баланса партии для gate-report (PART III §4).

    Ориентир — примерно половина слотов (15–17 из 33): целевой баланс
    разнообразия, НЕ принудительная квота; advisory-число, не гейт
    (превращение в квоту — решение автора, не машины).
    """
    used = [v for v in slot_species.values() if v]
    total = len(slot_species) or 33
    lo, hi = SPECIES_BALANCE_TARGET
    in_band = lo <= len(used) <= hi
    return {
        "slots_with_species": len(used),
        "slots_total": total,
        "target_band": [lo, hi],
        "in_target_band": in_band,
        "note": ("Species — целевой баланс разнообразия (~половина "
                 "слотов), не квота: раса назначается осмысленно, слоты "
                 "без расы — штатные (человек). Расхождение с ориентиром "
                 "— advisory, решение за композитором/автором"),
    }

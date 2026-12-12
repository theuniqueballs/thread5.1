"""core/policy.py — Cast & Composition Policy V2 (post-flight T5-42, 2026-12-06).

Политика состава партии + послерендерные уроки, как ИСПОЛНИМЫЙ код
(не отчёт). Источник данных — data/cast-policy.json.

Правила:
  1. Канонический состав 33 = 21 MAIN + 3 OC CANON + 9 EXP (свят);
  2. MAIN собирается из визуального фонда (расы/кины, телосложения, лица,
     волосы/глаза, одежда, франшизные гости по брифу). Активный OC CANON —
     НЕ автоматический источник каста для MAIN (исключение — прямой приказ
     автора: author_directive в слоте). T5-42 заморожен: его состав MAIN —
     исторический факт, не повод для пересборки;
  3. Тройка OC CANON выбирается АВТОРОМ под тему (rule_source —
     thread5/specs/oc-canon.json). Автор молчит → предложить три кандидатуры,
     не подставлять реестр молча. Для тройки обязательны полные каноничные
     ограничения внешности (essential appearance locks);
  4. EXP — эксперименты: слот с активным OC требует exp_hypothesis
     (одна переменная); кандидаты не становятся каноном без вердикта автора.

Замороженные партии (core/batch.py FROZEN) политикой не пересматриваются:
никаких автоматических исправлений задним числом.

Вечерний приказ 2026-12-06: политика В КОНВЕЙЕРЕ — core/batch.py build()
прогоняет validate_future_contract / check_no_pos_words / честность
рейтинга для всех незамороженных партий до записи артефактов; обход
невозможен (интеграционные тесты TestPolicyPipeline).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import characters as cc
from . import prompt as pp

ROOT = Path(__file__).resolve().parent.parent
POLICY_FILE = ROOT / "data" / "cast-policy.json"

_POLICY_CACHE: dict | None = None


def load() -> dict:
    global _POLICY_CACHE
    if _POLICY_CACHE is None:
        _POLICY_CACHE = json.loads(POLICY_FILE.read_text(encoding="utf-8"))
    return _POLICY_CACHE


def standard() -> dict:
    return load()["standard"]


# --------------------------------------------------------------- валидация каста

def _active_oc_ids() -> set[str]:
    return {cid for cid, c in cc.load_core().items()
            if c["kind"] == "OC" and c["status"] == "active"}


def validate_cast(concepts: list[dict]) -> list[str]:
    """Проверка каста БУДУЩЕЙ партии по политике состава.

    Вызывается конвейером (core/batch.py) и авторингом новых партий ДО
    записи артефактов. Замороженные партии (T5-42-beta) через этот гейт
    не пропускаются — политика без задних чисел.
    """
    problems: list[str] = []
    std = standard()

    # 1. состав 21/3/9
    classes = [c.get("class") for c in concepts]
    if len(concepts) != std["total"]:
        problems.append(f"каст: {len(concepts)} слотов, хочу {std['total']}")
    for cls, want in (("MAIN", std["main"]), ("OC_CANON", std["oc_canon"]),
                      ("EXP", std["exp"])):
        got = classes.count(cls)
        if got != want:
            problems.append(f"класс {cls}: {got}, хочу {want}")

    active_oc = _active_oc_ids()

    # 2. MAIN — запрет автозаполнения активными OC
    for c in concepts:
        if c.get("class") != "MAIN":
            continue
        cid = c.get("character_id")
        if cid in active_oc and not c.get("author_directive"):
            problems.append(
                f"{c.get('id')}: MAIN {cid} — активный OC CANON. MAIN собирается "
                "из визуального фонда; активный OC в мейне — только прямой "
                "приказ автора (author_directive)")

    # 3. OC CANON — тройка по авторскому решению + полные ограничения
    trio = [c for c in concepts if c.get("class") == "OC_CANON"]
    if trio and not all(c.get("author_directive") for c in trio):
        problems.append(
            "тройка OC CANON не подтверждена автором (author_directive): "
            "молчание автора → ПРЕДЛОЖИТЬ три кандидатуры (policy.propose_oc_trio), "
            "не заполнять молча")
    for c in trio:
        cid = c.get("character_id")
        if cid is None:
            problems.append(
                f"{c.get('id')}: OC CANON без персонажа ядра — тройку собирают "
                "из каноничных OC с полными locks, не из визуального фонда")
            continue
        if not cc.has_full_locks(cid):
            problems.append(
                f"{c.get('id')}: OC CANON {cid} без полных каноничных ограничений "
                "внешности (essential appearance locks) — тройка требует их")

    # 4. EXP — слот с активным OC требует гипотезу (одна переменная)
    for c in concepts:
        if c.get("class") != "EXP":
            continue
        cid = c.get("character_id")
        second = c.get("second_character_id")
        if (cid in active_oc or second in active_oc) and not c.get("exp_hypothesis"):
            problems.append(
                f"{c.get('id')}: EXP с активным OC ({cid or second}) без "
                "exp_hypothesis — существующий персонаж в EXP только под "
                "гипотезу одной переменной")
    return problems


def validate_future_slots(slots: list[dict]) -> list[str]:
    """Послерендерные уроки композиции для будущих слотов (post-flight):

    - T5-42: конфликт «камера × действие» (урок P03; с 2026-12-12 —
      и chest-зона TORSO_ZONE, урок P03/P20 T5-47);
    - T5-43: конфликт архитектуры рук (урок P14 — скрещенные руки +
      ладони на поверхности = лишние руки на рендере);
    - T5-43: голые токены предметов без составной формы (урок
      «колокольчик и расчёска» — bell/comb читаются бытовыми предметами);
    - T5-47 (стадия 2 ночи 2026-12-12, F6а–в): lean-into-lens ×
      eye-level фронтальный портрет (диагностика P03 — риск выворота
      шеи); ≥2 малых предметов в шейно-плечевой зоне при действии в
      верхней зоне (артефакт P08).

    Вызывается конвейером и авторингом следующих партий; замороженные
    T5-42/T5-43/T5-47 не пересматриваются задним числом."""
    problems: list[str] = []
    for s in slots:
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_camera_action_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_limb_pose_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_bare_prop_tokens(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_lean_neck_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_neck_shoulder_props(s)]
    return problems


def validate_future_contract(contract: dict) -> list[str]:
    """Полный гейт БУДУЩЕЙ партии: каст + слоты + дрейф поз + темы.
    Один вход для новых билдеров."""
    return (validate_cast(contract.get("concepts") or [])
            + validate_future_slots(contract.get("slots") or [])
            + pp.check_pose_action_drift(contract)
            + check_oc_topics(contract))


# ------------------------------------------------ темы OC CANON (ADDENDUM №5 §X)
#
# Дополнение «OC CANON TOPIC COMPLIANCE» (2026-12-12): системная причина
# потери индивидуальных тем — тема жила ТОЛЬКО в свободном тексте thesis
# слота, ядро её не читало (0 обращений к thesis в core/), единственной
# «проверкой» был разовый assert билдера на вхождение ИМЕНИ темы в thesis
# — формальное упоминание названия, не содержательная реализация (§X.5
# директивы прямо запрещает считать это достаточным).
#
# Контракт тем — единственное место хранения: сам контракт партии
# (никакого параллельного реестра/второй системы). Активация — в
# validate_future_contract (конвейер build() и авторинг _precheck):
# замороженные партии гейтом не прогоняются (байт-в-байт), исторические
# до-директивные партии при пересборке честно FAIL — их не пересобирают.

def _pos_text(slot: dict) -> str:
    """POS-текст слота: собранный или развёрнутый из полей грамматики."""
    if slot.get("pos_text"):
        return slot["pos_text"]
    parts: list[str] = []
    for v in (slot.get("pos") or {}).values():
        if isinstance(v, list):
            parts += [str(x) for x in v]
        else:
            parts.append(str(v))
    return " ".join(parts)


def _distinctive_tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", (text or "").lower())
            if len(w) > 3}


def check_oc_topics(contract: dict) -> list[str]:
    """Контракт индивидуальных тем тройки OC CANON (ADDENDUM №5 §X).

    Общая тема батча и индивидуальные темы OC — два уровня задания, они
    не заменяют друг друга: MAIN ориентируется на тему батча; каждый
    OC-слот обязан реализовывать СВОЮ тему пользователя; EXP —
    самостоятельная категория (без пользовательских тем OC).

    oc_topics = {"status": "CONFIRMED",  # строго CONFIRMED (ADDENDUM №6): любой другой статус — отказ до генерации
                 "assignments": [        # ровно по числу OC-концептов
                   {"slot_id": "P01", "character_id": "zia",
                    "user_topic": "<тема автора вербатим>",
                    "scene_reasoning": "<как тема проявляется в конкретной сцене слота — содержательное объяснение, не пересечение токенов>",
                    "realization": ["<видимый элемент>", ...]},  # ≥ 2
                 ]}

    Возвращает список проблем (пустой = контракт тем исполнен).
    """
    problems: list[str] = []
    concepts = contract.get("concepts") or []
    slots = contract.get("slots") or []
    oc_concepts = [c for c in concepts if c.get("class") == "OC_CANON"]
    oc_topics = contract.get("oc_topics")

    # §X.1/§X.2: пользовательские темы живут только на OC-слотах —
    # перенос в MAIN/EXP обязательство не закрывает
    oc_ids = {c["id"] for c in oc_concepts}
    for s in slots:
        if s.get("user_topic") and s.get("id") not in oc_ids:
            problems.append(
                f"{s['id']} ocTopics: пользовательская тема вне OC-слота — "
                "индивидуальные темы принадлежат OC CANON, MAIN следует "
                "теме батча, EXP — самостоятельная категория")

    if not oc_concepts:
        if oc_topics:
            problems.append("ocTopics: контракт тем без OC-концептов — "
                            "темы привязываются к тройке OC CANON")
        return problems

    if not oc_topics:
        problems.append(
            "ocTopics: тройка OC CANON без контракта индивидуальных тем — "
            "с ADDENDUM №5 (2026-12-12, §X) новый авторинг обязан нести "
            "oc_topics: общая тема батча НЕ заменяет индивидуальные темы "
            "(до-директивные партии не пересобираются, их история не "
            "переписывается задним числом)")
        return problems

    status = (oc_topics.get("status") or "").strip().upper()
    # ADDENDUM №6 PART 3: статус строго CONFIRMED — произвольный
    # статус (DRAFT/TBD/MAYBE/пустой) не проходит; PENDING AUTHOR —
    # неопределённость, автор фиксирует назначение до генерации
    if status != "CONFIRMED":
        problems.append(
            f"ocTopics: статус «{status or '—'}» ≠ CONFIRMED — назначение "
            "тем не зафиксировано; неопределённость не выдумывается "
            "молча: автор фиксирует «OC-слот → персонаж → тема» до "
            "генерации")
        return problems

    assignments = oc_topics.get("assignments") or []
    if len(assignments) != len(oc_concepts):
        problems.append(
            f"ocTopics: назначений {len(assignments)}, OC-слотов "
            f"{len(oc_concepts)} — каждый OC-слот получает ровно одну тему")
        return problems

    slot_by_id = {s.get("id"): s for s in slots}
    theme_name = ((contract.get("theme") or {}).get("name") or "").strip().lower()
    seen_topics: dict[str, str] = {}
    seen_slots: dict[str, str] = {}
    oc_pos_tokens: dict[str, set[str]] = {}
    oc_realization: dict[str, list[set[str]]] = {}

    for a in assignments:
        sid = a.get("slot_id")
        topic = (a.get("user_topic") or "").strip()
        realization = a.get("realization") or []
        if sid not in oc_ids:
            problems.append(f"ocTopics: {sid or '—'} не OC-слот — тема "
                            "назначается только слоту тройки OC CANON")
            continue
        if sid in seen_slots:
            problems.append(f"ocTopics: {sid} назначен дважды")
            continue
        seen_slots[sid] = topic
        if not topic:
            problems.append(f"ocTopics: {sid} без темы пользователя")
            continue
        if not (a.get("character_id") or "").strip():
            problems.append(
                f"ocTopics: {sid}: назначение без персонажа — явное "
                "соответствие «слот → персонаж → тема» обязательно "
                "(полнота распределения, §X.4)")
            continue
        if topic.lower() in seen_topics:
            problems.append(
                f"ocTopics: тема «{topic}» назначена дважды "
                f"({seen_topics[topic.lower()]} и {sid}) — каждая тема "
                "используется ровно один раз")
        else:
            seen_topics[topic.lower()] = sid
        if theme_name and topic.lower() == theme_name:
            problems.append(
                f"ocTopics: {sid}: индивидуальная тема = имени общей темы "
                f"«{topic}» — подмена уровня: тема батча не заменяет "
                "индивидуальную тему OC (§X.2)")
        c = next(x for x in oc_concepts if x["id"] == sid)
        if a.get("character_id") and a["character_id"] != c.get("character_id"):
            problems.append(
                f"ocTopics: {sid}: назначен {a['character_id']}, концепт "
                f"несёт {c.get('character_id')} — соответствие слот ↔ "
                "персонаж обязательное распределение до генерации (§X.4)")

        # §X.5: содержательная реализация — видимые элементы в POS слота
        s = slot_by_id.get(sid) or {}
        pos_tokens = _distinctive_tokens(_pos_text(s))
        oc_pos_tokens[sid] = pos_tokens

        # ADDENDUM №6 PART 3: содержательное объяснение КАК тема
        # проявляется в конкретной сцене слота — не только пересечение
        # токенов: уникальные слова ещё не доказывают, что смысл темы
        # действительно перенесён в промпт
        reasoning = (a.get("scene_reasoning") or "").strip()
        r_tokens = _distinctive_tokens(reasoning)
        if not reasoning:
            problems.append(
                f"ocTopics: {sid}: нет scene_reasoning — содержательного "
                "объяснения того, как тема проявляется в конкретной сцене "
                "слота (токены-пересечение темы и POS — недостаточное "
                "доказательство смысла, ADDENDUM №6)")
        elif r_tokens and r_tokens <= _distinctive_tokens(topic):
            problems.append(
                f"ocTopics: {sid}: scene_reasoning дословно повторяет "
                "название темы — нужно объяснение реализации в сцене, "
                "не повтор пользовательской темы")
        elif not (r_tokens & pos_tokens):
            problems.append(
                f"ocTopics: {sid}: scene_reasoning не связано со сценой "
                "слота (нет общих токенов с POS) — объяснение обязано "
                "описывать фактическую сцену промпта, не абстрактную "
                "тему")
        elems: list[set[str]] = []
        if len(realization) < 2:
            problems.append(
                f"ocTopics: {sid}: realization < 2 конкретных видимых "
                "элементов — что делает тему узнаваемой на изображении?")
        for el in realization:
            el_tokens = _distinctive_tokens(el)
            elems.append(el_tokens)
            if not el_tokens:
                problems.append(
                    f"ocTopics: {sid}: элемент реализации «{el}» без "
                    "различимых токенов")
            elif not (el_tokens & pos_tokens):
                problems.append(
                    f"ocTopics: {sid}: элемент «{el}» отсутствует в POS — "
                    "тема записана, но промпт её игнорирует (§X.5)")
        oc_realization[sid] = elems

    missing = [sid for sid in sorted(oc_ids) if sid not in seen_slots]
    if missing:
        problems.append(f"ocTopics: OC-слоты без темы: {missing}")

    # §X.5 swap-тест: три OC-промпта не взаимозаменаемы — у каждого ≥ 2
    # якоря темы, которых нет в POS двух других
    for sid, elems in oc_realization.items():
        other_tokens: set[str] = set()
        for other_sid, tok in oc_pos_tokens.items():
            if other_sid != sid:
                other_tokens |= tok
        distinctive = sum(1 for el in elems if el and not (el & other_tokens))
        if len(oc_pos_tokens) > 1 and distinctive < 2:
            problems.append(
                f"ocTopics: {sid}: различимых якорей темы {distinctive} "
                "(<2) — промпт переносим на другой OC-слот без потерь: "
                "индивидуальная тема реализована недостаточно конкретно "
                "(§X.5 swap-тест)")
    return problems


# --------------------------------------------------------------- предложение тройки

def propose_oc_trio(theme_hints: list[str] | None = None) -> dict:
    """Предложить три кандидатуры в тройку OC CANON для авторского решения.

    ПРАВИЛО: автор не назвал троицу — её НЕ выбирают молча и не подставляют
    весь реестр. Ранжирование по теме — только ПОДСКАЗКА автору; ничего
    не пишется ни в контракт, ни в ядро. Кандидатура без полных appearance
    locks честно помечается: включение в тройку требует полных каноничных
    ограничений внешности.
    """
    hints = [h.lower() for h in (theme_hints or []) if h]
    scored: list[tuple[int, str, str]] = []
    for cid, c in cc.load_core().items():
        if c["kind"] != "OC" or c["status"] != "active":
            continue
        blob = " ".join(filter(None, [
            c["name"],
            " ".join(str(m) for m in c["appearance"].get("signature_marks") or []),
            c["appearance"].get("hair") or "",
            c["appearance"].get("kin_race") or "",
            (c["usage"].get("notes") or "") if isinstance(c["usage"], dict) else "",
        ])).lower()
        score = sum(1 for h in hints if h and h in blob)
        scored.append((score, cid, c["name"]))
    scored.sort(key=lambda t: (-t[0], t[1]))  # тема → алфавит: детерминизм
    proposals = [
        {"character_id": cid, "name": name, "full_locks": cc.has_full_locks(cid)}
        for _s, cid, name in scored[:3]
    ]
    return {
        "proposal": proposals,
        "note": ("ПРЕДЛОЖЕНИЕ — решает автор. Молчание автора ≠ выбор. "
                 "Включение в тройку OC CANON требует полных каноничных "
                 "ограничений внешности (essential appearance locks); "
                 "кандидатура с full_locks=false требует их до включения."),
        "source": "thread5/specs/oc-canon.json selection_rule "
                  "(автор выбирает 3 активных OC под тему; ротации нет)",
    }


# --------------------------------------------------------------- честность рейтинга

def rating_record(slot: dict) -> dict:
    """Честная запись рейтинга: ЧЕТЫРЕ раздельных поля, не одно.

    requested_rating — заявка контракта (целевой интент, не доказательство);
    text_advisory   — advisory машины по тексту (полоса+score+confidence);
    actual_render_rating — фактический тир РЕНДЕРА, None до вердикта автора
                           (только автор заполняет, после рендера);
    author_verdict  — вердикт автора (delivered/not-delivered/…), None до него.

    Слот «доставил R+» нельзя писать только из claim=R+.
    """
    advisory = slot.get("advisory") or {}
    return {
        "slot": slot.get("id"),
        "requested_rating": slot.get("claim"),
        "text_advisory": {
            "band": advisory.get("advisory_band"),
            "score": advisory.get("score"),
            "confidence": advisory.get("confidence"),
            "note": advisory.get("note"),
        },
        "actual_render_rating": slot.get("actual_render_rating"),
        "author_verdict": slot.get("author_verdict"),
        "law": load()["rating_honesty"],
    }


def check_rating_honesty(records: list[dict]) -> list[str]:
    """Гейт честности: actual/verdict заполняет ТОЛЬКО автор; advisory —
    текст; заявка ≠ факт. Веса не подгоняются (якоря — ручные константы)."""
    problems: list[str] = []
    for r in records:
        sid = r.get("slot")
        if r.get("actual_render_rating") is not None and r.get("author_verdict") is None:
            problems.append(
                f"{sid}: фактический тир заполнен без вердикта автора — "
                "actual_render_rating ставит только автор")
        if r.get("text_advisory", {}).get("band") and not r.get("text_advisory", {}).get("note"):
            problems.append(f"{sid}: advisory без пометки «анализ текста»")
    return problems


# --------------------------------------------------------------- no_pos_words

def check_no_pos_words(slot: dict) -> list[str]:
    """Слова, запрещённые в POS персонажа (Ruuj: 'young' подталкивает
    рендерер к юному лицу — взрослость подаётся взрослыми маркерами)."""
    cid = slot.get("character_id")
    banned = cc.no_pos_words(cid)
    if not banned:
        return []
    problems: list[str] = []
    for field, units in (slot.get("pos") or {}).items():
        for u in units or []:
            for w in banned:
                if re.search(rf"\b{re.escape(w)}\b", u, re.I):
                    problems.append(
                        f"{slot.get('id')}: слово «{w}» запрещено в POS {cid} "
                        f"(поле {field}: «{u}»)")
    return problems

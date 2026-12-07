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

    - T5-42: конфликт «камера × действие» (урок P03);
    - T5-43: конфликт архитектуры рук (урок P14 — скрещенные руки +
      ладони на поверхности = лишние руки на рендере);
    - T5-43: голые токены предметов без составной формы (урок
      «колокольчик и расчёска» — bell/comb читаются бытовыми предметами).

    Вызывается конвейером и авторингом следующих партий; замороженные
    T5-42/T5-43 не пересматриваются задним числом."""
    problems: list[str] = []
    for s in slots:
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_camera_action_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_limb_pose_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_bare_prop_tokens(s)]
    return problems


def validate_future_contract(contract: dict) -> list[str]:
    """Полный гейт БУДУЩЕЙ партии: каст + слоты. Один вход для новых билдеров."""
    return (validate_cast(contract.get("concepts") or [])
            + validate_future_slots(contract.get("slots") or []))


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

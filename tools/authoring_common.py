#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/authoring_common.py — общий слой авторинга партий (F10/F7).

Аудит 2026-12-09 (F7): слой авторинга размножен по четырём build-скриптам
(AST-карта байт-в-байт: cam ×4; oc_identity/_evidence/_floor_hits ×3;
oc_body/_precheck/cell_fill ×2; sid_class ×3; константы Q/STYLE ×4 — всего
~116 дублирующих строк). Главный аргумент — не экономия строк, а
policy-критичность _floor_hits/_evidence (полы приказа в трёх копиях:
багфикс одной молча не доезжает до остальных) и то, что каждая новая
партия копировала слой снова (44 скопирован с 43, 45 — с 44).

Этот модуль — единственная копия для НОВЫХ партий. Замороженные
build_t5_42/43/44.py НЕ переключаются: их verify-only воспроизведение
байт-в-байт приоритетнее чистоты кода (гард стадии 2). Все тела перенесены
ДОСЛОВНО из build_t5_45 (аудит доказал байт-в-байт равенство копий 43/44/45
для каждого переноса); эквивалентность закреплена регтестом
TestF7AuthoringCommon — тела сверяются AST-дампами с копиями в замороженных
скриптах, sid_class — с классами живого контракта T5-45.

WINDOW (окно ротации) не переносится: это ДАННЫЕ партии (список батчей
окна глубины 3 различается), а не логика — каждый билдер несёт своё.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core import characters as cc  # noqa: E402
from core import policy as pol     # noqa: E402
from core import quality           # noqa: E402
from core import visual as vv      # noqa: E402

Q = "Extremely detailed, absurdly detailed, absurdres, intricate details"
STYLE = "stylized 2D anime face"


def oc_identity(cid):
    locks = cc.appearance_locks(cid)
    return list(locks["identity_units"])


def oc_body(cid):
    locks = cc.appearance_locks(cid)
    return list(locks["body_units"])


def cam(shot, angle, framing):
    L = vv.ladders()
    parts = [L["framings"][framing]["pos"], L["shots"][shot]["pos"], L["angles"][angle]["pos"]]
    return ", ".join(parts)


def sid_class(sid, *, oc_last=3, main_last=24):
    """Состав ПРИКАЗА АВТОРА — ПАРАМЕТР, не копия функции (F7): по
    умолчанию состав T5-45 — P01-P03 OC_C_CANON, P04-P24 MAIN, P25-P33
    EXP. Смена состава следующей партии — аргументами oc_last/main_last,
    не новой копией функции (сценарий T5-44 «OC в хвосте» выражается
    oc_last=24/main_last=21 при обратном порядке классов — тогда билдер
    задаёт собственный маппинг; параметр закрывает ось «границы»).
    """
    n = int(sid[1:])
    if n <= oc_last:
        return "OC_CANON"
    if n <= main_last:
        return "MAIN"
    return "EXP"


def _floor_hits(pos: dict) -> list[str]:
    """Полы приказа, сработавшие по тексту слота (якоря — константы)."""
    spec = json.loads((ROOT / "data" / "signals.json").read_text(encoding="utf-8"))
    fl = spec["law_floors"]
    texts = " ".join(u for f in ("quality", "subject", "identity", "body",
                                 "wardrobe", "weave", "action", "scene",
                                 "camera", "style", "prose")
                     for u in (pos.get(f) or [])).lower()
    floors: list[str] = []
    if any(t in texts for t in fl["tape"]["terms"]):
        floors.append("тейп-93 (приказ 2026-11-26)")
    uw_terms = next(d["terms"] for d in spec["dictionaries"] if d["id"] == "r_underwear")
    if (any(t in texts for t in uw_terms)
            and any(t in texts for t in fl["combo"]["crotch_terms"])):
        floors.append("комбо-108 (бельё + ракурс, приказ 2026-12-05)")
    hard_terms = next(d["terms"] for d in spec["dictionaries"] if d["id"] == "rplus_hard")
    if (any(t in texts for t in fl["rplus_base"]["handbra_terms"])
            or any(t in texts for t in hard_terms)):
        floors.append("пол R+ 81 (handbra/hard-таблица)")
    return floors


def _evidence(slots: list[dict]) -> None:
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"])
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
            "floors": _floor_hits(sl["pos"]),
        }


def _evidence_post_law(slots: list[dict]) -> None:
    """rating_evidence для партий post-LAW (маркер law_epoch в контракте).

    F1/F2 (аудит 2026-12-10): advisory и полы приказа считаются с эпохой
    закона — термы law_non_evidence вычитаются, матчинг по границе слова.
    Legacy-_evidence/_floor_hits сохраняют тела без изменений (гард
    AST-эквивалентности замороженных копий, TestF7AuthoringCommon) — эпоха
    живёт отдельной функцией, поведение существующих вызовов не меняется.
    Будущие билдеры: контракт с law_epoch → _evidence_post_law(slots).
    """
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True)
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
            "floors": quality.law_floor_hits(sl["pos"], post_law=True),
        }


def _precheck(contract: dict) -> list[str]:
    """Политика ДО записи: для подтверждённой тройки — ноль допустимых FAIL."""
    problems = pol.validate_future_contract(contract)
    for s in contract["slots"]:
        problems += pol.check_no_pos_words(s)
    records = [pol.rating_record(s) for s in contract["slots"]]
    problems += pol.check_rating_honesty(records)
    assert not problems, f"политика ругается — контракт не пишется: {problems}"
    return []


def oc_topics_contract(status: str, assignments: list[dict],
                       note: str = "") -> dict:
    """ADDENDUM №5 (2026-12-12, §X): контракт индивидуальных тем тройки OC.

    Общая тема батча и индивидуальные темы OC — два уровня задания, они
    не заменяют друг друга. Каждый OC-слот реализует СВОЮ тему автора;
    назначение «слот → персонаж → тема» фиксируется ДО генерации.
    Проверяется гейтом pol.check_oc_topics (через _precheck и конвейер
    build): без контракта тем новый авторинг партии с тройкой OC
    НЕ собирается — молчаливая подмена темой батча исключена.

    assignments = [{"slot_id": "P01", "character_id": "zia",
                    "user_topic": "<тема автора вербатим>",
                    "scene_reasoning": "<как тема проявляется в конкретной сцене слота — содержательное объяснение (ADDENDUM №6)>",
                    "realization": ["<видимый элемент>", ...]}, ...]
    status: "CONFIRMED" (назначение зафиксировано автором — строго
    CONFIRMED, ADDENDUM №6) или "PENDING AUTHOR" (провал _precheck —
    неопределённость не выдумывается молча).
    """
    out = {
        "status": status.strip().upper(),
        "assignments": [
            {
                "slot_id": a["slot_id"],
                "character_id": a["character_id"],
                "user_topic": str(a["user_topic"]).strip(),
                "scene_reasoning": str(a.get("scene_reasoning", "")).strip(),
                "realization": [str(x).strip() for x in a["realization"]],
            }
            for a in assignments
        ],
    }
    if note:
        out["note"] = note
    return out


def cell_fill(concepts: list[dict], slots: list[dict]) -> None:
    """Клетка D×A×F из текста camera-поля слота (адрес из лестниц)."""
    for rec, sl in zip(concepts, slots):
        cam_text = ", ".join(sl["pos"]["camera"])
        L = vv.ladders()
        found = {}
        for axis, table in (("shots", "D"), ("angles", "A"), ("framings", "F")):
            for code, frag in L[axis].items():
                if frag["pos"] in cam_text:
                    found[table] = code
        assert len(found) == 3, f"{rec['id']}: клетка не разобралась: {cam_text!r} → {found}"
        rec["recipe"]["shot"] = found["D"]
        rec["recipe"]["angle"] = found["A"]
        rec["recipe"]["framing"] = found["F"]

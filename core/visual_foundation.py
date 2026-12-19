# -*- coding: utf-8 -*-
"""core/visual_foundation.py — доступ к единому визуальному фундаменту
(THREAD5.2a Phase 2, WP-1).

Тонкий read-only слой над data/visual-foundation/*: загрузка + валидация
целостности ссылок при импорте (громкий ValueError при битых данных —
та же дисциплина, что у spec-адаптеров visual.py).

Фундамент — advisory-слой знаний: механики/словари/маршруты НЕ являются
рейтинговыми правилами и не меняют поведение гейтов; их потребители —
планирование (visual_recipe), отчёты и R+ LAB (Evidence).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VF = ROOT / "data" / "visual-foundation"

_FILES = (
    "dimensions", "mechanics", "folds", "material-light", "skin",
    "crop-framing", "expression", "contact-mechanics",
    "dictionaries", "routes", "hypotheses", "manifest",
)

_CACHE: dict[str, dict] = {}


def _load(name: str) -> dict:
    if name not in _CACHE:
        path = VF / f"{name}.json"
        if not path.exists():
            raise ValueError(
                f"visual-foundation: {name}.json не найден — запусти "
                "tools/build_visual_foundation.py (WP-1)")
        _CACHE[name] = json.loads(path.read_text(encoding="utf-8"))
    return _CACHE[name]


# ------------------------------------------------------------ измерения

def dimensions() -> list[dict]:
    return _load("dimensions")["dimensions"]


def dimension(dim_id: str) -> dict | None:
    return next((d for d in dimensions() if d["id"] == dim_id), None)


# ------------------------------------------------------------- механики

def mechanics() -> list[dict]:
    return _load("mechanics")["mechanics"]


def mechanic(vm_id: str) -> dict | None:
    return next((m for m in mechanics() if m["id"] == vm_id), None)


def mechanics_by_dimension(dim_id: str) -> list[dict]:
    return [m for m in mechanics() if dim_id in m.get("dimensions", [])]


def mechanics_by_group(mech_group: str) -> list[dict]:
    """Механики, продолжающие mech_groups carriers.json
    (FABRIC/BODY/POSITION/PHYSICS/AMPLIFIER)."""
    return [m for m in mechanics() if m.get("mech_group") == mech_group]


# ------------------------------------------------------------ словари

def folds() -> list[dict]:
    return _load("folds")["folds"]


def materials_light() -> list[dict]:
    return _load("material-light")["materials"]


def skin_entries() -> list[dict]:
    return _load("skin")["entries"]


def crops() -> list[dict]:
    return _load("crop-framing")["crops"]


def expressions() -> list[dict]:
    return _load("expression")["families"]


def contacts() -> list[dict]:
    return _load("contact-mechanics")["contacts"]


def process_poses() -> list[dict]:
    return _load("dictionaries")["process_poses"]


def local_color() -> list[dict]:
    return _load("dictionaries")["local_color"]


def multi_char() -> list[dict]:
    return _load("dictionaries")["multi_char"]


# -------------------------------------------------- маршруты/гипотезы

def routes() -> list[dict]:
    return _load("routes")["routes"]


def route(rt_id: str) -> dict | None:
    return next((r for r in routes() if r["id"] == rt_id), None)


def hypotheses() -> list[dict]:
    return _load("hypotheses")["hypotheses"]


def hypothesis(h_id: str) -> dict | None:
    return next((h for h in hypotheses() if h["id"] == h_id), None)


# ------------------------------------------------------------- сводка

def foundation_report() -> dict:
    """REPORT-сводка фундамента (адvisory-метрика покрытия)."""
    man = _load("manifest")
    return {
        "files": man["files"],
        "counts": man["counts"],
        "mechanics_by_dimension": {
            d["id"]: len(mechanics_by_dimension(d["id"]))
            for d in dimensions()},
        "mech_groups_coverage": {
            g: len(mechanics_by_group(g))
            for g in ("FABRIC", "BODY", "POSITION", "PHYSICS", "AMPLIFIER")},
        "advisory": True,
    }


# ------------------------------------------------- валидация целостности

def validate_integrity() -> list[str]:
    """Машино-проверка перекрёстных ссылок (вызывается тестами и
    билдером; прод-конвейером НЕ гейтится — advisory-слой)."""
    problems: list[str] = []
    mechs = {m["id"] for m in mechanics()}
    variant_ids = ({f["id"] for f in folds()}
                   | {m["id"] for m in materials_light()}
                   | {s["id"] for s in skin_entries()}
                   | {c["id"] for c in crops()}
                   | {e["id"] for e in expressions()}
                   | {c["id"] for c in contacts()}
                   | {p["id"] for p in process_poses()}
                   | {l["id"] for l in local_color()}
                   | {m["id"] for m in multi_char()})
    route_ids = {r["id"] for r in routes()}
    hyp_ids = {h["id"] for h in hypotheses()}
    for m in mechanics():
        for vm in m.get("combination_refs", []):
            if isinstance(vm, str) and vm.startswith("hyp:") \
                    and vm[4:] not in hyp_ids:
                problems.append(f"{m['id']}: гипотеза {vm} не "
                                "зарегистрирована")
    for coll, ids in ((folds(), None), (materials_light(), None),
                      (skin_entries(), None), (crops(), None),
                      (expressions(), None), (contacts(), None),
                      (process_poses(), None), (local_color(), None),
                      (multi_char(), None)):
        for x in coll:
            if x.get("mechanic") and x["mechanic"] not in mechs:
                problems.append(f"{x['id']}: механика {x['mechanic']} "
                                "не резолвится")
    for r in routes():
        for vm in r.get("required_mechanics", []):
            if vm not in mechs:
                problems.append(f"{r['id']}: механика {vm} не резолвится")
        for v in r.get("useful_variants", []):
            if v not in variant_ids:
                problems.append(f"{r['id']}: вариант {v} не резолвится")
    for h in hypotheses():
        for vm in h.get("mapped_mechanics", []):
            if vm not in mechs and vm not in variant_ids:
                problems.append(f"{h['id']}: механика {vm} не резолвится")
        for rt in h.get("mapped_routes", []):
            if rt not in route_ids:
                problems.append(f"{h['id']}: маршрут {rt} не резолвится")
    return problems

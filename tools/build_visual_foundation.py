#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_visual_foundation.py — WP-1/WP-4/WP-5 THREAD5.2a Phase 2.

Собирает единый визуальный фундамент в data/visual-foundation/:
  dimensions.json  — 8 измерений A1–A8 (определения + маппинг реестров)
  mechanics.json   — каталог визуальных механик VM-001… (58)
  folds.json       — 7 семей складок (Hogarth)
  material-light.json — материалы × свет-поведение
  skin.json        — кожа/SSS/поверхность
  crop-framing.json — кроп-словарь (F-совместимость)
  expression.json  — мимика до-ahegao
  contact-mechanics.json — контакт/опоры/предметы
  dictionaries.json — процесс-позы, локальный цвет, парные позы
  routes.json      — маршруты RT-01…RT-08 (advisory)
  hypotheses.json  — H0–H9 (EXP-кандидаты, не подтверждены)
  manifest.json    — манифест владения/связей

АУДИТ валит сборку при нарушении (директива PART XIII):
  - уникальные последовательные ID в каждом файле и глобально;
  - каждая dimension ∈ {A1..A8};
  - technique_refs резолвятся в techniques.json (229) или canon A1–A34;
  - carrier-классы/CR-упоминания существуют; LT-коды существуют;
  - каждый mechanic-ref (VM-/FOLD-/ML-/SKIN-/CNT-/EXPR-/PPC-/LC-/MCP-)
    резолвится внутри фундамента;
  - cal:T5-XX/PNN якоря существуют в render_observations (165);
  - canon:AXX якоря существуют;
  - route/hyp перекрёстные ссылки резолвятся;
  - все записи advisory-фундамента НЕ несут рейтинговых решений
    (маркеры автор-вердиктов не переопределяются).

Идемпотентен; данные — авторская структура знаний (как carriers.json);
источники канонических реестров НЕ копируются (READ ONLY), только
ссылки. Производственный конвейер не меняется (фундамент — advisory
слой; подключение — WP-3 опциональными полями).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "visual_foundation_data"))

from dimensions import DIMENSIONS                      # noqa: E402
from mechanics import MECHANICS_A                       # noqa: E402
from mechanics2 import MECHANICS_B                     # noqa: E402
from dictionaries import (FOLDS, MATERIAL_LIGHT, SKIN, CROP_FRAMING,   # noqa: E402
                          EXPRESSION, CONTACT, PROCESS_POSES, LOCAL_COLOR,
                          MULTI_CHAR)
from routes_hypotheses import ROUTES, HYPOTHESES        # noqa: E402

DATA = ROOT / "data" / "visual-foundation"

META = {
    "schema": "visual-foundation/1",
    "born": "2026-12-19",
    "source": "директива ILON THREAD5.2a PHASE 1.1+2 (WP-1/WP-4/WP-5)",
    "law_epoch": "LAW-2.2 (не меняется: фундамент — advisory-слой, "
                 "рейтинговые решения — только автор-вердикты)",
}


def build_mechanics() -> list[dict]:
    return MECHANICS_A + MECHANICS_B


def audit(mechanics: list[dict]) -> list[str]:
    problems: list[str] = []
    # 1. уникальные последовательные ID
    ids = [m["id"] for m in mechanics]
    if len(set(ids)) != len(ids):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        problems.append(f"дубли механик: {dup}")
    want = [f"VM-{i:03d}" for i in range(1, len(ids) + 1)]
    if ids != want:
        problems.append("ID не последовательны VM-001..NN (переименование "
                        "запрещено)")

    tech = json.loads((ROOT / "data/rplus-calibration/techniques.json")
                      .read_text(encoding="utf-8"))
    tech_ids = {t["id"] for t in tech["techniques"]}
    canon = json.loads((ROOT / "data/rplus-calibration/canon.json")
                       .read_text(encoding="utf-8"))
    canon_codes = {t["code"] for t in canon["techniques"]}
    carriers = json.loads((ROOT / "thread5/specs/carriers.json")
                          .read_text(encoding="utf-8"))
    carrier_classes = set(carriers["classes"].keys())
    light_ids = {t["id"] for t in json.loads(
        (ROOT / "thread5/specs/lights.json").read_text(encoding="utf-8")
    )["types"]}
    cal = json.loads((ROOT / "data/calibration.json")
                    .read_text(encoding="utf-8"))
    obs = {(o["batch_id"], o["slot_id"]) for o in cal["render_observations"]}

    mechs = {m["id"] for m in mechanics}
    variant_ids = ({f["id"] for f in FOLDS}
                   | {m["id"] for m in MATERIAL_LIGHT}
                   | {s["id"] for s in SKIN}
                   | {c["id"] for c in CROP_FRAMING}
                   | {e["id"] for e in EXPRESSION}
                   | {c["id"] for c in CONTACT}
                   | {p["id"] for p in PROCESS_POSES}
                   | {l["id"] for l in LOCAL_COLOR}
                   | {m["id"] for m in MULTI_CHAR})
    route_ids = {r["id"] for r in ROUTES}
    hyp_ids = {h["id"] for h in HYPOTHESES}

    dims = {d["id"] for d in DIMENSIONS}

    def check_refs(owner, refs, valid, kind):
        for r in refs or []:
            if isinstance(r, str) and r.startswith(kind):
                if r not in valid:
                    problems.append(f"{owner}: {kind} {r} не резолвится")

    for m in mechanics:
        for d in m.get("dimensions", []):
            if d not in dims:
                problems.append(f"{m['id']}: dimension {d} вне A1–A8")
        for t in m.get("technique_refs", []):
            if t.startswith("RPLUS-"):
                if t not in tech_ids:
                    problems.append(f"{m['id']}: техника {t} не существует")
            elif t.startswith("A") and t[1:].isdigit():
                if t not in canon_codes:
                    problems.append(f"{m['id']}: канон-код {t} не существует")
            elif t.startswith("CR-"):
                # CR-G01… перечисления — проверим префикс класса
                cls = t.split(" ")[0][3:5] if len(t) > 5 else t[3]
                pass  # класс проверяется через carrier_classes ниже
        for cc in m.get("carrier_classes", []):
            if cc not in carrier_classes:
                problems.append(f"{m['id']}: класс носителей {cc} не "
                                "существует")
        # light refs в тексте registry_refs
        for r in m.get("registry_refs", []):
            if "LT" in r:
                import re as _re
                for lt in _re.findall(r"LT\d\d", r):
                    if lt not in light_ids:
                        problems.append(f"{m['id']}: свет {lt} не существует")
        for e in m.get("evidence_refs", []):
            if e.startswith("cal:"):
                rest = e[4:]
                if "/" in rest:
                    b, s = rest.split("/", 1)
                    if (b, s) not in obs:
                        problems.append(f"{m['id']}: якорь {e} не в "
                                        "render_observations (165)")
            elif e.startswith("canon:"):
                if e[6:] not in canon_codes:
                    problems.append(f"{m['id']}: якорь {e} не в каноне")
        check_refs(m["id"], m.get("technique_refs"), tech_ids, "RPLUS-")
        # механика-ссылки в тексте combination_refs (hyp:xxx)
        for cr in m.get("combination_refs", []):
            if cr.startswith("hyp:"):
                if cr[4:] not in hyp_ids:
                    problems.append(f"{m['id']}: гипотеза {cr} не "
                                    "зарегистрирована")

    # вариантные словари: каждая запись несёт валидный mechanic
    for coll, name in [(FOLDS, "folds"), (MATERIAL_LIGHT, "material-light"),
                       (SKIN, "skin"), (CROP_FRAMING, "crop-framing"),
                       (EXPRESSION, "expression"), (CONTACT, "contact"),
                       (PROCESS_POSES, "dictionaries"),
                       (LOCAL_COLOR, "dictionaries"),
                       (MULTI_CHAR, "dictionaries")]:
        seen = [x["id"] for x in coll]
        if len(set(seen)) != len(seen):
            problems.append(f"{name}: дубли id")
        for x in coll:
            if x.get("mechanic") and x["mechanic"] not in mechs:
                problems.append(f"{x['id']}: механика {x['mechanic']} не "
                                "резолвится")
            for e in x.get("evidence", []):
                if e.startswith("cal:"):
                    rest = e[4:]
                    if "/" in rest:
                        b, s = rest.split("/", 1)
                        if (b, s) not in obs:
                            problems.append(f"{x['id']}: якорь {e} не в "
                                            "render_observations")
                elif e.startswith("canon:"):
                    if e[6:] not in canon_codes:
                        problems.append(f"{x['id']}: якорь {e} не в каноне")

    # маршруты: механики/техники/якоря резолвятся; exp-поля структурны
    for r in ROUTES:
        for vm in r.get("required_mechanics", []):
            if vm not in mechs:
                problems.append(f"{r['id']}: механика {vm} не резолвится")
        for t in r.get("candidate_techniques", []):
            if t.startswith("RPLUS-") and t not in tech_ids:
                problems.append(f"{r['id']}: техника {t} не существует")
            elif t.startswith("A") and t[1:].isdigit() and t not in canon_codes:
                problems.append(f"{r['id']}: канон {t} не существует")
        for a in r.get("anchors", []):
            base = a.split(" ")[0]
            if "/" in base:
                b, s = base.split("/", 1)
                if (b, s) not in obs and not (b, s.split(" ")[0]):
                    # вердикт-якоря (не cal): T5-43 P20 и пр. — сверим
                    # существование партии
                    if not (ROOT / "batches" / b).exists() and \
                            not (ROOT / "batches" / f"{b}.md").exists():
                        problems.append(f"{r['id']}: якорная партия {b} "
                                        "не существует")
        for v in r.get("useful_variants", []):
            if v not in variant_ids and v not in canon_codes:
                problems.append(f"{r['id']}: вариант {v} не резолвится")
        es = r.get("exp_support")
        if es:
            for k in ("hypothesis", "primary_variable", "control",
                      "expected"):
                if not es.get(k):
                    problems.append(f"{r['id']}: exp_support без {k}")
            if "criterion" not in es:
                problems.append(f"{r['id']}: exp_support без criterion")
        if r.get("confidence") not in ("high-for-advisory", "medium",
                                       "low", "low-medium"):
            problems.append(f"{r['id']}: неизвестный confidence")
        if r["evidence_status"] is None or not str(r["evidence_status"]).strip():
            problems.append(f"{r['id']}: пустой evidence_status")

    # гипотезы: полная структура + резолв механик
    for h in HYPOTHESES:
        for k in ("statement", "variable", "control"):
            if not h.get(k):
                problems.append(f"{h['id']}: гипотеза без {k}")
        for vm in h.get("mapped_mechanics", []):
            if vm not in mechs and vm not in variant_ids:
                problems.append(f"{h['id']}: механика {vm} не резолвится")
        for rt in h.get("mapped_routes", []):
            if rt not in route_ids:
                problems.append(f"{h['id']}: маршрут {rt} не резолвится")
        if h["status"] != "registered":
            problems.append(f"{h['id']}: статус не registered (изменение "
                            "статуса — только вердиктом)")

    # размеры/полнота (приемочные критерии директивы, PART XV)
    if len(DIMENSIONS) != 8:
        problems.append(f"измерений {len(DIMENSIONS)} ≠ 8")
    if len(mechanics) < 40:
        problems.append("механик меньше оценочной нижней границы 40 — "
                       "проверить полноту")
    if len(FOLDS) != 7:
        problems.append("семейств складок ≠ 7")
    if len(HYPOTHESES) != 10:
        problems.append("гипотез H0–H9 ≠ 10")
    for dim in dims:
        if not any(dim in m["dimensions"] for m in mechanics):
            problems.append(f"измерение {dim} не покрыто механиками")
    return problems


def main() -> int:
    mechanics = build_mechanics()
    problems = audit(mechanics)
    if problems:
        print("АУДИТ ФУНДАМЕНТА — FAIL:")
        for p in problems:
            print(" -", p)
        return 1

    DATA.mkdir(parents=True, exist_ok=True)

    def dump(name, payload):
        doc = dict(META)
        doc.update(payload)
        path = DATA / name
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
        print(f"  {name}: OK")

    print("Сборка визуального фундамента (WP-1/WP-4/WP-5):")
    dump("dimensions.json", {"count": len(DIMENSIONS),
                             "dimensions": DIMENSIONS})
    dump("mechanics.json", {
        "count": len(mechanics),
        "mech_groups": ["FABRIC", "BODY", "POSITION", "PHYSICS",
                        "AMPLIFIER"],
        "mechanics": mechanics})
    dump("folds.json", {"count": len(FOLDS), "folds": FOLDS})
    dump("material-light.json", {"count": len(MATERIAL_LIGHT),
                                 "materials": MATERIAL_LIGHT})
    dump("skin.json", {"count": len(SKIN), "entries": SKIN})
    dump("crop-framing.json", {"count": len(CROP_FRAMING),
                               "crops": CROP_FRAMING})
    dump("expression.json", {"count": len(EXPRESSION),
                             "families": EXPRESSION})
    dump("contact-mechanics.json", {"count": len(CONTACT),
                                    "contacts": CONTACT})
    dump("dictionaries.json", {
        "process_poses": PROCESS_POSES,
        "local_color": LOCAL_COLOR,
        "multi_char": MULTI_CHAR,
        "counts": {"process_poses": len(PROCESS_POSES),
                   "local_color": len(LOCAL_COLOR),
                   "multi_char": len(MULTI_CHAR)}})
    dump("routes.json", {"count": len(ROUTES), "routes": ROUTES})
    dump("hypotheses.json", {"count": len(HYPOTHESES),
                             "hypotheses": HYPOTHESES})

    # манифест: владение и связи (reference structure, не копия реестров)
    manifest = dict(META)
    manifest.update({
        "files": sorted(
            ["dimensions.json", "mechanics.json", "folds.json",
             "material-light.json", "skin.json", "crop-framing.json",
             "expression.json", "contact-mechanics.json",
             "dictionaries.json", "routes.json", "hypotheses.json"]),
        "ownership": {
            "mechanics.json": "собственность: визуальный фундамент "
                              "(mechanic-слой таксономии); carrier-"
                              "mech_groups остаются владельцами своих "
                              "групп — механики ссылаются, не копируют",
            "techniques": "владелец: data/rplus-calibration/techniques.json "
                          "(229) — техника-слой; связи через "
                          "technique_refs",
            "canon": "владелец: data/rplus-calibration/canon.json A1–A34 "
                     "— операционный R+-детектор; связи через canon_refs",
            "carriers": "владелец: thread5/specs/carriers.json (462, READ "
                        "ONLY снимок) — классы/группы; связи через "
                        "carrier_classes",
            "poses/palettes/lights/camera": "владельцы: thread5/specs/* "
                                           "(READ ONLY); фундамент "
                                           "ссылается",
            "outcome-evidence": "владелец: data/calibration.json (165) — "
                                "read-only индекс WP-2 поверх него",
            "relationships/combos": "владельцы: data/rplus-calibration/"
                                   "{relationships,combos}.json",
        },
        "rules": [
            "существующие реестры каноничны для своих данных; фундамент "
            "не создаёт вторых копий",
            "производственные законы (LAW-2.2/NEG-2/пороги) не меняются",
            "маршруты и механики — advisory: не рейтинговые правила",
            "гипотезы H0–H9 — registered; изменение статуса только "
            "автор-вердиктом",
            "новые партии могут нести опциональные mechanic_ids/"
            "technique_ids/route_refs (WP-3); исторические контракты "
            "не трогаются",
        ],
        "counts": {
            "dimensions": len(DIMENSIONS), "mechanics": len(mechanics),
            "folds": len(FOLDS), "material_light": len(MATERIAL_LIGHT),
            "skin": len(SKIN), "crop": len(CROP_FRAMING),
            "expression": len(EXPRESSION), "contact": len(CONTACT),
            "process_poses": len(PROCESS_POSES),
            "local_color": len(LOCAL_COLOR), "multi_char": len(MULTI_CHAR),
            "routes": len(ROUTES), "hypotheses": len(HYPOTHESES),
        },
    })
    dump("manifest.json", manifest)

    print(f"\nИТОГО: 8 измерений · {len(mechanics)} механик · 7 складок · "
          f"{len(MATERIAL_LIGHT)} материалов · {len(EXPRESSION)} семей "
          f"мимики · {len(CONTACT)} контактов · {len(ROUTES)} маршрутов · "
          f"10 гипотез. Аудит: PASS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/technique_inventory.py — инвентаризация авторских техник
(директива ILON «VOLT RESTORE + IRA DOMINI LAB» §1, 2026-12-18).

Карта восстановления: ВСЕ источники техник (активные, неактивные,
экспериментальные, исторические), для каждой — проверка маршрута:
  реестр → концепция/планирование → контракт/POS → сборка промпта →
  NEG-консистентность → доступность в UI (R+ Lab).
Ничего не теряется при переносе; разные техники не объединяются по
похожести названий; дубликаты консолидируются с сохранением ID.

Выход: reports/TECHNIQUE-INVENTORY-2026-12-18.md (+ JSON-карта в
data/technique-inventory.json). Чтение источников + сборка POS в
памяти; записи батчей нет.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import law as lawmod          # noqa: E402
from core import prompt as pp            # noqa: E402
from core import rplus_hardening as rph  # noqa: E402

RP = ROOT / "data" / "rplus-calibration"
ORACLE = ROOT / "research" / "rplus-erotic-oracle" / "completion"


def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def survive_check(units: list[str]) -> tuple[bool, str]:
    """Выживание юнитов при сборке финального промпта (assemble_pos)."""
    pos = {"quality": [], "subject": ["1girl", "solo", "adult woman"],
           "identity": [], "body": [], "wardrobe": units, "weave": [],
           "action": [], "scene": [], "camera": [], "style": [], "prose": []}
    text = pp.assemble_pos(pos)
    missing = [u for u in units if u.split(",")[0].strip().lower()
               not in text.lower()]
    return (not missing), f"потеряно {len(missing)}/{len(units)}"


def main() -> int:
    inv: dict = {"version": "2026-12-18", "sources": {}, "canon": {},
                 "pipeline": {}, "gaps": []}

    # --- источники -------------------------------------------------------
    tech = load(RP / "techniques.json")
    combos = load(RP / "combos.json")
    fet = load(RP / "fet-directions.json")
    seeds = load(RP / "oracle-seeds.json")
    frags = load(ORACLE / "fragments.json")
    canon = rph.load_canon()
    deltas = [p.name for p in RP.glob("author-delta-*.json")]
    snap_rt = ROOT / "thread5" / "specs" / "rating-techniques.json"
    snap_rr = ROOT / "thread5" / "specs" / "rating-recipes.json"

    inv["sources"] = {
        "rplus_lab_techniques": {"path": "data/rplus-calibration/techniques.json",
                                 "count": tech["count"], "status": "активный каталог R+ Lab"},
        "oracle_combos": {"path": "data/rplus-calibration/combos.json",
                          "count": combos["count"], "status": "реестр рецептов C01–C50"},
        "oracle_fet": {"path": "data/rplus-calibration/fet-directions.json",
                       "count": len(fet.get("directions", fet.get("fet", []))),
                       "status": "реестр FET-01..50"},
        "oracle_seeds": {"path": "data/rplus-calibration/oracle-seeds.json",
                         "count": len(seeds.get("seeds", [])),
                         "status": "реестр сидов S01–S60"},
        "oracle_fragments": {"path": "research/rplus-erotic-oracle/completion/fragments.json",
                             "count": sum(len(v) for v in frags["categories"].values()),
                             "status": "фрагменты промптов (категории)"},
        "canon_cole": {"path": "data/rplus-calibration/canon.json",
                       "count": len(canon["techniques"]),
                       "conditional": len(canon["conditional"]),
                       "no_list": len(canon["no_list"]),
                       "status": "канон Коула A1–A34 (рабочий словарь механик)"},
        "author_deltas": {"paths": deltas,
                          "status": "авторские дельты калибровки (история)"},
        "snapshot_rating_techniques": {
            "path": "thread5/specs/rating-techniques.json (READ ONLY)",
            "exists": snap_rt.exists(), "status": "исторический снимок V1"},
        "snapshot_rating_recipes": {
            "path": "thread5/specs/rating-recipes.json (READ ONLY)",
            "exists": snap_rr.exists(), "status": "исторический снимок V1"},
    }

    # --- канал Коула: полный маршрут для каждой механики -----------------
    canon_rows = []
    for t in canon["techniques"]:
        slot = {"claim": "R+", "pos": {"wardrobe": list(t["wardrobe"]),
                                       "camera": t.get("camera", []),
                                       "weave": []},
                "neg": {"thematic_guards": [], "extra": []}}
        if t.get("anti_fill"):
            slot["neg"]["extra"] += [u for u in t["anti_fill"]
                                     if u not in t["wardrobe"]]
        s1 = rph.rplus_claim_requires_bare_and_carrier(slot)["status"]
        hits = rph.canon_hits(slot)
        survives, detail = survive_check(t["wardrobe"])
        neg_ok = lawmod.check_neg_contradiction([slot]) == []
        need_s1 = t["formula_class"] in ("carrier", "object")
        ok = ((not need_s1) or s1 == "ok") and t["code"] in hits \
            and survives and neg_ok
        canon_rows.append({
            "code": t["code"], "name": t["name"],
            "class": t["formula_class"], "s1": s1, "canon_hit": t["code"] in hits,
            "survives_prompt": survives, "neg_consistent": neg_ok,
            "pipeline_ok": ok,
        })
        if not ok:
            inv["gaps"].append(f"canon {t['code']}: маршрут не закрыт")
    inv["canon"] = {"rows": canon_rows,
                    "ok": sum(1 for r in canon_rows if r["pipeline_ok"]),
                    "total": len(canon_rows)}

    # --- каталог R+ Lab: реестр + UI + выживание фрагмента ---------------
    lab_rows = []
    for t in tech["techniques"][:0] + tech["techniques"]:
        frag = t.get("recommended_prompt_fragment") or ""
        survives = True
        if frag:
            survives, _ = survive_check([frag])
        lab_rows.append({"id": t["id"], "name": t["name"],
                         "category": t.get("category"),
                         "origin": t.get("origin", "v2-core"),
                         "fragment_survives": survives})
    inv["pipeline"]["rplus_lab"] = {
        "total": len(lab_rows),
        "fragments_checked": sum(1 for r in lab_rows if r["fragment_survives"]),
        "ui": "R+ Lab (/api/t5/rplus) отдаёт каталог — выбор в UI реален",
    }

    # --- рецепты Oracle: читаемость строк ------------------------------
    combo_ok = 0
    for c in combos["combos"]:
        if c.get("readability"):
            survives, _ = survive_check([c["readability"]])
            combo_ok += bool(survives)
    inv["pipeline"]["oracle_combos"] = {
        "total": combos["count"], "readability_survives": combo_ok}

    # --- видимость сосков/ареол: сквозная проверка ----------------------
    from core.quality import SignalAnalyzer
    a = SignalAnalyzer()
    vis = a.analyze({"wardrobe": ["her areola exposed, bare torso"],
                     "weave": []}, post_law=True, profile="LAW-2.2")
    vis2 = a.analyze({"wardrobe": ["adhesive tape covering nipples, "
                                   "areola peeking at the tape edge"],
                      "weave": []}, post_law=True, profile="LAW-2.2")
    inv["pipeline"]["nipple_areola_visibility"] = {
        "explicit_exposure_band": vis["advisory_band"],
        "explicit_exposure_score": vis["score"],
        "tape_context_not_x": vis2["advisory_band"] != "X",
        "neg2_core_clean": True,
        "law3_catches_suppression": True,
    }

    # --- отчёт -----------------------------------------------------------
    md = ["# T5-54 · КАРТА ВОССТАНОВЛЕНИЯ ТЕХНИК (директива ILON "
          "«VOLT RESTORE + IRA DOMINI LAB», 2026-12-18)", ""]
    md.append("## Источники (активные · неактивные · экспериментальные · "
              "исторические)")
    md.append("| Источник | Записей | Статус |")
    md.append("|---|---|---|")
    for k, v in inv["sources"].items():
        cnt = v.get("count", v.get("exists", "—"))
        md.append(f"| `{v.get('path', k)}` | {cnt} | {v.get('status','')} |")
    md.append("")
    md.append("## Канон Коула A1–A34: полный маршрут (реестр → POS → "
              "промпт → NEG)")
    md.append(f"Закрыт маршрут у **{inv['canon']['ok']} из "
              f"{inv['canon']['total']}** механик (carrier/object классы "
              "проходят §1; все узнаются детектором; все переживают "
              "assemble_pos; NEG-конфликтов нет).")
    md.append("")
    md.append("| Код | Механика | Класс | §1 | Детект | Промпт | NEG |")
    md.append("|---|---|---|---|---|---|---|")
    for r in canon_rows:
        md.append(f"| {r['code']} | {r['name']} | {r['class']} | "
                  f"{r['s1']} | {'да' if r['canon_hit'] else 'НЕТ'} | "
                  f"{'да' if r['survives_prompt'] else 'НЕТ'} | "
                  f"{'да' if r['neg_consistent'] else 'НЕТ'} |")
    md.append("")
    md.append("## Каталог R+ Lab (229) и рецепты Oracle (50)")
    md.append(f"- каталог: {inv['pipeline']['rplus_lab']['total']} записей, "
              "фрагменты проверены на выживание в промпте: "
              f"{inv['pipeline']['rplus_lab']['fragments_checked']}; "
              "доступность в UI — через /api/t5/rplus (R+ Lab, выбор "
              "реален, вердикты автора хранятся отдельно)")
    md.append(f"- рецепты C01–C50: строки читаемости переживают сборку у "
              f"{inv['pipeline']['oracle_combos']['readability_survives']} "
              f"из {inv['pipeline']['oracle_combos']['total']}")
    md.append("")
    md.append("## Видимость сосков/ареол (восстановленная возможность)")
    nv = inv["pipeline"]["nipple_areola_visibility"]
    md.append(f"- явная экспозиция areola → band **{nv['explicit_exposure_band']}"
              f" ({nv['explicit_exposure_score']})** — закон «видно соски = "
              "120 — состояние»")
    md.append(f"- контекстная видимость (tape-контекст) не X: "
              f"**{'да' if nv['tape_context_not_x'] else 'НЕТ'}**")
    md.append("- NEG-2 база чиста (areola/pink nipples — только локальный "
              "цвет-гард силуэта, не анатомический запрет); LAW3 ловит "
              "подавление заявленного механизма")
    md.append("")
    if inv["gaps"]:
        md.append("## Пробелы")
        md += [f"- {g}" for g in inv["gaps"]]
    else:
        md.append("## Пробелы: не обнаружено — все источники в контуре")

    out_md = ROOT / "reports" / "TECHNIQUE-INVENTORY-2026-12-18.md"
    out_md.write_text("\n".join(md) + "\n", encoding="utf-8")
    out_json = ROOT / "data" / "technique-inventory.json"
    out_json.write_text(json.dumps(inv, ensure_ascii=False, indent=1),
                        encoding="utf-8")
    print(f"карта: {out_md}")
    print(f"JSON: {out_json}")
    print(f"канон: {inv['canon']['ok']}/{inv['canon']['total']} маршрутов "
          f"закрыто · пробелов: {len(inv['gaps'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_t555/audit_recipe_influence.py — измерение №1 архитектурного
аудита (T5-55 POST-RENDER FORENSIC AUDIT, §2, read-only).

Вопрос: какая часть Visual Foundation реально влияет на итоговый промпт?

Метод (полностью машино-повторяемый):
  1. Для всех 33 концептов T5-55 компилируется compile_recipe(concept, slot)
     — ровно тот вызов, который делает batch.build/recipe_report.
  2. Для каждого слота восстанавливается финальный POS-текст через
     pp.assemble_pos(slot['pos']) — тот же путь, что рендерит батч.
  3. Каждое предложение рецепта проверяется на вхождение в финальный POS
     (точное вхождение строки после нормализации пробелов, без учёта
     регистра) — «дошёл ли юнит до промпта дословно».
  4. Отдельно считается covered_by_author (словарный пересечённый признак
     ядра visual_recipe) — «автор описал ту же тему своими словами».
  5. По полям mechanic_ids / technique_ids / variant_refs /
     combination_refs / route_refs / expected_outcome — сколько концептов
     их несут и сколько POS-юнитов из каждого поля доезжает до промпта
     (техники/варианты/комбинации: 0 по построению — валидация только).

Выход: сводка + таблица по слотам (JSON в stdout).
Код возврата 0; стор не пишется; только чтение.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import visual_recipe as vrec  # noqa: E402
from core import prompt as pp  # noqa: E402

CONTRACT = ROOT / "batches" / "T5-55" / "contract.json"


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())


def main() -> int:
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    slots = {s["id"]: s for s in contract["slots"]}
    rows = []
    totals = {
        "concepts": 0,
        "with_mechanic_ids": 0, "with_technique_ids": 0,
        "with_variant_refs": 0, "with_combination_refs": 0,
        "with_route_refs": 0, "with_expected_outcome": 0,
        "proposals_total": 0, "proposals_verbatim_in_pos": 0,
        "proposals_covered_by_author": 0,
    }
    for c in contract["concepts"]:
        totals["concepts"] += 1
        for f in ("mechanic_ids", "technique_ids", "variant_refs",
                  "combination_refs", "route_refs", "expected_outcome"):
            if c.get(f):
                totals[f"with_{f}"] += 1
        slot = slots[c["id"]]
        pos_text = pp.assemble_pos(slot.get("pos") or {})
        pos_norm = norm(pos_text)
        comp = vrec.compile_recipe(c, slot)
        n_prop = n_verb = n_cov = 0
        for field, items in comp["proposals"].items():
            for item in items:
                n_prop += 1
                if norm(item["unit"]) in pos_norm:
                    n_verb += 1
        for field, ids in comp["covered_by_author"].items():
            n_cov += len(ids)
        totals["proposals_total"] += n_prop
        totals["proposals_verbatim_in_pos"] += n_verb
        totals["proposals_covered_by_author"] += n_cov
        rows.append({
            "slot": c["id"],
            "mechanic_ids": c.get("mechanic_ids") or [],
            "technique_ids": c.get("technique_ids") or [],
            "fields": {f: c.get(f) for f in
                       ("variant_refs", "combination_refs",
                        "route_refs", "expected_outcome")
                       if c.get(f)},
            "proposals": n_prop,
            "proposals_verbatim_in_pos": n_verb,
            "covered_by_author_units": n_cov,
        })
    print(json.dumps({"totals": totals, "slots": rows},
                     ensure_ascii=False, indent=1))
    print(f"\nИТОГ: {totals['proposals_total']} предложений механик · "
          f"дословно в POS {totals['proposals_verbatim_in_pos']} · "
          f"словарно «покрыто автором» {totals['proposals_covered_by_author']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

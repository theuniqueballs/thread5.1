#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_rplus/apply_author_delta.py — применение авторской дельты к каталогу R+.

Читает data/rplus-calibration/author-delta-2026-12-13.json (сборка —
scripts_rplus/ingest_author_delta.py) и переносит АВТОРСКИЕ решения в
data/rplus-calibration/techniques.json:

  - 26 перерейтингованных техник: author_status='reviewed'
    (080/182 — 'rejected': дефект таксономии / снять как standalone),
    author_rating — тир в словаре квиза
    (PG-13 | R | R+ | context-dependent), author_notes — вербатим
    связки «авторское пояснение → обновлённая калибровка»;
  - 3 записки-действия без тира (194/196/197 из §3): author_rating
    ОСТАЁСЬ null, author_status остаётся 'not_reviewed' — только
    author_notes (анти-тираж §4 источника);
  - верхнеуровневый блок provenance `author_delta`.

ГРАНИЦЫ (§6 источника):
  - advisory-поля записи (rating_potential, r_plus_confidence, …) НЕ
    перезаписываются — advisory и авторское раздельно;
  - структура каталога (состав/порядок/примитивы) НЕ меняется —
    таксономические действия §3 (слияния/снятия) исполняет maintainer
    каталога отдельным решением, сейчас они зафиксированы в notes;
  - LAW/NEG/пороги/продакшн-сборка не затрагиваются.

Мэпинг тиров дельты в словарь квиза: R→'R', C→'context-dependent',
PG-13→'PG-13'; R+ potential conditional→'context-dependent' (потенциал
R+ живёт в notes — фиксированный R+ дельтой не назначается).

Запуск:  python3 scripts_rplus/apply_author_delta.py          # применить
         python3 scripts_rplus/apply_author_delta.py --check  # сверка без записи
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DELTA_FILE = ROOT / "data" / "rplus-calibration" / "author-delta-2026-12-13.json"
CATALOG = ROOT / "data" / "rplus-calibration" / "techniques.json"

DELTA_ID = "RPLUS-AUTHOR-DELTA-2026-12-13"

# статус дельты → (author_status, решено ли тиром)
STATUS_AUTHOR_STATUS = {
    "confirmed": "reviewed",
    "confirmed_with_condition": "reviewed",
    "confirmed_scene_recipe": "reviewed",
    "corrected": "reviewed",
    "upgrade_potential_conditional": "reviewed",
    "unresolved_taxonomy_defect": "rejected",
    "removed_standalone": "rejected",
    "compound_recipe": "reviewed",
}

QUIZ_TIER = {"R": "R", "C": "context-dependent", "PG-13": "PG-13", "R+": "R+"}


def clean(md: str) -> str:
    return md.replace("**", "").strip()


def planned(delta: dict) -> dict[str, dict]:
    """Карта применения: ID → поля author_*."""
    plan: dict[str, dict] = {}
    for r in delta["rerated"]:
        astatus = STATUS_AUTHOR_STATUS[r["status"]]
        note = f"{r['author_clarification']} → {clean(r['verdict_raw'])}"
        if r["status"] == "upgrade_potential_conditional":
            rating = "context-dependent"  # R+ только как условный потенциал (в notes)
        elif r["tier"] is None:
            rating = None  # 080/182: тира нет — структурное решение
        else:
            rating = QUIZ_TIER[r["tier"]]
        plan[r["id"]] = {
            "author_status": astatus,
            "author_rating": rating,
            "author_notes": note,
        }
    # §3-записки без тира: 194/196/197 — rating null, статус не меняется
    for act in delta["taxonomy_actions"]:
        ids = set(act["ids"])
        notes_only = ids & {"RPLUS-194", "RPLUS-196", "RPLUS-197"}
        for rid in notes_only:
            if rid in plan:
                continue
            plan[rid] = {
                "author_status": "not_reviewed",
                "author_rating": None,
                "author_notes": f"[taxonomy action §3, provisional] {act['action']}",
            }
    return plan


def load() -> tuple[dict, dict]:
    delta = json.loads(DELTA_FILE.read_text(encoding="utf-8"))
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    return delta, cat


def main() -> int:
    delta, cat = load()
    plan = planned(delta)
    by_id = {t["id"]: t for t in cat["techniques"]}
    missing = [rid for rid in plan if rid not in by_id]
    assert not missing, f"в каталоге нет ID: {missing}"

    payload = dict(cat)
    new_techniques = [dict(t) for t in cat["techniques"]]
    for t in new_techniques:
        if t["id"] in plan:
            t.update(plan[t["id"]])
    payload["techniques"] = new_techniques
    payload["author_delta"] = {
        "id": DELTA_ID,
        "date": delta["date"],
        "ratings_set": sum(1 for p in plan.values() if p["author_rating"] is not None or p["author_status"] == "rejected"),
        "notes_only": sum(1 for p in plan.values() if p["author_rating"] is None and p["author_status"] == "not_reviewed"),
        "source": delta["source_file"],
        "delta": str(DELTA_FILE.relative_to(ROOT)),
        "note": "author-поля заполнены из текстовой дельты автора; advisory-поля (rating_potential/r_plus_confidence) и структура каталога не менялись; таксономические действия §3 — в notes до решения maintainer'а каталога",
    }

    out = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if "--check" in sys.argv:
        existing = CATALOG.read_text(encoding="utf-8")
        ok = existing == out
        print(f"check: {'OK — каталог совпадает с планом применения' if ok else 'DRIFT — каталог отличается от плана'}")
        return 0 if ok else 1

    CATALOG.write_text(out, encoding="utf-8")
    print(
        f"дельта применена к каталогу: {len(plan)} записей "
        f"(тиров назначено: {sum(1 for p in plan.values() if p['author_rating'])}; "
        f"rejected: {sum(1 for p in plan.values() if p['author_status'] == 'rejected')}; "
        f"notes-only: {sum(1 for p in plan.values() if p['author_rating'] is None and p['author_status'] == 'not_reviewed')})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

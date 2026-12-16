#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_rplus/apply_author_delta.py — применение авторских дельт к каталогу R+.

Мульти-дельта (расширение директивы THREAD5.1 «INTEGRATE R+ EROTIC
ORACLE», 2026-12-17): применяет ВСЕ дельты data/rplus-calibration/
author-delta-*.json по порядку дат (сортировка имён файлов). Существующая
база — дельта 2026-12-13 (сборка — scripts_rplus/ingest_author_delta.py);
новые дельты поверх неё — поздняя по дате выигрывает по тому же ID
(хронология авторских решений).

Переносит АВТОРСКИЕ решения в data/rplus-calibration/techniques.json:

  - rerated: author_status='reviewed'
    (080/182 — 'rejected': дефект таксономии / снять как standalone),
    author_rating — тир в словаре квиза
    (PG-13 | R | R+ | context-dependent), author_notes — вербатим
    связки «авторское пояснение → обновлённая калибровка»;
  - записки-действия без тира (notes_only_ids дельты; для исторической
    дельты 2026-12-13 — фолбэк {194, 196, 197}, она списка не несла):
    author_rating остаётся null, author_status остаётся 'not_reviewed' —
    только author_notes (анти-тираж §4 источника);
  - верхнеуровневый блок provenance `author_delta` — последняя дельта
    + `chain` со всеми применёнными дельтами.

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
(канонический полный пайплайн: tools/build_rplus_lab.py --with-deltas)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "rplus-calibration"
DELTA_FILES = sorted(DATA_DIR.glob("author-delta-*.json"))
CATALOG = DATA_DIR / "techniques.json"

# историческая дельта 2026-12-13 хранила список notes-only-записок §3
# неявно (194/196/197); новые дельты несут список явно — notes_only_ids
# (контракт 2026-12-17)
_HISTORICAL_NOTES_ONLY = {"RPLUS-194", "RPLUS-196", "RPLUS-197"}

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
    """Карта применения одной дельты: ID → поля author_*.

    notes-only-записки (без тира): ids из delta.notes_only_ids; для
    исторической дельты 2026-12-13 — фолбэк {194,196,197}.
    """
    plan: dict[str, dict] = {}
    for r in delta.get("rerated", []):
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
    # §3-записки без тира: rating null, статус не меняется
    notes_only_ids = set(delta.get("notes_only_ids") or _HISTORICAL_NOTES_ONLY)
    for act in delta.get("taxonomy_actions", []):
        ids = set(act["ids"]) & notes_only_ids
        for rid in ids:
            if rid in plan:
                continue
            plan[rid] = {
                "author_status": "not_reviewed",
                "author_rating": None,
                "author_notes": f"[taxonomy action §3, provisional] {act['action']}",
            }
    return plan


def load() -> tuple[list[dict], dict]:
    """Все дельты (по порядку дат) + каталог."""
    deltas = [json.loads(f.read_text(encoding="utf-8")) for f in DELTA_FILES]
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    return deltas, cat


def main() -> int:
    if not DELTA_FILES:
        print("нет дельт (data/rplus-calibration/author-delta-*.json) — "
              "применять нечего")
        return 1
    deltas, cat = load()
    # планы применяются по порядку дат: поздняя дельта перекрывает раннюю
    # по тому же ID (хронология авторских решений)
    full_plan: dict[str, dict] = {}
    chain = []
    for delta in deltas:
        plan = planned(delta)
        full_plan.update(plan)
        chain.append({
            "id": delta["id"],
            "date": delta["date"],
            "source": delta.get("source_file", ""),
            "entries": len(plan),
        })
    by_id = {t["id"]: t for t in cat["techniques"]}
    missing = [rid for rid in full_plan if rid not in by_id]
    assert not missing, f"в каталоге нет ID: {missing}"

    last = deltas[-1]
    payload = dict(cat)
    new_techniques = [dict(t) for t in cat["techniques"]]
    for t in new_techniques:
        if t["id"] in full_plan:
            t.update(full_plan[t["id"]])
    payload["techniques"] = new_techniques
    payload["author_delta"] = {
        "id": last["id"],
        "date": last["date"],
        "ratings_set": sum(1 for p in full_plan.values()
                           if p["author_rating"] is not None
                           or p["author_status"] == "rejected"),
        "notes_only": sum(1 for p in full_plan.values()
                          if p["author_rating"] is None
                          and p["author_status"] == "not_reviewed"),
        "source": last.get("source_file", ""),
        "chain": chain,
        "delta": str(DELTA_FILES[-1].relative_to(ROOT)),
        "note": ("author-поля заполнены из текстовых дельт автора "
                 "(применяются по порядку дат, поздняя выигрывает); "
                 "advisory-поля (rating_potential/r_plus_confidence) и "
                 "структура каталога не менялись; таксономические действия — "
                 "в notes до решения maintainer'а каталога"),
    }

    out = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if "--check" in sys.argv:
        existing = CATALOG.read_text(encoding="utf-8")
        ok = existing == out
        print(f"check: {'OK — каталог совпадает с планом применения' if ok else 'DRIFT — каталог отличается от плана'}")
        return 0 if ok else 1

    CATALOG.write_text(out, encoding="utf-8")
    print(
        f"дельты применены к каталогу: {len(DELTA_FILES)} шт, "
        f"всего записей в плане: {len(full_plan)} "
        f"(тиров назначено: {sum(1 for p in full_plan.values() if p['author_rating'])}; "
        f"rejected: {sum(1 for p in full_plan.values() if p['author_status'] == 'rejected')}; "
        f"notes-only: {sum(1 for p in full_plan.values() if p['author_rating'] is None and p['author_status'] == 'not_reviewed')})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

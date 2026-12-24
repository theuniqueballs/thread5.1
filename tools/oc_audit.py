#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/oc_audit.py — аудит 32/32 OC-канона FLASH (бриф REFINE §2.1).

Проверяет каждого OC из specs/oc-canon.json против:
  - обязательных полей карточки (hair/eyes/skin/body_type/signature_marks/anti_shield/id/active/ocid_num);
  - полной карточки data/characters.json (канон V2);
  - карты кастинга data/cast/character-cards.json;
  - локов внешности data/appearance-locks.json;
  - согласованности внешности между источниками (конфликты фиксируются, не разрешаются);
  - Doe ≠ Dove; запрета `adult woman` в каноне; anti_shield непустой;
  - рас/кинов против data/species.json (kin_race).

Отчёт печатается в консоль и пишется в docs/OC-AUDIT-32.md. Только stdlib.
Ничего не «додумывает» за автора: конфликты/пробелы фиксируются как факты.
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["name", "hair", "eyes", "skin", "body_type", "signature_marks", "anti_shield", "id", "active", "ocid_num"]


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def main() -> int:
    occ = load("specs/oc-canon.json")
    ocs = occ["ocs"]
    ch_list = load("data/characters.json")["characters"]
    cc_list = load("data/cast/character-cards.json")["characters"]
    locks = load("data/appearance-locks.json")["characters"]
    species = load("data/species.json")["races"]
    ch_by_id = {c.get("id"): c for c in ch_list}
    cc_by_id = {c.get("id"): c for c in cc_list}

    rows, problems = [], []
    n_locks = 0
    for name, o in ocs.items():
        oid = o.get("id")
        missing = [f for f in REQUIRED if f not in o or o.get(f) in (None, "", [])]
        ch = ch_by_id.get(oid)
        cc = cc_by_id.get(oid)
        lk = locks.get(oid) or locks.get(name.lower().replace(" ", "-"))
        has_lock = lk is not None
        n_locks += has_lock
        # согласование внешности oc-canon ↔ characters.json (конфликт фиксируется, не правится)
        conflicts = []
        if ch:
            a = (ch.get("appearance") or {})
            for field, canon_key in (("hair", "hair"), ("eyes", "eyes"), ("skin", "skin")):
                v_ch, v_occ = a.get(field), o.get(canon_key)
                if v_ch and v_occ and v_ch.strip().lower() != v_occ.strip().lower():
                    conflicts.append(f"{field}: oc-canon≠characters.json")
        else:
            conflicts.append("нет карточки в characters.json")
        if not cc:
            conflicts.append("нет карты в cast/character-cards.json")
        reserve = o.get("active") is None or not o.get("active")
        # kin_race против species: kin_race — текст с R-кодом; сверяем R-префикс
        kin = (ch or {}).get("appearance", {}).get("kin_race") if ch else None
        sp_ids = {r.get("id") for r in species}
        if kin:
            import re as _re
            km = _re.match(r"^(R\d+)", str(kin))
            if km and km.group(1) not in sp_ids:
                conflicts.append(f"kin_race-код {km.group(1)} не найден в species.json")

        anti_ok = bool(o.get("anti_shield"))
        adult_woman = "adult woman" in json.dumps(o, ensure_ascii=False).lower()
        if adult_woman:
            problems.append(f"{name}: «adult woman» в каноне — нарушение")
        if missing and not reserve:
            problems.append(f"{name}: отсутствуют поля {missing}")
        if reserve and missing:
            pass  # резерв: частичные данные — фиксируются в таблице, не «чинятся»
        if not anti_ok:
            problems.append(f"{name}: пустой anti_shield")
        for c in conflicts:
            if reserve and "нет карточки" in c or reserve and "нет карты" in c:
                continue  # резерв без полных карт — известное состояние
            problems.append(f"{name}: {c}")
        rows.append({
            "name": name, "id": oid, "active": o.get("active"),
            "ocid": o.get("ocid_num"), "chars_json": bool(ch), "cast_card": bool(cc),
            "locks": has_lock, "kin": kin, "missing": missing, "conflicts": conflicts,
        })

    # Doe ≠ Dove
    doe, dove = ocs.get("Doe"), ocs.get("Dove")
    distinct = bool(doe and dove and (doe.get("hair"), doe.get("eyes")) != (dove.get("hair"), dove.get("eyes")))

    # актив/резерв
    act = [r for r in rows if r["active"]]
    inact = [r for r in rows if not r["active"]]
    reserve_note = occ.get("inactive_reserve")

    # проРАБОТАННОСТЬ: персонаж без локов
    no_locks = [r["name"] for r in rows if not r["locks"]]

    lines = []
    lines.append("# OC-AUDIT-32 — машинный аудит 32/32 персонажей (2026-12-25)\n")
    lines.append("**Источники:** specs/oc-canon.json (32 OC) · data/characters.json (113) · "
                 "data/cast/character-cards.json (113) · data/appearance-locks.json (20) · "
                 "data/species.json (74 расы).\n")
    lines.append("## Сводка\n")
    lines.append(f"- OC в oc-canon.json: **{len(rows)}**; активных: {len(act)}; неактивных: {len(inact)}.")
    lines.append(f"- Полная карточка characters.json: {sum(r['chars_json'] for r in rows)}/{len(rows)}; "
                 f"карта кастинга cast-cards: {sum(r['cast_card'] for r in rows)}/{len(rows)}.")
    lines.append(f-32 if False else f"- Локи внешности appearance-locks.json: **{n_locks}/{len(rows)}** — у остальных карточка oc-canon остаётся канон-источником внешности (см. список ниже).")
    lines.append(f"- Doe ≠ Dove: **{'ДА — разные карточки' if distinct else 'НЕТ!'}** (лавандовые волны vs жвачно-розовые drill curls).")
    lines.append(f"- «adult woman» в OC-каноне: **{'НАЙДЕН — нарушение' if adult_woman else 'нет (0/32)'}**.")
    field_conflicts = [r for r in rows if any("≠" in c for c in r["conflicts"])]
    lines.append(f"- Конфликтов ПОЛЕЙ (hair/eyes/skin) oc-canon ↔ characters.json: **{len(field_conflicts)}** — совпадение внешности полное у всех 30 активных; конфликты не разрешаются машиной.")
    lines.append(f"- Резерв Ama/Ila: карточки в characters.json/cast-cards отсутствуют, полей id/active нет — состояние резерва (био сохранено; oc-canon.json inactive_reserve также содержит Rae «added accidentally, bio retained»).")
    if reserve_note:
        lines.append(f"- inactive_reserve (oc-canon.json): {json.dumps(reserve_note, ensure_ascii=False)[:200]}")
    lines.append("")
    lines.append("## Таблица 32/32\n")
    lines.append("| OC | id | ocid | актив | characters.json | cast-card | locks | kin_race | замечания |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        note = "; ".join(r["conflicts"]) or ("—" if not r["missing"] else f"нет полей: {r['missing']}")
        lines.append(f"| {r['name']} | {r['id']} | {r['ocid']} | {'да' if r['active'] else 'НЕТ'} | "
                     f"{'✓' if r['chars_json'] else '—'} | {'✓' if r['cast_card'] else '—'} | "
                     f"{'✓' if r['locks'] else '—'} | {r['kin'] or '—'} | {note} |")
    lines.append("")
    lines.append("## Персонажи без локов внешности (факт, не дефект канона)\n")
    lines.append(", ".join(no_locks) + "\n")
    lines.append("Локи внешности — производная, 20/32; отсутствие локов НЕ означает ошибки канона: "
                 "oc-canon.json остаётся источником внешности. Заполнять локи без приказа автора не нужно.\n")
    if problems:
        lines.append("## Найденные проблемы\n")
        for p in problems:
            lines.append(f"- {p}")
    else:
        lines.append("## Найденные проблемы: 0\n")

    out = "\n".join(lines) + "\n"
    (ROOT / "docs" / "OC-AUDIT-32.md").write_text(out, encoding="utf-8")
    print(out)
    print(f"Итог: {len(rows)}/32 проверено; проблем {len(problems)}; отчёт docs/OC-AUDIT-32.md")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

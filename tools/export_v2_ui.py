#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/export_v2_ui.py — мост V2 → legacy-прилавок (THREAD5.1, 2026-12-06).

Читает batches/T5-42-beta/contract.json и собирает POS/NEG ЧЕРЕЗ ядро V2
(core.prompt.assemble_pos / assemble_neg — тот же код, что собирает партию),
а пишет legacy-файл .runtime-ui/batches/T5-42-beta.md, который понимает
старый парсер прилавка (thread5/src/lib/t5/parse.ts, формат эпохи T5-41).

Правила моста (заказ THREAD5.1 «вернуть копировалку»):
  - POS/NEG — плоская однострочная форма (клипборд-канон прилавка:
    перенос-обёртка склеивается пробелом, урок копировалки T5-31);
  - в файле ТОЛЬКО заголовки слотов и POS/NEG: THESIS, гэг-стек,
    advisory, «Носители концепции», gate-report и прочая служебная
    метаинформация НИКОГДА не попадают в буфер обмена;
  - у каждого слота правильные ID, персонаж, жанр и заявленный
    рейтинг — прямо из контракта;
  - экспорт повторяем: перезапуск атомарно перезаписывает мост,
    исходники V2 и исторический снимок thread5/ не трогает.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import prompt as pp  # noqa: E402

BATCH_ID = "T5-42-beta"
CONTRACT = ROOT / "batches" / BATCH_ID / "contract.json"
RUNTIME = ROOT / ".runtime-ui"
OUT = RUNTIME / "batches" / f"{BATCH_ID}.md"
# эталон сборки для tools/verify_bridge.ts (скрытый — в полки прилавка не попадает)
EXPECTED = RUNTIME / "batches" / ".t5-42-beta.expected.json"

SLOT_HEADER_RE = re.compile(r"^P(\d{2})\s*[—–-]\s*(\S[^(]*?)\s*\((.+)\)\s*$", re.M)
# служебные поля, которым в мосте не место (страховка: парсер бы их съел в POS)
FORBIDDEN_MARKERS = ("THESIS", "Гэг-стек", "Носители концепции", "advisory",
                     "GATE REPORT", "гипотеза", "HYPOthes")


def flat_neg(neg_text: str) -> str:
    """NEG в одну строку — как парсер прилавка склеивает перенос-обёртку."""
    return re.sub(r"\s*\n\s*", " ", neg_text).strip()


def build_bridge() -> tuple[str, dict]:
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    slots = contract["slots"]
    assert len(slots) == 33, f"слотов {len(slots)} — мост не строится (нужно 33)"

    lines = [
        f"# THREAD 5 — Batch {BATCH_ID} «{contract['title']}» — БАТЧ "
        f"(V2 bridge · ядро {contract['core_version']} · MODE {contract['mode']} · "
        f"стиль {contract['target_style']})",
        "",
        f"V2-партия «{contract['theme']['name']}» — экспорт ядра V2 Beta в "
        "legacy-формат прилавка: 33 слота = 21 MAIN + 3 OC CANON + 9 EXP. "
        "POS/NEG собраны из типизированных полей контракта "
        "(core.prompt.assemble_pos / assemble_neg) в однострочной форме буфера.",
        "",
    ]
    expected = {"slug": BATCH_ID, "theme": contract["title"], "slots": []}
    for s in slots:
        pos = pp.pos_text_flat(pp.assemble_pos(s["pos"]))
        neg = flat_neg(pp.assemble_neg(s["neg"],
                                      claimed_subjects=s.get("claimed_subjects")))
        assert pos.strip() and neg.strip(), f"{s['id']}: пустой POS/NEG — мост не строится"
        lines += [
            f"{s['id']} — {s['code_name']} "
            f"({s['genre']} · {s['character_name']} · {s['claim']})",
            "POS:",
            pos,
            "NEG:",
            neg,
            "",
        ]
        expected["slots"].append({
            "id": s["id"], "genre": s["genre"], "rating": s["claim"],
            "character": s["character_name"], "code_name": s["code_name"],
            "pos_flat": re.sub(r"\s+", " ", pos).strip(),
            "neg_flat": re.sub(r"\s+", " ", neg).strip(),
        })
    return "\n".join(lines) + "\n", expected


def self_check(text: str) -> list[str]:
    """Самопроверка моста: счётчики, меты, чистота буфера."""
    problems: list[str] = []
    headers = SLOT_HEADER_RE.findall(text)
    if len(headers) != 33:
        problems.append(f"заголовков слотов {len(headers)} (нужно 33)")
    if text.count("POS:\n") != 33 or text.count("NEG:\n") != 33:
        problems.append(f"полей POS {text.count('POS:')}/NEG {text.count('NEG:')} (нужно 33/33)")
    for marker in FORBIDDEN_MARKERS:
        if marker in text:
            problems.append(f"служебный маркер «{marker}» попал в мост")
    ids = [h[0] for h in headers]
    if ids and (ids[0] != "01" or ids != [f"{i:02d}" for i in range(1, len(ids) + 1)]):
        problems.append(f"последовательность ID слотов нарушена: {ids[:5]}…")
    # каждый POS/NEG — непустая строка (не столбик, не пустота)
    blocks = re.findall(r"^POS:\n(.+)\nNEG:\n(.+)$", text, re.M)
    if len(blocks) != 33:
        problems.append(f"POS/NEG-пар {len(blocks)} (нужно 33)")
    return problems


def main() -> int:
    text, expected = build_bridge()
    problems = self_check(text)
    if problems:
        for p in problems:
            print("FAIL:", p)
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".md.tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(OUT)  # атомарно: читатель никогда не видит половину файла
    # эталон для tools/verify_bridge.ts (парсер прилавка ↔ сборка V2)
    EXPECTED.write_text(json.dumps(expected, ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8", newline="\n")
    ratings: dict[str, int] = {}
    for e in expected["slots"]:
        ratings[e["rating"]] = ratings.get(e["rating"], 0) + 1
    print(f"мост: {OUT.relative_to(ROOT)} · слотов 33 · рейтинги {ratings}")
    print("POS/NEG = сборка V2 (assemble_pos/assemble_neg), однострочная форма буфера")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

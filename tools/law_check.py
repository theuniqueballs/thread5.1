#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/law_check.py — CLI LAW-гейта партии по PROMPT AUTHORING LAW
(автор 2026-12-10). Логика пяти проверок живёт в core/law.py (LAW §5:
проверки подключены к реальному build — core/batch.py прогоняет
law_report для партий post-LAW и печатает вердикт в gate-report, уровень
REPORT); этот скрипт — ручной запуск + рейтинговая таблица.

F5 (аудит 2026-12-10) исправлено против первой версии:
  - FROZEN-гард: замороженным партиям rating-table.md НЕ пишется —
    докстринг первой версии обещал «замороженные не трогаются», а main()
    безусловно писал файл (sandbox-прогон на /tmp-копии T5-43 создал
    rating-table.md внутри замороженной партии);
  - заголовок, статус и строка распределения — из данных партии (были
    захардкожены под T5-46 для ЛЮБОГО аргумента — источник подмены
    фактов);
  - LAW3 claimed-подавление — по границе слова (было: подстрока по
    str(claimed), «lamp» ⊂ «clamp» гасил реальный конфликт);
  - LAW2 non-evidence-детект — по границе слова (подстрока ловила
    «covered nipples» ⊂ «uncovered nipples»);
  - advisory заполняется с эпохой контракта (law_epoch): post-LAW партия
    проверяется пост-LAW advisory, до-LAW — legacy-путём;
  - F2 (аудит 2026-12-11): маркер разрешается реестром law_profiles
    (signals.json) — шапка печатает профиль, advisory атрибутируется
    (ключ «profile»), неизвестный id — громкий ValueError.

Запуск: python3 tools/law_check.py <batch>   (или t5.py law <batch>)
Код выхода: 0 — LAW чист, 1 — есть нарушения. Замороженные партии:
чтение контракта только, файл не пишется.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from core.batch import FROZEN            # noqa: E402 — единый реестр заморозки
from core import law                     # noqa: E402
from core import rplus_hardening as rph  # noqa: E402
from core.quality import SignalAnalyzer, resolve_law_profile  # noqa: E402


def load_contract(batch: str) -> dict:
    p = ROOT / "batches" / batch / "contract.json"
    return json.loads(p.read_text(encoding="utf-8"))


def run(batch: str, hard: bool = False) -> int:
    """LAW-проверки + рейтинговая таблица (FROZEN-гард на запись).

    hard (постмортем T5-53, 2026-12-18): включить LAW6 — жёсткое
    правило claim R+ → POS.wardrobe/weave (читай core/rplus_hardening.py);
    печатает таблицу статусов §1 по слотам claim R+.
    """
    if hard:
        os.environ["T5_RPLUS_HARD"] = "1"
    contract = load_contract(batch)
    slots = contract["slots"]
    # F2 (аудит 2026-12-11): маркер разрешается реестром law_profiles —
    # CLI печатает профиль; до-LAW партия — legacy (булево поведение)
    profile, post_law = resolve_law_profile(contract.get("law_epoch"))
    for s in slots:
        if not s.get("advisory"):
            s["advisory"] = SignalAnalyzer().analyze(
                s["pos"], post_law=post_law, profile=profile)
    report = law.law_report(contract)
    print(f"LAW-гейт {batch} (профиль: {profile or 'legacy'}): "
          + report["verdict"])
    for tag, p in report["problems"]:
        print(f"  {tag}: {p}")
    for n in report["notes"]:
        print(f"  note: {n}")
    # R+ ASSEMBLY HARDENING (постмортем T5-53, 2026-12-18): --hard —
    # прогнать жёсткое правило §1 (claim R+ → wardrobe/weave формулу)
    # на ЛЮБОЙ партии: исторические — только чтение, ничего не пишется;
    # маркер contract.rplus_hardening включает LAW6 в build будущих партий
    if hard:
        rows = rph.hardening_table(slots)
        print(f"\nR+ HARDENING (§1: open/bare upper + carrier covering nipples) — "
              f"{len(rows)} слотов claim R+:")
        for r in rows:
            print(f"  {r['id']} [{r['genre']}] {r['status']:16s} "
                  f"advisory {r['advisory']}")
        ok = sum(1 for r in rows if r["status"] == "ok")
        print(f"  формула §1 на месте: {ok}/{len(rows)}; провал — либо "
              "claim↓ до R/PG-13, либо дописать wardrobe "
              "(data/rplus-pos-templates.json)")
    if batch in FROZEN:
        print("рейтинговая таблица НЕ пишется: партия заморожена "
              "(FROZEN-гард — чтение контракта только; F5 аудита 2026-12-10)")
        return 1 if report["problems"] else 0
    out = ROOT / "batches" / batch / "rating-table.md"
    # F1 (аудит 2026-12-11): evidence-колонка таблицы считается в эпохе
    # контракта — та же эпоха, что у LAW-проверок и advisory выше;
    # LAW-2 (директива 2026-12-11): таблица калибровки несёт лейблы
    # семей полов (pantyline под LAW-2 не существует)
    out.write_text(law.rating_table(contract, post_law=post_law,
                                    profile=profile),
                   encoding="utf-8", newline="\n")
    print(f"рейтинговая таблица: {out}")
    return 1 if report["problems"] else 0


def main() -> int:
    args = [a for a in sys.argv[1:] if a]
    hard = "--hard" in args
    batch = next((a for a in args if not a.startswith("--")), "T5-46")
    return run(batch, hard=hard)


if __name__ == "__main__":
    raise SystemExit(main())

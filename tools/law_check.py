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
from core.prompt_prep import prepare_contract  # noqa: E402 — H1: единый подготовительный слой

# Исторические партии с АКТИВНЫМИ wiring-маркерами (visual_recipe_apply /
# species_pos_wiring): подготовленный вход отличается от raw контракта на
# диске, потому запись rating-table.md перегенерировала бы ИСТОРИЧЕСКИЙ
# артефакт. CORE HARDENING бриф §2.2-4: файлы T5-56 не меняются —
# рейтинг-таблица для этих партий НЕ пишется (как FROZEN), анализ —
# полный, на подготовленном входе. Список — только исторические партии;
# будущие партии сюда не попадают.
NO_RATING_TABLE_WRITE = {"T5-56"}


def load_contract(batch: str) -> dict:
    p = ROOT / "batches" / batch / "contract.json"
    return json.loads(p.read_text(encoding="utf-8"))


def run(batch: str, check_only: bool = False) -> int:
    """Пять LAW-проверок + рейтинговая таблица (FROZEN-гард на запись).

    CORE HARDENING H1 (2026-12-21): анализ идёт на ПОДГОТОВЛЕННОМ контракте
    — тот же единый слой core/prompt_prep.prepare_contract, что и build
    (wiring рецепта/Species по маркерам — ровно один раз, финальные
    POS/NEG/advisory идентичны build-эпохе; расхождение «CLI на raw vs
    build на подготовленном» закрыто архитектурно).

    check_only (--check-only / --no-write): подготовка + LAW + печать —
    БЕЗ записи rating-table.md и любых других production-файлов.
    Default (без флага) — прежний workflow записи таблицы для
    незамороженных партий (совместимость не сломана); исторические
    wiring-партии из NO_RATING_TABLE_WRITE и FROZEN таблицу не пишут.
    """
    contract = load_contract(batch)
    prep = prepare_contract(contract, batch_id=batch,
                            frozen=batch in FROZEN)
    prepared = prep["contract"]
    profile, post_law = prep["profile"], prep["post_law"]
    report = law.law_report(prepared)
    print(f"LAW-гейт {batch} (профиль: {profile or 'legacy'}): "
          + report["verdict"])
    for tag, p in report["problems"]:
        print(f"  {tag}: {p}")
    for n in report["notes"]:
        print(f"  note: {n}")
    if batch in FROZEN:
        print("рейтинговая таблица НЕ пишется: партия заморожена "
              "(FROZEN-гард — чтение контракта только; F5 аудита 2026-12-10)")
        return 1 if report["problems"] else 0
    if check_only:
        print("рейтинговая таблица НЕ пишется: --check-only (read-only "
              "режим, H1; подготовка на копии — production-файлы не тронуты)")
        return 1 if report["problems"] else 0
    if batch in NO_RATING_TABLE_WRITE:
        print("рейтинговая таблица НЕ пишется: историческая wiring-партия "
              f"({', '.join(sorted(NO_RATING_TABLE_WRITE))}) — артефакт "
              "не перегенерируется (CORE HARDENING §2.2-4); анализ — на "
              "подготовленном входе")
        return 1 if report["problems"] else 0
    out = ROOT / "batches" / batch / "rating-table.md"
    # F1 (аудит 2026-12-11): evidence-колонка таблицы считается в эпохе
    # контракта — та же эпоха, что у LAW-проверок и advisory выше;
    # LAW-2 (директива 2026-12-11): таблица калибровки несёт лейблы
    # семей полов (pantyline под LAW-2 не существует)
    out.write_text(law.rating_table(prepared, post_law=post_law,
                                    profile=profile),
                   encoding="utf-8", newline="\n")
    print(f"рейтинговая таблица: {out}")
    return 1 if report["problems"] else 0


def main() -> int:
    # --hard (постмортем T5-53): диагностический прогон LAW6 (R+ ASSEMBLY
    # HARDENING) на любой партии — тот же гейт, что у contract-маркера
    # rplus_hardening, но через env; замороженные партии — только чтение.
    # --check-only / --no-write (CORE HARDENING H1): read-only прогон —
    # подготовка + LAW, без записи rating-table.md.
    if "--hard" in sys.argv:
        os.environ["T5_RPLUS_HARD"] = "1"
    check_only = any(a in ("--check-only", "--no-write")
                     for a in sys.argv)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    batch = args[0] if args else "T5-46"
    return run(batch, check_only=check_only)


if __name__ == "__main__":
    raise SystemExit(main())

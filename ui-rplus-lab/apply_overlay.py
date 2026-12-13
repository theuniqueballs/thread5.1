#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui-rplus-lab/apply_overlay.py — оверлей R+ CALIBRATION LAB в прилавок.

Директива автора 2026-12-13 («BUILD: R+ CALIBRATION LAB»): новый раздел
интерфейса интегрируется в приложение прилавка. Исторический снимок
thread5/ READ ONLY — его исходники не редактируются. Вместо этого:

  1. АДДИТИВНЫЕ ФАЙЛЫ (rplus-view.tsx, api-роуты) копируются из репо-оверлея
     ui-rplus-lab/src/ в runtime-копию приложения .runtime-ui-app/ —
     новых путей в снимке не появляется, меняется только копия;
  2. НАВИГАЦИОННЫЙ ПАТЧ: в .runtime-ui-app/src/app/page.tsx вносятся
     минимальные правки (type Tab, hash-парсер, порядок клавиш 1–9,
     TAB_ACCENT, массив tabs, рендер-свитч, импорты) — таб «R+ ЛАБ».
     Патч маркер-защищён (RPLUS_LAB_OVERLAY): повторное применение — no-op;
     пропавший якорь — громкая ошибка, тихой порчи нет.

Вызывается из tools/run_ui.sh на каждом сетапе (идемпотентно). Снимок
thread5/ не открывается на запись. Секретов не хранит.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

MARKER = "RPLUS_LAB_OVERLAY"

# (якорь, замена) — все якоря обязаны существовать в немодифицированном
# page.tsx снимка; при расхождении версии снимка скрипт падает громко.
PAGE_PATCHES: list[tuple[str, str]] = [
    (
        "import { QuizView } from '@/components/t5/quiz-view';",
        "import { QuizView } from '@/components/t5/quiz-view';\n"
        "// RPLUS_LAB_OVERLAY: лаборатория калибровки (ADDENDUM 2026-12-13)\n"
        "import { RplusView } from '@/components/t5/rplus-view';",
    ),
    (
        "type Tab = 'batches' | 'special' | 'inbox' | 'docs' | 'oracle' | 'forge' | 'quiz' | 'sok';",
        "type Tab = 'batches' | 'special' | 'inbox' | 'docs' | 'oracle' | 'forge' | 'quiz' | 'sok' | 'rplus';",
    ),
    (
        "  quiz: 'var(--t5-quiz)',\n  sok: 'var(--t5-orange)',\n};",
        "  quiz: 'var(--t5-quiz)',\n  sok: 'var(--t5-orange)',\n"
        "  rplus: 'var(--t5-accent)',\n};",
    ),
    (
        "  if (raw === 'sok') return { tab: 'sok', view: { kind: 'list' }, doc: DEFAULT_DOC };",
        "  if (raw === 'sok') return { tab: 'sok', view: { kind: 'list' }, doc: DEFAULT_DOC };\n"
        "  if (raw === 'rplus') return { tab: 'rplus', view: { kind: 'list' }, doc: DEFAULT_DOC };",
    ),
    (
        "      if (/^[1-8]$/.test(e.key)) {",
        "      if (/^[1-9]$/.test(e.key)) {",
    ),
    (
        "        const order: Tab[] = ['batches', 'special', 'inbox', 'docs', 'oracle', 'forge', 'quiz', 'sok'];",
        "        const order: Tab[] = ['batches', 'special', 'inbox', 'docs', 'oracle', 'forge', 'quiz', 'sok', 'rplus'];",
    ),
    (
        "    { id: 'sok', label: 'СОК', icon: <Flame className=\"size-4\" /> },\n  ];",
        "    { id: 'sok', label: 'СОК', icon: <Flame className=\"size-4\" /> },\n"
        "    { id: 'rplus', label: 'R+ ЛАБ', icon: <FlaskConical className=\"size-4\" /> },\n  ];",
    ),
    (
        "        {tab === 'quiz' && <QuizView />}",
        "        {tab === 'quiz' && <QuizView />}\n"
        "        {tab === 'rplus' && <RplusView />}",
    ),
    (
        "import { Anvil, ArrowUpRight, BookOpenText, ClipboardList, Flame, Gift, Inbox, Layers, RefreshCw, Search, Sparkles, Wand2 } from 'lucide-react';",
        "import { Anvil, ArrowUpRight, BookOpenText, ClipboardList, Flame, FlaskConical, Gift, Inbox, Layers, RefreshCw, Search, Sparkles, Wand2 } from 'lucide-react';",
    ),
    (
        "клавиши: 1–8 разделы",
        "клавиши: 1–9 разделы",
    ),
]


def apply(app: Path, root: Path) -> int:
    overlay = root / "ui-rplus-lab"
    src = overlay / "src"

    # 1) аддитивные файлы — копия поверх runtime-приложения.
    # ВАЖНО: оверлей-каталог ui-rplus-lab/src/** зеркалит app/src/**
    # (прилавок — Next-приложение с src/-конвенцией); копируем именно в
    # $APP/src/**, иначе Next подхватит корневой app/ и заглушит src/app.
    copied = 0
    for f in sorted(src.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(src)
        dst = app / "src" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists() or dst.read_bytes() != f.read_bytes():
            shutil.copy2(f, dst)
            copied += 1

    # 2) нав-патч page.tsx (маркер-защищён, идемпотентен)
    page = app / "src" / "app" / "page.tsx"
    if not page.exists():
        print(f"✗ нет {page} — runtime-копия приложения не развёрнута")
        return 1
    text = page.read_text(encoding="utf-8")
    if MARKER in text:
        print("── page.tsx: маркер оверлея уже стоит — патч пропущен (идемпотентно)")
    else:
        missing = [a for a, _b in PAGE_PATCHES if a not in text]
        if missing:
            print("✗ PAGE-PATCH FAIL: якоря не найдены в page.tsx (версия снимка иная?)")
            for a in missing:
                print("   пропал якорь:", a[:80])
            return 1
        for anchor, replacement in PAGE_PATCHES:
            if text.count(anchor) != 1:
                print(f"✗ якорь неуникален ({text.count(anchor)}×): {anchor[:60]}")
                return 1
            text = text.replace(anchor, replacement, 1)
        page.write_text(text, encoding="utf-8")
        print(f"── page.tsx: нав-патч применён ({len(PAGE_PATCHES)} вставок, таб «R+ ЛАБ»)")

    print(f"── оверлей применён: {copied} файлов скопировано (аддитивно, снимок thread5/ не тронут)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--app", required=True, help="runtime-копия приложения (.runtime-ui-app)")
    ap.add_argument("--root", required=True, help="корень репо THREAD5.1 (V2)")
    args = ap.parse_args()
    app, root = Path(args.app), Path(args.root)
    if not (root / "V2-STATE.json").exists():
        print("✗ ПРЕФЛАЙТ V2: нет V2-STATE.json — оверлей применяется только в рабочей зоне V2")
        return 1
    return apply(app, root)


if __name__ == "__main__":
    raise SystemExit(main())

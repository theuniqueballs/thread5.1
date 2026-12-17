#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui-control-room/apply_overlay.py — оверлей ревизии прилавка CONTROL ROOM.

Директива ILON §5 (2026-12-17): «UI Control Room полная ревизия —
красота + эргономика + сохранение всех старых функций + семантическая
новая структура». Исторический снимок thread5/ READ ONLY — исходники
не редактируются. Механизм — как у оверлеев R+ Lab / SFW-алфавита:

  1. АДДИТИВНО: ui-control-room/src/app/control-room.css копируется в
     runtime-копию .runtime-ui-app/src/app/ (стили ревизии: скок-ссылка,
     подчёркивание таба, фокус-полировка, reduced-motion, печать);
  2. ЗАМЕНА page.tsx: ревизия (семантические лендмарки: skip-link,
     main#t5-main, section per таб, полка-список ul/li, role=status,
     ScrollTop, «/» в поиск, aria-keyshortcuts) УЖЕ несёт интеграцию
     R+ LAB (RPLUS_LAB_OVERLAY-маркер и все правки лаборатории) —
     поэтому оверлей R+ Lab, применённый ранее в том же сетапе,
     остаётся нетронутым, а на следующих сетапах видит свой маркер
     и пропускает патч. Замена маркер-защищена (CONTROL_ROOM_OVERLAY):
     повторное применение — no-op; пропавший целевой page.tsx —
     громкая ошибка, тихой порчи нет.

Вызывается из tools/run_ui.sh (шаг 2.7) на каждом сетапе — идемпотентно.
Снимок thread5/ не открывается на запись. Секретов не хранит.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

MARKER = "CONTROL_ROOM_OVERLAY"
RPLUS_MARKER = "RPLUS_LAB_OVERLAY"


def apply(app: Path, root: Path) -> int:
    overlay = root / "ui-control-room"
    src = overlay / "src" / "app"

    # 0) префлайт: runtime-копия развёрнута, целевой page.tsx на месте
    page = app / "src" / "app" / "page.tsx"
    if not page.exists():
        print(f"✗ нет {page} — runtime-копия приложения не развёрнута")
        return 1
    text = page.read_text(encoding="utf-8")

    # 1) аддитивные стили: копия поверх runtime-приложения (идемпотентно)
    css_src = src / "control-room.css"
    if not css_src.exists():
        print(f"✗ нет {css_src} — оверлей повреждён")
        return 1
    css_dst = app / "src" / "app" / "control-room.css"
    copied = 0
    css_dst.parent.mkdir(parents=True, exist_ok=True)
    if not css_dst.exists() or css_dst.read_bytes() != css_src.read_bytes():
        shutil.copy2(css_src, css_dst)
        copied += 1

    # 2) замена page.tsx ревизией — маркер-защищена, идемпотентна
    if MARKER in text:
        # ревизия уже стоит: стили доехали? css импортируется ревизией —
        # просто сверяем, что файл стилей на месте (скопирован выше)
        print("── page.tsx: маркер CONTROL_ROOM_OVERLAY уже стоит — замена пропущена (идемпотентно)")
        if RPLUS_MARKER not in text:
            print("✗ КОНТРОЛЬ: ревизия несёт интеграцию R+ LAB (RPLUS_LAB_OVERLAY) — маркер не найден")
            return 1
        print(f"── оверлей применён: {copied} файлов скопировано (аддитивно, снимок thread5/ не тронут)")
        return 0

    # ревизия не стоит:page.tsx обязан быть немодифицированным снимком ИЛИ
    # страницей с уже применённым R+ LAB-патчем — обе ситуации легальны;
    # громкая ошибка только при неизвестной версии (нет якорей снимка).
    anchors = [
        "type Tab = 'batches' | 'special' | 'inbox' | 'docs' | 'oracle' | 'forge' | 'quiz' | 'sok'",
        "const DEFAULT_DOC = 'LAWS';",
        "export default function Home() {",
    ]
    missing = [a for a in anchors if a not in text]
    if missing:
        print("✗ PAGE-REPLACE FAIL: якоря снимка не найдены в page.tsx (версия иная?) — тихой порчи нет")
        for a in missing:
            print("   пропал якорь:", a[:80])
        return 1

    revised = (src / "page.tsx").read_text(encoding="utf-8")
    # ревизия обязана сохранять функции снимка — контрольный чекап списков
    must_keep = [
        "<BatchView", "<CommandPalette", "<ForgeView", "<InboxView ",
        "<OraclePanel", "<QuizView ", "<SokView ", "<RplusView ",
        "<Garland", "<MiniTree", "<FartBadge", "<GoldenThread",
        "<LongPressable", "<SoundToggle", "useKonami(", "startDisco(",
        "burstConfetti(", "fartAt(", "parseHash()", "syncHash(",
        "'rplus'", "'sok'", "'quiz'", "'forge'", "'oracle'", "'docs'",
        "'inbox'", "'special'", "'batches'",
    ]
    gone = [m for m in must_keep if m not in revised]
    if gone:
        print("✗ КОНТРОЛЬ: ревизия потеряла функции прилавка — откат, тихой порчи нет")
        for m in gone:
            print("   потеряно:", m)
        return 1
    if RPLUS_MARKER not in revised:
        print("✗ КОНТРОЛЬ: ревизия обязана нести интеграцию R+ LAB (RPLUS_LAB_OVERLAY)")
        return 1

    page.write_text(revised, encoding="utf-8")
    print(f"── page.tsx: ревизия CONTROL ROOM применена (семантика/красота/эргономика; {copied + 1} файлов)")
    print("── оверлей применён аддитивно: снимок thread5/ не тронут")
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

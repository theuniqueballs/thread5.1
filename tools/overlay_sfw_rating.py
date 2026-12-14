#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/overlay_sfw_rating.py — SFW-алфавит рейтингов прилавка (доставка
T5-50 «NIGHT CITY STORIES», 2026-12-14).

T5-50 — первая V2-партия с честными SFW-слотами (6 шт.: три обязательных
MELANCHOLY и тихие NICHE-сцены; тир 0–5 по core/quality.py SignalAnalyzer).
Алфавит парсера прилавка эпохи V1 (PG-13/R/R+/X/XXX) SFW не знал: бейдж
рейтинга молча пропадал бы, а паритет моста (tools/verify_bridge.ts) падал
бы на rating null ≠ SFW.

Снимок thread5/ — READ ONLY (канон tools/run_ui.sh): править его парсер
нельзя. Механизм — оверлей R+ Lab (ui-rplus-lab/apply_overlay.py,
ADDENDUM 2026-12-13): аддитивный патч RUNTIME-КОПИИ приложения
(.runtime-ui-app/, gitignored), применяется лаунчером на каждом запуске
(tools/run_ui.sh, этап 2.6) — переживает пересоздание runtime-копии
(рестарты песочницы) и не трогает снимок.

Патчит (аддитивно, в runtime-копии):
  1. src/lib/t5/parse.ts — RATING_RE += SFW (мета слота парсится, бейдж
     рейтинга доезжает);
  2. src/components/t5/bits.tsx — RATING_STYLES['SFW'] = mint (тихие
     безопасные сцены; отличим от нейтрального PG-13, не задевает
     розовую шкалу R/R+/красную X).

Идемпотентен: повторный запуск ничего не меняет (skip по маркеру).
Паттерн-якорь не найден — громкий FAIL с путём и ожидаемой строкой
(не прятать ошибку; снимок мог задрейфовать — решает инженер).

Запуск: python3 tools/overlay_sfw_rating.py --app .runtime-ui-app
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

# --- точные якоря патча (документированные строки парсера/бейджей) --------
PARSE_ANCHOR_OLD = "const RATING_RE = /^(PG-13|R\\+|R|X|XXX)$/u;"
PARSE_ANCHOR_NEW = "const RATING_RE = /^(SFW|PG-13|R\\+|R|X|XXX)$/u;"
PARSE_PATH = "src/lib/t5/parse.ts"

BITS_ANCHOR = "const RATING_STYLES: Record<string, string> = {"
BITS_ENTRY = "  'SFW': 't5-badge--mint',"
BITS_PATH = "src/components/t5/bits.tsx"


def _patch_file(app: Path, rel: str, marker: str, apply_fn) -> bool:
    """Возвращает True, если файл был изменён этим запуском."""
    target = app / rel
    if not target.exists():
        print(f"FAIL: нет {target} — runtime-копия приложения не развёрнута?")
        return False
    text = target.read_text(encoding="utf-8")
    new_text, note = apply_fn(text)
    if note.startswith("FAIL"):
        print(f"FAIL: {target}: {note}")
        return False
    if new_text is None:
        print(f"── {target.name}: {note}")
        return True
    target.write_text(new_text, encoding="utf-8", newline="\n")
    print(f"── {target.name}: {note}")
    return True


def _patch_parse(text: str):
    if PARSE_ANCHOR_NEW in text:
        return None, "SFW уже в RATING_RE (пропускаю)"
    if PARSE_ANCHOR_OLD not in text:
        return None, ("FAIL: якорь RATING_RE не найден — парсер задрейфовал "
                      f"от документа; жду: {PARSE_ANCHOR_OLD!r}")
    return text.replace(PARSE_ANCHOR_OLD, PARSE_ANCHOR_NEW, 1), \
        f"RATING_RE: += SFW ({PARSE_ANCHOR_OLD} → {PARSE_ANCHOR_NEW})"


def _patch_bits(text: str):
    if "'SFW': 't5-badge--mint'" in text:
        return None, "SFW уже в RATING_STYLES (пропускаю)"
    if BITS_ANCHOR not in text:
        return None, ("FAIL: якорь RATING_STYLES не найден — bits.tsx "
                      f"задрейфовал; жду: {BITS_ANCHOR!r}")
    insert = BITS_ANCHOR + "\n" + BITS_ENTRY
    return text.replace(BITS_ANCHOR, insert, 1), \
        f"RATING_STYLES: += 'SFW': 't5-badge--mint' (mint — тихие сцены)"


def main() -> int:
    ap = argparse.ArgumentParser(
        description="SFW-оверлей прилавка (runtime-копия; снимок READ ONLY)")
    ap.add_argument("--app", default=".runtime-ui-app",
                    help="корень runtime-копии приложения (по умолчанию "
                         ".runtime-ui-app)")
    args = ap.parse_args()
    app = Path(args.app).resolve()
    if not app.is_dir():
        print(f"FAIL: нет каталога {app} — сначала разверни runtime-копию "
              "(tools/run_ui.sh этап 2)")
        return 1
    ok = _patch_file(app, PARSE_PATH, PARSE_ANCHOR_NEW, _patch_parse)
    ok = _patch_file(app, BITS_PATH, BITS_ENTRY, _patch_bits) and ok
    if not ok:
        print("✗ SFW-оверлей не применился — запуск остановлен (не прятать "
              "ошибку; якоря и причина выше)")
        return 1
    print("── SFW-оверлей: OK (runtime-копия; снимок thread5/ не тронут)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

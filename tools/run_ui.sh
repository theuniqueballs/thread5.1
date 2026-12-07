#!/usr/bin/env bash
# tools/run_ui.sh — THREAD5.1: старый прилавок + V2-мост (2026-12-06).
#
# Один воспроизводимый запуск:
#   1. собрать runtime-дерево .runtime-ui/ (read-only симлинки в исторический
#      снимок thread5/ + записываемые копии verdicts/quiz + inbox);
#   2. экспортировать V2-партию T5-42-beta в legacy-мост (export_v2_ui.py);
#   3. проверить паритет моста настоящим парсером прилавка (verify_bridge.ts);
#   4. поднять старое Next-приложение с T5_ROOT=.runtime-ui на порту 3000.
#
# Исторический снимок thread5/ не изменяется: новые вердикты и ответы квизов
# пишутся в .runtime-ui (записываемые копии), старые данные подключены
# read-only симлинками. Секретов скрипт не хранит.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SNAP="$ROOT/thread5"           # исторический снимок V1 (read-only)
RUNTIME="$ROOT/.runtime-ui"    # runtime-дерево прилавка (gitignored)
PORT="${T5_UI_PORT:-3000}"

# --- 1. runtime-дерево ----------------------------------------------------
mkdir -p "$RUNTIME/batches" "$RUNTIME/inbox"

# read-only каталоги: симлинки на снимок
for d in special docs specs sok bot-forge; do
  [ -d "$SNAP/$d" ] || { echo "✗ в снимке нет $d/"; exit 1; }
  ln -sfn "$SNAP/$d" "$RUNTIME/$d"
done

# полка партий: старые партии — посимвольные read-only симлинки
# (T5-*.md без gate-report; директории и служебные файлы прилавок не читает)
for f in "$SNAP"/batches/T5-*.md; do
  base="$(basename "$f")"
  case "$base" in
    *.gate-report.md) continue ;;
  esac
  ln -sfn "$f" "$RUNTIME/batches/$base"
done

# записываемые каталоги прилавка: копии (вердикты, ответы квизов — в runtime)
if [ -d "$SNAP/verdicts" ] && [ ! -d "$RUNTIME/verdicts" ]; then
  cp -R "$SNAP/verdicts" "$RUNTIME/verdicts"
fi
if [ -d "$SNAP/quiz" ] && [ ! -d "$RUNTIME/quiz" ]; then
  cp -R "$SNAP/quiz" "$RUNTIME/quiz"
fi

# --- 2. V2-мост + паритет -------------------------------------------------
# NIGHT SHIFT 2.0 (2026-12-07): мост параметризован и несёт полную мету
# таксономии прилавка (жанр/рейтинг/поза/Y/палитра/⚗); экспорт и паритет —
# для обеих партий V2 (замороженная T5-42-beta + релизная T5-43).
for BATCH in T5-42-beta T5-43; do
  python3 "$ROOT/tools/export_v2_ui.py" "$BATCH"
  bun "$ROOT/tools/verify_bridge.ts" "$BATCH"
done

# --- 3. зависимости старого приложения ------------------------------------
cd "$SNAP"
if [ ! -d node_modules ]; then
  bun install --frozen-lockfile
fi

# --- 4. запуск прилавка на runtime-дереве ---------------------------------
export T5_ROOT="$RUNTIME"
echo "── прилавок: http://localhost:$PORT · T5_ROOT=$RUNTIME"
exec bun run dev

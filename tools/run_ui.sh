#!/usr/bin/env bash
# tools/run_ui.sh — THREAD5.1 FLASH: лаунчер прилавка (лёгкая версия).
#
# Одиночная раскладка FLASH: исходники приложения и контент живут в КОРНЕ
# репо (src/, batches/, special/, specs/, docs/, rplus-calibration/…) —
# резолвер данных store.ts видит batches/ в cwd и берёт T5_ROOT = корень.
# Runtime-копия, симлинки и экспорт V2-моста НЕ нужны: снимка V1 во Flash
# нет, оверлеи прилавка (R+ LAB, SFW-алфавит, суффиксные batch_id, CONTROL
# ROOM) уже запечены в исходники при сборке ветки (Stage A).
#
# Порт по умолчанию 3001 (v2-beta прилавок живёт на 3000; T5_UI_PORT можно
# переопределить). Секретов скрипт не хранит.
#
#   tools/run_ui.sh                # прилавок на :3001
#   T5_UI_PORT=3100 tools/run_ui.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
MARKER="$ROOT/FLASH-STATE.json"
PORT="${T5_UI_PORT:-3001}"

# --- префлайт FLASH ---
if [ ! -f "$MARKER" ]; then
  echo "✗ ПРЕФЛАЙТ FLASH: нет $MARKER — это не рабочая зона THREAD5.1 FLASH."
  echo "  Рабочая зона: theuniqueballs/thread5.1, ветка flash/5.1."
  exit 1
fi
if [ ! -d "$ROOT/batches" ] || [ ! -d "$ROOT/src" ]; then
  echo "✗ ПРЕФЛАЙТ FLASH: нет batches/ или src/ в корне — дерево неполное."
  exit 1
fi

# --- зависимости (ставятся один раз; bun.lock — от исходников приложения) ---
cd "$ROOT"
if [ ! -d node_modules ]; then
  echo "── ставлю зависимости (bun install --frozen-lockfile) — только один раз"
  bun install --frozen-lockfile || {
    echo "✗ bun install не прошёл (нет сети?). node_modules обязателен для запуска."
    exit 1
  }
fi

echo "── FLASH прилавок: http://localhost:$PORT · T5_ROOT=$ROOT"
echo "── знания: docs/ · лаборатория: rplus-calibration/ · префлайт пакета: python3 tools/preflight.py"
exec bun run dev

#!/usr/bin/env bash
# tools/run_ui.sh — THREAD5.1: прилавок + V2-мост (v2, дневной приказ 2026-12-08).
#
# Один воспроизводимый запуск:
#   1. runtime-дерево ДАННЫХ .runtime-ui/ (read-only симлинки в исторический
#      снимок thread5/ + записываемые копии verdicts/quiz + inbox);
#   2. экспорт V2-партий в legacy-мост (export_v2_ui.py) — СПИСОК ПАРТИЙ
#      ПАРАМЕТРИЗОВАН: аргументы скрипта или T5_BATCHES (по умолчанию все
#      активные); никаких навечно зашитых T5-42/T5-43 (приказ 2026-12-08);
#   3. паритет моста настоящим парсером прилавка (verify_bridge.ts);
#   4. изолированная RUNTIME-КОПИЯ приложения в .runtime-ui-app/ — ВНЕ
#      исторического thread5/, под git ignore: зависимости ставятся ТОЛЬКО
#      в копию, снимок V1 не изменяется (READ ONLY);
#   5. запуск прилавка на runtime-дереве данных (T5_ROOT=.runtime-ui).
#
# Исторический снимок thread5/ не изменяется никогда: ни зависимостей, ни
# исходников. Секретов скрипт не хранит.
#
# Примеры:
#   tools/run_ui.sh                      # активные партии: T5-42-beta T5-43 T5-44
#   tools/run_ui.sh T5-44                # только T5-44
#   T5_BATCHES="T5-44" tools/run_ui.sh   # то же через окружение
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SNAP="$ROOT/thread5"              # исторический снимок V1 (READ ONLY)
RUNTIME="$ROOT/.runtime-ui"       # runtime-дерево данных прилавка (gitignored)
APP="$ROOT/.runtime-ui-app"       # изолированная runtime-копия приложения (gitignored)
PORT="${T5_UI_PORT:-3000}"

# активные партии V2: аргументы > T5_BATCHES > дефолт (все выпущенные)
BATCHES=()
if [ $# -gt 0 ]; then
  BATCHES=("$@")
elif [ -n "${T5_BATCHES:-}" ]; then
  read -ra BATCHES <<< "$T5_BATCHES"
fi
if [ ${#BATCHES[@]} -eq 0 ]; then
  BATCHES=(T5-42-beta T5-43 T5-44)
fi

# --- 1. runtime-дерево данных ---------------------------------------------
mkdir -p "$RUNTIME/batches" "$RUNTIME/inbox"

# read-only каталоги: симлинки на снимок
for d in special docs specs sok bot-forge; do
  # bot-forge: с 237f082 (2026-12-08) рабочая зона кузницы живёт в КОРНЕ репо
  # (bot-forge/bots/B-10-ana v2.1 + B-11-doe v1.1 и дальше); thread5/bot-forge —
  # исторический READ-ONLY снимок. Прилавок показывает рабочую зону, снимок —
  # только фолбэк, если корневой зоны нет.
  SRC="$SNAP/$d"
  if [ "$d" = bot-forge ] && [ -d "$ROOT/bot-forge/bots" ]; then
    SRC="$ROOT/bot-forge"
  fi
  [ -d "$SRC" ] || { echo "✗ нет $SRC"; exit 1; }
  ln -sfn "$SRC" "$RUNTIME/$d"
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

# --- 2. V2-мост + паритет (параметризованный список партий) ---------------
for BATCH in "${BATCHES[@]}"; do
  python3 "$ROOT/tools/export_v2_ui.py" "$BATCH"
  bun "$ROOT/tools/verify_bridge.ts" "$BATCH"
done

# --- 3. изолированная runtime-копия приложения (thread5/ — READ ONLY) -----
# Копия создаётся один раз; обновление исходников снимка — осознанным
# пересозданием: rm -rf .runtime-ui-app
if [ ! -d "$APP/src" ]; then
  echo "── разворачиваю runtime-копию приложения: $APP (thread5/ не трогаю)"
  mkdir -p "$APP"
  (cd "$SNAP" && tar -cf - --exclude=node_modules --exclude=.next \
     --exclude=dev.log --exclude=server.log .) | (cd "$APP" && tar -xf -)
fi
cd "$APP"
if [ ! -d node_modules ]; then
  echo "── ставлю зависимости ТОЛЬКО в runtime-копию ($APP)"
  bun install --frozen-lockfile
fi

# --- 4. запуск прилавка на runtime-дереве данных ---------------------------
export T5_ROOT="$RUNTIME"
echo "── прилавок: http://localhost:$PORT · T5_ROOT=$RUNTIME · партии: ${BATCHES[*]}"
echo "── приложение: $APP (изолированная копия; thread5/ — READ ONLY)"
if [ -n "${T5_UI_SETUP_ONLY:-}" ]; then
  # подготовка без блокирующего запуска: сервер поднимают отдельно, например
  #   cd .runtime-ui-app && T5_ROOT=$PWD/.runtime-ui nohup bun run dev &
  echo "── T5_UI_SETUP_ONLY: подготовка завершена, сервер не поднимаю"
  exit 0
fi
exec bun run dev

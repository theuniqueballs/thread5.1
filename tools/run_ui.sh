#!/usr/bin/env bash
# tools/run_ui.sh — THREAD5.1: прилавок + V2-мост (v3, ADDENDUM дневной смены
# 2026-12-09: жёсткое разделение V1/V2).
#
# Один воспроизводимый запуск:
#   0. ПРЕФЛАЙТ V2: маркер рабочей зоны V2-STATE.json в корне (машинная
#      проверка версии проекта) + рабочая зона bot-forge/ обязана
#      существовать — ФОЛЛБЭКА НА СНАМОК V1 НЕТ (ADDENDUM 2026-12-09:
#      отсутствие V2 = громкая ошибка, а не тихий показ старых данных);
#   1. runtime-дерево ДАННЫХ .runtime-ui/ (read-only симлинки в исторический
#      снимок thread5/ + записываемые копии verdicts/quiz + inbox);
#   2. изолированная RUNTIME-КОПИЯ приложения в .runtime-ui-app/ — ВНЕ
#      исторического thread5/, под git ignore: зависимости ставятся ТОЛЬКО
#      в копию, снимок V1 не изменяется (READ ONLY) + оверлеи копии:
#      2.5 R+ CALIBRATION LAB (ADDENDUM 2026-12-13), 2.6 SFW-алфавит
#      прилавка (доставка T5-50 2026-12-14 — первая партия с честными
#      SFW-слотами; парсер эпохи V1 SFW не знал), 2.65 порядок полки с
#      суффиксными batch_id (ночь 3.0 стадия 2, 2026-12-23), 2.7 CONTROL
#      ROOM REVISION (директива ILON §5, 2026-12-17);
#   3. экспорт V2-партий в legacy-мост (export_v2_ui.py) — СПИСОК ПАРТИЙ
#      ПАРАМЕТРИЗОВАН: аргументы скрипта или T5_BATCHES (по умолчанию —
#      партии на прилавке из V2-STATE.json, единая правда с маркером) —
#      и паритет моста настоящим парсером прилавка (verify_bridge.ts,
#      парсер RUNTIME-КОПИИ: тот же код, что крутит витрину; до доставки
#      T5-50 мост гонялся ДО развёртывания копии — SFW-слоты валидировались
#      парсером снимка без SFW и падали);
#   4. запуск прилавка на runtime-дереве данных (T5_ROOT=.runtime-ui).
#
# Исторический снимок thread5/ не изменяется никогда: ни зависимостей, ни
# исходников. Секретов скрипт не хранит.
#
# ГЛАВНЫЙ ЗАПРЕТ (ADDENDUM 2026-12-09, корень жалобы «сайт показывает
# старое»): НЕ запускать приложение изнутри thread5/ (cd thread5 && bun
# run dev). Резолвер данных приложения считает «cwd с batches/» каноничной
# раскладкой, а в снимке есть batches/ T5-01…41 — прямым запуском из
# снимка прилавок молча покажет ДАННЫЕ V1 как актуальные. Единственный
# штатный вход — этот скрипт (T5_ROOT задаётся явно). Восстановление
# контекста — ops/RECOVERY.md.
#
# Примеры:
#   tools/run_ui.sh                      # партии прилавка из V2-STATE.json
#   tools/run_ui.sh T5-44                # только T5-44
#   T5_BATCHES="T5-44" tools/run_ui.sh   # то же через окружение
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SNAP="$ROOT/thread5"              # исторический снимок V1 (READ ONLY)
RUNTIME="$ROOT/.runtime-ui"       # runtime-дерево данных прилавка (gitignored)
APP="$ROOT/.runtime-ui-app"       # изолированная runtime-копия приложения (gitignored)
MARKER="$ROOT/V2-STATE.json"      # машинный маркер рабочей зоны V2 (ADDENDUM)
PORT="${T5_UI_PORT:-3000}"

# --- 0. ПРЕФЛАЙТ V2 (ADDENDUM 2026-12-09: никакой тихой подмены версий) ----
if [ ! -f "$MARKER" ]; then
  echo "✗ ПРЕФЛАЙТ V2: нет $MARKER — это не рабочая зона THREAD5.1 (V2)."
  echo "  Если это клон/копия только со снимком thread5/ — вы находитесь в"
  echo "  V1-архиве, запускать прилавок отсюда НЕЛЬЗЯ (устаревшие данные)."
  echo "  Рабочая зона: репозиторий theuniqueballs/thread5.1, ветка v2-beta."
  exit 1
fi
if [ ! -d "$ROOT/bot-forge/bots" ]; then
  # Прежде был тихий фолбэк на снимок thread5/bot-forge (старые версии
  # ботов на прилавке). ADDENDUM 2026-12-09: фолбэк запрещён — только
  # громкая ошибка, никакой тихой подмены V1.
  echo "✗ ПРЕФЛАЙТ V2: нет рабочей зоны bot-forge/bots в корне — мост FORGE"
  echo "  прилавка читает рабочую зону V2; тихий откат на снимок thread5/"
  echo "  (устаревшие боты) удалён приказом ADDENDUM 2026-12-09."
  echo "  Проверь рабочую зону: git fetch && git pull --ff-only origin v2-beta."
  exit 1
fi
if [ "$PWD" = "$SNAP" ] || [ "$PWD" = "$ROOT/thread5" ]; then
  echo "✗ запуск изнутри снимка thread5/ — запрещено (данные V1 как актуальные)."
  exit 1
fi

# --- активные партии V2: аргументы > T5_BATCHES > V2-STATE.json ------------
BATCHES=()
if [ $# -gt 0 ]; then
  BATCHES=("$@")
elif [ -n "${T5_BATCHES:-}" ]; then
  read -ra BATCHES <<< "$T5_BATCHES"
fi
if [ ${#BATCHES[@]} -eq 0 ]; then
  # единая правда со списком партий прилавка — машинный маркер
  mapfile -t BATCHES < <(python3 - "$MARKER" <<'PY'
import json, sys
state = json.load(open(sys.argv[1], encoding="utf-8"))
print("\n".join(state["counter_batches"]))
PY
)
fi
if [ ${#BATCHES[@]} -eq 0 ]; then
  echo "✗ ПРЕФЛАЙТ V2: V2-STATE.json не задаёт counter_batches — прилавку"
  echo "  нечего экспортировать. Заполни маркер или передай партии аргументами."
  exit 1
fi

# --- 1. runtime-дерево данных ---------------------------------------------
mkdir -p "$RUNTIME/batches" "$RUNTIME/inbox"

# read-only каталоги: симлинки на снимок (архивная полка V1 — история,
# видимая на прилавке; АКТУАЛЬНЫЕ партии V2 живут только в мосте ниже).
# SPECIAL — исключение с 2026-12-09 (AUTHOR DECISIONS §6): рабочая SO-полка
# мигрировала в V2 (special/ в корне, байт-в-байт из снимка; M4 закрыт —
# новые SO не требуют правок READ-ONLY снимка); прилавок читает полку V2.
V2_SO_SHELF="$ROOT/special"
if [ ! -d "$V2_SO_SHELF" ] || [ ! -f "$V2_SO_SHELF/README.md" ]; then
  echo "✗ ПРЕФЛАЙТ V2: нет рабочей SO-полки $V2_SO_SHELF (AUTHOR DECISIONS"
  echo "  2026-12-09 §6 — миграция полки SO в V2; см. special/README.md и"
  echo "  reports/SO-SHELF-MIGRATION-2026-12-09.md)."
  exit 1
fi
for d in docs sok; do
  SRC="$SNAP/$d"
  [ -d "$SRC" ] || { echo "✗ нет $SRC"; exit 1; }
  ln -sfn "$SRC" "$RUNTIME/$d"
done
ln -sfn "$V2_SO_SHELF" "$RUNTIME/special"

# specs: реестр FORGE (forge-bridge.json) — ЖИВАЯ правда V2, живёт в
# рабочей зоне bot-forge/specs/ (ADDENDUM 2026-12-09: реестр не должен
# жить в READ-ONLY снимке); остальные спеки — симлинки на снимок.
V2_REGISTRY="$ROOT/bot-forge/specs/forge-bridge.json"
[ -f "$V2_REGISTRY" ] || {
  echo "✗ ПРЕФЛАЙТ V2: нет реестра FORGE $V2_REGISTRY (живая правда V2)."
  exit 1
}
mkdir -p "$RUNTIME/specs"
for f in "$SNAP"/specs/*; do
  base="$(basename "$f")"
  if [ "$base" = "forge-bridge.json" ]; then
    ln -sfn "$V2_REGISTRY" "$RUNTIME/specs/$base"   # V2-реестр приоритетнее
  else
    ln -sfn "$f" "$RUNTIME/specs/$base"
  fi
done

# bot-forge: рабочая зона кузницы в КОРНЕ (V2); снимок — только чтение
# истории, НЕ фолбэк (ADDENDUM 2026-12-09).
ln -sfn "$ROOT/bot-forge" "$RUNTIME/bot-forge"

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
# оверлей SO-вердиктов рабочей полки V2 (AUTHOR DECISIONS §6): исторические
# файлы идентичны снимку (не перезаписываются, cp -n), новые вердикты SO-26+
# доливаются в runtime-копию и видны прилавку
if [ -d "$V2_SO_SHELF/verdicts" ]; then
  cp -n "$V2_SO_SHELF"/verdicts/* "$RUNTIME/verdicts/" 2>/dev/null || true
fi

# --- 2. изолированная runtime-копия приложения (thread5/ — READ ONLY) -----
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

# --- 2.5 R+ CALIBRATION LAB (ADDENDUM 2026-12-13) -------------------------
# Статичный справочник лаборатории (200 техник + источники + матрица связей)
# — симлинк V2-каталога в runtime-дерево (как SO-полка; сессия автора —
# отдельный записываемый файл rplus-calibration-session.json в runtime).
# Оверлей приложения (новые страницы/роуты + нав-патч «R+ ЛАБ») —
# аддитивно в runtime-копию; снимок thread5/ READ ONLY не редактируется.
if [ -d "$ROOT/ui-rplus-lab" ] && [ -d "$ROOT/data/rplus-calibration" ]; then
  ln -sfn "$ROOT/data/rplus-calibration" "$RUNTIME/rplus-calibration"
  python3 "$ROOT/ui-rplus-lab/apply_overlay.py" --app "$APP" --root "$ROOT" || {
    echo "✗ оверлей R+ Lab не применился — запуск остановлен (не прятать ошибку)"
    exit 1
  }
fi

# --- 2.6 SFW-алфавит прилавка (доставка T5-50, 2026-12-14) ----------------
# T5-50 «NIGHT CITY STORIES» — первая V2-партия с честными SFW-слотами
# (6 шт.: три обязательных MELANCHOLY + тихие NICHE-сцены). Алфавит
# парсера эпохи V1 (PG-13/R/R+/X/XXX) SFW не знал — бейдж рейтинга молча
# пропадал бы, паритет моста падал. Оверлей аддитивно расширяет RATING_RE и
# RATING_STYLES в RUNTIME-КОПИИ (механизм — как оверлей R+ Lab 2.5);
# снимок thread5/ READ ONLY не редактируется. Идемпотентен — применяется
# на каждом запуске, переживает пересоздание runtime-копии.
python3 "$ROOT/tools/overlay_sfw_rating.py" --app "$APP" || {
  echo "✗ SFW-оверлей не применился — запуск остановлен (не прятать ошибку)"
  exit 1
}

# --- 2.65 порядок полки с суффиксными batch_id (ночь 3.0 стадия 2, 2026-12-23)
# Находка №2 аудита стадии 1 (ops/night-shift/audits/2026-12-23-post-
# integration-audit.md §3): SHELF_NUM_RE/shelfOrder снимка не терпят
# суффиксные хвосты «-SUFFIX» — T5-58-VOLT-2 вставал на полке ПЕРЕД T5-58
# (fallback localeCompare: «-» < «.») против канона _batch_sort_key
# (core/policy.py). Оверлей аддитивно расширяет SHELF_NUM_RE и shelfOrder
# в RUNTIME-КОПИИ (механизм — как SFW-оверлей 2.6); снимок thread5/
# READ ONLY не редактируется. Идемпотентен, переживает пересоздание копии.
# Регресс-тест класса: tests/test_shelf_order_suffix_2026_12_23.py.
python3 "$ROOT/tools/overlay_shelf_order.py" --app "$APP" || {
  echo "✗ SHELF-ORDER-оверлей не применился — запуск остановлен (не прятать ошибку)"
  exit 1
}

# --- 2.7 CONTROL ROOM REVISION (директива ILON §5, 2026-12-17) ------------
# Полная ревизия прилавка: семантическая структура (skip-link, main-якорь,
# section per таб, полка ul/li, role=status) + эргономика (поиск по «/»,
# ScrollTop, aria-keyshortcuts) + красота (цветное подчёркивание таба,
# фокус-полировка, reduced-motion, печать) — ВСЕ старые функции сохранены
# (контроль must_keep в скрипте). Оверлей ЗАМЕНЯЕТ page.tsx ревизией,
# которая УЖЕ несёт интеграцию R+ LAB (маркер RPLUS_LAB_OVERLAY сохранён:
# патч лаборатории выше — no-op на следующих сетапах). Снимок thread5/
# READ ONLY не редактируется; идемпотентен, переживает пересоздание копии.
python3 "$ROOT/ui-control-room/apply_overlay.py" --app "$APP" --root "$ROOT" || {
  echo "✗ CONTROL ROOM-оверлей не применился — запуск остановлен (не прятать ошибку)"
  exit 1
}

# --- 3. V2-мост + паритет (параметризованный список партий) ----------------
# Порядок с доставки T5-50 (2026-12-14): мост и паритет гоняются ПОСЛЕ
# развёртывания runtime-копии и оверлеев — verify_bridge.ts верифицирует
# мост парсером RUNTIME-КОПИИ (тот же код, что крутит витрину; SFW-алфавит
# — оверлей 2.6). Раньше мост гонялся до развёртывания копии: SFW-слоты
# T5-50 первым прохождением валидировались парсером снимка без SFW и падали.
cd "$ROOT"
for BATCH in "${BATCHES[@]}"; do
  python3 "$ROOT/tools/export_v2_ui.py" "$BATCH"
  bun "$ROOT/tools/verify_bridge.ts" "$BATCH"
done

# --- 4. запуск прилавка на runtime-дереве данных ---------------------------
cd "$APP"
export T5_ROOT="$RUNTIME"
echo "── прилавок: http://localhost:$PORT · T5_ROOT=$RUNTIME · партии: ${BATCHES[*]}"
echo "── приложение: $APP (изолированная копия; thread5/ — READ ONLY)"
echo "── V2 подтверждён: маркер $MARKER; восстановление контекста: ops/RECOVERY.md"
if [ -n "${T5_UI_SETUP_ONLY:-}" ]; then
  # подготовка без блокирующего запуска: сервер поднимают отдельно, например
  #   (из корня thread5.1):
  #   cd .runtime-ui-app && T5_ROOT=$(realpath ../.runtime-ui) nohup bun run dev &
  echo "── T5_UI_SETUP_ONLY: подготовка завершена, сервер не поднимаю"
  exit 0
fi
exec bun run dev

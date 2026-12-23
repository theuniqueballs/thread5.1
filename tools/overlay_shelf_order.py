#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/overlay_shelf_order.py — суффиксные batch_id на полке прилавка
(НОЧЬ 3.0 стадия 2/3, 2026-12-23; находка №2 аудита стадии 1
ops/night-shift/audits/2026-12-23-post-integration-audit.md §3).

Дефект: SHELF_NUM_RE снимка (эпоха V1) не терпит суффиксные хвосты
«-SUFFIX» — `^(T5|SO)-(\\d+)(R)?(?=\\.|$)` матчит «T5-58.md», но не
«T5-58-VOLT-2.md» (после \\d+ lookahead видит «-» и весь матч падает) →
shelfOrder уходит в fallback a.localeCompare(b), где «-» (U+002D) <
«.» (U+002E), и T5-58-VOLT-2 встаёт на полке ПЕРЕД T5-58 против канона
python _batch_sort_key (core/policy.py:245): T5-57 < T5-58 <
T5-58-VOLT-2 < T5-59 и T5-42-beta < T5-43. Регресс создан schema-
расширением batch_id Stage A T5-58-VOLT-2 (28d569b: ^T5-[0-9]+ →
^T5-[0-9]+(?:-[A-Z0-9-]+)?$) — python-сторона получила 8 регресс-тестов
(tests/test_batch_id_suffix_2026_12_23.py), JS-компаратор полки — нет.

Снимок thread5/ — READ ONLY (канон tools/run_ui.sh): править его
исходники нельзя. Механизм — аддитивный оверлей RUNTIME-КОПИИ
(.runtime-ui-app/, gitignored), прецеденты: tools/overlay_sfw_rating.py
(этап 2.6), ui-rplus-lab/apply_overlay.py (2.5), ui-control-room (2.7).
Применяется лаунчером на каждом запуске — переживает пересоздание
runtime-копии и не трогает снимок.

Патчит (аддитивно, в runtime-копии, src/lib/t5/store.ts):
  1. SHELF_NUM_RE — опциональная суффикс-группа (?:-([A-Za-z0-9-]+))?
     перед lookahead (номер группы не сдвигается: 1=префикс, 2=номер,
     3=R, 4=суффикс — batchKey совместим);
  2. shelfOrder — после существующего правила «T5-05R после T5-05»
     (ma[3], поведение сохранено) добавлено правило канона: голый номер
     раньше суффиксного (T5-58 < T5-58-VOLT-2); оба суффиксных —
     лексикографически существующим финальным a.localeCompare(b).

Инварианты фикса (зеркало _batch_sort_key + сохранение старого):
  T5-9 < T5-10 < T5-100 · T5-05 < T5-05R · T5-42-beta < T5-43 ·
  T5-57 < T5-58 < T5-58-VOLT-2 < T5-59 · T5/SO — как раньше.

Идемпотентен: повторный запуск ничего не меняет (skip по маркерам).
Якорь не найден — громкий FAIL с путём и ожидаемой строкой (не прятать
ошибку; снимок мог задрейфовать — решает инженер). Регресс-тест класса:
tests/test_shelf_order_suffix_2026_12_23.py (сравнение с python-каноном
через node-прогон патченного компаратора).

Запуск: python3 tools/overlay_shelf_order.py --app .runtime-ui-app
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

STORE_REL = "src/lib/t5/store.ts"

# --- точные якоря патча (документированные строки снимка store.ts) --------
REGEX_ANCHOR_OLD = (
    "const SHELF_NUM_RE = /^(T5|SO)-(\\d+)(R)?(?=\\.|$)/iu;")
REGEX_ANCHOR_NEW = (
    "const SHELF_NUM_RE = /^(T5|SO)-(\\d+)(R)?(?:-([A-Za-z0-9-]+))?(?=\\.|$)/iu;")

# строка правила R-суффикса (ma[3]) — после неё вставляется правило канона
R_TAIL_ANCHOR = ("    if (!!ma[3] !== !!mb[3]) return ma[3] ? 1 : -1; "
                 "// T5-05R после T5-05")
TAIL_INSERT = (
    "    if (!!ma[3] !== !!mb[3]) return ma[3] ? 1 : -1; // T5-05R после T5-05\n"
    "    // T5-58 < T5-58-VOLT-2 < T5-58-VOLT-3 — зеркало канона\n"
    "    // _batch_sort_key (core/policy.py): голый номер раньше суффиксного,\n"
    "    // оба суффиксных — лексикографически (финальный localeCompare)\n"
    "    const ta = (ma[3] ?? '') + (ma[4] ? `-${ma[4]}` : '');\n"
    "    const tb = (mb[3] ?? '') + (mb[4] ? `-${mb[4]}` : '');\n"
    "    if (!!ta !== !!tb) return ta ? 1 : -1;")


def _patch_store(text: str):
    """Возвращает (новый текст | None, заметка)."""
    notes = []
    changed = False
    # 1. regex
    if REGEX_ANCHOR_NEW in text:
        notes.append("SHELF_NUM_RE уже суффикс-терпимый (пропускаю)")
    elif REGEX_ANCHOR_OLD not in text:
        return None, (f"FAIL: якорь SHELF_NUM_RE не найден — store.ts "
                      f"задрейфовал от документа; жду: {REGEX_ANCHOR_OLD!r}")
    else:
        text = text.replace(REGEX_ANCHOR_OLD, REGEX_ANCHOR_NEW, 1)
        notes.append("SHELF_NUM_RE: += суффикс-группа (?:-([A-Za-z0-9-]+))?")
        changed = True
    # 2. правило канона в shelfOrder (аддитивно, после правила ma[3])
    if "const ta = (ma[3] ?? '')" in text:
        notes.append("правило суффиксов в shelfOrder уже вставлено "
                     "(пропускаю)")
    elif R_TAIL_ANCHOR not in text:
        return None, ("FAIL: якорь правила ma[3] (T5-05R после T5-05) не "
                      "найден в shelfOrder — store.ts задрейфовал; жду: "
                      f"{R_TAIL_ANCHOR!r}")
    else:
        text = text.replace(R_TAIL_ANCHOR, TAIL_INSERT, 1)
        notes.append("shelfOrder: += правило канона (голый номер раньше "
                     "суффиксного)")
        changed = True
    if not changed:
        return None, " · ".join(notes)
    return text, " · ".join(notes)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Оверлей порядка полки (runtime-копия; снимок READ ONLY)")
    ap.add_argument("--app", default=".runtime-ui-app",
                    help="корень runtime-копии приложения (по умолчанию "
                         ".runtime-ui-app)")
    args = ap.parse_args()
    app = Path(args.app).resolve()
    target = app / STORE_REL
    if not target.exists():
        print(f"FAIL: нет {target} — runtime-копия приложения не развёрнута? "
              "(tools/run_ui.sh этап 2)")
        return 1
    text = target.read_text(encoding="utf-8")
    new_text, note = _patch_store(text)
    if note.startswith("FAIL"):
        print(f"FAIL: {target}: {note}")
        return 1
    if new_text is None:
        print(f"── {target.name}: {note}")
    else:
        target.write_text(new_text, encoding="utf-8", newline="\n")
        print(f"── {target.name}: {note}")
    print("── SHELF-ORDER-оверлей: OK (runtime-копия; снимок thread5/ "
          "не тронут)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

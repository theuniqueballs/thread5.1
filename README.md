# THREAD 5.1

Новый дом проекта THREAD5 — V2 Beta (EXECUTION MODE, сборка 2026-12-06).

| Путь | Что это | Статус |
|---|---|---|
| `phase2-deliverables/` | Total System Audit 2026-12-05 + Phase II отчёты II-01…II-10 | залито 2026-12-06 |
| `thread5/` | полный исторический снимок V1 (935 файлов, манифест `SNAPSHOT-MANIFEST.txt`) | импорт 2026-12-06, read-only |
| `schemas/` · `data/` · `core/` · `tools/` · `tests/` | V2 Beta Core: персонажи, концепции, грамматика, качество, партия, LAB | сборка 2026-12-06 |
| `batches/T5-42-beta/` | первый V2-батч: DUNGEON DUNGEON · CLOCK · R+ VOLT (33 слота) | ЗАМОРОЖЕН (post-flight 2026-12-06, verify-only) |
| `batches/T5-43/` | DEEP DIVE IN THE ABYSS · CLOCK · R+ VOLT (21 MAIN из фонда + 3 OC-предложение + 9 EXP) | DRAFT — AWAITING OC APPROVAL |
| `reports/` · `ops/` | аудит каталога поз, предложение A+B · вечернее обслуживание (cron-тексты) | 2026-12-06 |
| `docs/V2-CORE.md` | компактная документация ядра (решения, конвейер, CLI) | живой |

## Быстрый старт

```bash
python3 tools/t5.py migrate && python3 tools/t5.py validate   # ядро + проекции
python3 tools/t5.py build T5-42-beta                          # заморожена: verify-only
python3 tools/t5.py build T5-43                               # DRAFT: FAIL=1 «AWAITING OC APPROVAL»
python3 -m unittest discover -s tests                         # 91 OK
```

Требование: полный срез V1 в `thread5/` (источник миграций) и Python 3.12+
(jsonschema — для контракта).

## Правила дома

- `thread5/` — история: не переписывается (AGENTS V1 №3 действует и здесь).
- Канон меняет только автор/писец по приказу; вердикты — append-only.
- Рендер автора — источник истины: requested rating / advisory / Oracle
  score не заменяют фактический тир изображения (директива 2026-12-12).
- OC Canon topics are independent from the main batch theme. — три
  индивидуальные темы OC CANON самостоятельны относительно MAIN-темы
  (контракт `oc_topics`, гейт `check_oc_topics`; ADDENDUM №6, 2026-12-12).
- Умная ротация тройки OC (директива 2026-12-12, §3): по умолчанию без
  участников предыдущей партии, предпочтение давно не появлявшимся,
  полнота канона обязательна; полный молчаливый повтор тройки не
  собирается (гейт `check_oc_trio_rotation`); явный выбор автора
  разрешает повтор (`propose_oc_trio(explicit_choices=…)` /
  `oc_canon_trio.explicit_author_repeat`).
- VOLT minimum R (директива 2026-12-12, §2): VOLT несёт явно сексуально
  заряжённое направление уровня минимум R; заявка ниже R — FAIL
  (`check_volt_minimum_rating`); фактический PG-13 у VOLT после рендера
  сохраняется и помечается VOLT_RENDER_TIER_MISMATCH, тир не поднимается
  ради статистики.
- NEG эпохи (директива 2026-12-12, §4): новые партии несут
  `neg_epoch="NEG-2"` — компактное ядро 15 юнитов глобального NEG + явные
  списки `base_units` ([] = без базы); `photorealistic` убран из
  автоматики, `3d face`/`realistic facial structure` сохранены; всё
  остальное — локальные фильтры с обоснованием; сначала ясный POS,
  негатив — второй инструмент.
- Тематическое ограничение — только по необходимости: нужное текущей теме,
  прямо запрошенное автором или требуемое подтверждённой проблемой
  рендера; никаких списков случайных «не должно попасть в кадр» объектов
  (директива 2026-12-12, §5).
- Oracle / family scores — советники (директива 2026-12-12, §6.2): ни один
  признак или набор баллов не гарантирует R+ автоматически; R+ floor —
  только tape-93 (8/8 рендер-подтверждений; LAW-2.2); возврат более
  сильных правил — по подтверждённым рендерам (carrier-in-frame,
  material classes, фактическая механика).
- Полная карта владения и решений — `docs/V2-CORE.md` и Phase II доки.

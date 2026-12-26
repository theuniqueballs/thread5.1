# THREAD5.1 FLASH

Облегчённая производственная версия THREAD5.1 («оригами»): те же рабочие
возможности — создание полноценных батчей, прилавок с карточками и
копированием POS/NEG, FORGE, Special Orders, Memory, OC Canon, R+ Lab —
при крошечной доле инфраструктуры. Собрана из v2-beta (ветка `flash/5.1`
репозитория `theuniqueballs/thread5.1`); тяжёлая инфраструктура CORE
осталась в `v2-beta`, история Git общая и не переписывалась.

- Маркер рабочей зоны: `FLASH-STATE.json` · Полная карта решений:
  `FLASH-MANIFEST.md` · Карта знаний/зависимостей: `docs/FLASH-KNOWLEDGE-MAP.md`
- Знания: `docs/` (FLASH-PRIMER, CREATIVE-PLAYBOOK, OC-CANON, NEG-BASE,
  RATING-KNOWLEDGE, RATING-RUBRIC, CALIBRATION-LAB, REFERENCE-FORMAT +
  перенесённые доки знаний V1)
- Прилавок: `bash tools/run_ui.sh` → http://localhost:3001 (порт: `T5_UI_PORT`)
- Команды (все проверены на текущем HEAD): `bun run lint` · `bun run
  typecheck` · `bun run flash:test` (bun 3 + python 45) · `bun run
  flash:preflight` · `bun run flash:doctor` (вес/секреты/гигиена) · `bun run
  flash:checksums` (immutable-байты) · `bun run flash:oc-audit` (32/32) ·
  `bun run flash:crosswalk` (310/310)
- Выбор данных для POS: `python3 tools/lookup.py` (palette/pose/camera/
  carrier, search, random, compatible) · Отчёт рефайна:
  `docs/FLASH-REFINE-REPORT.md`
- Полка: `batches/` (**FLASH-B02 «ROUGH TRADE» — второй производственный FLASH-батч,
  33 слота: 3 OC + 21 MAIN + 9 EXP, IDs F02-01…F02-33; F02-28…F02-33 —
  X-блок Грега, происхождение в `batches/FLASH-B02-PROVENANCE.md`;
  FLASH-B01 «EYE CANDY» — первый производственный FLASH-батч,
  33 слота: 3 OC + 21 MAIN + 9 EXP, IDs F01-01…F01-33; F01-28…F01-33 —
  X-блок Грега, происхождение в `batches/FLASH-B01-PROVENANCE.md`**;
  T5-59, T5-60 — форматные примеры Грега, не эталоны) ·
  `special/` (SO-полка) · `verdicts/` (вердикты автора, записываются
  прилавком)
- Исследовательская библиотека R+: `rplus-calibration/` (229 техник, пары,
  источники, канон A1–A34) — вердикты автора хранятся отдельно от advisory.

Правила FLASH: взрослые только · drawable-POS без прозы · простой прямой
POS/NEG · вердикт автора не подменяется машинным advisory · оригиналы
Грега в `reference/` не редактируются · новые рендеры — только с явного
разрешения автора.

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
- Полка: `batches/` (**FLASH-B01…FLASH-B08 — восемь производственных FLASH-батчей,
  по 33 слота каждый: 3 OC + 21 MAIN + 9 EXP, IDs F01-…F08-; происхождение,
  касты и гипотезы — `batches/FLASH-BNN-PROVENANCE.md`; B01/B02 несли X-блок
  Грега F01/02-28…33, с B03 X-блоков нет (B06–B08 — 33 слота Илона); B08
  «ROOT ACCESS» — 2027-01-02: OC-тройка Wild Card/Glass Cannon/Backseat Driver
  (предложение, ждёт утверждения автора), MAIN 14 VOLT + 7 NICHE строго по теме,
  EXP — девять R+ × NICHE гибридов; `FLASH-B07-TSUBAKI35-22.md` — sidecar
  Tsubaki 3.5 (22 независимые генерации, пересобран 2027-01-02 по указанию
  автора, вне грамматики 33 слотов)**;
  T5-59, T5-60 — форматные примеры Грега, не эталоны) ·
  `special/` (SO-полка) · `verdicts/` (вердикты автора, записываются
  прилавком)
- Исследовательская библиотека R+: `rplus-calibration/` (229 техник, пары,
  источники, канон A1–A34) — вердикты автора хранятся отдельно от advisory.

Правила FLASH: взрослые только · drawable-POS без прозы · простой прямой
POS/NEG · вердикт автора не подменяется машинным advisory · оригиналы
Грега в `reference/` не редактируются · новые рендеры — только с явного
разрешения автора.

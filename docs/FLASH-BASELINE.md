# FLASH-BASELINE — REFINE-состояние (Stage 0–4, 2026-12-25)

Первая пригодная к использованию версия THREAD5.1 FLASH (Stage A–D) — см. историю
коммитов; REFINE (мастер-бриф 2026-12-25) обновил её до цельной системы.
Актуальное состояние знаний — `docs/FLASH-KNOWLEDGE-MAP.md` (карта всех данных,
потребителей и пути в промпт); отчёт рефайна — `docs/FLASH-REFINE-REPORT.md`.

## Исходный Stage D (сохранён для истории)

Стадии A–D брифа выполнены и запушены в `flash/5.1` (репозиторий
`theuniqueballs/thread5.1`).

## Дерево проекта (рабочее, без node_modules)

```
flash/5.1 (worktree /home/z/my-project/flash51)
├── FLASH-STATE.json          — маркер рабочей зоны FLASH
├── FLASH-MANIFEST.md         — полная карта решений переноса (Stage A)
├── README.md                 — быстрый вход
├── batches/                  — полка: T5-59.md, T5-60.md (UI-упаковки Грега)
├── reference/                — нетронутые оригиналы Грега + FLASH-NOTE
├── docs/                     — Knowledge Pack (9 новых) + доки знаний V1 (9)
├── data/                     — каноны: characters, cast-cards, appearance-locks,
│                               cast-policy, calibration (198 obs), signals,
│                               species, visual-foundation, rplus-pos-templates,
│                               negative-base
├── rplus-calibration/        — R+ Lab: 229 техник, 292 пары, 24 источника,
│                               канон A1–A34, evidence-index, combos, deltas,
│                               source/ (Calibration Lab v0.2 — байт-в-байт) +
│                               calibration-lab-crosswalk.json (310 записей)
├── specs/                    — camera (617 Y), oc-canon (32 OC), poses (586),
│                               palettes (335), carriers (462/14), golden-corpus,
│                               special-roster, delivery-index, raw-plus,
│                               rating-recipes/techniques, hair-eye-library,
│                               niche-archetypes/doors, forge-bridge
├── special/                  — SO-полка (26 заказов)
├── bot-forge/                 — FORGE: bots B-01…B-11, specs, templates, доки
├── quiz/ sok/                — Квиз и СОК данные
├── verdicts/ inbox/           — записываемые (старт пустые)
├── src/ package.json etc.     — исходники приложения прилавка (9 табов,
│                               оверлеи R+ LAB/SFW/SHELF/CONTROL ROOM запечены)
├── tools/run_ui.sh            — лаунчер (порт 3001)
├── tools/preflight.py        — лёгкий префлайт
└── ui-rplus-lab/ ui-control-room/ + tools/overlay_*.py — происхождение оверлеев
```

## Перенесённые компоненты — короткий список

- UI прилавок целиком (9 табов + R+ ЛАБ; см. «Сохранённые UI-функции»).
- Полка Flash: T5-59/T5-60 как тестовые данные формата (не творческие эталоны).
- Knowledge Pack: RATING-KNOWLEDGE (гигантский аудит рейтингов), FLASH-PRIMER,
  CREATIVE-PLAYBOOK, OC-CANON, NEG-BASE, CALIBRATION-LAB, REFERENCE-FORMAT,
  LAWS + перенесённые TASTE/NICHE/ARS-NOVEAU/RENDER-TROUBLES/RENDERER_FACTS/
  LIVING-NOTES/COMPOSITION-MANUAL/JUICE-MANUAL/ORACLE.
- Данные: OC-каноны (447K + карточки), R+ Lab (229/292/24 + canon + evidence),
  render_observations 198, сигналы, визуальный фундамент, NEG-база, позы,
  палитры, камеры Y, R+-каноны V1, SO-полка, FORGE.
- Полный список с причинами — FLASH-MANIFEST.md (5 таблиц: перенесено/
  адаптировано/создано/оставлено/исключено).

## Исключённое (кратко; полная таблица — FLASH-MANIFEST.md §4)

thread5/ V1-снимок 46M (извлечено только приложение+знания), V2-батчи
7.6M (контракты/receipts/traceability), core/ 592K (22 модуля), tests/ 962,
tools/ build-скрипты 4.1M, ops/ ночные протоколы 1.9M, phase2-deliverables/
reports/research 2.2M, scripts_* 280K, schemas, bot-forge/tools 22M +
audits, mini-services 3.3M (oracle-service — lite-движок уже в приложении),
public/t5/loop 6.9M, вердикты V1 (история), доки V1: AGENTS/CONSILIUM/ARS-
planets/LAWS-V1 (п. «оставлено в v2-beta»).

## Сохранённые UI-функции (проверено живьём, 19/19 API smoke)

- Список батчей: /api/t5/batches → 2 партии (T5-59, T5-60) ✓
- Карточки/POS/NEG: T5-59 P01 парсится (genre/character/rating/thesis; POS
  510 B, NEG 222 B; X-слоты P30/P32 на месте; жанры 3/11/10/9) ✓
- Special Orders: 26 ✓ · FORGE: 10 ботов ✓ · R+ ЛАБ: 229 техник + канон +
  evidence + сессия ✓ · Memory: 10 доков (RATING-KNOWLEDGE 24K, TASTE 46K,
  COMPOSITION-MANUAL 88K…) ✓ · Оракул: lite-режим 200 ✓ · Вердикты: 0
  (старт пустой) ✓ · Квиз 35K ✓ · СОК 5K ✓ · HTML-оболочка: все 9 табов ✓
- Копирование POS/NEG: кнопки клиентские поверх полей, проверяемых API ✓

## Фактически выполненные проверки

- Префлайт: 19 ok / 0 fail (структура, 33+33 слота, POS/NEG, OC-канон-ссылки,
  reference-SHA); с UI smoke: 22 ok / 0 fail.
- bun install --frozen-lockfile: 521 пакет, 3.26s — успешно.
- Прилавок поднят штатным лаунчером: :3001, Ready, HTML 200.
- Push и сверка: Stage A `dcd514e` (+инскрипция `48e09d6`), Stage B
  `f246163` — ls-remote == HEAD байт-в-байт.
- v2-beta не тронут (worktree v2-beta чист); V1-репо thread5 не тронут
  (только чтение); force push нет; новых веток кроме flash/5.1 нет.

## Оставшиеся проблемы / что не сделано (Stage D; обновлено REFINE)

1. ~~Вложение `THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md` не доставлено~~ —
   доставлено автором на v2-beta@60cbfa33 и интегрировано REFINE Stage 1
   (оригинал байт-в-байт + crosswalk 310 + журнал).
2. Оракул: мини-сервис (:3031) не поднимался никогда (и в v2-прилавке) —
   работает встроенный lite-движок; status-роут отвечает честно.
3. Вердикты пустые: инжест вердиктов автора стартует с их появления.
4. Прилавок v2-beta (:3000) не поднимался в этой смене (сандбокс-рестарт
   его уронил; поднимается штатно из worktree v2-beta — tools/run_ui.sh).
5. Календарная шапка T5-59 хранит `adult woman` + имена OC в POS —
   историческое состояние оригинала, не переносится в новые партии.
6. Новые рендеры не запускались (запрещено без разрешения автора).
7. Перечень решений автора после REFINE — docs/FLASH-REFINE-REPORT.md.

## Удалённый SHA рабочей ветки

Stage C+D: `a13df08e4467960e3ca3afb8b72c33a7e7f11e1b` · ls-remote == HEAD (байт-в-байт, 2026-12-25).
REFINE (Stage 0–4, 2026-12-25): `dd347d8da32cabd014279a7a90be3f2c64ac5798` · ls-remote == HEAD (байт-в-байт, сверка после пуша).

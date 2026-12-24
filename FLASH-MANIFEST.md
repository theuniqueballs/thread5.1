# FLASH-MANIFEST — Source Audit & Branch Bootstrap (Stage A)

> **REFINE 2026-12-25:** цифры camera/carriers выше исправлены по фактическому
> пересчёту (camera 617, carriers 462/14; исходные 521/339 — ошибки записи
> Stage A, доказанные инвентарём REFINE). Полная карта знаний/зависимостей —
> `docs/FLASH-KNOWLEDGE-MAP.md`; аудит OC 32/32 — `docs/OC-AUDIT-32.md`;
> интеграция Calibration Lab v0.2 — `docs/CALIBRATION-LAB.md` +
> `rplus-calibration/calibration-lab-crosswalk.json`.

**Проект:** THREAD5.1 FLASH · **Ветка:** `flash/5.1` (от `v2-beta` @ `412609f0d8eb3ac6a403254b85fbd001e62cb46d`)
**Дата:** 2026-12-25 · **Директива:** FLASH BUILD DIRECTIVE (автор) + голосовое дополнение (гигантский аудит рейтингов)
**Правила соблюдены:** `v2-beta` не изменён · `main` не изменён · V1-репо `theuniqueballs/thread5` не изменён · веток новых в V1-репо не создавалось · force push нет · история Git не переписана (удаления — только в рабочем дереве FLASH; всё «оставленное» доступно в истории ветки) · старые батчи/вердикты/наблюдения не переписаны.

Ветка `flash/5.1` проверена на отсутствие в репо до создания: `git ls-remote --heads origin` → только `main`, `v2-beta`. Ветки `flash/T5-59-paper-planes` и `flash/T5-60-wild-card` живут в ОТДЕЛЬНОМ репозитории V1 (`theuniqueballs/thread5`) и в `thread5.1` не существуют — не перепутаны.

---

## 1. Перенесено без изменений (байт-в-байт)

| Источник (v2-beta) | Размер | Назначение в FLASH | Причина |
|---|---|---|---|
| `special/` (SO-полка, 26 заказов + вердикты + квитанции) | 768K | Special Orders прилавка | живая функция UI; приказ переноса всех SO |
| `bot-forge/bots/` (B-01…B-11: BOT-DOC, MOTION, editor/IE, special/SO, renders) | 2.3M | FORGE прилавка (дорожки картинок) | живая функция UI |
| `bot-forge/specs/forge-bridge.json` + `templates/` + корневые доки кузницы (ARCHITECTURE, BOT-DOC, GUIDES-PERSONA, INDEX, LEGACY-NOTES, RESEARCH, RESEARCH-ALIVENESS) | ~120K | реестр FORGE и его документация | живая функция UI |
| `data/characters.json` | 474K | OC-канон: полные канонические карточки (внешность, телосложение, детали, сигнатуры, POS-локи, NEG-гарды) | приказ §3.3: «не урезать полезные канонические детали» |
| `data/cast/character-cards.json` | 272K | карты кастинга персонажей | канон-данные |
| `data/appearance-locks.json` | 36K | локи внешности OC | канон-данные |
| `data/cast-policy.json` | 14K | политика кастинга батчей | грамматика заполнения OC-слотов |
| `data/calibration.json` (render_observations 198 = 33×6) | 309K | реальные исходы рендеров с рейтингами — доказательная база RATING-KNOWLEDGE | приказ §3.5: «наблюдения о рендере» |
| `data/signals.json` | 58K | словарь сигналов качества | знания о промптах |
| `data/species.json` | 80K | канон рас/кинов (fox-kin и др.) | канон-детали OC (Sol) |
| `data/visual-foundation/` (механики VM-001…058, 8 измерений, словари, маршруты, гипотезы) | 140K | визуальный фундамент — знания | приказ §6: лёгкое-полезное из кора |
| `data/rplus-pos-templates.json` | 10K | шаблоны R+-конструкций | знания |
| `data/negative-base.json` | 42K | исходник NEG-базы (дистилляция — в docs/NEG-BASE.md) | приказ §3.4: сохранить ограничения + происхождение |
| `data/rplus-calibration/` → **корень** `rplus-calibration/` (229 техник, 292 пары, 24 источника, canon A1–A34, evidence-index, combos, oracle-seeds, fet-directions, author-delta×2, source/…) | ~820K | R+ CALIBRATION LAB прилавка + данные аудита | живая функция UI; путь перенесён, содержимое байт-в-байт |
| `ui-rplus-lab/`, `ui-control-room/` (исходники оверлеев) | 232K | происхождение/ремонт запечённых патчей | возможность пере-применения |
| `docs/` V1-знаний: TASTE, NICHE, ARS-NOVEAU, RENDERER_FACTS, RENDER-TROUBLES, LIVING-NOTES, COMPOSITION-MANUAL, JUICE-MANUAL, ORACLE | ~400K | Memory прилавка + база Knowledge Pack | приказ: знания, а не только структура |
| `specs/` (из V1-снимка): camera (**617 Y-карт** — полный каталог v2-beta, проверено REFINE 2026-12-25: ID-множества байт-идентичны; «521» в исходной записи Stage A — ошибка записи), oc-canon (32 OC), oc-body-archive, golden-corpus, special-roster, delivery-index, carriers (**462 носителя в 14 классах**; «339/13» в исходной записи — устаревшее), raw-plus, rating-recipes, rating-techniques, poses (586), palettes (335), hair-eye-library, niche-archetypes, niche-doors | ~2.9M | реестры знаний: OC-канон UI, Y-карты оракула, R+-канон V1, позы/палитры | живые функции UI + знания для аудита |
| `quiz/`, `sok/` | 100K | Квиз и СОК прилавка | живые функции UI |
| Исходники приложения: `src/`, `bun.lock`, `next.config.ts`, `tsconfig.json`, `postcss.config.mjs`, `components.json`, `eslint.config.mjs`, `public/{logo.svg, robots.txt, t5/hero-city.jpg}` (из V1-снимка `thread5/`) | ~900K | сам прилавок (9 табов + R+ LAB) | приказ §7: UI обязателен |

## 2. Адаптировано (функциональность сохранена, форма изменена)

| Объект | Изменение | Причина |
|---|---|---|
| `src/app/page.tsx` | запечена ревизия CONTROL ROOM + интеграция R+ LAB (оверлеи `ui-control-room/`, `ui-rplus-lab/`, порядок канона run_ui.sh 2.5→2.7) | во FLASH нет runtime-копии — оверлеи становятся исходниками; все старые функции сохранены (must_keep) |
| `src/lib/t5/parse.ts` | `RATING_RE += SFW` (запечён SFW-оверлей) | алфавит рейтингов не терять |
| `src/components/t5/bits.tsx` | `RATING_STYLES['SFW']` (mint) | тот же оверлей |
| `src/lib/t5/store.ts` | суффиксные batch_id на полке (`T5-58-VOLT-2`-класс) | тот же оверлей; переносится из v2-beta |
| `package.json` | имя `thread51-flash-storefront`, порт dev-скрипта `T5_UI_PORT:-3001` | не конфликтовать с прилавком v2-beta (:3000) |
| `batches/T5-59.md`, `batches/T5-60.md` | UI-упаковка батчей Грега: POS/NEG **вербатим**, мета нормализована (Vault→VOLT, Niche→NICHE; MAIN-токен и маркеры SPIKE/CAND/TEST → в THESIS; футер оригинала не переносится — парсер приклеил бы его к NEG) | ILON-UI-PACK-PROMPT: «packaging only, do not rewrite POS/NEG» |
| `tools/run_ui.sh` | новый лёгкий лаунчер (single-tree, T5_ROOT=корень, bun install один раз, порт 3001) | во FLASH нет снимка V1 и runtime-механики; запуск — одна команда |
| `FLASH-STATE.json` | новый маркер рабочей зоны (вместо V2-STATE.json) | FLASH — самостоятельная зона |
| `.gitignore` | Flash-версия (node_modules, .next, dev.log, сессия R+ Lab, inbox-содержимое) | одиночная раскладка |

## 3. Создано новое (Stage A)

`FLASH-MANIFEST.md` (этот файл) · `README.md` · `FLASH-STATE.json` · `tools/run_ui.sh` · `tools/preflight.py` (лёгкие проверки §6: структура батча, 33 слота, POS/NEG, уникальность id, ссылки на канон OC, файлы, опц. UI smoke) · `reference/` (оригиналы Грега) · `verdicts/`, `inbox/` (записываемые, старт пустые) · `batches/T5-59.md`, `batches/T5-60.md` (UI-упаковки).

## 4. Оставлено в v2-beta (в рабочем дереве FLASH отсутствует, в истории доступно)

| Группа | Размер | Причина оставить |
|---|---|---|
| `thread5/` (V1-снимок: 41 партия V1, вердикты V1, доки V1, mini-services, archive, renders, download, V1-бог для FORGE) | 46M | история; из снимка извлечено только нужное (см. §1–2) |
| `batches/` V2-партий T5-42-beta…T5-58-VOLT-2 (контракты, receipts, traceability, gate-reports) | 7.6M | приказ §6: тяжёлые контракты/receipts/traceability не переносить; полка FLASH стартует с T5-59/T5-60 |
| `core/` (22 модуля: policy, law, quality, ab, prompt, batch, lab, planning, visual_recipe, readiness, traceability…) | 592K | приказ §6: LAW-гейты, readiness, многоступенчатые валидаторы не переносить |
| `tests/` (962 теста старой системы) | 848K | приказ §6: «огромный набор тестов, проверяющих другие тесты» |
| `tools/` build-скрипты партий (build_t5_44…58 × 12, export_v2_ui, verify_bridge, t5.py, authoring_common, build_rplus_lab, …) | ~4.1M | приказ §6: огромные build-скрипты старых батчей; из ядра CORE; сохранены `overlay_sfw_rating.py`, `overlay_shelf_order.py` |
| `ops/` (ночные протоколы, maintenance-prompt, cron, отчёты, hardening) | 1.9M | приказ §6: избыточные ночные протоколы |
| `phase2-deliverables/`, `reports/`, `research/` | 2.2M | исследовательская история v2 |
| `scripts_rplus/`, `scripts_t545…t555/` | 280K | одноразовые инжест-скрипты эпохи CORE |
| `schemas/` | 32K | контракты V2; FLASH не использует контракт-схемы |
| `data/characters.projections.json`, `data/bot-migration-map.json` | 123K | производные/миграционные артефакты |
| `bot-forge/tools/` (утилиты кузницы + node_modules), `bot-forge/audits/` | 22.3M | тяжёлая история FORGE-инженерии, не данные прилавка |
| из снимка: `mini-services/` (oracle-service, ecchi-oracle — отдельный сервис-контур), `public/t5/loop` (6.9M рендеры V1), `archive/`, `renders/`, `download/`, `specs/gate-receipts`+`pregarderobe`+производственные ledgers (pools, gates, furnace, moves, delivery-stats, y-trust, oc-candidates, salon, closet, dresser, bodytypes, bans, burned…), `.github/.githooks/.zscripts/Caddyfile/setup.sh`, доки V1: LAWS, AGENTS, CONSILIUM, ENGINEERING, PLAN-5.5, TROUBLESHOOTING, EXP/LAB-PLAN-T5-39, RATING-SCORE-REBUILD | ~22M+ | оракул в прилавке работает лёгким в-приложечным движком (мини-сервис не поднимался и в v2-прилавке); остальное — история/машина V1 |
| `V2-STATE.json`, `SNAPSHOT-MANIFEST.txt`, `UPLOAD-INSTRUCTIONS.md`, `.env.example` | — | маркеры/артефакты V2-эры |

## 5. Внешние источники и вложения

| Источник | Состояние | Решение |
|---|---|---|
| **Грег, T5-59 Paper Planes** — repo `theuniqueballs/thread5`, ветка `flash/T5-59-paper-planes`, commit **`728835279f4b1db14f12eae50253f1e15719e5ed`** (`7288352 «T5-59 Paper Planes — THREAD 5.1 Flash calibration batch»`) | получен через локальный клон V1-репо (worktree ветки) | оригинал байт-в-байт в `reference/T5-59-PAPER-PLANES.md` (+ `T5-59-FLASH-NOTE.md`, `ILON-UI-PACK-PROMPT.md` не переносится — упаковочные инструкции уже исполнены); **не эталон творческого качества — форматный пример** |
| **Грег, T5-60 Wild Card** — ветка `flash/T5-60-wild-card`, commit **`28899c1540acf59ae029eefc274d49cbb746c569`** (создание партии `4541868` + правка `28899c1 «strip OC names and adult woman from POS tags»`) | получен там же | оригинал байт-в-байт в `reference/T5-60-WILD-CARD.md`; авторская оценка (рейтинги в основном взяты; исключения P27/P29; тема раскрыта поверхностно; одно семейство визуальных механизмов) фиксируется в docs/RATING-KNOWLEDGE.md и REFERENCE-FORMAT.md |
| **`THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md`** | Доставлен автором на `v2-beta` @ `60cbfa33` (коммит «Add files via upload», 2026-12-24) | интегрирован REFINE Stage 1 (2026-12-25): оригинал байт-в-байт в `rplus-calibration/source/…`, crosswalk 310 записей, индекс/журнал `docs/CALIBRATION-LAB.md`, рубрика `docs/RATING-RUBRIC.md`, авторское наблюдение 2026-12-25 в `author-delta-2026-12-25.json` |

## 6. Инвентаризация UI (приказ §7) — что сохранено

Прилавок = приложение из V1-снимка с запечёнными оверлеями (9 табов):
**Батчи** (полка batches/, карточки слотов, POS/NEG с копированием в один клик) · **Special Orders** (полка special/, 26 заказов) · **Инбокс** (inbox/) · **Memory** (docs/ + specs/ — Knowledge Pack будет виден здесь) · **Оракул** (лёгкий движок в приложении; жребий по specs/camera.json) · **FORGE** (bot-forge/bots/, реестр forge-bridge) · **Квиз** (quiz/) · **СОК** (sok/) · **R+ ЛАБ** (rplus-calibration/ + сессия автора).
Удалённого функционала нет; mini-services (отдельный oracle-сервис) никогда не был частью запуска прилавка и в v2 — lite-режим в приложении сохранён.

## 7. Ориентировочный вес дерева

Рабочее дерево FLASH ≈ 9–10 MB git-контента (src+контент, без node_modules) против ~90 MB v2-beta. Компактность достигнута отбором, НЕ обрезанием истории (команда `git log` в FLASH видит всю историю v2-beta).

## 8. Проверки Stage A (фактически выполненные)

- ветка/remote до создания — ✓ (только main, v2-beta)
- extraction исходников приложения байт-в-байт из снимка — ✓ (cp; снимок не изменён)
- оверлеи применены идемпотентно в порядке канона — ✓ (4 скрипта, все «OK»)
- упаковка T5-59/T5-60: 33+33 слотов, POS/NEG вербатим-проверка скриптом — ✓
- прилавок v2-beta (:3000) не поднимался и не трогался в этой стадии — ✓
- commit → push → сверка SHA локального/удалённого HEAD — см. §9 (заполняется после пуша)

## 9. Push-инскрипция

**Stage A push:** commit `dcd514e35e6620d927f6ac24ae0b13da7ea2d288` · `git ls-remote --heads origin flash/5.1` == HEAD — сверка выполнена 2026-12-25 (совпадение байт-в-байт).

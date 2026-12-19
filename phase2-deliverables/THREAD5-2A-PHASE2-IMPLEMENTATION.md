# THREAD5.2a — ОТЧЁТ РЕАЛИЗАЦИИ ФАЗЫ 2 (PHASE2 IMPLEMENTATION)

**Директива:** ILON — THREAD5.2a PHASE 1.1 + PHASE 2 (PART II–XIV).
**Ветка:** `thread5-2a-impl` (от `v2-beta` `b27ef19`). **Дата:** 2026-12-19.
**Коммиты:** Phase 1.1 (реконциля) → WP-1/4/5 → WP-2 → WP-3 → WP-6 →
WP-7+тесты →交付ные документы. Состав коммитов — построчно в git log; ниже —
файл-уровневое описание и состояние пакетов работ.

---

## 1. ПОЛНЫЙ СПИСОК ИЗМЕНЕНИЙ

### Новые файлы данных (`data/visual-foundation/`, 12)

| Файл | Содержимое | Пакет |
|---|---|---|
| dimensions.json | 8 измерений A1–A8: определение + registry_map (ссылки на существующие реестры) + pos_fields | WP-1 |
| mechanics.json | 58 механик VM-001…058: полный контракт (принцип/эффект/решаемая проблема/условия/конфликты/промпт-язык/ссылки/доказательства/статус/доверие) | WP-1 |
| folds.json | 7 семей складок (Hogarth): причина → визуал → где → промпт → конфликт | WP-4 |
| material-light.json | 11 материалов × поведение под светом (roughness/specular/transmission/wet/rim + лучшие LT) | WP-4 |
| skin.json | 5 записей кожи: SSS, температурный градиент, микрорельеф, контактная тень, тональные переходы | WP-4 |
| crop-framing.json | 8 кроп-семей: граница/сустав-правило/совместимость с зоной заявки | WP-4 |
| expression.json | 10 семей мимики до-ahegao: токены/взгляд/биты/риск | WP-4 |
| contact-mechanics.json | 8 типов контакта: хват/нажим/опора/скольжение/щипок/след-свидетель/среда | WP-4 |
| dictionaries.json | процесс-позы (4 цепочки), локальный цвет (4), парные позы (3) | WP-4 |
| routes.json | 8 advisory-маршрутов с EXP-протоколами | WP-5 |
| hypotheses.json | H0–H9 (дословно из фазы 1), все registered | WP-5 |
| manifest.json | владение/правила/счётчики фундамента | WP-1 |

### Новые файлы кода

| Файл | Роль | Пакет |
|---|---|---|
| tools/build_visual_foundation.py | билдер с машино-аудитом (валит сборку при битых ссылках/ID/якорях/полноте); идемпотентен | WP-1/4/5 |
| tools/visual_foundation_data/{dimensions,mechanics,mechanics2,dictionaries,routes_hypotheses}.py | источники данных билдера (паттерн rplus_lab_data) | WP-1/4/5 |
| core/visual_foundation.py | read-доступ к фундаменту + validate_integrity | WP-1 |
| core/visual_recipe.py | мост концепт→рецепт→POS: validate_recipe / MECHANIC_POS_FIELD (58) / compile_recipe (детерминированный, авторский POS не перезаписывает) / recipe_report / recipe_gate | WP-3 |
| core/carrier_frame.py | единая политика «носитель в кадре»: предикаты + теги + POLICY-реестр потребителей | WP-6 |
| tools/outcome_index.py | read-only индекс исходов (11 команд) + lab-export | WP-2/7 |
| data/rplus-calibration/evidence-index.json | датасет Evidence-раздела (производный вид) | WP-7 |
| tests/test_visual_foundation_2026_12_19.py | 35 регрессионных тестов | все WP |

### Изменённые файлы

| Файл | Изменение | Пакет |
|---|---|---|
| schemas/concept.schema.json | +опциональные mechanic_ids/technique_ids/variant_refs/combination_refs/route_refs/expected_outcome (с паттернами и описаниями); backward-совместимо | WP-3 |
| core/batch.py | +визуально-рецептный WARN-гейт и REPORT в незамороженном блоке сборки; +секция VISUAL RECIPE в render_gate_report (только для контрактов с полями) | WP-3 |
| core/prompt.py | зоны/камеры семейства carrier-in-frame — импорт из carrier_frame (имена-алиасы сохранены; тексты сообщений НЕ изменены) | WP-6 |
| core/rplus_hardening.py | CARRIER_NOUN_RE + §6-предикаты — импорт из carrier_frame (имена сохранены; сообщения НЕ изменены) | WP-6 |
| core/law.py | docstring-пометка потребления семантики carrier-in-frame в _r_slot_evidence (0 строк кода) | WP-6 |
| ui-rplus-lab/.../route.ts | +чтение evidence-index.json (readJsonSafe; отсутствует → null) | WP-7 |
| ui-rplus-lab/.../rplus-view.tsx | +Section 'evidence' «Доказательства» + EvidenceSection (сводка/матрица механик/UNRESOLVED/EXP-гипотезы/per-batch точность/фундамент-дайджест) | WP-7 |
| 6 доков фазы 1 + PHASE1-1-RECONCILIATION (новый) | числовые коррекции и статусы доверия | Phase 1.1 |

## 2. СОСТОЯНИЕ ПАКЕТОВ РАБОТ (PART XI §2.9)

| WP | Требование директивы | Состояние | Ключевая реализация |
|---|---|---|---|
| WP-1 | нормализованный слой механик: 8 измерений, мех-группы, техника-карты, законы; валидация уникальности | **ГОТОВ** | 58 механик/8 измерений/5 мех-групп продолжены; билдер-аудит + validate_integrity; 35 тестов |
| WP-2 | read-only индекс 165 наблюдений; отчёты для планирования/подбора/комбо/EXP/LAB | **ГОТОВ** | tools/outcome_index.py: summary/mechanics/mechanic/search/exp/advisory-only/canon-accuracy/author-approved/favorites/unresolved/lab-export |
| WP-3 | аддитивные поля схем; Concept→Recipe→POS в СУЩЕСТВУЮЩЕМ билдере; детерминизм; приоритет автора | **ГОТОВ** | 6 опциональных полей концепта; recipe_gate WARN (инертен для истории); compile_recipe — детерминированные предложения с трассировкой; авторский POS не перезаписывается; визуально-рецептный REPORT в gate-report |
| WP-4 | словари: мягкотелый контакт, складки, материал×свет, кожа/SSS, кроп, мимика, процесс-позы, парные, локальный цвет, предмет-контакт | **ГОТОВ** | 7 файлов-словарей (folds 7/material-light 11/skin 5/crop 8/expression 10/contact 8/dictionaries 4+4+3) — все с mechanic-родителями |
| WP-5 | связи: relationships/combos/routes/hypotheses/evidence; без изменения смысла рейтингов | **ГОТОВ** | routes.json 8 (с exp_support-протоколами); hypotheses.json H0–H9 (registered); combination_refs-валидация; якоря verbatim |
| WP-6 | единая семантика carrier-in-frame без супер-гейта; WARN/FAIL сохранены | **ГОТОВ** | core/carrier_frame.py: канонические предикаты/теги/политика; 4 модуля — общие предикаты, свои ярусы; сообщения сохранены дословно |
| WP-7 | Evidence-вид в R+ LAB аддитивно; не трогать Control Room | **ГОТОВ** | раздел «Доказательства» (api+view); датасет через существующий симлинк run_ui.sh; Control Room/прочие разделы — 0 правок |

## 3. КАК СОБРАНО/ЗАПУСКАЕТСЯ

- Сборка фундамента: `python3 tools/build_visual_foundation.py` (аудит
  PASS — обязательное условие; идемпотентен).
- Индекс исходов: `python3 tools/outcome_index.py {summary|mechanics|
  mechanic <term>|search|exp|advisory-only|canon-accuracy|author-approved|
  favorites|unresolved|lab-export}`.
- Датасет лаборатории: `python3 tools/outcome_index.py lab-export` →
  `data/rplus-calibration/evidence-index.json`.
- Прилавок с Evidence: штатный `tools/run_ui.sh` (симлинк каталога
  доставляет датасет; оверлей копирует обновлённые route/view).
- Планирование следующей партии: концепты НЕСУТ опциональные
  mechanic_ids/…; batch.build сам прогонит recipe_gate и вставит VISUAL
  RECIPE-отчёт; композитор принимает предложения осознанно (авторский POS
  выше по прецеденту).

## 4. СОБЛЮДЕННЫЕ ЗАЩИТНЫЕ ПРАВИЛА (PART XII)

- LAW-2.2/NEG-2/пороги 81/93/108/120/X — не менялись; канон A1–A34 —
  операционный детектор (статус сохранён); вердикты/дельты/заморозки/
  appearance-локи/Species/стандарт 33 — не тронуты.
- Рейтинговых решений от новых механик — НЕТ: все структуры advisory;
  гипотезы — registered.
- Второго билдера НЕТ; копий реестров НЕТ (reference-слой); замороженные
  verify-only PASS байт-в-байт (6fbd3cf95c9fbb82 / 3f01a2ae8912379f).
- Существующие UI-разделы/Control Room/прилавок — не тронуты; run_ui.sh —
  не правлен.
- thread5/ (снимок) — 0 правок (git log подтверждает единственный коммит
  импорта).
- Партий не сгенерировано; рендеров — 0; X-материал в словари не внесён
  (мимика — до-ahegao граница, см. expression.json риски).

## 5. ЧЕСТНЫЕ ОГРАНИЧЕНИЯ РЕАЛИЗАЦИИ

1. **WP-3 — компиляция «предложениями», не автозапись**: мост сознательно
   не пишет в slot.pos (прецедент §2.4-E); композитор принимает решения.
   Автоматическая вставка — отдельное авторское решение (не запрашивалось
   директивой, требующей «not blindly overwrite»).
2. **UNRESOLVED-механики наблюдений (36 строк матрицы)** — без маппинга в
   канон/VM: надёжного соответствия нет, фальсификация запрещена
   директивой §2.5; расширение MECHANIC_MAP — эволюция с вердиктами.
3. **Индекс канон-точности — per-batch по хранимым advisory**: сводная
   94.4%-метрика — ретроспективный пересчёт LAW-2.2 (аудит 2026-12-15),
   не хранимое поле; документировано в самом инструменте.
4. **UI-раздел не прогнан на живом браузере** (runtime-копия оверлеится
   при следующем run_ui.sh): TSX-синтаксис проверен transpiler'ом,
   оверлей-механика — 46 существующих тестов лаборатории; визуальная
   проверка в живом прогоне — рекомендуется в первой ночи.
5. **Механики маршрутов/словарей — advisory без рендер-валидации**: их
   статусы (documented/advisory) не означают подтверждённости; H1–H9 —
   план EXP будущих партий.

# THREAD5.2a — УНИФИЦИРОВАННАЯ МОДЕЛЬ ВИЗУАЛЬНЫХ ЗНАНИЙ (UNIFIED KNOWLEDGE MODEL)

**Директива:** ILON — THREAD5.2a PHASE 2, PART IV §2.2 + PART VI §6 (deliverable).
**Дата:** 2026-12-19. **Реализация:** ветка `thread5-2a-impl`, коммиты WP-1…WP-7 (см. PHASE2-IMPLEMENTATION).
**Природа документа:** описание ФАКТИЧЕСКИ РЕАЛИЗОВАННОЙ структуры (данные в `data/visual-foundation/`, ядро `core/visual_foundation.py`, мост `core/visual_recipe.py`, индекс `tools/outcome_index.py`), не предложения.

---

## 0. Дизайн-решение

Модель — НЕ вторая копия реестров и не гигантский JSON: это **связный
reference-слой поверх существующих источников-владельцев**. Новое
id-пространство — только там, где уникальный объект знаний реально
существовал без идентификатора (механики VM-*, складки FOLD-*, материалы
ML-*, кожа SKIN-*, кропы CROP-*, мимика EXPR-*, контакты CNT-*, процесс-позы
PPC-*, локальный цвет LC-*, парные позы MCP-*, маршруты RT-*, гипотезы
H0–H9). Существующие id (RPLUS-001…229, A1–A34, CR-*, PL-*, LT-*, Y-, CL-,
P-палитры) — НЕ переизобретаются: на них ссылаются.

Таксономия девяти уровней (фаза 1, Док 4) осталась организующим каркасом;
уровни НЕ схлопнуты и НЕ продублированы — у каждого уровня свой владелец
данных и своя роль в конвейере.

---

## 1. УРОВЕНЬ 1 — ИЗМЕРЕНИЯ (Dimension)

**Файл:** `data/visual-foundation/dimensions.json` — 8 записей A1–A8.

| Измерение | Владелец определения | Канонические реестры (reference) | POS-поля | Механик уровня |
|---|---|---|---|---|
| A1 Анатомия и конструкция тела | dimensions.json | bodytypes 24, body.json (закон NATURAL v2), species 74, carriers BODY/PHYSICS-классы, characters/locks | body | 7 |
| A2 Поза и пространственная геометрия | dimensions.json | poses 586, y_cards 617, carriers POSITION, ab.py, процесс-позы (WP-4) | action | 10 |
| A3 Механика одежды | dimensions.json | carriers W/E/L/U, closet 121, dresser (gar_f), складки FOLD-* (WP-4) | wardrobe, weave | 7 |
| A4 Материалы и поверхности | dimensions.json | material-light.json (WP-4), carriers sheer_family, cat B техник | wardrobe, style | 4 |
| A5 Свет и цвет | dimensions.json | lights LT01–16, palettes 335, LAWS §14/§18 | scene, style | 6 |
| A6 Композиция и камера | dimensions.json | camera.json (D×A×F, y_assembly), crop-framing.json (WP-4), LAWS §13 | camera | 10 |
| A7 Выражение и визуальная актёрская игра | dimensions.json | expression.json (WP-4), BEAT_POOL, carriers H, affect_ref | style, action | 3 |
| A8 Объекты, среда и контекст | dimensions.json | marks 42, theme_words, prop_guards, contact-mechanics.json (WP-4), NICHE | scene | 6 + 4 жанровых |

Каждое измерение несёт: определение, `registry_map` (какие СУЩЕСТВУЮЩИЕ
реестры его обслуживают), `pos_fields` (куда проецируется в POS-грамматике).
Измерения — космологический слой каталога механик (58 записей ссылок на
измерения; каждое измерение покрыто ≥3 механиками).

## 2. УРОВЕНЬ 2 — МЕХАНИКИ (Mechanic) · WP-1

**Файл:** `data/visual-foundation/mechanics.json` — **58 записей VM-001…VM-058**.

Схема записи (фактическая): `id` · `name`/`name_en` · `dimensions[]` ·
`mech_group` (продолжение mech_groups carriers.json: FABRIC/BODY/POSITION/
PHYSICS/AMPLIFIER) · `carrier_classes[]` (14 классов носителей) ·
`principle` (физика/зрительный принцип) · `visual_effect` (что меняется в
кадре) · `solves` (какую проблему решит) · `conditions[]` · `conflicts[]` ·
`prompt_language[]` (английские фрагменты для POS) · `registry_refs[]` ·
`technique_refs[]` (RPLUS-xxx/канон A-коды) · `canon_refs[]` ·
`combination_refs[]` (hyp:H0–H9) · `evidence_refs[]` (cal:T5-xx/PNN —
якоря из 165 наблюдений; canon:AXX) · `source_refs[]` (ARS/COMPOSITION/
LAWS/жанровые доки) · `status` (documented/evidenced) · `confidence`
(advisory/evidenced/hypothesis).

Состав (группами):
- **A1 (7):** мягкотканная деформация под контактом, обрамление кожи
  конструкцией, телесный отклик (румянец/SSS), телеграф форм тела сквозь
  вещь, вес и баланс, след/отпечаток, анатомия под натяжением;
- **A2 (10):** анти-стерильная тройка (H-11), фаза-полутон (H-12),
  вещь-действие, вектор взгляда, быт-хореография, среда-опора, второй
  силуэт (отражение/тень), процесс-цепочки поз, парная геометрия,
  читаемость позы от дистанции;
- **A3 (7):** состояние ткани (deg-лестница), смещение вещи, слоёная
  чёткость (≤2 слоя; dual-layer-конфликт), ситуативное прикрытие, 7 семей
  складок, кинетика-инерция ткани, посадка×крой;
- **A4 (4):** отклик материала на свет, сквозь-слой, мокрое поведение,
  глянцевая вторая кожа;
- **A5 (6):** свет-поведение (не прибор), контровой/силуэт, свет на зоне
  заявки, единственный сатурированный акцент, палитра≠кожа (В36),
  температурный контраст;
- **A6 (10):** камера-первая (B9), лестница дистанций, семантика ракурса,
  семейства рамки F1–F8, кроп-по-суставу, фокальная иерархия/салиенс,
  масштаб фигуры/негативное пространство, сквозь-объект/вуайер, Y-сборка
  (5 компонентов), носитель-в-кадре;
- **A7 (3):** мимика до-ahegao, согласованность актёрской игры,
  физиология реакции;
- **A8 (6):** контакт-анкеры предметов, бытовое чтение токенов, свидетель
  кадра, агрессивное рамирование (G-класс), отсечки как язык жанра,
  предмет-подпись/слой деталей (В32);
- **жанровый слой комбинаций (4):** четырёхслойная доставка тира (этап C),
  механизмы дорисовки, направление внимания (6 механизмов),
  комбинаторика связок (этап D), ритм/анти-моно партии (D10/В39).

**Каждая из 29 автор-дельт (RPLUS-201…229) сохранена в каталоге техник с
провenance** — механики ссылаются на каталог, каталог не переписывается.
58 — фактическое число уникальных полезных механик (директива: 40–60 —
оценка, не кап; слияния разных принципов ради числа не делалось).

## 3. УРОВЕНЬ 3 — ТЕХНИКИ (Technique)

**Владелец:** `data/rplus-calibration/techniques.json` — **229 записей**
(RPLUS-001…200 + 29 дельт, все id стабильны, история сохранена).
**Связка с механиками:** поле `mechanics` карточек (текст, историч.) +
новые `technique_refs` у механик (обратные ссылки). Прямой механический
мост «техника → фундаментальные механики» построен для ключевых пар
(tape→A2/VM-020, latex→RPLUS-021/VM-028, mesh→RPLUS-028/VM-026,
cameltoe→A16/VM-004, wet→A10/VM-027 и др. — через outcome-маппинг §7 и
`technique_refs`). Канон A1–A34 (`canon.json`) — операционный детектор
(статус не меняется); канон-коды связаны с механиками полями `canon_refs`.

## 4. УРОВЕНЬ 4 — ВАРИАНТЫ (Variant) · WP-4

**Файлы-владельцы:** `folds.json` (7), `material-light.json` (11),
`skin.json` (5), `crop-framing.json` (8), `expression.json` (10),
`contact-mechanics.json` (8), `dictionaries.json` (process_poses 4 +
local_color 4 + multi_char 3). Каждый вариант принадлежит родительской
механике (`mechanic: VM-xxx` — проверяется аудитом) и переиспользует
канонические реестры (LT-света, F-фрейминги, gar_f-состояния) ссылками.
Различия формулировок НЕ возводятся в техники (директива §2.2.4).

## 5. УРОВЕНЬ 5 — КОМБИНАЦИИ (Combination)

**Владельцы (не менялись):** `relationships.json` — **292 пары**
(174 комплементарных / 49 контекстных / 20 избыточных / 18 совместимых /
10 конфликтных / 21 high-risk; фаза 1.1), `combos.json` C01–C50,
oracle-seeds 60, fet-directions 50, ab-слой `core/ab.py`, core4_law
carriers. Механики связаны с комбинациями полем `combination_refs`
(hyp:H0–H9 — гипотезы немонотонности наслоения H3 и др.);
`combination_refs` концептов (WP-3) ссылаются на C01–C50 с валидацией.

## 6. УРОВЕНЬ 6 — МАРШРУТЫ (Route) · WP-5

**Файл:** `data/visual-foundation/routes.json` — **8 advisory-маршрутов**
RT-01…RT-08: читаемый носитель (якоря T5-43 P20/P23, T5-49 P27/P29,
T5-52 P25/P26/P29), процесс-экспозиция, материал×геометрия (H7),
wet-поведение (H9), амплификация/отсечки, импликация/вуайер-рамка,
мимика-со-носитель (H5), PG-мост. Каждый: goal · intended_outcome ·
required_mechanics (VM-ссылки) · candidate_techniques · context ·
pose_camera_conditions · material_light_conditions · useful_variants ·
known_failures · anchors · evidence_status · confidence ·
**exp_support** (гипотеза/переменная/контроль/ожидание/критерий/провал —
для EXP-концептов по директиве §2.2.6). P27–P30 Т5-49 — якоря, НЕ
универсальные шаблоны; их вердикты/атрибуция (CONFIRMED/INCONCLUSIVE)
перенесены в evidence_status дословно.

## 7. УРОВЕНЬ 7 — КОНТЕКСТ (Context)

**Владельцы (не менялись):** characters.json 113 + projections +
appearance-locks, oc-canon 33, guest/special-roster, species.json 74
(независимое планировочное измерение — wiring сохранён), bodytypes,
theme_words контракта, casts/батчи. Нового канона персонажей — ноль;
OC-идентичности/локи — нетронуты. Species-строка в concepts.md — только у
партий с species_epoch (прецедент сохранён).

## 8. УРОВЕНЬ 8 — ИСХОДЫ (Outcome)

**Владелец:** `data/calibration.json` — 165 render_observations
(запрошено/фактический тир, composition_status, verified/rejected механики,
render_artifacts, author_favorite, proof_type). **WP-2:**
`tools/outcome_index.py` — read-only индекс поверх него: матрица
«механика → claimed/verified/rejected/unconfirmed × слоты» с честным
маппингом (канон/VM; **UNRESOLVED остаются неразрешёнными** — не
фальсифицируются), per-batch точность advisory (эпохи не смешиваются:
T5-49 0.9 / T5-50 1.0 — сверка с аудитом 2026-12-15), advisory-only
(10 наблюдений без вердикта — НЕ факт), favorites, exp-статусы
(confirmed 13/rejected 3/inconclusive 20). Различия
запрошено→advisory→факт→вердикт→атрибуция — сохранены повсюду.

## 9. УРОВЕНЬ 9 — ДОКАЗАТЕЛЬСТВА (Evidence)

**Владельцы:** calibration.json (рендер-факты), verdicts.md партий,
author-delta-*, sources.json 24, golden-corpus 24, receipts, тест-сетка.
WP-2/WP-7 не копирует их: `evidence-index.json` (производный вид) +
Evidence-раздел R+ LAB дают навигацию «механика/техника → исходы →
вердикты → уверенность → конфликты → исторические примеры». Каждый
cal:T5-xx/PNN-якорь механики проверяется аудитом билдера на существование
в 165 наблюдениях.

## 10. ВЛАДЕНИЕ И ЦЕЛОСТНОСТЬ (PART X §2.8)

- Правило: существующие реестры каноничны для своих данных; фундамент —
  reference-слой (manifest.json фиксирует владение и правила).
- Производные виды не заменяют источники (evidence-index ≠ calibration;
  механики ≠ carriers).
- thread5/ (снимок V1) — 0 правок (READ ONLY; git-история: единственный
  коммит импорта `1d0532b`).
- Целостность: `tools/build_visual_foundation.py` аудит валит сборку при
  непоследовательных VM-id, битых technique/canon/carrier/LT/cal-якорях,
  нерезолвящихся маршрутах/вариантах, непокрытых измерениях;
  `core/visual_foundation.validate_integrity()` — прогон ядра; 35
  регрессионных тестов (правило №17) держат классы дефектов фазы 2.

## 11. МАШИННЫЕ СВЯЗКИ МОДЕЛИ (фактические)

- `mechanics.json.technique_refs → techniques.json (229)/canon.json (A1–A34)`;
- `mechanics.json.carrier_classes → carriers.json.classes (14)`;
- `механики.registry_refs → lights.json LT-коды (аудит)`;
- `folds/material/skin/crop/expression/contact/dictionaries.mechanic →
  mechanics.json`;
- `routes.required_mechanics/useful_variants → механики/варианты`;
- `hypotheses.mapped_mechanics/mapped_routes → механики/маршруты`;
- `механики.evidence_refs → calibration.json (165) / canon.json`;
- `концепт.mechanic_ids/technique_ids/variant_refs/combination_refs/
  route_refs → всё выше + combos.json C01–C50` (validate_recipe);
- `outcome_index MECHANIC_MAP → canon/VM` (честный, UNRESOLVED-явный).

---

*Комплект: PHASE1-1-RECONCILIATION (коррекции) · этот документ (модель) ·
ARS-INTEGRATION (методология) · SOURCE-COVERAGE (полное покрытие) ·
PHASE2-IMPLEMENTATION (код/данные) · PHASE2-QA (валидация) ·
IMPLEMENTATION-HANDOFF (приёмка).*

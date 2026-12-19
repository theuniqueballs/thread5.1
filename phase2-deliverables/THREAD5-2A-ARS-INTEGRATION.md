# THREAD5.2a — ИНТЕГРАЦИЯ ARS NOVEAU + COMPOSITION-MANUAL (ARS-INTEGRATION)

**Директива:** ILON — THREAD5.2a PHASE 2, PART III §2.1 + PART VI §6 (deliverable).
**Дата:** 2026-12-19. **Источники прочитаны целиком:** `thread5/docs/ARS-NOVEAU.md`,
`thread5/docs/ars/00-OVERVIEW.md` (295 стр.), `01-SOL` (289), `02-MERCURY` (186),
`03-VENUS` (222), `04-EARTH` (341), `05-FURNACE` (251), `thread5/docs/COMPOSITION-MANUAL.md`
(2342 стр. — этапы A–E), `thread5/docs/LAWS.md` (332), `docs/THREAD5-UNIFIED-INTEGRATION-PLAN.md`.

**Природа документа:** карта «принцип ARS/CM → текущий актив THREAD5 → текущий
потребитель → недостающая связка → реализация фазы 2». Категории реализации:
**ACTIVE-V2** (уже работает в конвейере V2) · **RECOVERED** (возвращено фазой 2 в
активную структуру) · **METHODOLOGY** (методологическая рамка, не дата) ·
**HISTORICAL** (законсервировано в V1-эпоху, сознательно).

---

## 1. ARS NOVEAU V1.1 — пять сеансов: полный разбор

### SOL — «О ЧЁМ батч» (ядро: идея/HEAT/истории до жребия)

| Принцип SOL | Актив THREAD5 | Потребитель | Связка фазы 2 |
|---|---|---|---|
| Идея-первой: идея рождается ДО выбора материалов; дедуп «одна вселенная = одна вселенная» | концепт V2 (`situation` ≥20 знаков, дедап-подпись семья×бит×глагол) | core/concepts.validate_concepts | **ACTIVE-V2** |
| Служебный анализ 5 осей (КТО/ГДЕ/ЧТО ДЕЛАЕТ/ЧТО НЕСЁТ/ЗАПРЕЩЕНО) + схема решений ≥2 варианта | контракт: theme{axioms/anti/promise}, concept.situation/action/carrier_family | концепт-лист; бриф-поля | **METHODOLOGY** — оси живут в полях концепта; выбор «≥2 варианта» остаётся авторской практикой (не гейт — верно) |
| ДЖАГА-ЯДРО («тело ДЕЛАЕТ X с Y» — эротическое событие партии) | concept.situation (глагол+объект ≥20 знаков) + дедап-глагол | validate_concepts; _dedup_signature (quality.py:415) | **ACTIVE-V2** (глагол situation входит в подпись) |
| HEAT-шкала партии | contract.theme + exposure_intent концептов; POLICY мягкий ориентир 5–6 R+ MAIN | pol.main_rplus_advisory (REPORT) | **ACTIVE-V2** |
| DEPTH MAP (CORE ~12 / EXT ~6 / EDGE 2–3) | фактический спред 33 слотов (21 MAIN) | diversity_report | **ACTIVE-V2** (как распределение), DEPTH-разметка — METHODOLOGY |
| yHint на R+/X историях (класс экспозиции + коридор) | recipe.y_card (V2) + экспозиция-классы dresser | visual.recipe_material; batch-окно ротации | **ACTIVE-V2** |
| Захват EXP-глыб из пояса гипотез | concept.exp_hypothesis (обязательное для EXP) + H0–H9 | validate_concepts; hypotheses.json (WP-5: 10 зарегистрированы) | **ACTIVE-V2 + RECOVERED** (глыбы фазы 2 — H0–H9 связаны с механиками/маршрутами) |
| THEME-SPEC В54 (аксиомы из джага-ядра; лексемы темы в POS запрещены) | theme_words{legal_as_object/never} контракта | check_conflicts (prompt.py), тема-эхо в POS | **ACTIVE-V2** |
| Валидированные ходы M01–M07 | moves-ledger.json (снимок, V1) | ARS-протоколы V1 | **HISTORICAL** (ходы V1-эры; в V2 заменены механиками/техниками каталогов — задокументировано, не удалено) |

### MERCURY — «КТО в кадре» (каст, ULTIMATE DICE, Дрессер)

| Принцип | Актив | Потребитель | Связка |
|---|---|---|---|
| Закон шага: конкретика в данбоору-тегах на выходе каждого акта (V1.1) | POS = типизированные тег-поля (POS_FIELDS порядок) | assemble_pos; prose_gate «PROSE SUPPLEMENTS TAGS» | **ACTIVE-V2** (переведено в конвейер: тег-грамматика POS/NEG-2) |
| Кин ≠ гарнитура (раса делает физическую работу) | species.json 74 (pos_tags, clarifiers) — независимое планировочное измерение | core/species; species-строка concepts.md | **ACTIVE-V2** |
| ULTIMATE DICE (раздача кубиком, броски записаны) | ultimate-dice.json — потребителей кода 0 | V1-протокол MERCURY (историч.) | **HISTORICAL/UNVERIFIED** — см. SOURCE-COVERAGE; ценность (протокол раздачи) описана в манифесте фундамента как источник механики разнообразия VM-058, кодом не потребляется (вне полномочий фазы 2 менять) |
| Дрессер: одет/не одет/чем прикрыт; слоёная чёткость ≤2 слоя; dead-ткани | carriers U/L-классы + gar_f + LAWS §3/§6 | механики VM-021/VM-019; law/prompt гейты | **ACTIVE-V2 + RECOVERED** (словари складок/состояний WP-4 подключены к механикам) |
| Экспозиция-класс COVER/PROCESS/LINGERIE/CLOTHED-TIGHT/SHEER | dresser.json y_stack; y_cards | Y-выбор (recipe); VM-043 | **ACTIVE-V2** |
| SALON-причёски, hair-eye библиотека | salon 72, hair-eye 51 | билдеры партий | **ACTIVE-V2** |

### VENUS — «ЧТО ПРОИСХОДИТ» (Y-сборка, сцена, свет, свидетель)

| Принцип | Актив | Потребитель | Связка |
|---|---|---|---|
| Y-first: слот с заявкой собирается ОТ Y-карты (5 компонентов: экспозиция+поза+POV+камера+профайлинг) | recipe.y_card + CAM→A-конверсия + weave 1:1 | visual.recipe_material; yStamp-гейт (quality.py) | **ACTIVE-V2**; механика VM-043 (WP-1: Y-сборка — пять компонентов вместе) |
| Паттерн карты копипастом 1:1 (В34/В35) | weave_text рецепт ↔ POS-слот | yStamp-гейт (quality.py:545) | **ACTIVE-V2** |
| Камера-закон B9: кластер первым (первые 10–20 токенов), «viewed from …» | pos.camera; check_weave_camera_crop | LAWS §13; VM-035 | **ACTIVE-V2** |
| Свет НА зоне заявки, не в декорациях; свет-поведение | lights LT01–16 (pos-фрагменты «hard side light carving…») | law §14; single_light_guards; VM-029/VM-031 | **ACTIVE-V2 + RECOVERED** (WP-3: recipe.light → предложение светом-поведением — закрыт F3-кандидат «подключить light») |
| Свидетель кадра (объект-третий-глаз) | theme_words/props | VM-050 (WP-1: свидетель — механика со статусом) | **RECOVERED** (было NICHE-практикой V1; теперь адресуемая механика) |
| Блокеры сняты (нет запертой двери на зоне заявки) | negDressGuards-семья | policy/lights/prompt гейты | **ACTIVE-V2** |
| Контакт-геометрия пропов (именованные анкеры конечностей) | LAWS §6; урок P14 | VM-048 + contact-mechanics.json (WP-4: анкеры словарём) | **RECOVERED** (словарь контактов: хват/нажим/опора/скольжение/щипок) |
| Кинетика K (физика слота) | carriers D-класс; motion hem (C3-05) | VM-023 | **RECOVERED** (механика кинетики-инерции со статусом и промпт-языком) |

### EARTH — «КАК звучит промптом» (сборка, PROSE PLUS v3)

| Принцип | Актив | Потребитель | Связка |
|---|---|---|---|
| PROSE PLUS v3: данбоору-скелет + ≤30% рисуемой прозы; В66 «каждое слово рисуется» | prose_gate (5 классов, доля прозы >30% — WARN) | batch.build (незамороженные) | **ACTIVE-V2** |
| SLOT BUDGET (CLOCK §5.2): Y-weave 1 · channel 1 · видимых вещей ≤2 · marks 0–1 · gimmick 0–1 · oc_hook ≤1/батч · якоря темы 1–3 ПОСЛЕ claim | бюджет: POS_WORDS_HARD 220, prose-доля, prop_guards | format_gate; prose_gate | **ACTIVE-V2** (числовая часть); ритмовка слота — METHODOLOGY |
| ONE-MINUTE TEST (верх промпта заряжен телом/заявкой) | концепт-флаг + WARN; класс «R-бейдж без раскрытия» | prose_gate / claimPhysics | **ACTIVE-V2** |
| Прегарероб-кулдаун | rotation_window (LAWS §7/§22) | batch-окно (batch.py:275–280) | **ACTIVE-V2** |
| Закон света: поведение, не прибор (+ таблица замены прибора) | lights.slot_light_check + scene_light_guards (NEG против спавна) | batch WARN | **ACTIVE-V2**; WP-1: VM-029 со словарём замен |
| Слова темы по делу (предмет легален, IP — нет) | theme_words{legal/never} | check_conflicts; policy | **ACTIVE-V2** |
| Преф-печной контур: круг 1 (слот) + круг 2 (батч) | гейты качества + diversity_report | batch.build | **ACTIVE-V2** (породил гейтовую сетку V2) |
| Детали-слой В32 (≥2 фишечки-ФОРМЫ) | detailsGate-наследие → качественная сетка V2 | prose_gate требование полей | **ACTIVE-V2**; VM-053 |
| Тег-порядок В38 (основное — сразу) | POS_FIELDS порядок полей = порядок токенов | assemble_pos | **ACTIVE-V2**; VM-040 |

### FURNACE — «ГДЕ ошибки, ЧЕМУ учит машина» (ревью, блокнот, петля)

| Принцип | Актив | Потребитель | Связка |
|---|---|---|---|
| Петля само-обучения: квитанция → классы → ledger → факт-сверка В56 → урок в закон/гипотезу | LAB-петля V2: verdicts → render_observations → author_delta → techniques/canon | core/lab.py; calibration.json | **ACTIVE-V2** (перевоплощена: furnace-ledger V1 — историч., его роль несёт WORK-QUEUE + постмортем-линия reports/) |
| «Гейты чисты ≠ факт» (renderqc против вердиктов) | proof_type=author_render_verdict; outcome-индекс WP-2 | tools/outcome_index.py | **RECOVERED+РАСШИРЕНО** (индекс — обратный поиск «механика → доказательства», которого печь V1 не имела) |
| Класс ≥2 партий = кандидат в закон | постмортем-процедура (P03→гейт, P20→гейт, dual-layer→WARN) | prompt.py (уроки в гейтах) | **ACTIVE-V2** (каждый класс — гейт + регресс-тест №17) |
| Эксп-результаты → пояс гипотез | H0–H9 зарегистрированы (WP-5) + EXP-поля маршрутов | hypotheses.json; routes.json exp_support | **RECOVERED** (пояс V1-файл — историч.; фаза 2 связала гипотезы с механиками и маршрутами, статус меняется только вердиктом) |
| Режимы CLOCK/LAB/SURGERY/SPECIAL | contract.mode | batch.build | **ACTIVE-V2** (mode в контракте; SO-полка отдельная) |
| ЮПИТЕР-вкус / САТУРН-квоты / УРАН-музей / НЕПТУН-архив | taste.py (снимок), квоты в carrier-laws, golden-corpus (UI «Память»), verdicts/LIVING-NOTES | прилавок/архив | **HISTORICAL** (V1-космология как организующая метафора; функции живут в соответствующих активах V2) |

### Солнечная система V1 — связки, не вошедшие в V2 напрямую

- **Стыки L1–L4** (контракты между сеансами) → в V2 заменены единой моделью
  contract.json (concepts+slots+theme) — **законсервировано осознанно**;
  функция стыков (не пускать дыру дальше) живёт в гейтовых сетках.
- **Станция окна** (window.py, один прогон на батч) → rotation_window в
  batch.build (машина, один расчёт) — **ACTIVE-V2**.
- **Станция исследования (тема гуглится ДО шторма)** → исследовательская
  карточка брифа; в V2 — карточка темы в theme (axioms/echo_vocabulary) —
  **METHODOLOGY** (практика брифинга, не дата).
- **Право на бунт (≤2, hard-флоры не гнутся)** → авторская прерогатива;
  hard-флоры = LAWS §2 (не тронуты) — **METHODOLOGY**.

## 2. COMPOSITION-MANUAL (Cole/Grok, этапы A–E)

| Принцип CM | Актив | Потребитель | Связка |
|---|---|---|---|
| **Этап A** — анти-стерильность: H-11 тройка (вес+вещь+взгляд), H-12 фаза; семьи A1–A10 | poses.json 586 (64 семьи, preferred_cams) + BEAT_POOL | концепт-валидация; сетка разнообразия | **RECOVERED в WP-1**: VM-008/VM-009/VM-010/VM-011/VM-012/VM-013/VM-014 — каждая семья мануала стала адресуемой механикой с промпт-языком |
| A0 «почему стерильно» (5 причин) | диагностики II-07 | advisory-доки | **METHODOLOGY** (диагностическая рамка) |
| A10 матрица ротации | diversity_report + rotation_window | гейты | **ACTIVE-V2** |
| **Этап B** — три оси камеры; D-лестница D1–D8 + квоты B6; семантика углов B2/B4; F-семейства B3; связки D×A B5; B9 камера-первая; B10 ошибок камеры | camera.json (лестницы+квоты) + LAWS §13 | batch/prompt гейты; VM-035…VM-044 | **ACTIVE-V2 + RECOVERED в WP-1** (VM-036/037/038/039/040/041 — словари камеры стали механиками; кроп-семьи Danbooru — crop-framing.json WP-4) |
| Камера × жанр B7 / × тир B8 (доставка тира камерой) | genre_camera_map/camera_tier_effects (снимок) | V1-машины; advisory | **RECOVERED в WP-1**: VM-054 (четырёхслойная доставка тира — C2–C5) + маршруты RT-06 |
| **Этап C** — иерархия тиров C0; object claims C2; «как показано» C3 (Forbidden Camera C3-01, Cropped Claim C3-02, Silhouette C3-03, Scale Voyeur C3-07, Power Low C3-08); «зачем показано» C4; импликации C5; пакеты α–κ C6; квоты C7; NEG-оружие C10 | канон A1–A34 + rplus-pos-templates + relationships | rplus_hardening §9; VM-054/VM-055 | **ACTIVE-V2** (канон) + **RECOVERED в WP-1**: VM-055 (импликации), VM-052 (отсечки), VM-042 (вуайер-рамка); пакеты α–κ связаны с маршрутами RT-01…RT-08 |
| C12 чек-лист R+-слота; C13 анти-паттерны |Drawable-формула §1 + §9 hardening | LAW6/rplus_hardening | **ACTIVE-V2** |
| **Этап D** — матрица «смысл/мусор» D0; кластеры γ/α/δ/ε/ζ/β/OC/PG-bridge/EXP; ритмы D10; запрещённые комбо D11; сборочный шаблон D12; метрики вердикта D14 | combos.json C01–C50 + relationships 292 | oracle_usage_report; VM-057/VM-058 | **RECOVERED в WP-1**: VM-057 (комбинаторика), VM-058 (ритм/анти-моно); маршруты RT-01/RT-08 инкапсулируют кластеры γ/α/β/D7 |
| **Этап E** — хронология/вердикты-якоря E2; законы H-10/11/12 E3; свод законов E7; ритуал писца E13 | LAWS + вердикты | методология | **METHODOLOGY/HISTORICAL** (свод — право; якоря — Evidence-слой) |

**Дубликаты избегнуты** (директива §2.1): один принцип — одна каноническая
запись. Примеры: «камера-первая» = LAWS §13 (право) → VM-035 (механика)
→ гейт check_weave_camera_crop (исполнение): одна суть, три роля, ссылки
друг на друга; «анти-стерильность» = H-11 (CM) → VM-008 → poses-семьи;
«свет-поведение» = LAWS §14 → VM-029 → lights.slot_light_check.

## 3. ЧТО ИТОГОВО ВОССТАНОВЛЕНО ФАЗОЙ 2 (вклад ARS/CM в активную систему)

1. **55 из 58 механик фундамента несут source_refs в ARS/CM/LAWS** —
   методология перестала быть «цитатой в отчёте»: каждый её принцип
   адресуем (VM-id) и потребляем (планирование WP-3, LAB WP-7).
2. **Словари WP-4** (складки/материал×свет/кожа/кроп/мимика/контакты)
   закрывают гэпы, которые фаза 1 нашла именно в CM/ARS (Hogarth-складки,
   Danbooru-crop, свет-поведение, свидетель, контакт-анкеры).
3. **Маршруты RT-01…RT-08** инкапсулируют пакеты α–κ и кластеры D-этапа
   как планировочные пути с якорями-вердиктами.
4. **H0–H9** связали пояс гипотез ARS (SOL/FURNACE) с механиками и
   маршрутами; статусы — только через вердикт.
5. **Ни один принцип не скопирован текстом в «интеграцию»**: всё —
   машиночитаемые записи со ссылками на источники (source_refs).

## 4. ЧТО ОСТАЛОСЬ ИСТОРИЧЕСКИМ (осознанно)

- V1-машины (gates.py/validate/oracle.py снимка) и их реестры
  (rating-techniques 180, gates.json 1.38, moves/furnace-ledger) —
  обслуживают прилавок/V1-аудиты; их знание описано в манифесте и
  SOURCE-COVERAGE как HISTORICAL/UNVERIFIED, перенос — решение автора.
- Космология (ЮПИТЕР/САТУРН/УРАН/НЕПТУН) — организующая метафора V1;
  функции живут в taste/квотах/golden-corpus/архиве соответственно.
- ULTIMATE DICE / engines / engine-forge / facts / body — см.
  SOURCE-COVERAGE (UNVERIFIED, содержимое описано, не удалено).

---

*Согласованность: модель — UNIFIED-KNOWLEDGE-MODEL; покрытие активов —
SOURCE-COVERAGE; реализация — PHASE2-IMPLEMENTATION; проверка — PHASE2-QA.*

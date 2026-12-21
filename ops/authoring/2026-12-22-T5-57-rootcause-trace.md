# T5-57 ROOT-CAUSE TRACE — VM-002 / WAIST-UP / ПАЛИТРЫ (Stage C)

**Директива:** «T5-57 AFTERIMAGE — POST-RENDER AUDIT & R/R+ CALIBRATION» §4, §6 (2026-12-22).
**Метод:** только код и текст — файл:строка, grep-числа, воспроизводимые команды. Код НЕ менялся. Рендеров нет — визуальные выводы только авторские (Stage B §0).
**Скрипт извлечения:** /home/z/my-project/scripts/t57_extract.py (вне репо; воспроизводит таблицы ниже из batches/T5-57/contract.json + T5-57.md + реестров).

## 1. Трассировка VM-002: как одна механика дошла до всех 11 R+

**Полная цепочка (проверена):**

1. **Билдер ставит механику в рецепт каждого R+ слота.** `tools/build_t5_57.py` — 11 вхождений `vr={"mechanic_ids": ["VM-002"]…}` (строки 605, 785, 952, 1117, 1340, 1507, 1778, 1983, 2080, 2172, 2261) = все 11 R+ слотов: P01, P04, P07, P10, P14, P17, P22, P25, P26, P27, P28. Директива §4.3 говорила «все 7 MAIN R+» — фактически **все 11, включая OC P01 и 4 EXP** [grep].
2. **Компиляция рецепта знает фиксированное поле механики.** `core/visual_recipe.py` `MECHANIC_POS_FIELD = {"VM-002": "wardrobe", …}` (строка 174–176) — фразы `prompt_language` механики компилируются в wardrobe.
3. **Проводка вставляет непокрытые юниты в рабочий POS.** `core/visual_recipe.py::apply_proposals` (строка 606) — append-only, идемпотентно; вызывается `core/batch.py` для контрактов с маркером `visual_recipe_apply` (T5-57 несёт маркер — build report 73023ee).
4. **Фразы механики фиксированы в реестре.** `data/visual-foundation/mechanics.json:84–85` — `prompt_language: ["bare shoulder framed by the dark strap line", "skin window between the harness bands"]` (запись VM-002 «Обрамление кожи конструкцией», :65).
5. **Финальный POS: 11/11 слотов содержат обе фразы.** [grep] `bare shoulder framed by the dark strap line, skin window between the harness bands` — 11 вхождений: P01 P04 P07 P10 P14 P17 P22 P25 P26 P27 P28.

**Содержание механики:** VM-002 — «кожа/тело через конструктивные окна: линии выреза, крой, открытое плечо; интимную подачу без раздевания», `confidence: "advisory"`, `status: "documented"`, конфликтов не имеет. Директива §4.2 права: это ОДНА из 58 механик фундамента, а не база для каждого R+. В партии она применялась вслепую к содержанию слота:

- P07 — носитель компактный **принт** (A5): в гардеробе нет никаких «harness bands», фраза вставлена о несуществующей конструкции;
- P17 — носитель **рука-полка** (A23): «harness bands» отсутствуют;
- P27 — **bikini top, удерживаемый руками** (A28): харнесса нет;
- P22 — «полоса пара» (A7): «dark strap line» противоречит паровой полосе;
- P25/P26/P28 — экспериментальные константы-носители (лента/полоски/подполоса).

То есть служебная фраза побеждала содержание слота в 8 из 11 случаев минимум [текст]. Обе претензии автора подтвердились кодом: «прикрытие предметом/полосой/паром/ремнём или тканью» — carrier-первичность, и повторяющийся «skin window» — wired-фраза.

## 2. Трассировка waist-up: 11/11 R+ на D3

1. **Клетки концептов.** Все 11 R+ слотов в concepts.md/T5-57.md имеют shot **D3** (полу-корпус) × F2 (трети); углы: A02×4, A09×2, A01×2, A14/A03/A08. Выбор D3 для всей R+ группы сделан на этапе планирования концептов (бриф/билдер), НЕ проводкой.
2. **Канон даёт тот же дефолт.** `data/rplus-calibration/canon.json` — у **33 из 34** техник A1–A34 поле `camera: ["waist-up three-quarter view"]` (единственное исключение A31 «cowboy shot from below»). Канон-техники R+ заявки маршрутизируются в POS через `apply_canon_template` (`core/rplus_hardening.py:619`) — их camera-массивы попадают в POS при отсутствии покрытия.
3. **Шаблоны T5-53 несут тот же дефолт.** `data/rplus-pos-templates.json` — во всех 10 семьях (mesh/harness/latex/ribbon/hands/tape/book/fan/bouquet/polaroid) `camera: ["waist-up three-quarter view"]` + `camera_rules: "waist-up / 3/4 front, НЕ full-body на мелкий объект"`.
4. **Финальный POS.** [grep] «upper body shot, waist up» — **19 слотов из 33** (все 11 R+ + P05/P06/P15/P18/P29/P30/P32/P33). «cowboy shot, mid-thigh up» — 9; «extreme wide» — 1 (P09); «wide» — 3.
5. **Капы camera.json нарушены (WARN-уровень, не гейт).** `thread5/specs/camera.json` batch_caps: `distance_min_distinct: 5` — фактически **4** (D3/D4/D6/D7); `single_distance_max_pct: 40%` — фактически **D3 = 19/33 = 58%**; R+ группа — **100% D3**. Капы документированы как ручные («капы в headerContract не добавлены — WARN-счёт в квитанции»), гейт их не останавливал.

Итог по R+: **один верхний кроп — дефолт всей группы**, при том что история успеха знает другие камеры: T5-43 visual reference — 8 подтверждённых R+ с камерами «over-shoulder / slightly below / low sightline / обрез по бедро-лоб / three-quarter / через передний план» (reports/t5-43-visual-reference-2026-12-07.md §3). Прямая демонстрация, что R+ не требует waist-up.

## 3. Ответ на вопрос §4.6: LAW/канон требуют carrier — или проводка слила классы?

**По коду и актуальным тестам — слияние произошло в производственном контуре, НЕ в законе:**

- **LAW-2.2** — оценочный словарь сигналов (advisory); требования «carrier во всех R+» не содержит. Актуальные тесты: `tests/test_t5_53_rplus_hardening.py` (27 тестов §7 постмортема T5-53), `tests/test_rplus_canon_cole.py`.
- **canon.json** `formula_classes`: **carrier** («§1 bare + carrier covering nipples + anti-fill»), **object** («гарды §3 + §1»), **bare-state** («механика — состояние верха (open/peel/lift/wet); §1-carrier НЕ обязателен, bare-state в тексте обязателен»), **exposure** («механика — сама экспозиция»). Правило канона: «claim R+ ⇒ обязан один из A1–A34 в wardrobe + bare-state + anti dual-layer» — класс не предписан.
- **Фактический состав A1–A34:** carrier ×24, object ×1 (A5), bare-state ×6 (A8 open shirt, A9 half-peel, A10 wet shirt, A13 zipper low, A21 tee lifted, A22 track jacket open), exposure ×3 (A15 cleavage, A16 cameltoe, A25 glass press). Три законных не-carrier пути существовали всё время.
- **Производственная проводка ТРЕБУЕТ carrier для заявки R+:** `core/rplus_hardening.py::rplus_claim_requires_bare_and_carrier` (:183–219) — статусы `missing_bare` / **`missing_carrier`** («нет носителя НА линии груди… носитель обязан быть drawable-фразой»); bare-state-only дизайн (например, A8 без носителя) получает `missing_carrier`. Уровень по умолчанию WARN/REPORT (FAIL — только по решению автора через `rplus_hardening_fail`), но сигнал планировщику однозначен: R+ = carrier.
- **Шаблоны `rplus-pos-templates.json`:** формула §1 «open/bare upper + carrier covering nipples + anti-fill» — все 10 семей carrier-класса; `genre_outcome_claim_cap`: failed → PG-13, half → R.
- **Билдер T5-57** выбрал для всех 11 R+ carrier/object-техники (A3/A5/A6/A7/A12/A14/A20/A23/A26/A28/A29) + VM-002 на каждый.

**Вердикт:** законных требований «carrier во всех R+» нет (канон разрешает 4 класса; LAW-2.2 не про носители). Слияние в carrier-first — результат трёх производственных слоёв: (1) §1-check жёстко требует carrier-фразу для заявки R+, (2) шаблоны T5-53 несугgerо-формулу и camera «waist-up three-quarter view» в каждой семье, (3) билдер поставил VM-002 + carrier-техники + D3 на все 11. Реестры создали давление (канон: 24/34 carrier-класса и 33/34 camera «waist-up three-quarter view»; словарь advisory знает только tape/handbra — отсюда 11 WARN «R+ без явной механики прикрытия» в квитанции T5-57), но выбор — сборочный, не законодательный. **Ничего в LAW/каноне/порогах не менялось (§8): вывод — для решения автора в Stage D.**

## 4. Полный palette/light trace (§6 директивы)

### 4.1 Таблица слот → palette_id → light_id → фактические свет/цвет фразы POS

| Слот | palette_id | light | LT-фраза в POS | Доп. световые фразы (источник) |
|---|---|---|---|---|
| P01 | P88_COBALT_ROAD | LT04 | one pool of hard light…edges swallowed | — (ML-METAL «polished hardware…») |
| P02 | P42_PRE_DAWN_STILL | LT13 | cold dawn light with the first pink degree | — |
| P03 | P60_FIRE_ASH | LT02 | backlight rim tracing (модиф.) | — |
| P04 | P108_STAGEDIVE_CRIMSON | LT09 | light splitting the face in half | skin sheen subsurface (ML-SKIN-SURFACE) |
| P05 | P209_GRAPHITE_MONO | LT12 | flat silver storm light, no shadows | sweat sternum (VM-047) |
| P06 | P215_CYANOTYPE_BLUE | LT06 | cool moonlit wash…, night-blue depth | sweat sternum (VM-047) |
| P07 | P276_POCKET_DENIM_DUSK | LT04 | one pool of hard light… | skin sheen (ML-SKIN-SURFACE) |
| P08 | P87_ICE_SHEET_FIRSTLIGHT | LT06 | cool moonlit wash… | **raking side light + warm amber pool (VM-029)** |
| P09 | P166_GLACIER_STEEL | LT06 | cool moonlit wash… **×2 (style-хардкод + проводка)** | looking back over shoulder (VM-011) |
| P10 | P15_INDUSTRIAL_STEEL | LT11 | warm uplight…chin lit from beneath | skin sheen (ML-SKIN-SURFACE) |
| P11 | P51_RAIN_STAINED_GLASS | LT05 | low slanted golden-hour… | raking side light + warm amber pool (VM-029); own reflection (EXPR-MIRROR-CRITIQUE) |
| P12 | P37_BLOOD_MOON | LT06 | cool moonlit wash… | looking back (VM-011) |
| P13 | P283_NIGHT_VENDING_GLOW | LT04 | one pool of hard light… | crimson ribbon (VM-032) |
| P14 | P116_AFTERGLOW_EMBERS | LT04 | one pool of hard light… | thin fabric glowing (ML-SHEER) |
| P15 | P137_TRAIN_NIGHT_NAVY | LT06 | cool moonlit wash… | looking back (VM-011) |
| P16 | P242_OPERATOR_NIGHT_REEL | LT04 | one pool of hard light… | raking+amber (VM-029); own reflection |
| P17 | P141_PHASE_GLASS | LT04 | one pool of hard light… | skin sheen (ML-SKIN-SURFACE) |
| P18 | P288_PHOSPHOR_GRADE | LT15 | cool underlight of a screen… | raking+amber (VM-029) |
| P19 | P69_EMBER_FROST | LT11 | warm uplight… | strap line pressed (VM-006) |
| P20 | P289_CANARY_SIGNAL | LT12 | flat silver storm… | looking back (VM-011) |
| P21 | P43_OCEAN_DEEP_PRISM | LT10 | caustic reflections…bright nets | raking+amber (VM-029) |
| P22 | P295_GLOWWORM_THREAD | LT03 | strong light from behind…silhouette reading through the cloth | — (пар-носитель A7) |
| P23 | P07_FROST_LAVENDER | LT05 | low slanted golden-hour… | looking back (VM-011) |
| P24 | P299_EMBER_FAN_PLUM | LT11 | warm uplight… | raking+amber (VM-029) |
| P25 | P261_AURORA_VEIN | LT06 | cool moonlit wash… | — |
| P26 | P270_GLASSBITE_MINT | LT06 | cool moonlit wash… | skin sheen (ML-SKIN-SURFACE) |
| P27 | P185_SALT_GLASS | LT12 | flat silver storm… | thin fabric glowing (ML-SHEER) |
| P28 | P205_TERMINAL_DAWN | LT12 | flat silver storm… | skin sheen (ML-SKIN-SURFACE); «nipples spilling over its edge» (A12) |
| P29 | P264_SPORE_GLOW | LT06 | cool moonlit wash… | looking back (VM-011) |
| P30 | P190_POND_GLASS | LT05 | low slanted golden-hour… | looking back (VM-011) |
| P31 | P231_BITTEN_PEACH_JUICE | LT12 | flat silver storm… | crimson ribbon (VM-032) |
| P32 | P311_PRISM_LANDING_DUSK | LT05 | low slanted golden-hour… | looking back (VM-011) |
| P33 | P275_URANIUM_GLASS_GLOW | LT15 | cool underlight of a screen… | raking+amber (VM-029) |

### 4.2 Частоты повторов в финальном POS [grep]

| n | Фраза | Источник |
|---|---|---|
| 8 | cool moonlit wash over everything, silver on the curves, night-blue depth | LT06 (реестр 16 LT, фиксированные фразы) |
| 7 | raking side light holding the edge, warm amber pool across her collarbones | VM-029 prompt_language (mechanics.json:1180) — wired 7 слотам |
| 6 | soft skin sheen, subsurface warmth at the edges | ML-SKIN-SURFACE (material-light.json; variant_refs ×6) |
| 5 | flat silver storm light, no shadows, everything honest and exposed | LT12 |
| 5 | one pool of hard light in the surrounding darkness, the edges of the frame swallowed | LT04 |
| 5 | one pool of hard light… (итого LT04) | — |
| 4 | low slanted golden-hour light, long shadows, warm edge on the skin | LT05 |
| 3 | warm uplight rising from below…, chin lit from beneath | LT11 |
| 2 | cool underlight of a screen glowing on the face and chest | LT15 |
| 2 | sweat beading on the sternum, breath quick on parted lips | VM-047 (physiology) |
| 2 | thin fabric glowing where light passes through | ML-SHEER |
| 2 | the strap line pressed into the skin, fabric creased where the hand was | VM-006 |
| 2 | eyes to her own reflection, appraising | EXPR-MIRROR-CRITIQUE |
| 2 | one crimson ribbon on the grey field | VM-032 |
| 8 | looking back over the shoulder, gaze pinned to the task at hand | аффект-юниты (VM-011-семья) |
| 9 | viewed through a foreground element (doorway, curtain, rail) | камера A10 |
| 11 | bare shoulder framed by the dark strap line, skin window between the harness bands | VM-002 (§1 выше) |
| 19 | upper body shot, waist up | камера D3 (§2 выше) |
| 1 | cool moonlit wash… (style-копия, обрезанная) | **хардкод билдера** (tools/build_t5_57.py:1043) — у P09 фраза продублирована: проводка LT06 в scene + копия в style |

### 4.3 Световая концентрация

LT-коды партии (contract.json): **LT06 ×8, LT04 ×6, LT12 ×5, LT05 ×4, LT11 ×3, LT15 ×2, LT02/LT03/LT09/LT10/LT13 ×1** — 11 уникальных из 16 (капы lights.json: light_min_distinct 6 — соблюдён; single_light_max_pct 35% — LT06 = 8/33 = 24% — соблюдён).

Но по температурным семьям: **холодные/тёмные LT04+LT06+LT12+LT15 = 21/33 (64%)**, тёплые LT05+LT11+LT13 = 8, драматически-нейтральные LT02+LT03+LT09+LT10 = 4. Плюс VM-029 добавляет тёпло-янтарную пару поверх у 7 слотов (P08/P11/P16/P18/P21/P24/P33) — часто ПОВЕРХ холодного LT (P08/P16: LT06/LT04 + amber pool; P18/P33: LT15 + amber pool). Итоговый ландшафт: «ночная синь + серебро + янтарный блик» — как в отзыве автора.

### 4.4 На каком этапе возникает повтор (ответ §6.2)

| Этап | Результат проверки |
|---|---|
| 1. Планирование палитр (palette_id) | **33 уникальных id, дублей 0** — повтор НЕ здесь. НО пул отбирался тематическим фильтром билдера `_REL_WORDS` (tools/build_t5_57.py:184–194: NEON/GLOW/DARK/NIGHT/VOID/INK/MOON/EMBER/…) — все 33 палитры из ночного/тёмного сегмента фонда 335: тематическая однородность заложена здесь |
| 2. Palette registry (palettes.json) | **Палитры до финального POS не доходят вовсе**: `sd_fragment`/`dominant`/`accent1/2` не используются ни в core/, ни в билдере (grep sd_fragment → только скрипты сборки реестров); `palette_id` проверяется только на окно ротации (core/batch.py:318). Разнообразие палитр — номинальное, в пикселях его нет |
| 3. Light registry (lights.json) | 16 фиксированных фраз; выбрано 11 кодов; холодная семья 21/33; фраза LT06 идентична у 8 слотов — главный источник «одной цветовой схемы» |
| 4. Recipe apply (механики/варианты) | VM-029 ×7 (raking+amber), ML-SKIN-SURFACE ×6, VM-011 ×8 (looking back), VM-047 ×2, ML-SHEER ×2, VM-032 ×2, EXPR-MIRROR-CRITIQUE ×2 — второй слой повторов поверх света |
| 5. Style suffix (билдер) | 1 хардкод дублированной LT06-фразы (P09 — двойная вставка одного юнита) |

Вывод: повтор возникает на этапах 3–4 (световой реестр + проводка механик) и подготавливается этапом 1 (тематический фильтр палитр), при том что сам палитровый реестр (этап 2) в POS не участвует. Палитровая система партии выглядела разнообразной (33 id) и не работала в кадре.

### 4.5 Различение цветовых ролей (§6.3)

В T5-57 смешаны пять ролей цвета: (i) палитра сцены — фактически задана LT-фразой; (ii) цвет источника afterimage — слот-специфичен (циан/магента/белый прямоугольник…) — единственный слой, где разнообразие реальное; (iii) цвет положительного/негативного следа — слот-специфичен (янтарный контур/бледно-циан/зелёное поле); (iv) цвет кожи — «silver on the curves»/«warm edge on the skin» из LT-фразы; (v) световая температура — LT-семья. Автор видит «близкие палитры», потому что (i)+(iv)+(v) совпадают у большинства слотов, хотя (ii)+(iii) различны: **точная цветовая физика следа на однообразном окружении**. Директива §6.6 подтверждена: тема AFTERIMAGE стала поводом залить всё сине-цианово-серебряным — ночь у ~21 слота, дневных/интерьерных/земляных/jewel-tone решений в партии нет (единственные тёплые островки — LT05/LT11/LT13 при золотом/углевом характере, тоже из одного набора).

## 5. Историческая калибровка (§3.2 директивы — что сверено)

| Источник | Ключевые факты для этого трейса |
|---|---|
| data/rplus-calibration/author-delta-2026-12-17.json (T5-52) | вердикты T5-52: R+ ×7 / R ×16 / PG-13 ×9 / SFW ×1; A-подтверждения standalone-носителей без tape-93: mesh P25, harness P26, latex P29, stage-harness P01; R2.5 «R+ слот ≠ proof of claimed carrier»; R2.6 verified-only; standing_principle «R+ = функция носителя в кадре, не синоним tape-93» |
| data/rplus-calibration/author-delta-2026-12-13.json | «Apron is R»; «Damp fabric cling — R, conditional»; рендер-зависимость sheer-зон; калибровка по авторским вердиктам, не GPT advisory |
| reports/T5-53-RPLUS-ASSEMBLY-POSTMORTEM.md | 18 заявок R+ → доставлен только tape P04; созданы rplus-pos-templates.json (10 семей, формула §1, camera «waist-up three-quarter view» в каждой) — **источник waist-up-дефолта**; §1-check carrier-on-line |
| reports/T5-55-POSTMORTEM.md | §3.1: успешная формула R+ = объект-носитель + named coverage-state + bare + анти-bra (P04/P05/P24 ✓ при advisory SFW(5) — словарь слеп); §3.2: R-дизайн 15 слотов → 7 R / 8 SFW, выжившие имели усилители видимости (мокрая ткань/подъём слоя/прозрачность), провалившиеся — линию под слоями в широких кадрах; playbook создан 2026-12-20 |
| docs/RPLUS-COMPOSITION-PLAYBOOK.md | §1 «Запрет: превращать наблюдения в один обязательный текстовый шаблон… Переносить «covering her nipples» дословно в каждый R+ слот — анти-паттерн»; §4 «носители/состояния/поддержка кадра разные — один и тот же набор ответов у двух слотов — маркер дублирования»; §5 «нет обязательного текста» |
| reports/t5-43-visual-reference-2026-12-07.md | 8 подтверждённых R+ с разными камерами; «руки всегда при деле»; материал-носитель с тактильным глаголом; различие фаворитов P20/P23 «носитель = прикрытие» |
| thread5/specs/camera.json (born) | авторская установка 2026-11-03: «поза делает половину работы, а не твои вот эти соски через ткань»; 2026-11-05: «камера — одно из важных частей композиции» |
| data/calibration.json render_observations (198) | T5-47 R+×3; T5-48 R+×6; T5-49 R+×18; T5-50 R+×8; T5-52 R+×7; T5-55 R+×10 — доставка R+ зависела от носителя, не от камеры |

**Синтез:** урок T5-53 «R+ = drawable-формула носителя» партия усвоила идеально (10/11 — лучший R+-процент в истории, tape-семьи 0). Урок T5-43/T5-55 «носитель ≠ один и тот же кроп и одна и та же служебная фраза» — не усвоен: §1-фикс T5-53 (шаблоны+чек) легли поверх без композиционного слоя, а playbook от 2026-12-20, прямо запрещающий унификацию, не вошёл в проводку билдера (проверяемо: `rplus_composition` у слотов заполнен, но camera/механика не диверсифицированы).

## 6. Что доказано и что остаётся гипотезой

**Доказано [код/текст]:**
1. VM-002 wired во все 11 R+ (билдер:605…2261 → MECHANIC_POS_FIELD wardrobe → apply_proposals → 11 фраз в POS);
2. «upper body shot, waist up» — 19/33 POS, все 11 R+ на D3, капы дистанций нарушены (4 < 5; D3 58% > 40%);
3. носитель в R+ требовала производственная проводка (§1-check missing_carrier + шаблоны), не LAW/канон (formula_classes допускают bare-state/exposure);
4. световой повтор: LT06×8/LT12×5/LT04×6 + VM-029×7 + 1 хардкод; палитры (33 id) до POS не доходят; пул палитр тематически сужен фильтром билдера;
5. R-слоты: линия белья в составных юнитах без усилителей видимости (у выживших T5-55 были), дальние кадры (P09/P20) убивали деталь.

**Гипотезы [нужны изображения]:**
- вклад рендера в уплощение линий белья у 12 SFW;
- читаемость afterimage-фаз (E1–E9) — статусы open;
- точная визуальная близость палитр (авторский отзыв — единственный источник).

Дальше — Stage D: ops/authoring/T5-next-R-RPLUS-architecture-proposal.md (без внедрения, до апрува автора).

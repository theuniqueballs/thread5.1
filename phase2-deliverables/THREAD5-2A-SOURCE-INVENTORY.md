# THREAD5.2a — ДОК 3 · ПОЛНЫЙ ИНВЕНТАРЬ ИСТОЧНИКОВ (SOURCE AUDIT)

**Директива:** ILON — THREAD5.2a PHASE 1, Трек C (Complete Thread5 Source Audit).
**Метод:** чтение фактических файлов + трассировка потребителей текстовым поиском по зонам кода (core/, tools/, tests/, scripts_*, thread5/src, ui-*, bot-forge, data/, research/, special/, ops/; исключая node_modules/.runtime*). «ORPHANED» = в просканированных зонах текстовых ссылок на файл не найдено — оговорка: ссылка по другому пути не исключена, статус помечен UNVERIFIED-оговоркой.
**Дата фиксации состояния:** 2026-12-19 (UTC+3 ~04:40). **HEAD:** `9877d13` · **ветка:** v2-beta · **дерево чистое** (0 изменений) · origin/v2-beta синхронен. UI прилавка в момент аудита ПОДНЯТ штатным лаунчером (порт 3000, 54 партии на полке, 13 из них — V2-мосты T5-42-beta…T5-54).

---

## 1. `data/` — КОРЕНЬ ДАННЫХ V2 (11 файлов + 2 каталога)

| Путь | Содержимое | Назначение | Схема (ключи) | Потребители (живые) | Статус | Интеграционная роль |
|---|---|---|---|---|---|---|
| `characters.json` | 113 персонажей (34 OC + 11 гостей + 7 SO + 50 кандидатов + 11 ботов; legacy-поля дословно) | ядро канона персонажей | characters[]: id/name/appearance{kin_race…} | core/characters.py (load_core), core/species.py, tools/build_cast_cards.py, build_t5_51/54 | CANON | Context-уровень таксономии |
| `characters.projections.json` | проекции рендера/ui (render_tags, chat/story/ui_card, essential_locks) | производные карточек | projections | core/characters.py, билдеры | DERIVED | Context (UI-слой) |
| `appearance-locks.json` | обязательные признаки OC: POS-юниты + персонажеский NEG (zia, liebe, meine, ruuj, nier) | защита канона облика | 4 ключа | core/characters.py, build_t5_42/52/53, build_cast_cards | CANON | Context→POS-мост |
| `cast-policy.json` | политика состава 21/3/9, ротация тройки OC, EXP-правила, честность рейтинга, main_rplus_volume soft_target [5,6] | право конвейера | 11 ключей | core/policy.py (standard() — F9: одна точка истины), core/quality.py, core/characters.py, build_t5_42/47, scripts_t548 | CANON | Провод политики |
| `signals.json` | словари сигналов из rating-recipes 1.14.0: полосы, полы закона 81/93/108/120, law_profiles (legacy/LAW-1/2/2.1/2.2), law_non_evidence ×2 | рейтинг-словарь | 12 ключей, dictionaries ×9 | core/quality.py (SignalAnalyzer), core/law.py, core/prompt.py, build_t5_43, authoring_common | CANON | Evidence/пороги |
| `negative-base.json` | база NEG: base_units ×43 (legacy) + base_units_core ×15 (NEG-2) + optional_filters ×28 + гарды-как-данные + scene_light/prop_guards | NEG-право | 16 ключей | core/prompt.py (assemble_neg), core/quality.py, core/lights.py, tools/gen_data.py | CANON | NEG-слой |
| `calibration.json` | 300 сценариев + **165 render_observations** (T5-47/48/49/50/52 × 33) + 5 notes; поля: composition_status, verified/rejected mechanics, render_artifacts, proof_type=author_render_verdict | рендер-факты (LAB) | 9 ключей | core/lab.py, tools/build_rplus_lab.py, 4 теста | RESEARCH (но факт-источник) | **Outcome+Evidence — единственная база рендер-фактов** |
| `species.json` | 74 расы (byte-transfer из снимка races.json v2.7.0: 34 active + 2 gold + 4 banned + R30 quarantine + расширения до R74); pos_tags, clarifiers, wardrobe/light_hook | Species-реестр V2 | version/born/source/law/races | core/species.py, build_cast_cards.py, build_t5_54.py | CANON (восстановлен 2026-12-17) | Context-уровень |
| `rplus-pos-templates.json` | drawable-фразы канона для POS-сборки (источник — fragments.json, категории bare_rplus+carrier) | шаблоны §2/§9 | 9 ключей | core/rplus_hardening.py (load_templates), build_t5_54 (apply_*) | CANON | Technique→POS-мост |
| `technique-inventory.json` | карта восстановления техник 2026-12-18 (T5-54) | инвентарный отчёт | 5 ключей, gaps: 0 | tools/technique_inventory.py | DERIVED (отчёт) | Evidence |
| `bot-migration-map.json` | волны персон B-01…B-11 → v4 | план миграции | 7 ключей | (контекстные ссылки) | CANON | Context |
| `rplus-calibration/` (10 файлов) | см. §4 | R+ LAB | — | — | RESEARCH | — |

**Перекрытия внутри data/:** персонажные данные — characters.json (канон) ↔ characters.projections.json (производные) — разделение чистое. Species: races[] дублируется снимком V1 (там же 74, байт-в-байт; владелец для V2 — data/species.json, снимок — происхождение; проверено: 74=74, 0 расхождений). Rating-словарь: signals.json — единственный V2-владелец порогов; rating-recipes/techniques в снимке — историческое происхождение.

## 2. `core/` — ДВИЖОК V2 (15 модулей, 6676 строк)

| Модуль | Назначение (реальное) | Пишет/читает | Статус |
|---|---|---|---|
| `batch.py` | build(): contract → POS/NEG → гейты → артефакты; FROZEN verify-only (T5-42-beta/T5-43 байт-в-байт) | читает batches/*/contract.json; пишет T5-NN.md, concepts.md, gate-report.md, receipt.json | активен (CLI t5.py build) |
| `prompt.py` | assemble_pos/neg, эпохи NEG (resolve_neg_epoch), конфликт-чек, prose_gate, проверки T5-50-класса (negation_conflicts, entity_guard, weave_camera_crop), dual-layer | negative-base.json | активен |
| `concepts.py` | валидация листа концепций (33, дедуп-подписи, EXP-гипотезы), CONCEPT SHEET; species-строка в сетке при species_epoch | policy.standard(), characters | активен |
| `quality.py` | SignalAnalyzer (advisory), lint_gates, diversity_report (+species), BEAT_POOL, resolve_law_profile | signals.json, cast-policy.json | активен |
| `policy.py` | право в конвейере: состав/OC-ротация/rating_record + oracle: main_rplus_advisory (5–6 soft) + oracle_usage_report | cast-policy.json | активен |
| `law.py` | LAW1–5 гейт-отчёт (literalLanguage/rplusEvidence/negContradiction/claimAdvisory/scoreAnomaly) | signals.json (law_non_evidence) | активен (LAW-гейт REPORT) |
| `rplus_hardening.py` | §1 формула bare+carrier, §3 object-гарды, §4 жанровая матрица, §6 carrier-in-frame, **§9 канон A1–A34**; load_canon/load_templates | canon.json, fragments.json, rplus-pos-templates.json, combos.json | активен (LAW6) |
| `visual.py` | адаптеры над снимком: ladders (D×A×F), Y-карты 617, recipe_material (CAM→A), rotation_window, fund_report | camera/poses/palettes/carriers/lights/races/bodytypes из снимка | активен |
| `species.py` | реестр рас: resolve/pos_tags/diversity/validate (BAN-01..04, R30) | species.json, characters.json | активен |
| `characters.py` | load_core, projections, locks | characters*.json, appearance-locks.json, oc-canon (снимок), guest/special-roster, policy | активен |
| `lab.py` | verdict_template (advisory-колонка, эпохи), anchor_from_verdict, render_observations save/load/upsert (RENDER_OBS_SECTION, proof_type=author_render_verdict) | calibration.json, batches/*/verdicts | активен (LAB-цикл) |
| `ab.py` | A+B-слой: A-архетипы × B-поза; camera_no; regulation_consistency; check_geometry_contradiction | poses.json | активен (WARN) |
| `lights.py` | slot_light_check (свет-поведение, не прибор) | negative-base.json (scene_light_guards), lights.json | активен |
| `bots.py`, `__init__.py` | ростер кузницы/пакет | bot-forge | активен |

## 3. `thread5/specs/` — СНАМОК V1 (~40 реестров + архивы; READ ONLY, но живые адаптеры V2 читают)

Потребители групп: **A** = core/ (V2-движок), **B** = thread5/src (runtime прилавка/оракул), **C** = thread5/tools (V1-машины), **D** = билдеры T5/bot-forge (док-ссылки), **E** = оверлеи/UI.

| Реестр | Записей (факт) | Потребители | Статус операционный |
|---|---|---|---|
| camera.json | D-лестница 8 + angles 16 + framing 8 + **y_cards 617** + grok_presets, genre_camera_map, camera_tier_effects, anti_echo | A(visual), B(oracle-engine, batch-view, 19+ файлов), E | ДВОЙНОЙ владелец: данные V1-фундамента, читаются обеими эрами |
| poses.json | **586 поз**, family_counts (64 семьи), corridor, risk, preferred_cams | A(visual, ab), C(gates/validate/oracle), E | активен |
| palettes.json | **335 палитр** + saturation_doctrine + exp_color_waves | A(visual), C(spec_io/validate/testforge), D | активен |
| carriers.json | **462 записи** в 14 классах + mech_groups 5 (FABRIC/BODY/POSITION/PHYSICS/AMPLIFIER) + core4_law | A(visual), D(SO-отчёты) | активен; **расхождение счётчиков — см. §11.1** |
| bodytypes.json | 24 типа (axes/synergy/avoid) | A(visual), C(testforge) | активен |
| races.json | 74 расы (проверено = species.json) | A(visual — история), data/species.json — перенос | архив происхождения |
| closet.json | 13 полок, CL-коды, gar_f-слой, swimsuit_law | C(gates/pregarment), аудит-доки | историч. активен (V1); V2-словарь одежды наследует |
| dresser.json | каналы/категории/слои + y_stack (классы экспозиции COVER/PROCESS/LINGERIE/CLOTHED-TIGHT/SHEER) | C(gates/pregarment/spec_io/testforge), E(аудит-доки) | историч. активен; классы экспозиции — основа Y-выбора |
| lights.json | 16 типов (pos/reveal/synergy) | A(core/lights, visual), C | активен |
| salon.json | 72 предмета (полки) | C, E-доки | историч. активен |
| marks.json | 42 метки (зона/вес/oc_hook) | C(testforge), E, data/species.json (ссылка) | активен |
| hair-eye-library.json | 51 (hair/eyes/suggestions) | C(gates/validate/testforge) | активен (V1) |
| raw-plus.json | PROSE-шаблон V1, five_locks, sources | B(page.tsx!), C(gates), E(ui-control-room) | активен (прилавок читает напрямую) |
| rating-techniques.json | 180 техник (блоки α–κ, M/I-коды, подавители) | C(gates/rating_score/spec_io), D(build_rplus_lab, cat_a..j — как происхождение), data/technique-inventory | историч.; частично поглощён rplus-calibration (200+29) |
| rating-recipes.json | тиры/полы/спреды render_law | B(oracle-engine.ts!), C(gates/rating_score/testforge), D(gen_data, audit_synth_proof) | историч. активен (oracle-движок прилавка) |
| oc-canon.json | 33 OC-записи + резерв + registries | D(38+ ссылок: bot-forge, SO, characters) | активен (канон тройки) |
| oc-candidates.json | 50 кандидатов (slot/batch/race/bodytype/marks/palette/y_card/oc_hook_mark) | D | активен |
| oc-body-archive.json | тела-архив | контекст | архео |
| gates.json / gate-registry.json | 59 ключей / 52 гейт-описания | C(gates/validate), special/*.gate-report | историч. активен |
| policy.json | V1-политика (channels/engines/ab/reaper) | A(core/policy, quality, characters), C(validate), D(билдеры) | **двойной владелец с data/cast-policy.json** — см. §11.2 |
| golden-corpus.json | 24 золотые записи (claim/delivered/author_note/ph_text) | B(store.ts — прилавок «Память») | активен (UI) |
| delivery-index.json / delivery-stats.json | 67 статусов / 101 каналов (CR-W/B/E/I/D, W≤45%) | C, D, B(oracle draw) | активен |
| niche-archetypes.json (50) / niche-doors.json (21) | архетипы/двери | C(juice-стейджи), D | активен (V1) |
| pools.json / active-pools.json | пул-инвентарь | C(oracle), D | активен (V1) |
| y-trust.json | 22 карточки доверия жребия | C(oracle/spec_io/validate) | активен |
| burned.json (19) / bans.json (13) / facts.json (8) | горелое/запреты/факты платформы | C(gates/validate/window) | активен (V1-право) |
| open-hypotheses.json | 38 гипотез (title/exp_plan/status) | C(gates/spec_io), D | активен (V1 EXP-цикл) |
| moves-ledger.json (7) / furnace-ledger.json (41) | ходы/печь-учёт | C(taste/validate/spec_io) | активен (ARS FURNACE) |
| guest-roster.json (25) / special-roster.json (7) | гости/SO | A(characters), D | активен |
| forge-bridge.json | 17 записей реестра синков (t5↔forge↔bot) | D(INDEX/боты), ops/RECOVERY | активен (V2-зона дублирует в bot-forge/specs/) |
| engines.json / engine-forge.json (5/14) | движки/кузница | **текстовых потребителей не найдено** | UNVERIFIED/архив (см. §11.5) |
| body.json | 14 ключей law-полей тела | **не найдено** | UNVERIFIED (bodytypes_bridge упомянут внутри, но реестр тела V1) |
| ultimate-dice.json | 9 методов + протокол | **не найдено** | UNVERIFIED (ARS MERCURY «ULTIMATE DICE» — протокол описан в ars/02) |
| pregarderobe/ (11 партий + _ledger) | пре-гардеробы партий V1 | C(pregarment) | историч. |
| gate-receipts/ (~120) | квитанции гейтов V1 | C(validate — сверка), архив | историч. |

## 4. `research/rplus-erotic-oracle/` + `data/rplus-calibration/`

| Актив | Записей | Потребители | Статус |
|---|---|---|---|
| главы 01–10 + FULL.md | 10 глав: калибровка/археология/носители-гардероб/позы-камера/фетиши/комбинации/промпт-инжиниринг/примеры/гайдлансы/роадмап | чтение + build_oracle_registry | RESEARCH |
| completion/fragments.json | **124 фрагмент-строки в 10 категориях** (shot 8, bare_rplus 19, carrier 24, r_wardrobe 24, pose_hand 10, gaze 9, material_light 11, anti_fail 5, dirt_stocking 5, other 9); поле count=**177** | core/rplus_hardening.py (FRAGMENTS_FILE), build_oracle_registry | активен как источник §2-проводки; **расхождение 124/177 — §11.3** |
| completion/06-FULL-SPECS ×2, 05-FETISH, 07-FRAGMENT-LIBRARY | данные 50 FET / 50 C | build_oracle_registry → data/rplus-calibration/{combos,fet-directions} | RESEARCH→данные |
| data/rplus-calibration/techniques.json | **229** = 200 (RPLUS-001…200, 10 категорий ×~20) + 29 автор-дельта (RPLUS-201…229, T5-52 вердикты 2026-12-17); поля: description/mechanics/neutral_prompt/conditions/requirements/refusals/risk…, author_rating=null у 200 | UI R+ Lab (/api/t5/rplus), build_rplus_lab, билдеры T5-54 | RESEARCH→производственный словарь |
| relationships.json | **292 пары** (174 усиливающих/18 совместимых/49 контекстных/20 избыточных/10 конфликтных/21 high-risk) с причинами; коррекция фазы 1.1 (реконциля): 263 — стейл-срез билда `8fa8e22` 2026-12-13 | UI (исследователь сочетаний), отчёты | активен |
| canon.json | **A1–A34 + 6 условных + 9 no_list + 4 formula_classes**; planner_rule T5-54+; wiring → rplus_hardening + UI | core/rplus_hardening.py (§9), core/policy.py, core/characters.py, build_t5_44/54 | **канонический словарь механик R+** |
| combos.json (50 C01–C50) / oracle-seeds.json (60 S01–S60) / fet-directions.json (50 FET) | рецепты/сиды/направления | core/rplus_hardening (combos), build_oracle_registry, pol.oracle_usage_report (агрегирует ссылки концептов T5-54: 33/33 слота с oracle-ссылками) | активен |
| sources.json | **24 источника** с силой доказательств (было 21; +SRC-22 V1-арсенал, +SRC-23 Issue #1, +SRC-24 T5-52 вердикты) | UI | активен |
| author-delta-2026-12-13 / -12-17.json | авторские дельты калибровки (33+3 правки) | build_rplus_lab, tests | активен |

## 5. `batches/` — МОДЕЛЬ ПАРТИИ (13 партий V2: T5-42-beta…T5-54)

Структура полного пакета (канон доставки 8/8): `contract.json` (batch_id/mode/law_epoch/neg_epoch/species_epoch/rplus_hardening/oc_canon_trio/theme{axioms,anti,promise,echo_vocabulary,theme_words}/standard/rotation_window/hypothesis/expectations/**concepts×33**/**slots×33**) · `T5-NN.md` (артефакт сборки) · `concepts.md` · `gate-report.md` · `receipt.json` (sha256-стабильный, дата-летучая) · `verdicts.md` (LAB-шаблон/вердикты) · `rating-table.md` (33 строки P01–P33; T5-54+).

**Трассировка concept→POS (ключевой вопрос директивы §3):**
- связка слот↔концепт — **позиционная по id P01–P33** (поле concept_id у слотов отсутствует; концепты и слоты разделяют id-пространство; полей situation/carrier_family/beat/gag_mechanics в POS не переносятся — they информируют дизайн POS вручную/билдером);
- концепт→POS механически проходят: `recipe.y_card` (CAM→A конверсия + weave_text + carrier_refs), `palette_id`, `recipe.pose_ref`, `recipe.light`, `species_id` (через core/species.pos_tags → identity/body), `oracle{fet,combo,fragments}` (→ oracle_usage_report), `rating_evidence` (сигналы/полы);
- **НЕ проходят механически**: situation (глагол+объект), carrier_family (в POS — только как фактически вписанные юниты wardrobe), beat, gag_stack (остаются авторскому артефакту .md);
- рецепт налицо: «concept.info → (человеческое решение дизайнера/билдера) → слот-POS» — планирование формально, сборка содержательно. Это и есть точка расширения фазы 2 (Док 5 §3.1).

Замороженные: T5-42-beta, T5-43 (verify-only, sha 6fbd3cf95c9fbb82 / 3f01a2ae8912379f — байт-в-байт подтверждены ночью 2026-12-18). Исторические verdicts-файлы: T5-43 (8×R+), T5-47 (P03 pending), T5-48 (P02 pending), T5-49 (полные), T5-50 (×8 pending), T5-51 (пустой шаблон), T5-52 (полные), T5-53/T5-54 (пустые шаблоны, 0 меток).

## 6. `tools/` + лаунчер (28 файлов)

`t5.py` (CLI: migrate/validate/characters/signals/build/law/lab/fund/policy/locks/poses/prose/species) · `law_check.py` (LAW-CLI + --hard + rating-table самопис) · `build_t5_42…build_t5_54.py` (билдеры-носители партий; build_t5_54 — specie s/canon/rplus-templates wiring) · `build_rplus_lab.py` + `rplus_lab_data/cat_a..j` (сборка 200 карточек) · `build_oracle_registry.py` (главы→combos/seeds/fet) · `technique_inventory.py` · `export_v2_ui.py` (V2→legacy-мост .md; жанры/рейтинги легаси + SFW) · `verify_bridge.ts` (паритет парсером runtime-копии) · `run_ui.sh` (префлайт V2 → runtime-дерево → оверлеи 2.5 R+ Lab/2.6 SFW/2.7 Control Room → мост → прилавок :3000) · `gen_data.py`, `authoring_common.py`, `docx_to_md.py`, `audit_*`.

## 7. UI (прилавок + оверлеи)

- **Прилавок** (Next.js в runtime-копии, T5_ROOT=.runtime-ui): store.ts (batches/special/docs/specs/ars чтение), oracle-engine.ts (эквивалент rating-recipes score_model + tiers + vectors; seed=batchNo×2654435761), Y/оракул-роуты, FORGE-ростер из bot-forge/specs/forge-bridge.json.
- **Оверлеи** (аддитивные, применяются к runtime-копии): `ui-rplus-lab/` (R+ ЛАБ: 6 разделов, /api/t5/rplus, канон-секция, сессия в .runtime-ui), `ui-control-room/` (ревизия 2026-12-17: семантика/эргономика/красота), `overlay_sfw_rating.py` (SFW-алфавит моста).

## 8. `special/` (42 SO) и `bot-forge/` (10 ботов B-01…B-11)

SO-полка мигрирована в V2 (M4 закрыт); боты: BOT-DOC + special/SO-xx на ботов; forge-bridge.json — реестр синков (V2-владелец bot-forge/specs/, снимок — история).

## 9. Документация

`docs/`: V2-CORE.md (карта ядра; тесты в ней отстают: «155» против фактических 789 — **маркер устарел, non-critical**), THREAD5-UNIFIED-INTEGRATION-PLAN.md (P0–P5 хирургический план — базис для Дока 5), RATING-CALIBRATION.md, RPLUS-ORACLE-INTEGRATION-CLOSEOUT.md. `reports/` 35 файлов (postmortem-линия: T5-53-RPLUS-ASSEMBLY-POSTMORTEM, t5-49-verdict-ingest, rplus-calibration-research/qa, TECHNIQUE-INVENTORY-2026-12-18…). `thread5/docs/`: LAWS.md, COMPOSITION-MANUAL.md, ARS-NOVEAU.md + ars/00–05 (протокол конвейера V1), ORACLE.md, JUICE-MANUAL, RENDERER_FACTS и др. `ops/`: RECOVERY.md, night-shift/ (WORK-QUEUE DONE 1–87, аудиты), cron.example. `schemas/`: JSON-схемы персонаж/концепт/слот/контракт.

## 10. `tests/` (36 файлов; состояние «789 OK + 1 skip» по финальной ночной смене 2026-12-18)

Ядро: test_core, fidelity, v1_v2_separation; право: policy_oracle_advisory, t548_policy_rework; партийные: night_delivery_sync, species_restoration, t5_53_rplus_hardening, oracle_registry_2026_12_17, rplus_lab_2026_12_13, cast_cards_2026_12_17; мосты: test_bridge_ui. Сеть 789 — барьер фазы 2 (правило «класс дефекта = регресс-тест»).

## 11. ЗАФИКСИРОВАННЫЕ РАСХОЖДЕНИЯ (discrepancies — проверены, не «выбраны молча»)

1. **carriers.json: счётчики классов устарели.** class_defs[].count суммарно **358** (коррекция фазы 1.1: доклад неверно суммировал 348) против фактических **462** записей в classes[] (по классам: W 49→64, B 49→64, E 50→64, D 50→64, S 20→28, U 20→25, M 16→22, I 18→24, L 18→24, A 14→18, F 14→17, C 16→20, G 12→14, H 12→14). Каждый класс занижен на 25–40%; QUEENSGAMBIT/ABYSS-волны (2026-10-28, все в notes) наращивали classes[] ещё в V1-эре, снимок импорта `1d0532b` законсервировал рассинхрон; потребителей class_defs/count в коде — 0 (греп core/tools/tests/UI). Диагноз: **декларативные счётчики не сопровождались ростом данных; данные — истина, счётчики — стейл.** Решение фазы 1.1 (реконцилия): счётчики **выведены из доверия как источник истины** — документация исправлена, файл НЕ правится (снимок — история; пересчёт/удаление полей count — опциональная гигиена автора). Функционального влияния нет: core4_law/механики читают записи, не счётчики.
2. **policy.json (V1) ↔ data/cast-policy.json (V2): два владельца политики.** V1-машины (gates/validate) читают снимок; V2-движок читает data/. Составы согласованы (33=21+3+9 в обоих), но точка истины раздвоена по эре — документировано в V2-CORE как «политика в data/, снимок — происхождение». Конфликта значений не найдено; риск дрейфа отмечен.
3. **fragments.json: count=177 против 124 строк в categories.** README Oracle также заявляет «Fragments usable 177». Фактических фрагмент-строк в 10 категориях — 124 (проверено подсчётом; мультичастных строк нет). **Диагноз фазы 1.1 (установлен, более не UNVERIFIED):** git-история — файл опубликован коммитом `86cf3e3` уже с count=177 при 124 записях; ни одна версия файла в репо никогда не содержала 177 записей; 177 — унаследованная декларация локального артефакта агента («240 pre-cleanup → 177 cleaned»), закоммиченная в поле count без сверки с фактическим списком (дефект публикации Oracle-комплекта 2026-12-17). 240 — заявка шапки 07-PROMPT-FRAGMENT-LIBRARY.md (pre-cleanup). Канон фазы 2: **124 закоммиченные записи**; count-поле никем не потребляется (греп) — правка поля за автором, в фазе 2 число 177 нигде не используется.
4. **techniques.json: count=229 при родовой базе «200 техник»** (документировано в DONE 63 как 200). Причина известна и легальна: +29 автор-дельта T5-52 (RPLUS-201…229, author_delta.id=RPLUS-AUTHOR-DELTA-2026-12-17). Не дефект, но литература «200» местами устарела.
5. **«Orphaned»-кандидаты (текстовых потребителей не найдено):** body.json, niche-archetypes.json (50), ultimate-dice.json, facts.json, engines.json, engine-forge.json. Оговорка: поиск был текстовым по имени файла; NICHE-архетипы и ULTIMATE DICE концептуально живут в ARS-протоколах (ars/02-MERCURY упоминает «ULTIMATE DICE» и niche_doors.json, но не сам файл ultimate-dice). Статус: UNVERIFIED-использование, не приговор. body.json/niche-archetypes содержат валидные поля (axes/теги) — кандидаты на инвентаризацию фазы 2, не на удаление.
6. **V2-CORE.md «155 юнит-тестов»** против фактических 789 (+1 skip) — маркерный дрейф карты (не критично; карта датирована 2026-12-09).
7. **Ложное расхождение снято:** races.json снимка ≠ 89 записей (первичный подсчёт вёл и collaterals); фактических рас **74 = 74** в обоих, байт-в-байт перенос подтверждён сравнением. Аналогично «позы 612» из первичного прохода — факт **586** (в families-счёт попали сопутствующие списки).

## 12. ИНТЕГРАЦИОННАЯ РЕЛЕВАНТНОСТЬ (сводка)

- Живой производственный путь: `contract(concepts) → core/batch.build → core/prompt.assemble_pos/neg → core/quality+law+rplus_hardening (гейты) → артефакты → tools/export_v2_ui (мост) → прилавок (store.ts) → авторский рендер → verdicts.md → core/lab (render_observations→calibration.json) → author_delta → techniques/canon → следующий контракт`.
- Замкнутая петля LAB уже существует на 4 узлах (наблюдения, вердикты, дельты, канон). Разрывы: concept-словарь→POS (§5), Outcome-индекс (обратный поиск «механика→доказательства»), единая Evidence-страница (UNVERIFIED-план P4 UNIFIED).

---

*Согласованность: фундаментальные механики — Док 1; жанровые — Док 2; таксономия/владельцы — Док 4; точки интеграции — Док 5 §3; ответы — Док 6.*

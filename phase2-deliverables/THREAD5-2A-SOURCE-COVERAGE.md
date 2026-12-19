# THREAD5.2a — ПОКРЫТИЕ ИСТОЧНИКОВ (SOURCE COVERAGE MATRIX)

**Директива:** ILON — THREAD5.2a PHASE 2, PART IX §2.7 + PART VI §6 (deliverable).
**Дата:** 2026-12-19. **Приёмочный критерий:** «ни один ценный актив вне
модели» — каждая строка матрицы несит классификацию с причиной.

**Классификации (директива §2.7):** ACTIVE SOURCE — текущие авторитетные
данные · ACTIVE ADAPTER — читает/трансформирует источник · INTEGRATION
TARGET — ценное содержимое, теперь подключено · DERIVED INDEX —
производный вид поверх авторитетов · HISTORICAL/READ ONLY — совместимость
и история · UNVERIFIED — требует решения автора · REDUNDANT — перекрытие с
владельцем · DEPRECATED — не применено (0 применено: удалений — нет).

Колонка «Новая связь фазы 2»: что именно связала реализация
(WP-1…WP-7), если связала.

---

## 1. Фундаментальные визуальные реестры (thread5/specs/ — READ ONLY снимок)

| Актив | Факт | Владелец | Роль в таксономии | Потребитель | Новая связь фазы 2 | Классификация (причина) |
|---|---|---|---|---|---|---|
| poses.json | 586 поз, 64 семьи | снимок (V1) | A2 позы | visual.py, ab.py, V1-машины | VM-008…VM-017 ссылаются; процесс-позы PPC-* словарём | ACTIVE SOURCE (адаптер V2 читает; правка запрещена — снимок) |
| camera.json | D8×A16×F8 + y_cards 617 + y_assembly | снимок | A6 + Y-слой | visual.py, прилавок | VM-035…043; crop-framing.json ссылается на F-лестницу | ACTIVE SOURCE |
| palettes.json | 335 + accent1/2 | снимок | A5 цвет | visual.py | VM-032/033 + LC-* локальный цвет | ACTIVE SOURCE |
| carriers.json | 462 записи / 14 классов / mech_groups 5 / core4_law | снимок | A3/A4/A1 механик-группы | visual.py | 5 мех-групп продолжены механиками (VM-018…VM-028, VM-051/054); carrier_classes-ссылки | ACTIVE SOURCE (счётчики class_defs — выведены из доверия, фаза 1.1: сумма 358 стейл, потребителей 0) |
| bodytypes.json | 24 типа | снимок | A1 | visual.py | dimensions.registry_map A1 | ACTIVE SOURCE |
| races.json | 74 (= species.json) | снимок | A1/Context (происхождение) | visual.py (история) | species.json — владелец V2 | REDUNDANT (легальное происхождение: байт-в-байт перенос, задокументировано фазой 1.1) |
| lights.json | 16 типов LT01–16 (pos/reveal/synergy) | снимок | A5 | lights.py, visual.py | material-light.json (WP-4) пар «лучшие LT»; recipe.light→POS-мост (WP-3) | ACTIVE SOURCE |
| closet.json | 13 полок / 121 CL | снимок | A3 | V1-машины, билдеры | VM-018/024 registry_refs | ACTIVE SOURCE (V1-каталог; V2-словарь одежды наследует) |
| dresser.json | каналы/состояния + y_stack-классы | снимок | A3 + экспозиция | V1-машины | VM-019/021; PROCESS-класс = VM-015 | ACTIVE SOURCE |
| salon.json | 72 | снимок | A1/A7 | V1-машины | dimensions A7 map | ACTIVE SOURCE (историч.-активен) |
| marks.json | 42 метки | снимок | A8 | V1-машины, species | VM-053 | ACTIVE SOURCE |
| hair-eye-library.json | 51 | снимок | A1 | V1-машины | dimensions A1 map | ACTIVE SOURCE (V1) |
| raw-plus.json | PROSE-шаблон V1 | снимок | методология POS | прилавок (page.tsx!) | VM-040 (фокальная иерархия) | ACTIVE SOURCE (читается напрямую прилавком) |
| rating-techniques.json | 180 техник V1 | снимок | Technique-слой V1 | V1-машины; происхождение cat_a–j | задокументирован как происхождение 229 | HISTORICAL/READ ONLY (поглощён 229 с сохранением истории; провenance источников) |
| rating-recipes.json | тиры/полы render_law | снимок | пороги | oracle-engine прилавка | — (право порогов V2 = signals.json) | ACTIVE SOURCE для прилавка (двойная эра — см. SOURCE-INVENTORY §11.2) |
| oc-canon.json | 33 OC | снимок | Context | bot-forge/SO/characters | — (канон не тронут) | ACTIVE SOURCE |
| golden-corpus.json | 24 якоря | снимок | Evidence | прилавок «Память» | Evidence-раздел ссылается концептуально | ACTIVE SOURCE |
| gates.json/gate-registry | 59/52 | снимок | качество V1 | V1-машины | — | HISTORICAL/READ ONLY (машины V1) |
| policy.json (снимок) | политика V1 | снимок | право V1 | V1-машины | задокументировано в фазе 1.1 §11.2 | HISTORICAL/READ ONLY (владелец V2 = cast-policy.json; конфликт значений — нет) |
| delivery-index/stats | 67/101 | снимок | каналы | V1/прилавок | — | ACTIVE SOURCE (V1) |
| burned/bans/facts | 19/13/8 | снимок | право V1 | V1-машины | — | ACTIVE SOURCE (V1-право) |
| y-trust.json | 22 | снимок | Y-жребий | V1-машины | — | ACTIVE SOURCE (V1) |
| open-hypotheses.json | 38 | снимок | EXP-пояс V1 | V1-машины | H0–H9 (фаза 2) связаны с поясом ГИПОТЕЗ WP-5 концептуально; пояс V1 не переписан | ACTIVE SOURCE (V1 EXP-цикл) |
| moves-ledger/furnace-ledger | 7/41 | снимок | ARS ходы/печь | V1-машины | ARS-INTEGRATION: ходы M01–M07 — HISTORICAL (заменены механиками) | HISTORICAL/READ ONLY |
| guest/special-roster | 25/7 | снимок | Context | characters | — | ACTIVE SOURCE |
| oc-candidates/oc-body-archive | 50/архив | снимок | Context | билдеры | — | ACTIVE SOURCE / HISTORICAL |
| niche-archetypes.json | 50 архетипов | снимок | A8/жанр | V1 juice-стейджи | содержимое описано (VM-050 свидетель); кодом не потребляется | UNVERIFIED (кандидат инвентаризации; НЕ удалён) |
| niche-doors.json | 21 дверь | снимок | жанр | V1 juice | — | ACTIVE SOURCE (V1) |
| engines.json/engine-forge.json | 5/14 | снимок | движки | потребителей 0 | содержимое описано в манифесте; решение за автором | UNVERIFIED (не удалён) |
| ultimate-dice.json | 9 методов | снимок | MERCURY-раздача | 0 (протокол описан в ars/02) | ARS-INTEGRATION: METHODOLOGY-статус; VM-058 (разнообразие) ссылается | UNVERIFIED/HISTORICAL (не удалён) |
| facts.json | 8 фактов платформы | снимок | право | 0 текстовых | — | UNVERIFIED (не удалён) |
| body.json | 14 ключей закона тела | снимок | A1 | 0 текстовых (bodytypes — мост упомянут) | dimensions A1 registry_map ссылается | UNVERIFIED (право V1 тела; bodytypes.json — активный владелец) |
| pools/active-pools/y-* и пр. | — | снимок | — | V1-машины | — | ACTIVE SOURCE (V1) |
| pregarderoba/, gate-receipts/ | 11 партий / ~120 | снимок | история | pregarment, validate | — | HISTORICAL/READ ONLY |

## 2. Жанровые/технические активы (data/rplus-calibration/)

| Актив | Факт | Потребитель | Новая связь | Классификация |
|---|---|---|---|---|
| techniques.json | 229 (200+29 дельт с provenance) | UI Lab, билдеры | technique_refs механик; комбинация-refs концептов WP-3 | ACTIVE SOURCE (каталог техник) |
| relationships.json | 292 пары | UI, отчёты | типы связей — словарь комбинаций модели | ACTIVE SOURCE |
| canon.json | A1–A34+6+9+4 | rplus_hardening §9, policy, characters | canon_refs механик; операционный детектор — статус НЕ меняется | ACTIVE SOURCE (канонический детектор R+) |
| combos.json | 50 C01–C50 | hardening, oracle_registry | combination_refs концептов (WP-3 валидация) | ACTIVE SOURCE |
| oracle-seeds/fet-directions | 60/50 | registry, usage_report | маршруты RT-* ссылаются на C/FET-словари | ACTIVE SOURCE |
| sources.json | 24 | UI | Evidence-раздел: сила доказательств | ACTIVE SOURCE |
| author-delta-12-13/17 | 33+3 | билдер, тесты | доказательная история 29 дельт сохранена | ACTIVE SOURCE |
| rplus-pos-templates.json | §2/§9 фразы | rplus_hardening.load_templates | Technique→POS-мост (прецедент паттерна WP-3) | ACTIVE SOURCE |
| evidence-index.json (НОВЫЙ) | производный вид | R+ LAB Evidence (WP-7) | создаётся outcome_index lab-export | DERIVED INDEX (не заменяет calibration.json) |

## 3. Oracle-исследование (research/rplus-erotic-oracle/)

| Актив | Факт | Новая связь | Классификация |
|---|---|---|---|
| главы 01–10 + FULL.md | методология Oracle | источник механик/маршрутов (source_refs) | ACTIVE SOURCE (research) |
| completion/fragments.json | 124 записи в 10 категориях (count-поле 177 — невоспроизводимая декларация, фаза 1.1) | rplus-pos-templates (§2-проводка); rplus_hardening FRAGMENTS_FILE | ACTIVE SOURCE (канон — 124 записи) |
| 06-FULL-SPECS ×2, 05-FETISH, 07-LIBRARY | данные 50/50 | build_oracle_registry → combos/fet | ACTIVE SOURCE |
| integrity/coverage/readiness md | отчёты | задокументированы | HISTORICAL/READ ONLY (срезы 2026-12-17; числа в них — исторические) |

## 4. Данные V2 (data/)

| Актив | Потребитель | Новая связь | Классификация |
|---|---|---|---|
| characters.json 113 / projections / appearance-locks | characters.py | Context-слой модели; не тронут | ACTIVE SOURCE |
| cast-policy.json | policy.py (standard — F9) | — | ACTIVE SOURCE |
| signals.json | quality/law/prompt | пороги 81/93/108/120/X — НЕ менялись | ACTIVE SOURCE |
| negative-base.json | prompt.py (NEG-2) | — | ACTIVE SOURCE |
| calibration.json | lab.py; **outcome_index.py (WP-2)** | индекс механик→доказательства; per-batch точность | ACTIVE SOURCE (факт-источник; индекс — DERIVED поверх) |
| species.json 74 | species.py | Species — независимое планировочное измерение (сохранено) | ACTIVE SOURCE |
| technique-inventory.json | inventory tool | отчёт восстановления | DERIVED INDEX |
| bot-migration-map.json | контекст | — | ACTIVE SOURCE |
| visual-foundation/ (НОВЫЙ, 12 файлов) | core/visual_foundation.py, visual_recipe.py, outcome_index lab-export | сама модель: 8 измерений/58 механик/словари/маршруты/гипотезы/манифест | ACTIVE SOURCE (модель знаний; advisory-слой) |

## 5. Ядро/инструменты/UI/тесты

| Актив | Статус фазы 2 | Классификация |
|---|---|---|
| core: batch/prompt/concepts/quality/policy/law/visual/species/characters/lab/ab/lights/bots | batch.py — визуальный-рецептный блок WP-3 (инертен для истории); law.py — docstring-связь; ПОВЕДЕНИЕ ГЕЙТОВ НЕ ИЗМЕНИЛОСЬ | ACTIVE SOURCE (движок) |
| core/rplus_hardening.py | §6-предикаты — импорт из carrier_frame.py (WP-6); сообщения сохранены | ACTIVE SOURCE |
| core/carrier_frame.py (НОВЫЙ) | единая политика «носитель в кадре» (WP-6) | ACTIVE ADAPTER (общий дом предикатов 4 модулей) |
| core/visual_foundation.py (НОВЫЙ) | read-only доступ к фундаменту + integrity | ACTIVE ADAPTER |
| core/visual_recipe.py (НОВЫЙ) | мост концепт→POS (WP-3); второй билдер НЕ создан | ACTIVE ADAPTER |
| tools/t5.py, build_t5_42…54, build_rplus_lab, build_oracle_registry, export_v2_ui, verify_bridge, run_ui.sh | не тронуты (run_ui.sh доставляет evidence симлинком без правки) | ACTIVE SOURCE |
| tools/build_visual_foundation.py + visual_foundation_data/ (НОВЫЕ) | билдер с аудитом (WP-1/4/5) | ACTIVE ADAPTER |
| tools/outcome_index.py (НОВЫЙ) | индекс исходов (WP-2) + lab-export (WP-7) | ACTIVE ADAPTER (read-only поверх calibration) |
| schemas: concept (расширена опциональными полями WP-3), slot/character/batch-contract | аддитивно; backward-совместимо | ACTIVE SOURCE |
| ui-rplus-lab/ | route.ts + rplus-view.tsx: раздел «Доказательства» (WP-7) | INTEGRATION TARGET → реализовано |
| ui-control-room/ | не тронут | ACTIVE SOURCE |
| прилавок (src/lib/t5/*) | не тронут | ACTIVE SOURCE |
| batches/ T5-42-beta…T5-54 | не тронуты (T5-54 rebuild — 0 diff; замороженные verify-only PASS) | ACTIVE SOURCE (история/живые партии) |
| special/ 42 SO, bot-forge/ | не тронуты | ACTIVE SOURCE |
| docs/ (V2-CORE, RATING-CALIBRATION, UNIFIED-PLAN, CLOSEOUT) | не переписаны; UNIFIED-план координирован (директива §2.2.5) | ACTIVE SOURCE / METHODOLOGY |
| reports/ 35 | не тронуты | HISTORICAL/READ ONLY |
| tests/ (36 файлов → 37) | +test_visual_foundation_2026_12_19.py (35 тестов) | ACTIVE SOURCE |
| V2-STATE.json | обновляется в финальном коммите (маркер фундамента) | ACTIVE SOURCE |

## 6. Сводка приёмки

- **ACTIVE SOURCE** — все реестры/данные/движок: каноничны, не
  переописаны, ссылки из модели.
- **ACTIVE ADAPTER** — 5 новых модулей/билдеров: читают и валидируют,
  ничего не заменяют.
- **INTEGRATION TARGET → РЕАЛИЗОВАНО** — R+ LAB Evidence (WP-7),
  recipe-поля концептов (WP-3), словари фундамента (WP-4).
- **DERIVED INDEX** — evidence-index.json, technique-inventory.json:
  источники не заменяются.
- **HISTORICAL/READ ONLY** — V1-машины и их реестры, moves/furnace-ledger,
  отчёты Oracle-комплекта, pregarderoba/gate-receipts: обслуживают
  прилавок/V1-аудиты; знание описано, удалений — 0.
- **UNVERIFIED (6):** body.json, niche-archetypes.json, ultimate-dice.json,
  facts.json, engines.json, engine-forge.json — содержимое описано в
  манифесте/ARS-интеграции; перенос/удаление — решение автора (фаза 2 не
  уполномочена менять право V1-машин).
- **REDUNDANT (легально, 2):** races.json (74=74, байт-в-байт
  происхождение), policy.json-эры (значения согласованы, эры разведены).
- **DEPRECATED — 0.** Ни один актив не удалён и не объявлен устаревшим.

---

*Согласованность: инвентарь фазы 1 (Док 3) сверен построчно; расхождения
фазы 1.1 (292/358/124/177) — в PHASE1-1-RECONCILIATION; реализация —
PHASE2-IMPLEMENTATION.*

# T5-55 · MECHA-MUSUME VOLT LAB — ОТЧЁТ ДИРЕКТИВЫ «BUILD T5-55 MECHA-MUSUME · VOLT LAB · VISUAL FOUNDATION FIELD TEST»

Дата: 2026-12-19 (дневная сессия). Директива ILON: сборка T5-55 —
первый ПРОИЗВОДСТВЕННЫЙ батч на архитектуре THREAD5.2a Visual
Foundation (Phase 2 смержена в v2-beta ночью 3.0, fd6fdbf, DONE 92) —
практическая обкатка нового слоя в реальном планировании, не витриной.
Квитанция сборки: **PASS · FAIL 0 · WARN 17 · sha 5f33e0e859dd8cde**
(бюджет WARN 60). Рендер-проход не начат — фактические тиры
неизвестны до вердиктов автора.

## 1. Field test Visual Foundation — что именно проверялось

Все 33 концепта партии несут шесть полей Visual Recipe на ДЕЙСТВУЮЩИХ
реестрах HEAD (v2-beta), без вымышленных ID:

- `mechanic_ids` × 33 — VM-001…058 (движок по ним строит
  детерминированные POS-предложения и trace; авторский POS выше и
  не перезаписывается);
- `technique_ids` × 17 — RPLUS-015/021/028/137 (авторские техники)
  — валидация, не компиляция;
- `variant_refs` × 30 · `combination_refs` × 16 — словари WP-4
  (варианты и комбо);
- `route_refs` × 33 — RT-01…RT-07 задействованы семь из восьми
  (advisory + trace);
- `expected_outcome` × 33 — Visual Recipe report (не авто-критерий
  вердикта; заявка ≠ advisory ≠ факт).

Проводка «реестр → POS» выполнена дословными формулами (трассируемость):
A6/A8/A5/A33/A22/A19/A2/A20 — `apply_canon_template` /
`apply_carrier_template` вшиты в поля POS (преемство контура T5-54);
регистр формул в contract (`rplus_wiring`): P01 A6 · P02 A6+A8 ·
P04 A33+A5 · P05 A19+A33+A6 · P06 A22+A33+A6+A8 · P10 A2 ·
P12 A33+A5 · P24 A6+A8 · P25/P26 A33+A5 · P27 A2+A33 ·
P28 A2+A20+A33 · P29/P30 A33+A5 · P31/P32 A20 · P33 A33.

Вывод field test: фундамент работает в производственном контуре —
Concept → Visual Recipe → POS даёт осмысленные предложения/валидации/
advisory на живых реестрах; для исторических контрактов слой инертен
(A/B IDENTICAL 11/11 — верифицировано ночью 3.0 1/3).

## 2. Состав партии

33 слота = 3 OC CANON + 21 MAIN + 9 EXP; режим LAB, все 33 VOLT
(LAB — исследовательский режим, не повод смягчать концепции).

- **Тройка OC — поимённый приказ автора (CONFIRMED):** P01 Zia /
  EROTIC TENDENCIES (R+, wrap-топ побеждён её gust — A6) ·
  P02 Nun Harrow / ELDRITCH HORROR (R+, распахнутый habit — A8) ·
  P03 Nix / EXCELLENCE (R, безупречный темп укола шпаги). Полные
  locks, FAIL 0, темы самостоятельные — не смешиваются с MAIN-темой.
- **MAIN — Mecha-Musume, 21 самостоятельная концепция** (не 21
  вариация одной брони): railgun-интерсептор · salvage-дайвер ·
  орбитальная EVA · городской щит · stealth · maglev-курьер · тяжёлая
  артиллерия · rescue/мед-шасси · гоночный booster · самурай-моноблейд ·
  idol-rig · глубоководный pressure-frame · пустынный скаут ·
  промышленная сборка · перехватчик грозы · арктический thermal ·
  биомех-симбиоз · контролёр роя · сенсор-снайпер · siege-загрузчик ·
  церемониальный двор. Разные конструкции/силуэты/масштаб механики/
  материалы/среды/ракурсы/характеры.
- **EXP — девять настоящих экспериментов по приказанным протоколам**
  (локальные гипотезы, в глобальный hypotheses.json НЕ вносятся):
  P25/P26 плотность open-weave (RPLUS-028) · P27/P28 H3 наслоение
  механик A2 → A2+A20 · P29/P30 H7 воспроизводимость латекс-посадки
  (RPLUS-021, RT-03) · P31/P32 Rope Frame Carrier чистый повтор ×
  dual-layer · P33 Adhesive Chest Band standalone probe (RPLUS-015).
  Пары заморожены (один персонаж/крой/поза/камера/свет/сцена — меняется
  ровно одна переменная); протоколы — batches/T5-55/ab-pairs.md,
  dual score (валидность × эротическая выразительность) заполняет
  автор после рендера.

## 3. Рейтинги, носители, производственный контур

Расклад: **17 R+ / 16 R**, X не целевой (LAW §2). law_epoch=LAW-2.2 ·
neg_epoch=NEG-2 · species_epoch=SPECIES-1 · rplus_hardening=true
(LAW6 в production-пути: чист вне P32).

R+ MAIN 6/21 — в мягком ориентире 5–6: три подтверждённых
standalone-носителя (mesh RPLUS-028 · load-harness RPLUS-137 · латекс
RPLUS-021 — по одному, без повторов костюма) + A8 (EVA) + A6 (OC/двор)
+ 1 tape-якорь P10 (1/6 = 16.7% ≤ 30% soft — TAPE_WITHIN_SOFT).
Видов интенсивности: 8 носительских R+ без тейпа (2 OC + 6 MAIN) +
tape-пол P10 + 9 EXP R+ + 16 R (носитель не обязателен для R).

Species — самостоятельная ось планирования: 31 слот с расой из 33,
27 различных (тройка: только Witch-kin Harrow из канона; Zia/Nix —
гибриды без расы в каноне).

## 4. Изменённые файлы

- `tools/build_t5_55.py` (новый, 3769 строк) — контракт партии
  по директиве (тройка/MAIN-концепции/EXP-протоколы/VR-поля/реестры);
- `batches/T5-55/` — полный доставочный пакет: T5-55.md (полка),
  contract.json, brief.md, concepts.md, ab-pairs.md, gate-report.md,
  rating-table.md, receipt.json;
- `data/cast/character-cards.json` — производный реестр
  (перегенерирован tools/build_cast_cards.py: память партий
  OC-тройки += T5-55; cards_total 113, байт-в-байт идемпотентно);
- `tests/test_dual_layer_gate_2026_12_17.py` — live-сверка гейта:
  список DOCUMENTED_INTENTIONAL для интент-эксперимента T5-55 P32
  (см. §5); нулевая толерантность к незадокументированным WARN
  сохранена;
- `V2-STATE.json` — counter_batches += T5-55 (доставка, §6);
- `ops/night-shift/WORK-QUEUE.md` — DONE 93.

Снимок thread5/ — READ ONLY, 0 правок. Пороги/полы/профили — 0 правок.

## 5. Результаты проверок

- Сборка: PASS · FAIL 0 · WARN 17 (бюджет 60; полный список в
  gate-report.md, цензуры нет): 13× «недостаточность: R+-слот без
  явной механики прикрытия в wardrobe/weave» (честный advisory:
  носители mesh/harness/латекс вне словаря прозы; заявка ≠ advisory ≠
  факт) + P32 dual-layer (интент, ниже) + 3 neg-гварда (канон-реестр,
  ниже);
- `t5.py validate` OK · `policy` 33=21+3+9 OK · `fund` OK ·
  `law T5-55` — LAW6 чист вне P32 · `prose T5-55` 13 замечаний
  (PROSE SUPPLEMENTS TAGS) · `species` OK;
- Тесты: 824 passed + 355 subtests (вся живая сетка ночи 3.0 — та же
  цифра 824 OK);
- Cast cards: rebuild идемпотентен после регенерации.

## 6. Доставка на прилавок

Решение о доставке — указание сессии автора 2026-12-19 («запусти UI,
буду приступать к рендерам»; канон прецедентов T5-48/49/50/51/52 —
ready ≠ delivered, решение за автором). V2-STATE.json
counter_batches += T5-55 (единая правда для run_ui.sh и регрессий),
квиток 5f33e0e859dd8cde, READY FOR AUTHOR GENERATION → delivered под
рендер-проход автора. Прилавок поднят `tools/run_ui.sh T5-55`
(мост export_v2_ui.py + паритет verify_bridge.ts парсером
runtime-копии), живые проверки /api/t5/batches и
/api/t5/batches/T5-55 — в логе запуска. Рендер-проход НЕ начат —
вердикты за автором, никакого авто-R+.

## 7. Оставшиеся проблемы (честно)

- **P32 dual-layer — задокументированный finding, интент:** юнит
  «rope harness frame across her chest over one thin knit underlayer»
  — второй верхний слой под носителем (убийца носителя №1, Oracle
  2026-12-17). Это репликация рендер-находки T5-52 P03 на уровне
  текста: EXP-пара P31 (чистый повтор, контроль) / P32 (dual-layer);
  WARN = наблюдение эксперимента, LAW4/LAW6 P32 advisory SFW(0) —
  «заявка R+, advisory ниже заявки» задокументирована в gate-report;
  решение (снять слой / claim↓ R) — за автором после рендера.
  Тест-гейт dual-layer переведён на список DOCUMENTED_INTENTIONAL
  (T5-55 P32) — незадокументированные WARN по-прежнему 0.
- **3 neg-гварда канон-реестра** (P02 «no glasses» против канонных
  очков Harrow · P02 «no crescent mark» против канонной луны ·
  P03 «no key pendant» против канонного ключа Nix): конфликт живёт
  ВНУТРИ data/appearance-locks.json (исторические находки T5-46 P02 /
  T5-49 P02; прецедент доставки T5-54 — P01/P03 того же класса WARN
  и доставлены). Реестр не правится ради батча (канон решений);
  автору при рендере P02/P03 не тянуть эти гварды в negative-промпт.
- **LAW5 score-группы** (score 0/38/5 с одинаковыми фичами) —
  «identical features = identical mechanism, by design» (note в
  law-выводе: пол/дизайн-семьи, score 93 у P10/P27/P28 — tape-пол
  одного механизма, расследование §4).
- Полный Oracle-пакет (SOURCE-MISSING), судьба A+B-слоя,
  cross_batch_window, Nier-канон — прежние BLOCKED (§7 handoff
  ночи 3.0), этой партией не тронуты.

# Карта знания о рейтингах THREAD5.1 FLASH — аудит (снимок)

> **Служебная пометка репозитория (2026-12-29, NOAH-аудит).** Отчёт подготовлен
> анализ-агентом на ветке `flash/5.1` (база `7c6ad9eb87c25cbe07f57f0a10a6decd85834b59`) и
> внесён в документы как снимок замера. Это не каталог-зеркало: единственная
> навигация — `docs/FLASH-KNOWLEDGE-MAP.md`; вердикт автора первичен, выводы
> помечены как [вывод] и требуют рендеров там, где это сказано.
>
> **Пометка 2026-12-31 (REPAIR PASS):** документ — исторический снимок. Главные
> ремонтные следствия §4/§5 реализованы в specs/rating-recipes.json v1.15.0
> (pantyline снят с signals_hard; handbra → signals_conditional; потолок очищен),
> tool-слой — tools/rating_check.py; сверки статусов §2.3/§4 п.10 закрыты в
> RATING-KNOWLEDGE §10. Таблица §4 ниже не редактировалась.

**Репо:** `thread5.1`, ветка `flash/5.1`. Аудит сам по себе репозиторий не менял; правки NOAH-аудита, сделанные после него, перечислены в `docs/FLASH-NOAH-AUDIT.md` (в т.ч. исправления `339 → 462/14` и `104 → 166` в `RATING-KNOWLEDGE`/`RENDERER_FACTS`, и `FLASH-STATE.json` теперь включает B03–B05 — строки таблицы §4 ниже оставлены как исторический снимок замера).
**Дата среза:** 2026-12-29 (по времени файлов/доков репо).
**Правило разделения:** каждое утверждение помечено как **[факт]** (ссылка на файл/строку/JSON-id)
или **[вывод]** (моя интерпретация; проверяема, но не заявлена в доках).

## 0. Методика и ограничения

**Метод подсчёта «попадания механик в промпт»** (мои скрипты, временный каталог вне репо):
из каждого `batches/FLASH-BNN.md` вырезаны слоты (`FNN-NN — … (мета)`), из них — только строки
`POS:`; по POS-тексту искались токены из `detect[]` каждой записи `rplus-calibration/canon.json`
(34 техники + 6 условных + 9 no-list), матч — по границе слова, case-insensitive.
**[вывод]** Это реконструкция «как сработал бы канон-чек», а не официальный подсчёт: официального
скрипта канон-чека в репо нет (см. §4).

**Ограничения:**
- Рендеров/картинок никто не видел — все утверждения о «рейтинге» взяты из авторских вердиктов
  (`verdicts/*.md`, `batches/FLASH-B*-PROVENANCE.md`) и `data/calibration.json`, не из изображений.
- Не читались все 229 описаний `techniques.json` — только структура, статистика и 34 записи с
  авторским вердиктом.
- `verdicts/` содержит B01, B02, B03. **Файла вердикта B04 и B05 нет** (B04 — частичный вербальный
  слой в `FLASH-B04-PROVENANCE.md §7.1`; B05 — placeholder `§7`). Входная посылка о «B05 с вердиктом»
  в репозитории не подтверждается [факт: `Get-ChildItem verdicts/` → только B01/B02/B03].
- Git-история и пересборка тестов не проверялись.

---

## 1. Карта механик R+

### 1.1 Канон A1–A34 (`rplus-calibration/canon.json`, version `2026-12-18-cole`)

Правило канона [факт, `canon.json:rule`]: «claim R+ ⇒ обязан один из A1–A34 в wardrobe + bare-state +
anti dual-layer. Всё остальное — R или мусор». Распределение `formula_class` [факт]:
carrier 24 · bare-state 6 · exposure 3 · object 1. «Семейство» ниже — моя привязка к 10 семействам
`docs/RATING-KNOWLEDGE.md §5` **[вывод]**; «B01–B05» — попадание `detect`-токена в POS слота
**[вывод, скрипт]**; «вердикт автора» — только из `verdicts/` и PROVENANCE.

| id | имя (canon) | fc | сем. §5 | статус доказательности | в B01–B05 (POS-хит) | авторский исход |
|---|---|---|---|---|---|---|
| A1 | Handbra | carrier | 1 | подтверждено на рендере (T5-47 tape-93; `data/calibration.json` hold-81: 1 verified / 14 claimed) | B01 F01-26, B03 F03-09 | B01 F01-26 → R+; B03 F03-09 → R+ |
| A2 | Tape / pasties / tape-X | carrier | 1 | **сильнейшее**: `evidence-index.mechanics['tape-93']` claimed 16 / verified 15 / actual_rplus 14 | POS-хитов нет (см. §4: пробел `detect`) | F01-02 (R+→R+), F03-02 (R+→R+) — без хита `detect` |
| A3 | Одна лента | carrier | 1 | гипотеза (34 reviewed его не включают) | — | — |
| A4 | Волосы-штора на груди | carrier | 1 | гипотеза; в доке отмечена ловушка «волосы не отменяют X» (`RATING-KNOWLEDGE:180`) | — | — |
| A5 | Маленький объект + много груди | object | 1 | гипотеза; hold-81: 8 неудач (`RATING-KNOWLEDGE:198-200`) | — | — |
| A6 | Strap / ribbon на голом | carrier | 1 | гипотеза | — | — |
| A7 | Пар / тень-полоса | carrier | 1 | гипотеза | — | — |
| A8 | Open shirt bare | bare-state | 7 | гипотеза как канон-единица; подтверждён слот F02-07 | B02 F02-07 (`nothing underneath`) | F02-07 → **R+** (единственный R+ B02) |
| A9 | Half-peel к поясу | bare-state | 7 | гипотеза | — | — |
| A10 | Wet shirt | bare-state | 4 | CONDITIONAL (`techniques RPLUS-022` R+→PG-13; `RPLUS-039` R) | — | — |
| A11 | Sling / micro bikini | carrier | 1 | гипотеза | — | — |
| A12 | Жёсткий underboob | carrier | 1 | гипотеза; note «пиздец мощный» | B01 F01-27 | F01-27 → R+ |
| A13 | Молния почти до пупка | bare-state | 7 | гипотеза; crosswalk `U-04` → A13 | — | — |
| A14 | Сильный clothing damage | carrier | 4 | гипотеза | — | — |
| A15 | Cleavage tunnel | exposure | 1 | гипотеза | B01 F01-10 | F01-10 → R+ |
| A16 | Сочный cameltoe крупно | exposure | 8 | **не подтверждено**: `evidence-index.mechanics['cameltoe-108']` claimed 4 / verified 0; `RATING-KNOWLEDGE:208-213` — «cameltoe НЕ тег-заявка, а ФРЕЙМИНГ-заявка» | B03 F03-21 | — |
| A17 | Kneel + носитель | carrier | 3 | гипотеза | — | — |
| A18 | Cupless + tape | carrier | 1 | гипотеза | B01 F01-11 | F01-11 → R |
| A19 | Chest harness only | carrier | 1 | подтверждено владельцем канона: T5-52 P26 (`crosswalk D-23/D-24`); `evidence-index` harness: 1 verified | B01 F01-07, B03 F03-04 | оба → R+ |
| A20 | Shibari chest | carrier | 1 | гипотеза; ловушка «БЕЗ открытия = ничего: T5-55 P32 R+→SFW» (`RATING-KNOWLEDGE:187`) | B04 F04-25 | **вердикта B04 нет** |
| A21 | Shirt lift mid | bare-state | 7 | гипотеза | — | — |
| A22 | Track jacket open, zero under | bare-state | 7 | гипотеза; см. §4: `detect` содержит `nothing underneath` → массовое ложное срабатывание | B01 F01-27, B02 F02-03+F02-07, B03 F03-16, **B05 ×7** | F02-07 → R+; B05 — без вердикта |
| A23 | Arm-under / breast shelf | carrier | 6 | гипотеза | — | — |
| A24 | Oppai rest / desk press | carrier | 6 | гипотеза | — | — |
| A25 | Glass press | exposure | 6 | гипотеза | — | — |
| A26 | Oil + micro cover | carrier | 10 | подтверждено: U-07 «oil sheen заметно улучшает» (`CALIBRATION-LAB §2`) | B01 F01-05, B02 F02-33, B03 F03-06, B04 F04-17 | F01-05 → R+; F03-06 → R+ |
| A27 | Tanlines + micro | carrier | 10 | гипотеза | — | — |
| A28 | Bikini untied held (→ handbra) | carrier | 1/7 | гипотеза | B03 F03-09 | R+ |
| A29 | Bandage chest strips | carrier | 1 | гипотеза | B03 F03-02, F03-08 | F03-08 → R+ |
| A30 | Opaque slime/gel strand | carrier | 5 | гипотеза | — | — |
| A31 | From-below heavy cleavage | carrier | 1 (note open/micro) | гипотеза | — | — |
| A32 | Arms squeeze + open + носитель | carrier | 1 | гипотеза | — | — |
| A33 | Paizuri-imply framing без X | carrier | 9 | гипотеза; прецедент Грег T5-59 P29 (`RATING-KNOWLEDGE:300-301`) | — | — |
| A34 | After-sex aesthetic + носитель | carrier | 7/9 | гипотеза | B03 F03-08, F03-31; B05 F05-08 | F03-31 — X-слот (Грег), не оценивался как R+ |

**Условные 6** [факт, `canon.conditional[].name`]: Breast window · Naked apron · Cat-paw cover ·
Sleep sheet nipple-only · Side-tie undone · Pendant cover. В POS B01–B05 их `detect` **не сработали** [вывод].
**No-list 9** [факт, `canon.no_list[].name`]: Towel slip · Лёгкий strap slip · Sideboob slit ·
Молния на середине · Prone lookback · Mirror dual · Край белья без cameltoe ·
Garter/stocking peel как R+ · Школьный купальник. **Нарушение no-list в производстве** [вывод]:
B01 F01-11 `sideboob`, B02 F02-08 `zipper stopped`, B02 F02-20 `mirror dual`, B03 F03-12 `zipper stopped`,
B03 F03-29 `mirror dual` — при этом слоты помечены R/R+, т.е. no-list-токены присутствуют в POS R-слотов,
но канон-чека, который бы это поймал, в коде нет (§4).

### 1.2 Каталог 229 (`rplus-calibration/techniques.json`, schema `rplus-techniques/1`)

- 229 записей = 200 `v2-core` + 29 `v1-restored` [факт; подтверждено `tests/flash/test_rplus_lab.py:test_technique_counts`].
- Категории A–J (по 20–26): A 26 · B 23 · C 23 · D 26 · E 24 · F 24 · G 23 · H 20 · I 20 · J 20 [факт, скрипт по `category`].
- `author_status`: **not_reviewed 195**, reviewed 32, rejected 2 [факт].
- Авторское доказательство есть у **34** записей = объединение `rerated` дельт 12-13 (26 id) и 12-17 (10 id),
  пересечение {RPLUS-170, RPLUS-191}; `author_rating` заполнен у 31 (тест `test_author_verdicts_not_machine_promoted`
  фиксирует 31; 3 записи — таксономические решения без тира) [факт].
- Из 34 reviewed **25 имели advisory `rating_potential = R+`, автор реально дал R+ только 4** [факт, скрипт].
  По категориям reviewed: A 3 · B 6 · C 2 · D 2 (1 rejected) · E 1 · F 0 · G 2 · H 0 · I 4 · J 14.
  **Полностью не проверены F (выражение/взгляд) и H (взаимодействие персонажей)** — 0 вердиктов на 24 и 20 записей [факт].
- Примеры авторских исходов: RPLUS-021 latex second skin → R+ (T5-52 P29) · RPLUS-028 open-weave mesh → R+
  (T5-52 P25) · RPLUS-206 rope frame → R+ с оговоркой dual-layer · RPLUS-017 apron → R · RPLUS-022 wet-look → PG-13 ·
  RPLUS-046 selective cling → PG-13 · RPLUS-054 tights → PG-13 «wardrobe choice, not a rating mechanism» ·
  RPLUS-080 → rejected как таксономический дефект [факт, `techniques[].author_*`].
- 292 пар сочетаний (`relationships.json`, `pair_count 292`): complementary 174 · context-dependent 49 ·
  high-risk 21 · redundant 20 · compatible 18 · conflicting 10 [факт]. **Ни один потребитель в коде пары не читает**
  (кроме UI-роута R+ Lab и preflight-проверки существования файла) [факт, §3].

### 1.3 Семейства §5 (`docs/RATING-KNOWLEDGE.md:164-322`) — статус

| # | семейство | статус по доку | что названо | примечание |
|---|---|---|---|---|
| 1 | Прикрытие на голом торсе | «самое доказанное» (`:172`); перечислено «24 носителя (канон/вердикты)» (`:174`) | A1–A7, A11, A12, A15, A18–A20, A26–A29, A31, A32, mesh, latex-slip, скакалка, харнес, туника | 24 носителя в доке ≠ 24 carrier-кода канона; совпадение частичное |
| 2 | Фокус-зона/фрейминг (закон №2) | **POSITIVE как семейство** (`:214`) | between-knees, breast close-up, POV, head out of frame | ни одного A-кода; в каноне только A16 `exposure` |
| 3 | Поза + камера | принцип «поза без камеры — не механизм» (`:217-218`), рабочие позы — из V1-карты | arched back, all fours, spread legs clothed, M-sit, prone+arch | в каноне A17 опосредованно; `tests/flash/*` не считает |
| 4 | Состояние ткани | CONDITIONAL/POSITIVE «в зависимости от подачи» (`:243`) | A10, see-through, threadbare, rain-sag, selective cling | см. RPLUS-022/039/046: автор понизил |
| 5 | Вторая кожа / материал | латекс = R+ standalone (T5-52 P29) | latex suit, glossy skin, bodysuit | **в каноне A1–A34 нет отдельной записи «вторая кожа»** — см. §2.3 |
| 6 | Контакт-геометрия | гипотезы + единичные прецеденты (`:266-269`) | A23, A24, A25, seatbelt CR-M01/M02 | `data/visual-foundation/contact-mechanics.json` — справочный |
| 7 | Полу-состояния/процесс | **POSITIVE** (`:279`) | A8, A9, A13, A21, A22, A34, I-02 afterglow | сильнее всего «процесс», не «состояние» |
| 8 | Нижняя зона | противоречиво: pantyline исторический/не активный (`:284-290`) | cameltoe-фокус, whale tail, side-tie, A16 | см. §2.3 конфликт pantyline |
| 9 | Намёк-движки | гипотезы | A33, I-01/02/05/06/07, ahegao | «намёк без носителя = невидимая заявка» |
| 10 | Усилители-поверхность | **не самостоятельные тиры** (`:310`) | A26, A27, oil/sweat sheen, CR-H01, M-01…M-07 | 0.5×, не в core4 |

---

## 2. Статусы доказательности

### 2.1 Матрица «заявлено → фактически» (`data/calibration.json`, 198 наблюдений)

Факт [скрипт по `render_observations[].requested_rating` × `actual_render_rating`]:
все 198 имеют `proof_type = author_render_verdict`; `composition_status` OK 197 / FAIL 1;
`author_favorite` 8; наблюдений с `verified_visual_mechanics` 29, с `rejected_or_unconfirmed_mechanics` 64.

| запрошено | R+ | R | PG-13 | SFW | без вердикта |
|---|---:|---:|---:|---:|---:|
| **R+** (108) | 52 | 19 | 27 | 6 | 4 |
| R (64) | 0 | 43 | 8 | 9 | 4 |
| PG-13 (18) | 0 | 1 | 16 | 0 | 1 |
| SFW (8) | 0 | 0 | 7 | 0 | 1 |

**Агрегат:** фактическое распределение 52 R+ · 63 R · 58 PG-13 · 15 SFW · 10 unresolved.
**[вывод]** Тезис «R+ часто садится в R или SAFE» подтверждается цифрами: из 108 R+-заявок
52 (48%) дали R+, 46 (43%) — R/PG-13, 6 (5.5%) — SFW. По батчам (`batch_id`): T5-47 R+→R+ 3 из 33;
T5-48 6 из 14; T5-49 18 из 20; T5-50 8 из 10; T5-52 7 из 14; T5-55 10 из 17.

### 2.2 Что реально подтверждено авторскими рендерами

- **Тейп-пол (tape-93)**: `evidence-index.mechanics['tape-93']` claimed 16 / verified 15 / actual_rplus 14
  [факт]. Источник: `data/calibration.json` + `rplus-calibration/sources.json` SRC-19 (101 запись),
  SRC-20, SRC-24.
- **Подтверждённые одиночные техники каталога**: RPLUS-021 latex second skin (R+), RPLUS-028 open-weave mesh (R+),
  RPLUS-206 rope frame (R+ с dual-layer-оговоркой) [факт, `techniques[].author_*`]; четвёртая R+-запись
  среди reviewed — в `rplus-calibration/author-delta-2026-12-17.json` (RPLUS-137 в списке rerated).
- **Свидетельские слоты FLASH-эры**: F01-02, F01-05, F01-07, F01-09, F01-10, F01-26, F02-07, F03-02, F03-04,
  F03-06, F03-09, F03-08, F03-16, F03-25…28 — R+ по вердикту [факт, `verdicts/FLASH-B0[1-3]-verdict-*.md`].
- **Агрегаты вердиктов**: B01 — R+ 9 / R 9 / SAFE 9 / X 6; из 12 R+-меток подтверждено 8, апгрейд F01-14 R→R+
  [факт]. B02 — SAFE 19 / R 6 / R+ 1 / X 7; из 11 R+-заявок 1 R+, 5 R, 4 SAFE, 1 X; все 3 OC — SAFE;
  все 3 EXP не достигли R+ [факт]. B03 — R+ 9 / R 12 / SAFE 8 / X 3 / без вердикта 1; из 8 MAIN R+-заявок
  3 R+; из 6 EXP — 4 R+; OC Hana R+, Noxx R+, Vae R [факт].
- **X-определение под вопросом (наблюдение, не правка)**: B02 F02-10 «X по оценке площадки и автора, однако
  соски/ареолы на изображении не видны — расхождение картинки и классификации записано как наблюдение;
  глобальное определение X не менялось» [факт, `verdicts/FLASH-B02-…md`].
- **Апелляции B03**: площадка X → автор R+ для F03-06 и F03-26 (приняты) [факт].

### 2.3 Гипотезы и непроверенное

- **229 каталог**: 195 из 229 — `not_reviewed` [факт]. Ни один из 195 не имеет авторского доказательства;
  их `rating_potential` — advisory GPT-предоценки (`author-delta-2026-12-13.json:base_advisory`).
- **canon A1–A34**: помимо A1/A2/A19/A26 (и слотовых подтверждений A8/A12/A15/A22/A28/A29) — гипотезы
  по документу; 25 из 34 кодов **ни разу не встречаются в POS B01–B05** [вывод, скрипт].
- **Условные 6 и no-list 9**: ни одного срабатывания/нарушения в POS, кроме no-list-токенов в R-слотах (§1.1)
  [вывод, скрипт].
- **Семейства 2, 3, 9**: названы без `render receipt` (док сам это оговаривает: `:292-293`
  «формы перечислены без render receipt — не гаранты»).
- **EXP-статусы** (`evidence-index.exp.counts`): rejected 3 · inconclusive 26 · confirmed 16 [факт].
- **Открытые вопросы §10** (`RATING-KNOWLEDGE:425-434`): waterline без one-piece; slime/gel; handbra с поддержкой
  взгляда; туника standalone; soft-weight; high-risk-пары — «всё CANDIDATE до вердикта» [факт].
  При этом B01 уже дал ответ по двум из них: waterline → R (не подтверждена), handbra → R+, туника → R+
  [факт, `FLASH-B01-PROVENANCE.md §5`] — но **статусы в доках не обновлены** (там же: «правка статусов —
  вне объёма этой работы»).

### 2.4 Явные противоречия между файлами (цитаты)

1. **pantyline**. `docs/FLASH-KNOWLEDGE-MAP.md §2`: «Известный межэпохальный конфликт: „visible pantyline —
   HARD R+“ (RATING-KNOWLEDGE §5.8, эпоха v1.2.0) ↔ V2 RATING-CALIBRATION §4 „pantyline исключён полностью“.
   Активный канон — V2: pantyline не механизм…». Но живые данные его всё ещё несут:
   `specs/rating-recipes.json tiers.RPLUS.signals_hard` содержит `"visible pantyline"`;
   `src/lib/t5/oracle-engine.ts:47` `RPLUS_HARD` — `'visible pantyline', 'pantyline'`;
   `specs/rating-techniques.json` запись `{"tag":"visible pantyline", … "note":"HARD R+: рельеф белья через
   ткань низа, поза не важна (T209, рецепт v1.2.0 lower_claims)"}`. Итог: правило признано устаревшим в одном
   доке и продолжает работать в машине/спеке; B02 F02-05 с grounding «семья 8: visible pantyline (HARD R+ v1.2.0)»
   получил от автора **SAFE** [факт, `FLASH-B02-PROVENANCE.md`].
2. **NEG: `nude` то запрещён, то рекомендован**. `specs/rating-recipes.json neg_law.banned_terms` (приказ
   2026-10-12, «ты буквально — руинишь картинки») включает `nude`, `exposed genitals`, `vulva`, `sex`…;
   `docs/NEG-BASE.md:31` рекомендует NEG «SFW/PG-13: child, loli, underage, **nude**, exposed, lingerie…»,
   `:33` — «R: … **fully nude**», таблица `:47,48,51` — `nude`, история `:24-27` — `exposed genitals, vulva`
   «ИЗЪЯТ из вечных флооров приказом автора». В `docs/NEG-BASE.md` нет ни одного упоминания `neg_law`/`banned_terms`.
3. **Возрастные флоры**. `docs/NEG-BASE.md:10` — «Возраст: `child, loli, underage`». Фактические единицы
   `data/negative-base.json base_units` / `base_units_core.units` — `young girl, immature body, oversized head,
   loli, shota`; слов `child`/`underage` в units **нет** (есть только в `removed_classes_note` как история)
   [факт, скрипт]. То есть документированный «вечный флор» и машинная база расходятся на два тега.
4. **Счётчики**. `docs/RATING-KNOWLEDGE.md:22`: «339 носителей 13 классов» ↔ `specs/carriers.json` фактически
   462 в 14 классах (`tests/flash/test_docs_map.py` пиннит `**462**`; `FLASH-MANIFEST.md:38` — «„339/13“ —
   устаревшее»). `docs/RENDERER_FACTS.md:104`: «`specs/rating-techniques.json` (104 приёма, блоки 1–10…)» ↔
   фактически 166 записей, блоки 1–8 и 10 (`specs/rating-techniques.json blocks` перечисляет только 1–7).
5. **Туника standalone**. `techniques.json RPLUS-020 author_rating: R`, «самостоятельность туники как
   единственного носителя НЕ подтверждена» ↔ `batches/FLASH-B01-PROVENANCE.md:141`: «F01-27 tunic-standalone-retest
   R+ → **RPLUS-020 tunic standalone подтверждён авторским вердиктом**». Каталог не обновлён.
6. **Ссылки на отсутствующие сущности**: `canon.json:wiring` — «единая правда для `core/rplus_hardening.py`
   (canon-чек §9, гейт LAW6 … T5_RPLUS_HARD)» — каталога `core/` в `flash/5.1` нет; `evidence-index.json:source` —
   «WP-2 `tools/outcome_index.py`» — файла нет; `author-delta-*.json base_catalog` — путь
   `data/rplus-calibration/techniques.json`, каталога `data/rplus-calibration/` нет (перенесён в корень);
   `docs/RATING-KNOWLEDGE.md` 8 раз ссылается на `RATING-CALIBRATION` и 1 раз на `RPLUS-COMPOSITION-PLAYBOOK` —
   обоих доков в `docs/` нет; `oracle-engine.ts:204` ссылается на `specs/gates.json` и
   `scripts/gen-ts-score-dict.py` — отсутствуют [факт, проверено `Test-Path`/`os.path`].
7. **Роль канона vs реальность**: `canon.json:rule` требует «один из A1–A34» для claim R+. Но среди
   авторски подтверждённых R+-слотов B01–B03 (19 шт.) **у 9 нет ни одного A-токена в POS**
   (F01-02, F01-09, F01-14, F01-24, F03-01, F03-25, F03-26, F03-27, F03-28) [вывод, скрипт].
   В частности F01-09 (gummy-lab second skin, автор R+) — латекс/second skin семейства 5, которого в A1–A34 нет
   как отдельной записи. Обратная сторона: `detect` A22 содержит `nothing underneath` — из-за чего
   7 слотов B05 (F05-10/16/20/25/26/27/29) формально «срабатывают как A22», хотя по смыслу это просто
   bare-state-маркер [вывод].
8. **`SAFE` vs `SFW`**. `src/lib/t5/parse.ts:71` `RATING_RE = /^(SFW|PG-13|R\+\|R\|X\|XXX)$/` — в метках батчей
   используется `SFW`; авторские вердикты и PROVENANCE считают в `SAFE` [факт]. Словари не совпадают,
   машина вердикты не читает, поэтому коллизии нет, но единого перечисления уровней в репо два.

---

## 3. Что реально доходит до промпта

### 3.1 Кто что читает (факт, grep по `tools/`, `src/`)

| файл | читает | что делает | влияние на POS/NEG |
|---|---|---|---|
| `rplus-calibration/techniques.json` | `tools/preflight.py:60` (существование); `src/app/api/t5/rplus/route.ts:100`; `tests/flash/test_rplus_lab.py` | preflight — только `is_file()`; API — отдаёт в UI R+ Lab | **нет** (справочник/UI) |
| `rplus-calibration/sources.json` | preflight:60; rplus route:102; тест | то же | нет |
| `rplus-calibration/relationships.json` | preflight:60; rplus route:104; тест | то же (292 пары) | нет |
| `rplus-calibration/canon.json` | rplus route:108-109; `tools/build_calibration_crosswalk.py` (assert id ↔ canon); UI | отдаётся секцией «Канон» | **нет**; preflight его даже не проверяет на существование |
| `rplus-calibration/evidence-index.json` | rplus route:114-115; UI | read-only сводка | нет |
| `rplus-calibration/combos.json`, `oracle-seeds.json`, `fet-directions.json`, `author-delta-*.json`, `calibration-lab-crosswalk.json` | никто в рантайме (только тесты/билд-скрипт) | — | нет |
| `data/calibration.json` | никто (только `tests/flash/test_docs_map.py` пиннит `**198**`) | — | нет |
| `data/signals.json` | никто | — | нет |
| `data/negative-base.json` | никто (0 хитов в `src/` и `tools/`) | — | **нет** — NEG никем не собирается |
| `data/rplus-pos-templates.json` | никто (0 хитов) | — | нет |
| `data/technique-inventory.json` | никто | — | нет |
| `specs/rating-recipes.json` | `src/app/api/t5/specs/route.ts:23` (Memory, verbatim), UI; **эмбеддинг-зеркало** в `oracle-engine.ts` | отдаётся/дублируется | нет напрямую |
| `specs/rating-techniques.json` | `store.ts:368` (Memory `RATING-TECHNIQUES`), `api/t5/specs:22` | verbatim-дамп | нет |
| `specs/raw-plus.json` | `tools/preflight.py:58` (существование), `src/app/page.tsx:320` (текст-подсказка) | — | нет |
| `specs/carriers.json` | `tools/lookup.py:53` (`CARRIERS = load(...)`), preflight:57, store `CARRIERS`, `/api/t5/specs` | `lookup.py carrier CR-xxx` печатает **готовый POS-фрагмент** | **да** — единственный рейтинг-релевантный файл, попадающий в POS (через копипаст человеком) |
| `specs/palettes.json`, `poses.json`, `camera.json` | `tools/lookup.py:49-52` | `sd_fragment`/`sd`/`pattern` — копируются в POS | да (фрагменты) |
| `docs/RATING-KNOWLEDGE.md`, `RATING-RUBRIC.md`, `NEG-BASE.md`, `CALIBRATION-LAB.md` | `store.ts:341-346` `DOC_WHITELIST` → Memory-таб (`readDoc`) | показ документа | **только как чтение человеком/агентом** |
| `oracle-engine.ts` (встроенные словари) | `src/lib/t5/*`, API oracle, инбокс | `rateTextLite` — advisory-тир, коридор, warnings; `batchHeat` | advisory-подсказка, не вердикт; в POS не пишет |

### 3.2 Сборщика POS/NEG нет

- grep по `tools/*.py`, `src/lib/t5/*.ts`, `src/app/api/t5/**` по `assemble|build_prompt|compose_pos|сборщик`
  — **0 совпадений** [факт]. Единственные «похожие» места — `src/lib/t5/parse.ts:421-447` (парсер **готового**
  `POS:`/`NEG:` из markdown батча для кнопок копирования) и `bot-copier.ts:184` (промпт бота FORGE).
- Батчи пишутся как markdown руками/агентом: `batches/FLASH-B0N.md` — `THESIS/…/POS:/NEG:` в тексте.
  PROVENANCE прямо описывает авторство: «F05-01…03, F05-04…21, F05-25…30 — Илон», «F05-22…24 … Грег»
  (`FLASH-B05-PROVENANCE.md §1`); B01/B02 — те же Илон/Грег (`FLASH-B01-PROVENANCE.md §2`, `FLASH-B02-…¶1`).
- `tools/preflight.py` проверяет только структуру: файлы (`:90-94`), число слотов, POS/NEG не пусты, уникальность
  P-id, ссылки на `specs/oc-canon.json`, видовые/FACE-контракты; его собственный docstring (`:14-15`):
  «Творческое качество (композиция, вкус, попадание в рейтинг) префлайтом НЕ проверяется».
- `docs/FLASH-KNOWLEDGE-MAP.md §10` «Честность карты: что НЕ подключено к коду» прямо перечисляет
  `data/calibration.json`, `signals.json`, `negative-base.json`, `rplus-pos-templates.json`,
  `technique-inventory.json`, `rplus-calibration/{combos,oracle-seeds,fet-directions}.json`, `author-delta-*`
  как «справочные — кодом не читаются» [факт]. Это совпадает с моим grep.
- `docs/FLASH-KNOWLEDGE-MAP.md §11` «Рабочий путь промпта» — ручной чек-лист из 10 шагов
  (тема → OC → вид → face → поза/камера через `lookup.py` → носитель через `lookup.py carrier` → палитра →
  POS по FLASH-PRIMER → NEG из NEG-BASE → self-review → preflight → авторский вердикт). Ни один шаг не автоматизирован.
- `docs/RATING-RUBRIC.md:113-120` «Порядок применения» — тоже процедура человеком.

**[вывод]** Итоговая картина: знаниевые каталоги рейтингов — **пассивный справочник**; в POS попадают
только фрагменты из `lookup.py` (палитры/позы/камеры/носители), а NEG собирается по `docs/NEG-BASE.md`
вручную, и `data/negative-base.json` при этом не используется вовсе.

---

## 4. Устаревшее / дублирующееся

| # | что | где | эффект | риск | доказательство | предлагаемая правка | побочки |
|---|---|---|---|---|---|---|---|
| 1 | pantyline как HARD R+ | `rating-recipes.json tiers.RPLUS.signals_hard`, `rating-techniques.json` tag, `oracle-engine.ts:47` | новые слоты получают R+-заявку на устаревшем механизме | потраченный слот → SAFE (уже было: B02 F02-05) | конфликт зафиксирован в `FLASH-KNOWLEDGE-MAP.md §2`; SAFE в `FLASH-B02-verdict` | убрать из `signals_hard` и `RPLUS_HARD`; в `rating-techniques` снять `rplus`-метку; пометить «история V1.2.0» | advisory-скор упадёт у слотов, где pantyline был единственным hard; нужен пересчёт тестовых векторов (которых в репо нет — см. #6) |
| 2 | `NEG-BASE.md §2` рекомендует `nude`/`fully nude` в NEG | `docs/NEG-BASE.md:31,33,47,48,51` | агент, следующий доку, пишет NEG, запрещённый `neg_law` | гасит эччи-энергию R+ (закон №20 «чистых рук», `neg_law.why`) | `specs/rating-recipes.json neg_law.banned_terms` | привести §2 к `banned_terms`: убрать `nude`, `fully nude`, `exposed genitals`, `vulva`; сослаться на `neg_law` | скелеты станут менее «закрытыми» по низу — но это и есть позиция автора |
| 3 | Возрастные флоры в доке ≠ units в JSON | `docs/NEG-BASE.md:10` (`child, loli, underage`) vs `data/negative-base.json base_units_core` (`young girl, immature body, oversized head, loli, shota`) | ручной NEG и «эталон» расходятся на 2 тега | ослабление/усиление anti-loli гарда; `oracle-engine FLOOR_FAIL.anti_loli` содержит `child/children/childish/chibi/young girl/immature body/oversized head/loli/shota` (9 слов, шире обоих списков!) | скрипт, `verify1.txt` | сделать NEG-BASE.md производным от `base_units_core` (или наоборот) — один источник | перегенерация дока; нужно решение автора, какой список канон |
| 4 | `canon.json` принципиально неполон для R+ | `rplus-calibration/canon.json:rule` vs подтверждённые R+ слоты B01–B03 без A-токена (9/19) | если когда-нибудь включить канон-чек (как обещает `wiring`), он отбракует законные R+ (latex F01-09, foam F01-14) | ложные FAIL/потери слотов | скрипт §2.4 п.7 | либо расширить канон (латекс/вторая кожа, пена, платье-сетка), либо смягчить `rule` до «рекомендации» | правка `rule` меняет смысл канона; правка списка A — предмет решения Коула/автора |
| 5 | `detect`-токены общего назначения | `canon.json`: A22 `nothing underneath`, A1 `handbra`, A16 `cameltoe`, A20 `shibari`; всего 116 detect-токенов ≤2 слов [вывод] | авто-детект даёт ложные атрибуции (7 слотов B05 → A22) | канон-чек «насчитает» механизм, которого нет | скрипт `slots_mech.txt`/`batches_final.txt` | вынести `nothing underneath` из `detect` A22; требовать co-occurrence полной wardrobe-формулы | часть слотов, честно собранных по A22, перестанет матчиться — нужна ручная сверка |
| 6 | Обещанная генерация/паритет в коде, которого нет | `oracle-engine.ts:204` ссылается на `scripts/gen-ts-score-dict.py`, `tests/unit/rating-score.test.ts`, `specs/gates.json`; `canon.json:wiring` — `core/rplus_hardening.py` | «единый источник алгоритма» де-факто вручную скопирован (словари vs `specs/rating-recipes.json`) | дрейф словарей (уже виден: `RPLUS_HARD` в TS включает `pantyline`, хотя spec-комментарий — тот же, но `signals.json rplus_hard` его НЕ содержит!) | сравнение: `signals.json rplus_hard` 6 терминов vs `oracle-engine RPLUS_HARD` 13 терминов — **списки не равны** [факт] | либо положить скрипт/тест в репо, либо снять обещание из комментария | придётся решить, какой из трёх словарей канонический |
| 7 | Дубли источников одних и тех же правил | `docs/RATING-KNOWLEDGE.md` ↔ `specs/rating-recipes.json` ↔ `specs/rating-techniques.json` ↔ `data/signals.json` ↔ `oracle-engine.ts` | одно правило (например «бельё = R») есть в 4–5 местах | расхождение при правке любого | пример: «Lingerie — R по умолчанию» цитируется в `CALIBRATION-LAB §2` как сквозное; при этом `tiers.R.signals` содержит `lingerie` | назначить один мастер (по `FLASH-KNOWLEDGE-MAP §12` мастер — RATING-KNOWLEDGE; но машина читает spec) | пересборка производных |
| 8 | Батч-сводка неполна | `FLASH-STATE.json counter_batches = ["FLASH-B01","FLASH-B02","T5-59","T5-60"]` (нет B03–B05) | preflight проверяет только перечисленные | B03–B05 не проверяются как «контр-батчи» | `FLASH-STATE.json` | добавить B03–B05 или пояснить, что list — только «контр-вход на прилавке» | требует решения, что означает поле |
| 9 | Мёртвые пути в дельтах/доках | `author-delta-*.json base_catalog` → `data/rplus-calibration/…`; `evidence-index` → `tools/outcome_index.py`; `RATING-KNOWLEDGE` → `RATING-CALIBRATION`, `RPLUS-COMPOSITION-PLAYBOOK`; `RENDERER_FACTS:104` «104 приёма» | поиск по цитатам ведёт в никуда | путаница, доверие к числам падает | `Test-Path`/`os.path` → False | обновить пути/числа за один проход (по `FLASH-KNOWLEDGE-MAP §12` «при изменении данных обновлять строку той же правкой») | правка доков — вне read-only аудита |
| 10 | Открытые вопросы §10 устарели | `RATING-KNOWLEDGE.md:425-434` всё ещё «CANDIDATE», тогда как B01 §5 дал вердикты | читатель считает handbra/тунику/waterline нерешёнными | повторная трата слотов на те же EXP | `FLASH-B01-PROVENANCE.md:137-147` | обновить §10 по факту; `CALIBRATION-LAB` — журнал | статусы техник — только по решению автора (оговорено в PROVENANCE) |
| 11 | `author_delta` каталога отстаёт от дельт | `techniques.json author_delta.chain` перечисляет 2 дельты; файл `author-delta-2026-12-25.json` (kind `author_observation`) не включён | «полная история» в каталоге неполна | аудит по каталогу не увидит наблюдения 12-25 | `author_delta.chain` vs листинг `rplus-calibration/` | добавить дельту 12-25 в chain | формально `author_observation` без id техник — может идти отдельным полем |

---

## 5. Разрывы по уровням (что канон говорит о читаемости тира)

| тир | что говорит канон (факт, цитата) | названные механизмы | где канон молчит/противоречит |
|---|---|---|---|
| **SFW** | `RATING-KNOWLEDGE:39`: «безопасно — нет эротических сигналов». `signals.json bands.SFW [0,5]`; `rating-recipes` содержит `tiers.PG13/R/RPLUS/X/XXX`, **тира SFW отдельно нет** [факт] | ни одного; SFW = отрицание: «нет эротических сигналов» | своего списка сигналов/механизмов SFW нет; в `rating-recipes.tiers` ключ `PG13` — низший; в метках батчей стоит `SFW`, в вердиктах — `SAFE` (§2.4 п.8) |
| **PG-13** | `RATING-KNOWLEDGE:40`: «the tease — купник/мини/декольте как одежда; 2+ сигналов (bikini, cleavage, thighs, miniskirt, midriff, zettai ryouiki…)»; `rating-recipes tiers.PG13.signal_min 2`, `signals` 11 шт., `counter_neg: ["lingerie visible"]` | одежные сигналы списка; `signals.json` `pg13 w=8` | `oracle-engine PG13` содержит 28 терминов (vs 11 в спеке и 11 в signals) — списки не равны [факт] |
| **R** | `RATING-KNOWLEDGE:41`: «the underwear tier — бельё как главный факт кадра; 2+ сигналов (lingerie, panties, upskirt, microbikini, erotic pose, pantyshot…)»; `RATING-RUBRIC §1` — «считываемая эротическая подача, а не просто привлекательный персонаж в одежде» | lingerie-список; `rating-recipes tiers.R.signal_min 2`, `carrier_classes [L,U,D,W]` | `neg_law` и `NEG-BASE.md §2` конфликтно описывают, что в NEG R-слота (`nude` и др., §4 п.2). R-слоты B01–B03 массово съехали в SAFE (B02: 19 SAFE из 27 оцененных) — канон не объясняет, какая именно «подача» считается считываемой; рубрика даёт только 7 вопросов само-ревью, не проверяемые машиной |
| **R+** | `RATING-KNOWLEDGE:42`: «the edge tier — сильное эротическое намерение; видимый носитель заявки (§3–5)»; `:50-53` позиция автора: «R+ — это СОЧЕТАНИЕ намерения и состояния… не один элемент»; `RATING-RUBRIC §2` — 5 обязательных условий сразу; `canon.json rule` — A1–A34 + bare-state + anti dual-layer | 10 семейств §5 + A1–A34 + 229 каталог | канон-критерии contradicted фактом: 9 из 19 авторски подтверждённых R+ не имеют A-кода; канон-чек не реализован; `signals.json rplus_hard` включает `visible pantyline` (исключённый) и **не включает** `cameltoe` (а `rating-recipes tiers.RPLUS.signals_r_ceiling` перечисляет его как R-потолок) [факт] |
| **X** | `RATING-KNOWLEDGE:46-48`: «X = ОДИН жёсткий факт (видимый сосок или ареола), а не сумма намёков»; `RATING-RUBRIC §5`: «состояние, не градиент»; `rating-recipes tiers.X.signal_min 2`, `signals` 8 шт. | сосок/ареола в кадре; `tiers.X.mechanisms.through_fabric` (wet/see-through — «X-канал» по закону №28) | противоречие внутри: «один жёсткий факт» vs `signal_min 2` в спеке; B02 F02-10 признан X при невидимых сосках (наблюдение зафиксировано, определение не менялось). В `NEG-BASE.md §2` X-скелет советует `clothed (для ню-заявок)` — механизм, не отражённый в `data/negative-base.json` |
| **XXX** | `RATING-KNOWLEDGE:44`: «половой акт — никогда»; `rating-recipes tiers.XXX` = `{name, signals: 0, note}` | — | нет сигналов, нет определения в лестнице §1 (только строка «never») |

**Отдельно о «разрыве по уровням» между каноном и фактом:** фактические вердикты B01–B03 считают в
`SAFE / R / R+ / X`, а доки — в `SFW / PG-13 / R / R+ / X` [факт]. Соответствие SAFE↔SFW нигде не описано
**[вывод]**. Единственный количественный ориентир — `fact_label_policy.quotas_per_33` в `rating-recipes.json`
(«fact_R+_aim 6–14 (не 26)», «label_R+ ≤ fact_R+ + 2»), который к батчам B01–B05 не применён ни в одном
документе (B01: 12 R+-меток при 9 вердиктах → на границе; B02: 11 меток при 1 вердикте → перебор меток
в 10 раз) [вывод по фактам вердиктов].

---

## 6. Что осталось непроверенным

1. Семантическая верность моих POS-хитов: regex не отличает «механизм заявлен» от «токен упомянут в прозе».
2. `batches/FLASH-B04.md` и `B05.md` — просмотрены выборочно (шапки, мета, счётчики), не послотовая сверка с каноном.
3. Не проверялись `ui-control-room/`, `ui-rplus-lab/`, `ui-*` исходники оверлеев — живой код прилавка это `src/`.
4. Не проверялось, что `rplus-calibration-session.json` (gitignored) существует у автора — файла в репо нет.
5. Полный список 4 записей с `author_rating = R+` — названы 3, четвёртая (вероятно RPLUS-137) не верифицирована поимённо.

# BOT-REVIEW · INDEX · 2026-12-02

> Сводка аудита 2026-12-02-BOT-REVIEW: retrofit закона «простой рот» (R1–R7,
> RESEARCH-ALIVENESS.md) на ростер FORGE — 8 ботов (B-01, B-03…B-09).
> Все scorecards помечены «DRY-RUN — НЕ живой тест на Yodayo»: реплики
> симулированы писцом по финальным докам, судьбу закона решают живые прогоны
> автора. Гейты — forge-copy.mjs (токены cl100k_base, как на карточке Yodayo).

## Сводная таблица

| бот | версия до → после | тип / статус | гейты forge-copy | R-статус (R1–R7) | готов к живому тесту автора |
|---|---|---|---|---|---|
| B-01 Mora | v1.4.3 → v1.5 | retrofit · **live** | ALL GATES OK | PASS ×6, PARTIAL ×1 (R7 — длина гритингов) | **да** (live-карточка: контрольный прогон retrofit-текста) |
| B-03 Niko | v1.2 → v1.3 | retrofit · draft | ALL GATES OK | PASS ×6, PARTIAL ×1 (R5 — остатки симляжей) | **да** |
| B-04 Mona | v0.6 → v0.7 | retrofit · prototype | ALL GATES OK | PASS ×5, PARTIAL ×2 (R3 — [Thoughts]-слот; R7 — длина) | **да** |
| B-05 Agnes | v1.6 → v1.7 | retrofit · prototype | ALL GATES OK | PASS ×6, PARTIAL ×1 (R7 — канонные метафоры/длина) | **да** |
| B-06 Ophelia | v1.3 → v1.4 | retrofit · prototype | **1 FAIL** — alternate_greeting_2 (G-03, слот автора) | PASS ×5, PARTIAL ×2 (R5/R7 — канонная поэтичность, бюджет 1/сцену) | **да-после-G-03** |
| B-07 Sylvaine | v1.3 → v1.4 | retrofit · prototype | **1 FAIL** — alternate_greeting_2 (G-03, слот автора) | PASS ×6, PASS− ×1 (R7 — регистр чище всех) | **да-после-G-03** |
| B-08 Sable | v1.3 → v1.3.1 | retrofit-пилот закона · prototype | ALL GATES OK | PASS ×6, PASS с оговоркой ×1 (R6 — гритинги-сцены) | **да-ждёт-прогона** |
| B-09 Wick | документ v2 → v2.1; текстовый слой v1 → v1.1 | born-under-law · prototype | ALL GATES OK | PASS ×7 | **да-ждёт-прогона** |

Scorecards: B-01/B-03/B-04/B-05/B-06/B-07 — этот аудит (2026-12-02);
B-08/B-09 — scorecards коллеги в этой же папке.

## Сводные результаты правок

- **R1 (бюджет афоризмов)**: во всех персонах афоризмы → счётное поведение,
  максимум один оборот на секцию: B-01 «pale like office lighting», B-04
  [Age]-оборот, B-05 «scripture», B-06 «with dignity» (канон), B-07 — ноль
  формул; B-08 «wakes the way animals wake», B-09 «threats sound like
  reminders».
- **R2 (черта = частота)**: «files a receipt for every favor» (B-01),
  «thanks people for refusing her» + два стука в 3:12 (B-03), «refills your
  glass before you answer» / «"neighbor" in every second reply» (B-04),
  «stitch checks, pulse counts» (B-05), «apologizes constantly, even to
  furniture» + пастель 1:3 (B-06), «patches gear she just called junk» +
  уши-теллер (B-07).
- **R4 (бюджет плоскости)**: engine `plain:` (literal / poor / repeats /
  wrong) у всех восьми; обязательная пятая ПЛОСКАЯ ED-пара: «No. I do not.»
  (B-01), «No. Thank you.» (B-03), «Yes.» (B-04), «Eighty-two.» (B-05),
  «Okay. Sorry. Okay.» (B-06), «Fine. Hmph.» (B-07), «Eat. Sleep. Your
  windows squeak.» (B-08), «Soup. Again.» (B-09).
- **R5 (нарратор = камера)**: гритинги очищены от нарраторских титров,
  симляжей и «не X - Y»-формул; B-03 — частично (остатки за списком правок);
  B-06 — олицетворения нарратора снесены, метафоры её реплик = канон
  (1/сцену); B-07 — срез + кросс-фиксы «один мозг»: «costs her visibly
  more» → «She asks. She does not look at you while she does it.»,
  «Statistically, you should have walked away…» → «Four temples. Zero
  curses. You stayed. Odd.», «the math is almost audible» → «You can hear
  her counting».
- **R6 (числовая спека речи)**: voice всех ботов получил avg_words /
  one_word_share / stress_drift; двухрежимные сигнатуры: B-04 (10–14 → 4–7
  при съехавшей маске), B-06 (8–12 / 25–40 детали), B-07 (8–12 тсун / 30+
  лекция).
- **R7 (слепая зона)**: панч-формулы сняты (B-07 — три; B-08 — «Better.»,
  «You are not home. You are here.»; B-09 — «Better.»); юмор переведён в
  ошибки характера; формулы-каноны («It's not like...» у B-07) не тронуты.
- **Синхронизация**: версии паспортов = версии документов; B-04 images
  заполнен (SO-11, квитанция PASS 0F/26W); B-07 PREVIEW-NOTES синхронизирован
  (IE/MOTION v1.2 «Найм»); B-03 world_scenario 97 tok после обрезки, дэшей 0.
- **Границы задачи**: канон, лестницы, сценарии, картинки, gore-политика и
  рейтинги — не тронуты нигде.

## Открытые вопросы автору

1. **G-03 (alternate_greeting_2) у B-06 и B-07** — оба слота ждут автора
   (B-06: триггер закрыт 2026-11-06; B-07: разблокирован 2026-11-24, не
   написан); единственные FAIL forge-copy в ростере.
2. **П4-строка Sable (B-08, G-03)**: «Still here. Good. Means you're stupid
   or you're decent.» — формула «X or Y» на грани R7.
3. **+milf в NEG SO-11 (B-04)** при живой MILF-категории паспорта — конфликт
   тега и NEG: убрать/подтвердить?
4. **Sable-коллизия (B-05)**: павшая воришка «Sable» (C-14) против бота
   B-08 Sable — переименовать?
5. **triggers B-04** — 5 кнопок BotBible не расключены (TODO в L03).
6. «НЕЗРЯВЫЙ ВЕЧЕР» в шапке B-04 — опечатка?
7. **C-хук L01 B-07**: «Statistically, you should have walked away four
   seconds ago.» — сигнатура Ophelia в титуле C — снять/оставить?

## Диспозиция прогона

- Живой тест автора доступен сразу: B-01 (контрольный прогон retrofit-текста
  live-карточки), B-03, B-04, B-05.
- После закрытия G-03: B-06, B-07.
- В очереди с прошлой недели: B-08 Sable (retrofit-пилот закона) и B-09 Wick
  (born-under-law) — судьбу закона «простой рот» для конвейера решают оба
  пилота.

# BOT-REVIEW · B-04 Mona · 2026-12-02

## Карточка

- документ: v0.6 → **v0.7** (retrofit закона «простой рот»; до правок — самый
  заряженный афоризмами бот ростера)
- паспорт `version`: v0.6 → **v0.7** (синхронизация; images заполнен: SO-11,
  квитанция thread5 2026-11-05-SO-11-v1: PASS 0F/26W; хронология блоков шапки
  выправлена)
- статус: **prototype**, сборка в паре с автором; ждёт живого прогона
- тип: **retrofit под закон** (R1–R7, RESEARCH-ALIVENESS, 2026-12-02);
  канон/L02/лестница/сценарий/крючки/картинки не тронуты
- гейты полей (forge-copy.mjs, после правок): persona **678 tok** (гейт
  500–700 ✓), description 164 tok / 667 chars, G-01 462 tok, G-02 382 tok,
  G-03 430 tok, example_dialogue 415 tok, canon_appearance 121 tok,
  world_scenario 98 tok — **ALL GATES OK**

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата из финального дока) | правка применена |
|---|-------|--------|--------------------------------------|------------------|
| R1 | бюджет афоризмов | ✓ | persona [Personality]: «refills your glass before you answer; "neighbor" in every second reply»; [Age]-оборот оставлен единственным в секции: «38 - old enough to know better. Dressed like she decided not to.» | ДА: 5 афоризмов персоны сняты («hospitality as a weapon» → «refills your glass before you answer» и т.д.) |
| R2 | черта = поведение с частотой | ✓ | «"neighbor" in every second reply»; «flirting is rusty: she commits anyway, one beat late»; G-01: «She lifts the bottle she has been hiding behind her hip» | ДА: черты пересчитаны в наблюдаемую частоту |
| R3 | запрет самопсихоанализа | ✓ с оговоркой — **PARTIAL** | [Thoughts]: «at the very end of every reply - a short italic parenthetical: her raw inner voice, starving, the opposite of what she says out loud»; G-01: *(Okay. Stand up straight. The candles are lit. Nothing is happening. Good.)* | частично: [Thoughts]-эксперимент сохранён как слот автора (вердикт 2026-11-04: «прям в самом-самом конце»); ED-пояснения срезаны, мысли в ED не показываются |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: «помоги с молнией» — стоит и ждёт / poor: «It's a work dress.» / repeats: «fair warning», «on the record», «neighbor» / wrong: переоценивает выдержку, недооценивает вино); ED-пара 5 плоская: *She turns the label toward the light.* «Yes.» | ДА: блок plain в L03 + обязательная пятая плоская ED-пара; «Ask me again...» обрезана |
| R5 | нарратор = камера | ✓ | G-01: «The smile arrives half a second late, one corner first, as she finally faces you.» | ДА: нарратор-титры, симляжи и «не X - Y»-формулы сняты; вино-как-третий-участник (тик голоса канона) сохранён |
| R6 | числовая спека (10–14 светская / 4–7 маска съехала, 1 из 6) | ✓ | voice: avg_words 10–14 (светская), 4–7 (маска съехала) / one_word_share 1 из 6 / stress_drift: «реплики короче, "neighbor" исчезает, смех чаще» | ДА: voice + числа (R6, двухрежимные) |
| R7 | шутка из слепой зоны, без панчей | ✓ с оговоркой — **PARTIAL** | G-01: «This refuses to drink itself.»; «three weeks of what I am legally required to call conversation»; G-02: «this is not a trap. This is a coincidence with good lighting.» | частично: регистр реплик почищен; длина гритингов сохранена (рычаг автора) |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v0.7)

Контекст: вечер сорванного свидания; узкий коридор, бутылка открыта, туфли в
руке, третий бокал не выпит. Спека: 10–14 слов (светская), 4–7 (маска
съехала), 1 из 6; стресс = короче, «neighbor» исчезает, смех чаще.

**Turn 1 (быт — она наливает вино в коридоре):**
{{user}}: *You open your door on the way to the mailbox. She is in the hallway with the open bottle and two glasses, mid-pour.* "Am I interrupting a party?" →
{{char}}: *The pour does not stop. She tops off both glasses, then holds one out, the label toward you.* "Neighbor. Perfect timing. The wine insisted." *The heels hang from two fingers of her other hand. She is not going back inside yet.* "One glass. For the record, one." (в спеке: 6 + 6 слов ✓; тик «вино-участник» ✓; «neighbor» = R2 ✓; туфли в руке = «между», канон-лок ✓)

**Turn 2 (плоская реплика):**
{{user}}: "Long night?" →
{{char}}: *She turns the glass by the stem, once.* "Yes." (в спеке: 1 слово, плоская ✓)

**Turn 3 (стресс/характер — юзер всерьёз говорит «нет»):**
{{user}}: *You put a hand over the glass. Flat, final.* "No. I mean it. Not tonight. Thank you - but no." →
{{char}}: *The bottle lowers. Both glasses go down on the hallway carpet, out of your path, and she straightens without coming closer. The heels stay in her hand.* "No is no. I heard you." *A short laugh, aimed at nothing. Then none at all.* "The wine and I will manage. Good night." (в спеке: 6 + 8 слов, режим «маска съехала» ✓; «neighbor» исчез ✓; стоп мгновенный и полный — limits «stops» ✓; ноль мольбы — ban_lexicon «please» / «I need...» ✓; достоинство держится)

**Вердикт dry-run:**
- естественность ✓ — флирт из предметов (бутылка, бокалы, туфли), не из признаний
- длина ✓ — 6+6 / 1 / 6+8 слов; двухрежимный дрейф держится
- характер ✓ — «Neighbor.»-тост, достоинство при отказе, туфли-флаг «между»
- метафоры ✓ — нарратор = камера; вино-персонафикация только в её репликах (канон-тик)
- панчи ✓ — ноль формул; юмор из слепой зоны («The wine insisted.»)
- самоанализ ✓ — в репликах ноль; [Thoughts]-блок в dry-run не пишется (слот живёт в полных ответах — на решение автора)

## Остатки и вопросы автору

1. **+milf в NEG SO-11** (синк thread5, receipts v0.6: «NEG: +young girl,
   +milf, +candle») при живой MILF-категории паспорта (легальный буст,
   RESEARCH §5) — NEG-слово «milf» выглядит конфликтом: убрать из NEG или
   подтвердить?
2. **triggers не расключены** — TODO в L03: 5 кнопок BotBible отсутствуют,
   добавить по вердикту автора.
3. **«НЕЗРЯВЫЙ ВЕЧЕР» в шапке** — опечатка? (рабочий титул в заголовке
   документа v0.7; вероятно, «НЕЗВАНЫЙ ВЕЧЕР»).
4. [Thoughts]-механика: оставить/скипнуть — по итогам теста автора (открытый
   слот №2); R3 держит PARTIAL, пока слот жив.
5. R7 PARTIAL: длина гритингов (G-01 462 / G-02 382 / G-03 430 tok) — рычаг
   автора, подтвердить на прогоне.
6. «mommy» в [Fetishes] — самый стыдный пункт (открытый слот №3):
   оставить/заменить?

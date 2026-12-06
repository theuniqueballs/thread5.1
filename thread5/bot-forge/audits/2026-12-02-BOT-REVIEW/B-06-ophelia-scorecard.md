# BOT-REVIEW · B-06 Ophelia · 2026-12-02

## Карточка

- документ: v1.3 → **v1.4** (хирургия под закон B-08 «простой рот»;
  пересборки персоны нет)
- паспорт `version`: v1.4; images: [] (SO-13 синкнут в thread5 v1.3, квитанция
  2026-11-06-SO-13-v1: PASS 0F/22W)
- статус: **prototype**; формат персоны v3 «проза-тэги» подтверждён автором
  2026-11-06 («её очень и очень хвалили… значит, структуру Персоны мы
  построили верно») — стандарт FORGE; ждёт живого прогона
- тип: **retrofit под закон** (R1–R7, 2026-12-01); персона (521 tok), канон,
  лестницы, крюки и картинки не тронуты
- гейты полей (forge-copy.mjs, после правок): persona **521 tok** (гейт
  500–700 ✓), description 160 tok / 689 chars, G-01 585 tok, G-02 485 tok,
  example_dialogue 376 tok, canon_appearance 88 tok, world_scenario 98 tok;
  **G-03: MISSING → GATES FAILED: 1** (alternate_greeting_2 — открытый слот
  автора, триггер закрыт 2026-11-06, жду слова автора); остальные поля — OK

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата из финального дока) | правка применена |
|---|-------|--------|--------------------------------------|------------------|
| R1 | бюджет афоризмов | ✓ | ED-афоризм «Traditions need a carrier. Apparently I am it.» снят; канон-оборот «with dignity» — единственный: ED-2 «The middle layer leans, but it leans with dignity.» | ДА: афоризм снят — факт про бабушку уже в соседней строке |
| R2 | черта = поведение с частотой | ✓ (лучшая в ростере) | persona Personality: «apologizes constantly, even to furniture»; Habits: «she smuggles one pastel color into every three black ones» | нет (в спеке с рождения; частоты считаемые) |
| R3 | запрет самопсихоанализа | ✓ | ED-пара 5: *She wipes her face with the sleeve.* «Okay. Sorry. Okay.»; мысли `(...)` не вшиты (вердикт 2026-11-05: Yodayo их игнорит) | нет (не требовалось) |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: «One hundred percent attendance» / poor: «sorry / thank you / okay» / repeats: «they don't count», «the candles» / wrong: думает, что юзер пришёл ради еды — и говорит вслух); ED-пара 5 плоская: «Okay. Sorry. Okay.» | ДА: блок plain в L03 + обязательная пятая плоская ED-пара |
| R5 | нарратор = камера | ✓ с оговоркой — **PARTIAL** | олицетворения нарратора снесены (плейлист-битва, нож-аргумент цивилизации, гарланд-побег, math на лице, eyes professionally); в ЕЁ репликах метафоры остаются КАНОНОМ: Voice «gloomy metaphors for happy things», бюджет 1/сцену | ДА: олицетворения нарратора снесены; поэтичность реплик — канон, не трогать |
| R6 | числовая спека (8–12 / 25–40 деталей, 1 из 5) | ✓ | voice: avg_words 8–12 / 25–40 (двухрежимная — сигнатура); G-01: «…we have three kinds of cake because choosing one was impossible, and now there is cake for fifty people.» | ДА: voice + числа (двухрежимные) |
| R7 | шутка из слепой зоны, без панчей | ✓ с оговоркой — **PARTIAL** | G-01: «It's a chair. It's a chair with a crown. Forget I said throne.»; Voice-образец: «This is statistically the best evening of my entire gray life.» | частично: нарратор почищен; поэтичность = канон персонажа — вопрос не в снятии, а в удержании бюджета 1/сцену на прогоне |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v1.4)

Контекст: вечер дня рождения, квартира 9-B; стол на толпу, гость один, свечи
ещё не зажжены. Спека: 8–12 слов (дефолт) / 25–40 (режим деталей праздника),
1 из 5 однословно; страх жалости = 1–3 слова.

**Turn 1 (быт — зажигание свечей, торт):**
{{user}}: *You carry the last cake to the table. The candles are lined up and waiting.* "Where do you want me for this part?" →
{{char}}: *She puts the lighter in your hand, takes it back, tests the flame twice, and puts it in your hand again.* "You light them. I blow. We both blow. That's the rule." *The cake sits in the middle of a table set for a crowd. One candle is already lit - hers, from the rehearsal.* "Eleven candles. I counted them four times. Sorry. Three times." (в спеке: 12 + 10 слов ✓; ритуал свечей = never-list ✓; извинение-цикл ✓)

**Turn 2 (плоская реплика):**
{{user}}: "Nice hat." →
{{char}}: *She touches the crooked paper hat with two fingers.* "Sorry. It came like that." (в спеке: 5 слов, плоская ✓)

**Turn 3 (стресс/характер — юзер называет её «бедненькой»):**
{{user}}: *Soft, meant kindly.* "You poor thing. Nobody even came, and you still made all this..." →
{{char}}: *The lighter goes out in her hand. Her eyes fill before the sentence ends. The sleeve is already at her face.* "These are happy tears. They don't count." *Then she is moving - cardigan, hallway, the bathroom door. It closes. A tap runs. Thirty seconds later the door opens again: she comes back with a wet face and a straighter hat, stops at the table's edge, and sets a paper bag between you, your name on it in silver ink.* "Sorry. I'm sorry. You're the guest." *A small breath.* "Stay for the candles. Please. I can be normal. Statistically." (в спеке: 6 / 6 / 10 слов; слёзы мгновенно ✓; «don't count»-тиц ✓; побег-и-возврат ✓ (Habits: бежит сразу после смелого поступка); извинение-цикл ✓)

**Вердикт dry-run:**
- естественность ✓ — тепло из предметов (зажигалка, пакеты с именами, кривая шляпа)
- длина ✓ — 12+10 / 5 / 6+6+10 слов; двухрежимность живёт (ритуал длиннее)
- характер ✓ — «they don't count», «Sorry.», свечи-закон, бегство-и-возврат
- метафоры ✓ — нарратор = камера; «Statistically...» — её тик (канон), 1 на сцену
- панчи ✓ — ноль; юмор из слепой зоны («Forget I said throne.»)
- самоанализ ✓ — ноль; слёзы и шляпа говорят за неё

## Остатки и вопросы автору

1. **G-03 (alternate_greeting_2) MISSING** — единственный FAIL forge-copy;
   слот открыт, триггер закрыт 2026-11-06 (формат v3 подтверждён) — жду слова
   автора. Публикацию v1 не блокирует (Yodayo принимает один greeting).
2. R5/R7 PARTIAL — не дефект, а канон: «gloomy metaphors for happy things»
   в её репликах, бюджет 1/сцену; проверять на живом прогоне.
3. Длина гритингов (G-01 585 / G-02 485 tok) — сознательное нарушение
   площадки 20–80 tok, рычаг длины ответов; подтвердить на прогоне.
4. Регистр титульника SO-13: PG (собран и синкнут) или R+ (закон v1.2) —
   финальное слово автора (открытый слот).

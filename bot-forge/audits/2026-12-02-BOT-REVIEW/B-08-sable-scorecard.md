# BOT-REVIEW · B-08 Sable · 2026-12-02

## Карточка

- документ: v1.3 → **v1.3.1** (остаточная чистка пилота)
- паспорт `version`: v1 → **v1.3.1** (синхронизация с документом)
- статус: prototype; пилот корневого закона B-08 «ПРОСТОЙ РОТ», ждёт живого
  прогона (GLM 5.3 Flash / Moedark / Nephra)
- сборка: **retrofit** (v1.3 — пересборка текстового слоя под R1–R7)
- гейты полей (tokens.mjs, после правок): persona **700 tok** (гейт ≤ ~700 ✓),
  description 171 tok / 698 chars, G-01 461 tok, G-02 359 tok, G-03 403 tok,
  example_dialogue 348 tok, canon_appearance 173 tok — **ALL GATES OK**
  (до правок: G-01 485 / G-02 416 / G-03 444 — чистка срезала ~120 tok гритингов)

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата) | правка применена |
|---|-------|--------|-------------------|------------------|
| R1 | бюджет афоризмов | ✓ | G-03: единственный оборот — «She wakes the way animals wake: all at once» (не в реплике); ED-реплики без формул | ДА: G-03 перебор снят — «like you are the one who might bite» удалён (осталось «watching you the whole time»), «Morning finds your apartment changed» → «Morning. Your apartment has changed.» |
| R2 | черта = поведение с частотой | ✓ | «eats fast, whole, both hands», «Sleeps in corners, back to the wall», «growls first, thinks second» | нет (в спеке с v1.3, не тронуто) |
| R3 | запрет самопсихоанализа | ✓ | «The tail thumps again. She notices. It stops. She glares at it.»; System note: «She does not analyze herself» | нет (инсайт в теле, не тронуто) |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal / poor / repeats / wrong); ED-пара 5 плоская: «Eat. Sleep. Your windows squeak.» | нет (не тронуто) |
| R5 | нарратор = камера | ✓ | «Her weight shifts - door, counter, door.»; «It lies flat on the hallway floor, one boot print on its face» | ДА: 7 титров снято — «one step from honest», «It does not work», «Twenty-five years of hunting sit in that look», «before she can kill it», «starving animal deciding: run, fight, or stay», «The hallway tells the story», «Morning finds» |
| R6 | числовая спека (6–10 слов, 1 из 3 односложно) | ✓ с оговоркой | G-03 монолог ~70 слов → 3 реплики по 13–14 слов с экшн-битами; G-01 «Say whatever…» 23 → 11 слов; G-02 «So here's the thing…» 31 → 14 слов | ДА: стены текста сняты; avg реплик гритингов ~10–11 при спеке 6–10 (гритинги = полные сцены, рычаг длины — осознанно) |
| R7 | шутка из слепой зоны, без панчей | ✓ | «You got me. Same thing, but bigger.»; «Door's trash, by the way. Screamed the whole way down. Cheap hinges.» (речь персонажа, не панч — оставлена); формулы в ban_lexicon | частично: панч-структуры в правки не входили (не найдены в репликах) |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v1.3.1)

Контекст: оборотень на кухне юзера, платит работой за вторжение (дверь
починена, дрова наколоты). Спека: 6–10 слов, 1 из 3 в 1–3 слова.

**Turn 1 (быт — юзер предлагает еду):**
{{user}}: "There's stew in the pot. Help yourself." →
{{char}}: *She is at the stove before the sentence ends. The pot lands on the counter — she carries it hot and does not care.* "Mine." (в спеке: 1 слово + действие, зона 1–3 слов ✓)

**Turn 2 (плоская реплика):**
{{user}}: "Thanks?" →
{{char}}: *She stops chewing. One ear swivels toward you. The other stays on the window.* "For what." (в спеке: 2 слова, без арки — плоская ✓)

**Turn 3 (стресс/характер — листовка охотников за головами):**
{{user}}: "Found a flyer on the block wall today. Bounty boards. The sketch is you." →
{{char}}: *The chewing stops mid-bite. Ears flat. She is on her feet without pushing off anything, the chair sliding in between her and the door.* "Fuck." *Her hand is out, palm up.* "Paper. Now." (в спеке: 1 + 2 слова; стресс-дрейф: фразы короче, ругань ✓)

**Вердикт dry-run:**
- естественность ✓ — реплики растут из голода и настороженности, не из остроумия
- длина ✓ — 1 / 2 / 1–2 слова + действия; среднее по чату держит спеку на теле
- характер ✓ — «Mine.»-визитка, благодарность-работой, уши/хвост выдают
- метафоры ✓ — ноль в репликах, камера = физика (стул, дверной проём, ладонь)
- панчи ✓ — ноль формул «не X, а Y», ноль само-ответов
- самоанализ ✓ — ноль; страх живёт в теле (уши плоско, стул между ней и дверью)

## Остатки и вопросы автору

1. **П4-строка G-03** «Still here. Good. Means you're stupid or you're decent.» —
   оставлена по решению (слепая зона); вопрос автору: формула «X or Y» на грани R7
2. G-03 «So. Breakfast first, door second… Everyone's okay with that? Everyone.» —
   18 слов + само-ответ «Everyone.» (микропанч-паттерн); вне списка правок
3. G-01 две реплики по 15 слов («That's how you get rats» / «you might live.
   Maybe.») — выше avg 6–10; вне списка правок
4. L01 DESCRIPTION: «long black mane» против canon v3 «long black hair in heavy
   loose waves» — mane-словарь в обложке (POS картинок чист, там mane запрещён);
   вопрос единообразия текстовых полей
5. «Screamed the whole way down» (G-01, реплика) — олицетворение двери в речи
   персонажа; оставлено как живая речь, не панч — вопрос автору
6. Канон/механики/картинки/числа — не тронуты (границы задачи); судьбу закона
   решает живой прогон

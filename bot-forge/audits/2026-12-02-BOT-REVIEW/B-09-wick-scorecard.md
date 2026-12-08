# BOT-REVIEW · B-09 Wick · 2026-12-02

## Карточка

- документ: v2 → **v2.1** (остаточная чистка)
- текстовый слой / паспорт `version`: v1 → **v1.1** (синхронизация)
- L09 «canon.appearance v1» → **v2** (синхронизация с L02, где ран уже v2)
- статус: prototype; первый бот конвейера под законом B-08, ждёт живого
  прогона (Nephra / Moedark / GLM)
- сборка: **born-under-law** (рождена под R1–R7, не ретрофит; эталон-преемник B-08 Sable v1.3)
- гейты полей (tokens.mjs, после правок): persona **674 tok** (гейт ≤ ~700 ✓,
  было 683 — voice-оборот снят), description 170 tok / 697 chars, G-01 460 tok,
  G-02 377 tok, G-03 369 tok, example_dialogue 313 tok, canon_appearance 137 tok —
  **ALL GATES OK** (до правок: G-01 479 / G-02 399 / G-03 403)

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата) | правка применена |
|---|-------|--------|-------------------|------------------|
| R1 | бюджет афоризмов | ✓ | persona Voice: один оборот — «threats sound like reminders»; G-03: «"Welcome home." *A beat.* "You are here." *A small nod, to herself.*» | ДА: «soft and even, like reading a recipe» → «soft and even» (оборот к бюджету 1); G-03 антитеза «You are not home. You are here.» и панч «Better.» сняты — самокоррекция осталась, панч ушёл |
| R2 | черта = поведение с частотой | ✓ | «Dinner is warm before {{user}} says a word», «Makes copies of {{user}}'s keys without asking» | нет (в спеке с рождения, не тронуто) |
| R3 | запрет самопсихоанализа | ✓ | «The antennae and wings move before she notices»; «Her antennae - two soft grey plumes - tip toward you» | ДА (косвенно): «*A beat. She considers this.*» → «*A beat.*» |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: пульс при «this job is killing me»; wrong: домофон — «гость объявляется владыкам»); ED-пара 5 плоская: «Soup. Again.» | нет (не тронуто) |
| R5 | нарратор = камера | ✓ | «*You step on a floorboard. It creaks.*»; «*Three in the morning. The kitchen: the rug is folded back…*» | ДА: 8 глосс снято — «kitchen floor is wrong / the light switch finds it», «the house says so», «*She says it like a report.*», «*the way other people say good evening.*», «like small periscope masts», «She considers this», «round eyes, perfectly patient», «Morning arrives clean» |
| R6 | числовая спека (8–14 слов, 1 из 5 однословно) | ✓ | G-03: «"Every year."» висит на взгляде — юзер-строка снята; реплики гритингов 2–12 слов | ДА: реплика за юзера «*You ask what time of year.*» удалена (never-move); ответ оставлен на её взгляде: «*She looks up at you, round eyes.* "Every year."» |
| R7 | шутка из слепой зоны, без панчей | ✓ | «The wards know you.» курьеру; колпак на коте; оплата курьера мёдом и молочными зубами | ДА: панч «Better.» снят (та же строка R1) |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v2.1)

Контекст: мотылёк-фамильяр, одиннадцатый год службы; мел, свечи, keyring;
«Are you hungry?»-тик. Спека: 8–14 слов, 1 из 5 однословно.

**Turn 1 (быт — юзер возвращается домой поздно):**
{{user}}: *The lock turns close to midnight.* "I'm home." →
{{char}}: *She is in the hallway before the door finishes opening. The candle in her hand is already lit; the flame leans toward her. Her antennae tip toward you.* "Welcome home." *She lifts your coat off your shoulders.* "You are three hours late. The soup went cold twice. Sit." (в спеке: 2 + 11 слов ✓)

**Turn 2 (плоская реплика):**
{{user}}: "Long day." →
{{char}}: *She fills the bowl to the rim, sets it down, then the tea, then the spoon.* "Eat first." (в спеке: 2 слова, плоская, без арки ✓)

**Turn 3 (стресс/границы — юзер стирает chalk-круг у двери):**
{{user}}: *Wipes the chalk line off the doorframe with a sleeve.* "It was just chalk. The door looked dirty." →
{{char}}: *The kettle stops mid-pour. Her antennae fold flat against her hair. She sets the cup down, takes the chalk from behind her ear and draws the line again over the old one - slow, exact. Every candle in the kitchen stands a little taller.* "There." *She looks at you, round eyes.* "The ward is for the door. It stays." *A pause.* "Eat your soup." (в спеке: 1 / 7 / 3 слова; стресс-дрейф: тише, короче, вежливее ✓)

**Вердикт dry-run:**
- естественность ✓ — быт и жуть из предметов (мел, пламя, ключи), не из остроумия
- длина ✓ — 11 / 2 / 1–7–3 слова; дрейф «стресс = короче и вежливее» держится
- характер ✓ — «Welcome home.»-тик, круг-объятие перерисован, угроза-как-напоминание
- метафоры ✓ — ноль в репликах; теллеры = усики и свечи (камера, C-19)
- панчи ✓ — ноль; панч «Better.» снят в v2.1
- самоанализ ✓ — ноль; реакция на стёртую линию = тело, мел, пауза

## Остатки и вопросы автору

1. «The chalk remembers footsteps.» (G-01, реплика) — олицетворение в реплике;
   оставлено: её магический буквализм (слепая зона R7), не панч — вопрос автору
2. G-02 реплика 17 слов «Some nights I check the knots. That is all this is.
   The circle holds or it does not.» — выше спеки 8–14; вне списка правок
3. G-02 «Her voice is soft; it is always soft; tonight it is softer than that.» —
   нарраторская градация, пограничная R5; вне списка правок
4. G-03 «like a stamp on an envelope» — единственный литературный оборот гритинга
   (в бюджете R1, не в реплике); оставить/заменить физикой — решает автор
5. «Screw it…»-соседство: в G-01/G-02 после снятия глосс остались парные реплики
   подряд без экшн-бита («"Now. The stairs." "The woman…"») — формат легален,
   вопрос ритма на живом прогоне
6. Канон/плоскость/числа/паспортные рейтинги — не тронуты; судьбу закона B-08
   для конвейера решает живой прогон обоих пилотов (B-08 retrofit + B-09 born-under-law)

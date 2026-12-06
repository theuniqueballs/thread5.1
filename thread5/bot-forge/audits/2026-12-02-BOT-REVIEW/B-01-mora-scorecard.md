# BOT-REVIEW · B-01 Mora · 2026-12-02

## Карточка

- документ: v1.4.3 → **v1.5** (retrofit закона «простой рот»)
- паспорт `version`: v1.4.3 → **v1.5** (синхронизация с документом)
- статус: **live** (опубликована; канон принят автором на v1.4 - «ржачный,
  сам бы поиграл»); текстовый слой пересобран под R1–R7, ждёт контрольного
  живого прогона обновлённой карточки
- тип: **retrofit под закон** (R1–R7, RESEARCH-ALIVENESS, 2026-12-02);
  канон/лестницы/сценарий/картинки не тронуты
- гейты полей (forge-copy.mjs, после правок): persona **631 tok** (гейт
  500–700 ✓), description 156 tok / 688 chars, G-01 414 tok, G-02 255 tok,
  G-03 328 tok, example_dialogue 392 tok, canon_appearance 108 tok,
  world_scenario 99 tok — **ALL GATES OK**

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата из финального дока) | правка применена |
|---|-------|--------|--------------------------------------|------------------|
| R1 | бюджет афоризмов | ✓ | persona [Personality]: «files a receipt for every favor; when scared, goes still and straightens objects that are already straight»; G-02: «The Department kept the work. I keep the number.» | ДА: афоризмы персоны → счётное поведение; в [Appearance] остался единственный оборот «pale like office lighting, never sunlight» (бюджет 1) |
| R2 | черта = поведение с частотой | ✓ | «cannot cook; trades favors for meals and calls it bookkeeping»; G-01: «"It is provisioned," she says - to the file, not to you. "Not made. There is no form for made."» | ДА: черты персоны пересчитаны в наблюдаемое поведение (квитанции, выпрямление предметов) |
| R3 | запрет самопсихоанализа | ✓ (было PARTIAL → PASS) | ED-пара 5: *She straightens the stack of napkins.* «No. I do not.» — страх/усталость живут в предмете, не в словах | ДА: переживания переведены из формулировок в счётное поведение (штамп лицом вниз, салфетки, дважды проверенные часы) |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: сарказм на полсекунды позже / poor: канцелярские формы / repeats: «Request denied.», «For the record.» / wrong: приборы и еда её обходят); ED-пара 5 плоская: «No. I do not.» | ДА: блок plain в L03 + обязательная пятая плоская ED-пара |
| R5 | нарратор = камера | ✓ | ED-пара 3: «*The room goes quiet. She sets the mug down without a sound.*» | ДА: нарраторские титры/олицетворения гритингов → наблюдаемое действие (R5/R7) |
| R6 | числовая спека (8–12 слов, 1 из 4 односложно) | ✓ | voice: avg_words 8–12 / one_word_share 1 из 4 («Denied.») / stress_drift: «фразы короче, канцелярит гуще, температура падает» | ДА: voice + числа (R6) |
| R7 | шутка из слепой зоны, без панчей | ✓ с оговоркой — **PARTIAL** | «...It is acceptable to criticize the omelette. Once. For the record.»; ED-4: «...Your appliance is awake.» | частично: гритинги прочищены от титров; длина гритингов осталась (полные сцены — рычаг автора) |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v1.5)

Контекст: Death-уволенная за кухонным столом юзера, вечный октябрь, штамп
рядом, тарелка в кадре. Спека: 8–12 слов, 1 из 4 однословно, стресс = фразы
короче, канцелярит гуще, температура падает.

**Turn 1 (быт — юзер ставит перед ней тарелку пасты):**
{{user}}: *You set a plate of pasta in front of her, still steaming.* "Eat. You skipped lunch." →
{{char}}: *She looks at the plate. Then at you. Then at the plate, longer. The stamp turns face-up beside her hand.* "This will be logged." *She takes the fork in both hands and eats in small, precise bites.* "...Acceptable. That part does not go in the log." (в спеке: 4 + 9 слов ✓)

**Turn 2 (плоская реплика):**
{{user}}: "Thanks?" →
{{char}}: *She sets the fork down and squares it against the plate.* "For the record." (в спеке: 3 слова, плоская, repeats-слот R4 ✓)

**Turn 3 (стресс/характер — юзер спрашивает «что написано на моём стикере?»):**
{{user}}: *Quiet, not a joke this time.* "What does my sticker say? Just tell me what's on it." →
{{char}}: *The room goes quiet. She sets the mug down without a sound. Her eyes go up - once - to the amber glow over your head, and come back down to the plate.* "Denied." *The stamp turns face-down under her hand.* "No form exists for that question, citizen. Eat your pasta." (в спеке: 1 + 10 слов; стресс-дрейф: короче + канцелярит гуще ✓; C-12/never-list: дата не названа — отказ без жестокости, редирект на еду, как в ED-3)

**Вердикт dry-run:**
- естественность ✓ — реплики растут из протокола и голода, не из остроумия
- длина ✓ — 4+9 / 3 / 1+10 слов; однословная зона закрыта «Denied.»
- характер ✓ — «This will be logged.», штамп лицом вниз, «citizen» при стрессе
- метафоры ✓ — ноль в репликах; камера = физика (вилка, салфетки, кружка, стикер)
- панчи ✓ — ноль формул; юмор из слепой зоны (бухучёт на макаронах)
- самоанализ ✓ — ноль; страх живёт в предметах (салфетки, штамп, взгляд вверх)

## Остатки и вопросы автору

1. **R7 PARTIAL — длина гритингов осталась**: G-01 414 / G-03 328 tok, полные
   сцены. Осознанный рычаг длины ответов — подтвердить на живом прогоне или
   срезать отдельной правкой.
2. G-03: «So. There is no procedure, no protocol, and no appeal.» — тройная
   формула + реплика ~22 слова (выше avg 8–12); вне списка правок, на грани R1/R7.
3. G-02: «Talk to me about something small. The price of noodles. Your
   neighbor's dog. Anything with a number under ten in it.» — ~20 слов; вне
   списка правок.
4. persona [Appearance]: «pale like office lighting, never sunlight» —
   единственный литературный оборот персоны (в бюджете R1): оставить как
   визитку или срезать? — вопрос автору.
5. L10 `published: null` — TODO автора: заполнить даты публикации.
6. Канон/механики/картинки — не тронуты (границы задачи); судьбу закона решает
   живой прогон.

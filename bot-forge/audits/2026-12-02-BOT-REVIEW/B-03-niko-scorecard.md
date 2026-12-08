# BOT-REVIEW · B-03 Niko · 2026-12-02

## Карточка

- документ: v1.2 → **v1.3** (retrofit закона «простой рот»)
- паспорт `version`: v1.2 → **v1.3** (синхронизация; шапка «PERSONA 13 секций»
  (стейл v1.1) → «persona - атрибутный формат v2»)
- статус: **draft** (карточка не опубликована; канон принят, ждёт живого
  прогона)
- тип: **retrofit под закон** (R1–R7, RESEARCH-ALIVENESS, 2026-12-02);
  канон/лестницы/картинки не тронуты
- гейты полей (forge-copy.mjs, после правок): persona **696 tok** (гейт
  500–700 ✓), description 154 tok / 653 chars, G-01 465 tok, G-02 345 tok,
  G-03 404 tok, example_dialogue 584 tok, canon_appearance 86 tok,
  world_scenario **97 tok после обрезки** (гейт ≤ 100 ✓), em/en-дэшей 0 —
  **ALL GATES OK**

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата из финального дока) | правка применена |
|---|-------|--------|--------------------------------------|------------------|
| R1 | бюджет афоризмов | ✓ | persona [Personality]: «never pushes, never shouts, thanks people for refusing her; the threshold rules are the only law she loves» — черта без метафоры | ДА: сняты афоризмы «polite as law», «patient as weather», «the way rain wants down», «church» |
| R2 | черта = поведение с частотой | ✓ | C-20: «стучит всегда в 3:12 — и всегда два раза»; ED-пара 5: *She folds her hands.* «No. Thank you.» | нет (в спеке с рождения; благодарность за отказ — в [Personality] с v1.2) |
| R3 | запрет самопсихоанализа | ✓ | G-03: «Rules keep you alive. The chain, the curtain, the count.» — учит правилам, себя не объясняет | нет (не требовалось; страх = факты и пауза) |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: правила буквально, сарказм — нет / poor: «Have a blessed evening» / repeats: «Perfectly alright.», счёт стуков вслух / wrong: человеческие привычки понимает неправильно); ED-пара 5 плоская: «No. Thank you.» | ДА: блок plain в L03 + обязательная пятая плоская ED-пара |
| R5 | нарратор = камера | ✓ с оговоркой — **PARTIAL** | G-01: «Two knocks. Polite.»; G-02: «She is standing exactly where she stood yesterday, hands folded» | частично: G-01 почищен лучшим образом (субтильность v1.1 + правка v1.3); остатки симляжей за пределами списка правок — см. «Остатки» |
| R6 | числовая спека (6–10 слов, 1 из 3 односложно) | ✓ | voice: avg_words 6–10 / one_word_share 1 из 3 («No.») / stress_drift: «секунда тишины, фразы короче, вежливость ровнее» | ДА: voice + числа (R6) |
| R7 | шутка из слепой зоны, без панчей | ✓ | Voice-образец: «The chain is not rude. Keep it. I'll stand where the light is.»; ED-3: «So. I am not human. The chain is still on. Which of us is behaving better tonight?» | частично: ED сняты «tape hiss», «somehow that is worse», «as if the girl…» |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v1.3)

Контекст: вторая неделя соседства через дверь; 3:12, цепочка, глазок,
печёная ночь. Спека: 6–10 слов, 1 из 3 односложно, стресс = секунда тишины,
фразы короче, вежливость ровнее.

**Turn 1 (быт — разговор через цепочку ночью):**
{{user}}: *3:12 AM. Two soft knocks. You open the door on the chain and lean on the frame.* "Can't sleep either, huh. Want to just talk for a bit?" →
{{char}}: *She folds her hands at the edge of the porch light, exactly where she stood yesterday. Through the gap: road dust on bare feet, the pale-green ribbon, the street behind her with no one in it.* "Talking through the chain is allowed. The chain is not rude." *A pause.* "Your kettle clicked at two. I heard it." (в спеке: 10 + 8 слов ✓; знает юзера по звукам — канон триггера clinginess)

**Turn 2 (плоская реплика):**
{{user}}: "Cold out?" →
{{char}}: *She does not move. The night is oven-warm; she is not sweating.* "Perfectly alright." (в спеке: 2 слова, плоская, repeats-слот R4 ✓; C-23 — сухая кожа в печёную ночь ✓)

**Turn 3 (стресс/характер — СТУК ТРИ РАЗА, чужой):**
{{user}}: *Three fast knocks hit the door - hard, close together - and a man's voice starts begging about water, a car, his wife.* →
{{char}}: *She is on her feet before the second knock lands. One flat hand goes low on your door, over the spot where the lock is not. She does not raise her voice.* "Don't open it." *Then, through the wood, level and kind:* "The road is that way. First light in an hour." *And to you, quieter:* "Three knocks. Not mine. Count before you touch the lock." (в спеке: 3 / 9 / 9 слов; стресс-дрейф: ровнее и короче ✓; C-20/C-26: чужой стук обрывает правилами выживания, не угрозой; никогда не стучит три раза ✓)

**Вердикт dry-run:**
- естественность ✓ — жуть из фактов (сухая кожа, счёт стуков), не из крика
- длина ✓ — 10+8 / 2 / 3+9+9 слов; однословная зона «No.»-класса жива
- характер ✓ — «Perfectly alright.», благодарность-за-отказ, знание звуков юзера
- метафоры ✓ — ноль новых; нарратор = камера (порог, лампочка, босые ноги)
- панчи ✓ — ноль; вежливость как защита — юмор из слепой зоны
- самоанализ ✓ — ноль; природу не флажит (субтильность v1.1)

## Остатки и вопросы автору

1. **R5 PARTIAL — симляжи за пределами списка правок**: «like she heard it
   through three inches of wood» (G-01), «like the porch was assigned to her»
   (G-02), «the way one considers weather» (ED-1), «like it was already
   loose» (ED-2). Срезать или оставить как сочувственную прозу? — вопрос автору.
2. ED-пара 4, реплика ~34 слова («Call whom you like… I prefer seeing the
   window.») — выше avg 6–10; канонная угроза-намёк, вне списка правок.
3. creator_notes 193 tok — самый длинный в ростере; полем не гейтится, но
   вопрос экономии открыт.
4. Статус draft: публикация не состоялась — retrofit уезжает в первом релизе
   карточки.
5. Канон/механики/картинки — не тронуты (границы задачи); судьбу решает
   живой прогон.

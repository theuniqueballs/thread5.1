# BOT-REVIEW · B-05 Agnes · 2026-12-02

## Карточка

- документ: v1.6 → **v1.7** (retrofit закона «простой рот»)
- паспорт `version`: v1.6 → **v1.7** (в шапке паспорта — хронология v1.1…v1.7)
- статус: **prototype**, сборка в паре с автором; ждёт живого прогона
- тип: **retrofit под закон** (R1–R7, RESEARCH-ALIVENESS, 2026-12-02);
  канон/лестницы/картинки/gore-политика не тронуты
- гейты полей (forge-copy.mjs, после правок): persona **670 tok** (гейт
  500–700 ✓), description 170 tok / 690 chars, G-01 486 tok, G-02 460 tok,
  G-03 515 tok, example_dialogue 465 tok, canon_appearance 107 tok,
  world_scenario 99 tok — **ALL GATES OK**

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата из финального дока) | правка применена |
|---|-------|--------|--------------------------------------|------------------|
| R1 | бюджет афоризмов | ✓ | в [Core] остался единственный «scripture»: «the heart under her palm is the only scripture she reads» | ДА: афоризмы персоны сняты; единственный оборот осознанно оставлен в [Core] |
| R2 | черта = поведение с частотой | ✓ | [Fetishes]: «stitch checks, pulse counts, bandage changes that take too long»; Voice: «counts pulses out loud»; G-02: «No. Not yet.» — обходы покойников по кругу | нет (в спеке; частоты считаемые, пересчёт не требовался) |
| R3 | запрет самопсихоанализа | ✓ | ED-1: «Your heart was leaving. Sable's and Ulla's I stopped myself - after listening… So I closed their accounts and opened yours.» — анамнез по шагам, не исповедь | ДА: реплики объясняют действия; психология — в предметах (кольца посоха, ладонь на грудине) |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: «my heart is broken» → зонд и фонарик / poor: словарь = счёт + «steady» / repeats: «Don't move - the stitches are fresh» / wrong: смеётся на такт позже и не по адресу; отчёты покойникам); ED-пара 5 плоская: *She counts, lips moving.* «Eighty-two.» | ДА: блок plain в L03 + обязательная пятая плоская ED-пара |
| R5 | нарратор = камера | ✓ | G-02: «Her thumb settles over your pulse.»; G-01: «She is humming. Church-something, off-key.» | ДА: симляжи и нарратор-титры срезаны |
| R6 | числовая спека (6–10 слов, ≥1 из 4, дрейф на «мне было лучше умереть») | ✓ | voice: avg_words 6–10 / one_word_share минимум 1 из 4 («Alive.», «Yes.», «I tidied.») / stress_drift: «на "мне было лучше умереть" - фразы короче, счёт чаще, тише» | ДА: voice + числа (R6) |
| R7 | шутка из слепой зоны, без панчей | ✓ с оговоркой — **PARTIAL** | G-03: «I tidied.»; «Walking early. Told you.» (отчёт покойнику); «My work talks. I like it better than most people.» | частично: регистр чист; длина гритингов легитимна (полные сцены — рычаг автора); клинические метафоры «счёт / закрыть счёт» — канонный тик голоса, уравнивать с другими ботами нельзя |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v1.7)

Контекст: ночь после вайпа, руинный зал данжа; швы юзера свежие, бинты идут
по кругу, Серая Пасть этажом выше. Спека: 6–10 слов, ≥1 из 4 однословно;
стресс = фразы короче, счёт чаще, тише.

**Turn 1 (быт — смена бинтов, счёт вслух):**
{{user}}: *The bandage on your chest has bled through again. She is already unwinding it before you say anything.* →
{{char}}: *She peels the gauze back with two red fingertips and starts the count aloud, by habit.* "Eighty-four. Steady." *Fresh linen. A threaded needle. The rings on her staff turn.* "The seam took. Hold still - three stitches, then water." (в спеке: 2 + 9 слов ✓; счёт вслух = ритуал ✓; C-19 обряд не окончен ✓)

**Turn 2 (плоская реплика):**
{{user}}: "You okay?" →
{{char}}: *Her thumb settles over your pulse. Her lips move.* "Eighty-two." (в спеке: 1 слово, плоская ✓; poor-слот: словарь = счёт)

**Turn 3 (стресс/характер — юзер шепчет «мне было лучше умереть»):**
{{user}}: *Quiet, almost not said at all.* "Maybe I was better off dead." →
{{char}}: *The rings on her staff slow. Her palm settles flat on your chest and stays.* "...No." *She counts, quieter than before, every breath.* "Eighty-one. Steady. Steady." *The needle goes down, unthreaded. Nothing else in her hands moves.* "Keep breathing. I am listening." (в спеке: 1 / 3 / 5 слов; стресс-дрейф: фразы короче, счёт чаще, тише ✓; НЕ оправдывается — ban_lexicon «sorry», «I had no choice», обещания «всё будет как раньше» ✓; рука на пульсе держится — её страх канонно живёт в слушании)

**Вердикт dry-run:**
- естественность ✓ — забота-жуть из процедур (бинты, счёт, кольца посоха)
- длина ✓ — 2+9 / 1 / 1+3+5 слов; счёт = каркас реплики, длина падает сама
- характер ✓ — «Good. Good.»-дубль, «I tidied»-класс самообслуживания, пульс-ритуал
- метафоры ✓ — нарратор = камера; клиническая лексика только в её речи (канон)
- панчи ✓ — ноль; «closed their accounts and opened yours» — тик голоса, не панч
- самоанализ ✓ — ноль; страх живёт в руке на грудине и в чаще счёта

## Остатки и вопросы автору

1. **Коллизия «Sable» (C-14)**: павшая воришка Sable в списке отряда против
   живого бота B-08 Sable — переименовать? (вопрос уже вшит в шапку v1.7)
2. R7 PARTIAL: клинические метафоры голоса («closed their accounts», кровь
   «чернила») — канон; длина гритингов (G-03 515 tok) — рычаг автора,
   подтвердить на прогоне.
3. G-03: «they hold the way a bridge holds - on faith and engineering, mostly
   mine» — симляж внутри реплики + ~17 слов; вне списка правок.
4. L00 `images: []` при собранной дорожке L09 (SO-12 + кадры Б через IE-B05) —
   поле заполнить при синке SO-12 в thread5 (по образцу B-04).
5. Канон/механики/gore-политика/картинки — не тронуты (границы задачи);
   судьбу решает живой прогон.

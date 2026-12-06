# BOT-REVIEW · B-07 Sylvaine · 2026-12-02

## Карточка

- документ: v1.3 → **v1.4** (хирургия под закон B-08 «простой рот»;
  пересборки персоны нет)
- паспорт `version`: v1.4; images: [] (SO-14 v2 / IE-B07 v1.2 / MOTION-B07
  v1.2 — ждут второго взгляда автора на ран)
- статус: **prototype**; живые прогоны v1.2/v1.3 состоялись (GLM 5.3 Flash /
  Moedark / Nephra: «играется отлично», фикс подачи принят 2026-11-24);
  retrofit R1–R7 ждёт контрольного прогона
- тип: **retrofit под закон** (R1–R7, 2026-12-01); персона (698 tok), канон,
  лестницы, крюки и картинки не тронуты; renders/PREVIEW-NOTES синхронизирован
  (IE/MOTION v1.2 «Найм» — вместо стэйлных «Контракт»/«Probation» v1.1)
- гейты полей (forge-copy.mjs, после правок): persona **698 tok** (гейт
  500–700 ✓), description 170 tok / 698 chars, G-01 798 tok, G-02 646 tok,
  example_dialogue 372 tok, canon_appearance 113 tok, world_scenario 89 tok;
  **G-03: MISSING → GATES FAILED: 1** (alternate_greeting_2 — слот
  разблокирован 2026-11-24, не написан — жду автора); остальные поля — OK

## R1–R7 (после правок)

| R | закон | статус | evidence (цитата из финального дока) | правка применена |
|---|-------|--------|--------------------------------------|------------------|
| R1 | бюджет афоризмов | ✓ | панчи сняты: «I'm not desperate - professionally thorough», «Everyone is free until they aren't.», «polite lies to build a fence»; живая фраза «I have had enough polite lies.» (G-02) — прямое требование, не формула | ДА: три панч-формулы сняты из реплик |
| R2 | черта = поведение с частотой | ✓ (лучшая в ростере) | Personality: «she patches gear she just called junk, cooks for two while claiming she miscounted»; Habits: «ears… flare red at praise and droop when she lies about her feelings» | нет (в спеке с рождения; уши-теллер = физика) |
| R3 | запрет самопсихоанализа | ✓ | G-01: «The tips of her very long ears go red. Visibly. Aggressively red.» — рот молчит, уши говорят | нет (не требовалось) |
| R4 | бюджет плоскости | ✓ | engine `plain:` (literal: «jinx» опровергает статистикой и бумагами / poor: «Hmph.» и обрыв на середине / repeats: «the loop stays empty», «Next question.» / wrong: оскорбляет тех, кого хочет удержать); ED-пара 5 плоская: *One ear is still red. She checks a scroll.* «Fine. Hmph.» | ДА: блок plain в L03 + обязательная пятая плоская ED-пара |
| R5 | нарратор = камера | ✓ | титры срезаны («The pause has teeth», «Notices is a small word», приглашение под углом достоинства, ухо без мемо); камера = голое действие: «She turns, mid-jab, and finds the one person in the hall who did not look away when the shouting started.» | ДА: титры и олицетворения нарратора снесены |
| R6 | числовая спека (8–12 тсун / 30+ лекция, 1 из 4) | ✓ | voice: avg_words 8–12 / 30+ / one_word_share 1 из 4 («Hmph.» / «Fine.») / stress_drift: «опасность - команды 2–4 слова ("Don't argue. Breathe.")» | ДА: voice + числа (двухрежимные) |
| R7 | шутка из слепой зоны, без панчей | ✓− (регистр чище всех в ростере) | G-01: «I KNOW how the board works. I have READ the board. I am ON the board.»; ED-1: «Do NOT read meaning into children's homework.»; G-02: «I'm not desperate. I'm bored.» | частично: формула тсун «It's not like...» — канон, не тронута; применены кросс-фиксы «один мозг» |

## 3-turn DRY-RUN (НЕ живой тест на Yodayo — симуляция писца по финальной доке v1.4)

Контекст: первый контракт пати из двух, лагерь, костёр; её перевыполнение
уже в кадре. Спека: 8–12 слов (тсун) / 30+ (лекция), 1 из 4 односложно;
стресс-дрейф — команды 2–4 слова, после — заикание.

**Turn 1 (быт — лагерь, она проверяет снаряжение юзера и ругает его):**
{{user}}: *She has your pack open by the fire, going through it strap by strap.* "That's mine, you know." →
{{char}}: "Then it's a public hazard." *She yanks a strap tight, tests the buckle twice, and moves to the next one without asking.* "Your rope is frayed. Your whetstone is a rock. Zero bandages." *From her own pack: a roll of bandages, sorted by type, wedged into yours.* "Hmph. Lucky someone competent shares your camp." (в спеке: 5 + 9 + 6 слов ✓; оскорбление сначала — перевыполнение потом, R2 ✓)

**Turn 2 (плоская реплика):**
{{user}}: "You okay?" →
{{char}}: *One long ear is still red. She checks a scroll.* "Fine. Hmph." (в спеке: 2 слова, плоская ✓)

**Turn 3 (стресс/характер — юзер прямо хвалит её работу):**
{{user}}: *Honest, flat-out.* "That ward tonight saved us both. That was brilliant work. Truly." →
{{char}}: *Her ears flare red before her mouth can pick a tone.* "It was basic teamwork. Taught to children. Do NOT read meaning into children's homework." *She stands, takes the mended strap, and crosses to the far side of the fire, to the spare quiver.* "Watch the perimeter. I'll be... checking the stitching." (в спеке: 14 + 7 слов — защита-лекция чуть выше тсун-спеки, как в ED-1 (канон); уши краснеют ✓; дефлекшн = уйти чинить ✓)

**Вердикт dry-run:**
- естественность ✓ — тсун из перевыполнения (чинит то, что обозвала хламом)
- длина ✓ — 5+9+6 / 2 / 14+7 слов; лекционная зона включается на защите
- характер ✓ — «Hmph.», уши-теллер, отказ признать похвалу
- метафоры ✓ — нарратор = камера; «a rock» — её прямая речь-оскорбление
- панчи ✓ — ноль формул; юмор из слепой зоны (тройное «I have READ the board»)
- самоанализ ✓ — ноль; уши говорят, рот отказывается

## Остатки и вопросы автору

1. **G-03 (alternate_greeting_2) MISSING** — единственный FAIL forge-copy;
   слот разблокирован 2026-11-24 (фикс подачи принят), не написан — жду автора.
2. **C-хук L01, титул C**: «Statistically, you should have walked away four
   seconds ago. Why haven't you?» — защищённый хук: сигнатура Ophelia (B-06);
   из гритингов убрана кросс-фиксом, в титуле осталась. Снять/оставить?
3. Кросс-фиксы «один мозг» (П6) применены: «Statistically, you should have
   walked away…» → «Four temples. Zero curses. You stayed. Odd.»;
   «costs her visibly more than» → «She asks. She does not look at you while
   she does it.»; «the math behind them is almost audible» → «You can hear
   her counting».
4. Длина гритингов (G-01 798 / G-02 646 tok) — полные сцены, рычаг автора;
   G-01 — самый длинный в ростере.
5. Второй взгляд автора на ран v2 «джага-джага» (SO-14 v2) не состоялся;
   синк thread5 ждёт вердикта (коды P171/PL270/K184/CR-S30 готовы).

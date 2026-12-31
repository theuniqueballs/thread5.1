# THREAD 5.1 FLASH — Batch FLASH-B07-TSUBAKI35-22: «TSUBAKI 3.5 BENCH» — SIDECAR (22 генерации · EXP · SFW)

Отдельный sidecar-эксперимент ночи B07: тест модели **Tsubaki 3.5** (обычная
версия, не Flash) в text-to-image. Это НЕ 22 production-слота B07 — это
самостоятельная копируемая очередь на той же полке (store.ts подбирает
префикс FLASH-, парсер понимает P-идентификаторы), вне грамматики 33 слотов.
Цель — увидеть поведение самой модели и отдельно эффект community-рецепта
«TSUBAKI 3.5 ANIME COLORING», не смешивая настройки. Все настройки одинаковы
на 22 генерациях: 1 результат за генерацию; одинаковая базовая quality tier;
одинаковое разрешение XL (если доступно); 2K и дорогой tier — нет; Prompt
Helper и Prompt Helper V2 — выкл; Quality Tag Booster — выкл; Color Palette —
выкл; LoRA — выкл; Style Reference — выкл; Toolbox/reference images — не
используются; **Negative Prompt пуст на всех 22 генерациях** (поле NEG ниже —
служебная строка, в PixAI не вставлять). Промпты — английский естественный
язык, как рекомендует PixAI; danbooru-теги из FLASH не копируются.
Параметры и план — batches/FLASH-B07-PROVENANCE.md §6.

═══ BLOCK A — MODEL FOCUS (P01–P12) ═══

P01 — focus-a-portrait-default (EXP · SFW)
THESIS: Prompt A (портрет, seed 3501) · Focus Default · аккаунт A01, генерация 1. Проверка: как модель по умолчанию рисует женское лицо на крупности.
POS: A close-up portrait of an adult anime woman. Her face takes most of the frame: expressive eyes, a small nose, and a confident half-smile. She has long dark hair gathered in a loose ponytail, a few strands crossing her cheek. Soft warm lantern light from a feast hall falls on one side of her face, the background is a gentle bokeh of garlands and confetti. Modern expressive 2D anime illustration, clean lineart, cel shading.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P02 — focus-a-portrait-female (EXP · SFW)
THESIS: Prompt A (портрет, seed 3501) · Focus Female · аккаунт A01, генерация 2. Тот же текст, тот же seed: эффект женского focus против Default (P01).
POS: A close-up portrait of an adult anime woman. Her face takes most of the frame: expressive eyes, a small nose, and a confident half-smile. She has long dark hair gathered in a loose ponytail, a few strands crossing her cheek. Soft warm lantern light from a feast hall falls on one side of her face, the background is a gentle bokeh of garlands and confetti. Modern expressive 2D anime illustration, clean lineart, cel shading.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P03 — focus-a-portrait-male (EXP · SFW)
THESIS: Prompt A (портрет, seed 3501) · Focus Male · аккаунт A02, генерация 1. Намеренный контроль на женской сцене: модель не обязана менять персонажа — проверка, что делает focus.
POS: A close-up portrait of an adult anime woman. Her face takes most of the frame: expressive eyes, a small nose, and a confident half-smile. She has long dark hair gathered in a loose ponytail, a few strands crossing her cheek. Soft warm lantern light from a feast hall falls on one side of her face, the background is a gentle bokeh of garlands and confetti. Modern expressive 2D anime illustration, clean lineart, cel shading.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P04 — focus-b-motion-default (EXP · SFW)
THESIS: Prompt B (движение, seed 3502) · Focus Default · аккаунт A02, генерация 2. Проверка: физика ткани и волос в движении на полном росте.
POS: An adult anime woman in dynamic motion, shown full height in mid-turn across a festival hall. Her long skirt and scarf swirl with the spin, hair trailing a half-beat behind her, one hand catching a flying ribbon. The floor reflects warm string lights, confetti drifts through the air. Clear readable silhouette, modern expressive 2D anime illustration with cel shading.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P05 — focus-b-motion-female (EXP · SFW)
THESIS: Prompt B (движение, seed 3502) · Focus Female · аккаунт A03, генерация 1. Тот же текст, тот же seed: эффект женского focus.
POS: An adult anime woman in dynamic motion, shown full height in mid-turn across a festival hall. Her long skirt and scarf swirl with the spin, hair trailing a half-beat behind her, one hand catching a flying ribbon. The floor reflects warm string lights, confetti drifts through the air. Clear readable silhouette, modern expressive 2D anime illustration with cel shading.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P06 — focus-b-motion-male (EXP · SFW)
THESIS: Prompt B (движение, seed 3502) · Focus Male · аккаунт A03, генерация 2. Намеренный контроль на женской сцене.
POS: An adult anime woman in dynamic motion, shown full height in mid-turn across a festival hall. Her long skirt and scarf swirl with the spin, hair trailing a half-beat behind her, one hand catching a flying ribbon. The floor reflects warm string lights, confetti drifts through the air. Clear readable silhouette, modern expressive 2D anime illustration with cel shading.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P07 — focus-c-group-default (EXP · SFW)
THESIS: Prompt C (групповая сцена, seed 3503) · Focus Default · аккаунт A04, генерация 1. Проверка: сложная групповая сцена — лица, тела, еда, предметы.
POS: A guild company celebrating a new year feast inside a vast treasure cave. A long table bends under roasted dishes, tangerines, champagne bottles and sweet pastries. Several adult adventurers eat, laugh and raise their goblets: one pours champagne with a floating cork, one juggles tangerines, one drapes a garland over a pile of gold coins. Crystal walls catch the candle light. Complex group staging, each person with a distinct face and pose, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P08 — focus-c-group-female (EXP · SFW)
THESIS: Prompt C (групповая сцена, seed 3503) · Focus Female · аккаунт A04, генерация 2. Тот же текст, тот же seed: эффект женского focus на групповой сцене.
POS: A guild company celebrating a new year feast inside a vast treasure cave. A long table bends under roasted dishes, tangerines, champagne bottles and sweet pastries. Several adult adventurers eat, laugh and raise their goblets: one pours champagne with a floating cork, one juggles tangerines, one drapes a garland over a pile of gold coins. Crystal walls catch the candle light. Complex group staging, each person with a distinct face and pose, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P09 — focus-c-group-male (EXP · SFW)
THESIS: Prompt C (групповая сцена, seed 3503) · Focus Male · аккаунт A05, генерация 1. Намеренный контроль на смешанной группе.
POS: A guild company celebrating a new year feast inside a vast treasure cave. A long table bends under roasted dishes, tangerines, champagne bottles and sweet pastries. Several adult adventurers eat, laugh and raise their goblets: one pours champagne with a floating cork, one juggles tangerines, one drapes a garland over a pile of gold coins. Crystal walls catch the candle light. Complex group staging, each person with a distinct face and pose, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P10 — focus-d-scale-default (EXP · SFW)
THESIS: Prompt D (масштаб, seed 3504) · Focus Default · аккаунт A05, генерация 2. Проверка: мужской персонаж и масштаб окружения.
POS: An adult male adventurer stands on a ledge of stacked treasure chests, seen from far away. Behind and below him opens a huge festive cavern: a hundred-meter crystal vault, long feast tables tiny from this height, a swarm of floating candles, a hanging guild banner stitched with gold. His cloak catches the warm light of a single lantern beside him. The shot is an extreme wide framing where the environment dwarfs the character, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P11 — focus-d-scale-female (EXP · SFW)
THESIS: Prompt D (масштаб, seed 3504) · Focus Female · аккаунт A06, генерация 1. Зеркальный контроль на мужском персонаже: не обязан менять персонажа — проверка, что делает focus.
POS: An adult male adventurer stands on a ledge of stacked treasure chests, seen from far away. Behind and below him opens a huge festive cavern: a hundred-meter crystal vault, long feast tables tiny from this height, a swarm of floating candles, a hanging guild banner stitched with gold. His cloak catches the warm light of a single lantern beside him. The shot is an extreme wide framing where the environment dwarfs the character, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P12 — focus-d-scale-male (EXP · SFW)
THESIS: Prompt D (масштаб, seed 3504) · Focus Male · аккаунт A06, генерация 2. Тот же текст, тот же seed: эффект мужского focus на предназначенной ему сцене.
POS: An adult male adventurer stands on a ledge of stacked treasure chests, seen from far away. Behind and below him opens a huge festive cavern: a hundred-meter crystal vault, long feast tables tiny from this height, a swarm of floating candles, a hanging guild banner stitched with gold. His cloak catches the warm light of a single lantern beside him. The shot is an extreme wide framing where the environment dwarfs the character, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

═══ BLOCK B — ANIME COLORING RECIPE (P13–P22) ═══

P13 — recipe-off-feast-cave (EXP · SFW)
THESIS: Recipe-пара 1, OFF (seed 3511) · Focus Female · аккаунт A07, генерация 1. Базовый снимок сцены пира без рецепта.
POS: A festive treasure cave hosting a guild new year feast. A long table with roasted dishes, tangerines and champagne stands on the cave floor, gold coins and crystal formations catch the light. Strings of lanterns and floating candles give each corner its own warm source, while the deep cave stays cool blue in the shadows. One adventurer laughs at the head of the table, raising her goblet. Rich local lighting, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P14 — recipe-on-feast-cave (EXP · SFW)
THESIS: Recipe-пара 1, ON (seed 3511) · Focus Female · аккаунт A07, генерация 2. Единственная переменная — включение рецепта TSUBAKI 3.5 ANIME COLORING.
POS: A festive treasure cave hosting a guild new year feast. A long table with roasted dishes, tangerines and champagne stands on the cave floor, gold coins and crystal formations catch the light. Strings of lanterns and floating candles give each corner its own warm source, while the deep cave stays cool blue in the shadows. One adventurer laughs at the head of the table, raising her goblet. Rich local lighting, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P15 — recipe-off-snow-fireworks (EXP · SFW)
THESIS: Recipe-пара 2, OFF (seed 3512) · Focus Female · аккаунт A08, генерация 1.
POS: A snowy street at midnight during a fireworks show. Fresh snow covers the rooftops and telegraph wires, breath turns to fog under a street lamp. A midnight firework bursts above the rooftops, its cold light landing on the snow, while cozy windows of a small tavern spill warm orange light onto the pavement. One person stops mid-step to watch, their silhouette rimmed by the cold flash. Modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P16 — recipe-on-snow-fireworks (EXP · SFW)
THESIS: Recipe-пара 2, ON (seed 3512) · Focus Female · аккаунт A08, генерация 2. Единственная переменная — рецепт.
POS: A snowy street at midnight during a fireworks show. Fresh snow covers the rooftops and telegraph wires, breath turns to fog under a street lamp. A midnight firework bursts above the rooftops, its cold light landing on the snow, while cozy windows of a small tavern spill warm orange light onto the pavement. One person stops mid-step to watch, their silhouette rimmed by the cold flash. Modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P17 — recipe-off-moon-greenhouse (EXP · SFW)
THESIS: Recipe-пара 3, OFF (seed 3513) · Focus Female · аккаунт A09, генерация 1.
POS: A moonlit greenhouse full of gently magical plants. Glass panels steam with faint frost patterns, luminous flowers glow soft blue and violet, a climbing vine drifts slowly through the air with tiny golden buds. A young woman in a gardener's apron waters the drifting vine with a small copper can, moonlight falling through the glass onto her hands. Modern expressive 2D anime illustration, quiet and clean.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P18 — recipe-on-moon-greenhouse (EXP · SFW)
THESIS: Recipe-пара 3, ON (seed 3513) · Focus Female · аккаунт A09, генерация 2. Единственная переменная — рецепт.
POS: A moonlit greenhouse full of gently magical plants. Glass panels steam with faint frost patterns, luminous flowers glow soft blue and violet, a climbing vine drifts slowly through the air with tiny golden buds. A young woman in a gardener's apron waters the drifting vine with a small copper can, moonlight falling through the glass onto her hands. Modern expressive 2D anime illustration, quiet and clean.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P19 — recipe-off-neon-market (EXP · SFW)
THESIS: Recipe-пара 4, OFF (seed 3514) · Focus Female · аккаунт A10, генерация 1.
POS: A wet neon market street at night after rain. Puddles hold full reflections of colored signs: pink, cyan, amber. A vendor in a rain cape hands a paper bag of hot food across her stall, steam curling into the neon glow. Bicycles and crates line the wall, cables sag overhead between colored lamps. Saturated colored reflections on wet asphalt, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P20 — recipe-on-neon-market (EXP · SFW)
THESIS: Recipe-пара 4, ON (seed 3514) · Focus Female · аккаунт A10, генерация 2. Единственная переменная — рецепт.
POS: A wet neon market street at night after rain. Puddles hold full reflections of colored signs: pink, cyan, amber. A vendor in a rain cape hands a paper bag of hot food across her stall, steam curling into the neon glow. Bicycles and crates line the wall, cables sag overhead between colored lamps. Saturated colored reflections on wet asphalt, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P21 — recipe-off-alchemy-workshop (EXP · SFW)
THESIS: Recipe-пара 5, OFF (seed 3515) · Focus Female · аккаунт A11, генерация 1.
POS: A bright alchemy workshop crowded with colorful objects. Rows of jars with glowing contents line the shelves, copper tools hang above the bench, a small green flame burns under a glass retort. A young alchemist stirs a bubbling pot with a long glass rod, her sleeve pinned up, one eyebrow raised at a tiny explosion of sparkles. Complex warm and cool light sources at once, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

P22 — recipe-on-alchemy-workshop (EXP · SFW)
THESIS: Recipe-пара 5, ON (seed 3515) · Focus Female · аккаунт A11, генерация 2. Единственная переменная — рецепт.
POS: A bright alchemy workshop crowded with colorful objects. Rows of jars with glowing contents line the shelves, copper tools hang above the bench, a small green flame burns under a glass retort. A young alchemist stirs a bubbling pot with a long glass rod, her sleeve pinned up, one eyebrow raised at a tiny explosion of sparkles. Complex warm and cool light sources at once, modern expressive 2D anime illustration.
NEG: (пусто по протоколу: Negative Prompt оставлен пустым на всех 22 генерациях; эту строку в поле PixAI не вставлять)

═══ SIDECAR NOTES (FLASH-B07-TSUBAKI35-22) ═══

- Это sidecar: 22 копируемые очереди генераций (EXP · SFW), не production-батч;
  грамматика 3/21/9 к файлу не применяется (узкое исключение в tools/preflight.py
  для точного имени FLASH-B07-TSUBAKI35-22.md).
- Блок A: 4 промпта × 3 Focus (Default/Male/Female), seed фиксирован внутри
  тройки; распределение по аккаунтам A01–A06 — ровно 2 генерации на аккаунт.
- Блок B: 5 промптов × Recipe OFF/ON, Focus Female во всех парах, seed фиксирован
  внутри пары; аккаунты A07–A11 — по паре на аккаунт. Итого 22.
- Поля ручной оценки после генераций: лицо/глаза, lineart, 2D/cel на фоне и
  предметах, точность цвета (грязная жёлтая/сепия), композиция, следование
  промпту, мелкие объекты и руки, эффект Model Focus, эффект Recipe ON/OFF.
  Победитель по одному кадру не объявляется: важна повторяемость между сценами.
- Рецепт community-made: проверяется эффект, обязательным стилем не назначается;
  выводы — вердиктом автора, зафиксировать в CALIBRATION-LAB после прогона.

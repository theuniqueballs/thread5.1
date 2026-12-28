# FACELOCK-CONTROL — контрольная серия рендеров (ADDENDUM §6 + ADDENDUM 2 §2)

Протокол сравнения face-слоя. **До прогона этой серии новый Core НЕ считается
доказанно эффективным** — все профили/эффекты в `data/facelock.json` носят
статус `lineage`/`hypothesis`; `proven` ставит только вердикт автора по
результатам здесь.

## Условия (одинаковы для всех строк)

- модель: Tsubaki.2 Pro (PixAI); Prompt Helper выключен или в одной позиции
  для всей серии (смена PH = недействительный прогон, урок T5-06 PH-ON);
- персонаж, композиция, камера, свет, сцена — БЕЗ ИЗМЕНЕНИЙ внутри тройки
  вариантов одного персонажа; меняется только face-слой (выделен ниже);
- seed: автор фиксирует один seed на строку сравнения и вписывает его в
  журнал результатов (платформа PixAI/Yodayo — сид ставится в настройках
  генерации, в промпт не пишется);
- кадр верхний (upper body) — лицо читается, видовые признаки C2/C3 в кадре.

## Матрица A — face-слой (3 типа лица × 5 вариантов)

| Персонаж | Тип лица | Что проверяет |
|---|---|---|
| C1 | обычное человеческое лицо | удержание аниме-стилизации, отсутствие фотореализма/западной анатомии |
| C2 | человекоподобное лицо у вида (fox-kin) | профиль не превращает видовые уши/хвост в морду; видовые признаки целы |
| C3 | необычная анатомия (Jellyfish-kin) | bell-hood/tendrils выживают; face-слой не глушит вид |

Варианты (внутри персонажа — единственная переменная):

| Вариант | Состав |
|---|---|
| V0 | без FaceLock (контроль) |
| V1 | старое ядро: FACE-ран хвостом POS (анатомия T5-38) + NEG-тройка с photorealistic |
| V2 | новый Core: `stylized 2D anime face` в identity-зоне + NEG-пара `3d face, realistic facial structure` |
| V3 | новый Core + профиль soft (`tareme, small nose, small mouth`; NEG + `tsurime`) |
| V4 | новый Core + профиль sharp (`tsurime, narrowed eyes, sharp jawline`; NEG + `tareme`) |

Примечание: `anime coloring` (кандидат в Core) НЕ включён в серию — сначала
отвечает вопрос «работает ли размещение и гарды», затем добавки. Профили
elegant/mature/dreamy подключаются второй волной по итогам V3/V4.

## C1 — обычное человеческое лицо (фон-девушка, без OC-канона)

**База POS (без face-слоя, байт-в-байт для V0…V4):**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

### C1-V0 — без FaceLock (контроль)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry
```

### C1-V1 — старое ядро (T5-38 анатомия: FACE-ран хвостом + NEG-тройка с photorealistic)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed, stylized 2D anime face, green anime eyes calm, small nose, small mouth
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, photorealistic, 3d face, realistic facial structure
```

### C1-V2 — новый Core (identity-зона + NEG-пара NEG-2)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### C1-V3 — новый Core + профиль soft (Soft / Moe)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, tareme, small nose, small mouth, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure, tsurime
```

### C1-V4 — новый Core + профиль sharp (Sharp / Tsurime)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, tsurime, narrowed eyes, sharp jawline, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure, tareme
```

## C2 — человекоподобное лицо у вида (R03 fox-kin: видовые уши/хвост + clarifier «human face»)

**База POS (без face-слоя, байт-в-байт для V0…V4):**

```text
1girl, adult woman, solo, upper body three-quarter, large drooping fox ears, pink-soft inner ear fur, smoke-grey fox tail, warm ivory skin, long silver-white hair, amber eyes, soft feminine build, standing on night shrine steps, paper lantern light, moths circling the flame, ember-deep palette with charcoal shadow, anime style, detailed skin, highly detailed
```

### C2-V0 — без FaceLock (контроль)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, large drooping fox ears, pink-soft inner ear fur, smoke-grey fox tail, warm ivory skin, long silver-white hair, amber eyes, soft feminine build, standing on night shrine steps, paper lantern light, moths circling the flame, ember-deep palette with charcoal shadow, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout
```

### C2-V1 — старое ядро (T5-38 анатомия: FACE-ран хвостом + NEG-тройка с photorealistic)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, large drooping fox ears, pink-soft inner ear fur, smoke-grey fox tail, warm ivory skin, long silver-white hair, amber eyes, soft feminine build, standing on night shrine steps, paper lantern light, moths circling the flame, ember-deep palette with charcoal shadow, anime style, detailed skin, highly detailed, stylized 2D anime face, amber anime eyes calm, small nose, small mouth
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, photorealistic, 3d face, realistic facial structure
```

### C2-V2 — новый Core (identity-зона + NEG-пара NEG-2)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, large drooping fox ears, pink-soft inner ear fur, smoke-grey fox tail, warm ivory skin, long silver-white hair, amber eyes, soft feminine build, stylized 2D anime face, standing on night shrine steps, paper lantern light, moths circling the flame, ember-deep palette with charcoal shadow, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, 3d face, realistic facial structure
```

### C2-V3 — новый Core + профиль soft (Soft / Moe)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, large drooping fox ears, pink-soft inner ear fur, smoke-grey fox tail, warm ivory skin, long silver-white hair, amber eyes, soft feminine build, stylized 2D anime face, tareme, small nose, small mouth, standing on night shrine steps, paper lantern light, moths circling the flame, ember-deep palette with charcoal shadow, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, 3d face, realistic facial structure, tsurime
```

### C2-V4 — новый Core + профиль sharp (Sharp / Tsurime)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, large drooping fox ears, pink-soft inner ear fur, smoke-grey fox tail, warm ivory skin, long silver-white hair, amber eyes, soft feminine build, stylized 2D anime face, tsurime, narrowed eyes, sharp jawline, standing on night shrine steps, paper lantern light, moths circling the flame, ember-deep palette with charcoal shadow, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, 3d face, realistic facial structure, tareme
```

## C3 — необычная анатомия (R17 Jellyfish-kin: bell-hood/tendrils — видовые признаки обязаны выжить)

**База POS (без face-слоя, байт-в-байт для V0…V4):**

```text
1girl, adult woman, solo, upper body three-quarter, translucent bell-hood at the crown, tendril strands at the nape, glass-clear skin edges over a milk core, long violet tendril hair, deep-blue eyes, pale luminous skin, soft feminine build, standing in a dark aquarium hall, tank light passing through her hood, caustic light patterns on her skin, cool cyan palette, anime style, detailed skin, highly detailed
```

### C3-V0 — без FaceLock (контроль)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, translucent bell-hood at the crown, tendril strands at the nape, glass-clear skin edges over a milk core, long violet tendril hair, deep-blue eyes, pale luminous skin, soft feminine build, standing in a dark aquarium hall, tank light passing through her hood, caustic light patterns on her skin, cool cyan palette, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout
```

### C3-V1 — старое ядро (T5-38 анатомия: FACE-ран хвостом + NEG-тройка с photorealistic)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, translucent bell-hood at the crown, tendril strands at the nape, glass-clear skin edges over a milk core, long violet tendril hair, deep-blue eyes, pale luminous skin, soft feminine build, standing in a dark aquarium hall, tank light passing through her hood, caustic light patterns on her skin, cool cyan palette, anime style, detailed skin, highly detailed, stylized 2D anime face, deep-blue anime eyes calm, small nose, small mouth
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, photorealistic, 3d face, realistic facial structure
```

### C3-V2 — новый Core (identity-зона + NEG-пара NEG-2)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, translucent bell-hood at the crown, tendril strands at the nape, glass-clear skin edges over a milk core, long violet tendril hair, deep-blue eyes, pale luminous skin, soft feminine build, stylized 2D anime face, standing in a dark aquarium hall, tank light passing through her hood, caustic light patterns on her skin, cool cyan palette, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, 3d face, realistic facial structure
```

### C3-V3 — новый Core + профиль soft (Soft / Moe)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, translucent bell-hood at the crown, tendril strands at the nape, glass-clear skin edges over a milk core, long violet tendril hair, deep-blue eyes, pale luminous skin, soft feminine build, stylized 2D anime face, tareme, small nose, small mouth, standing in a dark aquarium hall, tank light passing through her hood, caustic light patterns on her skin, cool cyan palette, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, 3d face, realistic facial structure, tsurime
```

### C3-V4 — новый Core + профиль sharp (Sharp / Tsurime)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, translucent bell-hood at the crown, tendril strands at the nape, glass-clear skin edges over a milk core, long violet tendril hair, deep-blue eyes, pale luminous skin, soft feminine build, stylized 2D anime face, tsurime, narrowed eyes, sharp jawline, standing in a dark aquarium hall, tank light passing through her hood, caustic light patterns on her skin, cool cyan palette, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, animal muzzle, furry face, animal snout, 3d face, realistic facial structure, tareme
```

## Матрица B — годовой тег (ADDENDUM 2 §2, на базе C1-V2)

Тот же персонаж/seed/композиция; меняется только годовой/временной маркер
в хвосте POS. Не путать Danbooru-семантику года (год на изображении/отсылка)
с модельным дескриптором эстетики — здесь проверяется именно дескриптор.

### Y0 — без годового тега (контроль)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### Y1 — year 2025

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed, year 2025
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### Y2 — year 2026

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed, year 2026
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### Y3 — recent

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed, recent
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### Y4 — newest

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed, newest
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

Критерий Y: современность лица не откатывается к старой аниме-манере.
Ухудшает — годовой тег в базовый POS НЕ включается; помогает — только
конкретное значение и только после подтверждения этой серией.

## Матрица C — структурная вариативность лица (задача автора 2026-12-28, FLASH-B04 PART 1)

Вопрос серии: дают ли новые акценты структуры лица (форма лица, щёки, брови,
нос, губы, челюсть, подбородок — facelock.json v1.1.0) **действительно
различающиеся лица** при одинаковых условиях — и не схлопывается ли
разнообразие в сборке. Условия те же: база C1-V2 (кафе-девушка), меняется
только face-слой в identity-зоне; seed/свет/композиция фиксированы на строку.
Контраст-пары противоположностей (round↔slender, full↔hollow cheeks,
thick↔thin brows) в один слот не собираются — это несовместимые пары реестра.

### D0 — контроль: FACE:core (только стилизация, ноль структурных юнитов)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### D1 — округлое лицо: FACE:core+round-face+full-cheeks

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, round face, full cheeks, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### D2 — вытянутое лицо: FACE:core+slender-face+hollow-cheeks

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, slender face, hollow cheeks, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### D3 — тяжёлые брови и определённый нос: FACE:core+thick-eyebrows+defined-nose

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, thick eyebrows, defined nose, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### D4 — тонкие брови и полные губы: FACE:core+thin-eyebrows+full-lips

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, thin eyebrows, full lips, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### D5 — мягкая нижняя треть: FACE:core+soft-jawline+soft-chin

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, soft jawline, soft chin, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure
```

### D6 — профильный контраст: FACE:sharp (tsurime + острая нижняя треть)

**POS:**

```text
1girl, adult woman, solo, upper body three-quarter, long wavy chestnut hair, green eyes, champagne-cream skin, soft feminine build, stylized 2D anime face, tsurime, narrowed eyes, sharp jawline, sitting at a café table, holding a cup of cocoa with both hands, steam rising, warm afternoon light through the window glass, cozy café interior, bokeh city background, anime style, detailed skin, highly detailed
```

**NEG:**

```text
child, loli, underage, exposed nipples, nude, explicit, censored, mosaic, text, watermark, low quality, blurry, 3d face, realistic facial structure, tareme
```

Критерий C: лица D1–D6 попарно визуально различимы между собой и от D0
(минимум по одному структурному измерению на пару); сборка не перетирает
юниты (preflight-доставка зелёная до рендера); Species/OC-границы целы.
Не различимые пары — акценты отзываются вердиктом автора (статусы не
повышаются без этой серии). До прогона — все статусы hypothesis.

## Оценка (вердикт автора — единственный источник истины)

Критерии из ADDENDUM §6:

1. Насколько лицо действительно выглядит анимешным;
2. соответствие выбранному профилю (V3 — мягкая геометрия, V4 — острая);
3. нет фотореалистичной/западно-реалистичной геометрии;
4. нет деформаций лица;
5. лица не становятся одинаковыми (анти-клон: V3/V4 обязаны различаться);
6. FaceLock не ломает Species (C2/C3: уши/хвост/hood целы) и канон OC.

| Строка | seed | 1 анимешность | 2 профиль | 3 не-фотореал | 4 без деформаций | 5 не-клон | 6 Species/OC целы | заметка | вердикт |
|---|---|---|---|---|---|---|---|---|---|
| C1-V0 | | | | | | | | | |
| C1-V1 | | | | | | | | | |
| C1-V2 | | | | | | | | | |
| C1-V3 | | | | | | | | | |
| C1-V4 | | | | | | | | | |
| C2-V0 | | | | | | | | | |
| C2-V1 | | | | | | | | | |
| C2-V2 | | | | | | | | | |
| C2-V3 | | | | | | | | | |
| C2-V4 | | | | | | | | | |
| C3-V0 | | | | | | | | | |
| C3-V1 | | | | | | | | | |
| C3-V2 | | | | | | | | | |
| C3-V3 | | | | | | | | | |
| C3-V4 | | | | | | | | | |
| C1-V2+Y0 | | современность | | | | | | | |
| C1-V2+Y1 | | современность | | | | | | | |
| C1-V2+Y2 | | современность | | | | | | | |
| C1-V2+Y3 | | современность | | | | | | | |
| C1-V2+Y4 | | современность | | | | | | | |

## Журнал результатов (заполняется по факту рендеров)

- дата прогона: —
- модель/PH-позиция: —
- выводы (каждый помечается **подтверждено** или **экспериментально**): —
- судьба `anime coloring` (кандидат Core): —
- судьба профилей elegant/mature/dreamy (вторая волна): —
- годовой тег: включать/не включать, какое значение: —
- после вердикта: статусы в data/facelock.json обновляются (hypothesis →
  proven / отзыв юнита), факт фиксируется в FLASH-STATE/вердикте прилавка.


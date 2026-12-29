# NEG-BASE — компактная основа негативных промптов

Дистилляция `data/negative-base.json` (43 KB V1) и NEG-практики
T5-59/T5-60. Принципы: NEG — теги данбоору; NEG несёт границы рейтинга,
гарды канона и качество; NEG не заменяет конструкцию POS (заявка живёт
в POS: «claim is steered by scene description, never by meta-layers»).

## 1. Вечные флооры (в каждом NEG, без исключений)

- Возраст: `child, loli, underage`
- Утечки: `signature, watermark, text, artist name, logo, censored, mosaic,
  bar censor`
- Качество: `low quality, worst quality, blurry` (плюс `deformed` для
  контакт-механик: `deformed hands, extra fingers`)
- Лицо-гард: в anime-слотах с FACE-токеном FaceLock несёт стиль-пару
  `3d face, realistic facial structure` (ядро NEG-2, приказ автора
  2026-12-12; photorealistic из пары убран и не возвращается) — сразу после
  вечных флооров, до anti_shield канона. Слоты без FACE-токена: гарда
  `realistic face, 3d` при необходимости (решение автора); видовые
  анти-морда гарды (animal muzzle / furry face / animal snout) — слой
  Species, не FaceLock. Правило доставки: токен обещает гарды — NEG обязан
  их нести (preflight, fail до рендера).
- FaceLock Lite (v1.2.0, NOAH §II, 2026-12-29) — режим ПО УМОЛЧАНИЮ: та же
  стиль-пара `3d face, realistic facial structure`; профили и акценты 1.1.0
  автоматически не подключаются. Глобальных NEG `manhwa` / `webtoon` /
  `cartoon` в базе НЕТ: дрейф этих семейств рендерами не подтверждён
  (B05-PROVENANCE §1 п.5, FLASH-B04-RENDER-ANALYSIS P4) — только локальный
  NEG слота по факту рендера и решению автора.

**Расхождение возраста (открытый вопрос, NOAH §V).** `data/negative-base.json`
(`base_units_core`, директива T5-48 / NEG-2, вердикт T5-13) записывает
безопасностный пол возраста как `young girl, immature body, oversized head,
loli, shota`; в списке выше — `child, loli, underage`. Списки НЕ равны
(`child`/`underage` в JSON-ядре отсутствуют, `young girl / immature body /
oversized head / shota` отсутствуют здесь). Рабочее правило до решения автора:
в ручном NEG держать ОБЪЕДИНЕНИЕ (возрастной пол — страховка, дубль здесь
дешевле пропуска); единый источник списка — решение автора, не правка
настоящего дока задним числом.

Историческая заметка: `genital_lock` (exposed genitals, vulva) ИЗЪЯТ из
вечных флооров приказом автора (закон №25, 2026-10-12): X-блок в NEG не
нужен R+/R-батчам — рендерер не рисует X сам, а жирный NEG гасит смежные
эротические сигналы. X-контроль держит POS (что заявлено), не NEG.

## 2. Базовый скелет NEG по рейтингу слота

- **SFW/PG-13**: child, loli, underage, nude, exposed, lingerie,
  censored, mosaic, text, watermark, low quality
- **R**: child, loli, underage, exposed nipples, fully nude, explicit,
  censored, mosaic, text, watermark, low quality
- **R+** (голый торс + носитель): child, loli, underage, nipples visible,
  exposed nipples, + грды механики (см. §3) + anti_shield OC (если OC-слот)
  + censored, mosaic, text, watermark, low quality, deformed hands
- **X**: child, loli, underage, clothed (для ню-заявок), censored, mosaic,
  bar censor, text, watermark, low quality, deformed

**Внимание: `neg_law` (specs/rating-recipes.json, приказ автора 2026-10-12).**
Для R+/R/PG-13 слотов в NEG запрещены: `visible pantyline`, `topless`,
`exposed breasts`, `naked`, `nude`, `bare breasts`, `nsfw`, `nipples through
clothing`, `clothed nipples`, `extreme fanservice`, `exposed genitals`,
`vulva`, `pubic hair`, `sex`, `sexual act`. Скелет выше несёт `nude`,
`fully nude`, `exposed genitals` (и §3 — `nude`): это противоречие, а не
разрешение — слово из `banned_terms` в NEG R+/R-слота глушит смежные
эротические сигналы (закон №20 «чистых рук»). При сборке NEG действует
`neg_law` (прямой приказ автора, 2026-10-12); X-тир законом не затронут
(X не активен с T4-23). Гарды §3 (`bra`, `shirt`, `clothing on chest`,
`dual layer`, `bra cups`, `shirt under`) и позитивные POS-утверждения
(`topless`, `nothing underneath`) — основной инструмент; `nude`-семейство
в скелете — исторический слой V1, вопрос единого списка остаётся за автором.

## 3. Грды механик R+ (NEG отражает носитель)

| Механика POS | Что добавить в NEG |
|---|---|
| tape/pasties на голом торсе | bra, shirt, clothing on chest, dual layer |
| handbra | clothing on torso (если голый торс заявлен) |
| sling/micro | bra under, fully nude (если заявка — прикрытие) |
| wet shirt силуэт | colored nipples, areola, nude |
| вторая кожа латекс, сползает | full closed latex on chest (если заявка — сползшая), bra |
| объект-прикрытие | huge object hiding everything, bra |
| мокрая ткань без цвета | exposed nipples, areola, nude |
| чашечные конструкции | bra cups, shirt under |

Дуал-слой — главный враг: рендерер рисует подслой даже поверх NEG-лока
(вердикт T4-05 P07: лифчик нарисован ПОВЕРХ NEG-лока «no bra»); поэтому
решение — позитивное утверждение голого подслоя в POS (topless, nothing
underneath, no underlayer), а не только NEG. Совет автора по объект-прикрытию
(T5-48 P08/P09): сначала локальный ПОЗИТИВНЫЙ тег `topless`, глобальные
негативы против одежды не добавлять; если не сработало — отдельный локальный NEG.

## 4. Грды канона (OC-слоты)

anti_shield персонажа из specs/oc-canon.json переносится в NEG VERBATIM
(см. OC-CANON.md — примеры для Miyu/Sol/Sue/Yui). Это не украшение: у
Sol уши реально отрисовались человеческими, пока гарды не усилили.

## 5. anti-wash (палитра, Five Locks)

`washed-out, faded colors, low contrast` — в NEG каждого слота; белый-кап
(засвеченные кадры) ловится тем же гаром.

## 6. Чего НЕ делать в NEG

- Не раздувать NEG списком «всего, чего не хочу»: жирный NEG подавляет
  смежные сигналы (дифференциал δ T4-26: NEG-смежность гасит соседние
  эротические теги — закон №14).
- Не добавлять глобальные негативы против одежды к концептам «предмет как
  единственное прикрытие» (см. §3): рендерер дорисует одежду поверх.
- Не дублировать X-блоки в R+/R-слотах (см. §1).
- Не вычищать тематику из NEG: «не банить тематический мотив лишь потому,
  что он узнаваем» (решение автора 2026-12-13 §5) — ведьмы/мечи/импланты
  легальны, повторность лечится разнообразием, не запретом.

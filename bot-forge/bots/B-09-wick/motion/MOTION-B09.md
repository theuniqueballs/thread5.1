# MOTION-B09 - анимация B-09 · hover-луп + переходы двухкадровки · v1

> **Собран полным паком с рождения, под ЗАКОН БОБОВ** (вердикт автора
> 2026-11-04: ~2000 бобов ушли на один луп из-за перегруженного промпта
> на B-04). Один пресет = ОДНО движение (плюс максимум одно сопутствующее:
> дыхание). Камера стоит мёртво - push-in живёт в банке, по вердикту
> автора. Меньше движений = дешевле прогон = меньше плывуна. Для Wick
> движения «гнездовые»: пламя, усики, крылья, дыхание - никакой сложной
> хореографии.
>
> **Корневой закон B-07:** ни один пресет не описывает язык - только
> физику. Пропов в промптах нет.
>
> **Переходы двухкадровки (практика B-05…B-08):** переход имеет СВОЙ
> промпт - он связывает картинки воедино: SO-24 (А) → ST-01 «Свеча» (Б)
> или → ST-02 «Тень» (Б2). Кадры Б - Image Editor-дельты поверх рендера
> SO-24 (IE-B09). В img2video уходят ОБЕ картинки (старт + финиш): А+Б -
> промпт «Свеча», А+Б2 - промпт «Тень». Нейронка достраивает промежуток
> сама. Луповые пресеты ниже - заставка из ОДНОГО кадра, сюжет перехода
> они не описывают.
>
> Как работает: готовый рендер + промпт отсюда уходят вместе в
> img2video-нейронку. На выходе - короткий почти-луп: на заставке при
> наведении мышки она слегка двигается. База и анти-морф-хвост вшиты
> в каждый пресет - скопировал → вставил → запустил. Кадр SO-24 остаётся
> статичным стоп-краном: луп делается ИЗ рендера, а не вместо него.
>
> **Пламя, усики и крылья в видео:** фирменная физика B-09. Пламя - самый
> дешёвый и безопасный пресет (огонь в видео-нейронках живёт охотно);
> усики и крылья - рискованные (плывут как жидкости, урок хвостов B-08):
> пресеты помечены, поплыло - откат на «Дыхание» или «Пламя».

## BASE
```
3d model, no 2d
```

## TAIL
```
seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## NEG
```
morphing, warping, melting, face distortion, extra fingers, deformed hands, extra limbs, body rotation, walking, scene change, background change, zoom out, fast movement, jumping, text, watermark, logo, glitch
```

## PRESET · Свеча (переход двухкадровки, пара А+Б)
> Сюжет перехода: застуканный ритуал → она поднимает свечу к зрителю →
> фиалковое пламя гнётся к её лицу → усики вперёд (кадр Б). Один сюжет,
> три коротких медленных шага - исключение из закона однодвижности:
> переход не луп, сюжет и есть движение. Без «seamless loop» - переход
> не зациклен (нужен луп - добавь его из TAIL).
```
3d model, no 2d, subtle animation, she raises the candle toward the viewer, the pale violet flame bends toward her face, her antennae tip forward, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Тень (переход двухкадровки, пара А+Б2)
> Сюжет перехода: уют гостиной → все пламени кадра кланяются ей разом →
> усики падают плоско, улыбка не меняется (кадр Б2). Один сюжет, два
> шага. Без «seamless loop».
```
3d model, no 2d, subtle animation, every candle flame bends toward her at once, her antennae fold flat, her smile stays, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Дыхание (луп заставки, дефолт)
> Самый дешёвый и самый безопасный: грудь дышит, всё остальное стоит.
```
3d model, no 2d, subtle idle animation, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Пламя (сигнатура, дешёвый)
> Одно движение: бледно-фиалковое пламя её свечи колышется - единственная
> холодная точка кадра дышит. Самый безопасный сигнатурный пресет:
> огонь не морфится, лицо не трогаем.
```
3d model, no 2d, subtle idle animation, the pale violet flame of her candle sways gently, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Усики (сигнатура, риск)
> Одно движение: кончики перьевых усиков подрагивают - служба ловит
> хозяина раньше лица. Рискованно: усики плывут; поплыло - откат на
> «Пламя». Рот и глаза НЕ двигаются.
```
3d model, no 2d, subtle idle animation, the tips of her feathered antennae twitch slightly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Блинк (тише всех)
> Одно движение: один медленный блинк - единственное движение лица.
> Самый безопасный пресет для крупных планов.
```
3d model, no 2d, subtle idle animation, she blinks once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + выбранные движения +
> хвост). Закон бобов: выбирай 1-2 движения, камера по умолчанию мёртвая
> (push-in - только по вердикту автора).
- chest rises and falls with calm breathing | грудь дышит спокойно - сопутствующее по умолчанию
- chest rises and falls a little faster, like she just noticed you | дыхание чаще - «заметила хозяина» (риск)
- the pale violet flame of her candle sways gently | фиалковое пламя колышется - сигнатура, дешёвый
- the flame bends toward her face and holds | пламя гнётся к её лицу и замирает - «сцена её» (риск)
- every candle flame bends toward her at once | все огни кланяются ей разом - жуть одним движением (риск)
- the tips of her feathered antennae twitch slightly | кончики усиков подрагивают - «служба ловит раньше лица» (риск)
- her antennae fold flat and hold | усики падают плоско и остаются - «ревность включилась» (риск)
- her antennae tip forward toward the viewer | усики наклоняются к зрителю - «приветствие гнезда» (риск)
- the edges of her folded wings shiver once | края сложенных крыльев вздрагивают раз - «сдержалась» (риск)
- her wings wrap a little tighter around her shoulders | крылья укутывают плечи туже - «не отпущу» (риск)
- her keys cord sways once and stills | шнур ключей качнулся раз и замер - «вернулась домой» (риск)
- she taps the chalk stick once against her palm | мел стучит по ладони раз - «подумала» (риск: руки)
- she blinks once, slowly | один медленный блинк - самое безопасное движение лица
- a moth lands on her shoulder and stays | мотылёк садится на плечо и остаётся - «древнюю узнают» (риск)
- very slow gentle camera push-in | очень медленный мягкий наезд камеры - только по вердикту автора
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)

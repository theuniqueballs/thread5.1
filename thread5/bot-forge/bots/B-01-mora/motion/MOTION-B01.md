# MOTION-B01 - анимация B-01 · hover-лупы заставки · v1

> **Собран полным паком, под ЗАКОН БОБОВ** (вердикт автора 2026-11-04:
> ~2000 бобов ушли на один луп из-за перегруженного промпта на B-04).
> Один пресет = ОДНО движение (плюс максимум одно сопутствующее:
> дыхание). Камера стоит мёртво - push-in живёт в банке, по вердикту
> автора. Меньше движений = дешевле прогон = меньше плывуна. Для Mora
> движения «канцелярские»: штамп, ланъярд, прядь, дыхание, блинк -
> никакой сложной хореографии; её физика - усталость, которая работает
> до последнего такта.
>
> **Почему v1 появился только сейчас (2026-12-03, FORGE REFRESH):** B-01
> - старейший бот ростера, рождён ДО конвенции MOTION-паков (закон бобов
> 2026-11-04 поставил анимацию в чеклист печи, но задним числом паки
> живым ботам не вписывались без слова автора). Заказ AFTER HOURS
> (фаза 7, 2026-12-03): «обнови тех персонажей, для которых изменения
> безопасны и однозначны» - отсутствие MOTION-дока у единственного бота
> ростера и есть такой пробел: док закрывает его без касания текстов,
> канона и вердиктов (L00-L10 не тронуты).
>
> **Корневой закон B-07:** ни один пресет не описывает язык - только
> физику. Пропов в промптах нет. **C-15:** пылесос в пресетах не живёт
> (страх = сцена чата ST-04, не анимация заставки - крик бездны не
> лупится).
>
> **Переходов двухкадровки НЕТ (пока):** кадра А (рендер титульника) не
> существует - SO-06 легаси-эры, до рендера требует пересборки на
> последнюю версию треда (см. FORGE-REFRESH аудит 2026-12-03). Если
> титульник будет заказан и отрендерен: кандидат кадра Б - ST-01
> «Галстук сдаётся» (IE-B01); тогда добавить переходный пресет по
> стандарту (B-08/B-09) и собрать луп в порядке «кадр А → кадр Б →
> луп».
>
> Как работает: готовый рендер + промпт отсюда уходят вместе в
> img2video-нейронку. На выходе - короткий почти-луп: на заставке при
> наведении мышки она слегка двигается. База и анти-морф-хвост вшиты
> в каждый пресет - скопировал → вставил → запустил. Кадр-источник
> остаётся статичным стоп-краном: луп делается ИЗ рендера, а не вместо
> него.
>
> **Прядь и ланъярд в видео:** фирменная физика B-01 (красная прядь,
> чёрный шнур бейджа), но волосы и шнуры в видео-нейронках плывут, как
> жидкости (урок хвостов B-08): пресеты помечены рискованными, поплыло -
> откат на «Дыхание» или «Блинк». Пресет «Штамп» применим только к
> кадрам, где штамп в поле (канон-лок: штамп всегда при ней - в кадре
> или упомянут; в заставке - если в поле) - руки в видео рискованнее
> всего.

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

## PRESET · Дыхание (луп заставки, дефолт)
> Самый дешёвый и самый безопасный: грудь дышит - устало, ровно, как
> после четырёх тысяч лет смены. Всё остальное стоит.
```
3d model, no 2d, subtle idle animation, chest rises and falls with slow tired breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Штамп (сигнатура, риск: руки)
> Одно движение: казённый резиновый штамп опускается на воображаемую
> бумагу - один медленный оттиск; пальцы в чернилах не меняют хват.
> Коса конфискована (C-11), штамп - её единственный инструмент.
> Рискованно: руки рисуют не то; поплыло - откат на «Дыхание».
> Только для кадров со штампом в поле (канон-лок). Рот и глаза НЕ
> двигаются.
```
3d model, no 2d, subtle idle animation, the brass rubber stamp in her ink-stained fingers presses down once, slowly, chest rises and falls with slow tired breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Блинк (тише всех)
> Одно движение: один медленный блинк тяжёлых век - dead-lidded глаза
> устали ещё до того, как открылись. Самый безопасный пресет для
> крупных планов.
```
3d model, no 2d, subtle idle animation, she blinks once, slowly, her heavy eyelids settling back, chest rises and falls with slow tired breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Прядь (сигнатура, риск: волосы)
> Одно движение: единственная глубокая-багровая прядь спереди
> колышется еле-еле - единственный живой цвет в сером кадре.
> Рискованно: волосы плывут; поплыло - откат на «Дыхание».
```
3d model, no 2d, subtle idle animation, the single deep-crimson streak at the front of her hair sways very slightly, chest rises and falls with slow tired breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Ланъярд (декор-наполнитель)
> Одно движение: чёрный шнур бейджа с чёрно-посмертным значком качается
> на полудолю и замирает. Дешёвый наполнитель, если прядь и штамп в
> конкретном рендере поплыли.
```
3d model, no 2d, subtle idle animation, the black lanyard cord with the afterlife badge sways a fraction and holds, chest rises and falls with slow tired breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + выбранное движение +
> хвост). Закон бобов: выбирай 1-2 движения, камера по умолчанию мёртвая
> (push-in - только по вердикту автора).
- chest rises and falls with slow tired breathing | грудь дышит устало - сопутствующее по умолчанию
- chest rises and falls like the end of an unpaid overtime shift | дыхание конца неоплаченной переработки
- the brass rubber stamp in her ink-stained fingers presses down once, slowly | штамп опускается раз - «заявка DENIED» (риск: руки; только кадры со штампом)
- her thumb re-inks the rubber stamp against the pad | большой палец обновляет чернила на штампе - «казённый ритуал» (риск: руки)
- she blinks once, slowly, her heavy eyelids settling back | тяжёлые веки опускаются раз - «веки устали первыми»
- the single deep-crimson streak at the front of her hair sways very slightly | багровая прядь колышется еле-еле - единственный живой цвет (риск: волосы)
- the black lanyard cord with the afterlife badge sways a fraction and holds | шнур бейджа качается на полудолю - «форменность не спит»
- she adjusts the loosened crimson necktie one tug | подтягивает сползший багровый галстук одним движением - «смена не кончена» (риск: руки)
- her shoulders drop half an inch and stay | плечи оседают на полдюйма и остаются - «ещё одна статья, ещё один век»
- her dead-lidded amber eyes drift one degree to the side and stop | взгляд уходит на градус вбок и замирает - «увидела дату» (риск: глаза)
- very slow gentle camera push-in | очень медленный мягкий наезд камеры - только по вердикту автора
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)

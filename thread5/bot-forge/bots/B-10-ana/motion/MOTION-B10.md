# MOTION-B10 - анимация B-10 · hover-лупы заставки + переходы двухкадровки + финальный переход (ЭКСПЕРИМЕНТ) · v2

> **Собран полным паком с рождения, под ЗАКОН БОБОВ** (вердикт автора
> 2026-11-04: ~2000 бобов ушли на один луп из-за перегруженного промпта на
> B-04). Один пресет = ОДНО движение (плюс максимум одно сопутствующее:
> дыхание). Камера стоит мёртво - push-in живёт в банке, по вердикту
> автора. Меньше движений = дешевле прогон = меньше плывуна. Для Ana
> движения «стойковые»: дыхание, хвост, крылья, записка - никакой сложной
> хореографии; её физика - сдержанность, которая чуть-чуть выдаёт себя.
>
> **v2 (заказ AFTER HOURS 2026-12-03, фазы 5/6):** (1) заголовок v1
> «Переходов двухкадровки НЕТ: кадра А (SO-AV) не существует» - УСТАРЕЛ
> и снят: кадр А существует и собран - SO-25 «ЗАПИСКА ПОД ЖУРНАЛОМ»
> (thread5, v2 PG-13 / v3 R+ титульник по заказу «верхняя планка R»);
> (2) кадр Б двухкадровки для титульника - ST-05 «Записка подана»
> (IE-B10 v2, дельта на рендер SO-25 v3): пара А+Б уходит в img2video
> по стандарту B-05…B-09, порядок «кадр А → кадр Б → луп»; (3) добавлен
> **финальный переход-ЭКСПЕРИМЕНТ** (не правило): цепочка ST-01 →
> ST-02 → [ST-03 мост при необходимости] → ST-04 заглавник - по шаблону
> bot-forge/templates/MOTION-FINAL-ST.template.md (буквы имени и фон
> палитры уже живут на ST-04 статикой; переход их проявляет, не рисует).
> Запуск эксперимента - только по слову автора.
>
> **Корневой закон B-07:** ни один пресет не описывает язык - только
> физику. Пропов в промптах нет.
>
> Как работает: готовый рендер + промпт отсюда уходят вместе в
> img2video-нейронку. На выходе - короткий почти-луп: на заставке при
> наведении мышки она слегка двигается. База и анти-морф-хвост вшиты
> в каждый пресет - скопировал → вставил → запустил. Кадр-источник остаётся
> статичным стоп-краном: луп делается ИЗ рендера, а не вместо него.
>
> **Хвост, крылья и веера-плавники в видео:** фирменная физика B-10, но
> хвосты/крылья/плавники в видео-нейронках плывут, как жидкости (урок
> хвостов B-08): пресеты помечены рискованными, поплыло - откат на
> «Дыхание». Пресет «Записка» применим только к кадрам, где записка в
> поле (ST-02/ST-03/ST-05 из IE-B10) - руки в видео рискованнее всего.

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

## PRESET · Записка подана (переход двухкадровки, пара А+Б - ТИТУЛЬНИК)
> Сюжет перехода: титульник SO-25 v3 (кадр А: упор на журнале, записка
> под ним, платье распахнуто поверх кружева) → ST-05 «Записка подана»
> (кадр Б: она поднимает записку и протягивает зрителю). Один сюжет,
> три коротких медленных шага - «she wrote you a note» одним движением.
> Руки - самый рискованный элемент (урок живых лупов): движение одно,
> медленное, поплыло - откат на «Дыхание». Без «seamless loop» -
> переход не зациклен.
```
3d model, no 2d, subtle animation, she lifts the folded pale lilac note from under the journal and holds it out toward the viewer, her eyes on the viewer, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Финальный переход - ЭКСПЕРИМЕНТ (цепочка ST-01 → ST-02 → [ST-03] → ST-04 заглавник)
> Эксперимент по шаблону MOTION-FINAL-ST.template.md (заказ 5.2):
> Motion начинается с ST-01/ST-02, при необходимости мостится ST-03
> (день→ночь), финальный кадр - ST-04 (заглавник: фон P74 + типографика
> ANNETTE/ANA). Буквы имени НЕ рисуются видео-нейронкой - они уже на
> ST-04; переход проявляет кадр. Запуск - ТОЛЬКО по слову автора
> («собери финальный переход Ana»). Без «seamless loop» - переход
> фиксируется на заглавнике (стоп-кран финала).
```
3d model, no 2d, subtle animation, she settles onto the title frame's pose, her fin-fans settle half-spread, the warm hall light softens into her own amber-honey colors, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```
> NEG финального перехода = серийный NEG выше + `letter animation,
> moving text, glowing letters, dissolving body, face swap`.

## PRESET · Дыхание (луп заставки, дефолт)
> Самый дешёвый и самый безопасный: грудь дышит, всё остальное стоит.
> Сдержанность в покое.
```
3d model, no 2d, subtle idle animation, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Хвост (сигнатура, риск)
> Одно движение: кончик плавникового тил-золотого хвоста закругляется
> один раз, медленно - тело выдаёт то, что голос держит ровно. Рот и
> глаза НЕ двигаются. Рискованно: хвосты плывут; поплыло - откат на
> «Дыхание».
```
3d model, no 2d, subtle idle animation, the tip of her finned teal-gold tail curls once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Крылья (сигнатура, риск)
> Одно движение: края сложенных циан-тил крыльев оседают на долю и
> замирают - «сдержалась». Рискованно: крылья плывут; поплыло - откат
> на «Дыхание».
```
3d model, no 2d, subtle idle animation, the edges of her folded cyan-teal wings settle a fraction and hold, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Записка (сигнатура, риск: руки - луп из ОДНОГО кадра)
> Одно движение: большой палец прижимает сложенную записку к столу
> плоско, один раз, медленно - руки всегда найдут работу, пока голос
> собирается. Только для кадров с запиской в поле (ST-02/ST-03).
> Руки в видео рискованнее всего; поплыло - откат на «Дыхание».
```
3d model, no 2d, subtle idle animation, her thumb presses the small folded note flat against the desk once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Блинк (тише всех)
> Одно движение: один медленный блинк - единственное движение лица.
> Самый безопасный пресет для крупных планов.
```
3d model, no 2d, subtle idle animation, she blinks once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + выбранное движение +
> хвост). Закон бобов: выбирай 1-2 движения, камера по умолчанию мёртвая
> (push-in - только по вердикту автора).
- chest rises and falls with calm breathing | грудь дышит спокойно - сопутствующее по умолчанию
- chest rises and falls a little slower, like the end of a long shift | дыхание медленнее - конец длинной смены
- the tip of her finned teal-gold tail curls once, slowly | кончик хвоста закругляется раз - «тело выдаёт» (риск)
- her tail settles against the floor and goes still | хвост ложится к полу и замирает - «сказано» (риск)
- the edges of her folded cyan-teal wings settle a fraction and hold | края крыльев оседают на долю - «сдержалась» (риск)
- her wings shiver once, then hold | крылья вздрагивают раз и держат - «вопрос попал» (риск)
- the cyan fin-fans at her head rise one slow breath and settle | веера-плавники поднимаются на вдох и ложатся - «заметила» (риск)
- the cyan fin-fans fold flat and hold | веера прижимаются и остаются - «нажали» (риск)
- her thumb presses the folded note flat against the desk, once | большой палец прижимает записку - «голос собирается» (риск: руки)
- she folds the note one corner smaller, slowly | сгиб записки ещё меньше - «руки нашли работу» (риск: руки; только кадры с запиской)
- she lifts the folded note from under the journal and holds it out | поднимает записку из-под журнала и протягивает - «записка подана» (риск: руки; кадр Б титульника)
- she aligns the gold pen parallel to the ledger edge | выравнивает перо к кромке - «перед трудным» (риск: руки)
- her thumb smooths the pale lilac ribbon at her throat | большой палец разглаживает ленту - «собраться» (риск: руки)
- she blinks once, slowly | один медленный блинк - самое безопасное движение лица
- the warm lamp glow on the desk flickers faintly | лампа стойки чуть мерцает - АТМОСФЕРА, НЕ ДВИЖЕНИЕ: в пресеты не брать, только фон (закон бобов)
- very slow gentle camera push-in | очень медленный мягкий наезд камеры - только по вердикту автора
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)

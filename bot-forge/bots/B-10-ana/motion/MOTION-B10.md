# MOTION-B10 - анимация B-10 · двухкадровка титульника «Семь минут» + лупы + banner-финал · v3.2

> **v3.2 - вечерний приказ 2026-12-09 (ANA-7MIH):** кадр Б = ST-07
> v3.2 — дельта расширена до полного канала развития (пуговица-центр +
> дистанция полшага + плечо в куртках + рука к воротнику + взгляд сквозь
> ресницы + улыбка шире + щёки в полосе света + хвост у рамы — IE-B10
> v3.2, 60/65 tok); пресет «Семь минут» синхронизирован: переход остаётся
> ОДНИМ живым шагом (одно движение рук — пуговица; сопутствующее —
> микроизменение позы/головы/мимики и дыхание), чек-лист успеха
> дополнен каналами кадра Б. Промпт по-прежнему ОДИН на весь A→B.**

> **v3.1 - редакционная чистка по глубокой ревизии (2026-12-08, аудит
> `audits/2026-12-08-B10-B11-DEEP-REVIEW.md`):** обновлена ссылка на
> типографику banner-финала - ST-06 после v3.1 несёт одно имя ANA
> (двухименная ANNETTE/ANNA схема была ошибкой, снята в IE-B10 v3.1).
> Пресеты и механика не менялись.**

> **Собрана под ЗАКОН БОБОВ** (вердикт автора 2026-11-04: ~2000 бобов
> ушли на один луп из-за перегруженного промпта на B-04). Один
> пресет = ОДНО движение (плюс максимум одно сопутствующее:
> дыхание). Камера стоит мёртво - push-in живёт в банке, по вердикту
> автора. Меньше движений = дешевле прогон = меньше плывуна.
>
> **v3 - дневной заказ автора (2026-12-08, вербатим): «Motion Ana -
> ЖИВАЯ ДВУХКАДРОВКА… Основной вариант - двухкадровка A → B и один
> общий Motion prompt на весь переход. Один общий Motion prompt
> должен описывать весь переход A → B. Не делать два несвязанных
> промпта, по одному на каждый кадр. IE-дельты для получения кадров A
> и B описываются отдельно, Motion prompt - один.** Прежние заголовки
> клубной оси v2 (переход «Записка подана», финальный переход клуба) -
> история: полный текст v2 - MOTION-B10.v2-club-archive.md (копия) +
> снимок thread5/ (READ ONLY); ничего не переписано задним числом.
>
> **Двухкадровка v3 (новый титульник «Семь минут»):** кадр А =
> рендер SO-18 (POV в шкафу: опора на полку, рука на краю сложенного
> крыла, маленькая уверенная улыбка); кадр Б = ST-07 «Одна пуговица»
> (IE-B10 v3.2: пуговица-центр + все семь каналов развития вечернего
> приказа 2026-12-09 — полшага ближе, плечо в куртках, рука у
> воротника, взгляд сквозь ресницы, улыбка шире, щёки в полосе света,
> хвост у рамы). Промпт перехода - ОДИН на весь
> A→B (ниже, пресет «Семь минут»): ясное действие, микроизменение
> позы и эмоции, не «chest rises and falls» и не хореография из
> десяти движений. Трёхкадровка НЕ предлагается: поддержка трёх
> опорных кадров видеопроцессом не подтверждена (заказ: «Не
> притворяться, что платформа принимает три референса, если это не
> проверено») - подтверждена пара А+Б (практика B-05…B-09).
>
> **Корневой закон B-07:** ни один пресет не описывает язык - только
> физику. Пропов в промптах нет.
>
> **Хвост, крылья и веера-плавники в видео:** фирменная физика B-10,
> но хвосты/крылья/плавники в видео-нейронках плывут, как жидкости
> (урок хвостов B-08): пресеты помечены рискованными, поплыло - откат
> на «Дыхание». Руки - рискованнее всего (урок живых лупов): в
> двухкадровке движение ОДНО и медленное.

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

## PRESET · Семь минут (переход двухкадровки титульника, пара А+Б - ОДИН промпт на весь переход)
> **Кадр А = рендер SO-18** (POV в шкафу, рука на краю сложенного
> крыла, опора на полку, маленькая уверенная улыбка, полоса света на
> ключице). **Кадр Б = ST-07 v3.2** (та же композиция через мгновение:
> пуговица-центр + семь каналов развития - полшага ближе, плечо в
> куртках, рука у открытого воротника, взгляд сквозь ресницы, улыбка
> на полтакта шире, щёки в полосе света, кончик хвоста у рамы).
> Сюжет перехода: семь минут темноты делают то, что не мог дневной
> свет, - одним медленным живым шагом. ОДИН общий промпт описывает
> ВЕСЬ переход A→B (не два): движение рук - одно и медленное
> (расстёгнуть одну пуговицу), плюс микроизменение позы/головы,
> взгляда и мимики, дыхание как сопутствующее. Без «seamless loop» -
> переход не зациклен (нужен луп - добавь из TAIL). В img2video
> уходят ОБЕ картинки (А + Б): нейронка достраивает промежуток сама.
> Ожидаемый характер: ~4-6 секунд, очень медленно, камера мёртвая.
>
> **Чек-лист успеха (ручной, по глазу автора):** (1) расстёгнута
> ровно ОДНА верхняя пуговица - не две, не вся блуза; (2) рука
> делает ОДНО движение, медленное, без рывка; (3) голова наклоняется
> чуть - шея не морфует; (4) улыбка меняется на полтакта - лицо
> то же самое; (5) полоса света из-под двери не мигает, не
> перемещается; (6) куртки/вешалки/полка не плывут; (7) крылья
> остаются сложенными; (8) хвост: в кадре Б кончик у дверной рамы -
> без морфа-«жидкости»; (9) дистанция сокращается на полшага, не
> на прыжок; (10) взгляд опускается и поднимается - глаза не
> «плывут» по лицу; (11) щёки теплеют в полосе света - без
> «клоунского» румянца; (12) финальный кадр = кадр Б без
> склейки-«мигания». Провал любого пункта - откат на
> статичную пару А+Б (двухкадровка остаётся эталоном).

```
3d model, no 2d, subtle animation, she slowly unbuttons exactly one top button of her blouse, closing one slow half-step toward the viewer, her shoulder settling into the hanging coats, her hand coming down from the shelf to the open collar, her gaze dropping and lifting back through the lashes, her small smile growing half a beat wider, her cheeks warming in the light strip, chest rises and falls with calm breathing, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

> **NEG перехода = серийный NEG выше + `extra buttons undone, hands
> pulling fabric, multiple movements, camera pan`** (анти-морф и
> анти-«хореография»).

## PRESET · Финальный переход к banner - ЭКСПЕРИМЕНТ (цепочка ST-01 → ST-02 → ST-03 → ST-06 banner)
> Эксперимент по шаблону MOTION-FINAL-ST.template.md (заказ 5.2):
> Motion начинается со сцены вечеринки (ST-01), идёт через пару
> названа (ST-02), мостится шкафом (ST-03), финальный кадр -
> **ST-06 banner** (типографика ANA + палитра P74 как фон).
> Буквы имени НЕ рисуются видео-нейронкой - они уже на ST-06;
> переход проявляет кадр. Запуск - ТОЛЬКО по слову автора («собери
> banner-финал Ana»). Без «seamless loop» - переход фиксируется на
> banner (стоп-кран финала).
```
3d model, no 2d, subtle animation, she settles onto the banner frame's pose, her fin-fans settle half-spread, the party light softens into her own amber-honey colors, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```
> NEG финального перехода = серийный NEG выше + `letter animation,
moving text, glowing letters, dissolving body, face swap`.

## PRESET · Дыхание (луп заставки, дефолт)
> Самый дешёвый и самый безопасный: грудь дышит, всё остальное стоит.
> Сдержанность в покое - из ST-03 (шкаф) или ST-01 (кухня).

```
3d model, no 2d, subtle idle animation, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Блинк (тише всех)
> Одно движение: один медленный блинк - единственное движение лица.
> Самый безопасный пресет для крупных планов шкафа.

```
3d model, no 2d, subtle idle animation, she blinks once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Хвост (сигнатура, риск)
> Одно движение: кончик плавникового тил-золотого хвоста закругляется
> один раз, медленно - тело выдаёт то, что голос держит ровно.
> Применим к кадрам с хвостом в поле (SO-18, ST-03). Рискованно:
> хвосты плывут; поплыло - откат на «Дыхание».

```
3d model, no 2d, subtle idle animation, the tip of her finned teal-gold tail curls once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Веера (сигнатура, риск)
> Одно движение: циановые веера-плавники поднимаются на один вдох и
> ложатся - «заметила»/«решилась». Применимо ко всем кадрам оси.
> Рискованно: плавники плывут; поплыло - откат на «Дыхание».

```
3d model, no 2d, subtle idle animation, the cyan fin-fans at her head rise one slow breath and settle, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Крыло (сигнатура, риск - только сцены вечинки)
> Одно движение: край сложенного крыла оседает на долю и замирает -
> «сдержалась». Только для кадров вне шкафа (ST-01/ST-02, banner):
> в шкафу крылья прижаты к курткам и не двигаются (физика тесноты).
> Рискованно: крылья плывут; поплыло - откат на «Дыхание».

```
3d model, no 2d, subtle idle animation, the edge of her folded cyan-teal wing settles a fraction and holds, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + выбранное движение
> + хвост). Закон бобов: выбирай 1-2 движения, камера по умолчанию
> мёртвая (push-in - только по вердикту автора).
- chest rises and falls with calm breathing | грудь дышит спокойно - сопутствующее по умолчанию
- she blinks once, slowly | один медленный блинк - самое безопасное движение лица
- the tip of her finned teal-gold tail curls once, slowly | кончик хвоста закругляется раз - «тело выдаёт» (риск)
- her tail settles against her leg and goes still | хвост ложится к ноге и замирает - «сказано» (риск)
- the cyan fin-fans at her head rise one slow breath and settle | веера поднимаются на вдох и ложатся - «решилась» (риск)
- the edge of her folded wing settles a fraction and holds | край крыла оседает на долю - «сдержалась» (риск; только вне шкафа)
- her thumb smooths the edge of her wing, once, slowly | палец разглаживает край крыла - «слова собираются» (риск: руки)
- she counts the laughs behind the door with her eyes | взгляд считает смех за дверью - для шкафа, глаза+блинк (осторожно)
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)

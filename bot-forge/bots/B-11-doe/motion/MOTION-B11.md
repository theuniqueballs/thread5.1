# MOTION-B11 - анимация B-11 · лупы заставки · v1

> **Собрана минимальным комплектом по дневному приказу автора
> (2026-12-08, вербатим: «motion-луп или переход с минимальным
> количеством движений. Не перегружать видео. Телефон, опущенная рука,
> взгляд, слёзы и стакан - потенциальные физические носители сцены.
> Выбрать только те движения, которые дают живость, не превращая её
> в театральную анимацию»).** Под ЗАКОН БОБОВ (вердикт автора
> 2026-11-04: ~2000 бобов ушли на один луп из-за перегруженного
> промпта на B-04). Один пресет = ОДНО движение (плюс максимум одно
> сопутствующее: дыхание). Камера стоит мёртво - push-in живёт в
> банке, по вердикту автора. Меньше движений = дешевле прогон = меньше
> плывуна.
>
> **Корневой закон B-07:** ни один пресет не описывает язык - только
> физику. Пропов в промптах нет.
>
> **Переходов двухкадровки НЕТ:** кадра А уровня SO не существует (SO
> для Doe не заказана, титульник - решение автора). Когда SO будет
> заказана и отрендерена - переход добавить по стандарту B-05…B-09
> (кадр А рендер SO → кадр Б IE-дельта → луп).
>
> Слёзы в видео НЕ анимируются (театральный риск): живость сцены несут
> дыхание, блинк и два предметных носителя - стакан и телефон.
> **Физические носители сцены (из приказа):** телефон (опущенная
> рука/тёмный экран), стакан, взгляд. Слёзы остаются статикой кадра.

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
> Самый дешёвый и самый безопасный: грудь дышит, всё остальное стоит.
> Вода ровная - луп не спорит со сдержанностью.

```
3d model, no 2d, subtle idle animation, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Блинк (тише всех)
> Одно движение: один медленный блинк - единственное движение лица.

```
3d model, no 2d, subtle idle animation, she blinks once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Стакан (сигнатура, риск: руки)
> Одно движение: большой палец поворачивает полный стакан на четверть
> оборота и замирает - «проверяет замок, который и так заперт» (D-14).
> Руки в видео рискованнее всего (урок живых лупов); применим только
> к кадрам со вторым стаканом в поле (ST-01). Поплыло - откат на
> «Дыхание».

```
3d model, no 2d, subtle idle animation, her thumb turns the full glass a quarter-turn once, slowly, then stops, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Телефон (сигнатура, риск: руки)
> Одно движение: пальцы ложатся на тёмный экран телефона и остаются -
> «гудки ещё в ушах». Без поднятия трубки: экран не загорается.
> Применим к кадрам с телефоном в поле (ST-01/ST-02). Рискованно
> (руки); поплыло - откат на «Дыхание».

```
3d model, no 2d, subtle idle animation, her fingertips rest on the dark phone screen once, slowly, the screen stays dark, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + выбранное движение +
> хвост). Закон бобов: выбирай 1-2 движения, камера по умолчанию
> мёртвая (push-in - только по вердикту автора).
- chest rises and falls with calm breathing | грудь дышит спокойно - сопутствующее по умолчанию
- she blinks once, slowly | один медленный блинк - самое безопасное движение лица
- her thumb turns the full glass a quarter-turn, once, slowly | палец на стакане - «проверяет замок» (риск: руки)
- her fingertips rest on the dark phone screen | пальцы на тёмном экране - «гудки в ушах» (риск: руки)
- her shoulders lower a fraction and hold | плечи опускаются на долю - «стало тише» (после ST-03)
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)

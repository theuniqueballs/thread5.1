# MOTION-B03 - заставка B-03 · hover-луп обложки · v2 (закон бобов)

> **v2 - ретрофит под ЗАКОН БОБОВ (дневной аудит 2026-12-09,**
> **audits/2026-12-09-FULL-FORGE-AUDIT.md).** Пак v1 был собран ДО конвенции
> MOTION-паков (закон бобов, вердикт автора 2026-11-04: ~2000 бобов ушли
> на один луп из-за перегруженного промпта на B-04) и остался единственным
> паком ростера вне закона: push-in жил ВНУТРИ трёх пресетов (закон: камера
> мёртвая, push-in - только в банке, по вердикту автора), а пресеты несли
> по 4-8 движений сразу. Ретрофит повторяет прецедент B-01 (MOTION v1,
> FORGE REFRESH 2026-12-03: пак старого поколения приводится к закону без
> касания канона и карточки). Что изменилось: (а) push-in убран из всех
> пресетов в банк - с квалификатором «только по вердикту автора», как у
> B-01/B-04...B-11; (б) каждый пресет ужат до 1-2 движений (сигнатура +
> сопутствующее дыхание); (в) добавлена шапка закона. Имена пресетов,
> характеры движений (creep-эстетика Нико), NEG и банк фраз сохранены;
> канон, карточка, рендер SO-10 и L00-L10 не тронуты.

> **ЗАКОН БОБОВ (вердикт автора 2026-11-04).** Один пресет = ОДНО движение
> (плюс максимум одно сопутствующее: дыхание). Камера стоит мёртво -
> push-in живёт в банке, по вердикту автора. Меньше движений = дешевле
> прогон = меньше плывуна. Атмосферные детали (сквозняк в волосах, зелёная
> кромка, тьма за спиной) - не гримёрка лупа: из пресетов убраны в банк,
> собираются автором осознанно, по одному за луп.

> Как работает: готовый рендер SO-10 + промпт отсюда уходят вместе в
> img2video-нейронку. На выходе - короткий почти-луп: на заставке при
> наведении мышки она слегка двигается. База («3d model, no 2d») и
> анти-морф-хвост уже вшиты в каждый пресет - скопировал → вставил →
> запустил. Кадр SO-10 остаётся статичным стоп-краном: луп делается ИЗ
> рендера, а не вместо него.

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

## PRESET · Порог (main)
> Одно движение: голова медленно клонится набок - за границу удобного,
> signature-движение Нико. Всё остальное (улыбка, морг, сквозняк, зелёная
> кромка) стоит на месте - атмосфера собирается из банка, если нужна.
> Дефолт - с этого начинаем.
```
3d model, no 2d, subtle idle animation, she slowly tilts her head a few degrees to the side, past comfortable, void-black eyes never leave the viewer, chest rises and falls barely noticeably, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Джага-джага (creep+)
> Одно движение: голова уходит набок ДАЛЬШЕ нормы - и замирает. Она не
> моргает вовсе (отсутствие движения как жуть), улыбка стоит как
> отрисовано. Куда жёстче, чем v1: жуть теперь в одном жесте, а не в
> каше из шести.
```
3d model, no 2d, subtle idle animation, her head slowly tilts far to the side, unnaturally still, she never blinks, void-black eyes never leave the viewer, chest rises and falls barely noticeably, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Просто соседка (маскировка)
> Режим Pale Visitor: ничего аномального - просто живая девушка на пороге
> ночью. Спокойный вес + один расслабленный морг. Нормальность продаёт
> подозрение лучше кринжа. Для A/B-тестов подачи.
```
3d model, no 2d, subtle idle animation, she stands calmly in the doorway, calm natural idle sway, one relaxed friendly blink, soft smile stays the same, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Стоп-кран (риск)
> Одно движение: лямка медленно сползает чуть ниже с голого плеча, взгляд
> не отрывается - джага-джага в движении. Рискованно: ткани в
> видео-нейронках плывут; поплыло - откатывайся на «Порог».
```
3d model, no 2d, subtle idle animation, she stands still looking at the viewer, thin white tank top strap slowly slides a little lower off her bare shoulder, chest rises and falls barely noticeably, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + ОДНО выбранное
> движение + хвост). Закон бобов: выбирай 1-2 движения, камера по
> умолчанию мёртвая (push-in - только по вердикту автора).
- head slowly tilts to the side, a few degrees past comfortable | голова медленно клонится набок - за границу удобного
- head slowly returns to center | голова медленно возвращается прямо - замкнуть луп с наклоном
- smile slowly widens a little, showing more even white teeth | улыбка ползёт шире - зубов видно больше нормы
- smile softens back to a calm closed smile | улыбка спадает обратно к спокойной - замкнуть луп
- one slow heavy blink | один медленный тяжёлый морг
- she never blinks | не моргает вообще - весь луп
- void-black pupils shrink tighter | зрачки-точки сужаются ещё чуть
- she leans slightly closer into the doorway | подаётся чуть ближе в проём - и замирает
- chin lifts slightly, gaze stays on the viewer | подбородок чуть приподнимается, взгляд не отрывается
- thin white tank top strap slowly slides a little lower off her shoulder | лямка медленно сползает ниже с плеча - ткани плывут, тестируй
- long jet-black hair sways slightly in a warm night draft | волосы чуть колышутся от тёплого ночного сквозняка
- thin pale-green ribbon drifts with her hair | бледно-зелёная лента шевелится вместе с волосами
- chest rises and falls barely noticeably, calm breathing | грудь едва заметно дышит - спокойный вдох-выдох
- fingers slowly tap the door frame once, twice | пальцы медленно стучат по косяку: раз, второй - руки у нейронок плывут
- head rests lightly against the door frame | прислоняется головой к косяку, не отрывая взгляда
- faint pale-green porch glow flickers almost imperceptibly | зелёная лампочка крыльца мигает едва заметно
- faint pale-green porch glow stays steady | зелёная кромка стоит ровно - никакой пульсации
- pitch-black darkness behind her breathes and shifts slightly | темень за спиной дышит и чуть шевелится
- something barely moves inside the darkness behind her | в темноте за ней что-то едва движется - один раз за луп
- heat haze over dry asphalt shimmers softly | марево над сухим асфальтом дрожит
- very slow gentle camera push-in | очень медленный мягкий наезд камеры - только по вердикту автора
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)

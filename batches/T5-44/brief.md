# T5-44 — БРИФ · «IMAGINATION» (V2 BETA, RENDER READY)

Заказ автора (день 2026-12-08): новый батч IMAGINATION и запуск THREAD5.
Три направления: HIGH-END SWIMWEAR / CHARACTER SHOWCASE BANNER (НЕ игровой
интерфейс) / EVA-INSPIRED PLUGSUIT (оригинальный дизайн без IP). Все 33
слота — requested_rating = R+ как ЦЕЛЕВОЙ ИНТЕНТ (не утверждение о рендере;
фактический тир — только по вердикту автора). Режим CLOCK. Состав строго
21 MAIN + 3 OC CANON + 9 EXP.

## СТАТУС: PASS · RENDER READY — AWAITING AUTHOR RENDER PASS

OC-тройка подтверждена приказом-оверрайдом автора (Sue / Qwen /
Nun Harrow — повторное подтверждение не запрашивается, author_directive
проставлен текстом приказа). Рендер-проход не начат; actual_render_rating
не заполнен ни у одного слота — вердикт автора единственный судья факта.

## КАСТ (21 MAIN — визуальный фонд, НЕ активные OC)

21 новая девушка, character_id=null: направления A/B/C по семь слотов.
Расы/кины: human ×5, elf ×2, cat-kin, shark-kin ×2, jellyfish-kin,
dragon-kin, dryad, arachne-kin, deer-folk ×2, wolf-kin ×2, porcelain-doll,
flower-kin, ghost-kin, mouse-kin, serpent-kin, moth-kin, oni-kin ×2,
harpy-kin ×2, phoenix-kin — 12+ рас, монокультур нет; телосложения из
bodytypes фонда; палитры фонда, не в окне ротации. Активные OC в мейне
запрещены политикой состава (конвейер, обойти нельзя).

## OC CANON — AUTHOR OVERRIDE (окончательно)

- P22 HIGH-END SWIMWEAR → **Sue** (OCID 1): халтер-каркас в
  frost-lavender, зеркало ателье, повязка левого глаза в отражении;
- P23 CHARACTER SHOWCASE BANNER → **Qwen** (OCID 25): PH-REWRITE — её
  собственная золотая нить как элемент баннера, имя QWEN в шрифтовой оси,
  хвост-противовес держит стойку;
- P24 EVA-INSPIRED PLUGSUIT → **Nun Harrow** (OCID 31): лак-чёрный
  плаксиьют с вермильон-кромками, вуаль снята (R+-устав канона), очки и
  полумесяц всегда, псалтырь на ящике.

## EXP (9 гипотез одной переменной, протокол H-23)

Swimwear: H-swim-architecture (конструкция против рук) · H-swim-material
(мокрая лайкра / неопрен / трикотаж) · H-swim-camera (гейт бедра против
уровня воды). Banner: H-banner-name-scale (кегль и положение имени) ·
H-banner-backdrop (плоскость против решётки) · H-banner-frame (полная рама
против открытой композиции). Plugsuit: H-plug-segmentation (крупные панели
против мелких) · H-plug-seams (диагональ против горизонтали) ·
H-plug-pose (страдл-опора против стойки). Победитель — только рендер и
вердикт автора.

## R+ — честность (все 33 слота)

Заявка ≠ факт: фактический тир неизвестен до вердикта автора
(rating_evidence в каждом слоте: сигналы advisory-анализа + сработавшие
полы приказа). R+ ≠ X и ≠ explicit-анатомия: носители — конструкция
одежды, прикрытие (covered nipples-механика в wardrobe), поза, камера,
подача. Жанр (VOLT/EXQUISITE/NICHE/OC/EXP) и рейтинг — разные измерения.

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-41/42-beta/43: 97 поз ·
86 палитр · 32 Y-карт — не задеты
(проверено конвейером и билдером). Y-карты не используются (weave —
авторские клейма), 33 позы — реальные PL-id каталога, 33 палитры — фонда.

## ТЕМА-СЛОВА

- легально как предметы: swimwear, halter, side-tie knot, ring hardware,
  swim dress, plunge, satin, silk, ribbon, name lettering, ornamental
  frame, backdrop panel, plugsuit, chest plate, spine seal, panel, seam,
  zipper, strap, thread spool, gold light shaft;
- никогда (IP / анти-UI): NERV, Evangelion, EVA-01, Rei Ayanami, Asuka
  Langley, gacha, rarity stars, HP bar, stat panel, game UI, dialogue box —
  0 в POS; гард-строки против game UI идут в NEG banner-слотов.

## ЧТО ДАЛЬШЕ (автор)

1. Рендер T5-44.md (копировалка POS/NEG целиком) — по слотам или блоками;
2. смотреть ab-pairs.md при выборе — B обязана усиливать A;
3. EXP-варианты гипотез — ручные вариации по control-описаниям;
4. вердикты в batches/T5-44/verdicts.md (LAB): фактический тир +
   судьба гипотез; никаких автоматических R+.

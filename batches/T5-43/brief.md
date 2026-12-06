# T5-43 — БРИФ · «DEEP DIVE IN THE ABYSS» (V2 BETA, DRAFT)

Заказ автора (вечер 2026-12-06): «Тема: DEEP DIVE IN THE ABYSS. Режим CLOCK,
целевой стиль R+ VOLT. Состав строго 21 MAIN + 3 OC CANON + 9 EXP. MAIN —
агент самостоятельно создаёт новых девушек из визуального фонда; активные
OC CANON в MAIN запрещены. OC-тройки: темы заданы (SEDUCTION / BLACK TAR
SEA / THE HANDS / LOVE POTION), персонажи — предложить, не выбирать молча.
R+ — намеренное визуальное решение по сигналам signals.json, не claim-цифры.»

## СТАТУС: DRAFT — AWAITING OC APPROVAL

Тройка OC CANON ПРЕДЛОЖЕНА (Nier / Liebe / Zia, у всех полные locks),
author_directive не проставлен — политика честно держит ровно один FAIL
«тройка не подтверждена автором» (тройка OC CANON не подтверждена автором (author_directive): молчание автора → ПРЕДЛОЖИТЬ три кандидатуры (policy.propose_oc_trio), не заполнять молча).
Финального PASS нет и не будет, пока автор не подтвердит тройку (или не
назовёт свою): подтверждение = author_directive=true на P22–P24 +
пересборка. Остальные 30 слотов готовы.

## КАСТ (21 MAIN — визуальный фонд, НЕ активные OC)

21 новая девушка, character_id=null: люди и кины (merfolk-adapt ×2,
jellyfish-kin, shark-kin, elf, octopus-kin), телосложения из bodytypes,
волосы/глаза из hair-eye-library, палитры из фонда. Никаких Sue/Miyu/Zia/
Ruuj в мейне — политика состава в конвейере (core/batch.py), обойти нельзя.

## OC CANON — ПРЕДЛОЖЕНИЕ (решает автор)

- P22 SEDUCTION → **Nier**: девять хвостов-веер + лента-прикрытие;
- P23 BLACK TAR SEA / THE HANDS → **Liebe**: смоляное море, шесть рук
  (2+2+2: плечи/грудь/бёдра), её четыре щупальца-руки — другой цвет,
  контраст teal-blue кожи против чёрного глянца; без открытой груди и гениталий;
- P24 LOVE POTION → **Zia**: румянец на тёплой коже, алые светящиеся
  радужки — «жар зелья», флакон-носитель, лямка сползает.
Движок propose_oc_trio прогнан с тематическими хинтами (результаты — в
contract.json oc_canon_proposal.engine_runs): под seduction Nier в топе с
locks; под tar движок дал Meine первой — отклонено против критического
лока (нити из её СОБСТВЕННЫХ люверсов, никакой кукловод), взята Liebe; под
potion у движка все топ-кандидатуры без locks — отклонены правилом полных
locks, предложена Zia. Никого не выбирали молча.

## EXP (9 гипотез одной переменной)

H-ab-corridor (коридор A × прикрытие) · H-ab-regulation (A-led/B-led) ·
H-tar-marks (следы ладоней смолы) · H-hands-many (раскладка 2+2+2 против
«many hands») · H-cover-compare (тейп-93 против handbra-81) · H-x-boundary
(тейп под просветом: 93 против X 120, exclude-контекст) · H-gaze-vector
(взгляд вниз на зрителя) · H-d6-sprawl (пустая дистанция D6) ·
H-porcelain-light (Meine, свет LT14 против LT04 — существующий OC только
под гипотезу одной переменной).

## R+ VOLT — честность

R+ несут разные носители: covered-nipples-прикрытия (пол 81), handbra,
тейп-крест (якорь 93), комбо бельё+ракурс (якорь 108, P21), смоляные руки.
Заявка ≠ факт: фактический тир у всех слотов неизвестен до вердикта
автора (rating_evidence в каждом слоте: сигналы + сработавшие полы).

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-40/41/42-beta (первое окно, включающее V2-контракт):
77 поз · 76 палитр · 49
Y-карт — не задеты (проверено конвейером и билдером). Y-карты не
используются вовсе (weave — авторские клейма), 33 позы — реальные PL-id из
каталога, 33 палитры — из фонда.

## ТЕМА-СЛОВА

- легально как предметы: bathysphere, pressure gauge, air hose, umbilical
  cable, sonar bell, hydrophone, whale-fall bones, kelp, brine pool, diving
  bell, porthole, lure-light, glow-bell, black tar, tide-net, oyster hoop,
  valve wheel, pearl;
- никогда (IP): Death Stranding, BT, Higgs, Rapture, Columbia, Subnautica,
  Iron Lung, Andrew Ryan — 0 в POS. Смола — не вода и не одежда: NEG-гарды
  clear water / dark water / black cloth на слотах смолы.

## ЧТО ДАЛЬШЕ (автор)

1. Подтвердить тройку OC CANON (Nier/Liebe/Zia) — или назвать свою;
2. прочитать concepts.md — поправить концепции ДО рендеров;
3. рендер T5-43.md (копировалка POS/NEG целиком); смотреть ab-pairs.md при
   выборе — B обязана усиливать A;
4. вердикты в verdicts.md (LAB): фактический тир + узнавание + судьба
   гипотез; судьба A+B-слоя — по этим же вердиктам.

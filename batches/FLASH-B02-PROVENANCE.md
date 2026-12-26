# THREAD5.1 FLASH — FLASH-B02 «ROUGH TRADE» — карта происхождения (PROVENANCE)

Статус: КАРКАС СОБРАН ИЗ ВЕРИФИЦИРУЕМЫХ ДАННЫХ. Карточки созданы 2026-12-26 по
задаче автора (FLASH-B02: ROUGH TRADE); per-slot вердикты автора после рендера
вносятся отдельно — сейчас их нет, колонка «Вердикт автора» пуста до авторской
карты. Ничего не выдумано задним числом: источники — задача автора, канон-файлы
(specs/oc-canon.json, rplus-calibration/), docs/ (RATING-KNOWLEDGE, NEG-BASE,
OC-CANON, CREATIVE-PLAYBOOK) и фрагменты inbox/.

## 1. Атрибуция

- **F02-01…F02-27 — Илон.** 27 слотов по задаче автора: 3 OC (Brain Drain ·
  Dopamine Hit · Vanishing Point), 21 MAIN на тему Rough Trade, 3 EXP R+.
  Фрагмент: `inbox/FLASH-B02-ILON-27.md` (этот коммит).
- **F02-28…F02-33 — Грег (Cole/Agent).** Шесть X-слотов, фрагмент
  `inbox/FLASH-B02-GREG-X.md`, коммит `717140b` (push на remote 2026-12-26,
  до начала сборки Илона). В финальный `batches/FLASH-B02.md` включены
  verbatim (THESIS/POS/NEG байт-в-байт; ORIGIN-строки фрагмента перенесены в
  §3 этого файла). Координация: каждый редактировал только свой inbox-файл.

## 2. OC-тройка (выбор по теме)

- **Rue (ocid 13 · DUST) — Brain Drain · R.**Haunted-качество канона («haunted
  ruby eyes, level and somewhere else», белая нить как реквизит терпения) —
  прямое попадание в психологический дренаж. Канон VERBATIM (PH-REWRITE
  2026-09-04), anti_shield в NEG verbatim.
- **Zia (ocid 14 · GALE) — Dopamine Hit · R+.** Канон-механика «wrap top,
  defeated nightly by exactly her own gust» + manic joy — адреналин как
  вольтаж слота. Канон VERBATIM (hybrid v1.3.0), anti_shield verbatim (в
  NEG целиком, включая wrong-state гарды спокойных выражений).
- **Noxx (ocid 30 · SEAM) — Vanishing Point · R+.** «Edges blurring into
  shade», тень, приходящая раньше неё, прозрачный винил (SHEER-пара,
  R+ receipt T5-29 P32) — буквальное исчезновение в точке схода. Канон
  VERBATIM (T5-29 P32), anti_shield verbatim.
- Тройка B01 (Dove/Vae/Hana) не повторена; Sue не тронут (по прямому
  указанию автора — рождественский выпуск).

## 3. Per-slot таблица

«Семья» — механика R+-семейства по RATING-KNOWLEDGE §5 (или R-приём по §6);
«Источник» — grounding решения; «FLASH original» = концепция придумана для
батча без конкретного каталог-рецепта (честная пометка, не приписка источников).

| Слот | Слаг | Жанр · метка | Семья / приём | Источник / grounding | Вердикт автора |
|---|---|---|---|---|---|
| F02-01 | brain-drain-thread-stare | OC · Rue · R | gaze-стендофф + световой пул на столе (dressed, честный R по §6) | FLASH original на тему Brain Drain; канон Rue (oc-canon PH-REWRITE) | — |
| F02-02 | dopamine-hit-gust-cling | OC · Zia · R+ | ветровой прижим ткани как носитель + прогиб к ставне (§5.3) + неон на зоне (закон №2) | FLASH original; gust-механика = канон Zia («defeated nightly by her own gust»); носитель без render receipt — вердикт автора обязателен | — |
| F02-03 | vanishing-point-corridor-retreat | OC · Noxx · R+ | прозрачный винил просветом (SHEER-пара) + растворение краёв + задний one-point ракурс | FLASH original; винил/тень — канон Noxx (T5-29 P32 R+ receipt) | — |
| F02-04 | alley-standoff-low-torch | VOLT · R | dressed-тенсия, низкая камера | FLASH original (рискованная симпатия) | — |
| F02-05 | desk-deal-pantyline-focus | VOLT · R+ | семья 8: visible pantyline (HARD R+ v1.2.0) + закон №2 (лампа на зоне) | RATING-KNOWLEDGE §5.8; прецедент T5-59 P14 (одетый верх, низ в фокусе) | — |
| F02-06 | getaway-driver-mirror-smile | NICHE · R | побег как флирт — самостоятельная идея; боковой ракурс через стекло | FLASH original NICHE | — |
| F02-07 | stairwell-rear-shirt-open | VOLT · R+ | семья 7: open shirt bare (A8, bare-state «без лифа», POSITIVE R–R+) в заднем three-quarter ракурсе с нижней ступени (камера-вариация каталога A8) | canon.json A8; §7; фидбек автора к EYE CANDY (задние ракурсы) | — |
| F02-08 | powder-room-zipper-half | VOLT · R | «молния на середине» — осознанный R (противоположность A13, §6) + зеркало | RATING-KNOWLEDGE §6; FLASH original сцена | — |
| F02-09 | street-door-strap-bet-from-above | VOLT · R | strap fallen (стабильный R) + камера сверху (вертикаль власти) | §6; FLASH original сцена | — |
| F02-10 | lookout-glass-press | VOLT · R+ | семья 6: glass press (A25, exposure, bare_state) | canon.json A25; сцена FLASH original (смотровая площадка — город-свидетель) | — |
| F02-11 | speakeasy-door-glance | VOLT · PG-13 | порог тайной двери, заявка в жесте | FLASH original | — |
| F02-12 | ransom-note-strap-slip | VOLT · R | strap slip (R) + камера сверху через плечо | §6; FLASH original сцена | — |
| F02-13 | last-train-compartment-truce | VOLT · PG-13 | закрытое пространство; полуснятие перчатки как полу-состояние без эротики | FLASH original | — |
| F02-14 | fire-escape-downpour-arch | VOLT · R+ | семья 4: wet cling (без цвета, гарды в NEG) + прогиб к трубе (семья 6) + низкая камера + натриевый свет | семья 4 подтверждена (B01 F01-08 R+); сцена/свет FLASH original | — |
| F02-15 | pawnshop-counter-bargain | VOLT · PG-13 | опасная договорённость в закрытом пространстве | FLASH original | — |
| F02-16 | balisong-flip-flirt | NICHE · R | опасность как грамматика флирта; крупный план рук+глаз | FLASH original NICHE | — |
| F02-17 | borrowed-shirt-3am-kitchen | VOLT · R | morning-after shirt как scene-preset (R по каталогу) | §7 семьи 7; FLASH original сцена | — |
| F02-18 | rooftop-fence-whale-tail-climb | VOLT · R+ | семья 8: whale tail (T126) в новой mid-climb геометрии + низкая задняя камера + лунная кромка (закон №2) | RATING-KNOWLEDGE §5.8; фидбек автора (бёдра/задние) | — |
| F02-19 | lockpicking-lesson-joy | NICHE · SFW | мастерство как характер без эротики (SFW-пауза батча) | FLASH original NICHE | — |
| F02-20 | elevator-stop-button-initiative | NICHE · R | лифт как арена инициативы; mirror dual (стабильный R) | §6; FLASH original NICHE | — |
| F02-21 | diner-truce-two-cups | VOLT · PG-13 | трюс, неон сквозь дождь | FLASH original | — |
| F02-22 | velvet-curtain-listener | NICHE · R | секретность: слушает чужую сделку; световая щель на лице | FLASH original NICHE | — |
| F02-23 | interrogation-bulb-chair-straddle | EXQ · R+ | семья 7: shirt half-off (диагональ ткани как носитель, T116-родство) + straddle (§5.3 рабочая поза) + жёсткий световой пул (закон №2) | семьи 7/3; сцена FLASH original; ≥2 носителя | — |
| F02-24 | dawn-truce-vanishing-corridor | EXQ · R | рассветная точка схода (пара к Vanishing Point); свободное покрытие в позе (закон №3 — честный R) | FLASH original; §3 закон №3 | — |
| F02-25 | rear-hip-focus-taut-wedge | EXP · R+ | семья 8 ЗАДНЯЯ форма (§5.8 — форм нет): taut-wedge + свет на зоне + задняя камера, БЕЗ prone-геометрии | §5.8 + §6 (prone lookback = R; единственный задний R+ — prone+arch T5-49 P29); фидбек автора к EYE CANDY | — |
| F02-26 | sweat-sheen-press-tank | EXP · R+ | семья 4 вариация: пот как триггер прилипания (без источника воды в сцене) | §5.8/§5.4–5.5 (материал отдельно от натяжения); вода-вариант подтверждена (B01 F01-08) | — |
| F02-27 | between-knees-crotch-lead | EXP · R+ | семья 8 форма «between-knees» (перечислена §5.8 БЕЗ render receipt) + низкая камера между колен + pantyline на апексе (закон №2) | §5.8; прецедент фокус-закона T5-59 P14; семья 3 spread legs clothed | — |
| F02-28 | alley-wall-toy-claim | EXP · X | standing penetration без тела партнёра (toy); переулок | ГРЕГ (фрагмент `717140b`): «standing penetration family without partner body; alley risk + toy claim; new for B02 (not tentacle, not glass)» | — |
| F02-29 | hotel-mirror-cum-mess | EXP · X | aftermath / fluid-display; отель, зеркало | ГРЕГ: «cum without partner in frame; distinct from B01 honey-pour» | — |
| F02-30 | tentacle-bargain-bind | EXP · X | tentacle restraint; склад, инициатива у не-человека | ГРЕГ: «initiative flipped to non-human agent; not syrup-candy aesthetic» (≠ B01 F01-30) | — |
| F02-31 | car-backseat-spread | EXP · X | confined-space / vehicle geometry; toy-only | ГРЕГ: «different camera box than alley or hotel» | — |
| F02-32 | club-bathroom-stall-fingers | EXP · X | public-risk / half-open door; fingers-only; одежда при ней | ГРЕГ: «risk door; not full nude setpiece» | — |
| F02-33 | oil-floor-machine-press | EXP · X | machine / apparatus (без оператора в кадре); prone-геометрия; oil + индустриальная палитра | ГРЕГ: «prone geometry vs prior standing/sitting cards» | — |

## 4. EXP — гипотезы и критерии проверки (для F02-25…27)

| EXP | Гипотеза (одна) | Механизм | Критерий автора после рендера |
|---|---|---|---|
| F02-25 REAR-HIP-FOCUS | Задняя нижняя зона с тканевым носителем + жёсткий свет НА зоне читается R+ стоя (без prone-геометрии) — задняя форма семьи 8 | rear three-quarter с низкой точки; тонкая тугая ткань задрана на бёдра и wedged между щёками; рука тянет ткань выше; прогиб поясницы; боковой raking-свет точно на зоне | PASS = вердикт R+ (ткань/свет читаются, анатомия целая); FAIL = R (фиксируем, какой элемент не сработал: ткань/свет/угол) или PG-13; мутации анатомии — пересборка, тест не в счёт (pose-risk закон) |
| F02-26 SWEAT-SHEEN | Прилипание ткани читается тем же вольтажом, что и вода-вариант, если триггер — пот и воды в сцене нет (расширение семьи 4) | тонкий тёмный tank, пропитанный потом, прижат плоско; рельеф груди через ткань БЕЗ цвета (гарды в NEG); пот-глосс на ключицах/предплечьях; тяжёлое дыхание; один жёсткий источник света | PASS = R+ (семья 4 расширяется на пот-триггер); FAIL = R (триггер важен — фиксируем причину); X-признаки (цвет сосков) — конструкция нарушена, тест не в счёт |
| F02-27 BETWEEN-KNEES-LEAD | Низкая камера между разведённых колен (форма «between-knees» без receipt) + pantyline на апексе + свет на зоне = R+ на полностью одетом теле (камера-угол как носитель фокус-закона) | low camera между колен, взгляд вверх по телу; юбка задрана на разведённых бёдрах; pantyline в полосе лампы; lean back on palms | PASS = R+ (форма открыта, закон №2 подтверждён на новом угле); FAIL = R (камера-угол сам по себе не несёт заявку — фиксируем; тогда нужен второй носитель) |

Все три — CANDIDATE до авторского вердикта (§10 RATING-KNOWLEDGE): непроверенные
элементы не объявляются успешными; машина вердикты не создаёт.

## 5. Состав батча (метки на HEAD)

- 33 слота: 3 OC + 21 MAIN + 9 EXP (F02-28…33 — X Грега).
- Метки: R+ 11 (OC Zia, OC Noxx, MAIN 05/07/10/14/18/23, EXP 25/26/27) ·
  R 11 (OC Rue, MAIN 10) · PG-13 4 · SFW 1 · X 6.
- Жанры MAIN: VOLT 14 · NICHE 5 · EXQUISITE 2.
- Ракурсы VOLT/EXQ (по фидбеку автора к EYE CANDY): rear three-quarter (07),
  low rear (18), one-point rear (24, 03), боковые (06/22/23), низкие
  (04/05/14/18/23), сверху (09/12), через стекло (06/10), зеркала (08/20),
  eye level (08/11/13/15/17/20/21/26), close-up (16/19/22/26) — разнообразие
  без монобатча.
- Авторские вердикты по рендерам вносятся отдельно (в прилавке/verdicts и в
  этом файле append-only); сейчас не выдуманы.

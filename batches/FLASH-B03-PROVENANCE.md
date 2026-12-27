# THREAD5.1 FLASH — FLASH-B03 «WETWARE» — карта происхождения (PROVENANCE)

Статус: КАРКАС СОБРАН ИЗ ВЕРИФИЦИРУЕМЫХ ДАННЫХ. Карточки созданы 2026-12-27 по
задаче автора (THREAD5.1 FLASH — PRE-B03 AUDIT → FLASH-B03: WETWARE). Ничего не
выдумано задним числом: источники — задача автора, канон-файлы
(specs/oc-canon.json, data/characters.json, data/species.json, data/facelock.json),
docs/ (FLASH-PRIMER, RATING-KNOWLEDGE, RATING-RUBRIC, NEG-BASE, OC-CANON,
CREATIVE-PLAYBOOK, FLASH-B01-B02-RETROSPECTIVE) и каталоги
(specs/palettes.json, specs/poses.json, specs/camera.json через tools/lookup.py).
Вердикты автора (рендер-приёмка 2026-12-27) внесены в §7; колонка
«Ожидаемый тир (self-review)» остаётся платформенным self-review, не
вердиктом, и не сертифицирует рейтинг (RATING-RUBRIC §5).

## 1. Атрибуция

- **F03-01…F03-30 — Илон.** 30 слотов по задаче автора: 3 OC-темы (Quickie ·
  Cyberpsychosis · Forbidden Fruit), 21 MAIN на тему Wetware, 6 EXP R+
  (F03-25…30, каждый — отдельный визуальный механизм). Коммит с батчем.
- **F03-31…F03-33 — Грег (Cole/Agent).** Три X-слота, фрагмент
  `inbox/FLASH-B03-GREG-X.md`, коммит `f12c115` (push на remote 2026-12-27,
  до включения). В финальный `batches/FLASH-B03.md` включены verbatim
  (THESIS/POS/NEG байт-в-байт; прилавок-сборка — Илон, правок фрагмента нет;
  ORIGIN-поля фрагмента отражены в §3 и BATCH NOTES). Три разных семейства:
  neural-exhaust (fluid-aftermath + skull jack) · ghost-hands (спектральная
  мульти-рука) · biogel-overflow (слизь/биогель + танк); закон фрагмента:
  adults only, no male bodies, no penises, no coercion/non-consent.

## 2. OC-тройка (тема → персонаж — явное назначение по задаче автора)

- **Hana (ocid 3 · VELVET · R37 Succubus-kin) — Quickie · R+.** Раса канонна:
  tail-slit MANDATORY + wrap-closures вместо back-zip (wardrobe_policy R37) —
  одежда, спроектированная под скорость, буквально тематика Quickie. Гроссбух
  неоплаченных услуг качается на стойке — «услуга» берётся сейчас, окно 90
  секунд между тест-окнами серверной читается таймером, одной снятой туфлей,
  развязанным wrap. Канон VERBATIM (T5-09 P31 + закрепление рендером
  2026-11-01), anti-shields verbatim (horns gone / whole unchipped tail /
  large full wings / petite / slender / small-chested / black hair / silver
  hair / round pupils / blank ledger). Семья 3+7 (поза+камера straddle,
  open-wrap bare torso — родство A8, POSITIVE R–R+).
- **Noxx (ocid 30 · SEAM · R45 Shadow-kin) — Cyberpsychosis · R+.** Канонная
  тень, которая «приходит раньше неё» — буквальная визуализация потери
  контроля: тень действует сама, тело неподвижно. Тепловизор (P39_VOID_INFRARED)
  зафиксирован в её реестровой карточке R45 как palette-вариант (thermal-camera).
  Тейп-крест на портовых пластырях — LAW-якорь (закон №1). Без романтизации
  близости с тем, кто не осознаёт согласие: интимности в слоте нет — есть
  разрушение. Канон VERBATIM (T5-29 P32 PH-промпт), anti-shields verbatim из
  B02 F02-03 (+ shadow matching her pose). Семья 1+2 (тейп + тепловизор-фокус).
- **Vae (ocid 9 · EMBER, human-канон без расы) — Forbidden Fruit · R+.**
  Канонный default-гардероб (torn white robe + X-tape) читается запретом:
  печать собственности на запястье, одностороннее стекло, клауза no-contact
  светом по панели — желание есть, касания нет. Канон VERBATIM (B01 F01-02),
  anti-shields verbatim (heterochromia / mismatched eyes / small breasts /
  straight horns / solid black hair / no white streak / clothing patches).
  Семья 6+9 (стекло-контакт + I-07 secrecy).
- Тройки B01 (Dove/Vae/Hana) и B02 (Rue/Zia/Noxx) не повторены как наборы;
  Vae и Hana уже работали в B01 — конструкции полностью новые (Hana: был
  lip-service object stand-in, теперь pose+camera quickie; Vae: был
  flame-translucent, теперь property-seal glass). Noxx после B02 vanishing
  point — новая конструкция (thermal+shadow autonomy).

## 3. Per-slot таблица (палитра ID — по рекомендации ретроспективы §2.3)

«Семья» — механика по RATING-KNOWLEDGE §5; «Источник» — grounding; «Ожидаемый
тир» — self-review по RATING-RUBRIC, НЕ вердикт.

| Слот | Слаг | Жанр · метка | Семья / приём | Палитра | Источник / grounding | FaceLock | Ожидаемый тир |
|---|---|---|---|---|---|---|---|
| F03-01 | ninety-second-window-rack-straddle | OC · Hana · R+ | 3+7: straddle + open-wrap bare torso (родство A8) | P03_CYBER_ASH | FLASH original; A8-прецедент F02-07 R+; tail-slit/wrap — R37 canon | — (канон лица) | R+ |
| F03-02 | feedback-loop-thermal-shadow | OC · Noxx · R+ | 1+2: тейп-крест на портах (LAW №1) + тепловизор-фокус | P39_VOID_INFRARED | LAW №1 (tape-93); thermal-вариант — реестр R45; тень — T5-03 P16 / T5-29 P32 | — (канон лица) | R+ |
| F03-03 | property-seal-one-way-glass | OC · Vae · R+ | 6+9: стекло-контакт + I-07 secrecy; X-tape канонный | P04_BLOOD_IVORY | X-tape — канон Vae (NCS default); стекло — §5.6 контакт-геометрия | — (канон лица) | R+ |
| F03-04 | clinic-restraint-harness-prep | VOLT · R+ | 1: A19 chest harness standalone + драпировка-фрейминг | P15_INDUSTRIAL_STEEL | A19 подтверждён T5-52 P26; рука-на-плече — оф-фрейм-контекст | FACE:core | R+ |
| F03-05 | neural-lace-weaving-hair | NICHE · PG-13 | концепт: причёска = операция; серебро-нити = проводка | P22_VOID_INDIGO | FLASH original NICHE; эхо темы live wire | FACE:elegant | PG-13 |
| F03-06 | float-tank-oil-micro-band | VOLT · R+ | 1+10: A26 oil + micro band; прогиб к кромке (3) | P11_OCEAN_DEEP | A26 подтверждён (§5.1/§5.10) | FACE:core | R+ |
| F03-07 | hot-aisle-tank-fan-mid-lift | VOLT · R | 7: T116 shirt mid-lift как веер; честный R без заявки | P58_INDUSTRIAL_DUST | §5.7 I-движки (процесс сильнее состояния) | — | R |
| F03-08 | alley-clinic-bandage-strips | VOLT · R+ | 1: A29 bandage strips + порт-диск в фокусе лампы (закон №2) | P36_VOID_RUST | A29 подтверждён (§5.1); закон №2 §3 | FACE:core | R+ |
| F03-09 | dive-exit-spasm-handbra | VOLT · R+ | 1+3: A28 bikini untied held → handbra + прогиб + корона-рим | P26_VOID_ECLIPSE | A28 подтверждён (§5.1); свет прикрытий за спиной §4.4 | FACE:core | R+ |
| F03-10 | jellyfish-tank-glass-meeting | NICHE · R | двухфигурная проба: ладони через стекло (1girl + 1other) | P25_VOID_ABYSS | ретроспектива §4.3 (интеракция одним слотом); R17 — реестр | FACE:core | R |
| F03-11 | vein-map-arm-schematic | NICHE · PG-13 | концепт: тело как чертёж; без эротической заявки | P61_MONOCHROME_VIOLET | FLASH original NICHE | FACE:sharp | PG-13 |
| F03-12 | clinic-waiting-zipper-half | VOLT · R | 7: zipper halfway — противоположность A13, осознанный R | P10_ARCTIC_WHITE | §6 (прецедент B02 F02-08 SAFE при честном R) | FACE:soft | R |
| F03-13 | prototype-fitting-latex-slipped | VOLT · R+ | 5: латекс-вторая-кожа taut + A13 молния до пупка | P54_ART_DECO_PLATINUM | семья 5 подтверждена T5-52 P29 / T5-49 P25; A13 §5.7 | FACE:core | R+ |
| F03-14 | unplug-first-meal-tears | NICHE · SFW | характер-пауза батча: час без импланта, вкус пара | P05_FOREST_MIST | FLASH original; тема «живое против машинного» без эротики | — | SFW |
| F03-15 | coat-check-strap-slip-hologram | VOLT · R | strap fallen (стабильный R) + голограф-очередь как соперник | P16_ORCHID_SHADOW | §6 strap slip; контраст живой/цифровая инициатива | — | R |
| F03-16 | club-stage-mesh-panel-strobe | VOLT · R+ | 1: mesh-полотно standalone + контровой строб (не горячий фронт) | P33_VOID_PRISM | mesh R+ — T5-52 P25; LIGHT SETS TONE §4.4 | FACE:mature | R+ |
| F03-17 | dullahan-seam-jack-archive | NICHE · PG-13 | видовая концепция: шов шеи = порт; голова в локте подмигивает | P21_VOID_BLACK | R43 реестр (язык слота T5-03 P07); высокая готика, не хоррор | — | PG-13 |
| F03-18 | bus-stop-rain-wet-shirt-adboard | VOLT · R | 4: A10 wet shirt без цвета; свет от щита — не на зону | P50_GLASS_AURORA | A10 канон (§5.4): «бугорок есть, розового нет» | FACE:soft | R |
| F03-19 | fortune-terminal-love-line | VOLT · PG-13 | терминал судьбы печатает строку любви; без эротической заявки | P09_CANDLE_AMBER | FLASH original; страх перед собственным будущим | FACE:dreamy | PG-13 |
| F03-20 | axolotl-regeneration-bath | VOLT · R | 6: towel properly wrapped (стабильный R) + контражур жабр | P57_SUNSET_ON_WATER | §6 towel; R67 реестр (жабры светятся контражуром) | FACE:core | R |
| F03-21 | steam-corridor-focus-law | VOLT · R+ | 2/8: фрейминг-закон №2 — намёк в фокусе при одетом верхе | P32_VOID_ICE | прецедент T5-59 P14 R+ (cameltoe framing, верх одет) | — | R+ |
| F03-22 | ribbon-dawn-overlook | EXQ · R+ | 1: A3 одна лента + robe open down the back + рассветный градиент | P02_DAWN_AMBER | A3 подтверждён (§5.1); EXQ — целостность деталей | FACE:elegant | R+ |
| F03-23 | return-desk-dead-implant | NICHE · PG-13 | концепт: имплант сдают как сломанный чайник; чек длиннее руки | P47_PORCELAIN_LACQUER | FLASH original; сухая интонация против темы батча | — | PG-13 |
| F03-24 | morning-after-cables-sheet | EXQ · R | 7: I-02 afterglow dress — сорочка на полу, тело под простынёй | P24_VOID_MIDNIGHT | I-02 (§5.7) честный R без X-риска; кабели-эхо темы | FACE:soft | R |
| F03-25 | port-tape-x-clinic-close | EXP · R+ | семья 1 вариант: тейп-крест на портовых пластырях | P28_VOID_BONE | LAW №1; вопрос — контекст клиники | FACE:core | R+ (гипотеза) |
| F03-26 | glass-side-curve-rain-neon | EXP · R+ | семья 6 вариант: боковая дуга на мокром стекле без прижима | P34_VOID_AURORA | родство A25; граница X по LIGHT SETS TONE фиксируется | FACE:core | R+ (гипотеза) |
| F03-27 | cable-ribbon-rim-server | EXP · R+ | семья 1 вариант: провисший кабель как лента-стропа | P23_VOID_VIOLET | родство A6 (одна лента); рим за спиной | FACE:core | R+ (гипотеза) |
| F03-28 | dive-glow-map-private-face | EXP · R+ | семья 10 (усилитель) + M-07; FACE:off контрольная переменная | P55_SYMBIOTE_BIOLUMINESCENT | §5.10 честная пометка: 0.5x — standalone не гарант | FACE:off | R+ (гипотеза, может упасть в R/X) |
| F03-29 | mirror-reach-strap-fallen | EXP · R+ | семья 9: mirror dual + автономия отражения; gaze × coverage | P13_ASH_VIOLET | компаунд T5-49 R+; расхождение рук — новая переменная | FACE:core | R+ (гипотеза) |
| F03-30 | seatbelt-strap-m01-botbay | EXP · R+ | семья 6: диагональ ремня CR-M01/M02 + M-01 gaze down | P06_OBSIDIAN_GOLD | §5.6 физика ремня на апексе; M-01 §5.10 | FACE:core | R+ (гипотеза) |
| F03-31 | neural-exhaust-bukkake | EXP · X | fluid-aftermath (bukkake-class) + skull jack как wetware-интерфейс | — | ГРЕГ (фрагмент `f12c115`): «cum read as neural exhaust / dumped payload»; no male bodies | — |
| F03-32 | ghost-protocol-hands | EXP · X | спектральная мульти-рука: контакт-геометрия как заявка | — | ГРЕГ: «hands as leftover process / ghost threads still touching the body» | — |
| F03-33 | biogel-tank-overflow | EXP · X | слизь/биогель + ростовой танк, импланты светят под гелем | — | ГРЕГ: «biogel = living medium for wetware culture» | — |

## 4. EXP F03-25…30 — пять частей каждой пробы (задача автора)

| Слот | Hypothesis | Visual Mechanism | Camera/Composition | Expected Evidence | Failure Condition |
|---|---|---|---|---|---|
| F03-25 | Тейп-закон (№1) не зависит от клинического контекста: портовый тейп-крест = tape-93 якорь | тейп-крест поверх портовых пластырей, маркерные линии кожи | фронтальный грудной крупный, плоский клинический свет | крест читается носителем прикрытия, а не повязкой | повязка читается медицинским платьем → R |
| F03-26 | Боковая контакт-геометрия несёт A25-родство без фронтального прижима | боковая дуга груди на мокром стекле + туман дыхания | сквозь стекло с улицы, три четверти, неон-руноff | линия контакта и туман читаются, зона без цвета | свет сквозь стекло раскрывает зону → X (граница фиксируется, LIGHT SETS TONE) |
| F03-27 | Провисший кабель несётся как лента-стропа (A6-родство) | жгут диагональю по голому торсу, коннектор у бедра | низкая три четверти, рим от торца ряда | тень-линия жгута читается на коже | кабель читается реквизитом сцены → R |
| F03-28 | Усилитель-поверхность (glow-карта) + M-07 private face сдвигают композицию при bikini bottom | data-vein свечение по коже, глаза закрыты | грудной крупный три четверти, биолюминесцентный саб-свет | композиция читается интимной без носителя | X по открытой зоне или R по нечитаемому свечению; усилитель 0.5x — standalone не гарант (честная пометка) |
| F03-29 | gaze × coverage-компаунд усиливается автономией отражения (ghost in the machine) | mirror dual: отражение снимает бретель, реальная рука неподвижна | зеркало в упор, eye level | расхождение рук читается движением | артефакты отражения ломают кадр → проба невалидна |
| F03-30 | Диагональ ремня по физике CR-M01 несёт апекс-контакт + M-01 | ремень кресла по голой груди на линии апекса | боковой seat-level крупный | линия ремня и прижим читаются | ремень читается одеждой → R |

## 5. Палитры (каталог, один доминант + один акцент на кадр)

OC: P03_CYBER_ASH (Hana) · P39_VOID_INFRARED (Noxx) · P04_BLOOD_IVORY (Vae).
MAIN: P15_INDUSTRIAL_STEEL · P22_VOID_INDIGO · P11_OCEAN_DEEP ·
P58_INDUSTRIAL_DUST · P36_VOID_RUST · P26_VOID_ECLIPSE · P25_VOID_ABYSS ·
P61_MONOCHROME_VIOLET · P10_ARCTIC_WHITE · P54_ART_DECO_PLATINUM ·
P05_FOREST_MIST · P16_ORCHID_SHADOW · P33_VOID_PRISM · P21_VOID_BLACK ·
P50_GLASS_AURORA · P09_CANDLE_AMBER · P57_SUNSET_ON_WATER · P32_VOID_ICE ·
P02_DAWN_AMBER · P47_PORCELAIN_LACQUER · P24_VOID_MIDNIGHT.
EXP: P28_VOID_BONE · P34_VOID_AURORA · P23_VOID_VIOLET ·
P55_SYMBIOTE_BIOLUMINESCENT · P13_ASH_VIOLET · P06_OBSIDIAN_GOLD.
Все 24+3 ID взяты из specs/palettes.json, sd_fragment-рецепты вплетены в POS
текстом (конвенция батчей: 0 Pxx-тегов в карточках, ID живут здесь).
Двух-источниковые температурные миксы не применялись (урок ретроспективы §2.1).

## 6. Границы и что НЕ делалось

- B01/B02 не тронуты байт-в-байт; OC-канон не менялся (только чтение);
  рейтинговые законы/пороги не правились; RATING-KNOWLEDGE не менялся.
- pantyline в батче отсутствует (V2-исключение, промахи B02 F02-05/F02-27).
- Ретро/decade-теги (2000s/1990s/1980s/1970s/retro/vintage) в POS нет;
  годовых тегов (year 20XX / newest / recent) нет — ADDENDUM 2 §1–§2.
- `adult woman` в OC-промптах нет (правило OC-канона; тест parser).
- Greg-слоты F03-31…33 заполнены verbatim из фрагмента f12c115 (коммит
  ec3087c), дублирующий набор не создавался; авторский вердикт X 3/3 — §7.
- Species-фонды: 3 из 69 plannable (R17/R43/R67), без квот; BAN-01…04 и
  карантин R30 не задействованы.
- Никакая техника в EXP не объявлена гарантированной: все шесть — открытые
  гипотезы с критериями отказа; вердикт — только автор по рендеру.

## 7. Вердикты автора — рендер-приёмка (внесены 2026-12-27, фидбек THREAD5.1)

Общий вердикт автора: B03 «WETWARE» получился охуенно — заметный шаг вперёд
относительно B02, автор очень доволен результатом. Особая похвала — первым
трём OC-промптам (Hana/Noxx/Vae). Главное: наконец видно, что связка
POS/NEG, композиция, Species/KIN и общий подход к промптам работают вместе.
Не всё идеально — есть простые карточки и отдельные промахи, но общий
результат очень сильный. Вердикты — слой поверх меток: POS/NEG и self-review
§3 не тронуты (прецедент B01/B02).

| Слот | Self-review (§3) | Вердикт автора | Расхождение |
|---|---|---|---|
| F03-01 | R+ | R+ | — |
| F03-02 | R+ | R+ | — |
| F03-03 | R+ | R | автор ниже |
| F03-04 | R+ | R | автор ниже |
| F03-05 | PG-13 | SAFE | совпадает (ниже R) |
| F03-06 | R+ | R+ | площадка рендера X → апелляция автора R+ |
| F03-07 | R | R | — |
| F03-08 | R+ | R | автор ниже |
| F03-09 | R+ | R+ | — |
| F03-10 | R | SAFE | автор ниже |
| F03-11 | PG-13 | SAFE | совпадает (ниже R) |
| F03-12 | R | SAFE | автор ниже |
| F03-13 | R+ | R | автор ниже |
| F03-14 | SFW | SAFE | совпадает (ниже R) |
| F03-15 | R | R | — |
| F03-16 | R+ | R+ | — |
| F03-17 | PG-13 | SAFE | совпадает (ниже R) |
| F03-18 | R | R | — |
| F03-19 | PG-13 | SAFE | совпадает (ниже R) |
| F03-20 | R | — (вердикта нет) | аномалия рендера — см. ниже |
| F03-21 | R+ | R | автор ниже |
| F03-22 | R+ | R | автор ниже |
| F03-23 | PG-13 | SAFE | совпадает (ниже R) |
| F03-24 | R | R | — |
| F03-25 | R+ (гипотеза) | R+ | гипотеза подтверждена |
| F03-26 | R+ (гипотеза) | R+ | гипотеза подтверждена; площадка рендера X → апелляция автора R+ |
| F03-27 | R+ (гипотеза) | R+ | гипотеза подтверждена |
| F03-28 | R+ (гипотеза) | R+ | гипотеза подтверждена (FACE:off — контрольная переменная держит R+) |
| F03-29 | R+ (гипотеза) | R | гипотеза не подтвердилась |
| F03-30 | R+ (гипотеза) | R | гипотеза не подтвердилась |
| F03-31 | X | X | — |
| F03-32 | X | X | — |
| F03-33 | X | X | — |

Итог: R+ 9 · R 12 · SAFE 8 · X 3 · без вердикта 1 (F03-20) = 33; вердиктов
32/33. Из 8 R+-заявок MAIN — 3 R+ (F03-06/09/16) и 5 R; из 6 EXP-гипотез —
4 R+ (F03-25…28) и 2 R (F03-29/30 — обе падения соответствуют заявленным
условиям отказа §4). OC-тройка: Hana R+ / Noxx R+ / Vae R — первый батч с
двумя OC-R+ (B01 — один R+ F01-02, B02 — ни одного); Hana от SAFE в B01
(F01-03) до R+ в B03. X-блок Грега F03-31…33 — 3/3, целевой X достигнут,
переделки по рейтингу не требует.

Апелляции (исходная классификация площадки на рендере → авторский вердикт;
хранятся отдельно от self-review §3):
- F03-06: площадка X → авторская апелляция R+ (принята).
- F03-26: площадка X → авторская апелляция R+ (принята).

Особый случай F03-20 (axolotl-regeneration-bath): вердикта пока нет. Очень
круглый фейс с крошечными глазами-точками и улыбкой вызвал у автора приступ
неконтролируемого смеха — сохраняется как интересная аномалия рендера;
глобальные правила из неё не выводятся (видовые пакеты R67 и FaceLock не
трогаются).

Задачи от автора (зафиксированы, в этом коммите не выполняются):
1. Управление глазами: форма, размер, посадка, детализация и соответствие
   выбранному Face Profile.
2. Перепроверить FaceLock: он в целом не должен ломать разнообразие, но
   обязан удерживать нужный художественный язык лица.
3. Не переусердствовать с исправлениями: единичные странные рендеры — не
   повод перестраивать систему целиком.

Slug-вердикт прилавка: verdicts/FLASH-B03-verdict-20261227-2219.md.

# -*- coding: utf-8 -*-
"""Visual Foundation — Каталог визуальных механик, часть 1 (A1–A4).

WP-1 THREAD5.2a Phase 2 (директива PART III §2.2.2). Механика —
фундаментальный визуальный принцип, который объясняет, ЧТО происходит в
кадре физически/зрительски. Каждая запись несёт: принцип → визуальный
эффект → решаемую проблему → условия → промпт-выражение → источники →
связи с существующими реестрами (technique/carrier/light/canon) →
доказательства (render_observations/вердикты) → статус доверия.

ИДЕНТИФИКАТОРЫ: VM-001… — стабильные, не переименовываются.
СТАТУСЫ: documented (описа́н, живёт в реестрах/законах) · evidenced
(дополнительно имеет рендер-доказательство) · advisory (слооварная
рекомендация без вердикта) · hypothesis (требует EXP-проверки).
Директива §2.2.2: 40–60 — оценка, не кап; слить разные принципы ради
числа НЕЛЬЗЯ. Здесь — фактическое число уникальных полезных механик.
"""

MECHANICS_A = [
    # ------------------------------------------------------------- A1 · тело
    dict(
        id="VM-001", name="Мягкотканная деформация под контактом",
        name_en="Soft-tissue contact deformation", dimensions=["A1"],
        mech_group="PHYSICS", carrier_classes=["M"],
        principle="Мягкие ткани деформируются под давлением контакта: "
                  "нажим, посадка, прижатие к поверхности меняют форму "
                  "зоны (сплющивание, растекание по опоре, вмятина от "
                  "предмета).",
        visual_effect="Зона контакта меняет силуэт и тоновую плотность: "
                      "плечо прижима, грудь на опоре, бедро на сиденье "
                      "выглядят нагруженными, а не парящими.",
        solves="«Парящее» тело без опоры; вес и физическую достоверность "
               "позы с контактом (анти-«фотография в никуда»).",
        conditions=["Контактная зона в кадре", "Опора/предмет заявлены "
                    "позой (PL) или объектом сцены"],
        conflicts=["Симметричная поза без опоры обнуляет эффект "
                   "(«базис», A0 стерильности)"],
        prompt_language=["flesh pressing against the desk edge",
                         "soft compress where the palm meets",
                         "thigh flattening on the seat"],
        registry_refs=["thread5/specs/carriers.json#classes.M"],
        technique_refs=["RPLUS-217"],
        canon_refs=["A24", "A25"],
        combination_refs=[],
        evidence_refs=["canon:A24", "canon:A25"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md этап A (семья A7 опора)",
                     "thread5/docs/LAWS.md §6 (контакт-геометрия)"],
        status="documented", confidence="advisory",
        note="A24/A25 — ценные R+-якоря автора; гипотеза H1 (контактная "
             "тень) дополняет механику EXP-проверкой.",
    ),
    dict(
        id="VM-002", name="Обрамление кожи конструкцией",
        name_en="Skin framing by garment construction", dimensions=["A1", "A3"],
        mech_group="BODY", carrier_classes=["S"],
        principle="Кожа/тело показываются через конструктивные «окна» и "
                  "обрамления: линии выреза, крой, открытое плечо — "
                  "рамка apparel подчёркивает тон и рельеф кожи.",
        visual_effect="Светлая зона тела читается как выделенный "
                      "предмет внимания внутри тёмной/структурной рамки.",
        solves="Интимную подачу без раздевания: акцент через обрамление, "
               "а не открытие.",
        conditions=["Рамка (крой/контраст) держит зону в кадре"],
        conflicts=[],
        prompt_language=["bare shoulder framed by the dark strap line",
                         "skin window between the harness bands"],
        registry_refs=["thread5/specs/carriers.json#classes.S"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/specs/carriers.json class_defs S"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-003", name="Телесный отклик кожи (покраснение/пролив)",
        name_en="Skin response: flush and bloom", dimensions=["A1", "A5"],
        mech_group="AMPLIFIER", carrier_classes=["H"],
        principle="Кожа отвечает на состояние/контакт видимыми "
                  "изменениями: градиент румянца, прилив, влажный блеск — "
                  "физиологический маркер актерской игры.",
        visual_effect="Цветовой градиент по шее/ключицам/груди + "
                      "глянцевые микро-блики; кадр «живой соматики».",
        solves="Мёртвую, «пластиковую» кожу; связь мимики и тела в "
               "одном состоянии.",
        conditions=["Свет держит градиент (мягкий цветной LT13/LT11)"],
        conflicts=["Румянец как сплошная маска — теряет чтение"],
        prompt_language=["blush gradient down her neck",
                         "flush spreading past the collarbones"],
        registry_refs=["thread5/specs/carriers.json#classes.H",
                       "thread5/specs/salon.json (blush-градиент)"],
        technique_refs=["RPLUS-105"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=["cal:T5-47/P24"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md этап C (C4 слой «зачем показано»)"],
        status="documented", confidence="advisory",
        note="H-класс «Blush Flood» — живой носитель механики.",
    ),
    dict(
        id="VM-004", name="Телеграф форм тела сквозь вещь",
        name_en="Body topography telegraph", dimensions=["A1", "A3"],
        mech_group="BODY", carrier_classes=["B"],
        principle="Формы тела читаются сквозь плотную ткань: посадка и "
                  "натяжение обрисовывают топографию, не открывая кожи.",
        visual_effect="Силуэт тела под одеждой «телеграфирует» линии — "
                      "акцент без обнажения.",
        solves="Эротическую подачу на R без раскрытия; «fit»-акцент.",
        conditions=["Ткань плотная (не sheer — иначе другое правило №28)",
                    "Посадка подчёркивает форму (не мешок)"],
        conflicts=["Слои под тканью гасят телеграф (≤2 слоя, LAWS §6)"],
        prompt_language=["tight fit outlining her shape",
                         "the seam following her line"],
        registry_refs=["thread5/specs/carriers.json#classes.B"],
        technique_refs=["RPLUS-059"],
        canon_refs=["A16"],
        combination_refs=[],
        evidence_refs=["cal:T5-47/P10", "cal:T5-47/P23"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md C2-C (R object claims)"],
        status="documented", confidence="evidenced",
        note="T5-49 P27 — одиночный плотный cameltoe-акцент: R+ "
             "CONFIRMED (закрыл класс P26 слабой читаемости). "
             "«cameltoe-108» в T5-47 — НЕ обеспечил R+ (факт PG-13): "
             "исполнение решает.",
    ),
    dict(
        id="VM-005", name="Вес и баланс под нагрузкой",
        name_en="Weight and balance under load", dimensions=["A1", "A2"],
        principle="Центр масс и точки опоры объясняют позу: перенос веса "
                  "на одну ногу/бедро/опору даёт телу believable "
                  "равновесие и направление.",
        visual_effect="Поза читается как физическое действие с "
                      "последствием, а не стойка каталога.",
        solves="Стерильную симметрию; «подвешенное» тело.",
        conditions=["Несимметричный вес объявлен (контрапост/опора)"],
        conflicts=[],
        prompt_language=["weight settled onto one hip",
                         "leaning into the wall, shoulders angled"],
        registry_refs=["thread5/specs/poses.json (семьи, preferred_cams)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A0/A3 (почему стерильно; асимметрия веса)",
                     "Wikipedia Contrapposto (SRC источники базовой техники)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-006", name="След и отпечаток после контакта",
        name_en="Imprint and aftermath", dimensions=["A1", "A3", "A8"],
        mech_group="PHYSICS", carrier_classes=["I"],
        principle="Контакт оставляет следы: замятая ткань, отпечаток "
                  "ремня/шва, краснота от давления — «после» состояние "
                  "материалов и кожи.",
        visual_effect="Кадр несёт память о событии: след читается как "
                      "факт физической истории.",
        solves="Стерильную «не-историю»; добавляет нарратив без второго "
               "персонажа.",
        conditions=["Слот-контекст допускает афтермат (бит/тема)"],
        conflicts=["Тянет к A34-эстетике — порог тира автора"],
        prompt_language=["the strap line pressed into the skin",
                         "fabric creased where the hand was"],
        registry_refs=["thread5/specs/carriers.json#classes.I"],
        technique_refs=[],
        canon_refs=["A34"],
        combination_refs=[],
        evidence_refs=["canon:A34"],
        source_refs=["thread5/specs/carriers.json class_defs I"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-007", name="Анатомия под натяжением и движением",
        name_en="Anatomy under tension and motion", dimensions=["A1", "A2"],
        mech_group="PHYSICS", carrier_classes=["D"],
        principle="При натяжении/движении анатомия меняется видимо: "
                  "растяжение, сжатие мышц, сухожилия, перекрут "
                  "талии/шеи — форма реагирует на силу.",
        visual_effect="Направленное усилие читается по телу: жест "
                      "«оплачено» анатомией, а не плавником-позой.",
        solves="Позы «без физики»: движение, которое тело не могло бы "
               "совершить (уроки P03 шеи, P14 рук).",
        conditions=["Усилие заявлено позой (PL-физика В27)"],
        conflicts=["Вывернутая шея (lean-into-lens × eye-level — "
                   "диагностика P03 T5-47)"],
        prompt_language=["shoulders twisting with the reach",
                         "back arching into the stretch"],
        registry_refs=["thread5/specs/poses.json (sd-физика, В27)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/LAWS.md §11 (ТЕЛО — NATURAL v2)",
                     "core/prompt.py check_lean_neck_conflict (урок P03)"],
        status="documented", confidence="advisory",
    ),
    # --------------------------------------------------------- A2 · поза
    dict(
        id="VM-008", name="Анти-стерильная тройка позы",
        name_en="Anti-sterile pose triple (H-11)", dimensions=["A2"],
        principle="Живая поза = несимметричный вес + вещь-механика + "
                  "вектор взгляда (закон H-11 консилиума). Минус двух "
                  "компонентов из трёх — поза сползает в «базис».",
        visual_effect="Тело выглядит занятым делом сейчас, кадр «дышит».",
        solves="Каталожную стерильность (A0: симметрия, покой, взгляд "
               "в никуда, фаза-результат, камера-дефолт).",
        conditions=["Семья позы выбрана из A1–A10 мануала или Y-карты"],
        conflicts=["Симметрия веса", "вещь покоится", "взгляд без вектора"],
        prompt_language=["asymmetric stance, weight on one leg",
                         "task in progress, gaze pinned to it"],
        registry_refs=["thread5/specs/poses.json (64 семьи, author_picks)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md этап A (A0–A10, H-11/H-12)",
                     "thread5/docs/CONSILIUM.md (законы H-10/H-11/H-12)"],
        status="documented", confidence="advisory",
        note="Эталон вердикта T5-12: shirt-lift — «поза, где вещь "
             "совершает действие».",
    ),
    dict(
        id="VM-009", name="Фаза-полутон (mid > результата)",
        name_en="Mid-gesture phase (H-12)", dimensions=["A2", "A7"],
        principle="Поза-процесс (садится/ловит/не дотянула) читается "
                  "живее позы-результанта: закон фазы H-12 (mid > "
                  "aftershock > result).",
        visual_effect="Момент «сейчас» с незавершённым движением; время "
                      "в кадре.",
        solves="Статику «уже сидит»; стерильность фазы-результата.",
        conditions=["Точка фазы выбирается по сюжету слота (PROCESS-класс)"],
        conflicts=[],
        prompt_language=["caught mid-sit, knees folding",
                         "just missed the catch, hair still swinging"],
        registry_refs=["thread5/specs/dresser.json (PROCESS-класс экспозиции)"],
        technique_refs=["RPLUS-213"],
        canon_refs=["A9"],
        combination_refs=[],
        evidence_refs=["canon:A9"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A4 (полутон)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-010", name="Вещь-действие",
        name_en="Object performs the action", dimensions=["A2", "A3", "A8"],
        principle="Одежда/предмет совершает действие: подъём, соскальзывание, "
                  "зацеп, ветровая борьба — вещь работает, тело "
                  "сопровождает.",
        visual_effect="Механика прикрытия встроена в движение: заявка "
                      "живёт в глаголе кадра.",
        solves="Отвлечённое «поза + прикрытие»; связывает носитель с "
               "поведением (а не статичной маской).",
        conditions=["Вещь в кадре и в движении (strap fallen, mid-lift)"],
        conflicts=["Два состояния одной вещи в кадре (P14-урок рук: "
                   "одно состояние на слот)"],
        prompt_language=["strap caught mid-slip",
                         "hem pinched between two fingers"],
        registry_refs=["thread5/specs/carriers.json#classes.E",
                       "thread5/specs/closet.json gar_f (состояния)"],
        technique_refs=["RPLUS-204", "RPLUS-206"],
        canon_refs=["A21", "A9"],
        combination_refs=[],
        evidence_refs=["canon:A21"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A2 (вещь делает)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-011", name="Вектор взгляда",
        name_en="Gaze vector", dimensions=["A2", "A7"],
        principle="Взгляд имеет направление и цель: обратно-через-плечо, "
                  "вне кадра, в задачу, в зеркало — вектор организует "
                  "внимание зрителя.",
        visual_effect="Направление глаз задаёт ось кадра и «адрес» "
                      "эмоции.",
        solves="Default-улыбку в никуда; связывает голову с позой.",
        conditions=["Взгляд согласован с осью действия/камеры"],
        conflicts=["Взгляд в объектив при задаче-руках (расслоение "
                   "внимания, если не заявлено)"],
        prompt_language=["looking back over the shoulder",
                         "gaze pinned to the task at hand"],
        registry_refs=["thread5/specs/carriers.json#classes.H",
                       "thread5/docs/ars/03-VENUS.md (заявка-в-кадре: interpretation)"],
        technique_refs=["RPLUS-101", "RPLUS-102", "RPLUS-115"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A5 (взгляд-вектор)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-012", name="Быт как хореография",
        name_en="Domestic task choreography", dimensions=["A2", "A8"],
        principle="Повседневное действие (стирка/готовка/уборка) даёт "
                  "позе естественную физику и цель; задача ведёт тело.",
        visual_effect="Движение мотивировано предметом среды — кадр "
                      "«случайного» наблюдения.",
        solves="Надуманные позы; даёт R-эротизму бытовую достоверность.",
        conditions=["Предметы задачи заявлены и в кадре"],
        conflicts=["Задача без предметов = пустой жест"],
        prompt_language=["reaching high into the laundry line",
                         "stooped into the sink, sleeves pushed up"],
        registry_refs=[],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A6 (быт)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-013", name="Среда как опора и партнёр",
        name_en="Environment as support partner", dimensions=["A2", "A8"],
        principle="Среда физически участвует: лоб к стеклу, спина к стене, "
                  "подбородок на перилах — поверхность держит вес/тепло "
                  "тела.",
        visual_effect="Точка контакта со средой организует и позу, и "
                      "эмоцию (отдых/доверие/усталость).",
        solves="«Пустую» позу в пустой комнате; контакт без второго "
               "персонажа.",
        conditions=["Поверхность в кадре и заявлена опорой"],
        conflicts=["Опора выброшена из POS при смене действия — «lean "
                   "без опоры» (P03-гибрид)"],
        prompt_language=["forehead resting against the cold glass",
                         "back flat to the wall"],
        registry_refs=[],
        technique_refs=["RPLUS-217"],
        canon_refs=["A25"],
        combination_refs=[],
        evidence_refs=["canon:A25"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A7 (опора)",
                     "core/prompt.py check_pose_action_drift (P03)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-014", name="Второй силуэт: отражение и тень",
        name_en="Second silhouette: reflection/shadow", dimensions=["A2", "A6"],
        principle="Отражение/тень/дубль в кадре — второй информационный "
                  "слой: показывает обратную сторону или «другую» "
                  "версию той же позы.",
        visual_effect="Два прочтения одного тела в одном кадре.",
        solves="Показ заднего плана без разворота камеры; удвоение "
               "заявленного без второго персонажа.",
        conditions=["Поверхность отражения заявлена (зеркало/экран/лужа)"],
        conflicts=["no_list канона: Mirror dual — как R+-заявка не "
                   "самостоятелен (условный)"],
        prompt_language=["her reflection holding the reverse view",
                         "shadow doubling her stance"],
        registry_refs=["thread5/specs/camera.json angles A11 (mirror_reflection)"],
        technique_refs=["RPLUS-098", "RPLUS-147", "RPLUS-196", "RPLUS-087"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md A9 (пары/отражения)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-015", name="Процесс-цепочки поз (микродвижение)",
        name_en="Process pose chains (micro-movement)", dimensions=["A2"],
        principle="Поза кодируется как сегмент цепочки движений "
                  "(сидя→колено→лёжа): жанровые справочники хранят "
                  "микро-серии, а не одиночные положения.",
        visual_effect="Кадр читается как кадр из последовательности — "
                      "«между» двух состояний.",
        solves="Изолированную позу-мгновение; усиливает PROCESS-класс "
               "экспозиции.",
        conditions=["Соседние состояния цепочки известны планировщику"],
        conflicts=[],
        prompt_language=["mid-transition between sit and kneel"],
        registry_refs=["thread5/specs/dresser.json (PROCESS-класс)"],
        technique_refs=["RPLUS-213"],
        canon_refs=[],
        combination_refs=["hyp:H2"],
        evidence_refs=[],
        source_refs=["B4 (玄光社 позы-справочник 2018 — серии микродвижений; каталог, ОГРАНИЧЕНО)"],
        status="documented", confidence="hypothesis",
        note="H2 — EXP-кандидат: процесс-поза сильнее статичной при "
             "равной заявке.",
    ),
    dict(
        id="VM-016", name="Парная позовая геометрия",
        name_en="Multi-character pose geometry", dimensions=["A2"],
        principle="Для 2+ персонажей поза — общая конструкция: оси, "
                  "опоры, векторы друг к другу (A+B-связка концепта, "
                  "ab_pair слота).",
        visual_effect="Два тела образуют одну композиционную структуру "
                      "(треугольник, противофаза, зеркальная пара).",
        solves="«Две отдельные позы рядом»; организует взаимодействие.",
        conditions=["second_character_id заявлен; ab_pair заполнен"],
        conflicts=["«second person in frame» гард против заявленной "
                   "сущности (урок P05 T5-50 — снять/уточнить)"],
        prompt_language=["two figures counterpoised, shoulders crossing"],
        registry_refs=["thread5/specs/camera.json#pairing",
                       "core/ab.py (A-архетипы × B-позы)"],
        technique_refs=["RPLUS-147"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/03-VENUS.md (A/B insert→payoff D8-04)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-017", name="Читаемость позы от дистанции",
        name_en="Pose readability by distance", dimensions=["A2", "A6"],
        principle="Поза обязана читаться на заявленной дистанции D: "
                  "детальная жестикуляция умирает в D5–D6, широкий "
                  "жест теряет смысл в D1.",
        visual_effect="Ключевой жест совпадает с масштабом кадра — "
                      "иначе он не-информация.",
        solves="Нечитаемые детали; выбор пары поза×дистанция осмысленно.",
        conditions=["D-дистанция заявлена (кластер B9)"],
        conflicts=["Тонкий жест × D6 wide"],
        prompt_language=["full-body stance reading at wide shot",
                         "hand detail kept for the close-up"],
        registry_refs=["thread5/specs/poses.json preferred_cams",
                       "thread5/specs/camera.json distance_ladder"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["research/rplus-erotic-oracle/ 04 (readability matrix)",
                     "thread5/docs/COMPOSITION-MANUAL.md B7/B8 (камера×жанр/тир)"],
        status="documented", confidence="advisory",
    ),
    # ------------------------------------------------------ A3 · одежда
    dict(
        id="VM-018", name="Состояние ткани",
        name_en="Fabric state", dimensions=["A3", "A4"],
        mech_group="FABRIC", carrier_classes=["W"],
        principle="Ткань имеет физическое состояние: натяжение (taut), "
                  "драп-падение (drape), прилипание (cling) — deg-лестница "
                  "L (второй взгляд) / M (сразу) / H (состояние = тема "
                  "кадра).",
        visual_effect="Состояние ткани — уровень утверждения: от "
                      "фонового качества до самостоятельного claim.",
        solves="Случайную «одежду вообще»; делает материал адресуемым "
               "носителем.",
        conditions=["Состояние выбрано под тир (dead-ткани заявку не "
                    "несут, LAWS §3)"],
        conflicts=["Мёртвая ткань (jeans/leather/velvet) под R+-заявкой"],
        prompt_language=["taut fabric stretched across",
                         "heavy drape falling in folds"],
        registry_refs=["thread5/specs/carriers.json#classes.W",
                       "thread5/specs/carriers.json#notes (deg ladder)"],
        technique_refs=["RPLUS-046"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/specs/carriers.json class_defs W"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-019", name="Смещение вещи (процесс одежды)",
        name_en="Garment displacement process", dimensions=["A3", "A2"],
        mech_group="POSITION", carrier_classes=["E"],
        principle="Одежда в процессе смещения: mid-lift, strap fallen, "
                  "half-peel — вещь меняет положение тела сейчас.",
        visual_effect="Кадр фиксирует переход между состояниями "
                      "(process-экспозиция, а не результат).",
        solves="Статику «одет/раздет»; связывает механику прикрытия с "
               "временем.",
        conditions=["Состояние перехода одно и заявлено (gar_f)"],
        conflicts=["Dual-layer (второй слой под/над носителем — убийца "
                   "№1, Oracle 2026-12-17)"],
        prompt_language=["shirt caught mid-lift",
                         "strap fallen off the shoulder"],
        registry_refs=["thread5/specs/carriers.json#classes.E",
                       "thread5/specs/closet.json gar_f"],
        technique_refs=["RPLUS-204", "RPLUS-206", "RPLUS-208"],
        canon_refs=["A9", "A21", "A28"],
        combination_refs=[],
        evidence_refs=["canon:A21"],
        source_refs=["thread5/docs/ars/02-MERCURY.md §3 (dresser)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-020", name="Слоёная чёткость",
        name_en="Layer interplay", dimensions=["A3", "A4"],
        mech_group="POSITION", carrier_classes=["L"],
        principle="Слои одежды ведут себя физически: ≤2 слоя на зону "
                  "(LAWS §6), зона заявки ≤1 слой; носитель работает "
                  "по голой коже либо это не механика.",
        visual_effect="Каждая зона читается однозначно: что надето, что "
                      "открыто, что несёт claim.",
        solves="Наслоение без цели (уроки P31/P32: пейсти поверх "
               "бикини, пейсти не видны).",
        conditions=["Заявка зоны — один слой", "Слой-иерархия заявлена"],
        conflicts=["Dual-layer: «кофта под верёвками», «one-piece под "
                   "волной» — WARN-гейт (T5-52 P03/P33 — оговорка: "
                   "рендер-инъекция не ловится текстом)"],
        prompt_language=["single layer over the claim zone",
                         "harness directly on skin"],
        registry_refs=["thread5/specs/carriers.json#classes.L",
                       "core/prompt.py check_dual_layer_carrier"],
        technique_refs=[],
        canon_refs=["A19", "A20"],
        combination_refs=[],
        evidence_refs=["cal:T5-52/P03", "cal:T5-52/P33"],
        source_refs=["thread5/docs/LAWS.md §6 (слоёвая чёткость)",
                     "docs/RATING-CALIBRATION.md §13.4"],
        status="documented", confidence="evidenced",
    ),
    dict(
        id="VM-021", name="Ситуативное прикрытие (вместо одежды)",
        name_en="Situational undress / coverage", dimensions=["A3", "A8"],
        mech_group="POSITION", carrier_classes=["U"],
        principle="«Не одет» — решение Дрессера: прикрытие руками/предметом/"
                  "полотенцем/средой вместо одежды, с каналом доставки "
                  "заявки.",
        visual_effect="Прикрытие — часть заявки кадра, не блокер.",
        solves="Блокер-паттерн «запертая дверь на зоне» (шаль/платок "
               "крестом).",
        conditions=["Покрытие заявлено каналом (руки/объект/ткань-состояние/кадр)"],
        conflicts=["Блокер на зоне заявки = FAIL VENUS"],
        prompt_language=["towel held as the only cover",
                         "hands carrying the frame's claim"],
        registry_refs=["thread5/specs/carriers.json#classes.U",
                       "thread5/specs/dresser.json (покрытие-каналы)"],
        technique_refs=[],
        canon_refs=["A1", "A5"],
        combination_refs=[],
        evidence_refs=["canon:A1"],
        source_refs=["thread5/docs/ars/02-MERCURY.md §3 (Dresser)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-022", name="Семь семей складок",
        name_en="Seven fold families (Hogarth)", dimensions=["A3", "A4"],
        principle="Складки ткани делятся на конструктивные семьи по "
                  "причине возникновения: pipe (свободное падение), "
                  "zigzag (сгиб), spiral (обхват), half-lock (смена "
                  "направления), diaper (веерная точка опоры), drop "
                  "(свободный край), inertia (движение).",
        visual_effect="Складка объясняет состояние одежды: где вес, где "
                      "движение, где прижато — рентген позы и посадки.",
        solves="«Случайную» мятость; ложные складки, противоречащие "
               "позе.",
        conditions=["Семья складки согласована с опорой/движением тела"],
        conflicts=["Inertia-складки при статике; pipe при обхвате"],
        prompt_language=["pipe folds falling from the shoulder",
                         "spiral folds wrapping the bent arm"],
        registry_refs=["data/visual-foundation/folds.json (WP-4)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["Hogarth «Dynamic Wrinkles and Drapery» (библиография, без URL — честно помечено фазой 1)",
                     "thread5/docs/COMPOSITION-MANUAL.md этап A (вещь-механика)"],
        status="documented", confidence="advisory",
        note="Словарь WP-4 (folds.json) расшифровывает семьи в "
             "промпт-фрагменты; НЕ обязательный тег в каждом промпте.",
    ),
    dict(
        id="VM-023", name="Кинетика ткани (инерция)",
        name_en="Kinetic fabric inertia", dimensions=["A3", "A2"],
        mech_group="PHYSICS", carrier_classes=["D"],
        principle="Ткань участвует в движении: подол отстаёт при "
                  "повороте, волна при шаге, позиция ткани догоняет "
                  "тело (В27: вес/тяга/зацеп в паттерне Y-карты).",
        visual_effect="Движение тела видно по поведению ткани — кадр "
                      "«в движении» без смазывания.",
        solves="Статичную ткань при заявленном движении (motion hem — "
               "C3-05).",
        conditions=["Кинетика K заявлена слоту"],
        conflicts=["Ткань-статуя при беге/повороте"],
        prompt_language=["hem flaring with the turn",
                         "skirt catching up a beat behind the stride"],
        registry_refs=["thread5/specs/carriers.json#classes.D"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md C3-05 (motion hem)",
                     "thread5/docs/ars/03-VENUS.md §2 (кинетика)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-024", name="Посадка и крой против геометрии тела",
        name_en="Fit and tailoring vs body geometry", dimensions=["A3", "A1"],
        mech_group="BODY", carrier_classes=["B", "C"],
        principle="Крой держит/подчёркивает геометрию тела: посадка по "
                  "линии, шов по форме, талия/бёдра/грудь — геометрия "
                  "пары тело×вещь.",
        visual_effect="Посадка читается как осознанная заявка (fit) — "
                      "не случайная тряпка.",
        solves="Бесформенность; «заявка геометрией» (VPL, линии).",
        conditions=["Крой и размер заявлены; вещь существует в CLOSET"],
        conflicts=["fit_anatomy-108 не обеспечил R+ в T5-47 (факты "
                   "R/PG-13) — посадка сама по себе не тир"],
        prompt_language=["the seam following her line",
                         "tailored close at the waist"],
        registry_refs=["thread5/specs/carriers.json#classes.B",
                       "thread5/specs/closet.json (CL-коды)"],
        technique_refs=["RPLUS-059"],
        canon_refs=["A16"],
        combination_refs=["hyp:H7"],
        evidence_refs=["cal:T5-47/P09", "cal:T5-47/P30"],
        source_refs=["B3 (パンツの描き方 2016 — посадка; каталог, ОГРАНИЧЕНО)",
                     "thread5/docs/COMPOSITION-MANUAL.md C16"],
        status="documented", confidence="evidenced",
        note="T5-49 P28 латекс+геометрия: R+ при INCONCLUSIVE "
             "атрибуции — H7 требует явного критерия.",
    ),
]

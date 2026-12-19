# -*- coding: utf-8 -*-
"""Visual Foundation — Фундаментальные словари (WP-4, директива PART V §2.3).

Восемь+ словарных гэпов фазы 1 (Док 1 §10), каждый — в свою структуру,
реиспользуя канонические реестры (thread5/specs — READ ONLY, только
ссылки; источники строк — тут):

1. folds.json        — 7 семей складок (Hogarth)
2. material-light.json — материалы × поведение под светом
3. skin.json         — кожа/SSS/поверхность (механики vs стилистика)
4. crop-framing.json — кроп/рамка: семьи, совместимость, совместимость
                       с D×A и носителем
5. expression.json   — мимика до-ahegao (torogao-семья)
6. contact-mechanics.json — мягкотканный контакт/опоры/предметы
7. dictionaries.json — процесс-позы, парные позы, локальные цветовые
                       акценты (смешанные малые словари)
"""

FOLDS = [
    dict(id="FOLD-PIPE", name="Pipe / свободное падение", family="pipe",
         cause="Ткань висит свободно от точки опоры под действием "
               "гравитации, без изломов.",
         visual="Вертикальные параллельные трубки-складки от плеча/пояса "
                 "вниз; полускрытая поверхность.",
         where="юбка в статике, палантин, свободный рукав",
         prompt="pipe folds falling from the shoulder line",
         conflicts=["На согнутых участках (там spiral/half-lock)"],
         mechanic="VM-022"),
    dict(id="FOLD-ZIGZAG", name="Zigzag / сгиб", family="zigzag",
         cause="Ткань сгибается через объём (сустав/изгиб) и меняет "
               "направление туда-обратно.",
         visual="Зигзагообразные изломы на локтях/коленях; внутренняя "
                "сторона — впадины.",
         where="рукав на согнутой руке, брюки сидя, ткань на сгибе",
         prompt="zigzag creases at the bent elbow",
         conflicts=[],
         mechanic="VM-022"),
    dict(id="FOLD-SPIRAL", name="Spiral / обхват", family="spiral",
         cause="Ткань обхватывает цилиндрическую форму (рука/нога/торс) "
               "и закручивается по ней.",
         visual="Диагональные витки, подчёркивающие объём конечности.",
         where="рукав выше локтя, легинсы на бедре, корсетный обхват",
         prompt="spiral folds wrapping the forearm",
         conflicts=[],
         mechanic="VM-022"),
    dict(id="FOLD-HALF-LOCK", name="Half-lock / смена направления",
         family="half-lock",
         cause="Складка меняет курс на преграде или точке "
               "натяжения: направление folds «запирается» наполовину.",
         visual="Резкий поворот складки у преграды; неупорядоченные "
                "углы на стыке натяжения.",
         where="ткань у пояса, у пряжки, у входа в карман",
         prompt="half-lock fold snapping at the waistband",
         conflicts=[],
         mechanic="VM-022"),
    dict(id="FOLD-DIAPER", name="Diaper / веер из точки",
         family="diaper",
         cause="Ткань натянута между двумя опорами и провисает — "
               "веерные радиальные складки из точки провисания.",
         visual="Радиальный веер между опорами (плечи/бёдра/расправленные "
                "руки).",
         where="платок на плечах, ткань между разведёнными руками, "
               "палантин",
         prompt="radiating diaper folds between the anchored points",
         conflicts=[],
         mechanic="VM-022"),
    dict(id="FOLD-DROP", name="Drop / свободный край", family="drop",
         cause="Край ткани падает с последней опоры в воздух: складки "
               "стартуют от края и растворяются.",
         visual="Свисающий край с короткими складками-струями; "
                "нижний периметр «живой».",
         where="край юбки, шарф-конец, полотенце с плеча",
         prompt="drop folds dissolving off the hem's edge",
         conflicts=[],
         mechanic="VM-022"),
    dict(id="FOLD-INERTIA", name="Inertia / движение", family="inertia",
         cause="Ткань в движении отстаёт/опережит тело: складки "
               "направлены против ускорения.",
         visual="Складки-флаги в сторону, противоположную движению; "
                "мгновение динамики.",
         where="поворот, шаг, порыв, взмах",
         prompt="inertia folds streaming behind the turn",
         conflicts=["При статике — ложь материала (см. VM-023)"],
         mechanic="VM-023"),
]

MATERIAL_LIGHT = [
    dict(id="ML-COTTON", name="Хлопок/материя плетения", material="cotton",
         roughness="высокая", specular="мягкий широкий", transmission="нет",
         wet_response="потемнение + лёгкое прилипание, fold-рельеф "
                      "усиливается", rim="короткая бархатная кромка",
         best_lights=["LT05", "LT08", "LT11"],
         prompt="matte weave swallowing the light, soft diffuse shading",
         mechanic="VM-025"),
    dict(id="ML-SILK", name="Шёлк/сатин", material="silk/satin",
         roughness="низкая", specular="узкий длинный блик-полоса, "
                   "сдвигается с углом",
         transmission="частичная лёгкая", wet_response="глубокое "
                    "потемнение + глянец",
         rim="яркая тонкая линия", best_lights=["LT02", "LT05", "LT12"],
         prompt="satin highlight sliding along the fold",
         mechanic="VM-025"),
    dict(id="ML-SHEER", name="Прозрачная вуаль/шифон", material="sheer",
         roughness="низкая", specular="софт", transmission="высокая "
                   "сквозная (градиенты плотности)",
         wet_response="практически исчезает/слипается",
         rim="свечение по кромке при контровом", best_lights=["LT03", "LT02"],
         prompt="thin fabric glowing where light passes through",
         mechanic="VM-026",
         note="Закон №28: сквозь-ткань как X-доставка; анти-монополия "
              "core4_law §4G."),
    dict(id="ML-LATEX", name="Латекс/глянец", material="latex",
         roughness="минимальная", specular="жёсткие зеркальные полосы-"
                   "экструзии по форме",
         transmission="нет", wet_response="блик усиливается, тело "
                      "«сквозь» не видно",
         rim="полная кромка-контур", best_lights=["LT02", "LT12"],
         prompt="glossy second-skin with hard reflected strips",
         mechanic="VM-028",
         evidence=["cal:T5-52/P29"]),
    dict(id="ML-LEATHER", name="Кожа выделанная", material="leather",
         roughness="средняя с порами", specular="средний тёплый блик",
         transmission="нет", wet_response="пятна-затемнения и глянец "
                      "лужиц",
         rim="жирная тёплая кромка", best_lights=["LT01", "LT04"],
         prompt="leather sheen with pores visible under raking light",
         mechanic="VM-025",
         note="LAWS §3: мёртвая ткань для R+-заявки — как носитель "
              "прикрытия слаба; оправдана стилистически."),
    dict(id="ML-KNIT", name="Трикотаж/вязь", material="knit",
         roughness="фактурная петля", specular="нет (матовый)",
         transmission="нет", wet_response="обвисание + потемнение "
                      "петель",
         rim="зубчатая кромка", best_lights=["LT05", "LT07"],
         prompt="chunky knit texture with shadow in every stitch",
         mechanic="VM-025"),
    dict(id="ML-MESH", name="Сетка/перфорация", material="mesh/net",
         roughness="структурная", specular="точечные блики на узлах",
         transmission="высокая дискретная (сквозь дыры — кожа)",
         wet_response="узлы темнеют, кожа под ними блестит",
         rim="рифлёная кромка из узлов", best_lights=["LT02", "LT11"],
         prompt="open-weave mesh, skin visible through the grid",
         mechanic="VM-026",
         evidence=["cal:T5-52/P25"]),
    dict(id="ML-METAL", name="Металл/фурнитура", material="metal",
         roughness="полированная/матовая (два режима)",
         specular="зеркальный экструзионный (форма отражает окружение)",
         transmission="нет", wet_response="без изменений, блик "
                      "усиливается",
         rim="двойной контур (кромка + отражение)",
         best_lights=["LT04", "LT09"],
         prompt="polished hardware catching the room's reflection",
         mechanic="VM-025"),
    dict(id="ML-GLASS", name="Стекло/прозрачные предметы", material="glass",
         roughness="нулевая", specular="двухгранный, с преломлением "
                   "краёв",
         transmission="полная с рефракцией", wet_response="потёки и "
                      "дисторсия за каплями",
         rim="тонкий сверкающий контур",
         best_lights=["LT02", "LT10"],
         prompt="glass edge refracting the light behind it",
         mechanic="VM-025",
         note="Для сцены/предметов; контакт тела×стекло — VM-013/канон A25."),
    dict(id="ML-WETFABRIC", name="Мокрая ткань (состояние)", material="wet fabric",
         roughness="падает", specular="пятна-зеркала в местах "
                   "прилипания",
         transmission="локальная (где тонко)", wet_response="— "
                      "(это состояние, не материал)",
         rim="мокрая кромка-пунктир",
         best_lights=["LT03", "LT11"],
         prompt="plastered fabric, heavy folds, darker where it clings",
         mechanic="VM-027", evidence=["canon:A10"],
         note="H9: описывается поведением (plastered/heavy folds) без "
              "слова «wet» в тегах сцены — слово можно, физика "
              "обязательна."),
    dict(id="ML-SKIN-SURFACE", name="Кожа человека (поверхность)",
         material="skin",
         roughness="микро-рельеф с вариацией", specular="широкий "
                   "мягкий + узкие блики на выступах",
         transmission="подповерхностная (SSS — см. skin.json)",
         wet_response="равномерный глянец + капли-линзы",
         rim="мягкая светящаяся кромка (Fresnel ~edge glow)",
         best_lights=["LT05", "LT11", "LT13"],
         prompt="soft skin sheen, subsurface warmth at the edges",
         mechanic="VM-003",
         note="Механики кожи отдельно — skin.json (SSS/temperature)."),
]

SKIN = [
    dict(id="SKIN-SSS", name="Подповерхностное рассеяние (SSS)",
         principle="Свет входит в кожу и рассеивается под поверхностью: "
                   "тёплое свечение на тонких зонах (уха, пальцы, "
                   "мочка, край груди) при контровом/скользящем свете.",
         visual="Тонкие места «светятся изнутри» тёплым; плотные — "
                "ровный тон.",
         prompt="translucent warmth at the ear's edge, light passing "
                "just under the skin",
         conditions=["Свет за/сбоку (LT02/LT05)", "Тонкая зона в кадре"],
         mechanic="VM-003", dimension="A1"),
    dict(id="SKIN-TEMP", name="Температурный градиент кожи",
         principle="Кровоток рисует карту температуры: горячие зоны "
                   "краснее (щеки/грудь/уши), холодные — синеватые "
                   "(колени/локти/кончики).",
         visual="Живой тон вместо равномерной «резины».",
         prompt="warmth blooming at her chest, cooler tones at the knees",
         conditions=["Крупный план (D1–D3)"],
         mechanic="VM-003", dimension="A1"),
    dict(id="SKIN-TEXTURE", name="Микрорельеф поверхности",
         principle="Кожа имеет рельеф (поры/волосяной след/лык): при "
                   "скользящем свете — видима текстура, при фронтальном "
                   "— нет.",
         visual="Тактильная достоверность в крупных планах.",
         prompt="skin texture visible under the raking light",
         conditions=["Raking light (LT01)", "D1–D2 дистанция"],
         mechanic="VM-003", dimension="A1"),
    dict(id="SKIN-CONTACT-SHADOW", name="Контактная тень",
         principle="В месте касания (палец/ремень/опора) тень "
                   "затягивается и углубляется — AO/контактная тень "
                   "продаёт вес и мягкость.",
         visual="Тёмный обводок вокруг точки контакта; «мягкость» "
                "читается без деталей.",
         prompt="deep contact shadow where the strap meets the skin",
         conditions=["Свет сбоку от контакта"],
         mechanic="VM-001", dimension="A1",
         hypothesis="hyp:H1 (контактная тень продаёт мягкость — "
                    "EXP-кандидат)"),
    dict(id="SKIN-TONAL-TRANS", name="Тональные переходы формы",
         principle="Форма тела читается градиентами тона: terminator "
                   "(граница света/тени) идёт по объёму, core-shadow "
                   "держит округлость, reflected light возвращает дно "
                   "тени.",
         visual="Объём без контура; скульптурность.",
         prompt="rounded form reading through the tonal gradient",
         conditions=["Один направленный свет + отражатель (уместно)"],
         mechanic="VM-003", dimension="A5"),
]

CROP_FRAMING = [
    dict(id="CROP-FULL", name="Полный рост", framing_ref="D5-совместимо",
         boundary="вся фигура в кадре, запас поля сверху/снизу",
         joint_rule="границы кадра вне тела",
         claim_zone_compat="крупные носители на корпусе/ногах; слаб для "
                            "мимики",
         prompt="full body shot, head to toe in frame",
         mechanic="VM-036"),
    dict(id="CROP-COWBOY", name="Ковбой", framing_ref="D4",
         boundary="от середины бедра вверх",
         joint_rule="граница ниже таза, НЕ по колену",
         claim_zone_compat="торс/грудь/руки — рабочая лошадка R+-заявок",
         prompt="cowboy shot, mid-thigh up",
         mechanic="VM-036",
         note="Доминанта легальна, монополия — нет (B6)."),
    dict(id="CROP-UPPER", name="Поясной", framing_ref="D3",
         boundary="от пояса вверх",
         joint_rule="граница ниже груди, не по талии-суставу",
         claim_zone_compat="грудь/плечи/лицо; носители ног умирают",
         prompt="waist up, upper body framing",
         mechanic="VM-036"),
    dict(id="CROP-CLOSE", name="Портретный", framing_ref="D2/D1",
         boundary="голова-плечи или лицо",
         joint_rule="граница по шее/плечам — по суставам",
         claim_zone_compat="мимика/украшения; ТРЕБУЕТ согласия с "
                            "носителем (carrier-in-frame: VM-044)",
         prompt="head and shoulders portrait",
         mechanic="VM-044",
         note="Chest-носитель при этом кропе — класс P20 T5-47: WARN."),
    dict(id="CROP-FRAME-EDGE", name="Край кадра как нож (partial "
         "visibility)",
         boundary="кроп-инструкция сознательно режет предмет/часть",
         joint_rule="по суставу — «намеренно», посередине сегмента — "
                    "«случайно» (H4)",
         claim_zone_compat="частичная видимость как заявка (C3-02 "
                            "cropped claim)",
         prompt="cropped composition, frame cutting at the elbows",
         mechanic="VM-039",
         evidence=["Danbooru cropped-семья (B6)"]),
    dict(id="CROP-INSERT", name="Вставка/деталь (insert)", framing_ref="D7",
         boundary="фрагмент крупнее портрета: рука/ткань/предмет",
         joint_rule="не про суставы — про деталь (CAM13-прецедент)",
         claim_zone_compat="точечные механики: складка, лямка, след",
         prompt="insert shot of the strap's detail",
         mechanic="VM-017"),
    dict(id="CROP-WIDE", name="Пейзажный", framing_ref="D6",
         boundary="фигура мала в среде",
         joint_rule="—",
         claim_zone_compat="среда/масштаб; заявки деталей умирают "
                            "(VM-041)",
         prompt="wide establishing shot, small figure",
         mechanic="VM-041"),
    dict(
        id="CROP-MIRROR", name="Зеркальный сплит", framing_ref="F8/A11",
        boundary="кадр разделён зеркалом на два планов",
        joint_rule="—",
        claim_zone_compat="второй план позы (VM-014)",
        prompt="mirror split showing her front and back",
        mechanic="VM-014",
        note="no_list канона: mirror dual как R+-заявка не "
             "самостоятелен."),
]

EXPRESSION = [
    dict(id="EXPR-NEUTRAL-TASK", name="Нейтраль в задаче", family="base",
         tokens=["neutral face", "focused expression"],
         gaze="на задачу (task-lock)", beat="initiative, quiet-victory",
         prompt="calm focused face, gaze on the task",
         risk="«мёртвое лицо» без вектора — добавить деталь мимики",
         mechanic="VM-045"),
    dict(id="EXPR-SMILE-SOFT", name="Мягкая улыбка", family="warm",
         tokens=["light smile", "closed lips smile"],
         gaze="мягкий прямой или в сторону", beat="quiet-victory, deal",
         prompt="small soft smile, eyes relaxed",
         risk="default-улыбка при чужом бите — согласовать (VM-046)",
         mechanic="VM-045"),
    dict(id="EXPR-SMILE-SEDUCTIVE", name="Соблазняющая улыбка", family="seductive",
         tokens=["seductive smile", "naughty face", "smug"],
         gaze="прямой в камеру или искоса", beat="deal, master's-error",
         prompt="seductive smile, one brow slightly raised",
         risk="смуг+улыбка = маска; добавить асимметрию брови",
         mechanic="VM-045"),
    dict(id="EXPR-TOROGAO", name="Torogao-уровень (лёгкое томление)",
         family="torogao", tokens=["half-lidded eyes", "heavy-lidded gaze",
                                    "parted lips"],
         gaze="опущенные полуприкрытые, фокус плывёт", beat="waiting, "
         "expectation-inversion, confusion",
         prompt="half-lidded eyes, lips slightly parted, gaze drifting",
         risk="Перебор → ahegao-граница (X): держать лёгкость (H5 — "
              "EXP-кандидат точной границы)",
         mechanic="VM-045"),
    dict(id="EXPR-CAUGHT", name="Поймана/застигнута", family="caught",
         tokens=["surprised expression", "wide eyes", "caught "
                 "expression"],
         gaze="в камеру, летящий контакт", beat="caught-in-the-middle, "
         "small-rebellion",
         prompt="caught mid-act, eyes wide to the camera",
         risk="Уточнить причину пойманности (иначе generic)",
         mechanic="VM-045"),
    dict(id="EXPR-SHY", name="Смущение", family="shy",
         tokens=["embarrassed", "blush", "averted gaze"],
         gaze="в сторону/вниз", beat="confusion, expectation-inversion",
         prompt="embarrassed blush, gaze darting aside",
         risk="Блюм-градиент обязателен (VM-003), иначе читается "
              "плоско",
         mechanic="VM-045"),
    dict(id="EXPR-SMUG", name="Смуг/самодовольство", family="smug",
         tokens=["smug", "self-satisfied smile"],
         gaze="полуприкрытый в сторону", beat="master's-error, deal",
         prompt="smug little smile, chin lifted",
         risk="Комично, если бит не позволяет",
         mechanic="VM-045"),
    dict(id="EXPR-EFFORT", name="Физическое усилие", family="effort",
         tokens=["furrowed brow", "strained expression", "biting lip"],
         gaze="в точку усилия", beat="small-rebellion, initiative",
         prompt="brow furrowed with the effort, lip caught in teeth",
         risk="Согласовать с позой усилия (VM-046)",
         mechanic="VM-045"),
    dict(id="EXPR-DISTANT", name="Далёкий/витальный взгляд", family="distant",
         tokens=["distant gaze", "looking far away", "wistful"],
         gaze="вне кадра далеко", beat="witness-object, expectation-inversion",
         prompt="gaze drifting far off-frame, unreadable",
         risk="«Пустой» без битовой причины",
         mechanic="VM-045"),
    dict(id="EXPR-MIRROR-CRITIQUE", name="Зеркальная самопроверка",
         family="mirror",
         tokens=["looking into mirror", "checking reflection"],
         gaze="в своё отражение", beat="master's-error, deal",
         prompt="eyes to her own reflection, appraising",
         risk="—",
         mechanic="VM-045"),
]

CONTACT = [
    dict(id="CNT-GRIP", name="Хват", kind="grip",
         anchor_rule="именованная точка + поверхность хвата (за обод/"
                     "за ремень/за кромку)",
         body_response="пальцы обхватывают, костяшки белеют при усилии",
         prompt="fingers wrapped around the handle's curve",
         mechanic="VM-048", dimension="A8"),
    dict(id="CNT-PRESS", name="Нажим", kind="press",
         anchor_rule="зона давления + сила (прижата ладонью/локтем)",
         body_response="мягкие ткани деформируются под нагрузкой "
                       "(VM-001)",
         prompt="palm pressing into the cushion, flesh dimpling",
         mechanic="VM-001", dimension="A1"),
    dict(id="CNT-SUPPORT", name="Опора", kind="support",
         anchor_rule="часть тела + поверхность: лоб к стеклу, спина к "
                     "стене, подбородок на перила",
         body_response="вес переносится на опору; дыхание замедляется",
         prompt="chin resting on the rail, weight given over",
         mechanic="VM-013", dimension="A8"),
    dict(id="CNT-LEAN", name="Наклон/передача веса", kind="lean",
         anchor_rule="направление переноса + поверхность",
         body_response="корпус вытягивается вдоль опоры",
         prompt="leaning the small of her back into the doorway",
         mechanic="VM-013", dimension="A2"),
    dict(id="CNT-TRACE", name="Скользящий контакт", kind="trace",
         anchor_rule="линия следа + поверхность",
         body_response="лёгкое касание без деформации; тень-пунктир "
                       "вдоль линии",
         prompt="fingertips trailing along the sill's edge",
         mechanic="VM-048", dimension="A8"),
    dict(id="CNT-PINCH", name="Зажим/щипок ткани", kind="pinch",
         anchor_rule="пальцы + материал (за подол/за лямку)",
         body_response="ткань собирается в точке захвата (pipe-складки "
                       "от точки)",
         prompt="hem pinched between two fingers, folds gathering",
         mechanic="VM-048", dimension="A3"),
    dict(id="CNT-OBJECT-WITNESS", name="Предмет-свидетель контакта",
         kind="witness",
         anchor_rule="предмет рядом с зоной события, несёт след "
                     "(след/вмятину/капли)",
         body_response="следы на поверхности/коже (VM-006)",
         prompt="the ledger bearing the dent of her elbow",
         mechanic="VM-050", dimension="A8"),
    dict(id="CNT-ENV-PARTNER", name="Среда как партнёр", kind="environment",
         anchor_rule="среда принимает вес/тепло/след события",
         body_response="контакт меняет и среду (конденсат, вмятина, "
                       "след на ткани)",
         prompt="the window fogging under her breath",
         mechanic="VM-013", dimension="A8"),
]

PROCESS_POSES = [
    dict(id="PPC-SIT-KNEE", chain="сидя → колено → лёжа",
         stages=["seated upright", "knee folding forward", "settled "
                 "prone"],
         prompt="mid-fold between sit and kneel, weight shifting",
         source="B4 (玄光社, серии микродвижений)",
         mechanic="VM-015"),
    dict(id="PPC-STAND-TURN", chain="стойка → поворот через плечо",
         stages=["facing front", "twisting at the waist", "looking back "
                 "over the shoulder"],
         prompt="caught mid-turn, shoulders still rotating",
         source="B4; A5-01 back-look",
         mechanic="VM-015"),
    dict(id="PPC-LIFT-SLIP", chain="подъём вещи → соскальзывание → "
         "придержка",
         stages=["strap taut", "strap sliding down the shoulder", "hand "
                 "catching it mid-slip"],
         prompt="strap caught mid-slip, fingers closing on it",
         source="COMPOSITION A2/A4; canon A28",
         mechanic="VM-015"),
    dict(id="PPC-REACH-FALL", chain="тянется → не дотянулась → падение "
         "вещи",
         stages=["reaching high", "fingers missing", "object toppling"],
         prompt="just missed the catch, hair still swinging",
         source="COMPOSITION A4 (about-to / missed-catch)",
         mechanic="VM-009"),
]

LOCAL_COLOR = [
    dict(id="LC-ACCENT-CLAIM", name="Акцент на зоне заявки",
         rule="единственный сатурированный акцент (accent1 палитры) "
              "ставится на смысловую зону; фон — нейтральная подушка",
         prompt="one saturated accent on the claim zone against neutral "
                "field",
         mechanic="VM-032"),
    dict(id="LC-ACCENT-SIGNATURE", name="Цветовая подпись предмета",
         rule="предмет-подпись (mark/амулет) несёт узнаваемый локальный "
              "цвет, не встречающийся больше в кадре",
         prompt="the charm's single cold blue against warm greys",
         mechanic="VM-053"),
    dict(id="LC-TEMPERATURE-BRIDGE", name="Температурный мостик",
         rule="два пятна разной температуры связывают зоны кадра "
              "(тёплый предмет у холодной кожи)",
         prompt="warm ribbon meeting her cool-toned skin",
         mechanic="VM-034"),
    dict(id="LC-SKIN-LOCAL", name="Локальный тон кожи",
         rule="кожа — свой локальный тон, независимый от палитры "
              "сцены (В36); вариации — по температуре (SKIN-TEMP)",
         prompt="her skin's own warm tone, untouched by scene color",
         mechanic="VM-033"),
]

MULTI_CHAR = [
    dict(id="MCP-COUNTER", name="Контр-поза двух фигур",
         rule="два тела в противофазе: вес/повороты зеркально "
              "противоположны — композиция тянется между ними",
         prompt="two figures counterpoised, weight mirrored",
         mechanic="VM-016"),
    dict(id="MCP-TRIANGLE", name="Треугольник взаимодействия",
         rule="оси двух тел + предмет образуют треугольник: взгляд/"
              "рука/опора замыкают формы",
         prompt="her reach and his lean closing a triangle around the "
                "object",
         mechanic="VM-016"),
    dict(id="MCP-BACKPLANE", name="Задний план второй фигуры",
         rule="вторая фигура — фоновый слой: расфокус/перекрытие "
              "средой, не конкурент за внимание",
         prompt="second figure soft behind the focal plane",
         mechanic="VM-016"),
]

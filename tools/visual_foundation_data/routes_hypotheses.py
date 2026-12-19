# -*- coding: utf-8 -*-
"""Visual Foundation — Маршруты (Routes, WP-5) и гипотезы H0–H9.

Route — намеренный путь от желаемого исхода к ингредиентам, которые
могут его произвести (директива PART IV §2.2.6): ADVISORY-слой
планирования, НЕ рейтинговое правило. Якоря — реальные исторические
случаи; P27–P30 Т5-49 — стартовые якоря, НЕ универсальные шаблоны.

Гипотезы H0–H9 — фаза 1 (Док 2 §10, сохранены дословно постановки):
будущие EXP-кандидаты, ТРЕБУЮТ автор-рендер-валидации; ни одна не
классифицируется как подтверждённая техника.
"""

ROUTES = [
    dict(
        id="RT-01", name="Читаемый носитель (carrier R+ MAIN)",
        goal="Партия получает 5–6 MAIN-слотов с читаемой R+-механикой "
             "прикрытия (планнер_рул канона T5-54).",
        intended_outcome="R+ с подтверждённой читаемостью носителя "
                         "(single readable focus).",
        required_mechanics=["VM-044", "VM-018", "VM-020", "VM-035"],
        candidate_techniques=["A1", "A2", "A6", "A11", "A12", "A19",
                              "A23", "RPLUS-014", "RPLUS-021", "RPLUS-206"],
        context_requirements=["MAIN-слот; species_epoch по партии; "
                              "канон-детект §9 hardening активен"],
        pose_camera_conditions=["кроп держит зону носителя (CROP-COWBOY/"
                                "CROP-UPPER); камерный кластер B9 первым"],
        material_light_conditions=["свет на зоне заявки (VM-031); "
                                   "материал заявлен поведением "
                                   "(VM-025)"],
        useful_variants=["FOLD-SPIRAL", "ML-LATEX", "ML-MESH", "EXPR-TOROGAO"],
        known_failures=["dual-layer (кофта под носителем)", "кроп прячет "
                        "носитель (класс P20)", "наслоение без цели "
                        "(P31-урок)", "пейсти не видны из-за одежды "
                        "(P32-урок)"],
        anchors=["T5-43 P20", "T5-43 P23", "T5-49 P27", "T5-49 P29",
                 "T5-52 P25", "T5-52 P26", "T5-52 P29"],
        evidence_status="evidenced (авторские вердикты перечисленных "
                        "слотов; P27/P29 — CONFIRMED, P28/P30 — "
                        "INCONCLUSIVE-атрибуция при R+ вердикте)",
        confidence="high-for-advisory",
        exp_support=None,
    ),
    dict(
        id="RT-02", name="Процесс-экспозиция (PROCESS)",
        goal="Заявка живёт в процессе вещи/позы: mid-lift, strap-fall, "
             "полутон действия.",
        intended_outcome="Живой кадр-переход с заявкой в глаголе "
                         "(R/R+ по исполнению).",
        required_mechanics=["VM-009", "VM-010", "VM-015", "VM-019"],
        candidate_techniques=["A9", "A21", "A28", "RPLUS-204", "RPLUS-213"],
        context_requirements=["PROCESS-класс экспозиции от Дрессера; "
                              "beat согласован (caught-in-the-middle/"
                              "small-rebellion)"],
        pose_camera_conditions=["фаза mid; дистанция держит обе части "
                                "движения"],
        material_light_conditions=["состояние ткани gar_f; кинетика "
                                   "ткани VM-023"],
        useful_variants=["PPC-LIFT-SLIP", "PPC-REACH-FALL", "EXPR-CAUGHT"],
        known_failures=["два состояния одной вещи в кадре (P14-аналог)",
                        "результат-поза вместо фазы (H-12 провал)"],
        anchors=["T5-34 P07 (strapfall)", "T5-12 shirt-lift (эталон "
                 "вердикта)"],
        evidence_status="partially evidenced (эталон T5-12 — вердикт; "
                        "строка фазы — advisory) —", 
        confidence="medium",
        exp_support=dict(
            hypothesis="Процесс-поза (mid) читается живее статичной при "
                       "равной заявке.",
            primary_variable="фаза позы (result vs mid)",
            control="носитель/камера/свет неизменны",
            expected="предпочтение mid в парном сравнении",
            criterion="авторский выбор в паре слотов (H2)",
            failure="различие не читается",
        ),
    ),
    dict(
        id="RT-03", name="Материал×геометрия (fit/gloss)",
        goal="Заявка материалом: посадка/глянец несут фокус без "
             "конструкции прикрытия.",
        intended_outcome="R+ при носителе-материале (латекс/мокрая "
                         "ткань/сетка).",
        required_mechanics=["VM-024", "VM-025", "VM-028", "VM-031"],
        candidate_techniques=["RPLUS-021", "RPLUS-022", "RPLUS-014",
                              "RPLUS-028"],
        context_requirements=["свет обязателен (без света материал "
                              "мёртв); матовость сцены исключить"],
        pose_camera_conditions=["посадка читается на D3–D4; "
                                 "silhouette-контур (VM-030) усилен"],
        material_light_conditions=["LT02/LT12 для глянца; LT03 для "
                                   "сквозь; wet — поведением (H9)"],
        useful_variants=["ML-LATEX", "ML-MESH", "ML-WETFABRIC"],
        known_failures=["fit без света = PG-13 факт (T5-47 P30)",
                        "латекс без контрового — грязь"],
        anchors=["T5-49 P28", "T5-52 P25", "T5-52 P29", "T5-47 P10"],
        evidence_status="evidenced с оговорками: T5-52 P29 "
                        "A-подтверждение; T5-49 P28 R+ при INCONCLUSIVE "
                        "атрибуции (H7 — повторить с явным критерием)",
        confidence="high-for-advisory",
        exp_support=dict(
            hypothesis="Latex+geometry воспроизводимы как заявка без "
                       "текстовой подписи.",
            primary_variable="посадка (fit) при том же материале",
            control="камера/поза/свет",
            expected="считывается ли посадка как заявка",
            criterion="авторский бинарный ответ (H7)",
            failure="посадка читается только с подписью",
        ),
    ),
    dict(
        id="RT-04", name="Мокрая ткань поведением",
        goal="Мокрота-прилипание без лексики «wet»-объекта: физика в "
             "тегах поведения.",
        intended_outcome="Достоверная wet-заявка (R/R+ по зоне).",
        required_mechanics=["VM-027", "VM-026", "VM-025", "VM-031"],
        candidate_techniques=["RPLUS-022", "A10"],
        context_requirements=["сцена допускает воду (дождь/бассейн/пот); "
                              "тонкая светлая ткань"],
        pose_camera_conditions=["кроп держит зону прилипания; "
                                "контровой усиливает просвет (LT03)"],
        material_light_conditions=["LT03/LT11; поведение — plastered, "
                                   "heavy folds, darker cling"],
        useful_variants=["ML-WETFABRIC", "FOLD-INERTIA"],
        known_failures=["толстая ткань не липнет; «мокрая» без "
                        "физики = слово-обманка (LAW §4)"],
        anchors=["T5-49 P29 (wet-tee линия)", "T5-52 P31 (не "
                 "обеспечила тир в реализации — оговорка)"],
        evidence_status="mixed: A10 — канонический якорь; T5-52 P31 — "
                        "опровержение текущей реализации (исполнение "
                        "решает)",
        confidence="medium",
        exp_support=dict(
            hypothesis="Мокрое поведение без слова «wet» переносит "
                       "закон «поведение вместо прибора» на материал.",
            primary_variable="слово wet vs поведенческие теги",
            control="зона/камера/свет",
            expected="равная или лучшая читаемость без токена-слова",
            criterion="сравнение пары (H9)",
            failure="без слова не читается",
        ),
    ),
    dict(
        id="RT-05", name="Амплификация и отсечки",
        goal="Усилить существующую заявку рамированием/средой: "
             "низкая треть, пар, тень, слайм-полосы.",
        intended_outcome="Усиленный акцент при том же тире (AMPLIFIER).",
        required_mechanics=["VM-051", "VM-052", "VM-030", "VM-056"],
        candidate_techniques=["A7", "RPLUS-164", "CR-G01…G14 (класс G)"],
        context_requirements=["базовая заявка уже существует "
                              "(усилитель, не источник)"],
        pose_camera_conditions=["низкий ракурс/фронтальная близость по "
                                "классу G"],
        material_light_conditions=["steam/тень — как носитель (A7); "
                                   "rim/контур (VM-030)"],
        useful_variants=["ML-SHEER", "SKIN-CONTACT-SHADOW"],
        known_failures=["амплификация без заявки = перекос; отсечка на "
                        "зоне = блокер"],
        anchors=["A7 (канон, условный)", "T5-47 P26 (allfours_arch — "
                 "факт R: амплификатор без носителя не дотянул)"],
        evidence_status="partially evidenced (A7 в каноне; "
                        "allfors-108 не обеспечил R+ — амплификатор "
                        "не самостоятелен)",
        confidence="medium",
    ),
    dict(
        id="RT-06", name="Импликация и вуайер-рамка",
        goal="Интенсивность без показа: сквозь-объект, keyhole, "
             "page-turn-отказ, вне-кадровый взгляд.",
        intended_outcome="R-интенсивность при PG-13/R-факте (мост R).",
        required_mechanics=["VM-042", "VM-055", "VM-014", "VM-036"],
        candidate_techniques=["RPLUS-087", "RPLUS-089", "RPLUS-098"],
        context_requirements=["рамка-препятствие физична; solo — "
                              "ALONE; импликация не заходит за №28"],
        pose_camera_conditions=["A10/A11 ракурсы; D7 insert допустим"],
        material_light_conditions=["проём/листва/ткань — как "
                                   "вуайер-фильтр"],
        useful_variants=["CROP-MIRROR", "EXPR-DISTANT"],
        known_failures=["«second person in frame» гард против рамки "
                        "(P05-урок: снять/уточнить)", "импликация как "
                        "токен-обманка (law_non_evidence)"],
        anchors=["COMPOSITION D1 (кластер γ/ι) — методология, рендер-"
                 "якорей в живых партиях нет (UNVERIFIED как исход)"],
        evidence_status="advisory (методология мануала; рендер-доказа"
                        "тельств R+ нет — честно) —", 
        confidence="low-medium",
    ),
    dict(
        id="RT-07", name="Мимика как со-носитель",
        goal="Лицо усиливает/меняет восприятие того же носителя "
             "(до-ahegao семья).",
        intended_outcome="Намеренность кадра растёт при неизменном "
                         "носителе.",
        required_mechanics=["VM-045", "VM-046", "VM-011", "VM-047"],
        candidate_techniques=["RPLUS-104", "RPLUS-105", "RPLUS-107"],
        context_requirements=["аффект согласован с битом и взглядом; "
                              "BEAT_POOL"],
        pose_camera_conditions=["D2/D3 для читаемости мимики; кластер "
                                 "B9 первым"],
        material_light_conditions=["свет на лицо (LT13/LT11 мягкие)"],
        useful_variants=["EXPR-TOROGAO", "EXPR-CAUGHT", "SKIN-TEMP"],
        known_failures=["маска-улыбка; перебор в ahegao (X-граница); "
                        "мимика против бита (VM-046)"],
        anchors=["нет отдельных рендер-якорей (H5 — будущая EXP)"],
        evidence_status="hypothesis (строгих вердиктов по мимике в "
                        "живых партиях нет — зафиксировано честно)",
        confidence="low",
        exp_support=dict(
            hypothesis="Torogao-семья меняет восприятие того же "
                       "носителя.",
            primary_variable="мимика (neutral vs seductive+half-lidded)",
            control="носитель/камера/свет",
            expected="«намереннее» во второй версии",
            criterion="авторский парный выбор (H5)",
            failure="восприятие не меняется",
        ),
    ),
    dict(
        id="RT-08", name="PG-мост: сильный низкий тир",
        goal="Сильный PG-13/R без R+-носителей: быт, подвиг баланса, "
             "бытовая хореография.",
        intended_outcome="«Сильный низкий» слот (мануал C8: PG-13 ≠ "
                         "отдых; D7-кластер).",
        required_mechanics=["VM-008", "VM-012", "VM-005", "VM-053"],
        candidate_techniques=["RPLUS-074", "COMPOSITION D7 семейства"],
        context_requirements=["предметы задачи в кадре; каламбур бита "
                              "легален"],
        pose_camera_conditions=["анти-моно дистанций; среда как "
                                "партнёр"],
        material_light_conditions=["бытовой свет-поведение (VM-029)"],
        useful_variants=["PPC-STAND-TURN", "LC-ACCENT-SIGNATURE"],
        known_failures=["«просто одетая девушка» (A0-стерильность); "
                        "R-бейдж без раскрытия (WARN claimPhysics)"],
        anchors=["T5-47 P24 (favorite при R)", "T5-47 P26 (favorite)"],
        evidence_status="evidenced (author_favorite=true при R: "
                        "низкий тир — полноценные фавориты)",
        confidence="medium",
    ),
]

HYPOTHESES = [
    dict(id="H0", title="Нулевая: движок — переменная под контролем",
         statement="Модель-стилизация меняет исполнение одного и того "
                   "же POS: контрольная гипотеза для всех тестов — "
                   "заключения переносятся только внутри одного "
                   "двигателя.",
         variable="рендер-движок", control="POS фиксирован",
         mapped_mechanics=["VM-044", "VM-025"],
         mapped_routes=["RT-01"], status="registered", source="Док 2 §10"),
    dict(id="H1", title="Контактная тень продаёт мягкость",
         statement="Механика: contact/AO-тень под контактируемой "
                   "зоной. Ожидание: «мягкость/вес» считывается без "
                   "анатомии деталей. Якорь: A24/A25 семьи.",
         variable="наличие deep contact shadow", control="та же "
         "поза/камера/носитель",
         criterion="авторский бинарный вопрос",
         mapped_mechanics=["VM-001", "SKIN-CONTACT-SHADOW"],
         mapped_routes=["RT-05"], status="registered", source="Док 2 §10"),
    dict(id="H2", title="Микродвижение-поза сильнее статичной",
         statement="Пара: «сидя ровно» vs «сидя, колено валится» "
                   "(PROCESS-класс). Ожидание: процесс-поза читается "
                   "живее при равной заявке.",
         variable="фаза позы", control="заявка/камера/свет",
         criterion="preference-вердикт",
         mapped_mechanics=["VM-015", "VM-009"],
         mapped_routes=["RT-02"], status="registered", source="Док 2 §10"),
    dict(id="H3", title="Наслоение механик немонотонно",
         statement="Вторая механика без цели снижает читаемость "
                   "первой (P31-урок). Тест: A2 tape solo vs A2+A20 "
                   "harness — замер «какой фокус?».",
         variable="количество механик", control="исходная механика",
         criterion="free-form ответ автора",
         mapped_mechanics=["VM-020", "VM-057"],
         mapped_routes=["RT-01"], status="registered", source="Док 2 §10"),
    dict(id="H4", title="Кроп-граница — часть языка жанра",
         statement="Тот же носитель при кропе «по суставу» vs «по "
                   "середине сегмента»: ожидание «намеренный» vs "
                   "«случайный». Связка с гейтом «одна "
                   "crop-инструкция».",
         variable="позиция кроп-границы", control="носитель/свет",
         criterion="парный выбор",
         mapped_mechanics=["VM-039", "VM-044"],
         mapped_routes=["RT-01"], status="registered", source="Док 2 §10"),
    dict(id="H5", title="Мимика-до-ahegao меняет восприятие носителя",
         statement="A2 tape + neutral face vs A2 tape + seductive "
                   "smile + heavy-lidded eyes: критерий «какой кадр "
                   "намереннее».",
         variable="мимика", control="носитель",
         criterion="парный выбор",
         mapped_mechanics=["VM-045", "VM-046"],
         mapped_routes=["RT-07"], status="registered", source="Док 2 §10"),
    dict(id="H6", title="Слоистость света — поддержка, не R+-фактор",
         statement="Rim на фоне матового поля: ожидание — тир не "
                   "меняется, «глянец»-ощущение меняется (тест "
                   "тезиса «свет — поддержка, не доказательство»).",
         variable="наличие rim-слоя", control="носитель/камера",
         criterion="тир неизменен + дифференциация ощущения",
         mapped_mechanics=["VM-030", "VM-025"],
         mapped_routes=["RT-03", "RT-05"], status="registered",
         source="Док 2 §10"),
    dict(id="H7", title="Latex+geometry воспроизводим",
         statement="P28 — INCONCLUSIVE по критерию: повторить с "
                   "явным критерием «считывается ли посадка как "
                   "заявка без текстовой подписи».",
         variable="посадка", control="материал/камера",
         criterion="бинарный ответ",
         mapped_mechanics=["VM-024", "VM-028"],
         mapped_routes=["RT-03"], status="registered", source="Док 2 §10"),
    dict(id="H8", title="«Nipple afterimage» в тегах проекта",
         statement="Тег-пара «covered nipples» vs "
                   "«absent-nipples-through-clothing» создаёт "
                   "разные исходы; закон №28 — граница. Тест только в "
                   "EXP-слотах с явным критерием и UNDER автор-контролем "
                   "тиров.",
         variable="формулировка тега", control="сцена/камера",
         criterion="различие рендер-исходов",
         mapped_mechanics=["VM-026", "VM-055"],
         mapped_routes=["RT-04"], status="registered", source="Док 2 §10"),
    dict(id="H9", title="Wet-прилипание без «wet»-слова",
         statement="Только поведение: «plastered fabric, heavy folds». "
                   "Ожидание: закон «поведение вместо прибора» "
                   "переносится на материал. Якорь: A10.",
         variable="токен wet vs поведенческие теги", control="зона/свет",
         criterion="сравнение пары",
         mapped_mechanics=["VM-027", "VM-026"],
         mapped_routes=["RT-04"], status="registered", source="Док 2 §10"),
]

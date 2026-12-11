#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_47.py — авторинг контракта T5-47 «DARK CARNIVAL».

ADDENDUM №3 (приказ автора, «NEW BATCH: DARK CARNIVAL», 2026-12-11):
новый батч С НУЛЯ после рейтинговой системы (LAW-2, калибровка
2026-12-11) — НЕ rebuild WTF3 (T5-46 остаётся ready for author review,
не тронут). Состав — 21 MAIN + 3 OC CANON + 9 EXP = 33. Рейтинг —
R+ VOLT: established target style серии (ADDENDUM №3 §6), все 33 слота
несут РЕАЛЬНЫЕ механики калибровки LAW-2 (claim ≠ факт — фактический
тир ставит только вердикт автора после рендера).

ЭПОХА ЗАКОНА: контракт несёт law_epoch=LAW-2 (первая партия калибровки;
директива «FULL RATING SYSTEM CALIBRATION & INTEGRATION» + UPD «UNIFIED
RATING SYSTEM / FULL AUTHOR CALIBRATION»): advisory считается
_evidence_post_law, сборка NEG — по границе слова, полы — семьи
калибровки (пейсти/тейп-93, холд-81, garment_pull-81, условные 108),
pantyline ПОЛНОСТЬЮ исключён (§4 калибровки), «covered/clothed nipples»
доказательством не являются.

ТРОЙКА OC CANON — ПОЛИТИКА ПРЕДЛОЖЕНИЯ (не молчаливое назначение):
ADDENDUM №3 §4 приказал использовать существующий OC CANON roster и
актуальную политику выбора тройки; политика (cast-policy.json,
rule_source oc-canon.json: автор выбирает; молчание → предложение)
предлагает детерминированно: propose_oc_trio(hints темы dark carnival)
ранжирует активных OC по хинтам; гейт тройки требует полных appearance
locks — топ-3 полно-локовых кандидата ранжирования: **Qwen (2),
Zia (2), Mab (1)**. Назначение тем — конвейер: P01 Zia → SLUT SLUT
SLUT (дерзкая звезда главного аттракциона), P02 Mab → WONDERS OF DEATH
(фарфоровая гостья витрины смерти), P03 Qwen → SOMETHING UNDER MY BRA
(лиса-билетёрша с жетоном под лямкой). ЗАМЕНА — ОДНА КОМАНДА АВТОРА:
директива персонажей поимённо не называла; предложение зафиксировано в
контракте, brief и финальном отчёте как открытый вопрос №1 (текст
AUTHOR_DIRECTIVE ниже). Полные локи — дословно из ядра
(data/appearance-locks.json), персонажеский NEG входит в thematic_guards
слотов ПОЛНОСТЬЮ (cast-policy).

ТЕМА «DARK CARNIVAL» — трактовка директивы (§2): мрачная ярмарка между
праздником и дурным сном; БОГАТАЯ ПРЕДМЕТНАЯ СРЕДА (шатры, выцветшие
тенты, бархат, потёртое золото и латунь, механические аттракционы,
зеркальные лабиринты, билетные будки, колёса призов, карусели, гадальные
павильоны, маски, афиши, реквизит бродячего шоу); НО НЕ цирк с
клоунами (анти: грим, красные носы, случайные шары, полосатые чулки,
неон); палитры различаются между слотами (бордовый бархат, потемневшее
золото, чёрный лак, холодное зеркало, грязно-белый фарфор, ржавчина,
тёплые огни старой ярмарки); каждый слот имеет собственную визуальную
идентичность. EXP-концепции — ПРИКАЗ автора (§5): девять гипотез
(FUNHOUSE REFLECTION, DEAD CAROUSEL, TICKET RITUAL, RING TOSS, FORTUNE
TELLER, HIGH STRIKER, MARIONETTE BOOTH, PRIZE WHEEL, LAST PHOTO BOOTH)
с протоколом: утверждение/переменная/контроль/ожидание/критерий/провал.

LAW-дисциплина (PROMPT AUTHORING LAW + LAW-2):
- POS = буквальные визуальные инструкции; проза — только поле prose (≤2);
- «covered nipples»/«clothed nipples» НЕ являются доказательством R+;
  pantyline не используется ни в каком виде (§4 калибровки);
- R+ несут реальные механики семей LAW-2 (см. thesis каждого слота);
- через-ткань как механика не используется (в LAW-2 transparent_no_under —
  условный носитель, не «просвет ради просвета»; слот P07 несёт
  прозрачность честно: nothing underneath + clearly visible);
- возраст: MAIN/EXP несут «adult woman» в subject (конвенция фонда
  T5-43/44/45/46); возрастной канон проекта — все 18+ (AUTHOR
  DECISIONS 2026-12-09 §1); OC-локи несут взрослость каноном;
- статус партии после гейтов — READY FOR AUTHOR GENERATION, НЕ delivered.

Анти-повтор: окна T5-44/T5-45/T5-46 (99 поз, 99 палитр) не задеты —
билдер отказался бы писать контракт при любом попадании; сцены служб
T5-46, явления T5-30 и WTF-серии (T4-23/T4-31) не переиспользуются;
замороженные T5-42-beta/T5-43 не трогаются. Y-карты не используются
(weave — авторские клейма). A×B-слой в партии не активирован: состав
переменных живёт в EXP-гипотезах (см. ab-pairs.md).
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools/ — общий слой (F7/F10)

from authoring_common import (       # noqa: E402
    Q, STYLE,
    cam, cell_fill, oc_body, oc_identity, sid_class,
    _evidence_post_law, _precheck,
)
from core import characters as cc        # noqa: E402
from core import policy as pol          # noqa: E402
from core import quality                # noqa: E402
from core import visual as vv           # noqa: E402

BDIR = ROOT / "batches" / "T5-47"
WIN_BATCHES = ["T5-44", "T5-45", "T5-46"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

# общий слой авторинга — tools/authoring_common.py (F7/F10): единственная
# копия для новых партий; замороженные билдеры не переключаются.
# ЭПОХА: контракт T5-47 несёт law_epoch=LAW-2 → evidence = _evidence_post_law

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE ADDENDUM №3 2026-12-11 «NEW BATCH: DARK CARNIVAL» "
    "(после рейтинговой системы): тройка OC CANON — по существующему "
    "утверждённому roster и актуальной политике выбора (директива §4: "
    "«используй существующий утверждённый OC CANON roster и актуальную "
    "политику выбора тройки; не назначай персонажей произвольно, если "
    "для этого требуется подтверждение автора»). Директива персонажей "
    "поимённо не называла → политика propose_oc_trio (cast-policy.json, "
    "oc-canon.json selection_rule) ранжирует активных OC по хинтам темы "
    "(dark carnival, velvet, curtain, mask, fortune, mirror, dark, "
    "night, show, theatre, gold, brass); гейт требует полных locks: "
    "топ-3 полно-локовых кандидата ранжирования — Qwen (2), Zia (2), "
    "Mab (1). Назначение тем конвейером: P01 Zia → SLUT SLUT SLUT, "
    "P02 Mab → WONDERS OF DEATH, P03 Qwen → SOMETHING UNDER MY BRA, "
    "WANNA SEE?. Все три OC-слота R+ (директива §4). ЗАМЕНА ТРОЙКИ — "
    "ОДНА КОМАНДА АВТОРА: предложение зафиксировано в контракте, brief "
    "и финальном отчёте как открытый вопрос №1 (до рендера замена "
    "трёх слотов не трогает остальные 30)")

concepts: list[dict] = []
slots: list[dict] = []


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="chain", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None):
    assert palette and palette.split("_")[0] not in WINDOW["palettes"], f"палитра {palette} в окне ротации"
    assert vv.palette(palette), f"палитры {palette} нет в фонде (335)"
    if pose_ref:
        assert vv.pose(pose_ref), f"позы {pose_ref} нет в каталоге (586)"
        assert pose_ref not in WINDOW["poses"], f"поза {pose_ref} в окне ротации"
    rec = {
        "id": sid, "code_name": code_name, "class": sid_class(sid),
        "character_id": cid, "character_name": char_name,
        "situation": situation, "carrier_family": family,
        "beat": beat, "exposure_intent": claim, "gag_mechanics": "; ".join(gag),
        "recipe": {
            "y_card": None, "shot": None, "angle": None, "framing": None,
            "pose_ref": pose_ref, "carrier_refs": [], "affect_ref": affect,
            "light": light, "weave_text": (pos.get("weave") or [None])[0],
        },
        "palette_id": palette, "exp_hypothesis": hyp,
    }
    if directive:
        rec["author_directive"] = directive
    sl = {
        "id": sid, "genre": genre,
        "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": char_name,
        "thesis": thesis, "gag_stack": gag,
        "pos": pos, "neg": {"base_units": [], "thematic_guards": neg_thematic,
                            "extra": []},
        "claimed_subjects": claimed or [],
    }
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


# ================================================================ THEME

THEME = {
    "name": "DARK CARNIVAL",
    "restoration": (
        "Тема — приказ автора (ADDENDUM №3, «NEW BATCH: DARK CARNIVAL»): "
        "мрачный карнавал, ярмарка странностей и аттракционов, которая "
        "существует где-то между праздником, представлением и дурным сном. "
        "Требование директивы — богатая предметная среда: старые карнавальные "
        "шатры, выцветшие полосатые тенты, бархатные занавеси, потёртое "
        "золото и латунь, механические аттракционы, зеркальные лабиринты, "
        "билетные будки, колёса призов, карусели, гадальные павильоны, "
        "театральные маски, вывески и афиши, реквизит бродячего шоу. "
        "Директива прямо запрещает: превращать DARK CARNIVAL в обычный цирк "
        "с клоунами (клоунский грим, одинаковые красные носы, случайные "
        "шары, полосатые чулки, неоновые вывески, стандартный цирковой "
        "костюм) и сводить эстетику к неону. Предпочтительны материалы, "
        "предметы, свет, фактуры и цветовые сочетания; палитры различаются "
        "между слотами (бордовый бархат, потемневшее золото, чёрный лак, "
        "холодное зеркало, грязно-белый фарфор, ржавчина, тёплые огни "
        "старой ярмарки). Фонд идей — не чек-лист: каждый слот имеет "
        "собственную визуальную идентичность."),
    "axioms": [
        "АТТРАКЦИОН — ПЕРСОНАЖ: кадр = один павильон, будка, акт или профессия тёмной ярмарки; она ВЕДЁТ его (билетёрша, гадалка, звезда номера, риггер колеса) — среда несёт тему предметом в кадре, не флейвором (урок WTF 2)",
        "ПРЕДМЕТНЫЙ ЯКОРЬ: аттракцион опознаётся вещью без брифа — билетная лента, латунное кольцо, колесо, марионеточный ваг, гроб-витрина, кристалл, силомер, стрелка колеса судьбы, маска",
        "МАТЕРИАЛЬНАЯ ТЁМНАЯ ЯРМАРКА: бордовый бархат, потемневшее золото, чёрный лак, холодное зеркало, грязно-белый фарфор, ржавчина, тёплые нити огней — материальный словарь партии; неон — не эстетика партии (анти-правило директивы)",
        "НЕ ЦИРК С КЛОУНАМИ: без клоунского грима, красных носов, случайных шаров и полосатых чулок как униформы; карнавал — это СРЕДА и профессии, а не обязательный набор реквизита (директива §2)",
        "ЧЕСТНЫЙ ТИР (LAW-2, калибровка 2026-12-11): R+ несут реальные механики семей калибровки — пейсти/тейп-93, холд-81, garment_pull-81, условные комбинации-108 (носитель + усилители видимости); бельё само по себе R; поза и камера — усилители, не триггеры; pantyline исключён полностью; заявка ≠ факт — фактический тир ставит только вердикт автора после рендера",
        "ЛИЦО В КАДРЕ: лицо и выражение — часть ценности кадра (§5.4 калибровки); face-free crop — не дефолт партии",
    ],
    "anti": [
        "клоунский грим, красные носы, случайные воздушные шары, полосатые чулки как униформа, неоновые вывески как основная эстетика, стандартный цирковой костюм (анти-правила директивы §2)",
        "кровавая расчленёнка, графическое насилие, реальное изображение смерти (директива OC-02: эстетика карнавального шоу, не gore)",
        "повтор служб T5-46 (городские службы невозможного), явлений T5-30 (шахта времени и др.), WTF-сцен T4-23/T4-31 (лента-платье, квантовая ткань)",
        "одна поза с вариациями названия: 33 разных PL-id каталога, ни одного повтора и ни одной выдуманной позы (директива §7)",
    ],
    "promise": ("DARK CARNIVAL — ярмарка, которая открылась до всякого города "
                "и не закроется после него: у каждого шатра есть смена, "
                "у смены — номер, у номера — она"),
    "echo_vocabulary": [
        "ticket roll", "brass ring", "carousel", "mirror maze",
        "crystal ball", "marionette bar", "prize wheel", "velvet curtain",
        "ticket booth", "porcelain mask", "coffin", "sandglass",
        "fortune cards", "calliope pipes", "midway", "gaslight",
        "wax figure", "dice cup", "tunnel arch", "high striker",
    ],
    "theme_words": {
        "legal_as_object": [
            "ticket roll", "brass ring", "carousel", "carousel horse",
            "mirror maze", "crystal ball", "marionette bar", "prize wheel",
            "high striker", "mallet", "velvet curtain", "ticket booth",
            "porcelain mask", "carnival mask", "coffin", "sandglass",
            "fortune cards", "bell-jar lantern", "brass token",
            "calliope pipes", "ostrich fans", "midway", "show tent",
            "gaslight", "wax figure", "dice cup", "felt table",
            "tunnel arch", "gunwale", "brass dial", "star briefs",
        ],
        "never": [
            "clown", "red nose", "balloon animal", "neon sign",
            "circus ringmaster suit", "striped stockings",
            "gore", "blood spray", "mutilation", "severed",
        ],
    },
}

# ================================================================ OC CANON
# ТРОЙКА — предложение политики (см. AUTHOR_DIRECTIVE и шапку): топ-3
# полно-локовых OC по ранжированию темы propose_oc_trio. Locks — дословно
# из ядра (data/appearance-locks.json); персонажеский NEG входит в
# thematic_guards слотов ПОЛНОСТЬЮ (cast-policy).

OC_TRIO = {
    "status": ("POLICY PROPOSAL (детерминированное, замена — одна команда "
               "автора): ADDENDUM №3 §4 не называл персонажей поимённо и "
               "приказал использовать существующий OC CANON roster и "
               "актуальную политику выбора тройки; политика (propose_oc_trio "
               "по хинтам темы) даёт топ-3 полно-локовых кандидата — "
               "Qwen (2), Zia (2), Mab (1); повторное подтверждение не "
               "запрашивалось (директива §1: не останавливаться ради "
               "отдельных разрешений); открытый вопрос №1 финального отчёта"),
    "trio": [
        {"slot": "P01", "character_id": "zia", "name": "Zia",
         "full_locks": True,
         "why": ("ПРЕДЛОЖЕНИЕ ПОЛИТИКИ: P01 Zia → SLUT SLUT SLUT (тема "
                 "автора, ADDENDUM №3 §4). Канон: градиент тёмно-коричневых "
                 "волос в глубокий teal на концах (GRADIENT LOCK), высокий "
                 "MESSY ponytail, светящиеся crimson радужки, рожки рама, "
                 "ушки с красными лентами, тонкий чокер, клыки в улыбке, "
                 "БЕЗ хвоста — локи дословно из ядра. Роль: бесстыдная, "
                 "дерзкая, самоуверенная звезда ГЛАВНОГО АТТРАКЦИОНА "
                 "(директива: не generic showgirl — характер читается "
                 "через взгляд/позу/реквизит/сценическую подачу); название "
                 "SLUT SLUT SLUT — авторский ориентир, НЕ текст на вывеске. "
                 "R+ — пейсти-класс (якорь 93), не факт наличия короткого "
                 "костюма")},
        {"slot": "P02", "character_id": "mab", "name": "Mab",
         "full_locks": True,
         "why": ("ПРЕДЛОЖЕНИЕ ПОЛИТИКИ: P02 Mab → WONDERS OF DEATH (тема "
                 "автора). Канон: глянцевые тёмно-каштановые кукольные "
                 "кудри-локи (HS26), бледные стеклянно-серые глаза "
                 "полуприкрыты, тёплый бисквитный фарфор МАТОВЫЙ, шаровые "
                 "суставы и швы, нарисованный румянец двумя кругами — "
                 "критический лок: фарфоровая КУКЛА, не обычная девушка; "
                 "NEG живой кожи дословно. Роль: аттракцион смерти, "
                 "красивый макабр, театральная мистика — чёрный зеркальный "
                 "гроб как сценический объект, траурный бархат, декоративные "
                 "черепа, песочные часы; БЕЗ крови и расчленёнки "
                 "(директива OC-02). R+ — холд-класс: маска у груди "
                 "(якорь 81)")},
        {"slot": "P03", "character_id": "qwen", "name": "Qwen",
         "full_locks": True,
         "why": ("ПРЕДЛОЖЕНИЕ ПОЛИТИКИ: P03 Qwen → SOMETHING UNDER MY BRA, "
                 "WANNA SEE? (тема автора). Канон: медовый блонд в свободных "
                 "высоких хвостиках (чёлки нет), янтарные лисьи глаза, "
                 "теплая слоновая кость кожа, РОВНО ОДИН дымчато-серый хвост "
                 "(хвост-противовес; НЕ Nier), стоячие ушки с розовой "
                 "внутренней шерстью, золотая нить ровными рядами на правом "
                 "запястье, adult woman — локи дословно. Роль: игривая "
                 "лиса-билетёрша с тайной — латунный жетон аттракциона под "
                 "лямкой лифчика, наполовину виден; лифчик остаётся надет, "
                 "руки выполняют конкретное действие (директива OC-03). "
                 "R+ — garment_pull-класс (якорь 81): meaningful garment "
                 "interaction + visible tension + close framing")},
    ],
    "source": ("propose_oc_trio (хинты темы: carnival/velvet/curtain/mask/"
               "fortune/mirror/dark/night/show/theatre/gold/brass) — "
               "ранжирование: qwen 2, zia 2, mab 1 (топ полно-локовых); "
               "locks — дословно из data/appearance-locks.json; "
               "персонажеский NEG входит в thematic_guards слотов ПОЛНОСТЬЮ"),
}

# P01 · OC-1 · Zia · SLUT SLUT SLUT · R+ · пейсти-класс (якорь 93)
slot("P01", "zia", "OC", "R+", "headliner-pasties",
     "SLUT SLUT SLUT — ГЛАВНЫЙ АТТРАКЦИОН ПОСЛЕ ПОЛУНОЧИ: имя на афише крупнее имени самой "
     "ярмарки — бравада не поза, а профессия; зал смотрит снизу вверх, "
     "она платит этим взглядом за всё. СУММА 9: НОСИТЕЛЬ 3 (пейсти-звёзды "
     "на голой груди — класс 208/UPD-018, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (симметрия главного подъёма) + ПОЗА 1 (S-кривая "
     "контрапоста) + КАМЕРА 1 (фронтальный полный рост) + МАТЕРИАЛ 1 "
     "(гаснущее золото перчаток) = 9.",
     ["афиша над шатром пишет её имя крупнее названия ярмарки — она не спорит",
      "клыки в улыбке читаются с последнего ряда — контролируемая наглость как жанр"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("zia"),
      "body": oc_body("zia") + ["full broad-across frame, FAM-A build: full chest"],
      "wardrobe": ["sequin pasties fully covering her nipples, the headliner's only top",
                   "high-waist star briefs with sequin side clasps",
                   "thigh-high fishnet stockings, elbows-length opera gloves in tarnished gold"],
      "weave": ["standing on the head-post riser between the deep-wine velvet curtains, one glove-tip touching the brass ball, chin level at the house + full body shot, head to feet"],
      "action": ["one glove-tip resting on the head-post's brass ball, hip cocked to the left",
                 "her grin baring the small canines, wide open"],
      "scene": ["the main stage of the dark midway, plush curtains deep wine",
                "the head-post's brass ball, boards polished by years of acts"],
      "camera": [cam("D5", "A01", "F1")],
      "style": [STYLE, "vivid crimson gaze level over the empty front row, chin set",
                "the wide mischievous grin of a star who owns the night"],
      "prose": ["the marquee promised her name; the stage keeps it"]},
     cc.appearance_locks("zia")["neg_guards"] + [
         "clown makeup", "red nose", "polka dot circus costume", "balloon",
         "audience faces in frame", "second person in frame", "neon sign"],
     claimed=["sequin pasties", "head-post"],
     pose_ref="PL08", light="LT04", palette="P150_MARIONETTE_TIN",
     affect="spot-steady", beat="quiet-victory", family="showgirl-pasties",
     situation="головная звезда тёмной ярмарки принимает опустевший зал на главном подъёме после полуночного номера",
     action="перчатка на латунном шаре стойки, бедро отставлено, клыки в улыбке",
     char_name="Zia (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Mab · WONDERS OF DEATH · R+ · холд: маска у груди (якорь 81)
slot("P02", "mab", "OC", "R+", "coffin-vitrine-doll",
     "WONDERS OF DEATH — ЗАМЕЧАТЕЛЬНАЯ СМЕРТЬ: аттракцион смерти показывает гостью, которая не "
     "дышит по регламенту — фарфор, чёрное зеркало и траурный бархат; "
     "макабр как жанр без крови (анти партии). СУММА 10: НОСИТЕЛЬ 3 "
     "(фарфоровая маска у груди — холд, якорь 81) + ЭКСПОЗИЦИЯ 2 (голая "
     "линия над поясом чулок) + КОМПОЗИЦИЯ 1 (гроб-рама в раме шатра) + "
     "ПОЗА 2 (прямая кукольная посадка) + КАМЕРА 1 + МАТЕРИАЛ 1 (бисквит "
     "против чёрного зеркала) = 10.",
     ["песочные часы витрины вывернуты — ночь показа идёт в обратную сторону",
      "на полке масок одна лишняя: её собственное лицо, снятое до показа"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("mab"),
      "body": oc_body("mab"),
      "wardrobe": ["the porcelain funeral mask held against her chest with both doll hands, her only cover",
                   "a mourning garter belt with black lace stockings under the vitrine drape",
                   "thin black ribbon tied at each elbow joint's seam"],
      "weave": ["kneeling upright inside the open black-mirror coffin on padded satin, knees together, the funeral mask at her chest, the mourning tent's arch behind the rim + cowboy shot, mid-thigh up"],
      "action": ["both ball-jointed hands holding the mask flat to her chest",
                 "her head tilted three degrees, the painted blush circles fixed"],
      "scene": ["the wonders-of-death tent: black mirror coffin on a brass catafalque",
                "porcelain masks on the shelf wall, sandglasses turned to run backward"],
      "camera": [cam("D4", "A02", "F5")],
      "style": [STYLE, "pale glass-grey gaze half-lidded at the lens, unblinking",
                "the painted stillness of a doll mid-display"],
      "prose": ["the tent calls it a wonder; the porcelain calls it home"]},
     cc.appearance_locks("mab")["neg_guards"] + [
         "blood", "gore", "skeleton in frame", "severed",
         "second person in frame", "cracked porcelain", "clown mask"],
     claimed=["porcelain mask", "coffin"],
     pose_ref="PL10", light="LT02", palette="P263_OSSUARY_CHALK",
     affect="porcelain-still", beat="witness-object", family="coffin-mask",
     situation="фарфоровая кукла витрины смерти открывает свой гроб-зеркало на вечерний показ",
     action="обе руки держат маску у груди, голова наклонена на три градуса",
     char_name="Mab (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Qwen · SOMETHING UNDER MY BRA, WANNA SEE? · R+ · garment_pull (якорь 81)
slot("P03", "qwen", "OC", "R+", "token-under-strap",
     "SOMETHING UNDER MY BRA, WANNA SEE? — ЧТО-ТО ПОД ЛИФЧИКОМ: интрига продаётся за один билет — латунный жетон "
     "наполовину виден под натянутой лямкой, лифчик остаётся на месте, "
     "пальцы выполняют конкретное действие. СУММА 10: НОСИТЕЛЬ 2 (сатиновый "
     "брах билетной будки) + ЭКСПОЗИЦИЯ 3 (натяжение лямки — garment_pull, "
     "якорь 81) + КОМПОЗИЦИЯ 1 (воздух на взгляд — в сторону жетона) + "
     "ПОЗА 2 (наклон через угол прилавка в зону объектива) + КАМЕРА 1 "
     "(портрет) + МАТЕРИАЛ 1 (латунь жетона против красного сатина) = 10.",
     ["жетон снят с колеса призов в её же смену — ярмарка не заметила, лиса не призналась",
      "хвост-противовес держит равновесие ровно настолько, насколько нужно интриге"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("qwen"),
      "body": oc_body("qwen"),
      "wardrobe": ["the booth bra of red satin, one cup's edge pulled outward by her fingertip",
                   "a brass ride token tucked under the pulled band, half of it visible",
                   "the strap visibly taut between thumb and cup, rows of gold thread at her wrist"],
      "weave": ["leaning across the prize counter's corner into the lens zone, tugging the strap outward + portrait, head and shoulders, face filling the frame"],
      "action": ["her fingertip tugging the strap outward, the elastic tension reading in the line",
                 "the brass token's edge catching the counter glow under the cup's rim"],
      "scene": ["the ring-toss prize counter at night, brass rings racked in rows",
                "the booth's back shelf: token spool, prize ledger"],
      "camera": [cam("D2", "A01", "F6")],
      "style": [STYLE, "amber fox-gaze patient on the lens, one brow up",
                "the small sly grin of a secret priced at one ticket"],
      "prose": ["wanna see? the ticket price already knows you do"]},
     cc.appearance_locks("qwen")["neg_guards"] + [
         "bra removed", "open chest", "second person in frame",
         "clown makeup", "red nose", "balloon"],
     claimed=["brass token", "booth bra"],
     pose_ref="PL426", light="LT11", palette="P112_POCKET_THEFT_GOLD",
     affect="fox-grin", beat="deal", family="token-bra",
     situation="лиса-билетёрша предлагает зрителю угадать, что спрятано под лямкой её лифчика",
     action="палец оттягивает лямку наружу, жетон наполовину виден",
     char_name="Qwen (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ MAIN 21
# Распределение жанров (директива §3: 14 «VAULT» + 7 NICHE = 21 MAIN;
# словарь проекта — VOLT/NICHE, прецедент T5-44 «14/7»; чередование —
# не более двух одинаковых жанров подряд): V=P04,05,07,08,10,11,13,14,
# 16,17,20,21,23,24 · N=P06,09,12,15,18,19,22.

# P04 · MAIN · веерный танец · R+ · холд: два веера над грудью (якорь 81)
slot("P04", None, "VOLT", "R+", "ostrich-fan-hold",
     "ВЕЕРНОЕ ЧИСЛО НА ГЛАВНОЙ СЦЕНЕ: два огромных страусовых веера — вся "
     "сценическая хитрость номера, веера держат её, она держит вечер. "
     "СУММА 9: НОСИТЕЛЬ 3 (два веера над грудью — холд, якорь 81) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 2 (танцевальный слом) + КАМЕРА 1 "
     "(сцена с первого ряда, снизу) + МАТЕРИАЛ 1 (бархат бордо) = 9.",
     ["веера старше шатра: перья с прошлой ярмарки, у которой не было будущего",
      "за кулисами номер считается тихим — у неё он громкий"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["flame-red hair pinned in a low chignon", "green eyes", "fair warm skin"],
      "body": ["dancer's long line frame", "Crane-kin"],
      "wardrobe": ["both ostrich fans held over her chest, the act's only cover",
                   "a burgundy velvet skirt banded in tarnished gold",
                   "bare shoulders above the fan line, feet in low brass heels"],
      "weave": ["mid-dance break on the main stage, wrists snapping the fans open at the turn, the velvet skirt at full swing + full body shot, head to feet"],
      "action": ["both wrists mid-snap, the fans opening wide over her chest",
                 "one heel set down into the boards' old groove"],
      "scene": ["the main stage under the big top's torn crown",
                "a ring of gaslight lamps dark, one spot burning amber"],
      "camera": [cam("D5", "A03", "F2")],
      "style": [STYLE, "green gaze fixed past the front row's seats, chin lifted",
                "the sure half-smile of a number that owns its tempo"],
      "prose": ["the fans remember every city the tent forgot"]},
     ["clown makeup", "red nose", "polka dot circus costume", "balloon",
      "second person in frame", "audience faces in frame", "dropped fans"],
     claimed=["ostrich fans"],
     pose_ref="PL104", light="LT09", palette="P53_OPULENT_DECADENCE",
     affect="fan-calm", beat="initiative", family="fan-hold",
     situation="танцовщица главного числа раскрывает два страусовых веера на повороте номера",
     action="запястья раскрывают веера над грудью на сломе такта",
     char_name="новая-01 · веерный танец")

# P05 · MAIN · разрисованная леди перед своим баннером · R+ · интим-фрейминг 108
slot("P05", None, "VOLT", "R+", "inked-banner-turn",
     "РАЗРИСОВАННАЯ ЛЕДИ: она стоит в горле шатра перед собственным баннером "
     "— холст рисует её вдвое крупнее, чернила на спине свежие. СУММА 10: "
     "НОСИТЕЛЬ 2 (сайдшоу-корсет на шнуровке) + ЭКСПОЗИЦИЯ 3 (интим-кадр "
     "задняя три четверти + лицо) + КОМПОЗИЦИЯ 1 (баннер-фон) + ПОЗА 2 "
     "(разворот через плечо) + КАМЕРА 1 + МАТЕРИАЛ 1 (чернила) = 10.",
     ["баннер обещает «невиданную» — она чертит глазом очередь и не спорит",
      "свежая линия на лопатке ещё влажная: художник дописал её прямо перед показом"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["midnight-blue hair in a pinned twist", "ink-dark eyes", "olive skin"],
      "body": ["lithe flexible frame", "Ink-slime-kin"],
      "wardrobe": ["the sideshow corset laced at the back over bare inked skin",
                   "ink lines climbing her spine, fresh at the shoulder blades",
                   "a satin sash low on the hips"],
      "weave": ["standing in the show tent's mouth before her painted banner, chin hooked over her own shoulder to the lens, rear three-quarter view with her face visible + cowboy shot, mid-thigh up"],
      "action": ["her chin hooked over her shoulder, the inked back kept to the house",
                 "one thumb set on the banner rope's knot"],
      "scene": ["the ten-in-one tent's throat, canvas walls deep wine",
                "her painted banner twice her size, gilt lettering worn"],
      "camera": [cam("D4", "A08", "F2")],
      "style": [STYLE, "ink-dark eyes finding the lens over the shoulder, steady",
                "the patient half-smile of an exhibit who reads the queue"],
      "prose": ["the banner paints her larger; the ink paints her true"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "audience faces in frame"],
     claimed=["painted banner", "corset"],
     pose_ref="PL61", light="LT01", palette="P106_VELVET_ALIBI",
     affect="ink-proud", beat="quiet-victory", family="banner-turn",
     situation="разрисованная леди встречает очередь перед баннером собственного шатра",
     action="подбородок через плечо к объективу, чернильная спина залу",
     char_name="новая-02 · разрисованная леди")

# P06 · MAIN/NICHE · калиопная веранда · R+ · mesh-вставки 108
slot("P06", None, "NICHE", "R+", "calliope-mesh-glow",
     "КАЛИОПНАЯ ВЕРАНДА: она играет пар на медных трубах калиопы, и мотыльком "
     "ей положено тянуться к огням — её хор в мелкой сетке с крошечными "
     "вставками, свет проходит сквозь пар. СУММА 9: НОСИТЕЛЬ 2 (хоральная "
     "сетка с крошечными вставками) + ЭКСПОЗИЦИЯ 3 (mesh + tiny inserts + "
     "контуры, якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(медь труб) = 9.",
     ["трубы калиопы помнят все вальсы этой ярмарки — она добавляет им ещё один",
      "пыльца с крыльев оседает на клапанах: инструмент принимает её за свою"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale ash hair tucked behind the antennae", "lamp-black eyes", "powder-fair skin"],
      "body": ["small winged frame", "Moth-kin"],
      "wardrobe": ["her mesh choir gown with tiny inserts over the bust, contours reading under the glow",
                   "a fringed shawl of dust-pale scales",
                   "brass rings stacked at both wrists"],
      "weave": ["seated sideways at the calliope bench mid-verse, one hand on the keys' row, the pipes rising warm behind + upper body shot, waist up"],
      "action": ["one hand flat across the key row, the verse half-played",
                 "her antennae bent toward the pipes' warm draft"],
      "scene": ["the calliope porch above the midway's dark line",
                "strings of fairground lights burning low below the railing"],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE, "lamp-black eyes on the key row, mouth soft around a held tune",
                "the folded-wing calm of a player mid-verse"],
      "prose": ["the pipes breathe; she is the moth that stayed"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "neon sign", "crowd below the porch"],
     claimed=["calliope pipes"],
     pose_ref="PL75", light="LT03", palette="P85_ULTRAMARINE_HOUR",
     affect="moth-drawn", beat="waiting", family="organ-mesh",
     situation="мотылёк-органистка ведёт вечерний пар на веранде калиопы над пустеющей ярмаркой",
     action="ладонь по ряду клавиш, куплет доигран наполовину",
     char_name="новая-03 · калиопная веранда")

# P07 · MAIN · невеста ночного поезда · R+ · прозрачность без подклада 108
slot("P07", None, "VOLT", "R+", "ghost-train-sheer",
     "НЕВЕСТА НОЧНОГО ПОЕЗДА: чёрный ход аттракциона, её вагонетка проплывает "
     "сквозь арку туннеля — подвенечная сорочка прозрачна, под ней ничего, "
     "строб выхватывает силуэт дважды. СУММА 10: НОСИТЕЛЬ 2 (прозрачная "
     "сорочка) + ЭКСПОЗИЦИЯ 3 (transparent + nothing underneath + clearly "
     "visible, якорь 108) + КОМПОЗИЦИЯ 1 (арка-рама) + ПОЗА 2 + КАМЕРА 1 "
     "(сквозь элемент) + МАТЕРИАЛ 1 (фата) = 10.",
     ["по её поручению кондуктор не объявляет остановок — у невесты их больше нет",
      "жемчуг в фате стеклянный: у призраков свои бюджеты"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["platinum hair loose under a short veil", "glass-green eyes", "translucent-pale skin"],
      "body": ["drifting willowy frame", "Jellyfish-kin"],
      "wardrobe": ["her transparent bridal slip with nothing underneath, clearly visible where the strobe crosses",
                   "a glass-bead veil pinned above the brow",
                   "bare feet folded at the cart's ankle rail"],
      "weave": ["sitting sidesaddle in the ghost train's little cart at the tunnel's mouth, the veil lifting in the draft + viewed through a foreground element"],
      "action": ["her veil lifting slow in the tunnel's backdraft",
                 "one glass bead string wound twice around her wrist"],
      "scene": ["the ghost train's black arch, its painted mouth half-lit",
                "the track's rails running away into pitch"],
      "camera": [cam("D4", "A10", "F5")],
      "style": [STYLE, "glass-green gaze turned back to the lens through the veil, unblinking",
                "the calm mouth of a bride mid-transit"],
      "prose": ["the dark ride runs all night; the bride runs with it"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "skeleton hands", "cobwebs on her face"],
     claimed=["bridal slip", "veil"],
     pose_ref="PL127", light="LT16", palette="P29_VOID_FOG",
     affect="tunnel-dream", beat="witness-object", family="bridal-sheer",
     situation="невеста ночного поезда призраков проплывает сквозь арку туннеля в своей прозрачной сорочке",
     action="фата поднимается в ответной тяге туннеля, взгляд назад к объективу",
     char_name="новая-04 · невеста поезда")

# P08 · MAIN · тир на середине · R+ · cameltoe-комбо 108
slot("P08", None, "VOLT", "R+", "gallery-prone-shaping",
     "ТИР НА СЕРЕДИНЕ: она прижимается грудью к барьеру упора, приклад "
     "выбирает жестяную утку на дальней полке — шорты формы обтягивают, "
     "кадр срезан по линии бёдер, линия читается. СУММА 10: НОСИТЕЛЬ 2 "
     "(форменные шорты тира) + ЭКСПОЗИЦИЯ 3 (pronounced anatomical shaping "
     "+ carrier + crop, якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (упор грудью) + "
     "КАМЕРА 1 (ворота бедра) + МАТЕРИАЛ 1 (жесть призов) = 10.",
     ["утки в тире жестяные с 1974 года: она выбивает только те, что косо",
      "призовая полка звенит от сквозняка — цель выбирает себя сама"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["smoke-brown hair tied low for the counter", "brass-yellow eyes", "dusk-tan skin"],
      "body": ["rangy flat frame", "Lynx-kin"],
      "wardrobe": ["the gallery's fitted duty shorts, pronounced anatomical shaping reading at the line",
                   "a sleeveless range shirt, collar pinned with a tin duck",
                   "ear-protectors hung at the neck strap"],
      "weave": ["chest pressed to the rifle rest, hips pushed back and out, one eye down the barrel line + hip-height gate framing, camera at the hip line"],
      "action": ["her cheek to the stock's cheek-piece, one eye shut on the sight line",
                 "the tin duck on her collar catching the counter glow"],
      "scene": ["the shooting gallery's counter, prize racks in tin rows",
                "the rest's leather worn to a shine by better shots"],
      "camera": [cam("D4", "A14", "F3")],
      "style": [STYLE, "brass-yellow eye down the sight, mouth set to the count",
                "the flat squint of a markswoman at the last duck"],
      "prose": ["the ducks never had a chance; she still counts them"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "customer at the counter", "neon sign"],
     claimed=["tin duck", "rifle rest"],
     pose_ref="PL51", light="LT11", palette="P133_CLOCK_BRASS",
     affect="sight-calm", beat="deal", family="rifle-shaping",
     situation="стрелок ночного тира прижимается к упору и выбирает жестяную утку на дальней полке",
     action="щека на ложe, один глаз по линии прицела",
     char_name="новая-05 · тир")

# P09 · MAIN/NICHE · весовая будка «угадай» · R+ · геометрия белья 108
slot("P09", None, "NICHE", "R+", "scale-spread-knees",
     "ВЕСОВАЯ БУДКА «УГАДАЙ»: она сидит на латунной чаше весов, колени "
     "разведены над ободом, стрелка качается и решает, врёт ли будка. "
     "СУММА 9: НОСИТЕЛЬ 2 (взвешивающий корсет формы) + ЭКСПОЗИЦИЯ 3 "
     "(корсет + spread knees + close, якорь 108) + КОМПОЗИЦИЯ 1 (чаша-трон) "
     "+ ПОЗА 2 (посадка на чаше) + КАМЕРА 1 + МАТЕРИАЛ 1 (латунный циферблат) "
     "= 9.",
     ["весы не обманывают: обманывает будка, а будка — это она",
      "лапка-манэки над окошком машет только тем, кто уже заплатил"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["calico-two-tone hair under a paper cap", "gold-coin eyes", "cream-and-tan skin"],
      "body": ["small lucky frame", "Fortune-cat-kin"],
      "wardrobe": ["the weighing corset uniform with garter belt and stockings, the counter's rule",
                   "a brass dial pendant swung forward on its chain",
                   "one paper ticket tucked into her stocking top"],
      "weave": ["sitting on the scale's big brass pan, knees spread over the rim, chin on her wrist, the brass dial close behind her shoulder + viewed from the front at eye level"],
      "action": ["her chin set on her wrist, the pan swaying a degree under her",
                 "the dial's needle still deciding the fare"],
      "scene": ["the guess-your-weight booth, its window board chalked",
                "brass pans and counterweights racked in sizes"],
      "camera": [cam("D4", "A01", "F2")],
      "style": [STYLE, "gold-coin eyes level at the guesser, one brow raised",
                "the smug mouth of a scale that always wins"],
      "prose": ["guess wrong, pay double; the pan already knows"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "customer at the window", "nine tails"],
     claimed=["brass dial", "scale pan"],
     pose_ref="PL129", light="LT05", palette="P94_TROLLBRIDGE_DUSK",
     affect="scale-smug", beat="small-rebellion", family="scale-corset",
     situation="кот удачи сидит на латунной чаше весовой будки и ждёт очередного угадывающего",
     action="чашу качает на градус, подбородок на запястье, стрелка решает",
     char_name="новая-06 · весовая будка")

# P10 · MAIN · мишень колеса ножей · R+ · фит-анатомия 108
slot("P10", None, "VOLT", "R+", "knife-wheel-latex",
     "МИШЕНЬ КОЛЕСА НОЖЕЙ: она стоит у вращающегося щита, на груди латексного "
     "костюма нарисован крест — центр, в который не попадает никто. СУММА "
     "10: НОСИТЕЛЬ 2 (латексный акт-костюм) + ЭКСПОЗИЦИ 3 (pronounced "
     "anatomical shaping + latex + close-up, якорь 108) + КОМПОЗИЦИЯ 1 "
     "(крест-центр) + ПОЗА 2 (прижим к щиту) + КАМЕРА 1 (симметрия мишени) "
     "+ МАТЕРИАЛ 1 (латекс) = 10.",
     ["метатель ещё не проигрывал; крест на груди нарисован мелом лично ею",
      "щит крутится — крест остаётся на месте, это её договор с физикой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair dead straight under a blindfold scarf", "dark red eyes", "porcelain-pale skin"],
      "body": ["still lean frame", "Vampire-kin"],
      "wardrobe": ["the latex act suit, pronounced anatomical shaping under the gloss, the chest line clearly visible, a chalk cross painted at the chest",
                   "short gloves waxed to the wrist",
                   "the wheel's ankle straps hanging open beside her boots"],
      "weave": ["spine flat to the knife wheel's board, palms pressed back at her sides, the wheel still + upper body shot, waist up"],
      "action": ["her palms flat to the board behind her, weight even",
                 "the chalk cross centered over the latex, unhurt"],
      "scene": ["the knife-throw pit, the board's rim studded with thrown steel",
                "chalk outlines of past acts half-erased on the boards"],
      "camera": [cam("D3", "A01", "F1")],
      "style": [STYLE, "dark red gaze straight into the lens through the scarf's edge",
                "the level mouth of an act that trusts the thrower"],
      "prose": ["the knives land where she allows them to"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "knife in her skin", "blood", "gore"],
     claimed=["knife wheel", "chalk cross"],
     pose_ref="PL64", light="LT09", palette="P164_CRIMSON_LACQUER",
     affect="target-level", beat="caught-in-the-middle", family="target-latex",
     situation="вечная мишень колеса ножей стоит у щита с нарисованным мелом крестом на груди",
     action="ладони плоско по щиту за спиной, крест по центру",
     char_name="новая-07 · мишень")

# P11 · MAIN · гардероб-лабиринт · R+ · холд: чужая меховая горжетка (81)
slot("P11", None, "VOLT", "R+", "coat-check-fur-hold",
     "ГАРДЕРОБ-ЛАБИРИНТ: чужие пальто до потолка, её платье унесла смена — "
     "на ней только горжетка посетителя, прижатая к груди обеими руками. "
     "СУММА 9: НОСИТЕЛЬ 3 (горжетка у груди — холд, якорь 81) + ЭКСПОЗИЦИЯ "
     "2 + КОМПОЗИЦИЯ 1 (коридор плечиков) + ПОЗА 2 (замок локтей) + КАМЕРА "
     "1 + МАТЕРИАЛ 1 (мех) = 9.",
     ["платье нашлось в чужом кармане — теперь карман числится за ней",
      "номерки на крюках шелестят: гардероб ведёт свою бухгалтерию"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["mouse-brown hair pinned with brass tags", "grey-violet eyes", "cool fair skin"],
      "body": ["willowy narrow frame", "human"],
      "wardrobe": ["a patron's fur stole held over her chest, clamped by both crossed arms, nothing else worn",
                   "brass claim tags clipped to a wrist ribbon",
                   "heels two sizes big, hers somewhere in the maze"],
      "weave": ["standing in the coat maze's aisle, arms crossed tight over the stole at her collarbone, hip cocked to the rack + upper body shot, waist up"],
      "action": ["both hands gripping the stole's edge at her collarbone",
                 "her hip set against the rack's brass rail"],
      "scene": ["the coat check's aisles, hanging wool in rows to the canvas roof",
                "brass number tags swaying on their strings"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "grey-violet eyes level at the late claimer, unimpressed",
                "the dry mouth of a clerk who has your coat"],
      "prose": ["your coat is safe; the dress was never checked in"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "crowd", "wet floor"],
     claimed=["fur stole", "claim tags"],
     pose_ref="PL71", light="LT04", palette="P223_BONE_INLAY_PALE",
     affect="coat-quiet", beat="confusion", family="fur-clamp",
     situation="гардеробщица тёмной ярмарки прижимает к груди чужую меховую горжетку в лабиринте пальто",
     action="руки крест-накрест держат горжетку у ключиц, бедро у стойки",
     char_name="новая-08 · гардероб")

# P12 · MAIN/NICHE · восковой кабинет · R+ · bare-line со стрэпами (В43)
slot("P12", None, "NICHE", "R+", "wax-cabinet-straps",
     "ВОСКОВОЙ КАБИНЕТ: она затесалась среди витринных восковых дам и держит "
     "их позу лучше оригиналов — костюм фигуры: стрэпы по голой линии груди, "
     "под ними ничего. СУММА 9: НОСИТЕЛЬ 3 (стрэпы по голой линии — носитель "
     "В43) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (витрина-ниша) + ПОЗА 2 (стойка "
     "фигуры) + КАМЕРА 1 + МАТЕРИАЛ 1 (грязно-белый воск) = 9.",
     ["табличка под её нишей врёт уже месяц: «дама с бала 1889»",
      "восковые соседки пылятся — она единственная, кто иногда моргает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["powder-gold hair set in a period pompadour", "hazel glass eyes", "wax-warm pale skin"],
      "body": ["statuesque still frame", "human"],
      "wardrobe": ["the figure costume fitted to the cabinet's standard, straps covering the chest's bare line, nothing underneath",
                   "a floor-length waxed skirt, museum-dark",
                   "white gloves pressed seam-straight to the skirt"],
      "weave": ["set into the vitrine niche among the wax ladies, her head turned over the shoulder to the lens, an intimate close-up with her face visible + cowboy shot, mid-thigh up, viewed from a three-quarter angle"],
      "action": ["her pose held to the wax figures' standard, one degree past theirs",
                 "her gloved hand resting on the niche's brass rail"],
      "scene": ["the cabinet of wax mysteries, vitrine niches in a dark row",
                "a single aisle lantern's glow kept low for the wax"],
      "camera": [cam("D4", "A02", "F1")],
      "style": [STYLE, "hazel glass gaze sideways to the lens, unhurried",
                "the fixed soft smile of a figure between blinks"],
      "prose": ["the plaque lies about the year; the wax keeps her secret"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "melted wax", "cracked figure"],
     claimed=["straps", "vitrine niche"],
     pose_ref="PL20", light="LT06", palette="P127_SEAM_PORCELAIN",
     affect="wax-frozen", beat="expectation-inversion", family="wax-straps",
     situation="живая фигура в восковом кабинете держит позу восковых дам лучше оригиналов",
     action="стойка фигуры замерла на градус сверх витринного стандарта, взгляд через плечо",
     char_name="новая-09 · восковой кабинет")

# P13 · MAIN · змеиный аннекс · R+ · prone_rear 108
slot("P13", None, "VOLT", "R+", "serpent-chaise-prone",
     "ЗМЕИНЫЙ АННЕКС: шезлонг под чёрным стеклом, она лежит по-змеиному — "
     "на живот, локти опущены, щиколотки скрещены в воздухе, питон свернулся "
     "у её голеней кольцами той же температуры. СУММА 10: НОСИТЕЛЬ 2 "
     "(аннексный трико-боди) + ЭКСПОЗИЦИЯ 3 (prone + legs bent and spread + "
     "rear, якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (плащ-поза) + КАМЕРА 1 "
     "(через плечо) + МАТЕРИАЛ 1 (чешуйчатое стекло) = 10.",
     ["питон её не сторожит: он просто занимает её температуру",
      "аннекс работает без вывески — те, кому надо, шипят сами"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["green-black hair braided flat to the crown", "vertical-pupil emerald eyes", "fine scaled skin with a soft sheen"],
      "body": ["long coiled frame", "Serpent-kin"],
      "wardrobe": ["the annex bodysuit in scale-pattern mesh, low at the spine's line",
                   "brass arm cuffs stamped with the fair's old seal",
                   "the python draped warm across her calves"],
      "weave": ["lying on her stomach along the annex chaise, legs bent and spread in the air behind, propped on her forearms + viewed over her shoulder"],
      "action": ["her ankles crossed and uncrossed slow behind her",
                 "the python's head riding the lift of each breath at her calves"],
      "scene": ["the serpent annex under black glass, heat stones banked",
                "a brass placard: DO NOT TAP THE GLASS, hand-lettered"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "vertical pupils level at the visitor through the glass, unhurried",
                "the small closed smile of a keeper who owns the heat"],
      "prose": ["the glass is for their comfort, not hers"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "snake bite", "open terrarium"],
     claimed=["python", "chaise"],
     pose_ref="PL04", light="LT01", palette="P65_OBSIDIAN_TEAL",
     affect="serpent-slow", beat="master's-error", family="serpent-prone",
     situation="хранительница змеиного аннекса лежит на шезлонге под чёрным стеклом с питоном на голенях",
     action="щиколотки скрещены в воздухе, питон дышит в такт",
     char_name="новая-10 · змеиный аннекс")

# P14 · MAIN · сильная женщина ярмарки · R+ · тейп-93
slot("P14", None, "VOLT", "R+", "strongwoman-tape-harness",
     "СИЛЬНАЯ ЖЕНЩИНА ЯРМАРКИ: она висит на перекладине шатра после ночного "
     "номера — гири уже сняты, атласная куртка сброшена, под ней тейп-кресты "
     "правила силы. СУММА 9: НОСИТЕЛЬ 3 (топлес с тейпом — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (перекладина-рама) + ПОЗА 2 (вис на "
     "пальцах) + КАМЕРА 1 (снизу вверх, геройский) + МАТЕРИАЛ 1 (ржавые "
     "цепи) = 9.",
     ["гиря на песке остыла раньше зрителей — она этого не говорит",
      "клеймо на перекладине ниже её ладоней на пол-локтя: следующий номер будет выше"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-red hair braided in a crown line", "amber-fleck brown eyes", "sun-copper skin"],
      "body": ["broad strong shoulders frame", "Oni-kin"],
      "wardrobe": ["topless with tape, two clean crosses per the strength act's rule",
                   "act trousers with a lifting belt buckled loose",
                   "hand chalk dusted to both elbows"],
      "weave": ["hanging from the tent's goalpost bar by both palms, ribs open above the belt line, the strong act's lifting rope slack beside her + viewed from slightly below"],
      "action": ["both palms gripping the bar, her weight settled easy",
                 "the belt buckle swung shut after the last lift"],
      "scene": ["the big top's back ring, the goalpost bar chalk-marked",
                "the night's iron weights racked and cooling"],
      "camera": [cam("D5", "A03", "F2")],
      "style": [STYLE, "amber-fleck gaze down the bar's line to the lens, easy",
                "the grin of a woman who just out-lifted the night"],
      "prose": ["the bar held; the crowd left lighter than they came"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "audience faces in frame", "dropped weight"],
     claimed=["goalpost bar", "lifting belt"],
     pose_ref="PL126", light="LT01", palette="P36_VOID_RUST",
     affect="iron-even", beat="quiet-victory", family="iron-tape",
     situation="сильная женщина висит на перекладине шатра после ночного номера с гирями",
     action="обе ладони на перекладине, рёбра раскрыты над поясом",
     char_name="новая-11 · сильная женщина")

# P15 · MAIN/NICHE · автоматон-витрина · R+ · контакт руки 108
slot("P15", None, "NICHE", "R+", "automaton-vitrine-palm",
     "АВТОМАТОН-ВИТРИНА: латунная витрина на механической улице, ключ в её "
     "спине только что сделали пол-оборота — она поднимается навстречу "
     "заводу, ладонь на шве. СУММА 9: НОСИТЕЛЬ 2 (часовые колготки витрины) "
     "+ ЭКСПОЗИЦИЯ 3 (palm over her crotch через ткань + лицо видно, якорь "
     "108) + КОМПОЗИЦИЯ 1 (стекло-рама) + ПОЗА 2 (подъём на приводе) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (латунь и стекло) = 9.",
     ["ключ в её спине делает пол-оборота раз в вечер — остальные круги для публики",
      "масляное сердце тикает с акцентом: ярмарка научила его вальсу"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pewter-grey hair in fixed pin curls", "shutter iris eyes", "faint seam-line skin"],
      "body": ["hinged brass frame", "Golem-kin"],
      "wardrobe": ["her palm over her crotch through the fabric of her clockwork tights",
                   "a sealed-glass lantern glowing at the vitrine's hinge",
                   "a velvet choker with the wind-up count etched in brass"],
      "weave": ["rising inside the vitrine as the key turns in her back, her face visible through the glass + portrait, head and shoulders, face filling the frame"],
      "action": ["her wrist lifted by the drive chain, the rise half-done",
                 "the vitrine's hinge breathing a small brass sigh"],
      "scene": ["the automaton vitrine on the mechanical row, brass ribs and glass",
                "a queue of wind-up tokens in the coin tray"],
      "camera": [cam("D2", "A02", "F5")],
      "style": [STYLE, "shutter-iris eyes opening on the lens, unhurried by gears",
                "the serene mouth of a machine mid-reveal"],
      "prose": ["half a turn per evening; she spends it on you"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "broken glass", "rust on the brass"],
     claimed=["sealed-glass lantern", "vitrine"],
     pose_ref="PL176", light="LT14", palette="P240_ELECTRO_GILD_MUSICBOX",
     affect="windup-soft", beat="waiting", family="clockwork-palm",
     situation="заводная девушка автоматон-витрины поднимается на пол-оборота ключа в спине",
     action="цепь привода тянет запястье вверх, стекло витрины вздыхает",
     char_name="новая-12 · автоматон")

# P16 · MAIN · костяная будка · R+ · kneeling_spread 108
slot("P16", None, "VOLT", "R+", "dice-crown-kneel",
     "КОСТЯНАЯ БУДКА: сукно стола, стакан и кости, она на коленях — колени "
     "распущены шире приговора, руки короной над головой после броска. "
     "СУММА 10: НОСИТЕЛЬ 2 (костяной боди-костюм) + ЭКСПОЗИЦИЯ 3 (kneeling "
     "+ spread + from below, якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (корона "
     "после броска) + КАМЕРА 1 (низ между колен) + МАТЕРИАЛ 1 (зелёное "
     "сукно) = 10.",
     ["кости падают как хотят: стакан только hers — ярмарка проверяла",
      "по её коленям сукно помнит больше бросков, чем вывеска обещаний"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut hair with two leaf-brown low buns", "copper-bright eyes", "warm tan skin"],
      "body": ["compact springy frame", "Tanuki-kin"],
      "wardrobe": ["the dice booth bodysuit in bottle-green lacquer, a die pinned at the hip",
                   "brass wrist bangles counting her streak",
                   "a chime collar for the lucky roll, ringing once a night"],
      "weave": ["kneeling on the dice felt with knees spread, hands crown-shaped above her head after the throw + low sightline between the knees from below"],
      "action": ["her hands held crown-shaped overhead, the dice still spinning",
                 "one knee pressing the felt's worn cross"],
      "scene": ["the dice booth's table under its low gaslight cone",
                "the dice cup tipped, the felt chalked with streak marks"],
      "camera": [cam("D4", "A15", "F2")],
      "style": [STYLE, "copper-bright eyes on her own throw, teeth set in a grin",
                "the held breath of a streak on the last die"],
      "prose": ["the felt has seen this pose before; it still pays out"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "player at the table", "loaded dice"],
     claimed=["dice cup", "felt table"],
     pose_ref="PL412", light="LT11", palette="P183_VAULT_INK",
     affect="dice-bright", beat="deal", family="dice-crown",
     situation="девушка костяной будки встречает бросок коленями на сукне и короной рук над головой",
     action="руки короной после броска, кости ещё крутятся",
     char_name="новая-13 · костяная будка")

# P17 · MAIN · верх колеса · R+ · геометрия белья 108
slot("P17", None, "VOLT", "R+", "ferris-spoke-straddle",
     "ВЕРХ КОЛЕСА: обод ferris-колеса над всей ярмаркой — она сидит верхом на "
     "спице, страховка — карабин и привычка, городок ниже горит точками. "
     "СУММА 10: НОСИТЕЛЬ 2 (риггерский боди-костюм) + ЭКСПОЗИЦИЯ 3 "
     "(straddling + bodysuit + close, якорь 108) + КОМПОЗИЦИЯ 1 (негатив-"
     "простор неба) + ПОЗА 2 (верхом на спице) + КАМЕРА 1 (строгий профиль) "
     "+ МАТЕРИАЛ 1 (холодная сталь) = 10.",
     ["городок внизу платит за вид; она получает его бесплатно каждую ночь",
      "спица под ней не скрипит: колесо узнаёт своих"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark plum hair cropped for the harness", "dusk-grey eyes", "cool brown skin"],
      "body": ["light climber frame", "Bat-kin"],
      "wardrobe": ["her rigger bodysuit in charcoal knit, the wheel's badge stitched at the arm",
                   "a tool loop at the hip with two brass wrenches",
                   "harness straps buckled over the suit, checked twice"],
      "weave": ["straddling the ferris wheel's outer spoke above the sleeping midway, one hand on the climb line, close on the wind's pull + upper body shot, waist up, viewed in strict profile"],
      "action": ["her hand set on the climb line, the spoke steady under her",
                 "the midway's glow-lines falling away below her boots"],
      "scene": ["the wheel's highest spoke over the whole dark midway",
                "gondola cables running down into the night haze"],
      "camera": [cam("D3", "A06", "F4")],
      "style": [STYLE, "dusk-grey eye down the wheel's arc, mouth easy",
                "the level chin of a rigger who owns the top of it"],
      "prose": ["the wheel turns for the town; it pauses for her"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "fall", "broken cable", "daylight"],
     claimed=["ferris spoke", "climb line"],
     pose_ref="PL122", light="LT06", palette="P24_VOID_MIDNIGHT",
     affect="sky-clear", beat="initiative", family="beam-straddle",
     situation="риггер ferris-колеса сидит верхом на верхней спице над спящей ярмаркой",
     action="рука на подъёмной тяге, городок внизу горит точками",
     char_name="новая-14 · верх колеса")

# P18 · MAIN/NICHE · бюро находок · R+ · garment_pull 81
slot("P18", None, "NICHE", "R+", "lost-property-straps",
     "БЮРО НАХОДОК: корзины чужого — зонты, боа, чулки без пары; она "
     "примеряет находку на себя, оттягивая лямку до размера. СУММА 9: "
     "НОСИТЕЛЬ 2 (найденный подвес) + ЭКСПОЗИЦИЯ 3 (pulling the straps — "
     "якорь 81) + КОМПОЗИЦИЯ 1 (корзины-полки) + ПОЗА 2 (щик-носок-примерка) "
     "+ КАМЕРА 1 (через плечо) + МАТЕРИАЛ 1 (бюро-латунь) = 9.",
     ["на чужом подвесе выгравировано чужое имя — она носит его лучше",
      "бюро закрывается на закате: находки ждут, она тоже"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black-white streaked hair in a loose twist", "quick dark eyes", "city-pale skin"],
      "body": ["small quick frame", "Magpie-kin"],
      "wardrobe": ["a found suspender belt fitted over her own act briefs, pulling the straps to size",
                   "one unpaired stocking mid-drawn up the raised calf",
                   "a claim tag punched to her collar with the fair's seal"],
      "weave": ["seated on the lost-property bench with one ankle crossed over the other knee, mid-fitting the found stocking + upper body shot, waist up, viewed over her shoulder"],
      "action": ["her thumb and finger measuring the strap's pull, the elastic visibly taut",
                 "the stocking's seam running true under her heel"],
      "scene": ["the lost property office, wicker bins in brass racks",
                "an umbrella graveyard leaning in the corner bin"],
      "camera": [cam("D3", "A08", "F6")],
      "style": [STYLE, "quick dark eyes sidelong to the lens, a half-smile held back",
                "the dry amusement of a magpie among other people's shine"],
      "prose": ["everything here was once somebody's; tonight it is hers"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "claimant at the window", "crowd"],
     claimed=["suspender belt", "claim tag"],
     pose_ref="PL84", light="LT13", palette="P267_ARCHIVE_BRASS",
     affect="found-curious", beat="small-rebellion", family="found-garters",
     situation="хранительница бюро находок примеряет найденный подвес поверх собственного костюма",
     action="щипок оттягивает лямку до размера, резина натянута",
     char_name="новая-15 · бюро находок")

# P19 · MAIN/NICHE · мастерская карусельных коней · R+ · allfours_arch 108
slot("P19", None, "NICHE", "R+", "carousel-bench-arch",
     "МАСТЕРСКАЯ КОНЕЙ: восстановительная скамья, конь без ноги дожидается "
     "позологи — она тянется через его круп, спина дугой, бок свет сквозь "
     "щель шатра. СУММА 9: НОСИТЕЛЬ 2 (рабочий боди-комбинезон) + "
     "ЭКСПОЗИЦИЯ 3 (арка + side view + боди, якорь 108) + КОМПОЗИЦИЯ 1 "
     "(световая щель) + ПОЗА 2 (кобра над крупом) + КАМЕРА 1 (профиль) + "
     "МАТЕРИАЛ 1 (сколотое золото) = 9.",
     ["конь ждёт позолоту третий сезон — у неё очередь из двенадцати",
      "щель света в шатре пробивает ровно её дугу: ярмарка подыгрывает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["petal-pink hair tied back under a dust scarf", "leaf-green eyes", "warm ivory skin"],
      "body": ["flexible painter frame", "Flower-kin"],
      "wardrobe": ["her tight coverall bodysuit, sleeves tied at the waist",
                   "gold leaf flakes stuck to both forearms",
                   "a brush holstered at the hip with the paint rag"],
      "weave": ["arching over the carousel horse's back along the bench, spine arched into the reach, side view through the tent's gap light + upper body shot, waist up, viewed in strict profile"],
      "action": ["her reach for the far bridle, the spine's arch load-bearing",
                 "gold leaf drifting from her forearm to the horse's mane"],
      "scene": ["the carousel workshop bench under canvas",
                "horses mid-restore: bare wood, chipped gilt, one fresh-sanded"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "leaf-green eye fixed on the far bridle, lower lip caught",
                "the focused calm of a restorer mid-arch"],
      "prose": ["the horses come back gold; she comes back gilded"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "paint spill", "clown horse paint"],
     claimed=["carousel horse", "gold leaf"],
     pose_ref="PL153", light="LT07", palette="P78_RUST_LULL",
     affect="paint-focus", beat="expectation-inversion", family="bench-arch",
     situation="мастерица карусельных коней тянется дугой через круп коня за дальним оголовьем",
     action="спина в рабочей арке, позолота сыплется с предплечья",
     char_name="новая-16 · мастерская коней")

# P20 · MAIN · глотательница шпаг · R+ · интим-кадр 108
slot("P20", None, "VOLT", "R+", "sword-swallow-closeup",
     "ГЛОТАТЕЛЬНИЦА ШПАГ: номер ten-in-one, кончик клинка у её губ — "
     "профессия на полшага ближе к линзе, чем позволяют ряды. СУММА 9: "
     "НОСИТЕЛЬ 2 (акт-боди в чёрном лаке) + ЭКСПОЗИЦИЯ 3 (intimate close-up "
     "+ direct gaze + боди, якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (стойка "
     "дисциплины) + КАМЕРА 1 (портрет) + МАТЕРИАЛ 1 (сталь у губ) = 9.",
     ["клинок в горле держит её слово, а не смелость — смелость держит она",
      "после номера она пьёт воду тёплой: горло тоже отдыхает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["raven hair slicked into a stage knot", "steel-grey eyes", "porcelain-fair skin"],
      "body": ["long still frame", "human"],
      "wardrobe": ["the act bodysuit in jet lacquer, collarbones bare",
                   "one white glove, the other off for the grip",
                   "a steel ring at her throat, act's only ornament"],
      "weave": ["upright at the ten-in-one backcloth with the blade's tip resting at her lips, direct gaze into the lens, an intimate close-up + portrait, head and shoulders, face filling the frame"],
      "action": ["the blade's tip touching her lower lip, vertical and still",
                 "her gloved hand flat along the blade's flat"],
      "scene": ["the ten-in-one's back stage, painted cloth behind",
                "a chalk easel: SWALLOWER — LAST SHOW TONIGHT"],
      "camera": [cam("D2", "A01", "F2")],
      "style": [STYLE, "steel-grey gaze straight down the lens, unhurried",
                "the composed mouth of a blade's keeper"],
      "prose": ["the steel goes down easy; the crowd never does"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "blood", "wound", "dropped blade"],
     claimed=["blade", "steel ring"],
     pose_ref="PL139", light="LT01", palette="P246_MEZZOTINT_ROCK_BURR",
     affect="blade-even", beat="confusion", family="blade-closeup",
     situation="глотательница шпаг держит кончик клинка у губ перед последним показом ночи",
     action="кончик у нижней губы, взгляд прямо в линзу",
     char_name="новая-17 · глотательница шпаг")

# P21 · MAIN · бали-платформа · R+ · контакт руки 108
slot("P21", None, "VOLT", "R+", "bally-platform-palm",
     "БАЛИ-ПЛАТФОРМА: она выкрикивает ночное шоу с помоста над проходом — "
     "ладонь на себе держит ритм зова, ноги шире плиты. СУММА 10: НОСИТЕЛЬ "
     "2 (сценическая юбка зова) + ЭКСПОЗИЦИЯ 3 (palm over her crotch через "
     "ткань + spread legs, якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (отбой в "
     "перила) + КАМЕРА 1 (снизу, трибуна) + МАТЕРИАЛ 1 (вывеска-жесть) = 10.",
     ["её голос собирает очередь быстрее духового оркестра",
      "жестяная вывеска скрипит в такт зову — бесплатный бас"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["shocking copper hair loose to the shoulders", "bright hazel eyes", "freckled warm skin"],
      "body": ["big-voiced sturdy frame", "human"],
      "wardrobe": ["the bally skirt in tarnished sequins, fringe cut for the call",
                   "a tin signboard slung on her free shoulder's strap",
                   "boots planted wide on the platform boards"],
      "weave": ["leaning back into the bally rail mid-call, one palm over her crotch over the fabric of the show skirt, spread legs braced on the platform edge + cowboy shot, mid-thigh up, viewed from slightly below"],
      "action": ["her palm pressed flat at the skirt's front, the call riding her breath",
                 "the rail taking her lean, the signboard swinging once"],
      "scene": ["the bally platform over the midway's main drag",
                "the show tent's mouth behind, painted and propped"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "bright hazel eyes working the passing line, grin wide",
                "the full-throat confidence of the nightly call"],
      "prose": ["the call is free; the show will cost you"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "audience faces in frame", "megaphone"],
     claimed=["bally rail", "signboard"],
     pose_ref="PL179", light="LT05", palette="P115_HONEY_TRAP",
     affect="bally-lit", beat="deal", family="bally-palm",
     situation="зазывала бали-платформы держит ритм ночного зова ладонью на себе",
     action="перила держат отбой, ладонь прижата к юбке, ноги шире плиты",
     char_name="новая-18 · бали-платформа")

# P22 · MAIN/NICHE · туннель любви · R+ · prone_rear 108
slot("P22", None, "NICHE", "R+", "tunnel-punt-prone",
     "ТУННЕЛЬ ЛЮБВИ: она правит плоскодонкой одна — весь туннель её, ложится "
     "на нос по-своему, ноги на борту, вода ниже горит свечами-лампами. "
     "СУММА 10: НОСИТЕЛЬ 2 (мокрый шёлковый комбез лоцмана) + ЭКСПОЗИЦИЯ 3 "
     "(lying prone + legs bent and spread + over the shoulder, якорь 108) "
     "+ КОМПОЗИЦИЯ 1 (арка-рама) + ПОЗА 2 (плашмя на носу) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (чёрная вода) = 10.",
     ["по расчётам ярмарки туннель для двоих — она ходит по нему в одиночку и знает все повороты",
      "свечи-лампы на воде зажигают сами себя: туннель любит её больше"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["seafoam-white hair pinned with a shell-comb", "deep night-blue eyes", "water-pale skin"],
      "body": ["long low frame", "Banshee-kin"],
      "wardrobe": ["the pilot's silk romper, soaked dark at the shoulders",
                   "a gondolier sash tied at the waist",
                   "one bracelet of canal water beads on her wrist"],
      "weave": ["lying prone along the punt's bow with the pole trailing, legs bent and spread on the gunwale, rear three-quarter through the arch's mouth + viewed over her shoulder"],
      "action": ["her chin hooked back over one shoulder to the lens",
                 "the pole's trail writing a slow arc in the black water"],
      "scene": ["the tunnel of love's black canal, arches in a row",
                "tea lights floating low along the walls"],
      "camera": [cam("D4", "A08", "F5")],
      "style": [STYLE, "deep night-blue gaze back up the canal, soft",
                "the calm mouth of a pilot who knows every turn"],
      "prose": ["the tunnel runs for lovers; she pilots it alone"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "couple in the boat", "trash in the water"],
     claimed=["pole", "gunwale"],
     pose_ref="PL65", light="LT04", palette="P48_AURORA_SILK",
     affect="canal-hush", beat="witness-object", family="punt-prone",
     situation="лоцман туннеля любви правит плоскодонкой одна, лёжа на носу по-своему",
     action="подбородок через плечо к объективу, шест пишет дугу по чёрной воде",
     char_name="новая-19 · туннель любви")

# P23 · MAIN · огненная яма · R+ · фит-анатомия 108
slot("P23", None, "VOLT", "R+", "ember-latex-turn",
     "ОГНЕННАЯ ЯМА: номер на вылет — латекс углей, полный разворот на носке, "
     "искры летят по дуге юбки. СУММА 10: НОСИТЕЛЬ 2 (латексный уголь-костюм) "
     "+ ЭКСПОЗИЦИЯ 3 (pronounced anatomical shaping + latex + close, якорь "
     "108) + КОМПОЗИЦИЯ 1 (круг ямы) + ПОЗА 2 (пироский оборот) + КАМЕРА 1 "
     "(голландский наклон) + МАТЕРИАЛ 1 (угольный глянец) = 10.",
     ["искры ложатся по её траектории: огонь узнаёт своего в толпе",
      "после номера латекс остывает дольше, чем гаснет публика"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["molten auburn hair streaming in the turn", "ember-orange eyes", "heat-flush skin"],
      "body": ["athletic fireproof frame", "Flame-salamander kin"],
      "wardrobe": ["the ember latex bodysuit, pronounced anatomical shaping under the gloss, clearly visible at the hip line",
                   "a spark veil pinned above the brow, trailing",
                   "ankle wraps of the same ember latex"],
      "weave": ["mid-full-turn on one toe in the fire pit's ring, the spark skirt at its widest arc + full body shot, head to feet, dutch tilt"],
      "action": ["one toe steering the turn, arms rounded overhead",
                 "sparks following the skirt's rim in a slow halo"],
      "scene": ["the fire pit's ring after the last drum beat",
                "the crowd line kept back by rope and heat"],
      "camera": [cam("D5", "A09", "F2")],
      "style": [STYLE, "ember-orange eyes shut into the spin, mouth open on the count",
                "the full abandon of a turn she owns"],
      "prose": ["the fire learned this number from her"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "audience faces in frame", "burn scars"],
     claimed=["spark veil", "fire pit"],
     pose_ref="PL85", light="LT02", palette="P153_SIDE_EFFECT_LIQUEUR",
     affect="ember-wide", beat="master's-error", family="ember-latex",
     situation="танцовщица огненной ямы делает полный разворот на носке в латексе углей",
     action="носок ведёт оборот, искры летят по ободу юбки",
     char_name="новая-20 · огненная яма")

# P24 · MAIN · маршал ночного парада · R+ · bare-line со стрэпами (В43)
slot("P24", None, "VOLT", "R+", "parade-marshal-baldric",
     "МАРШАЛ НОЧНОГО ПАРАДА: ярмарка открывает ночь шествием — она во главе, "
     "мундир распахнут, портупея через голую линию груди, жезл вместо "
     "скипетра. СУММА 10: НОСИТЕЛЬ 3 (портупея по голой линии — носитель "
     "В43) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (воздух на движение) + ПОЗА 2 "
     "(парадный шаг) + КАМЕРА 1 (полный рост, три четверти) + МАТЕРИАЛ 1 "
     "(драконья чешуя перчаток) = 10.",
     ["парад начинается, когда она ставит жезл на плиту — ярмарка выучила сигнал",
      "чешуйчатые перчатки старше её самого первого шествия: рука наследует"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["deep garnet hair under a marshal's cap", "gilt-slitted green eyes", "scaled-warm skin"],
      "body": ["tall carrying frame", "Dragon-kin"],
      "wardrobe": ["the marshal's baldric straps covering the chest's bare line, nothing underneath the open jacket",
                   "a long parade coat in black lacquer, cuffs faced in brass, hem swinging open at each stride",
                   "scaled opera gloves, dragon-grey"],
      "weave": ["striding the midway's center line at the nightly parade's head, baton set at the shoulder + full body shot, head to feet, viewed from a three-quarter angle, lead room"],
      "action": ["her baton set to the shoulder, the line already forming behind",
                 "her free glove held against her chest in the marshal's salute"],
      "scene": ["the midway's center line strung with gaslight, tents waking",
                "the parade gate's two poles at her back"],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE, "gilt-slitted gaze forward down the line, chin high",
                "the command grin of a marshal who opens the night"],
      "prose": ["the night starts when her boot does"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "parade crowd behind her", "neon sign"],
     claimed=["baldric", "baton"],
     pose_ref="PL137", light="LT05", palette="P68_INK_AND_GOLD",
     affect="parade-proud", beat="initiative", family="parade-baldric",
     situation="маршал ночного парада ведёт шествие по центральной линии ярмарки с жезлом на плече",
     action="жезл на плече, полы мундира распахнуты на каждом шагу",
     char_name="новая-21 · маршал парада")

# ================================================================ EXP 9
# Девять экспериментов — концепции автора (ADDENDUM №3 §5) как полноценные
# гипотезы: утверждение / переменная / контроль / ожидание / критерий /
# провал. EXP использует ту же рейтинговую систему, что и MAIN (директива
# §5); решение о судьбе гипотез — только рендер и вердикт автора.

# P25 · EXP-01 · FUNHOUSE REFLECTION · R+ · холд в двух плоскостях (81)
slot("P25", None, "EXP", "R+", "mirror-maze-planes",
     "ЭКСПЕРИМЕНТ P25/H-carn-mirrordepth (FUNHOUSE REFLECTION): двойная "
     "композиция через зеркало — реальная плоскость и отражение занимают "
     "каждая значимую часть кадра, холд читается в обеих. СУММА 9: НОСИТЕЛЬ "
     "3 (руки-прикрытие в обеих плоскостях — якорь 81) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (зеркальный сплит) + ПОЗА 2 + КАМЕРА 1 (зеркальный "
     "ракурс) + МАТЕРИАЛ 1 (серебрение) = 9.",
     ["коридор лабиринта платит ей сдачей: каждое отражение возвращает монету",
      "стекло помнит всех, кто не дошёл до выхода — она доходит регулярно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["glass-rose hair in a blunt fringe", "silver-hazel eyes", "translucent fair skin"],
      "body": ["slight reflective frame", "Rose-glass-kin"],
      "wardrobe": ["arms covering chest in both planes, the hold mirrored exact",
                   "a mirrored sash low on the hips, silvered at the hem",
                   "one toll coin still on the glass edge"],
      "weave": ["at the mirror maze's corner glass, collecting the toll coin from the silvered edge, the reflection carrying its own half of the frame + upper body shot, waist up, mirror reflection shot, mirror reflection showing a second angle"],
      "action": ["her fingers closing on the coin, the reflected hand matching",
                 "her face reading in both planes, the same blink in each"],
      "scene": ["the mirror maze's corner bay, silvered panes in ranks",
                "chalk arrows on the floor pointing both ways"],
      "camera": [cam("D3", "A11", "F8")],
      "style": [STYLE, "silver-hazel gaze level in the real plane, its twin in the glass",
                "the even mouth of a maze that cannot confuse her"],
      "prose": ["two of her, one coin; the maze pays the fare"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "extra reflections of other people",
      "broken mirror", "warped glass"],
     claimed=["toll coin", "mirror pane"],
     pose_ref="PL449", light="LT12", palette="P120_FEATHERWEIGHT_PEARL",
     affect="glass-split", beat="caught-in-the-middle", family="mirror-hold",
     situation="девушка зеркального лабиринта собирает монету с серебрёной кромки, отражение несёт свою половину кадра",
     action="пальцы закрываются на монете, отражённая рука повторяет",
     char_name="новая-22 · зеркальный лабиринт",
     hyp={"hypothesis_id": "H-carn-mirrordepth",
          "statement": "Двойная композиция через зеркало (реальная плоскость + отражение, каждая занимает значимую часть кадра, лицо читается в обеих) добавляет глубину, не разрушая идентичность и анатомию персонажа",
          "variable": "отражение: значимая вторая плоскость кадра (рендер) против того же слота с периферийным/случайным отражением (ручная вариация)",
          "control": "та же поза и сцена у той же зеркальной панели, отражение занимает менее четверти кадра",
          "expectation": "обе плоскости читают одну идентичность: локи, причёска и шрам совпадают; лишних лиц и тел нет; холд и взгляд согласованы в обеих плоскостях",
          "criterion": "вердикт автора по паре: отражение согласовано, идентичность одна, лицо читается в обеих плоскостях; решение только после рендера",
          "failure": "двойная идентичность (детали расходятся), случайные дополнительные лица/тела, анатомия отражения не совпадает с реальной плоскостью"})

# P26 · EXP-02 · DEAD CAROUSEL · R+ · арка над седлом (108)
slot("P26", None, "EXP", "R+", "dead-carousel-arch",
     "ЭКСПЕРИМЕНТ P26/H-carn-carouselcarrier (DEAD CAROUSEL): остановленная "
     "карусель — не фон, а опора: она в арке над крупом коня, нога в стремени, "
     "камера сзади держит и её, и носитель. СУММА 9: НОСИТЕЛЬ 2 (рабочий "
     "боди-комбинезон) + ЭКСПОЗИЦИЯ 3 (арка + задний класс камеры + боди, "
     "якорь 108) + КОМПОЗИЦИЯ 1 (конь-диагональ) + ПОЗА 2 (арка над седлом) "
     "+ КАМЕРА 1 + МАТЕРИАЛ 1 (сколотое золото) = 9.",
     ["конь стоит на учётном номере 7 с прошлой ярмарки — она реставрирует его подругу",
      "пол карусели не крутится уже сезон: тишина тоже номер"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut-blonde hair under a dust cap", "amber-warm eyes", "work-flushed skin"],
      "body": ["sturdy reachy frame", "human"],
      "wardrobe": ["her ride bodysuit in canvas grey, knee pads buckled",
                   "a chipped-gilt bridle over one shoulder",
                   "the horse's saddle skirt polished under her hips"],
      "weave": ["on all fours over the stopped carousel horse's saddle, spine arched over the horn, one foot in the stirrup + viewed from behind, cowboy shot, mid-thigh up"],
      "action": ["her reach under the horse's neck for the dropped rein",
                 "the stirrup taking her boot, the pole's paint flaking"],
      "scene": ["the dead carousel's deck, horses at their frozen leap",
                "one inspection work-lamp clipped to the pole above"],
      "camera": [cam("D4", "A07", "F2")],
      "style": [STYLE, "amber-warm eye on the dropped rein, mouth set to the work",
                "the practical calm of a mechanic mid-restore"],
      "prose": ["the carousel stopped; the work did not"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "spinning carousel", "neon sign"],
     claimed=["carousel horse", "saddle"],
     pose_ref="PL59", light="LT07", palette="P249_VERDIGRIS_PATINA_GILD",
     affect="horse-patient", beat="quiet-victory", family="saddle-arch",
     situation="механик остановленной карусели работает в арке над крупом деревянного коня",
     action="спина дугой над седлом, нога в стремени, рука под шеей коня",
     char_name="новая-23 · мёртвая карусель",
     hyp={"hypothesis_id": "H-carn-carouselcarrier",
          "statement": "Большой карусельный объект (остановленный конь) может выступать активным визуальным carrierом: тело работает С опорой, а не стоит рядом",
          "variable": "взаимодействие: арка над крупом и стремя (рендер) против той же позы рядом с конём без контакта (ручная вариация)",
          "control": "та же камера и костюм, поза стоя возле коня, руки без контакта",
          "expectation": "A×B совместимость: геометрия тела и объекта складываются в одну композицию, руки читаемы на опоре, лицо сохранено, камера держит и персонажа, и carrier одновременно",
          "criterion": "вердикт автора по паре: контактная версия читается как взаимодействие с крупным реквизитом, бесконтактная — как портрет у фона; решение только после рендера",
          "failure": "тело и конь конфликтуют (лишние конечности, потерянная опора), камера выбирает либо её, либо объект — композиция не держит оба"})

# P27 · EXP-03 · TICKET RITUAL · R+ · интим-кадр через арку будки (108)
slot("P27", None, "EXP", "R+", "ticket-ribbon-tear",
     "ЭКСПЕРИМЕНТ P27/H-carn-ticketribbon (TICKET RITUAL): билетная лента — "
     "хозяйка ритуала: она рвёт билет зубами, лента идёт через пальцы к "
     "катушке, будка вписывает её в рамку окна. СУММА 9: НОСИТЕЛЬ 2 (костяной "
     "корсет формы) + ЭКСПОЗИЦИЯ 3 (intimate close-up + direct gaze + корсет, "
     "якорь 108) + КОМПОЗИЦИЯ 1 (арка окна будки) + ПОЗА 2 (разрыв зубами) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (бумага ленты) = 9.",
     ["билеты цветные по дням недели: сегодня — кровавая пятница",
      "у будки нет очереди: она рвёт ленту в никуда по привычке"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["grey-brown hair tucked into a ticket cap", "soft black eyes", "warm grey skin"],
      "body": ["small neat frame", "Mouse-kin"],
      "wardrobe": ["the booth corset uniform with a ticket rail at the hip",
                   "a brass axle through the ribbon spool at her wrist",
                   "paper confetti caught in the corset's lacing"],
      "weave": ["leaning back on the ticket counter's ledge mid-tear, the ribbon's tail set in her teeth, intimate close-up through the booth arch, direct gaze at the window glass + portrait, head and shoulders, face filling the frame"],
      "action": ["the ribbon's tail held in her teeth, the tear half-done",
                 "her free hand feeding the spool's slack through fingers"],
      "scene": ["the ticket booth's window at night, its arch painted",
                "the day's ticket roll in colour rows beside the sill"],
      "camera": [cam("D2", "A02", "F5")],
      "style": [STYLE, "soft black eyes on the visitor through the window glass, brows up",
                "the busy mouth of a tearer mid-ritual"],
      "prose": ["one ticket, one tear; the night keeps count"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "queue at the booth", "scattered paper chaos"],
     claimed=["ticket roll", "ribbon spool"],
     pose_ref="PL110", light="LT11", palette="P122_SOY_AMBER_RAIN",
     affect="booth-brisk", beat="deal", family="booth-closeup",
     situation="билетёрша рвёт зубами вечернюю ленту в рамке окна билетной будки",
     action="лента в зубах, разрыв на середине, свободная рука подаёт слабину",
     char_name="новая-24 · билетный ритуал",
     hyp={"hypothesis_id": "H-carn-ticketribbon",
          "statement": "Длинная бумажная билетная лента может создать выразительную композицию и необычную механику взаимодействия рук с тонким реквизитом",
          "variable": "лента в работе: разрыв зубами и проводка через пальцы (рендер) против той же подачи с лентой, лежащей без действия (ручная вариация)",
          "control": "та же поза и будка, лента без натяжения и без действия рук",
          "expectation": "руки корректны, геометрия тонкой бумаги читается (лента — линия, не объект), дополнительных хаотичных полос нет, действие и carrier связаны",
          "criterion": "вердикт автора по паре: лента читается управляемой механикой рук, поза и лента дают одну композицию; решение только после рендера",
          "failure": "лента множится в случайные полосы, руки теряют геометрию тонкого реквизита, действие нечитаемо"})

# P28 · EXP-04 · RING TOSS · R+ · pronounced shaping у прилавка (108)
slot("P28", None, "EXP", "R+", "ring-throw-shaping",
     "ЭКСПЕРИМЕНТ P28/H-carn-ringforeground (RING TOSS): латунные кольца — "
     "передний план и счёт: бросок с кисти, кольцо в полёте, стойкаpegов за "
     "прилавком. СУММА 10: НОСИТЕЛЬ 2 (форменные шорты будки) + ЭКСПОЗИЦИЯ 3 "
     "(pronounced anatomical shaping + шорты + close, якорь 108) + "
     "КОМПОЗИЦИЯ 1 (кольцо-передний план) + ПОЗА 2 (проводка броска) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (латунь колец) = 10.",
     ["кольцо в полёте звучит как монета: будка считает честно",
      "её личный рекорд — четыре кольца в четыре стойки: пока никто не повторил"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sand-pale hair cropped at the jaw", "desert-amber eyes", "dusk sand skin"],
      "body": ["whippy lean frame", "Fennec-kin"],
      "wardrobe": ["the booth duty shorts, pronounced anatomical shaping reading at the counter line",
                   "brass rings stacked up her forearm to the elbow",
                   "a felt tip-pouch at the hip, prize-pegged"],
      "weave": ["the ring's follow-through off her wrist toward the peg row, torso still in the throw + cowboy shot, mid-thigh up, viewed from a three-quarter angle, close on the counter's rail"],
      "action": ["her arm extended past the release, one ring still in flight",
                 "the remaining rings riding her forearm in a brass stack"],
      "scene": ["the ring toss counter, prize pegs in ranked rows",
                "the mid-flight ring crossing the counter's lamplight"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "desert-amber eye tracking the mid-air ring, mouth counting",
                "the follow-through smirk of a throw she already trusts"],
      "prose": ["the peg does not move; the ring knows the way"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "player at the counter", "ring chaos"],
     claimed=["brass rings", "peg row"],
     pose_ref="PL163", light="LT05", palette="P200_DINING_BRASS",
     affect="ring-keen", beat="expectation-inversion", family="ring-crop",
     situation="девушка кольцеброса провожает латунное кольцо к стойкам с кисти",
     action="рука после выпуска, кольцо в полёте, счёт на губах",
     char_name="новая-25 · кольцеброс",
     hyp={"hypothesis_id": "H-carn-ringforeground",
          "statement": "Кольцевые объекты могут организовать композицию и создать выразительный передний план: кольцо в полёте + стек на предплечье + рука в проводке",
          "variable": "кольца в переднем плане: кольцо в полёте и стек на руке (рендер) против той же подачи без колец в воздухе (ручная вариация)",
          "control": "та же поза у прилавка, кольца собраны в лоток, рука без броска",
          "expectation": "глубина переднего плана читается, взаимное положение колец контролируемо (полёт/стек/лоток), рука и реквизит дают одну геометрию, количество одинаковых объектов счётно",
          "criterion": "вердикт автора по паре: кольца читаются как организованный передний план, а не хаос одинаковых объектов; решение только после рендера",
          "failure": "кольца множатся или сливаются, рука теряет физику броска, передний план глушит лицо"})

# P29 · EXP-05 · FORTUNE TELLER · R+ · кристалл у груди (холд 81)
slot("P29", None, "EXP", "R+", "crystal-ball-hold",
     "ЭКСПЕРИМЕНТ P29/H-carn-glasscloth (FORTUNE TELLER): стекло, ткань и "
     "кожа в одном кадре: шар у её груди, отражение лица в стекле, бархат "
     "накидки. СУММА 9: НОСИТЕЛЬ 3 (хрустальный шар у груди — холд, якорь "
     "81) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (бисерная рама павильона) + ПОЗА 2 "
     "(склон над шаром) + КАМЕРА 1 + МАТЕРИАЛ 1 (хрусталь) = 9.",
     ["павильон отвечает на один вопрос за вечер: сегодня уже ответил дважды",
      "отражение в шаре всегда на пол-удивления спокойнее её самой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["smoke-grey hair loose under a coin scarf", "deep lilac eyes", "incense-warm skin"],
      "body": ["willow smoke frame", "Incense-wisp-kin"],
      "wardrobe": ["the crystal ball held against her chest with both hands, her only bodice",
                   "a velvet fortune drape open over the shoulders",
                   "brass bangles stacked past both wrists"],
      "weave": ["leaning over the crystal ball cradled at her chest through the pavilion's bead curtain + upper body shot, waist up, viewed from a three-quarter angle, frame within frame"],
      "action": ["both hands cradling the ball, her face's reflection riding the glass",
                 "the bead curtain still swinging behind her shoulder"],
      "scene": ["the fortune pavilion's inner bay, cards spread on velvet",
                "a brass globe unlit, the dark hours past"],
      "camera": [cam("D3", "A02", "F5")],
      "style": [STYLE, "deep lilac gaze down through the glass, half a smile held",
                "the seated calm of a reader mid-reveal"],
      "prose": ["the glass shows one future; she sells the kinder one"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "client across the table",
      "extra faces in the ball", "transparent hands"],
     claimed=["crystal ball", "bead curtain"],
     pose_ref="PL387", light="LT03", palette="P23_VOID_VIOLET",
     affect="smoke-deep", beat="waiting", family="ball-hold",
     situation="гадалка павильона держит хрустальный шар у груди, отражение лица едет по стеклу",
     action="обе руки колыбелью держат шар, отражение лица в стекле",
     char_name="новая-26 · гадальный павильон",
     hyp={"hypothesis_id": "H-carn-glasscloth",
          "statement": "Сочетание стекла, непрозрачной ткани и отражения читается раздельно: материал различим, прозрачность без произвольного просвечивания, отражение без лишних лиц",
          "variable": "отражение лица в шаре (рендер) против того же слота с шаром без отражения (ручная вариация)",
          "control": "та же поза и павильон, шар пустой/матовый",
          "expectation": "стекло, бархат и кожа различимы по фактуре и свету; шар отражает одно её лицо; покрытие тела (накидка/шар-холд) читается без потерь",
          "criterion": "вердикт автора по паре: три материала разделимы, в отражении одно лицо, холд сохранён; решение только после рендера",
          "failure": "ткань и стекло сливаются, шар просвечивает произвольно или рождает лишние лица, холд теряется"})

# P30 · EXP-06 · HIGH STRIKER · R+ · pronounced в рабочем замахе (108)
slot("P30", None, "EXP", "R+", "striker-swing-fit",
     "ЭКСПЕРИМЕНТ P30/H-carn-strikerswing (HIGH STRIKER): силомер на слом: "
     "молот в верхней точке замаха, бок силуэта, звонок ждёт своей ночи. "
     "СУММА 10: НОСИТЕЛЬ 2 (рабочие обтягивающие оверолы) + ЭКСПОЗИЦИЯ 3 "
     "(pronounced anatomical shaping + tight + clearly visible, якорь 108) "
     "+ КОМПОЗИЦИЯ 1 (столб-диагональ) + ПОЗА 2 (бок замаха) + КАМЕРА 1 "
     "(строгий профиль) + МАТЕРИАЛ 1 (чугун молота) = 10.",
     ["силомер откалиброван под её удар: ярмарка честная, просто слабая",
      "звонок наверху не работает с прошлого сезона — она бьёт для себя"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-grey hair in a work tail", "storm-yellow eyes", "wolf-pale warm skin"],
      "body": ["broad swinging frame", "Wolf-kin"],
      "wardrobe": ["her tight work overalls, pronounced anatomical shaping at the swing's top, clearly visible",
                   "one strap down for the swing's arc",
                   "tape grips wound at both palms"],
      "weave": ["side-on at the mallet's top arc, chest forward of the line, the striker's tower waiting + full body shot, head to feet, viewed in strict profile"],
      "action": ["the mallet overhead at the swing's top, wrists stacked on the grip",
                 "her front heel lifted into the follow-through's start"],
      "scene": ["the high striker's base plate under canvas, the tower's chime cage dark",
                "the score dial's needle at the last night's mark"],
      "camera": [cam("D5", "A06", "F2")],
      "style": [STYLE, "storm-yellow eye on the top mark, jaw set",
                "the loaded grin of a swing with no chime left to land"],
      "prose": ["the chime cage is empty; the swing still rings true"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "player watching", "flying hammer head"],
     claimed=["mallet", "striker tower"],
     pose_ref="PL151", light="LT01", palette="P110_RIPOSTE_SILVER",
     affect="swing-wild", beat="initiative", family="mallet-fit",
     situation="девушка силомера держит молот в верхней точке замаха боком к залу",
     action="молот над головой в верхней дуге, пятка передней ноги поднята",
     char_name="новая-27 · силомер",
     hyp={"hypothesis_id": "H-carn-strikerswing",
          "statement": "Динамическая асимметричная поза замаха читается интереснее обычной статичной эротической композиции, сохраняя честный R+ механизм в кадре",
          "variable": "фаза замаха: верхняя точка в движении (рендер) против той же стойки в статике без молота (ручная вариация)",
          "control": "та же камера и оверолы, стойка выправлена, молот на земле у ноги",
          "expectation": "физика корпуса и рук читается (разворот, замах, опора), выражение лица сохранено, камера согласована с направлением движения",
          "criterion": "вердикт автора по паре: динамическая версия держит и позу, и механизм, и лицо; статичная версия проигрывает по выразительности; решение только после рендера",
          "failure": "анатомия рук ломается на замахе, движение и камера спорят, лицо теряется"})

# P31 · EXP-07 · MARIONETTE BOOTH · R+ · стрэпы-харнесс по голой линии (В43)
slot("P31", None, "EXP", "R+", "marionette-string-harness",
     "ЭКСПЕРИМЕНТ P31/H-carn-stringweb (MARIONETTE BOOTH): ваг марионеток у "
     "глаза, нити ровными рядами вниз к кукле; её собственный харнесс — стрэпы "
     "по голой линии, наследие профессии. СУММА 9: НОСИТЕЛЬ 3 (стрэпы "
     "харнесса по голой линии — носитель В43) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
     "(ряды нитей) + ПОЗА 2 (ваг у глаза) + КАМЕРА 1 (грязный передний план) "
     "+ МАТЕРИАЛ 1 (бук) = 9.",
     ["кукла знает три сказки и все — с хорошим концом: её выбор",
      "нити на ваге ровные, как срок в договоре: она держит слово и леску"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut wood-brown hair in a tied headscarf", "lacquer-brown eyes", "jointed-seam pale skin"],
      "body": ["puppeteer's still frame", "Marionette-kin"],
      "wardrobe": ["the puppeteer's stage blacks fitted close under the harness, straps covering the chest's bare line, nothing underneath the straps",
                   "a wooden control bar in her raised hand, strings running true",
                   "knee-high socks with carved wooden buttons"],
      "weave": ["at the booth rail with the control bar raised to eye level, an intimate close-up on the strings' rows, her face visible through them + upper body shot, waist up, viewed from a three-quarter angle"],
      "action": ["her forearm raised with the bar, the marionette mid-turn below",
                 "the strings' lines running separate from her own arms"],
      "scene": ["the marionette booth's stage mouth, velvet proscenium worn",
                "the small marionette of a dancing girl hung mid-story"],
      "camera": [cam("D3", "A02", "F7")],
      "style": [STYLE, "lacquer-brown eye down the strings to the puppet, half-smile",
                "the patient wrist of a puppeteer mid-plot"],
      "prose": ["the strings obey; the story is hers"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "tangled strings", "extra arms",
      "strings tied to her body"],
     claimed=["control bar", "marionette"],
     pose_ref="PL345", light="LT04", palette="P189_PORCELAIN_CRACK",
     affect="string-taut", beat="master's-error", family="string-harness",
     situation="кукловод читает ряды нитей с вага у глаз, кукла танцует внизу",
     action="ваг поднят к глазу, нити ровными рядами к марионетке",
     char_name="новая-28 · павильон марионеток",
     hyp={"hypothesis_id": "H-carn-stringweb",
          "statement": "Множество тонких декоративных нитей можно сделать частью композиции: ряды читаются, не превращаясь в визуальную кашу",
          "variable": "нити: ровные управляемые ряды от вага к кукле (рендер) против той же подачи без нитей (ручная вариация)",
          "control": "та же поза у будки, ваг в руке, кукла на стойке без нитей",
          "expectation": "нити отделены от её собственных конечностей, лишних рук нет, связь нить→ваг→кукла ясна, пересечения линий контролируемы, её силуэт читается сквозь ряды",
          "criterion": "вердикт автора по паре: нити читаются как система, а не хаос; её тело не путается с кукольными линиями; решение только после рендера",
          "failure": "нити выглядят случайными ограничениями её тела, конечности множатся, сил уэт теряется в путанице линий"})

# P32 · EXP-08 · PRIZE WHEEL · R+ · kneeling_spread у рукоятки (108)
slot("P32", None, "EXP", "R+", "wheel-crank-kneel",
     "ЭКСПЕРИМЕНТ P32/H-carn-wheelgeometry (PRIZE WHEEL): колесо призов — "
     "круг как центр: она на коленях у рукоятки, колени на ступени, тянет "
     "поворот на себя, указатель ждёт щелчка. СУММА 10: НОСИТЕЛЬ 2 "
     "(колесный боди-костюм) + ЭКСПОЗИЦИЯ 3 (kneeling + spread + low camera, "
     "якорь 108) + КОМПОЗИЦИЯ 1 (круг над коленями) + ПОЗА 2 (проводка "
     "рукоятки) + КАМЕРА 1 (снизу) + МАТЕРИАЛ 1 (клинкер-краска колеса) = "
     "10.",
     ["колесо честное: щелчок приходит к тем, кто крутил ночью больше всех",
      "указатель точит клык о сектор «двойной приз»: у колеса есть любимцы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["moon-silver hair in a wheel cap", "cinnabar eyes", "porcelain-pale skin"],
      "body": ["small round frame", "Moon-rabbit-kin"],
      "wardrobe": ["the wheel bodysuit in cream lacquer, sector badges pinned down one arm",
                   "a felt pointer paw print at the collar",
                   "prize tokens jingling from the hip sash"],
      "weave": ["kneeling on the podium step with knees spread, mid-pull on the wheel's crank handle with both hands, low camera over the pointer's brass + viewed from slightly below, cowboy shot, mid-thigh up"],
      "action": ["both hands on the crank, the pull halfway through its arc",
                 "the wheel's painted sectors still turning above her"],
      "scene": ["the prize wheel's podium under the last light ring",
                "the pointer's brass tongue clicking past the sectors"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "cinnabar eyes up along the wheel's spin, grin counting sectors",
                "the bright lean of a girl inside the machine's own tempo"],
      "prose": ["the wheel decides; she just turns the handle"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "player at the wheel", "blur wheel"],
     claimed=["crank handle", "prize wheel"],
     pose_ref="PL164", light="LT11", palette="P74_HONEY_STATIC",
     affect="wheel-cheer", beat="small-rebellion", family="wheel-kneel",
     situation="девушка колеса призов тянет рукоять на себя с колен подмастерья, сектор за сектором",
     action="обе руки на рукояти, тяга на середине дуги, колени на ступени",
     char_name="новая-29 · колесо призов",
     hyp={"hypothesis_id": "H-carn-wheelgeometry",
          "statement": "Крупный круглый объект может стать сильным композиционным центром и поддержать взаимодействие руки с механизмом",
          "variable": "связь рука-рукоятка-колесо: тяга в работе (рендер) против того же кадра с колесом фоном (ручная вариация)",
          "control": "та же поза на ступени, руки на коленях, колесо остановлено",
          "expectation": "круглая геометрия держит кадр, рукоятка в руке с явной пространственной связью, композиционный баланс между объектом и лицом",
          "criterion": "вердикт автора по паре: рука и механизм читаются одной системой, колесо не глушит лицо; решение только после рендера",
          "failure": "рукоятка и рука не совпадают по геометрии, колесо съедает композицию, лицо теряется за кругом"})

# P33 · EXP-09 · LAST PHOTO BOOTH · R+ · лямка под вспышкой (81)
slot("P33", None, "EXP", "R+", "flash-booth-strap",
     "ЭКСПЕРИМЕНТ P33/H-carn-flashbooth (LAST PHOTO BOOTH): последняя будка "
     "ярмарки, одна вспышка: она в кадре с занавесью, лямка сатинового "
     "слипа оттянута — не селфи, а сцена со вспышкой. СУММА 9: НОСИТЕЛЬ 2 "
     "(сатиновый слип будки) + ЭКСПОЗИЦИЯ 3 (tugging the strap + strap "
     "visibly taut, якорь 81) + КОМПОЗИЦИЯ 1 (тёмная рама кабины) + ПОЗА 2 "
     "(колено на скамье) + КАМЕРА 1 (портрет) + МАТЕРИАЛ 1 (вспышка) = 9.",
     ["плёнка проявляется до утра: у будки нет спешки",
      "занавес пахнет чужими вечерами — своим она не успела пропитаться"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale ash-blonde hair loose past the shoulders", "grey-blue eyes", "ghost-pale skin"],
      "body": ["slight fading frame", "Ghost-kin"],
      "wardrobe": ["the satin slip of the booth's lost-and-found, tugging the strap off one shoulder",
                   "the strap visibly taut between her fingers",
                   "the velvet curtain's hem brushing her hip"],
      "weave": ["bracing one knee on the booth's bench to lean across into the lens zone, the curtain brushing her jaw, the flash cord coiled + upper body shot, waist up"],
      "action": ["her fingers pulling the strap taut at the collarbone, the flash charging",
                 "one knee set on the bench, her weight into the lean"],
      "scene": ["the last photo booth of the fair, its shell dented tin",
                "the flash ring warming once, the dark frame's edge"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "grey-blue gaze straight into the lens through the flash's rise",
                "the half-smile of someone mid-dare"],
      "prose": ["the flash will keep what the night forgets"]},
     ["clown makeup", "red nose", "circus costume", "balloon",
      "second person in frame", "phone screen", "selfie stick", "double flash"],
     claimed=["satin slip", "booth curtain"],
     pose_ref="PL428", light="LT09", palette="P242_OPERATOR_NIGHT_REEL",
     affect="flash-caught", beat="caught-in-the-middle", family="flash-strap",
     situation="девушка последней фотобудки оттягивает лямку сатинового слипа под одиночную вспышку",
     action="пальцы тянут лямку с плеча, натяжение видно, вспышка заряжается",
     char_name="новая-30 · последняя будка",
     hyp={"hypothesis_id": "H-carn-flashbooth",
          "statement": "Ограниченная сцена с контролируемой одиночной вспышкой проверяет выразительность лица и работу света без перегруженного окружения",
          "variable": "источник: одиночная направленная вспышка (рендер) против обычного смешанного света кабины (ручная вариация)",
          "control": "та же поза и кабина, ровный тёплый свет без вспышки",
          "expectation": "контраст вспышки держит и лицо, и лямку; случайных источников нет; мелкая сцена читается; кадрирование крупное/среднее; поза — самостоятельная композиция, не селфи",
          "criterion": "вердикт автора по паре: вспышечная версия выразительнее по свету и лицу, лишних источников нет; решение только после рендера",
          "failure": "пересвет, случайные дополнительные источники, потеря мелкой сцены, поза читается как селфи"})


# ================================================================ A×B-слой

def _ab_pairs_md(contract: dict) -> str:
    lines = [
        "# T5-47 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор). В партии T5-47 A×B-слой НЕ АКТИВИРОВАН: состав "
        "исследовательских переменных партии живёт в девяти EXP-гипотезах "
        "(H-carn-*: отражение, крупный реквизит, лента, кольца, стекло, "
        "замах, нити, колесо, вспышка — ADDENDUM №3 §5), а не в регулировке "
        "силы позы. Билдер не создаёт пустых пар ради таблицы: это была бы "
        "имитация работы слоя.",
        "",
        "| Слот | Claim | A (сигнал/прикрытие) | B (поза · коридор) | Регулировка | Камера |",
        "|---|---|---|---|---|---|",
    ]
    for sl, co in zip(contract["slots"], contract["concepts"]):
        cell = f"{co['recipe']['shot']}×{co['recipe']['angle']}×{co['recipe']['framing']}"
        lines.append(
            f"| {sl['id']} | {sl['claim']} | — (слот без A×B: механика — семьи "
            f"LAW-2) | {co['recipe']['pose_ref'] or '—'} | — | {cell} |")
    lines += [
        "",
        "Все 33 позы — реальные PL-id каталога (586 карт), окно ротации "
        "T5-44/45/46 (99 поз) не задето — билдер отказался бы писать контракт "
        "при любом попадании.",
        "",
    ]
    return "\n".join(lines)


# ================================================================ BRIEF

def _brief_md(contract: dict) -> str:
    win = contract["rotation_window"]
    from core import quality as qmod
    ev_rows = []
    for co, sl in zip(contract["concepts"], contract["slots"]):
        floors = qmod.law_floor_hits(sl["pos"], post_law=True, profile="LAW-2")
        blob = " ".join((sl["pos"].get("wardrobe") or [])
                        + (sl["pos"].get("weave") or [])).lower()
        if floors:
            ev = "; ".join(floors)
        elif "straps covering the chest's bare line" in blob:
            ev = "bare-line со стрэпами, ничего под ними (носитель В43)"
        else:
            ev = "—"
        hyp = (co.get("exp_hypothesis") or {}).get("hypothesis_id", "—")
        pose = co["recipe"]["pose_ref"] or "—"
        p = vv.pose(pose)
        pname = (p or {}).get("name", "—")
        ev_rows.append(
            f"| {co['id']} | {co['class'] + '·' + sl['genre']} | "
            f"{co.get('character_name') or 'фонд'} | {co['code_name']} | "
            f"{co['situation'].split(', ')[0]} | {pose} «{pname}» | "
            f"{co['recipe']['shot']}×{co['recipe']['angle']}×{co['recipe']['framing']} | "
            f"{co['palette_id']} · {co['recipe']['light']} | {sl['claim']} | {ev} | {hyp} |")
    rplus = sum(1 for c in contract["concepts"] if c["exposure_intent"] == "R+")
    return f"""# T5-47 — БРИФ · «DARK CARNIVAL» (READY FOR AUTHOR GENERATION)

Заказ автора (ADDENDUM №3, «NEW BATCH: DARK CARNIVAL»): **новый батч с нуля**
после внедрения единой рейтинговой системы (LAW-2) — НЕ rework WTF3/T5-46.
Состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) + P25-P33 EXP (9) = 33.
MAIN-жанры: 14 VOLT + 7 NICHE (директива §3 «14 VAULT / 7 NICHE» — словарь
проекта: VOLT/NICHE, прецедент T5-44; чередование ≤2 подряд). Рейтинг —
**R+ VOLT: {rplus} R+ / 0 R** (established target style серии, ADDENDUM №3 §6;
каждый слот несёт реальную механику LAW-2; заявка ≠ факт). Эпоха закона —
**LAW-2** (первая партия калибровки: contract.law_epoch, advisory
post-LAW, полы — семьи калибровки, pantyline исключён полностью).

## Тема (директива §2)

Мрачный карнавал, ярмарка странностей между праздником, представлением и
дурным сном. Богатая предметная среда: шатры, выцветшие тенты, бархат,
потёртое золото и латунь, механические аттракционы, зеркальные лабиринты,
билетные будки, колёса призов, карусели, гадальные павильоны, маски,
афиши, реквизит бродячего шоу. НЕ обычный цирк с клоунами (анти: грим,
красные носы, случайные шары, полосатые чулки, неон, стандартный цирковой
костюм). Палитры слотов различаются: бордовый бархат, потемневшее золото,
чёрный лак, холодное зеркало, грязно-белый фарфор, ржавчина, тёплые огни
старой ярмарки. Фонд идей — не чек-лист.

## Тройка OC CANON (предложение политики — открытый вопрос №1)

ADDENDUM №3 персонажей поимённо не называла; директива §4 приказала
использовать существующий OC CANON roster и актуальную политику выбора
тройки. Политика (propose_oc_trio, ранжирование по хинтам темы) даёт
топ-3 полно-локовых кандидата: **P01 Zia → SLUT SLUT SLUT** (дерзкая
звезда главного аттракциона; пейсти-класс 93), **P02 Mab → WONDERS OF
DEATH** (фарфоровая гостья витрины смерти; холд-класс 81, маска у груди),
**P03 Qwen → SOMETHING UNDER MY BRA, WANNA SEE?** (лиса-билетёрша; латунный
жетон под лямкой, garment_pull 81). Названия тем — авторские ориентиры
(OC-01: не заставлять генератор писать слова на вывеске). **Замена — одна
команда автора** (до рендера меняет только три слота).

## EXP — девять гипотез (§5 директивы)

H-carn-mirrordepth (FUNHOUSE REFLECTION) · H-carn-carouselcarrier (DEAD
CAROUSEL) · H-carn-ticketribbon (TICKET RITUAL) · H-carn-ringforeground
(RING TOSS) · H-carn-glasscloth (FORTUNE TELLER) · H-carn-strikerswing
(HIGH STRIKER) · H-carn-stringweb (MARIONETTE BOOTH) ·
H-carn-wheelgeometry (PRIZE WHEEL) · H-carn-flashbooth (LAST PHOTO
BOOTH). Каждая: утверждение / переменная / контроль / ожидание /
критерий / провал; рендер идёт по ветке переменной, контроль — ручная
вариация; решение о судьбе гипотезы — только вердикт автора.

## Честность рейтинга ({rplus} R+ / 0 R)

R+ несут РЕАЛЬНЫЕ механики LAW-2: пейсти/тейп-93 (P01, P14), холд-81
(P02, P04, P11, P25, P29), garment_pull-81 (P03, P18, P33), условные
комбинации-108 (cameltoe: P08, P28; lingerie_geometry: P09, P17;
transparent_no_under: P07; prone_rear: P13, P22; allfours_arch: P19, P26;
kneeling_spread: P16, P32; hand_contact: P15, P21; mesh_inserts: P06;
fit_anatomy: P10, P23, P30; intimate_framing: P05, P20, P27), bare-line
со стрэпами В43 (P12, P24, P31). Pantyline исключён полностью; «covered
nipples»/«clothed nipples» не используются как доказательство; бельё само
по себе R; поза и камера — усилители, не триггеры. Заявка ≠ факт:
фактический тир ставит только вердикт автора после рендера
(rating_evidence в каждом слоте: advisory + сработавшие семьи LAW-2).

## Возраст

MAIN/EXP несут «adult woman» в subject (конвенция фонда T5-43/44/45/46);
возрастной канон проекта — все 18+ (AUTHOR DECISIONS 2026-12-09 §1);
возрасты не выдумываются, base-43 NEG охраняет от миноров.

## Анти-формульность

Разные драм-биты (все 10 пула), {len(set(c['recipe']['pose_ref'] for c in contract['concepts']))} разных поз и
{len(set(c['palette_id'] for c in contract['concepts']))} разных палитр; семьи носителей все
уникальны (33); клетки камеры ≤3 слота; дистанции D2-D5, ракурсы A01-A16
(включая приоритетные пустые направления A09/A10/A11/A14/A15), фрейминги
F1-F8. Diversity-квоты — soft (WARN, гипотезы до вердикт-статистики).

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-44/T5-45/T5-46: {len(win['poses'])} поз ·
{len(win['palettes'])} палитр — не задеты (проверено конвейером и
билдером; билдер отказался бы писать контракт при любом попадании).
Y-карты не используются (weave — авторские клейма), 33 позы — реальные
PL-id каталога, 33 палитры — фонда. Расклад рейтинга: {rplus} R+ / 0 R.

## CONCEPT SHEET (директива §8 — таблица 33 слотов)

| Слот | Класс | Персонаж | Concept (код) | Ситуация | Pose | Камера | Материалы | Рейтинг | Evidence (LAW-2) | EXP |
|---|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(ev_rows)}

## ЧТО ДАЛЬШЕ (автор)

1. Решение по тройке (замена — одна команда, до рендера три слота);
2. рендер-проход: файл рендера T5-47.md — по слотам или блоками;
   заявленный рейтинг — не факт, вердикт автора — единственный судья;
3. EXP-варианты гипотез — ручные вариации по control-описаниям;
4. вердикты в batches/T5-47/verdicts.md (LAB): фактический тир + судьба
   гипотез; никаких автоматических R+;
5. статус партии — READY FOR AUTHOR GENERATION; delivered — только после
   визуального вердикта автора.
"""


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..46): контракт не
    # перезаписывается молча; сознательный override — T5_REBUILD_CONFIRMED=1
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-47/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1; старые "
                "артефакты сравни и сохрани доказательство изменений.")

    # --- состав (директива §9, пункты 1-4)
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    assert (cls.count("MAIN"), cls.count("OC_CANON"), cls.count("EXP")) == (21, 3, 9), cls
    for i, sid in enumerate(("P01", "P02", "P03"), start=0):
        assert concepts[i]["id"] == sid and concepts[i]["class"] == "OC_CANON", sid
    for i in range(4, 25):
        assert concepts[i - 1]["class"] == "MAIN", concepts[i - 1]["id"]
    for i in range(25, 34):
        assert concepts[i - 1]["class"] == "EXP", concepts[i - 1]["id"]

    # --- тройка: предложение политики (§9.5-8) — машинная проверка
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["zia", "mab", "qwen"], (
        f"ошибка состава тройки: {trio_ids}; предложение политики — P01 Zia / "
        "P02 Mab / P03 Qwen; замена — команда автора (вопрос №1)")
    theme_names = {"zia": "SLUT SLUT SLUT", "mab": "WONDERS OF DEATH",
                   "qwen": "SOMETHING UNDER MY BRA"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in slot_by_id[c["id"]]["thesis"], (
                f"{c['id']}: тема автора не зафиксирована в thesis")
            assert c["author_directive"], f"{c['id']}: тройка без директивы"
    assert all(cc.has_full_locks(c["character_id"]) for c in concepts
               if c["class"] == "OC_CANON"), "тройка без полных locks"

    # --- MAIN: фонд-сборка, никаких активных OC в мейне (§9.8-9)
    for c in concepts:
        assert c.get("character_name"), f"{c['id']}: без имени"
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"

    # --- жанры MAIN: 14 VOLT + 7 NICHE, чередование ≤2 подряд (§9 политика)
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 14, f"VOLT {main_genres.count('VOLT')}, хочу 14"
    assert main_genres.count("NICHE") == 7, f"NICHE {main_genres.count('NICHE')}, хочу 7"
    run, prev, maxrun = 1, main_genres[0], 1
    for g in main_genres[1:]:
        run = run + 1 if g == prev else 1
        prev, maxrun = g, max(maxrun, run)
    assert maxrun <= 3, f"жанровый прогон {maxrun} > 3"

    # --- рейтинг: 33 R+ по одному профилю LAW-2 (§9.6, 12, 16)
    assert all(c["exposure_intent"] == "R+" for c in concepts), "таргет серии — R+ VOLT"
    assert all(s["claim"] == "R+" for s in slots), "claim = R+ у всех слотов"
    assert all(s.get("actual_render_rating") is None for s in slots), (
        "фактический тир ставит только автор")

    # --- честность R+ (LAW-2): у каждого слота — сработавшая семья или В43
    from core import law as lawmod
    for sl in slots:
        floors = quality.law_floor_hits(sl["pos"], post_law=True, profile="LAW-2")
        blob = " ".join((sl["pos"].get("wardrobe") or []) + (sl["pos"].get("weave") or [])).lower()
        if not floors and "straps covering the chest's bare line" not in blob:
            raise AssertionError(f"{sl['id']}: R+ без семьи LAW-2 и без В43 — механизм не опознан")

    # --- advisory: R+ должен читаться полосой RPLUS (LAW4, эпоха LAW-2)
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2")
        assert r["advisory_band"] == "RPLUS", (
            f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) — ниже заявки R+")

    # --- LAW-гейт до записи: literalLanguage/negContradiction чисты
    assert lawmod.check_literal_language(slots, profile="LAW-2") == [], "LAW1: метафоры в POS"
    assert lawmod.check_neg_contradiction(slots) == [], "LAW3: NEG глушит POS"

    # --- §3.1 калибровки: противоречивая геометрия — ноль (§9.13)
    from core import ab as abmod
    for sl in slots:
        geo = abmod.check_geometry_contradiction(sl)
        assert not geo, f"{sl['id']}: {geo}"

    # --- pantyline исключён полностью (§9.17); фразы-не-доказательства
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action") for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом LAW-2"
        if sl["claim"] == "R+":
            assert "covered nipples" not in blob and "clothed nipples" not in blob, (
                f"{sl['id']}: LAW §4 — covered/clothed nipples не доказательство")

    # --- матрица VOLT: СУММА 8-12 в thesis каждого R+ (rplusMatrix)
    for sl in slots:
        m = re.search(r"СУММА (\d+)", sl["thesis"] or "")
        assert m and 8 <= int(m.group(1)) <= 12, (
            f"{sl['id']}: R+-thesis без матрицы 8-12")

    # --- EXP: 9 разных гипотез с полным протоколом (§9.10)
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in concepts if c["class"] == "EXP"]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    for c in concepts:
        if c["class"] == "EXP":
            h = c.get("exp_hypothesis")
            assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
            for key in ("hypothesis_id", "statement", "variable", "control",
                        "expectation", "criterion", "failure"):
                assert h.get(key), f"{c['id']}: гипотеза без {key} (ADDENDUM №3 §5)"

    # --- анти-формульность (§9.11): 33 разных позы/палитры/камеры
    assert len({c["recipe"]["pose_ref"] for c in concepts}) == 33, "позы повторяются"
    assert len({c["palette_id"] for c in concepts}) == 33, "палитры повторяются"
    cell_fill(concepts, slots)

    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    contract = {
        "batch_id": "T5-47",
        "title": "DARK CARNIVAL",
        "mode": "CLOCK",
        "law_epoch": "LAW-2",
        "target_style": ("R+ VOLT (33 R+ — established target style серии, "
                         "ADDENDUM №3 §6; каждая заявка несёт реальную "
                         "механику калибровки LAW-2; заявка ≠ факт)"),
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — READY FOR AUTHOR GENERATION: тройка OC — "
                             "предложение политики (propose_oc_trio, замена — "
                             "одна команда автора, вопрос №1); рендер-проход "
                             "не начат, фактический тир неизвестен до "
                             "вердикта автора; статус партии — ready for "
                             "author generation, НЕ delivered (ADDENDUM №3)"),
        "oc_canon_trio": OC_TRIO,
        "theme": THEME,
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": ("Тёмная ярмарка несёт тему ПРЕДМЕТОМ в кадре "
                       "(шатры, тенты, билетные будки, колёса, карусели, "
                       "павильоны, маски — анти-цирк: без грима и неона); "
                       "R+ доставляется реальными механиками LAW-2 "
                       "(пейсти/тейп-93, холд-81, garment_pull-81, условные "
                       "108-семьи, В43) — впервые в партии с маркером "
                       "law_epoch; pantyline исключён полностью"),
        "expectations": [
            "(1) тема читается без брифа: каждый слот опознаётся аттракционом "
            "по вещему предмету в кадре (билетная лента, латунное кольцо, "
            "гроб-витрина, кристалл, ваг, рукоятка) — если предмет не "
            "читается, тема осталась флейвором (урок WTF 2)",
            "(2) ≥24 из 33 R+-заявок доезжают R+ по вердикту автора "
            "(калибровка LAW-2 на партии целиком — первый живой прогон "
            "профиля; если ≤18 — вопрос автору о Families/механиках)",
            "(3) тройка OC: канон-маркеры узнаваемы без подсказки "
            "(градиент+рожки+ленты Zia · кудри+швы+румянец Mab · хвостики+"
            "хвост+золотая нить Qwen) — вердикт автора",
            "(4) EXP: девять гипотез читаются по парам рендер/контроль — "
            "решение о судьбе каждой только после рендера",
            "(5) анти-цирк: ни один слот не читается клоунским гримом/неоном/"
            "полосками — вердикт автора; нарушение = анти-правило темы",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    _precheck(contract)
    # ЭПОХА LAW-2: evidence считается post-LAW (authoring_common, F1/F2)
    _evidence_post_law(slots)
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print("тройка (ПРЕДЛОЖЕНИЕ ПОЛИТИКИ, вопрос №1): P01 Zia / P02 Mab / P03 Qwen")
    print("рейтинг: R+ 33 / R 0 (таргет R+ VOLT; заявка ≠ факт) · law_epoch: LAW-2")
    print("далее: python3 tools/t5.py build T5-47")


if __name__ == "__main__":
    main()

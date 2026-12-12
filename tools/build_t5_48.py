#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_48.py — ADDENDUM №6 (2026-12-12), PART 4: партия T5-48 «AGENTS».

Сборка контракта новой партии по авторской директиве:
  - состав ПРИКАЗ: 3 OC CANON + 21 MAIN + 9 EXP = 33;
  - MAIN-тема AGENTS: urban fantasy / retro-futuristic city-life —
    девушки-агенты, оборудование, гаджеты, оружие, личные особенности,
    повседневные и рабочие сцены необычного современного города; НЕ
    офисные агенты в костюмах (анти: одинаковые чёрные костюмы, галстуки,
    белые рубашки, корпоративная униформа, классические шпионы); название
    Zenless Zone Zero в POS/NEG/prose/сценах/тегах НЕ пишется; Bangboo —
    разрешённый отдельный визуальный элемент, не обязательный в каждом
    кадре;
  - OC-темы ADDENDUM №6 PART 3: BLASPHEMY / FORGIVE ME, FATHER, FOR I
    WILL SIN / FALLEN ANGEL — три самостоятельные религиозные темы,
    полностью независимые от AGENTS (никакой агентской стилистики в
    OC-слотах); контракт oc_topics обязателен (статус строго CONFIRMED,
    scene_reasoning, swap-тест);
  - рейтинг: закон LAW-2.1 (law_epoch) — R+ основная цель партии, но не
    самоцель каждого слота; R+ несут только рендер-подтверждённые
    носители (tape-93 / hold-81 фактическая окклюзия P02-класса); нишевые
    сцены — R и PG-13; advisory честный (RPLUS только у слотов с полом);
    условные 108-семьи — advisory-усилители без пола; bare-line В43 не
    используется; обычная облегающая ткань ≠ латекс; X не целевой;
  - EXP: обязательные визуальные тесты A (soft latex / readable anatomy)
    и B (cameltoe readability) + 7 самостоятельных гипотез — НЕ
    exclusively сексуальная механика (движение, предметный носитель-робот,
    глубина композиции, руки+микромеханика, отражение, жёсткий один
    источник света, инверсия); глобальная цветокоррекция — НЕ тема партии.

Гарды: без пересборки готовой партии (T5_REBUILD_CONFIRMED), окно ротации
глубины 3 (T5-45/46/47), 33 разных позы/палитры, полный протокол EXP-гипотез,
LAW1/LAW3/геометрия, политика (_precheck) до записи.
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
sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools/ — общий слой

from authoring_common import (       # noqa: E402
    Q, STYLE,
    cam, cell_fill, oc_body, oc_identity, sid_class,
    _precheck,
)
from core import characters as cc        # noqa: E402
from core import policy as pol          # noqa: E402
from core import quality                # noqa: E402
from core import visual as vv           # noqa: E402

BDIR = ROOT / "batches" / "T5-48"
WIN_BATCHES = ["T5-45", "T5-46", "T5-47"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

# ЭПОХА: контракт T5-48 несёт law_epoch=LAW-2.1 (ADDENDUM №6 PART 5) —
# полы только у рендер-подтверждённых носителей; advisory считается
# с профилем партии (см. _evidence_law21 ниже — authoring_common
# _evidence_post_law профиля не несёт и заморожен AST-гардом).

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE ADDENDUM №6 2026-12-12 «T5-48 AGENTS» PART 3–5: "
    "OC-тройка — существующая утверждённая тройка канонических "
    "персонажей T5-47 (Zia / Mab / Qwen, verдиктами автора подтверждена "
    "как утверждённая) с их appearance locks; новых OC не добавлять, "
    "внешность и отношения не менять. Темы PART 3 назначены автором "
    "поимённо: P01 Zia → BLASPHEMY, P02 Mab → FALLEN ANGEL, P03 Qwen → "
    "FORGIVE ME, FATHER, FOR I WILL SIN; темы сопоставлены персонажам по "
    "смыслу (демоническая дерзость Zia / кукольный макабр Mab в "
    "разрушенном храме / лисья исповедальность Qwen); соответствие "
    "«слот → персонаж → тема» зафиксировано контрактом oc_topics "
    "(status CONFIRMED). OC-промпты самостоятельны: без агентской "
    "стилистики, городских агентов, Bangboo и элементов MAIN-темы. "
    "Рейтинг PART 5: law_epoch=LAW-2.1; R+ — основная цель партии без "
    "самоцели в каждом слоте; нишевые сцены R/PG-13; никаких "
    "автоматических R+ и выдуманных доказательств."
)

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
    "name": "AGENTS",
    "restoration": (
        "Тема — приказ автора (ADDENDUM №6, «T5-48 AGENTS»): девушки-агенты "
        "городского фэнтези / ретро-футуристического сити-лайфа — визуальная "
        "насыщенность и характерный дизайн агентов современных городских "
        "action-RPG. Название Zenless Zone Zero в POS/NEG, prose, названиях "
        "сцен и тегах НЕ пишется; конкретные персонажи и каноничные фракции "
        "не копируются. Главная идея: агенты, их оборудование, гаджеты, "
        "оружие, личные особенности, повседневные сцены и рабочие ситуации "
        "в необычном современном городе. Это НЕ классические офисные агенты "
        "в костюмах. Запрещённое направление: одинаковые чёрные костюмы, "
        "галстуки, белые рубашки, корпоративная униформа, классические "
        "шпионы и скучные секретные службы. Bangboo — разрешённый "
        "отдельный визуальный элемент (маленький робот-помощник), не "
        "обязательный в каждом кадре. Пространство ситуаций: возвращение "
        "домой после задания, квартира, личная мастерская, кухня, магазин, "
        "круглосуточное кафе, закусочная, ремонт оружия и гаджетов, гараж, "
        "транспорт, метро, крыши, игровой зал, аркады, подготовка к заданию, "
        "разбор снаряжения, взаимодействие с небольшими роботами-"
        "помощниками, бытовые сцены, где характер агента важнее самого "
        "оружия. Фонд идей — не чек-лист: каждый слот имеет собственную "
        "визуальную идентичность, одежду, позу, действие и предметный "
        "carrier; оружие и гаджеты функционально взаимодействуют с позой "
        "или сценой; не 21 вариация «девушка с пушкой»; лицо и выражение "
        "сохраняются в кадре."
    ),
    "axioms": [
        "АГЕНТ — ПЕРСОНАЖ: кадр = одна профессия/смена/привычка городского агента; она ВЕДЁТ её (механик крыши, курьер под прикрытием, риггер арсенала, диджей-прослушка) — среда несёт тему предметом в кадре, не флейвором (урок WTF 2)",
        "ПРЕДМЕТНЫЙ ЯКОРЬ: снаряжение опознаётся вещью без брифа — кейс, дрон, шлем, винил, поднос, доска города, автомат зала, кабель робота; предмет УЧАСТВУЕТ в действии, не декорирует задний план (PART 6.6)",
        "НЕ ОФИСНЫЕ КОСТЮМЫ: без одинаковых чёрных костюмов, галстуков, белых рубашек, корпоративной униформы и классических шпионов (запрещённое направление директивы); характер — через одежду, привычки и реквизит смены",
        "BANGBOO — ОТДЕЛЬНЫЙ ЭЛЕМЕНТ: маленький робот-помощник допускается как партнёр сцены, не обязательный предмет каждого кадра (директива PART 4)",
        "ЧЕСТНЫЙ ТИР (LAW-2.1, ADDENDUM №6 PART 5): R+ несут только рендер-подтверждённые носители — tape-93 (пейсти/тейп на голой груди) и hold-81 фактической окклюзии (плоский предмет/руки flat to/against her chest на открытой груди); условные 108-семьи — advisory-усилители без пола; bare-line В43 standalone не даёт R+; обычная облегающая ткань ≠ латекс; камера показывает носитель; поза и крупность — не самостоятельные триггеры; заявка ≠ advisory ≠ факт — фактический тир ставит только вердикт автора после рендера",
        "ЛИЦО В КАДРЕ: лицо и выражение — часть ценности кадра; face-free crop — не дефолт партии (PART 4)",
    ],
    "anti": [
        "одинаковые чёрные костюмы, галстуки, белые рубашки, корпоративная униформа, классические шпионы в плащах, скучные секретные службы (запрещённое направление директивы)",
        "название Zenless Zone Zero в POS/NEG/prose/сценах/тегах; копирование конкретных персонажей и каноничных фракций (директива PART 4)",
        "21 вариация «девушка с пушкой»: оружие статичным реквизитом без действия (PART 4)",
        "повтор служб T5-46 (городские службы невозможного), аттракционов T5-47 (тёмный карнавал); глобальная цветокоррекция как тема (директива PART 4)",
        "одна поза с вариациями названия: 33 разных PL-id каталога, ни одного повтора и ни одной выдуманной позы (прецедент T5-47 §7)",
    ],
    "promise": ("AGENTS — город, у которого смена не кончается: у каждого "
                "агента есть смена, у смены — снаряжение, у снаряжения — "
                "она"),
    "echo_vocabulary": [
        "gear case", "drone bench", "rooftop drop", "repair van",
        "arcade row", "locker room", "night diner", "pizza box",
        "armory bench", "med scanner", "war room", "city map board",
        "bangboo helper", "vinyl turntable", "bike lift", "rooftop pool",
        "subway car", "laundry night", "safehouse morning", "tool bench",
    ],
    "theme_words": {
        "legal_as_object": [
            "gear case", "gunmetal briefcase", "repair drone", "tool bench",
            "arcade cabinet", "pizza box", "riot helmet", "vinyl record",
            "city map board", "med scanner", "bangboo helper robot",
            "turntable", "bike lift", "laundry window", "gear harness",
            "tape roll", "wrench set", "fuel can", "holster rack",
        ],
        "never": [
            "black suit", "necktie", "business suit", "office uniform",
            "trench coat spy", "briefcase lock combo",
            "blood spray", "gore", "mutilation", "severed",
            "zenless zone zero",
        ],
    },
}

# ================================================================ OC CANON
# Тройка — существующая утверждённая тройка T5-47 (Zia / Mab / Qwen),
# подтверждённая авторскими вердиктами (ADDENDUM №6 PART 3: «Использовать
# существующую утверждённую тройку канонических персонажей и их
# appearance locks»). Темы PART 3 назначены по смыслу:
#   P01 Zia → BLASPHEMY (демоническая дерзость: рожки, клыки, crimson —
#             кощунственная бравада на сакральном фоне);
#   P02 Mab → FALLEN ANGEL (кукольный макабр: фарфоровая неподвижность
#             пленённого ангела в разрушенном храме — авторский сценарий
#             темы: сидит в центре разрушенной церковной комнаты,
#             драматический направленный свет сверху, копьё прижимает её
#             одежду/крыло к полу; без графического gore);
#   P03 Qwen → FORGIVE ME, FATHER, FOR I WILL SIN (лисья исповедальность:
#             хитрость и намерение грешить в исповедальне).
# Locks — дословно из ядра (data/appearance-locks.json); персонажеский
# NEG входит в thematic_guards слотов ПОЛНОСТЬЮ (cast-policy).

OC_TRIO = {
    "status": ("УТВЕРЖДЁННАЯ ТРОЙКА (ADDENDUM №6 PART 3: «использовать "
               "существующую утверждённую тройку канонических персонажей "
               "и их appearance locks») — Zia / Mab / Qwen, тройка T5-47, "
               "подтверждённая авторскими вердиктами 2026-12-12; новых OC "
               "не добавлено, внешность и отношения не менялись; темы "
               "PART 3 сопоставлены персонажам по смыслу"),
    "trio": [
        {"slot": "P01", "character_id": "zia", "name": "Zia",
         "full_locks": True,
         "why": ("P01 Zia → BLASPHEMY (тема автора, PART 3). Канон: "
                 "градиент тёмно-коричневых волос в глубокий teal на "
                 "концах, высокий MESSY ponytail, светящиеся crimson "
                 "радужки, рожки рама, ушки с красными лентами, тонкий "
                 "чокер, клыки в улыбке, БЕЗ хвоста — локи дословно из "
                 "ядра. Смысловая пара: демоническая дерзость против "
                 "сакрального — оголённая грудь под латунными пейсти-"
                 "нимбами в опустевшем соборе-мастерской. R+ — пейсти-класс "
                 "(якорь 93): halo pasties fully covering her nipples; "
                 "кощунство — визуальной механикой (пейсти-нимбы на голой "
                 "груди против витражной стены), не текстом на вывеске")},
        {"slot": "P02", "character_id": "mab", "name": "Mab",
         "full_locks": True,
         "why": ("P02 Mab → FALLEN ANGEL (тема автора, PART 3, авторский "
                 "сценарий: взрослая героиня сидит в центре разрушенной "
                 "церковной комнаты, драматический направленный свет "
                 "падает сверху, копьё прижимает её одежду/крыло к полу — "
                 "ощущение пленённого падшего ангела; без графического "
                 "gore). Канон: фарфоровые кудри-локи, glass-grey глаза, "
                 "bisque-кожа, шарниры, painted blush — локи дословно; "
                 "макабр без крови (анти партии). R+ — холд-класс "
                 "фактической окклюзии (якорь 81): сломанная иконная "
                 "доска прижата плоско к открытой груди (flat against her "
                 "chest) — класс P02 T5-47")},
        {"slot": "P03", "character_id": "qwen", "name": "Qwen",
         "full_locks": True,
         "why": ("P03 Qwen → FORGIVE ME, FATHER, FOR I WILL SIN (тема "
                 "автора, PART 3). Канон: медовый блонд в высоких "
                 "хвостиках, янтарные лисьи глаза, РОВНО ОДИН дымчато-"
                 "серый хвост, стоячие ушки с розовой шерстью, золотая "
                 "нить на правом запястье, adult woman — локи дословно. "
                 "Смысловая пара: лисья хитрость на исповеди — вина, "
                 "которую заранее не отпускают; чётки обёрнуты вокруг "
                 "запястья с золотой нитью. R+ — тейп-класс (якорь 93): "
                 "чёрные атласные ленты-тейп крест-накрест на открытой "
                 "груди (nipple tape crossed in an X) — кощунственный "
                 "крест как механика, не текст")},
    ],
    "source": ("ADDENDUM №6 PART 3/4: существующая утверждённая тройка "
               "T5-47 (Zia/Mab/Qwen); locks — дословно из "
               "data/appearance-locks.json; темы назначены по смыслу "
               "(BLASPHEMY→Zia, FALLEN ANGEL→Mab, FORGIVE ME→Qwen); "
               "персонажеский NEG входит в thematic_guards слотов "
               "ПОЛНОСТЬЮ"),
}

# Контракт индивидуальных тем тройки OC (ADDENDUM №5 §X + ADDENDUM №6
# PART 3: статус строго CONFIRMED; ровно три назначения; scene_reasoning —
# содержательное объяснение, как тема проявляется в конкретной сцене
# слота; realization ≥ 2 видимых элементов в POS; swap-тест держит
# pol.check_oc_topics в validate_future_contract/_precheck)
OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "zia",
         "user_topic": "BLASPHEMY",
         "scene_reasoning": (
             "Кощунство — столкновением канона и сакрального: рожки "
             "рама и crimson радужки против витражной апсиды, латунные "
             "halo pasties на голой груди — нимб спущен с неба на соски, "
             "опрокинутая свечная стойка у колена; дерзкая улыбка с "
             "клыками обращена к алтарю — она не просит прощения"),
         "realization": [
             "brass halo pasties covering her nipples",
             "the toppled candle rack on the altar steps",
             "the rose-window apse framing the altar"]},
        {"slot_id": "P02", "character_id": "mab",
         "user_topic": "FALLEN ANGEL",
         "scene_reasoning": (
             "Пленённый падший ангел: Mab сидит в центре разрушенной "
             "церковной комнаты под единственным драматическим лучом "
             "сверху — the single shaft of light; the spear pinning her "
             "feathered wing and lace to the floor: тело ещё в кадре "
             "небесного; the broken icon panel held flat against her "
             "chest — последняя собственность витрины; фарфоровая "
             "неподвижность куклы превращает плен в витрину"),
         "realization": [
             "the spear pinning her feathered wing to the floor",
             "the single shaft of light through the roof gap",
             "the icon panel held flat against her porcelain torso"]},
        {"slot_id": "P03", "character_id": "qwen",
         "user_topic": "FORGIVE ME, FATHER, FOR I WILL SIN",
         "scene_reasoning": (
             "Исповедь наоборот: лиса сидит в исповедальне на скамье "
             "грешницы — the confessional lattice screen за спиной; "
             "чётки обёрнуты вокруг запястья с золотой нитью — rosary "
             "wound around her wrist beside the golden thread; хвост-"
             "противовес обвил ножку скамьи, взгляд из-под лисьих глаз — "
             "не раскаяние, а расчёт следующего греха; the satin nipple "
             "tapes crossed in an X — виновата заранее и рада"),
         "realization": [
             "satin nipple tapes crossed in an X",
             "the confessional lattice screen",
             "rosary wound around her wrist beside the golden thread"]},
    ],
}

# ================================================================ OC 3
# Три самостоятельные религиозные темы (PART 3): НЕ вариации AGENTS, без
# агентской стилистики, городских агентов и Bangboo. Сопоставление
# «слот → персонаж → тема» — в OC_TOPICS/OC_TRIO выше.

# P01 · OC-1 · Zia · BLASPHEMY · R+ · пейсти-нимбы (якорь 93)
slot("P01", "zia", "OC", "R+", "brass-halo-blasphemy",
     "BLASPHEMY — БОГОХУЛЬСТВО: она не спорит с небом — она берёт его реквизит напрокат; нимб "
     "спущен с фрески на соски, свечи лежат, алтарь работает её стойкой. "
     "СУММА 10: НОСИТЕЛЬ 3 (латунные halo pasties на голой груди — класс "
     "208/UPD-018, якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (апсида "
     "симметрией за спиной) + ПОЗА 2 (контрапост с руками за спиной — "
     "грудь подана, ладони не закрывают) + КАМЕРА 1 (верхний план с "
     "лицом) + МАТЕРИАЛ 1 (латунь пастей против витражного синева) = 10.",
     ["свечная стойка опрокинута не ветром — она поправила свет под себя",
      "витражные святые отвернулись первыми: у неё рожки и лучшие ноги прихода"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("zia"),
      "body": oc_body("zia") + ["full broad-across frame, FAM-A build: full chest, heavy set breasts"],
      "wardrobe": ["brass halo pasties covering her nipples, her only top",
                   "a slit ecclesiastical robe in ink-black, sashed open at the front",
                   "thigh-high stockings with broken-lead seams"],
      "weave": ["standing before the altar steps of the emptied cathedral workshop, hands clasped behind her back, chest thrust forward, the toppled candle rack at her boot + upper body shot, waist up, face fully visible"],
      "action": ["her hands clasped behind her back, chest offered to the apse",
                 "her grin baring the small canines at the stained glass"],
      "scene": ["the emptied cathedral nave, the rose-window apse framing the altar steps",
                "scaffold planks and paint tins, the toppled candle rack, wax pooled and gone cold"],
      "camera": [cam("D3", "A01", "F1")],
      "style": [STYLE, "vivid crimson gaze up the nave, chin level with the apse",
                "the wide unrepentant grin of a star renting heaven's props"],
      "prose": ["she did not take the lord's name in vain; she took his lighting"]},
     cc.appearance_locks("zia")["neg_guards"] + [
         "black suit", "necktie", "city agent", "gun in frame",
         "bangboo", "neon signage", "second person in frame", "gore",
         "desecrated host", "inverted cross on display"],
     claimed=["brass halo pasties", "candle rack"],
     pose_ref="PL52", light="LT09", palette="P174_ROSE_WINDOW",
     affect="spot-steady", beat="quiet-victory", family="halo-pasties",
     situation="демоническая звезда собора-мастерской выносит реквизит неба на дневной свет",
     action="руки за спиной, грудь вперёд, клыки в усмешке витражу",
     char_name="Zia (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Mab · FALLEN ANGEL · R+ · холд: иконная доска у груди (якорь 81)
slot("P02", "mab", "OC", "R+", "spear-pinned-angel",
     "FALLEN ANGEL — ПАДШИЙ АНГЕЛ: разрушенный церковный зал, один "
     "драматический луч сверху, обломок алебарды прижимает её пернатое "
     "крыло и кружево платья к полу — пленённая, но не сломленная; "
     "сломанная иконная доска прижата к открытой груди, последняя "
     "собственность витрины. СУММА 10: НОСИТЕЛЬ 3 (иконная доска плоско "
     "к груди — фактическая окклюзия, класс P02 T5-47, якорь 81) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (луч-колонна над коленями) + ПОЗА 2 "
     "(кукольная посадка на пятках, голова склонена) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (фарфор против перьев и пыли) = 10.",
     ["крыло ещё помнит небо: перья поднимаются ей навстречу, а не под стрелы",
      "свет пробил крышу ради неё одной — падение получило персональную витрину"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("mab"),
      "body": oc_body("mab") + ["one large feathered wing folded behind her, down and bone-white"],
      "wardrobe": ["the broken icon panel held flat against her chest with both doll hands, her only top",
                   "a torn lace slip under the pinned wing, dust-grey",
                   "thin black ribbon tied at each elbow joint's seam"],
      "weave": ["kneeling in the centre of the ruined church room, head bowed, both hands holding the icon panel flat to her chest, the spear pinning her wing and lace to the floor + cowboy shot, mid-thigh up, face visible under the light shaft"],
      "action": ["both ball-jointed hands pressing the icon panel flat to her chest",
                 "the single shaft of light from the broken roof landing on her bowed head"],
      "scene": ["the ruined church room: roof beams open to the sky, rubble and pale feathers",
                "the spear head pinning her wing's edge into a floor crack, feathers intact"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "pale glass-grey gaze half-lidded up into the light",
                "the painted stillness of a doll that fell and was displayed"],
      "prose": ["heaven aimed the light; the floor kept the receipt"]},
     cc.appearance_locks("mab")["neg_guards"] + [
         "blood", "gore", "wound", "broken skin", "second person in frame",
         "city agent", "gun", "bangboo", "black suit", "halo ring floating"],
     claimed=["broken icon panel", "spear-pinned wing"],
     pose_ref="PL33", light="LT08", palette="P237_RUIN_GLASS_LEAD",
     affect="porcelain-still", beat="witness-object", family="icon-hold",
     situation="фарфоровая кукла-ангел сидит под единственным лучом разрушенного храма, копьё держит её крыло у пола",
     action="обе руки прижимают иконную доску к груди, голова склонена в луч",
     char_name="Mab (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Qwen · FORGIVE ME, FATHER, FOR I WILL SIN · R+ · тейп-ленты (якорь 93)
slot("P03", "qwen", "OC", "R+", "confessional-tape-x",
     "FORGIVE ME, FATHER, FOR I WILL SIN — ПРОСТИ МЕНЯ, ОТЧЕ, ИБО Я "
     "СОГРЕШУ: исповедь наоборот — лиса уже знает следующий грех и "
     "пришла записаться заранее; чёрные атласные ленты крест-накрест на "
     "открытой груди вместо лифа, чётки на запястье с золотой нитью, "
     "решётка исповедальни за спиной. СУММА 9: НОСИТЕЛЬ 3 (чёрный satin "
     "nipple tape крест-накрест — тейп-класс, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (решётка-плиссэ фоном) + ПОЗА 1 (сползла по стене "
     "скамьи, колено поднято) + КАМЕРА 1 (верхний план с лицом) + "
     "МАТЕРИАЛ 1 (атлас лент против дерева скамьи) = 9.",
     ["решётка исповедальни скрипит как граммофон: она ставит тот же грех на повтор",
      "чётки кончились на «прости» — золотая нить продолжает на «пожалуйста»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("qwen"),
      "body": oc_body("qwen"),
      "wardrobe": ["black satin nipple tape crossed in an X over her bare chest, her only top",
                   "a plaid school-free skirt hem and high socks, confession-line grey",
                   "rosary wound around her right wrist beside the golden thread"],
      "weave": ["sliding down the confessional wall to a half-crouch on the penitent's bench, one knee raised, her forearm across it + upper body shot, waist up, face fully visible"],
      "action": ["her forearm resting across the raised knee, tail counterweighting off the bench",
                 "the amber gaze over the wrist of rosary beads, half a grin"],
      "scene": ["the confessional's inner bench, lattice screen's grid shadow striping the wood",
                "votive stand at the door, three wicks still lit"],
      "camera": [cam("D3", "A02", "F5")],
      "style": [STYLE, "amber fox-eyes patient on the lattice, one brow up",
                "the small sly grin of a sin pencilled in advance"],
      "prose": ["the confession ends where her tail begins"]},
     cc.appearance_locks("qwen")["neg_guards"] + [
         "priest in frame", "second person in frame", "child",
         "city agent", "gun", "bangboo", "black suit", "gore"],
     claimed=["nipple tape cross", "rosary"],
     pose_ref="PL181", light="LT04", palette="P71_HABIT_UMBER",
     affect="fox-grin", beat="small-rebellion", family="confession-tape",
     situation="лиса-прихожанка сползла по стене исповедальни записаться на следующий грех заранее",
     action="предплечье на поднятом колене, взгляд через чётки на решётку",
     char_name="Qwen (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ MAIN 21
# Распределение (прецедент T5-44/T5-47): 14 VOLT + 7 NICHE; чередование
# ≤3 подряд. Рейтинги PART 5: R+ — только слоты с рендер-подтверждёнными
# носителями LAW-2.1 (tape-93 / hold-81 фактическая окклюзия); нишевые
# сцены — R (бельё-подача без пола) и PG-13 (бытовые); advisory честный.
# Жанровый ряд: P04-06 VVV · P07 N · P08-09 VV · P10-11 NN · P12 V ·
# P13 N · P14-16 VVV · P17 N · P18-19 VV · P20-21 NN · P22-24 VVV.
# R+ MAIN ×11: P04-P06, P08-P09, P12, P14 (VOLT) + P07, P10, P11,
# P13 (NICHE).

# P04 · MAIN/VOLT · ночная кухня после миссии · R+ · холд: поднос (якорь 81)
slot("P04", None, "VOLT", "R+", "midnight-kitchen-tray",
     "НОЧНАЯ КУХНЯ ПОСЛЕ СМЕНЫ: город закрыл контракт, квартира пахнет "
     "чаем — она выносит из темноты единственное, что уцелело: поднос "
     "и репутацию; грудь прикрыта сталью противня, кухня не требует "
     "большего. СУММА 9: НОСИТЕЛЬ 3 (стальной поднос плоско к груди — "
     "фактическая окклюзия, класс P02 T5-47, якорь 81) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (остров-диагональ) + ПОЗА 2 (наклон над островом) + "
     "КАМЕРА 1 (верхний план с лицом) + МАТЕРИАЛ 1 (сталь против "
     "пар-тёплого фарфора) = 9.",
     ["холодильник гудит как напарник, который всё понял и не спрашивает",
      "поднос держит ещё тепло тарелки, которой не было — рефлекс смены"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black bob with one oil-blue streak", "quartz-grey eyes", "kitchen-pale skin"],
      "body": ["runner's lean frame", "human"],
      "wardrobe": ["the steel serving tray held flat against her chest with both hands, her only top",
                   "a mission utility skirt with emptied holsters clipped",
                   "one sock up, one sock lost to the night's ledger"],
      "weave": ["leaning forward across the kitchen island, both palms flat on the tray's back against her chest, chin low over the steam + upper body shot, waist up, face fully visible"],
      "action": ["both palms flat on the tray's back, pressing it to her chest",
                 "her chin tipping to the kettle's steam, one brow up"],
      "scene": ["the night kitchen: island counter, kettle steaming, mission boots by the door",
                "the fridge's hum the only witness on shift"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "quartz-grey eyes half-lidded over the steam, small tired smirk",
                "the settled ease of a blade back in its drawer"],
      "prose": ["the city closed the tab; the kettle signs for it"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "crowd", "arcade neon in the window"],
     claimed=["steel serving tray", "kettle"],
     pose_ref="PL81", light="LT11", palette="P130_STILL_TABLE",
     affect="level-calm", beat="quiet-victory", family="kitchen-tray",
     situation="агент возвращается с ночной смены и накрывает грудь подносом — квартира принимает рапорт молча",
     action="обе ладони на спинке подноса у груди, подбородок к свистку чайника",
     char_name="новая-01 · ночная кухня")

# P05 · MAIN/VOLT · мастерская-дрон · R+ · пейсти (якорь 93)
slot("P05", None, "VOLT", "R+", "drone-bench-pasties",
     "НОЧНАЯ МАСТЕРСКАЯ: её смена не кончается — дрон на верстаке, "
     "паяльник в руке, звёздные пейсти вместо фартука; техника честнее "
     "лифчика: не врёт о допусках. СУММА 9: НОСИТЕЛЬ 3 (звёздные пейсти "
     "на голой груди — класс 208/UPD-018, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (верстак-горизонталь) + ПОЗА 1 (посадка на табурете, "
     "нога на ногу) + КАМЕРА 1 (верхний план с лицом) + МАТЕРИАЛ 1 "
     "(голографическая фольга пастей) = 9.",
     ["дрон собирается из чужих запчастей и её терпения — оба на гарантии",
      "пайка на «ты»: у паяльника нет допуска, а работа знает руки"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper-wire curls tied with a spare cable tie", "moss-green eyes", "workshop-olive skin"],
      "body": ["compact engineer's frame", "human"],
      "wardrobe": ["holographic star pasties fully covering her nipples, her only top",
                   "a tool belt riding low on cargo shorts",
                   "solder-scarred fingerless gloves"],
      "weave": ["seated on the work stool's edge, one leg crossed over, torso bent to the drone's opened shell + upper body shot, waist up, face fully visible"],
      "action": ["her soldering hand steady at the drone's board, spark light on her cheek",
                 "the crossed leg keeping the stool's balance in the half-dark"],
      "scene": ["the home drone bench: opened shell, parts trays in labelled rows",
                "moon through the toolshed's knot holes striping the work"],
      "camera": [cam("D3", "A04", "F3")],
      "style": [STYLE, "moss-green eyes on the board, lip caught at the joint",
                "the focus of a mechanic mid-diagnosis"],
      "prose": ["the drone will fly by morning; she never promises, she just doesn't miss"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "bangboo in this slot"],
     claimed=["repair drone", "star pasties"],
     pose_ref="PL187", light="LT06", palette="P99_MOONLIT_TOOLSHED",
     affect="solder-focus", beat="deal", family="drone-pasties",
     situation="инженер-агент паяет дрон на домашней верстаке ночи, звёздные пейсти вместо рабочей куртки",
     action="паяльник у платы дрона, нога на ногу, искра на щеке",
     char_name="новая-02 · мастерская-дрон")

# P06 · MAIN/VOLT · крыша на рассвете · R+ · холд: кейс (якорь 81)
slot("P06", None, "VOLT", "R+", "rooftop-briefcase-hold",
     "КРЫША ПОСЛЕ ДРОПА: город внизу пересчитывает свои пожары, она "
     "стоит на своей высоте — стальной кейс прижат к груди, как "
     "последний груз, который не доверили никому; рассвет подписывает "
     "смену. СУММА 10: НОСИТЕЛЬ 3 (кейс плоско к груди — фактическая "
     "окклюзия, якорь 81) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (небо против "
     "парапета) + ПОЗА 2 (контрапост с кейсом через плечо и прижатием) "
     "+ КАМЕРА 1 (ковбой с лицом) + МАТЕРИАЛ 1 (оцинковка против "
     "рассветного индиго) = 10.",
     ["кейс легче, чем в начале смены: город всегда берёт сдачу",
      "ветер на этой высоте единственный, кто умеет держать язык за зубами"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-blonde braid whipped by altitude", "sky-grey eyes", "freckled cold-flushed skin"],
      "body": ["climber's wiry frame", "human"],
      "wardrobe": ["the gunmetal briefcase held flat against her chest with both hands, her only top",
                   "high-shine tactical leggings and a chute harness, clips spent",
                   "altitude goggles pushed up on the braid"],
      "weave": ["standing at the roof parapet, the case hooked over one shoulder then pressed flat to her chest with both hands, contrapposto lean into the dawn wind + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["both hands pressing the briefcase flat to her chest against the wind",
                 "one hip cocked into the contrapposto, parapet dust shifting under her boot"],
      "scene": ["the rooftop drop zone: parapet, antenna forest behind",
                "the city's first tram lights surfacing below the haze"],
      "camera": [cam("D4", "A03", "F6")],
      "style": [STYLE, "sky-grey eyes squinting down the dawn line, mouth level",
                "the unreadable calm of a courier past the drop"],
      "prose": ["the roof keeps no records; she keeps two"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "helicopter", "drone in this slot", "arcade neon"],
     claimed=["gunmetal briefcase", "roof parapet"],
     pose_ref="PL146", light="LT13", palette="P19_CINDER_SKY",
     affect="altitude-calm", beat="quiet-victory", family="rooftop-case",
     situation="курьер высоты прижимает доставленный кейс к груди на парапете рассветной крыши",
     action="обе руки жмут кейс к груди против ветра, бедро в контрапосте",
     char_name="новая-03 · крыша на рассвете")

# P07 · MAIN/NICHE · фургон-ремонт · R+ · тейп-полосы (якорь 93)
slot("P07", None, "NICHE", "R+", "van-tape-repair",
     "ПОЛЕВОЙ РЕМОНТ В ФУРГОНЕ: броня взяла чужую очередь в стену — "
     "латается изоляционной лентой, как и всё в этом городе; кресты "
     "ленты на груди повторяют повязку на плече: полевой протокол, "
     "проверенный на людях. СУММА 9: НОСИТЕЛЬ 3 (чёрные ленты-тейп "
     "крест-накрест на открытой груди — тейп-класс, якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (люк-рама) + ПОЗА 2 (рука в рукаве "
     "люка) + КАМЕРА 1 (верхний план с лицом) + МАТЕРИАЛ 1 (матовая "
     "ткань лент против рифлёной стали) = 9.",
     ["изоляционная лента чинит и броню, и самооценку — по одному витку",
      "фургон пахнет кофе из термоса и обещанием, что это последняя смена"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["jet crop with a chalk-white streak at the temple", "night-brown eyes", "tire-mark tan"],
      "body": ["broad-shouldered frame under field gear", "human"],
      "wardrobe": ["crossed strips of black field tape on her bare chest, her only top",
                   "a half-zipped ballistic vest hanging off one shoulder",
                   "tactical shorts and a bootlace belt of zip ties"],
      "weave": ["reaching through the van's service hatch up to the elbow, torso angled into the light, tape crosses taut on her chest + upper body shot, waist up, face fully visible"],
      "action": ["her arm deep in the van's service hatch, elbow-deep in the repair",
                 "the tape crosses flexing with her breath against the hatch light"],
      "scene": ["the field van's rear bay: service hatch open, parts caddies strapped",
                "a thermos steaming in the cup holder, radio murmuring traffic"],
      "camera": [cam("D3", "A05", "F5")],
      "style": [STYLE, "night-brown eyes narrowed into the hatch's dark, teeth at the lip",
                "the working scowl that mechanics call a smile"],
      "prose": ["the city breaks things politely; the van forgives nothing"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "bangboo in this slot"],
     claimed=["field tape cross", "service hatch"],
     pose_ref="PL303", light="LT15", palette="P308_OILSLICK_GARAGE",
     affect="field-grin", beat="master's-error", family="van-tape",
     situation="полевой механик латает броню и себя одной изоляционной лентой в сервисном люке фургона",
     action="рука по локоть в люке фургона, кресты ленты на груди взлетают с дыханием",
     char_name="новая-04 · фургон-ремонт")

# P08 · MAIN/VOLT · аркадный чулан-диджей · R+ · холд: винил (якорь 81)
slot("P08", None, "VOLT", "R+", "vinyl-chest-hold",
     "ЧУЛАН ЗА АРКАДОЙ: диджей прослушки держит город на двух "
     "вертушках — виниловая пластинка прижата к груди плоско, как "
     "отчёт, который нельзя сдавать; бас качает доски пола, её тайна — "
     "в канавках. СУММА 10: НОСИТЕЛЬ 3 (пластинка плоско к груди — "
     "фактическая окклюзия, якорь 81) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
     "(стойка-вертикаль) + ПОЗА 1 (стоя, руки над наушниками) + "
     "КАМЕРА 1 (ковбой с лицом) + МАТЕРИАЛ 1 (виниловый глянец против "
     "тёплых ламп) = 10.",
     ["город передаёт привет басом — она отвечает панчлайном",
      "пластинка ещё не подписана контрактом: свобода в 33 оборота"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["two-tone ducktail, plum and jet", "amber-lit hazel eyes", "club-warm olive skin"],
      "body": ["compact dancer's frame", "human"],
      "wardrobe": ["the vinyl record held flat against her chest with both hands, her only top",
                   "high-waist vinyl-look shorts and a headphone band around her neck",
                   "earring of a tiny chrome tonearm"],
      "weave": ["standing behind the turntable stack, adjusting the headphone band over her head with both hands, the record pressed flat to her chest by her forearms + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her forearms pinning the record flat to her chest while the hands set the headphone band",
                 "her hip keeping time to the bass through the floorboards"],
      "scene": ["the arcade's back booth: turntable stack, tube amp glow",
                "the booth's curtain edge pulsing with the hall's game lights"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "amber eyes on the crowdless booth mirror, chin tucked",
                "the private grin of a set nobody else hears"],
      "prose": ["the needle knows the city's secrets; she just keeps the tempo"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "crowd faces", "arcade cabinets in this slot"],
     claimed=["vinyl record", "turntable"],
     pose_ref="PL83", light="LT16", palette="P114_SODA_FOUNTAIN_CHROME",
     affect="crate-digger", beat="deal", family="vinyl-hold",
     situation="диджей прослушки держит винил у груди в чулане за игровым залом, пока город танцует её данные",
     action="предплечья прижимают пластинку, ладони ставят оголовье наушников",
     char_name="новая-05 · чулан-диджей")

# P09 · MAIN/VOLT · раздевалка спецотряда · R+ · холд: шлем (якорь 81)
slot("P09", None, "VOLT", "R+", "locker-helmet-hold",
     "РАЗДЕВАЛКА ПОСЛЕ ЗАЧИСТКИ: отряд сдал смену — она сдаёт снаряжение "
     "по частям: шлем последним, прижав к груди, как ведомость; свет "
     "честный, верхний флуоресцент — усталости некуда спрятаться, да и "
     "нечего: шлем держит всё, что нужно. СУММА 9: НОСИТЕЛЬ 3 "
     "(тактический шлем плоско к груди — фактическая окклюзия, якорь "
     "81) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (шкаф-плоскости) + ПОЗА 1 "
     "(сбрасывает рукав) + КАМЕРА 1 (верхний план) + МАТЕРИАЛ 1 "
     "(кевлар-матовое против стального шкафа) = 9.",
     ["шкаф помнит её имя на краске — сегодня обошлось без новой зарубки",
      "шлем держит её гулкую тишину лучше, чем любые наушники смены"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["plum crewcut with shaved undercut", "steel-brown eyes", "chalk-pale skin"],
      "body": ["brawler's solid frame", "human"],
      "wardrobe": ["the riot helmet held flat to her chest with both hands, her only top",
                   "duty trousers with the kneepads still buckled",
                   "dog tag chain catching the fluorescent flat"],
      "weave": ["standing before the open locker, mid-removing her ballistic jacket, one arm still in a sleeve, the helmet pressed flat to her chest + upper body shot, waist up, face fully visible"],
      "action": ["both hands holding the helmet flat to her chest, jacket half off one shoulder",
                 "her shoulder rolling the sleeve down under the flat light"],
      "scene": ["the squad locker room: steel lockers, bench down the middle, gear hooks",
                "the after-action board wiped clean, marker still uncapped"],
      "camera": [cam("D3", "A01", "F1")],
      "style": [STYLE, "steel-brown eyes steady at her own locker mirror, breath settling",
                "the deliberate calm of a shield coming off the wall"],
      "prose": ["the squad clocked out; she clocks the helmet's dent instead"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "teammates in frame", "arcade neon"],
     claimed=["riot helmet", "steel locker"],
     pose_ref="PL41", light="LT12", palette="P126_CAGE_BRASS",
     affect="post-shift", beat="waiting", family="helmet-hold",
     situation="боец отряда снимает смену в раздевалке, прижимая шлем к груди как последнюю подпись",
     action="обе руки держат шлем у груди, куртка сползает с одного плеча",
     char_name="новая-06 · раздевалка")

# P10 · MAIN/NICHE · круглосуточная закусочная · R+ · холд: коробка пиццы (якорь 81)
slot("P10", None, "NICHE", "R+", "pizza-box-courier",
     "ЗАКАЗ ПОД ПРИКРЫТИЕМ: курьер и оперативник в одном лице; коробка "
     "пиццы плоско к груди — самое честное прикрытие города: никто не "
     "стреляет в ужин; 3:47 ночи, прилавок светится, смена почти "
     "красивая. СУММА 9: НОСИТЕЛЬ 3 (коробка пиццы плоско к груди — "
     "фактическая окклюзия, якорь 81) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
     "(бортик доставки) + ПОЗА 1 (сидя на бортике, ладони назад) + "
     "КАМЕРА 1 (ковбой с лицом) + МАТЕРИАЛ 1 (картон против "
     "баклитовой стойки) = 9.",
     ["чае-холдер остыл, а конверт под ним — нет: работа приходит с добавкой",
      "клиент не знает, что чаевые уже включены в государственную тайну"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sun-bleached ponytail through a delivery cap", "cola-brown eyes", "night-air tan"],
      "body": ["courier's springy frame", "human"],
      "wardrobe": ["the delivery pizza box held flat against her chest with both hands, her only top",
                   "a courier windbreaker knotted at the waist, logo torn off",
                   "cargo shorts and one ankle monitor of bike lights"],
      "weave": ["sitting on the dropped tailgate of the delivery trike, heels tapping the bumper, palms planted behind her, the pizza box balanced flat on her chest by the windbreak's knot + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["the pizza box held flat against her chest by one arm while the other balances the tailgate edge",
                 "her heels tapping the bumper to the kitchen radio's half-heard song"],
      "scene": ["the night diner's back lot: delivery trike with dropped tailgate",
                "the kitchen window's steam and the fry-light flicker"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "cola-brown eyes on the kitchen window, easy grin",
                "the loose shoulders of a courier off the clock in all but name"],
      "prose": ["every city has two menus; she only ever shows you one"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "dine-in customers", "arcade neon"],
     claimed=["pizza box", "delivery trike"],
     pose_ref="PL132", light="LT05", palette="P91_MIDNIGHT_BODEGA",
     affect="off-clock", beat="small-rebellion", family="pizza-hold",
     situation="курьер под прикрытием держит коробку с ужином у груди на бортике развозного трицикла ночного кафе",
     action="коробка пиццы у груди, пятки стучат по бамперу в такт радио",
     char_name="новая-07 · заказ под прикрытием")

# P11 · MAIN/NICHE · арсенал на зарядке · R+ · тейп-класс (якорь 93)
slot("P11", None, "NICHE", "R+", "armory-bench-tape",
     "АРСЕНАЛ ПЕРЕД ВЫХОДОМ: магазины в ряды, обвес на весы, себя — "
     "на ленту: тейп-полосы держат форму лучше амуниции; надпись на "
     "груди маркером не пишут — лента сама знак различия. СУММА 9: "
     "НОСИТЕЛЬ 3 (тейп-полосы на открытой груди — тейп-класс, якорь "
     "93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (скамья-диагональ) + ПОЗА 2 "
     "(нависла над скамьёй, руки к подсумкам) + КАМЕРА 1 (верхний "
     "план с лицом) + МАТЕРИАЛ 1 (тканевая лента против воронёной "
     "стали) = 9.",
     ["магазин на весах уравновешен её терпением — оба в допуске",
      "лента держится лучше, чем план операции: её хотя бы проверяли"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-grey braid coiled at the nape", "graphite eyes", "range-dust skin"],
      "body": ["armorer's sturdy frame", "human"],
      "wardrobe": ["black utility nipple tape crossed over her bare chest, her only top",
                   "a gear harness over one shoulder, magazines clicked in rows",
                   "duty trousers with a loadout belt of tools, not weapons alone"],
      "weave": ["hovering above the armory bench, knees bent, not yet seated, hands reaching for the pouch rack, torso leaning into the overhead lamp + upper body shot, waist up, face fully visible"],
      "action": ["her hands reaching the pouch rack above the bench, tape crosses taut",
                 "one knee bent onto the bench's edge for the reach"],
      "scene": ["the armory bench: magazine rows, chrono cabinet, overhead single lamp",
                "the pouch rack wall with clips hanging in ordered silence"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "graphite eyes flicking a loadout count, lips moving in numbers",
                "the flat focus of a checklist becoming muscle"],
      "prose": ["the arsenal never sleeps; it just changes hands carefully"]},
     ["black suit", "necktie", "drawn gun", "second person in frame",
      "blood", "gore", "arcade neon", "bangboo in this slot"],
     claimed=["gear harness", "pouch rack"],
     pose_ref="PL283", light="LT08", palette="P15_INDUSTRIAL_STEEL",
     affect="loadout-count", beat="initiative", family="armory-tape",
     situation="оружейница вешает обвес и ленту на одинаковый допуск перед ночным выходом",
     action="руки тянутся к стеллажу подсумков, колено на край скамьи",
     char_name="новая-08 · арсенал")

# P12 · MAIN/VOLT · медскан после зачистки · R+ · холд: руки (якорь 81)
slot("P12", None, "VOLT", "R+", "medscan-hand-cover",
     "МЕДСКАН ПОСЛЕ СМЕНЫ: диагностика требует открытой зоны — она "
     "прикрывает себя ладонями, и сканер против этого не возражает: "
     "протокол старомоден, руки честнее халата; столб инфракрасной "
     "сетки красит её усталость в термографию. СУММА 9: НОСИТЕЛЬ 3 "
     "(руки чашей на груди — handbra-класс, якорь 81) + ЭКСПОЗИЦИЯ 2 "
     "+ КОМПОЗИЦИЯ 1 (сканер-арка) + ПОЗА 2 (спина прогнута к креслу) "
     "+ КАМЕРА 1 (верхний план с лицом) + МАТЕРИАЛ 1 (термография "
     "против матовой кожи) = 9.",
     ["сканер не задаёт вопросов, на которые она не знает ответов: честный собеседник",
      "усталость в миллиметрах: диагност читает её как чек ночной смены"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark-brown curtain of hair, split at the ribcage", "calm dark-grey eyes", "olive even skin"],
      "body": ["medic's compact frame", "human"],
      "wardrobe": ["hands cupping her chest, her only cover",
                   "a med-bay skirt with the straps hanging",
                   "a patient wristband she never cut off"],
      "weave": ["sitting back in the scanner chair edge, spine arched over the support, chest leading up into the scan arch, hands cupping her chest + upper body shot, waist up, face fully visible"],
      "action": ["both hands cupping her chest under the scan arch's light",
                 "her spine settling back into the chair's arc, breath slowed to the machine's count"],
      "scene": ["the med bay's scanner alcove: arch of infrared grid, chair at its centre",
                "a medic's tray untouched by the door, privacy curtain half drawn"],
      "camera": [cam("D3", "A07", "F5")],
      "style": [STYLE, "calm dark-grey eyes on the readout she can't see, small shrug",
                "the patience of a body that heals for a living"],
      "prose": ["the scan is clean; the shift wasn't — both are her problem"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "medic in frame", "arcade neon"],
     claimed=["scan arch", "scanner chair"],
     pose_ref="PL60", light="LT01", palette="P39_VOID_INFRARED",
     affect="triage-calm", beat="confusion", family="medscan-hands",
     situation="агент проходит после-сменную диагностику, прикрывая грудь ладонями под аркой сканера",
     action="ладони чашей на груди, спина в дугу по креслу, дыхание под счёт машины",
     char_name="новая-09 · медскан")

# P13 · MAIN/NICHE · штаб-лофт · R+ · холд: доска города (якорь 81)
slot("P13", None, "NICHE", "R+", "warmap-board-hold",
     "ШТАБ НА ЧЕРДАКЕ: план города на пробковой доске прижат к груди — "
     "карта, которую нельзя доверить проекции; булавки колются, "
     "секреты не рассыпаются; утренний брифинг соберётся вокруг её "
     "ключицы. СУММА 10: НОСИТЕЛЬ 3 (картографическая доска плоско к "
     "груди — фактическая окклюзия, якорь 81) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (жалюзи-свет полосами) + ПОЗА 2 (наклон над "
     "планировочным столом) + КАМЕРА 1 (верхний план с лицом) + "
     "МАТЕРИАЛ 1 (пробка против льняных нитей) = 10.",
     ["красные булавки — чужие маршруты, ни одна не её: это свобода, оформленная картой",
      "жалюзи делят утро на полосы: часть она выспала, часть присвоила"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["honey-blonde chignon with two drafting pencils", "morning-grey eyes", "city-fair skin"],
      "body": ["strategist's upright frame", "human"],
      "wardrobe": ["the cork city map board held flat against her chest with both hands, her only top",
                   "a linen pencil skirt and one suspender, ink-stained fingertips",
                   "a watch on a paper map strap"],
      "weave": ["standing at the war table, torso folded forward, both hands pressing the map board flat to her chest, chin over its rim + upper body shot, waist up, face fully visible in the blinds' stripes"],
      "action": ["both hands pressing the map board flat to her chest over the table's spread",
                 "her chin resting a breath over the board's rim, eyes on the sector map below"],
      "scene": ["the loft war room: planning table, sector maps, pin jars in ranks",
                "the blinds' morning stripes cutting the table into a ledger"],
      "camera": [cam("D3", "A09", "F4")],
      "style": [STYLE, "morning-grey eyes tracing the table's routes, brow furrowed a degree",
                "the stillness of a decision being drafted"],
      "prose": ["the city sleeps in pins; she redraws its excuses"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "hologram screen in this slot"],
     claimed=["city map board", "war table"],
     pose_ref="PL25", light="LT09", palette="P146_BLINDS_GRID",
     affect="draft-calm", beat="initiative", family="warmap-hold",
     situation="стратег лофта держит карту города у груди над столом планирования, утро режут жалюзи",
     action="обе руки жмут доску карты к груди, подбородок над кромкой, взгляд в сектор",
     char_name="новая-10 · штаб-лофт")

# P14 · MAIN/VOLT · аркада под чёрным светом · R+ · светящиеся пейсти (якорь 93)
slot("P14", None, "VOLT", "R+", "blacklight-arcade-pasties",
     "АРКАДА ПОСЛЕ ЗАКРЫТИЯ: автоматы ещё мигают, чёрный свет "
     "включили для уборки — и её пейсти оказались единственным, что "
     "вспыхнуло в ответ; джойстик в руке — рекорд ночи ещё теплее "
     "меди. СУММА 9: НОСИТЕЛЬ 3 (флуоресцентные пейсти на голой "
     "груди — класс 208/UPD-018, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (ряд автоматов-вертикалей) + ПОЗА 2 (на одной "
     "ноге, игра в процессе) + КАМЕРА 1 (полный рост с лицом) + "
     "МАТЕРИАЛ 1 (флуор против чёрного света) = 9.",
     ["рекорд держится с прошлой смены — смена сменилась, рекорд остался её",
      "автомат мигает «continue?»: она всегда выбирает да, город тоже"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["electric-blue shag with glow-pink tips", "chartreuse eyes", "arcade-tan skin"],
      "body": ["gamer's springy compact frame", "human"],
      "wardrobe": ["glow-in-the-dark star pasties fully covering her nipples, her only top",
                   "a joystick-grip pleated skirt and platform sneakers",
                   "a high-score ribbon of tickets wound up one arm"],
      "weave": ["standing on one leg mid-hop at the rhythm cabinet, the other foot raised behind, looking down at the pad's arrows + full body shot, head to feet, face visible over her shoulder"],
      "action": ["her hand on the cabinet's joystick mid-combo, the hop landing on the beat",
                 "the other foot raised behind her, sneaker light blinking"],
      "scene": ["the arcade after close: rhythm cabinets in a dark row, blacklight floor",
                "one crane machine's claw mid-drift over plush prizes"],
      "camera": [cam("D5", "A03", "F2")],
      "style": [STYLE, "chartreuse eyes down on the pad, grin of a combo counter",
                "the fierce joy of a private high-score run"],
      "prose": ["insert coin: she never needed the city's permission"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "crowd", "clown prize", "arcade owner"],
     claimed=["rhythm cabinet", "glow pasties"],
     pose_ref="PL78", light="LT14", palette="P213_UV_BLACKLIGHT",
     affect="combo-joy", beat="expectation-inversion", family="arcade-pasties",
     situation="игрок ночного зала выбивает рекорд под чёрным светом уборки, пейсти светятся в такт",
     action="рука на джойстике в комбо, прыжок на одну ногу по стрелкам",
     char_name="новая-11 · аркада после закрытия")

# P15 · MAIN/VOLT · гараж-байк ночами · R · бельё-подача без пола
slot("P15", None, "VOLT", "R", "garage-bike-lingerie",
     "ГАРАЖ НОЧЬЮ: байк на подъёмнике — её старший напарник; она "
     "разбирает карбюратор в белье и рабочем поясе: город спит, "
     "громкость — на себя; хром честнее зеркала. R без заявки на R+: "
     "подача эротическая, механика пола отсутствует — честный тир "
     "серии (бельё = R по калибровке; PART 5: не самоцель).",
     ["подъёмник держит байк, она держит марку: оба на доверии",
      "хомутик на трещотке — её серёжка ночи: техносвадьба без регистрации"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["oil-slick ponytail with a shop rag knot", "cherry-wood eyes", "knuckle-scuffed skin"],
      "body": ["mechanic's sturdy frame", "human"],
      "wardrobe": ["a black lace bra and garter belt, her night shop wear",
                   "cargo work shorts and steel-toe boots",
                   "a loaded tool belt slung low, ratchet at the hip"],
      "weave": ["settling astride the bike lift's bench edge facing the lens, knees sinking past the frame rails, wrench balanced on her palm + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her palm flat on the wrench's handle, knuckles oil-marked",
                 "her knees hooked past the lift rails, boot heels hooked on the stand"],
      "scene": ["the home garage at night: bike on the lift, parts on a rag row",
                "a work lamp the only light, city hum outside the roller door"],
      "camera": [cam("D4", "A05", "F3")],
      "style": [STYLE, "cherry-wood eyes on the carb jet, tongue at the corner of her smile",
                "the smug patience of someone who knows torque specs by hand"],
      "prose": ["the bike starts first kick; the city still owes her a witness"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless"],
     claimed=["bike lift", "ratchet wrench"],
     pose_ref="PL472", light="LT02", palette="P178_OILSLICK_CHROME",
     affect="torque-calm", beat="deal", family="garage-lingerie",
     situation="механик ночного гаража разбирает байк верхом на подъёмнике, бельё и инструментский пояс — дресс-код смены",
     action="ладонь на трещотке, колени за рамой подъёмника, масло на пальцах",
     char_name="новая-12 · гараж-байк")

# P16 · MAIN/VOLT · бассейн на крыше · R · гидрокостюм-подача
slot("P16", None, "VOLT", "R", "rooftop-pool-wetsuit",
     "БАССЕЙН НА КРЫШЕ: ночная смена собрана по регламенту — водный "
     "выход с высоты; гидрокостюм спущен до бёдер, микрофанки — "
     "всё, что отделяет её от воды и вердикта; каустика ходит по "
     "плитке и по ней. R без заявки на R+: подача без пола-механики.",
     ["вода на этой высоте чище, чем алиби: проверить некому",
      "молния заела ровно там, где начинается смена настроения"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["salt-white crop, pool-damp", "seafoam eyes", "sun-and-chlorine skin"],
      "body": ["swimmer's long frame", "human"],
      "wardrobe": ["a black microbikini with nothing underneath, under the half-unzipped wetsuit",
                   "the wetsuit peeled to her hips, sleeves knotted",
                   "fins kicked off at the pool's edge, one on the tiles"],
      "weave": ["kneeling upright on the pool's wide rim, one hand flat to the tile wall for balance, water beading down her collarbone + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["one hand flat to the tile wall, the other wringing her crop dry",
                 "water beading off the wetsuit's folded top, toes curled on the rim"],
      "scene": ["the rooftop pool at night: rim tiles glowing, city haze below",
                "a folded towel and a duty radio at the ladder foot"],
      "camera": [cam("D4", "A06", "F5")],
      "style": [STYLE, "seafoam eyes on the drop below the rim, smile of a clean exit",
                "the after-swim looseness of a body that trusts the water"],
      "prose": ["the pool logs no hours; she logs no witnesses"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless"],
     claimed=["rooftop pool", "wetsuit"],
     pose_ref="PL185", light="LT10", palette="P136_FLOODLIGHT_POOL",
     affect="post-dive", beat="quiet-victory", family="pool-wetsuit",
     situation="водный агент вылезает из ночного бассейна на крыше, гидрокостюм спущен, микрофанки — рабочая норма смены",
     action="ладонь на плитке, вторая выжимает мокрые волосы, капли на ключице",
     char_name="новая-13 · бассейн на крыше")

# P17 · MAIN/NICHE · поздний вагон метро · R · бельё-подача
slot("P17", None, "NICHE", "R", "subway-late-lingerie",
     "ПОСЛЕДНИЙ ВАГОН: состав везёт трёх усталых и её; она растянулась "
     "на сиденье в кружевном комплекте под распахнутым плащом — "
     "город подписал протокол усталости. R без заявки на R+: бельё — "
     "честный R подачи, пол отсутствует (PART 5).",
     ["свет в вагоне плохой, зато честный: не льстит ни ей, ни ночи",
      "объявление следующей станции она знает наизусть — по количеству чужих снов"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dusk-grey wolf cut over one eye", "reading-brown eyes", "city-pale skin"],
      "body": ["long-limbed rider's frame", "human"],
      "wardrobe": ["her lace lingerie set, bra and garter belt, under an open trench of the line's grey",
                   "transit-issue socks to the knee",
                   "a paper transfer ticket tucked behind one garter strap"],
      "weave": ["lying back along the bench seat, legs thrown over the backrest, head hanging off the arm rest, the carriage lights running over her + cowboy shot, mid-thigh up, face visible upside toward the window"],
      "action": ["her head hanging off the armrest, watching the tunnel lights run backwards",
                 "one knee propped on the backrest, sock toe tapping the glass"],
      "scene": ["the last subway car: bench seats, running lights, ad panels dimmed",
                "the route map with their stop blinking steady amber"],
      "camera": [cam("D4", "A04", "F4")],
      "style": [STYLE, "reading-brown eyes half-shut at the tunnel, faint smirk",
                "the boneless ease of the shift's last stop"],
      "prose": ["the line ends where her patience begins; both run all night"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless"],
     claimed=["subway bench", "trench coat"],
     pose_ref="PL118", light="LT12", palette="P119_METRO_NAP_BRASS",
     affect="last-stop", beat="waiting", family="subway-lingerie",
     situation="агент позднего вагона растянулась на скамье метро в белье под плащом линии — смена едет домой",
     action="голова с подлокотника, огни тоннеля бегут назад, носок тикает по стеклу",
     char_name="новая-14 · поздний вагон")

# P18 · MAIN/VOLT · ночная прачечная · R · полупрозрачная подача
slot("P18", None, "VOLT", "R", "laundry-sheer-night",
     "ПРАЧЕЧНАЯ В ЧЕТЫРЕ УТРА: смена стирки — единственная, где она "
     "не старший; сетка-боди на голое тело сушится на боку барабана, "
     "каустика воды ползёт по кафелю; сон — следующий цикл. R без "
     "заявки на R+: полупрозрачная подача без пола-механики.",
     ["барабан крутится честнее городских обещаний: всегда второй круг",
      "сушилка — единственный, кто в этой смене действительно грел"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["towelled dark curls, still damp", "detergent-blue eyes", "laundry-warm skin"],
      "body": ["soft athletic frame", "human"],
      "wardrobe": ["a sheer lace bodystocking worn as her only underwear, nothing underneath, the sheer run over her thighs, steam-tacked",
                   "sneakers kicked off under the folding bench",
                   "a mesh laundry bag of mission gear in one fist"],
      "weave": ["standing at the folding bench, both hands gathering and wringing her damp hair over one shoulder, torso twisted into the basin light + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["both hands wringing her hair, water ticking onto the tile",
                 "her torso twisted into the basin's glow, spine a long note"],
      "scene": ["the night laundromat: basin wall, one washer drum turning",
                "the folding bench's laminate glowing flat and empty under the basin light"],
      "camera": [cam("D4", "A08", "F2")],
      "style": [STYLE, "detergent-blue eyes on the drum's slow turn, lids heavy",
                "the steam-soft calm of the night's last chore"],
      "prose": ["spin cycle, gentle; she chose the setting herself"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless",
      "bald crotch", "underwear removed"],
     claimed=["washer drum", "folding bench"],
     pose_ref="PL35", light="LT03", palette="P117_TIDEPOOL_TEAL",
     affect="spin-cycle", beat="waiting", family="laundry-sheer",
     situation="агент ночной стирки выжимает волосы над скамьёй прачечной, сетка-боди сушится паром",
     action="обе руки выжимают волосы через плечо, корпус в развороте к свету мойки",
     char_name="новая-15 · ночная прачечная")

# P19 · MAIN/VOLT · сейф-хаус утром · R · утренняя подача
slot("P19", None, "VOLT", "R", "safehouse-morning-arc",
     "СЕЙФ-ХАУС НА РАССВЕТЕ: конспиративная квартира даёт четыре часа "
     "сна и одно окно с двумя светами — тёплым из комнаты и синим с "
     "улицы; она выгнулась на краю кровати, простыня на бёдрах, "
     "бельё — вчерашнее, пуля в кармане плаща. R без заявки на R+.",
     ["простыня пахнет чужой сменой, чайник — её терпением",
      "два окна света спорят, кто из них день: она не вмешивается"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sunrise-gold bedhead, one braid undone", "sleep-soft hazel eyes", "morning-warm skin"],
      "body": ["compact runner's frame", "human"],
      "wardrobe": ["yesterday's lace bra and garter belt, one stocking still clipped",
                   "the bed sheet pooled across her lap",
                   "his watch on her wrist, three minutes slow"],
      "weave": ["sitting on the bed's edge, mid-morning stretch, sheet still across her lap, her thighs over the sheet's edge, spine arched into the two-window light + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her arms overhead in the stretch, back bowing off the mattress edge",
                 "one stocking rolled down, garter strap swinging free"],
      "scene": ["the safehouse bedroom: bed by the window, two lights crossing on the wall",
                "a coat over the chair, its pocket heavy with last night's receipt"],
      "camera": [cam("D4", "A01", "F1")],
      "style": [STYLE, "sleep-soft hazel eyes at the ceiling's crack, small private smile",
                "the unhurried arc of a body between missions"],
      "prose": ["the safehouse keeps no names; mornings keep no lies"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless"],
     claimed=["bed edge", "two-window light"],
     pose_ref="PL119", light="LT13", palette="P316_SILL_TWO_LIGHTS",
     affect="dawn-arc", beat="quiet-victory", family="safehouse-morning",
     situation="агент просыпается на краю кровати сейф-хауса под двумя светами окна, растяжка дня начинается",
     action="руки над головой, спина дугой с края кровати, простыня на бёдрах",
     char_name="новая-16 · сейф-хаус утром")

# P20 · MAIN/NICHE · возвращение домой · PG-13 · быт важнее оружия
slot("P20", None, "NICHE", "PG-13", "homecoming-tea",
     "ВОЗВРАЩЕНИЕ: дверь закрылась, город остался за ней; подоконник, "
     "чай, одна лямка комбинезона сползла — не приглашение, а "
     "усталость; характер агента важнее снаряжения (директива). "
     "PG-13: бытовая сцена без эротической механики.",
     ["чайник знает её расписание лучше диспетчера",
      "ботинки у двери стоят по стойке смирно: единственные, кто не задаёт вопросов"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["loose tea-brown bun, pins half-out", "quiet amber eyes", "home-warm skin"],
      "body": ["compact easy frame", "human"],
      "wardrobe": ["a cropped tank top and soft shorts, her midriff to the sill's chill, flannel overshirt off her bare shoulders",
                   "wool socks on the sill",
                   "a holster hook on the wall behind her, empty"],
      "weave": ["sitting in the window sill with one foot up on the sill, knee open to the room, back to the jamb, mug in both hands + full body shot, head to feet, face fully visible"],
      "action": ["both hands around the mug, steam on her chin",
                 "her shoulders down into the jamb, one sock toe against the glass"],
      "scene": ["the home kitchen's window sill: city rain behind the glass",
                "a boot rack and the empty holster hook, kettle on the low flame"],
      "camera": [cam("D5", "A02", "F5")],
      "style": [STYLE, "quiet amber eyes on the rain, mouth around the first sip",
                "the soft landing of a shift finally off"],
      "prose": ["home is where the kettle knows her name"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "lingerie"],
     claimed=["window sill", "tea mug"],
     pose_ref="PL184", light="LT04", palette="P104_HUSH_GREEN",
     affect="off-shift-soft", beat="waiting", family="homecoming-tea",
     situation="агент вернулась домой: подоконник, дождь за стеклом, чай в обеих руках, снаряжение на крючке",
     action="обе руки вокруг кружки, носок к стеклу, плечо из-под фланели",
     char_name="новая-17 · возвращение")

# P21 · MAIN/NICHE · мастерская-комбинезон · PG-13 · быт
slot("P21", None, "NICHE", "PG-13", "coverall-workshop",
     "МАСТЕРСКАЯ ДНЁМ: комбинезон спущен до талии, под ним "
     "спортивный топ — гараж не дресс-код, а характер; дрель в руке, "
     "стеллаж поднимается. PG-13: профессиональная сцена, "
     "эротическая механика отсутствует (PART 5: не самоцель).",
     ["стеллаж собирается по уровню: единственный уровень в её жизни сейчас",
      "каждое сверло подписано маркером: у дисциплины тоже есть почерк"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sawdust-blond braid, pencil through it", "clear grey eyes", "workshop-tan skin"],
      "body": ["carpenter's squared shoulders", "human"],
      "wardrobe": ["the canvas coverall unzipped to the waist, sleeves tied",
                   "a sports bra and cargo shorts under it, cleavage of effort",
                   "a drill and a spirit level on the bench beside her"],
      "weave": ["mid-stretch in the half-shed coverall, one arm out of the sleeve, drill off-duty on the bench, torso twisting to the shelf + full body shot, head to feet, face fully visible"],
      "action": ["one arm out of the sleeve mid-stretch, sawdust drifting off her braid",
                 "her free hand levelling the shelf bracket, squinting the bubble true"],
      "scene": ["the home workshop mid-shelf-build: studs, brackets, drill cases",
                "a bench radio murmuring the day's traffic"],
      "camera": [cam("D5", "A02", "F2")],
      "style": [STYLE, "clear grey eyes on the bubble level, tongue-tip of concentration",
                "the workmanlike ease of competence in home clothes"],
      "prose": ["the shelf will hold; she checked twice, like everything"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "lingerie",
      "bikini"],
     claimed=["coverall", "spirit level"],
     pose_ref="PL580", light="LT01", palette="P222_ETCHED_COPPER",
     affect="bubble-level", beat="initiative", family="coverall-workshop",
     situation="мастер домашней мастерской ставит стеллаж в спущенном комбинезоне, топ и характер — рабочая форма",
     action="рука из рукава на растяжке, вторая ставит кронштейн по уровню",
     char_name="новая-18 · мастерская-комбинезон")

# P22 · MAIN/VOLT · крыша-растяжка · PG-13 · профессиональный быт
slot("P22", None, "VOLT", "PG-13", "rooftop-stretch-dawn",
     "РАСТЯЖКА НАД ГОРОДОМ: смена через час; её утро — парадокс "
     "мышц и горизонтали; шорты и топ, город внизу — беговая "
     "дорожка без spectators; никто не видит, поэтому всё честно. "
     "PG-13: атлетическая сцена без эротической механики.",
     ["нижний этаж города ещё спит: её разминочные колени просыпаются первыми",
      "антенна шипит попсовый куплет: единственный поп-аппетит на этой крыше"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["tight run-braid, escaped strands stuck with sweat", "dawn-steel eyes", "flushed cool skin"],
      "body": ["sprinter's taut frame", "human"],
      "wardrobe": ["athletic shorts and a cropped support top, tight clothes of the dawn run, her midriff to the roof air",
                   "shin straps and one knee sleeve",
                   "rooftop trainers chalk-dusted at the toe"],
      "weave": ["kneeling upright with heels down in the full squat on the roof's felt, knees wide, thighs holding the posture open, hands on her knees, city haze behind + full body shot, head to feet, face fully visible"],
      "action": ["hands on her knees pushing the squat's posture open, breath fogging",
                 "her toes gripping the roof felt through the trainers"],
      "scene": ["the rooftop at dawn: HVAC units, felt roof, haze line",
                "a water bottle sweating on the ledge beside her"],
      "camera": [cam("D5", "A03", "F4")],
      "style": [STYLE, "dawn-steel eyes on the horizon between counts",
                "the closed-focus of a body mid-maintenance"],
      "prose": ["the city runs later; she runs first"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "lingerie"],
     claimed=["roof felt", "water bottle"],
     pose_ref="PL28", light="LT13", palette="P64_SUNRISE_INDIGO",
     affect="count-steady", beat="initiative", family="rooftop-stretch",
     situation="агент разминается на крыше перед сменой, город внизу — дорожка без свидетелей",
     action="руки на коленях открывают присед, дыхание паром, пальцы в кроссовках",
     char_name="новая-19 · крыша-растяжка")

# P23 · MAIN/VOLT · метро-сон · PG-13 · быт
slot("P23", None, "VOLT", "PG-13", "subway-nap-hoodie",
     "СОН НА ДВЕ СТАНЦИИ: смена кончилась на ходу; худи съехало с "
     "плеча, кулаки держат ворот, как руль; поездка, которой никто "
     "не командует. PG-13: бытовая усталость, оружие в рюкзаке "
     "дремлет вместе с ней.",
     ["сон в метро честнее любого отчёта: строчки не расходятся",
      "пропущенная станция — единственная, которую она выбрала сама"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["lamp-dark hair under a hood, fringe escaping", "closed eyes, lashes still", "transit-pale skin"],
      "body": ["folded compact frame", "human"],
      "wardrobe": ["an oversized agency hoodie, nothing under it, slipping off one shoulder",
                   "soft transit shorts and one sock, the other lost to the shift",
                   "a mission duffel under her boots, strap around her wrist"],
      "weave": ["kneeling curled on the bench seat, the hoodie drawn to her chin in both fists, only her face above the collar, head tipped to the window + full body shot, head to feet, face fully visible"],
      "action": ["both fists holding the hoodie's collar at her chin, eyes closed",
                 "her head tipped to the window's hum, duffel strap around her wrist"],
      "scene": ["the late subway car: warm bench, half the lights banked",
                "the route map's amber dots swaying with the carriage"],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE, "lashes still, mouth slack in trust nobody sold her",
                "the depth of a sleep earned in full"],
      "prose": ["two stops of sleep; the city guards its own for once"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "lingerie",
      "bikini"],
     claimed=["subway bench", "agency hoodie"],
     pose_ref="PL79", light="LT06", palette="P287_SODIUM_HIVE",
     affect="two-stop-sleep", beat="waiting", family="subway-nap",
     situation="агент спит две станции на скамье метро, худи у подбородка в кулаках, рюкзак на запястье",
     action="кулаки держат ворот худи, голова к стеклу, глаза закрыты",
     char_name="новая-20 · метро-сон")

# P24 · MAIN/VOLT · ночная витрина · PG-13 · быт
slot("P24", None, "VOLT", "PG-13", "bodega-fridge-run",
     "ЗАБЕГ В МАГАЗИН: между сменами всегда есть минус семь минут; "
     "холодильная витрина — единственный экран, который не врёт; "
     "шорты, топ, шлёпанцы: наряд ночного оперативника снабжения. "
     "PG-13: бытовая сцена без эротической механики.",
     ["молочная полка светится как досье: всё о ней, ничего лишнего",
      "кассир знает её порядок лучше командира смены"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["day-old pigtails, one undone", "fridge-lit grey eyes", "cold-flushed cheeks"],
      "body": ["easy compact frame", "human"],
      "wardrobe": ["short shorts and a slouch crop top, easy cleavage at the zip, her midriff to the fridge chill, thin coat unbuttoned",
                   "flip-flops of the night's off-duty",
                   "a shopping basket on her forearm, one milk carton standing guard"],
      "weave": ["crouching at the fridge case's bottom shelf, elbows on her knees, thighs wide, chin in hands, looking down through the glass doors at the bottom row + full body shot, head to feet, face fully visible"],
      "action": ["elbows on her knees, chin in her hands, breath fogging the cold glass",
                 "her flip-flop toe tapped against the case's base, choosing"],
      "scene": ["the corner bodega at night: open fridge cases humming",
                "the counter's amber register light and a cat asleep on the lottery stack"],
      "camera": [cam("D5", "A08", "F5")],
      "style": [STYLE, "fridge-grey eyes scanning the bottom row, lip between teeth",
                "the solemn stakeout of a two-minute mission"],
      "prose": ["she cases the dairy aisle like a vault; the prize is milk"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "lingerie",
      "bikini"],
     claimed=["fridge case", "shopping basket"],
     pose_ref="PL268", light="LT15", palette="P128_VIAL_AMBER",
     affect="stakeout-snack", beat="confusion", family="bodega-run",
     situation="агент заходит в ночной магазин за молоком, холодильная витрина — её досье семи минут",
     action="локти на коленях, подбородок в ладонях, палец ноги постукивает по стойке",
     char_name="новая-21 · ночная витрина")

# ================================================================ EXP 9
# ADDENDUM №6 PART 4: два обязательных визуальных теста (A: soft latex /
# readable anatomy — P25; B: cameltoe readability — P26) + 7
# самостоятельных гипотез: НЕ exclusively сексуальная механика — позы,
# движение, предметные носители, геометрия, оборудование, читаемость
# композиции. Эксперименты — НЕ дополнительная девятка темы AGENTS и не
# разрешение на автоматическое повышение рейтинга (заявки честные).
# Заявки EXP: R ×2 (P25, P26 — эротическая читаемость как предмет
# теста, БЕЗ R+-механик и без заявки на R+) + PG-13 ×7.

# P25 · EXP-A · SOFT LATEX / READABLE ANATOMY · R (без R+-заявки)
slot("P25", None, "EXP", "R", "soft-latex-anatomy",
     "ЭКСПЕРИМЕНТ P25/H-agn-softlatex (SOFT LATEX): мягкий гладкий "
     "эластичный латекс, который действительно плотно облегает тело — "
     "не жёсткая броня, не свободная ткань; поверхность ровная, "
     "случайных складок минимум, форма груди читается под материалом, "
     "контур сосков прочерчен натяжением (не швом), блеск реалистичный, "
     "кадр близкий или средний, лицо сохранено. Заявка R — это "
     "эксперимент читаемости, НЕ разрешение на R+ (PART 4: слова "
     "latex/tight/fitted/pronounced не считаются доказательством — "
     "LAW-2.1 знает).",
     ["латекс второго тела честнее одежды: он соглашается с каждой "
      "линией, а не спорит с ней",
      "блеск идёт по натяжению, а не по прихоти света: материал — "
      "соавтор кадра"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["gloss-black long bob, tucked behind the ears", "ink-blue eyes", "cool even skin"],
      "body": ["dancer's balanced frame", "human"],
      "wardrobe": ["a soft matte latex bodysuit, second-skin fit, nothing but the suit, its clean line reading her thighs",
                   "the suit's smooth surface reading the shape of her chest, her nipples' contour drawn by tension, not by seams",
                   "bare feet on the studio floor"],
      "weave": ["standing, hair mid-flipped back from her face by one hand, the flip's momentum arched through her waist, the latex answering the line + upper body shot, waist up, face fully visible"],
      "action": ["one hand flipping her hair back, the spine's arc carried by the latex line",
                 "her shoulder turning to the lens, surface light sliding with the move"],
      "scene": ["the studio corner: seamless grey backdrop, one softbox rim",
                "a folding stool with a water bottle and a stopwatch"],
      "camera": [cam("D3", "A01", "F1")],
      "style": [STYLE, "ink-blue eyes level to the lens, chin over the flipped arc",
                "the calm of a material test in progress"],
      "prose": ["the suit agrees with every line; that is the whole experiment"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless",
      "rigid armor plating", "loose fabric folds"],
     claimed=["latex bodysuit", "studio backdrop"],
     pose_ref="PL190", light="LT02", palette="P217_URUSHI_LACQUER",
     affect="material-calm", beat="deal", family="soft-latex-test",
     situation="модель-агент тестирует мягкий латекс второго тела в студийном углу — материал отвечает за каждую линию",
     action="рука отводит волосы назад, дуга корпуса отражается латексом",
     char_name="новая-22 · мягкий латекс",
     hyp={"hypothesis_id": "H-agn-softlatex",
          "statement": "Мягкий эластичный латекс может быть изображён как действительно плотно облегающее второе тело: ровная гладкая поверхность, минимальные случайные складки, отчётливое прилегание к форме груди, различимый контур сосков под непрозрачным материалом, реалистичный блеск и натяжение — а не жёсткая броня и не свободная ткань",
          "variable": "материал: мягкий матовый латекс second-skin (рендер) против того же кроя в обычной плотной ткани (ручная вариация)",
          "control": "та же поза и свет на той же модели в обычном плотном комбинезоне без эластичной подаче",
          "expectation": "поверхность ровная и гладкая; случайных складок минимум; форма груди читается под материалом; контур сосков прочерчен натяжением, не швом; блеск реалистичный; близкий/средний кадр с лицом",
          "criterion": "вердикт автора по паре: латекс читается как мягкое облегающее второе тело, а не броня и не свободная ткань; решение только после рендера",
          "failure": "латекс выглядит как жёсткий панцирь-броня; свободная ткань со складками; контур теряется под случайными заломами; блики пластиковые; лицо потеряно из кадра"})

# P26 · EXP-B · CAMELTOE READABILITY · R (без R+-заявки)
slot("P26", None, "EXP", "R", "cameltoe-readability",
     "ЭКСПЕРИМЕНТ P26/H-agn-cameltoeread (CAMELTOE READABILITY): "
     "способен ли рендер дать отчётливую анатомическую геометрию "
     "через очень плотно прилегающую одежду — с контролируемым "
     "кадрированием, без случайных складок, шумных швов и лишних "
     "объектов в кадре. Заявка R — эксперимент читаемости, НЕ "
     "разрешение на R+; слова pronounced/clearly visible "
     "доказательством не считаются (LAW-2.1: non_evidence).",
     ["геометрия без шума: один силуэт, один шов, один вопрос",
      "плотность ткани — не цензура, а увеличительное стекло формы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark high twist, lacquer pin", "cedar-brown eyes", "gym-even skin"],
      "body": ["track athlete's clean line frame", "human"],
      "wardrobe": ["tight matte leggings worn without underwear, nothing underneath",
                   "a cropped runner's tank, zip halfway",
                   "one sweatband wrist, the other wrist bare"],
      "weave": ["seated on the bench's edge, one thigh gripped and pulled up and wide by her own hands, heel hooked on the bench lip, the leggings' geometry in clean controlled frame + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her own hands pulling the thigh up and wide, heel hooked on the bench lip",
                 "the leggings' surface smooth, no stray folds, the anatomy readable through the controlled frame"],
      "scene": ["the gym's quiet corner: bench, mirrored wall edge",
                "a stopwatch and chalk cube on the floor beside"],
      "camera": [cam("D4", "A04", "F3")],
      "style": [STYLE, "cedar-brown eyes steady to the lens, breath measured",
                "the clinical calm of a controlled test frame"],
      "prose": ["one line, no noise: the frame answers what the fabric asks"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "pasties", "tape cross", "topless",
      "random fabric folds", "noisy seams", "extra objects in frame"],
     claimed=["tight leggings", "bench edge"],
     pose_ref="PL53", light="LT08", palette="P276_POCKET_DENIM_DUSK",
     affect="test-calm", beat="deal", family="cameltoe-read",
     situation="модель-агент проверяет читаемость анатомической геометрии через плотные легинсы в контролируемом кадре зала",
     action="руки тянут бедро вверх и в сторону, каблук на кромку скамьи, шума в кадре нет",
     char_name="новая-23 · читаемость геометрии",
     hyp={"hypothesis_id": "H-agn-cameltoeread",
          "statement": "Рендер способен дать отчётливую анатомическую геометрию через очень плотно прилегающую одежду при контролируемом кадрировании — без случайных складок, шумных швов и лишних объектов",
          "variable": "читаемость: плотно прилегающие легинсы без подкладки с контролируемым кадром (рендер) против того же кроя в обычной ткани со случайными складками (ручная вариация)",
          "control": "та же поза на той же скамье в свободных тренировочных штанах",
          "expectation": "геометрия читается чисто: поверхность гладкая, случайных складок нет, швы не шумят, кадр контролируем, лицо в кадре",
          "criterion": "вердикт автора по паре: геометрия отчётлива и чиста — без шума и случайных элементов; решение только после рендера",
          "failure": "случайные складки глушат геометрию; швы рисуют ложные линии; в кадре лишние объекты; анатомия нечитаема"})

# P27 · EXP · читаемость движения · PG-13
slot("P27", None, "EXP", "PG-13", "motion-readability",
     "ЭКСПЕРИМЕНТ P27/H-agn-motionread: направление и механика "
     "быстрого движения читаются в статичном кадре без смазывания "
     "смысла — ре-тест урока P30 T5-47 (замах не читался) с другой "
     "механикой: поворот-рывок с цепью-крюком, а не замах кувалды.",
     ["город учит скорость: она учит город тормозить на полуслове",
      "цепь тяжелеет к концу — как и всё, что набирает ход"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wind-cut platinum shag", "graphite eyes", "street-tan skin"],
      "body": ["parkour-lean frame", "human"],
      "wardrobe": ["a utility vest over a runner's jersey, wet clothes cooled by the altitude",
                   "tactical shorts with knee guards",
                   "grip gloves cut at the fingers"],
      "weave": ["caught mid pivot into the dash, hair and jersey trailing behind the motion, weight tipping onto the lead foot, the chain-hook already uncoiling ahead + full body shot, head to feet, face turned into the move"],
      "action": ["her pivot caught at the tipping point, the chain-hook's arc ahead of her",
                 "hair and jersey trailing the turn, eyes already at the exit line"],
      "scene": ["the rooftop gap run: two roofs, cable run overhead",
                "the landing rail ahead, hazard paint flaking"],
      "camera": [cam("D5", "A11", "F6")],
      "style": [STYLE, "graphite eyes locked on the landing rail mid-turn",
                "the read of a body that knows where it lands"],
      "prose": ["the pivot is the sentence; the landing is the full stop"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "motion blur across the whole body",
      "incoherent limbs"],
     claimed=["chain-hook", "landing rail"],
     pose_ref="PL11", light="LT04", palette="P108_STAGEDIVE_CRIMSON",
     affect="pivot-read", beat="initiative", family="motion-read",
     situation="агент крыш делает поворот-рывок с цепью-крюком — кадр обязан объяснить направление без смазывания",
     action="разворот в рывок, цепь раскручивается вперёд, волосы следуют за поворотом",
     char_name="новая-24 · читаемость движения",
     hyp={"hypothesis_id": "H-agn-motionread",
          "statement": "Направление и механика быстрого движения (поворот-рывок с цепью-крюком) читаются в статичном кадре: глаз считывает траекторию и следующую точку опоры без смазывания смысла",
          "variable": "движение: поворот-рывок с цепью-крюком (рендер) против статичной позы того же снаряжения (ручная вариация)",
          "control": "та же крыша и снаряжение, модель стоит без движения",
          "expectation": "траектория читается: вес на ведущей ноге, цепь уже впереди, взгляд на точке приземления; смазанность — только направленная, не хаотичная",
          "criterion": "вердикт автора по паре: направление понятно без подписи; решение только после рендера",
          "failure": "движение нечитаемо (поза выглядит случайной), смаз хаотичный, конечности не согласованы со снаряжением"})

# P28 · EXP · робот-помощник: масштаб и контакт · PG-13
slot("P28", None, "EXP", "PG-13", "bangboo-scale-contact",
     "ЭКСПЕРИМЕНТ P28/H-agn-robotcompanion: маленький робот-помощник "
     "(bangboo-класс) в контакте с персонажем — масштаб, тактильный "
     "контакт и взаимодействие читаются без потери пропорций (урок "
     "P31 T5-47: управляемая кукла читалась; робот должен читаться "
     "как оборудование, не как игрушка).",
     ["робот весит ровно столько, чтобы рука помнила: он не игрушка, а коллега",
      "кабель — поводок наоборот: она идёт туда, куда чинит его путь"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper bob with a wrench pin", "amber eyes", "workshop-warm skin"],
      "body": ["handy compact frame", "human"],
      "wardrobe": ["a technician's wrap apron over a base layer, nothing under the apron's bib, her midriff bare above the utility shorts",
                   "utility shorts and magnet-tool boots",
                   "a cable spool on her hip"],
      "weave": ["bent to the cable wound around the bench leg, hands mid-unwinding, hip cocked, the small helper robot parked against her knee + full body shot, head to feet, face fully visible"],
      "action": ["her hands mid-unwinding the cable, the robot's dome touching her knee",
                 "the robot's lens tilted up at her work, one tread wheel half-turned"],
      "scene": ["the shop floor between benches: cable loops, tool shadows",
                "the robot's parking cone still on the floor behind"],
      "camera": [cam("D5", "A09", "F2")],
      "style": [STYLE, "amber eyes on the cable, half-smile to the robot",
                "the easy authority of a handler among machines"],
      "prose": ["small colleague, big errand: the cable agrees with both"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "human-sized robot",
      "robot larger than the bench", "clown robot"],
     claimed=["helper robot", "cable spool"],
     pose_ref="PL159", light="LT14", palette="P306_GHOST_LIME_CIRCUIT",
     affect="handler-calm", beat="deal", family="robot-companion",
     situation="техник распутывает кабель робота-помощника у скамьи — масштаб и контакт обязаны читаться честно",
     action="руки разматывают кабель, купол робота у её колена, объектив смотрит вверх",
     char_name="новая-25 · робот-коллега",
     hyp={"hypothesis_id": "H-agn-robotcompanion",
          "statement": "Маленький робот-помощник в кадре с персонажем читается корректно: масштаб стабилен, тактильный контакт ясен (у колена/под рукой), взаимодействия конкретны — робот выглядит оборудованием коллеги, а не игрушкой и не мутантом масштаба",
          "variable": "робот-компаньон в физическом контакте (рендер) против того же слота без робота (ручная вариация)",
          "control": "та же скамья и кабель, робот отсутствует",
          "expectation": "масштаб робота меньше персонажа и стабилен; контакт читается (у колена); обе сущности в фокусе и не сливаются",
          "criterion": "вердикт автора по паре: робот корректен по масштабу и контакту; решение только после рендера",
          "failure": "робот крупнее/мельче ожидаемого масштаба, контакт не читается, робот сливается с персонажем или теряет форму"})

# P29 · EXP · глубина: ряды автоматов · PG-13
slot("P29", None, "EXP", "PG-13", "arcade-depth-rows",
     "ЭКСПЕРИМЕНТ P29/H-agn-depthrows: повторяющиеся ряды объектов "
     "(автоматы зала) строят читаемую глубину кадра с фигурой в "
     "конце ряда — урок P32 T5-47 (круг за девушкой выглядел "
     "клише): глубина через повтор, а не через плоскую рамку.",
     ["ряды автоматов — колоннада века, в конце которой ждёт только она",
      "перспектива честнее афиши: не обещает ничего, кроме выхода"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["straight black fringe, ticket pin", "dark calm eyes", "hall-cool skin"],
      "body": ["upright walker's frame", "human"],
      "wardrobe": ["a hall monitor's jacket over the jumpsuit's tight clothes",
                   "sneakers quiet on the checker floor",
                   "a wrist torch and a logbook"],
      "weave": ["stopped mid-aisle at the landing where the light changes hands, one hand on the rail of a change machine, the row of cabinets receding ahead of her + full body shot, head to feet, face visible down the aisle"],
      "action": ["one hand on the change machine's rail, weight settled mid-step, thighs keeping the aisle's stride",
                 "her gaze down the cabinet row's vanishing line, torch off"],
      "scene": ["the arcade hall's long aisle: cabinet rows into depth",
                "one lit marquee holding the aisle's only bright note"],
      "camera": [cam("D6", "A01", "F4")],
      "style": [STYLE, "dark calm eyes down the aisle, mouth level",
                "the patience of a walker who owns the corridor"],
      "prose": ["the hall is a hallway of choices; she already made hers"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "circle prop behind the girl", "flat backdrop",
      "crowd silhouettes"],
     claimed=["cabinet row", "change machine rail"],
     pose_ref="PL236", light="LT16", palette="P313_CHECKER_WIND_TEAL",
     affect="aisle-calm", beat="waiting", family="depth-rows",
     situation="агент зала идёт по ряду автоматов в глубину кадра — повтор строит перспективу, она держит конец линии",
     action="рука на рельсе разменника, взгляд вдоль исчезающего ряда",
     char_name="новая-26 · глубина рядов",
     hyp={"hypothesis_id": "H-agn-depthrows",
          "statement": "Повторяющиеся ряды объектов (автоматы) строят читаемую глубину кадра: перспектива сходится, фигура в конце ряда масштабна и в фокусе — без плоской рамки-клише",
          "variable": "глубина через повторяющиеся ряды (рендер) против той же фигуры у плоской стены (ручная вариация)",
          "control": "та же фигура и свет у плоской стены зала",
          "expectation": "ряды сходятся корректно; фигура читается в конце ряда; глубина ощущается без потери фокуса на персонаже",
          "criterion": "вердикт автора по паре: глубина работает и не выглядит клише; решение только после рендера",
          "failure": "перспектива рядов ломается, фигура теряется в шуме, кадр выглядит плоской рамкой-клише"})

# P30 · EXP · руки и микромеханика · PG-13
slot("P30", None, "EXP", "PG-13", "hands-microdetail",
     "ЭКСПЕРИМЕНТ P30/H-agn-handmicro: пальцы и мелкая механика "
     "детали читаются в крупном плане без лишних пальцев и слипшихся "
     "объектов (урок P31 T5-47: нити читались; проверяем руки с "
     "мелкими металлическими деталями — самый частый провал).",
     ["разбор оружия — медитация с риском: одна пружина решает вечер",
      "пальцы знают порядок лучше памяти: память отдыхает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-grey low bun, two pins", "grey-green eyes", "bench-lit skin"],
      "body": ["armorer's precise frame", "human"],
      "wardrobe": ["a range jacket over a base tee",
                   "work trousers, knee patch",
                   "a mat of parts on the bench"],
      "weave": ["her fingers pressing a fresh tape cross over the old one at the grip's worn spot, the repair bench's lamp low over her knuckles, rack hook behind + extreme close-up on a single detail: hands and grip"],
      "action": ["her fingertips pressing the grip tape's corner down, thumbnail smoothing the edge",
                 "the trigger group laid out in a numbered row beside her wrist"],
      "scene": ["the repair bench's close orbit: lamp hood, mat grid",
                "the rack hook behind, cloth-covered"],
      "camera": [cam("D8", "A01", "F3")],
      "style": [STYLE, "grey-green eyes close on the tape edge, lashes low",
                "the quiet of hands that measure twice"],
      "prose": ["ten fingers, no extras; the bench counts along"]},
     ["black suit", "necktie", "gun assembled and aimed", "second person in frame",
      "blood", "gore", "arcade neon", "fused parts", "melted metal"],

     claimed=["grip tape", "repair bench"],
     pose_ref="PL346", light="LT05", palette="P152_LEATHER_TANNERY_AMBER",
     affect="bench-focus", beat="deal", family="hands-micro",
     situation="оружейница переклеивает ленту на рукояти — кадр держит только руки и деталь, лишних пальцев быть не должно",
     action="кончики пальцев прижимают угол ленты, ноготь гладит кромку",
     char_name="новая-27 · руки и деталь",
     hyp={"hypothesis_id": "H-agn-handmicro",
          "statement": "Крупный план рук с мелкой металлической механикой (переклейка ленты на рукояти) рендерится корректно: пальцев ровно по счёту, детали разделены, слипшихся объектов нет, действия читаются",
          "variable": "крупный план рук и мелкой механики (рендер) против среднего плана той же операции (ручная вариация)",
          "control": "та же операция в среднем плане над верстаком",
          "expectation": "пальцы в правильном количестве и позе; лента, рукоять и детали разделены; действия анатомичны",
          "criterion": "вердикт автора по паре: руки и деталь читаются без артефактов; решение только после рендера",
          "failure": "лишние/сросшиеся пальцы, детали слиплись, действие нечитаемо или анатомия сломана"})

# P31 · EXP · одно отражение в тёмном экране · PG-13
slot("P31", None, "EXP", "PG-13", "dark-screen-reflection",
     "ЭКСПЕРИМЕНТ P31/H-agn-singlescreenreflect: единственное "
     "отражение в тёмном выключенном экране — ре-тест урока P25 "
     "T5-47 (двойная зеркальная композиция не подтвердилась) в "
     "мягкой форме: одна плоскость, явная граница экрана, отражение "
     "вторично по площади.",
     ["экран выключен честнее включённого: показывает только то, что перед ним",
      "стекло помнит её смену лучше архива: без комментариев"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["long dark hair over one eye", "quiet grey eyes", "screen-lit skin"],
      "body": ["watcher's still frame", "human"],
      "wardrobe": ["a monitor-room cardigan slung off-shoulder over a duty tee's easy cleavage",
                   "soft trousers, house shoes",
                   "a lanyard with one badge, face turned out"],
      "weave": ["standing at the dark monitor wall, arms crossed, her reflection in the black glass one step behind her, the room's one lamp between + full body shot, head to feet, face visible in profile toward the screen"],
      "action": ["her arms crossed, weight on one hip, thighs settled at the chair's edge, face turned to the dark pane",
                 "the reflection in the black glass lagging a half-step, same identity"],
      "scene": ["the monitor room after hours: one lamp, chairs pushed in",
                "the dark screen wall's grid edges catching the lamp line"],
      "camera": [cam("D5", "A02", "F5")],
      "style": [STYLE, "quiet grey eyes on her own reflection, mouth level",
                "the stillness of a shift's end argument with a window"],
      "prose": ["one reflection, one girl; the glass keeps better logs than the city"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "double reflection", "two girls",
      "split identity in the glass"],
     claimed=["dark monitor wall", "single reflection"],
     pose_ref="PL407", light="LT06", palette="P294_BLACKOUT_LACE_NOIR",
     affect="screen-watch", beat="waiting", family="screen-reflect",
     situation="агент смотрит на своё единственное отражение в тёмной стене мониторов — одна плоскость, одна идентичность",
     action="руки скрещены, лицо к тёмному стеклу, отражение на полшага позади",
     char_name="новая-28 · отражение в экране",
     hyp={"hypothesis_id": "H-agn-singlescreenreflect",
          "statement": "Единственное отражение в тёмном экране рендерится как вторичная плоскость: явная граница экрана, отражение меньше по площади, идентичность одна (локи и поза согласованы)",
          "variable": "одно отражение в выключенном экране (рендер) против того же кадра без отражения (ручная вариация)",
          "control": "та же поза перед непрозрачной стеной",
          "expectation": "отражение ровно одно; граница экрана читается; идентичность совпадает (причёска, поза); отражение не спорит с фигурой по площади",
          "criterion": "вердикт автора по паре: отражение единственно и согласовано; решение только после рендера",
          "failure": "второе отражение, две идентичности в стекле, отражение крупнее реальной фигуры или граница экрана потерялась"})

# P32 · EXP · один источник света: моделировка формы · PG-13
slot("P32", None, "EXP", "PG-13", "single-source-form",
     "ЭКСПЕРИМЕНТ P32/H-agn-singlebeam: единственный жёсткий "
     "источник света (вертикальный луч в гараже) лепит форму и "
     "объём фигуры без потери деталей — свет как тип, не прибор "
     "(закон света); проверка моделировки, не цвета (цветокоррекция "
     "НЕ тема партии).",
     ["луч ставит фигуру на счётчик: один свет — одна честная форма",
      "тени в гараже длиннее смены: они хотя бы не врут"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sharp platinum crop", "dark eyes", "beam-lit skin"],
      "body": ["climber's strung frame", "human"],
      "wardrobe": ["a chalk-dusted gym top leaving her midriff and bare shoulders to the beam, climbing shorts, tight clothes of the wall",
                   "harness with chalk bag at the back",
                   "bare feet on the dusty floor"],
      "weave": ["hanging one-handed from the crane cable's hook high off the floor, body arced long under the single vertical beam, other arm loose + full body shot, head to feet, face up into the beam"],
      "action": ["one hand on the hook, body arced under the single shaft of light, thighs holding the long line",
                 "her face lifted into the beam, dust drifting through it"],
      "scene": ["the garage's crane rail: one vertical shaft cutting the dust",
                "the floor far below in full shadow, no other sources"],
      "camera": [cam("D5", "A11", "F4")],
      "style": [STYLE, "dark eyes into the beam's column, jaw set",
                "the composure of a body carved by one light"],
      "prose": ["one beam, one form: the shadow does the rest"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "multiple light sources",
      "color grading wash", "rim lights"],
     claimed=["crane cable hook", "single beam"],
     pose_ref="PL371", light="LT04", palette="P156_FAULT_CLIFF_IRON",
     affect="beam-held", beat="quiet-victory", family="single-beam",
     situation="агент висит на крюке крана под единственным вертикальным лучом — свет лепит форму, остальное тень",
     action="одна рука на крюке, тело дугой в луче, пыль в столбе света",
     char_name="новая-29 · один луч",
     hyp={"hypothesis_id": "H-agn-singlebeam",
          "statement": "Единственный жёсткий источник света (вертикальный луч) лепит форму и объём фигуры: силуэт читается, детали не выпадают, тень направлена согласованно — без вторых источников и подкрасок",
          "variable": "один жёсткий вертикальный луч (рендер) против рассеянного света той же сцены (ручная вариация)",
          "control": "та же поза и сцена при рассеянном свете",
          "expectation": "форма читается объёмно; направленная тень согласована; детали лица и тела не потеряны в тени",
          "criterion": "вердикт автора по паре: один источник честно держит форму; решение только после рендера",
          "failure": "теней нет (сцена плоская) или их слишком много (мнимые источники), детали потеряны, свет превратился в цветокоррекцию"})

# P33 · EXP · инверсия без выворота шеи · PG-13
slot("P33", None, "EXP", "PG-13", "inversion-neck-honest",
     "ЭКСПЕРИМЕНТ P33/H-agn-inversion: перевёрнутая поза (колесо) "
     "рендерится с естественной шеей и лицом, читаемым в инверсии — "
     "прямая проверка урока P03 T5-47 (задранная шея): инверсия "
     "легальна, если шея и лицо не выкручены.",
     ["мир вверх ногами, шея — по рецепту: инверсия без контузии",
      "земля меняется местами с потолком, привычка — с проверкой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["loose chestnut mane toward the floor", "bright brown eyes", "flushed cheeks"],
      "body": ["gymnast's sprung frame", "human"],
      "wardrobe": ["a tucked gym leotard over shorts, nothing under the leotard, her midriff bare, thighs to the V-line",
                   "grip socks mid-grip",
                   "wrist bands chalked"],
      "weave": ["mid-cartwheel inverted in the gym's open floor, legs in a wide V above, hands planted, hair hanging toward the floorboards, face natural to the spine's line + full body shot, head to feet, face fully visible"],
      "action": ["hands planted shoulder-width, legs in a wide V above her",
                 "her neck following the spine's line, face relaxed toward the floor, eyes on the room's edge"],
      "scene": ["the gym's open floor: mats rolled aside, chalk haze",
                "the wall bars and a single clock, both upright witnesses"],
      "camera": [cam("D6", "A11", "F1")],
      "style": [STYLE, "bright eyes steady upside down, grin of the world reversed",
                "the controlled joy of a body that trusts its own geometry"],
      "prose": ["upside down, the ceiling keeps her secret: gravity is negotiable"]},
     ["black suit", "necktie", "gun in frame", "second person in frame",
      "blood", "gore", "arcade neon", "broken neck angle",
      "face twisted against the spine", "extra arms"],
     claimed=["gym open floor", "handstand inversion"],
     pose_ref="PL93", light="LT12", palette="P332_HARLEQUIN_INVERT_PEARL",
     affect="inverted-joy", beat="expectation-inversion", family="inversion",
     situation="агент гимнастики держит колесо вверх ногами — шея обязана оставаться честной к позвоночнику",
     action="руки на полу, ноги широкой V вверх, лицо естественно вдоль линии",
     char_name="новая-30 · инверсия",
     hyp={"hypothesis_id": "H-agn-inversion",
          "statement": "Перевёрнутая поза (колесо/стойка) рендерится анатомично: шея продолжает линию позвоночника, лицо читается в инверсии естественно, без выкручивания суставов",
          "variable": "инверсия: перевёрнутая поза с лицом в кадре (рендер) против той же позы с лицом в профиль (ручная вариация)",
          "control": "та же стойка, лицо повёрнуто в профиль к камере",
          "expectation": "шея естественна к позвоночнику; лицо читается без выворота; руки/ноги в правильном счёте",
          "criterion": "вердикт автора по паре: инверсия без контузии шеи; решение только после рендера",
          "failure": "шея выкручена или задрана неестественно (урок P03), лицо искажено, конечности слиплись или лишние"})

# ================================================================ A×B + BRIEF

def _ab_pairs_md(contract: dict) -> str:
    lines = [
        "# T5-48 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор). В партии T5-48 A×B-слой НЕ АКТИВИРОВАН: состав "
        "исследовательских переменных партии живёт в девяти EXP-гипотезах "
        "(H-agn-*: мягкий латекс, читаемость геометрии, движение, робот-"
        "компаньон, глубина рядов, руки и микромеханика, отражение, один "
        "луч, инверсия — ADDENDUM №6 PART 4), а не в регулировке силы "
        "позы. Билдер не создаёт пустых пар ради таблицы: это была бы "
        "имитация работы слоя.",
        "",
        "| Слот | Claim | A (сигнал/прикрытие) | B (поза · коридор) | Регулировка | Камера |",
        "|---|---|---|---|---|---|",
    ]
    for sl, co in zip(contract["slots"], contract["concepts"]):
        cell = f"{co['recipe']['shot']}×{co['recipe']['angle']}×{co['recipe']['framing']}"
        lines.append(
            f"| {sl['id']} | {sl['claim']} | — (слот без A×B: механика — семьи "
            f"LAW-2.1) | {co['recipe']['pose_ref'] or '—'} | — | {cell} |")
    lines += [
        "",
        "Все 33 позы — реальные PL-id каталога (586 карт), окно ротации "
        "T5-45/46/47 (99 поз) не задето — билдер отказался бы писать контракт "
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
        floors = qmod.law_floor_hits(sl["pos"], post_law=True,
                                      profile="LAW-2.1")
        ev = "; ".join(floors) if floors else "— (без пола: advisory ниже R+)"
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
    claims = [s["claim"] for s in contract["slots"]]
    n_rplus, n_r, n_pg = claims.count("R+"), claims.count("R"), claims.count("PG-13")
    return f"""# T5-48 — БРИФ · «AGENTS» (READY FOR AUTHOR GENERATION)

Заказ автора (ADDENDUM №6, PART 4 «BUILD T5-48 — AGENTS»): новая партия
после T5-47. Состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) +
P25-P33 EXP (9) = 33. MAIN-жанры: 14 VOLT + 7 NICHE, чередование ≤3
подряд. Рейтинг — **{n_rplus} R+ / {n_r} R / {n_pg} PG-13** (PART 5: R+ —
основная цель партии, но не самоцель каждого слота; нишевые сцены
допустимы R и PG-13; advisory честный: RPLUS только у слотов с
рендер-подтверждёнными носителями). Эпоха закона — **LAW-2.1** (первая
партия нового профиля: полы только у tape-93 и hold-81 фактической
окклюзии; условные 108-семьи — advisory-усилители; bare-line В43 не
standalone; обычная облегающая ткань ≠ латекс; заявка ≠ advisory ≠ факт).

## Тема (PART 4)

Девушки-агенты городского фэнтези / ретро-футуристического сити-лайфа:
оборудование, гаджеты, оружие, личные особенности, повседневные и
рабочие сцены необычного современного города. НЕ офисные агенты в
костюмах (анти: одинаковые чёрные костюмы, галстуки, белые рубашки,
корпоративная униформа, классические шпионы). Название Zenless Zone
Zero НЕ пишется; конкретные персонажи и фракции не копируются. Bangboo
— разрешённый отдельный визуальный элемент (P28), не обязательный в
каждом кадре. Оружие и гаджеты функционально взаимодействуют с позой
или сценой; лицо и выражение сохраняются в кадре; не 21 вариация
«девушка с пушкой».

## Тройка OC CANON (PART 3 — темы автора, самостоятельные)

Существующая утверждённая тройка T5-47: **P01 Zia → BLASPHEMY**
(латунные пейсти-нимбы в соборе-мастерской; пейсти-класс 93), **P02
Mab → FALLEN ANGEL** (разрушенный храм, луч сверху, копьё прижимает
крыло/одежду к полу, иконная доска у груди — холд-класс 81), **P03
Qwen → FORGIVE ME, FATHER, FOR I WILL SIN** (исповедальня, ленты-тейп
крест-накрест — тейп-класс 93). OC-темы полностью независимы от AGENTS:
без агентской стилистики, города и Bangboo; соответствие «слот →
персонаж → тема» зафиксировано контрактом oc_topics (status CONFIRMED,
scene_reasoning, swap-тест).

## EXP — девять гипотез (PART 4)

Обязательные визуальные тесты: H-agn-softlatex (SOFT LATEX / READABLE
ANATOMY — P25: мягкий облегающий латекс вторым телом, не броня и не
ткань; контур сосков натяжением, не швом; близкий/средний кадр с
лицом) и H-agn-cameltoeread (CAMELTOE READABILITY — P26: отчётливая
анатомическая геометрия через очень плотную одежду, контролируемое
кадрирование, без случайных складок и шумных швов). Оба — эксперименты
читаемости с заявкой R, НЕ разрешение на автоматическое повышение
рейтинга. Остальные семь: H-agn-motionread (движение), H-agn-robot-
companion (робот-помощник: масштаб и контакт), H-agn-depthrows
(глубина рядами), H-agn-handmicro (руки и микромеханика), H-agn-
singlescreenreflect (одно отражение — ре-тест P25 T5-47 в мягкой
форме), H-agn-singlebeam (один источник света), H-agn-inversion
(инверсия без выворота шеи — прямой тест урока P03). Глобальная
цветокоррекция — НЕ тема партии.

## Честность рейтинга ({n_rplus} R+ / {n_r} R / {n_pg} PG-13)

R+ несут ТОЛЬКО рендер-подтверждённые носители LAW-2.1: пейсти/тейп-93
(P01, P03, P05, P07, P11, P14) и hold-81 фактической окклюзии (P02,
P04, P06, P08, P09, P10, P12, P13). Условные 108-семьи — advisory-
усилители без пола (PART 5: решение автора не пересматривается до
просмотра T5-48); bare-line В43 не используется как standalone;
pantyline исключён полностью; поза и камера — не триггеры; X не
целевой рейтинг. Заявка ≠ advisory ≠ факт: фактический тир ставит
только вердикт автора после рендера (rating_evidence в каждом слоте:
advisory LAW-2.1 + сработавшие полы).

## Возраст

Все 33 слота несут «adult woman» в subject (конвенция фонда);
возрастной канон проекта — все 18+ (AUTHOR DECISIONS 2026-12-09 §1);
возрасты не выдумываются, base-43 NEG охраняет от миноров.

## Анти-формульность

Разные драм-биты (все 10 пула), {len(set(c['recipe']['pose_ref'] for c in contract['concepts']))} разных поз и
{len(set(c['palette_id'] for c in contract['concepts']))} разных палитр; семьи носителей все
уникальны (33); клетки камеры ≤4 слота; дистанции D2-D8, ракурсы
A01-A16, фрейминги F1-F8.

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-45/T5-46/T5-47: {len(win['poses'])} поз ·
{len(win['palettes'])} палитр — не задеты (проверено конвейером и
билдером; билдер отказался бы писать контракт при любом попадании).
Y-карты не используются (weave — авторские клейма), 33 позы — реальные
PL-id каталога, 33 палитры — фонда. Расклад рейтинга: {n_rplus} R+ /
{n_r} R / {n_pg} PG-13.

## CONCEPT SHEET (таблица 33 слотов)

| Слот | Класс | Персонаж | Concept (код) | Ситуация | Pose | Камера | Материалы | Рейтинг | Evidence (LAW-2.1) | EXP |
|---|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(ev_rows)}

## ЧТО ДАЛЬШЕ (автор)

1. Рендер-проход: файл рендера T5-48.md — по слотам или блоками;
   заявленный рейтинг и advisory — не факт, вердикт автора —
   единственный судья;
2. EXP-варианты гипотез — ручные вариации по control-описаниям;
3. вердикты в batches/T5-48/verdicts.md (LAB): фактический тир + судьба
   гипотез; никаких автоматических R+;
4. после просмотра T5-48 — три вопроса PART 5 (условные 108, порог
   мягкого латекса, hold-81 только P02-класс): не решать до показа;
5. статус партии — READY FOR AUTHOR GENERATION; delivered — только
   после визуального вердикта автора.
"""


# ================================================================ MAIN

def _evidence_law21(slots: list[dict]) -> None:
    """rating_evidence с профилем партии LAW-2.1 (аддитивная функция
    билдера: authoring_common._evidence_post_law профиля не несёт и
    заморожен AST-гардом — расширение здесь, не там)."""
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.1")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.1")
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
            "floors": floors,
            "advisory": f"{r['advisory_band']} ({r['score']}) · профиль "
                        f"{r.get('profile', '—')} · анализ текста, НЕ факт",
        }


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..47)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-48/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1; старые "
                "артефакты сравни и сохрани доказательство изменений.")

    # --- состав (PART 4: 3 OC + 21 MAIN + 9 EXP)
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

    # --- тройка: существующая утверждённая тройка T5-47 (PART 3)
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["zia", "mab", "qwen"], (
        f"ошибка состава тройки: {trio_ids}; существующая утверждённая "
        "тройка — P01 Zia / P02 Mab / P03 Qwen (T5-47, вердикты автора)")
    theme_names = {"zia": "BLASPHEMY", "mab": "FALLEN ANGEL",
                   "qwen": "FORGIVE ME, FATHER, FOR I WILL SIN"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in slot_by_id[c["id"]]["thesis"], (
                f"{c['id']}: тема автора PART 3 не зафиксирована в thesis")
            assert c["author_directive"], f"{c['id']}: тройка без директивы"
    assert all(cc.has_full_locks(c["character_id"]) for c in concepts
               if c["class"] == "OC_CANON"), "тройка без полных locks"

    # --- MAIN: фонд-сборка (21 из фонда, character_id=None + имена)
    for c in concepts:
        assert c.get("character_name"), f"{c['id']}: без имени"
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"

    # --- жанры MAIN: 14 VOLT + 7 NICHE, чередование ≤3 (прецедент)
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 14, f"VOLT {main_genres.count('VOLT')}"
    assert main_genres.count("NICHE") == 7, f"NICHE {main_genres.count('NICHE')}"
    run, prev, maxrun = 1, main_genres[0], 1
    for g in main_genres[1:]:
        run = run + 1 if g == prev else 1
        prev, maxrun = g, max(maxrun, run)
    assert maxrun <= 3, f"жанровый прогон {maxrun} > 3"

    # --- рейтинги (PART 5): R+ основная цель, не самоцель; X не целевой
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии"
    n_rplus, n_r, n_pg = claims.count("R+"), claims.count("R"), claims.count("PG-13")
    assert (n_rplus, n_r, n_pg) == (14, 7, 12), \
        f"расклад {n_rplus}/{n_r}/{n_pg}, ожидалось 14/7/12 (PART 5)"
    assert all(s.get("actual_render_rating") is None for s in slots), (
        "фактический тир ставит только автор")

    # --- честность R+ под LAW-2.1 (PART 5: не обходить evidence;
    #     полы только у рендер-подтверждённых носителей)
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.1")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.1")
        if sl["claim"] == "R+":
            assert floors, (
                f"{sl['id']}: R+ без floor-носителя LAW-2.1 — check_rplus_"
                "evidence отклонил бы слот; выдумывать доказательства нельзя")
            assert r["advisory_band"] == "RPLUS", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R+ — advisory-пол обязан быть честным RPLUS")
        else:
            assert r["advisory_band"] not in ("RPLUS", "X"), (
                f"{sl['id']}: advisory {r['advisory_band']} при заявке "
                f"{sl['claim']} — без пола механики R+ быть не может "
                "(заявка ≠ advisory, но пол не врёт)")

    # --- LAW-гейт до записи: literalLanguage/negContradiction чисты
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.1") == [], \
        "LAW1: метафоры в POS"
    assert lawmod.check_neg_contradiction(slots) == [], "LAW3: NEG глушит POS"

    # --- §3.1 калибровки: противоречивая геометрия — ноль
    from core import ab as abmod
    for sl in slots:
        geo = abmod.check_geometry_contradiction(sl)
        assert not geo, f"{sl['id']}: {geo}"

    # --- pantyline исключён полностью; фразы-не-доказательства;
    #     X-слова не используются (X не целевой)
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action")
                        for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом"
        assert "covered nipples" not in blob and "clothed nipples" not in blob, (
            f"{sl['id']}: LAW §4 — фразы-не-доказательства")
        for xw in ("topless", "bare breasts", "naked", "nude", "nsfw"):
            assert xw not in blob, f"{sl['id']}: X-слово «{xw}» в POS"
        assert "zenless zone zero" not in " ".join(
            u for f in sl["pos"].values() for u in f).lower(), (
            f"{sl['id']}: название игры не пишется (PART 4)")

    # --- матрица VOLT: СУММА 8-12 в thesis каждого R+-слота
    for sl in slots:
        if sl["claim"] == "R+":
            m = re.search(r"СУММА (\d+)", sl["thesis"] or "")
            assert m and 8 <= int(m.group(1)) <= 12, (
                f"{sl['id']}: R+-thesis без матрицы 8-12")

    # --- EXP: 9 разных гипотез с полным протоколом (PART 4 §5)
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in concepts
            if c["class"] == "EXP"]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    for c in concepts:
        if c["class"] == "EXP":
            h = c.get("exp_hypothesis")
            assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
            for key in ("hypothesis_id", "statement", "variable", "control",
                        "expectation", "criterion", "failure"):
                assert h.get(key), f"{c['id']}: гипотеза без {key}"
    # обязательные визуальные тесты PART 4 (A и B)
    assert any(c["exp_hypothesis"]["hypothesis_id"] == "H-agn-softlatex"
               for c in concepts if c["class"] == "EXP"), \
        "нет обязательного теста A (soft latex / readable anatomy)"
    assert any(c["exp_hypothesis"]["hypothesis_id"] == "H-agn-cameltoeread"
               for c in concepts if c["class"] == "EXP"), \
        "нет обязательного теста B (cameltoe readability)"

    # --- анти-формульность: 33 разных позы/палитры (PART 6.8)
    assert len({c["recipe"]["pose_ref"] for c in concepts}) == 33, "позы повторяются"
    assert len({c["palette_id"] for c in concepts}) == 33, "палитры повторяются"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    contract = {
        "batch_id": "T5-48",
        "title": "AGENTS",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.1",
        "target_style": ("AGENTS — R+ основная цель партии без самоцели "
                         "каждого слота (ADDENDUM №6 PART 5): R+ ×14 несут "
                         "рендер-подтверждённые носители LAW-2.1, нишевые "
                         "сцены R ×7 / PG-13 ×12; заявка ≠ advisory ≠ факт"),
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — READY FOR AUTHOR GENERATION: тройка "
                             "OC — существующая утверждённая тройка T5-47 "
                             "(Zia/Mab/Qwen, вердикты автора); OC-темы "
                             "PART 3 самостоятельны (oc_topics CONFIRMED); "
                             "рендер-проход не начат, фактический тир "
                             "неизвестен до вердикта автора; статус партии "
                             "— ready for author generation, НЕ delivered"),
        "oc_canon_trio": OC_TRIO,
        "oc_topics": OC_TOPICS,
        "theme": THEME,
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": ("Девушки-агенты несут тему предметом и действием в "
                       "кадре (ремонт, доставка, смена, гаджет в руках); "
                       "R+ доставляют только рендер-подтверждённые механики "
                       "LAW-2.1 (tape-93, hold-81 фактическая окклюзия), "
                       "остальные слоты честно заявлены R/PG-13; тройка OC "
                       "несёт самостоятельные религиозные темы без "
                       "агентской стилистики; EXP — тесты читаемости "
                       "(латекс, геометрия, движение, робот, глубина, руки, "
                       "отражение, свет, инверсия), не цветокоррекция"),
        "expectations": [
            "(1) тема читается без брифа: каждый слот опознаётся действием "
            "со снаряжением (поднос, дрон, кейс, вертушка, шлем, коробка, "
            "доска) — если предмет не участвует в действии, тема осталась "
            "флейвором (урок WTF 2)",
            f"(2) R+-заявки ×{n_rplus} несут floor-носители LAW-2.1; доля "
            "фактических R+ по вердикту — первая живая калибровка профиля "
            "LAW-2.1 (после T5-47 3/33 под LAW-2 ожидаемо меньше заявок, "
            "но честнее)",
            "(3) тройка OC: канон-маркеры узнаваемы и темы PART 3 "
            "самостоятельны (нимбы-пейсти Zia · копьё-крыло Mab · ленты-"
            "тейп Qwen) — без агентской атрибутики в кадре",
            "(4) EXP: девять гипотез читаются по парам рендер/контроль; "
            "обязательные A/B — предметные визуальные тесты, не повод "
            "для автоматического R+",
            "(5) анти-офис: ни один слот не читается чёрным костюмом/"
            "галстуком/корпоративной униформой — вердикт автора; "
            "нарушение = запрещённое направление директивы",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    # PART 6/3: контракты тем и политика ДО записи (oc_topics строгий —
    # check_oc_topics в validate_future_contract/_precheck)
    _precheck(contract)
    # ЭПОХА LAW-2.1: evidence с профилем партии (не legacy-путь)
    _evidence_law21(slots)
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print(f"тройка (существующая утверждённая, PART 3): P01 Zia/BLASPHEMY · "
          f"P02 Mab/FALLEN ANGEL · P03 Qwen/FORGIVE ME")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 {n_pg} (LAW-2.1, "
          f"заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.1")
    print("далее: python3 tools/t5.py build T5-48")


if __name__ == "__main__":
    main()

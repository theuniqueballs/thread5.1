#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_52.py — директива автора 2026-12-16 «THREAD5 — R+ LAB
CLOSE-OUT + NEW BATCH».

Сборка контракта новой партии:
  - состав ПРИКАЗ: 3 OC CANON + 21 MAIN + 9 EXP = 33;
  - эпоха: law_epoch=LAW-2.2 + neg_epoch=NEG-2 (продакшн-профили НЕ
    менялись — принцип автора ниже остаётся исследовательской
    классификацией, закон не переписывался);
  - MAIN-тема LIMINAL SPACE: переходные пространства как механика
    кадра — мёртвые часы общественных мест (3–5 утра), ничьи зоны
    (между этажами/государствами/поездами), половинные состояния систем
    (погашенные эскалаторы, таймерный свет, смена смен). Тема читается
    предметом сцены и временем, а не подписью; 14 VOLT + 7 NICHE;
  - OC-тройка по ротации (propose_oc_trio, окно T5-51 исключено):
    P01 Miyu / P02 Ila / P03 Liebe — полные locks; темы автора: SLUT
    SLUT SLUT / SUPER SEXY STYLE / ULTIMATE APHRODISIAC — все три R+
    ЧЕРЕЗ НОСИТЕЛЬ (не тейп): stage-harness Miyu · rope-wrap Ila ·
    tentacle-arms Liebe (канонные щупальца);
  - ЭПОХА НОСИТЕЛЕЙ (главная цель партии): R+ собирается через
    конструкции покрытия, а не только tape-93. Принцип автора
    2026-12-16: R+ может строиться на любом визуальном носителе,
    фактически закрывающем область сосков при открытом верхе. В партии
    14 R+: 2 MAIN с полом tape-93 (производственный якорь, advisory
    RPLUS честно) + 12 НОСИТЕЛЕЙ (3 OC + 9 EXP) БЕЗ тейпа — заявка по
    принципу автора, advisory считается честно и НЕ подгоняется;
    LAW2/LAW4-нотации по этим слотам — ОЖИДАЕМЫЕ задокументированные
    наблюдения носительской программы, не дефекты сборки;
  - EXP: девять носительских гипотез по карте R+ Lab
    (reports/rplus-lab-closeout-2026-12-16.md): mesh-узлы (прецедент
    T5-43 P05) · harness-лямки (P19) · handbra (P25) · объект у груди
    (T5-47 P02 маска) · латекс-вторая-кожа (T5-49 P25 —
    самостоятельность) · туника-драп (T5-49 P26) · прозрачная мокрая
    ткань (T5-43 P21) · slime/gel (RPLUS-170, High conditional) ·
    waterline (RPLUS-191, High conditional). Девять разных персонажей,
    девять ниш, НЕТ триплетов и вариаций одного концепта; позы/палитры
    уникальны ×33;
  - рейтинги: 14 R+ / 12 R / 5 PG-13 / 2 SFW (привычная квота T5-48/
    T5-51); SFW и PG-13 — одна практическая группа лёгких/нулевых
    сигналов; X не целевой.

Гарды: 33 уникальные позы и 33 уникальные палитры (окно ротации
глубины 3: T5-49/50/51), полный протокол EXP-гипотез, LAW1/LAW3/
геометрия, политика чистая (тройка — полные locks, FAIL 0: у Miyu/Ila/
Liebe записи locks есть — дефекта Doe-класса нет), NEG-2
strict-семантика, гигиена гардов ≤4 локальных на слот.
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
)
from core import characters as cc        # noqa: E402
from core import policy as pol          # noqa: E402
from core import quality                # noqa: E402
from core import visual as vv           # noqa: E402

BDIR = ROOT / "batches" / "T5-52"
WIN_BATCHES = ["T5-49", "T5-50", "T5-51"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-16 «THREAD5 — R+ LAB CLOSE-OUT + NEW "
    "BATCH»: PHASE 1 закрыта картой reports/rplus-lab-closeout-2026-12-16.md "
    "и сведением дублирующих связей relationships.json (263→255, 7 "
    "кластеров). PHASE 2 — партия 33 слотов (21 MAIN + 3 OC CANON + 9 EXP), "
    "структура прежняя, состав строго 33. MAIN-тема LIMINAL SPACE — "
    "переходные пространства, странные общественные места, ночные "
    "интерьеры, пустые объекты, нарушенная привычная реальность. Три "
    "OC CANON — все R+ с темами автора: SLUT SLUT SLUT / ULTIMATE "
    "APHRODISIAC / SUPER SEXY STYLE, действующий OC-канон и ротация "
    "(propose_oc_trio: Miyu/Ila/Liebe, полные locks). Девять EXP — все "
    "R+ через носители БЕЗ автоматического tape-93: приоритет — другие "
    "перспективные носители и конструкции покрытия; каждый EXP несёт "
    "конкретную гипотезу (что проверяем, носитель, помощники, признаки "
    "успеха). Принцип автора: R+ строится на любом визуальном носителе, "
    "фактически закрывающем область сосков при открытом верхе; закон "
    "LAW-2.2/NEG-2/пороги НЕ переписывались — заявка ≠ advisory ≠ факт, "
    "тир ставит рендер. Промпты — конкретным визуальным языком; POS не "
    "перегружен блокировками; SFW и PG-13 — одна практическая группа."
)

concepts: list[dict] = []
slots: list[dict] = []

# Слоты R+ через пол tape-93 (производственный якорь партии) — их
# advisory обязан быть честным RPLUS; носительские R+ (12 слотов) идут
# БЕЗ тейпа: advisory считается машиной как получится — LAW2/LAW4
# наблюдения по ним ожидаемы и документируются в gate-report.
TAPE_FLOOR_SLOTS = {"P06", "P14"}


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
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
        "pos": pos, "neg": {"thematic_guards": neg_thematic,
                            "extra": []},
        "claimed_subjects": claimed or [],
    }
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


# ================================================================ THEME

THEME = {
    "name": "LIMINAL SPACE",
    "restoration": (
        "Тема — приказ автора (2026-12-16): LIMINAL SPACE. Переходное "
        "пространство — не фон-настроение, а МЕХАНИКА кадра: час, когда "
        "место уже не работает, но ещё не закрыто; зона, которая не "
        "принадлежит никому (между этажами, между государствами, между "
        "поездами); система в половинном состоянии (погашенные "
        "эскалаторы, таймерный свет, смена смен). Каждый MAIN-слот "
        "строится вокруг конкретного переходного состояния, "
        "материализованного предметом сцены и временем, и тема обязана "
        "читаться без названия партии. Не 21 вариация пустого коридора: "
        "механика и время разные — мёртвый час, ничья зона, половинная "
        "система, вывернутая рутина. Три OC-слота несут индивидуальные "
        "темы тройки (SLUT SLUT SLUT / SUPER SEXY STYLE / ULTIMATE "
        "APHRODISIAC); девять EXP-слотов проверяют носители R+ Lab без "
        "автоматического тейпа."
    ),
    "axioms": [
        "ПЕРЕХОД — ФИЗИКА, НЕ НАСТРОЕНИЕ: состояние места объяснимо "
        "предметом и временем (табло доезда, табурет смены, таймер "
        "света, вода в поддоне эскалатора, шлагбаум между державами) — "
        "никакой «магической пустоты» без носителя",
        "ВРЕМЯ МЁРТВОГО ЧАСА: партия живёт в 03:00–05:30 и на рассветных "
        "границах расписания — смена смены, последний/первый рейс, "
        "двухчасовой оборот этажа; не обязательно ночь (полуденное "
        "закрытие музея, рассветная посадка), но обязательно ЧЬЁ-ТО "
        "место в НЕИХ час",
        "НИЧЬЯ ЗОНА: минимум один слот-механизм — граница двух "
        "юрисдикций/этажей/вагонов, где номер этажа не существует и "
        "свет переключается по чужому расписанию",
        "СИСТЕМА В ПОЛОВИННОМ СОСТОЯНИИ: наполовину выключенное — "
        "эскалатор без ступеней-движения, освещение через ряд, "
        "аквариумный насос на паузе, домофон на двух языках; половинность "
        "видна в кадре предметом",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): пол — только tape-93 (2 MAIN-якоря "
        "партии); носительские R+ (3 OC + 9 EXP) — заявка по принципу "
        "автора 2026-12-16, advisory честный, тир ставит рендер; R — "
        "честный R-дизайн; PG-13/SFW — лёгкие/нулевые сигналы одной "
        "практической группы; заявка ≠ advisory ≠ факт"
    ],
    "anti": [
        "21 вариация «девушка в пустом коридоре»: партия варьирует "
        "МЕХАНИКИ перехода (мёртвый час / ничья зона / половинная "
        "система / вывернутая рутина / граница расписания) и площадки "
        "(прачечная, капсулы, межэтаж, вокзал-ночлежка, diner, супермаркет, "
        "мотель, музей, паром, смотровая, больница, караоке, паркинг, "
        "церковный притвор, аэропорт, лобби, погран-мост, бюро находок, "
        "библиотека); 33 слота несут 33 разных позы и палитры",
        "сведение темы к мраку и «эстетике liminal-имиджбордов»: партия "
        "варьирует свет и время (латунный лобби, натриевый паркинг, "
        "сейфлайт лаборатории, рассветные мосты, продажа через витрину "
        "в 4 утра) — переходное место не обязано быть жутким",
        "запрет тематических идентификаторов: табло, шлагбаумы, капсулы, "
        "эскалаторы, тележки, ключ-карты — легальны как предметы; NEG-"
        "гарды только по техническим/композиционным/канонным/"
        "безопасностным причинам (урок T5-49/T5-50: не запрещать то, "
        "что сообщает тему)",
        "универсальные гарды ×33 («gore»/«child»/«second person in "
        "frame» в каждом слоте) — нарушают гигиену NEG-2 (постмортем "
        "T5-50 PART 3): каждый локальный гард несёт слот-основание, ≤4 "
        "на слот",
        "перегруженная композиция: один главный носитель перехода, одно "
        "действие, затем среда; один читаемый фокус (урок P11 T5-49)"
    ],
    "promise": (
        "LIMINAL SPACE — партия о местах в их неих час: чистая смена "
        "прачечной выигрывает у рассвета, паром пересекает ничью воду, "
        "эскалатор стоит между этажами — и герои действуют так, будто "
        "субаренда времени оформлена на них"
    ),
    "echo_vocabulary": [
        "dead escalator", "turnover hour", "vacancy neon", "night hatch",
        "pool ladder", "pool cover", "last train board", "ferry rails",
        "no-man span", "timer light", "booth glass", "pod row",
        "laundromat tumblers", "vending glow", "rope stanchions",
        "service corridor", "coat-check ticket", "wheat lamp",
    ],
    "theme_words": {
        "legal_as_object": [
            "escalator", "departure board", "luggage cart", "turnstiles",
            "booth glass", "pod row", "tumbler", "railing", "wheat lamp",
            "vacancy sign", "pool ladder", "shutter", "key card", "rail",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy",
        ],
    },
}


# ================================================================ OC TRIO

# Тройка по ротации (директива автора 2026-12-16: «действующий OC-канон
# и ротация персонажей»): propose_oc_trio исключает участников
# непосредственно предыдущей партии (T5-51: dove/doe/sue) и
# сортирует по давности последнего участия — Miyu (T5-45), Ila (T5-46),
# Liebe (T5-46); все трое несут полные essential locks (дефекта
# Doe-класса нет — FAIL 0). Темы — вербатим автора: SLUT SLUT SLUT /
# ULTIMATE APHRODISIAC / SUPER SEXY STYLE; все три слота R+ ЧЕРЕЗ
# НОСИТЕЛЬ (канонные элементы персонажей), НЕ через тейп.
OC_TRIO = {
    "status": (
        "ТРОЙКА ПО РОТАЦИИ (propose_oc_trio, директива 2026-12-16): "
        "P01 Miyu / P02 Liebe / P03 Ila — окно T5-51 (dove/doe/sue) "
        "исключено, давность участия T5-45/T5-46, полные essential "
        "locks у всех трёх (гейт validate_cast чист, FAIL 0). Темы "
        "автора назначены слотам по пригодности канона: Miyu — SLUT "
        "SLUT SLUT (бравада главной афиши), Liebe — ULTIMATE "
        "APHRODISIAC (морская алхимия: амбра/чернила, канонные "
        "щупальца), Ila — SUPER SEXY STYLE (спортивная колонка стиля, "
        "канонная скакалка). Все три R+ несут носители: stage-harness "
        "(Miyu) · tentacle-arms (Liebe) · rope-wrap (Ila) — принцип "
        "автора 2026-12-16, tape-93 в тройке НЕ используется"
    ),
    "trio": [
        {"slot": "P01", "character_id": "miyu", "name": "Miyu",
         "full_locks": True,
         "why": (
             "P01 Miyu → SLUT SLUT SLUT (тема автора, слот 1). Канон: "
             "длинные прямые чёрные волосы химе-каре с тупой чёлкой и "
             "длинными прядями у лица, гетерохромия (левый глаз красный, "
             "правый синий), тёплая светлая кожа с загаром, изящная "
             "фигура FAM-B (B3) мягкой естественной посадки, острые "
             "треугольные клыки — локи дословно. Носитель R+: сценический "
             "stage-harness из широких ремней, лежащих плашмя на голой "
             "груди — ремни-носители закрывают линию груди, бравада "
             "продолжается ниже имени на афише. Смысловая пара: имя "
             "крупнее вывески, ремни крупнее смущения"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "liebe", "name": "Liebe",
         "full_locks": True,
         "why": (
             "P02 Liebe → ULTIMATE APHRODISIAC (тема автора, слот 2). "
             "Канон: тёмно-фиолетовые волосы в парных кольцах-дролл, "
             "чернильно-тёмные глаза, бирюзово-синяя кожа с холодным "
             "фиолетовым подтоном, жемчужные капли-веснушки, "
             "перепончатые уши-оборки, ЧЕТЫРЕ нижних щупальца-руки с "
             "кольцами присосок — локи дословно. Носитель R+: пара "
             "щупалец скрещена на груди, присоски-кольца читаются "
             "рядами пуговиц — канонные руки и есть прикрытие "
             "(прецедент tar-hands T5-43 P23, автор R+). Смысловая "
             "пара: афродизиак варится из собственного дефицита — "
             "сосуд стоит на коже, а не на полке"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "ila", "name": "Ila",
         "full_locks": True,
         "why": (
             "P03 Ila → SUPER SEXY STYLE (тема автора, слот 3). Канон: "
             "серебристо-белые волосы, длинные, свободные волны ниже "
             "плеч, широкие туманно-белые глаза, бледная кожа тумана "
             "мягкого матового тона, атлетическая фигура stone-kin, "
             "сильные бёдра, средние упругие груди FAM-B, маленькие "
             "рёберно-изогнутые козьи рожки у висков, длинные висячие "
             "козьи уши с розовой внутренней стороной — локи дословно. "
             "Носитель R+: канонная скакалка, обёрнутая вокруг груди "
             " крест-накрест — верёвка-носитель закрывает линию "
             "груди, спортивная колонка стиля в кадре: «как носить "
             "всё и ничего». Смысловая пара: стиль — это зачёт по "
             "секундомеру, а не по метражу ткани"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "ДИРЕКТИВА автора 2026-12-16 (темы тройки названы: SLUT SLUT "
        "SLUT / ULTIMATE APHRODISIAC / SUPER SEXY STYLE — все R+) + "
        "ротация core/policy.py propose_oc_trio (окно T5-51 исключено) "
        "+ locks дословно из data/appearance-locks.json (полные у всех "
        "троих); персонажеский NEG входит в thematic_guards слотов "
        "ПОЛНОСТЬЮ (exempt в гигиене гардов)"
    ),
}

# Контракт индивидуальных тем тройки OC. Статус CONFIRMED: темы автора
# названы в директиве (вербатим якоря); назначение «слот → персонаж →
# тема» — по пригодности канона и ротации; реализация — в POS слотов.
OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "miyu",
         "user_topic": "SLUT SLUT SLUT",
         "scene_reasoning": (
             "Бравада как профессия: backstage corridor между сценой и "
             "улицей в 5 утра; marquee за кирпичами горит её именем "
             "трижды — вывеска и есть исповедь. Она идёт проходом в "
             "stage harness из широких straps, boa волочится за "
             "шагом; смена огней ещё не убрана. Тема читается парой "
             "«имя на marquee + ремни как костюм бравады»"
         ),
         "realization": [
             "her name in bulbs on the backstage marquee, tripled",
             "the stage harness of wide straps across the bare line",
             "the feather boa trailing the corridor",
         ]},
        {"slot_id": "P02", "character_id": "liebe",
         "user_topic": "ULTIMATE APHRODISIAC",
         "scene_reasoning": (
             "Аптекарская ночь: apothecary лаборатория перегоняет "
             "афродизиак из ambergris и её чернил — alembic дышит "
             "паром над ink-dark полками, капля на язык с glass "
             "pipette. Канонные четыре нижних tentacle-arms несут её "
             "над полом, два скрещены высоко — sucker-rings читаются "
             "рядами пуговиц. Тема читается парой «сосуд с сиропом + "
             "щупальца, которые сами — дефицит»"
         ),
         "realization": [
             "the alembic of ambergris breathing amber vapour",
             "the taffeta apothecary apron",
             "the glass pipette in a hairline tentacle-tip",
         ]},
        {"slot_id": "P03", "character_id": "ila",
         "user_topic": "SUPER SEXY STYLE",
         "scene_reasoning": (
             "Спортивная колонка стиля: пустой gym в 4 утра, flash "
             "rig на штативе и один safelight над mat — она позирует "
             "в собственной эстетике: jump rope обёрнута criss-cross "
             "по груди, wooden handles висят по бокам, chalk на "
             "ладонях, туманные глаза в объектив, рожки в контровом "
             "свете. Тема читается парой «rope-wrap-корсет + подача "
             "статуса по секундомеру»"
         ),
         "realization": [
             "the wooden handles of the wrapped jump rope hanging at her sides",
             "the style-column flash rig on its stand",
             "the chalk bucket under the big clock",
         ]},
    ],
}


# ================================================================ OC CANON SLOTS
# Три слота тройки: локи дословно (oc_identity/oc_body); персонажеский
# NEG — в thematic_guards полностью (exempt в гигиене) + ≤4 локальных.

# P01 · OC-1 · Miyu · SLUT SLUT SLUT · R+ (носитель: stage-harness)
slot("P01", "miyu", "OC", "R+", "marquee-harness-headliner",
     "SLUT SLUT SLUT — ИМЯ КРУПЛЕЕ ЗАВЕДЕНИЯ: Miyu в закулисном переходе "
     "между сценой и улицей, 5 утра, смена огней ещё не убрана; вывеска "
     "повторяет её имя трижды, она платит за это ремнями. НОСИТЕЛЬ R+: "
     "сценический харнесс из широких чёрных ремней, лежащих плашмя на "
     "голой груди — ремни закрывают линию груди, бравада продолжается "
     "ниже имени на афише (прецедент harness-лямки T5-43 P19, автор "
     "R+; принцип автора 2026-12-16). СУММА 9: НОСИТЕЛЬ 3 (харнесс-ремни "
     "на голой груди — заявка-принцип, не пол) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (афиша-фон) + ПОЗА 2 (проход-сталк) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (лаковая кожа ремней) = 9.",
     ["вывеска платит ей гласными; ремни держат сдачу",
      "имя горит трижды; смущение не горит вовсе"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("miyu"),
      "body": oc_body("miyu"),
      "wardrobe": [
          "a stage harness of wide black straps crossing flat over her bare chest, straps covering the chest's bare line",
          "steel buckles set flush at the strap crossings, high-gloss performance shorts, a feather boa hung at one hip",
      ],
      "weave": ["striding down the backstage corridor between stage and street, hips leading each step, the boa trailing + cowboy shot, mid-thigh up"],
      "action": [
          "one strap-buckle adjusted with a snap of two fingers, mid-stride, without looking",
          "her red and blue eyes level at the lens, one sharp fang showing in the half-smile of a name that needs no surname",
      ],
      "scene": [
          "a backstage corridor at 5 a.m., the marquee's glow bleeding through the bricks behind her",
          "trunk cases stacked along the wall, a mop bucket abandoned mid-shift",
      ],
      "camera": [cam("D4", "A02", "F5")],
      "style": [STYLE,
                "heterochromia red and blue level at the lens, the fang catching the marquee light",
                "the posture of a headliner counting her own name's bulbs"],
      "prose": ["the marquee pays her in vowels; the straps keep the change"]},
     [g for g in cc.appearance_locks("miyu")["neg_guards"]] + [
         "confetti cannon in frame", "second performer backstage"],
     claimed=["backstage marquee", "stage harness straps", "feather boa"],
     pose_ref="PL536", light="LT09", palette="P108_STAGEDIVE_CRIMSON",
     affect="show-calm", beat="quiet-victory", family="stage-harness",
     situation="slut-slut-slut: имя на афише трижды, ремни-харнесс на груди — бравада как профессия, закулисный переход 5 утра",
     action="проход-сталк по закулисному коридору, пряжка подщёлкнута двумя пальцами без взгляда, боа волочится",
     char_name="Miyu (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Liebe · ULTIMATE APHRODISIAC · R+ (носитель: щупальца-руки)
slot("P02", "liebe", "OC", "R+", "ink-ambergris-still",
     "ULTIMATE APHRODISIAC — АМБРА ИЗ СОБСТВЕННОГО ДЕФИЦИТА: ночная "
     "аптека Liebe перегоняет афродизиак из амбры и её чернил; "
     "канонные четыре нижних щупальца-руки несут её над полом, двумя "
     "скрещены на груди — присоски читаются рядами пуговиц корсета. "
     "НОСИТЕЛЬ R+: её собственные руки-щупальца (прецедент фантастического "
     "телесного носителя tar-hands T5-43 P23, автор R+ — эталон; принцип "
     "автора 2026-12-16). СУММА 10: НОСИТЕЛЬ 3 (скрещенные "
     "щупальца-руки на голой груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (реторта-передний план) + ПОЗА 2 (плавание в колыбели "
     "щупалец) + КАМЕРА 1 + МАТЕРИАЛ 2 (тафта против пара) = 10.",
     ["афродизиак варится из дефицита; дефицит у неё в руках",
      "счёт капли ведёт море; аптека только выдаёт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("liebe"),
      "body": oc_body("liebe") + [
          "R19 Cecaelia upper kin, suckered smooth arms from the elbow, mantle-cape not worn"],
      "wardrobe": [
          "a black taffeta apothecary apron at the hips, nothing above the waist but her own arms covering chest: two of her four tentacle-arms crossed high, sucker-rings reading as corset-button rows",
          "a glass pipette held in one hairline tentacle-tip, ambergris syrup at her tongue-tip",
      ],
      "weave": ["rising through the cradle of her four lower tentacle-arms, the crossed pair holding the chest-line + upper body shot, waist up"],
      "action": [
          "one drop of ambergris syrup neat at her tongue-tip, the pipette steadied by a tentacle-tip",
          "her ink-dark eyes reading the vapour's curl, tide-patient",
      ],
      "scene": [
          "a night apothecary, retorts breathing amber vapour over ink-dark shelves",
          "a stoppered phial labelled in her own ink, the ledger's hour row",
      ],
      "camera": [cam("D3", "A02", "F7")],
      "style": [STYLE,
                "ink-dark eyes level over the pipette, the web-frilled ears fanned",
                "pearl-drop freckles catching the underglow, the composure of a tide"],
      "prose": ["the aphrodisiac is distilled from her own scarcity; the ledger charges by the drop"]},
     [g for g in cc.appearance_locks("liebe")["neg_guards"]] + [
         "human legs", "laboratory assistant in frame"],
     claimed=["ambergris alembic", "glass pipette", "taffeta apron"],
     pose_ref="PL508", light="LT11", palette="P153_SIDE_EFFECT_LIQUEUR",
     affect="level-calm", beat="deal", family="tentacle-carrier",
     situation="ultimate-aphrodisiac: аптека перегоняет афродизиак из амбры и чернил, щупальца скрещены на груди — присоски как пуговицы",
     action="капля сиропа на кончик языка, пипетка в щупальце, взгляд читает завиток пара",
     char_name="Liebe (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Ila · SUPER SEXY STYLE · R+ (носитель: rope-wrap скакалки)
slot("P03", "ila", "OC", "R+", "rope-wrap-cover-story",
     "SUPER SEXY STYLE — КОЛОНКА СТИЛЯ ПО СЕКУНДОМЕРУ: пустой спортзал в "
     "4 утра, фотовспышка колонки «super sexy style» на штативе; Ila "
     "позирует в собственной эстетике — скакалка, обёрнутая вокруг "
     "груди крест-накрест, два деревянных кулька висят по бокам. "
     "НОСИТЕЛЬ R+: обёртка канонной скакалки (принцип автора 2026-12-16: "
     "любой предмет, визуально перекрывающий область; family "
     "straps/rope-wrap — вариация bare-line с реальной верёвкой). "
     "СУММА 9: НОСИТЕЛЬ 3 (rope-wrap крест-накрест на голой груди — "
     "заявка-принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (штатив-рамка) + "
     "ПОЗА 2 (растяжка вверх по верёвке) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(пеньковая верёвка против мела) = 9.",
     ["стиль — это зачёт по секундомеру, не по метражу ткани",
      "кульки висят; секундомер уже идёт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("ila"),
      "body": oc_body("ila") + [
          "inverted framing, the eye-worm camera turning the world upside down around her"],
      "wardrobe": [
          "her jump rope wrapped criss-cross around her chest over bare skin, the wooden handles hanging at her sides",
          "a high-cut runner's brief, laced sneakers, chalk dust on her palms",
      ],
      "weave": ["pulling up her own rope-wrap, arms high along the rope, body stretched tall + full body shot, head to feet"],
      "action": [
          "climbing her own jump rope, arms over head, each reach riding the wrap tighter",
          "mist-white eyes level at the lens mid-move, goat horns in counter light",
      ],
      "scene": [
          "an empty gym at 4 a.m., the style-column flash rig on its stand, one safelight over the mat",
          "a chalk bucket, the big clock's second hand loud",
      ],
      "camera": [cam("D6", "A05", "F1")],
      "style": [STYLE,
                "mist-white eyes steady at the lens, breath even inside the climb",
                "the athlete's patience of a held second"],
      "prose": ["the rope is the outfit; the stopwatch is the tailor"]},
     [g for g in cc.appearance_locks("ila")["neg_guards"]] + [
         "coach in frame", "gym equipment clutter"],
     claimed=["jump rope wrap", "flash rig stand", "chalk bucket"],
     pose_ref="PL168", light="LT15", palette="P124_ROPE_NIGHT",
     affect="focus-read", beat="small-rebellion", family="rope-wrap",
     situation="super-sexy-style: пустой спортзал в 4 утра, скакалка крест-накрест на груди, колонка стиля фотографирует движением",
     action="подъём по собственной скакалке, руки вверх, обёртка затягивается каждым рывком, глаза в объектив",
     char_name="Ila (OC CANON)",
     directive=AUTHOR_DIRECTIVE)


# ================================================================ MAIN
# P04-P24: 21 слот = 14 VOLT (2 R+ tape-93 + 12 R) + 7 NICHE (5 PG-13 +
# 2 SFW), чередование жанров ≤3 подряд. Тема LIMINAL SPACE — каждое
# слот-состояние: мёртвый час / ничья зона / половинная система /
# вывернутая рутина / граница расписания.

# P04 · MAIN · NICHE · SFW · ПРАЧЕЧНАЯ МЁРТВОГО ЧАСА
slot("P04", None, "NICHE", "SFW", "tumbler-warm-nightshift",
     "МЁРТВЫЙ ЧАС ПРАЧЕЧНОЙ: 24-часовая прачечная между 3 и 5 утра — "
     "барабаны ещё тёплые от чужой смены, проток её уже открыт; она "
     "складывает полотенца быстрее, чем остывает барабан. Переходное "
     "состояние: место отработало, но не закрылось; тёплый ворс "
     "полотенец — единственный свидетель часа.",
     ["полотенца остывают быстрее, чем барабан остывает им вслед",
      "проток открыт всю ночь — как и её смена"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-brown hair in a working ponytail, fold lines from the visor",
                   "sea-grey eyes, tumbler-warm",
                   "warm ivory skin"],
      "body": ["sturdy laundry build, forearms steady", "human"],
      "wardrobe": ["a cotton uniform shirt buttoned to the collar, sleeves rolled twice",
                   "canvas apron with towel-fold creases, name pin, rubber clogs"],
      "weave": ["folding the last warm towels at the folding counter, stack squared, weight on one hip + upper body shot, waist up"],
      "action": ["folding towels in thirds against the counter, each stack squared to the edge",
                 "her sea-grey eyes on the fold lines, the warmth leaving the cloth"],
      "scene": ["a 24-hour laundromat between 3 and 5 a.m., tumblers cooling in a row",
                "the detergent wall lit by one fixture, a sign-in ledger open to the dead hour"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "the even breath of someone who owns the hour nobody wants",
                "sea-grey eyes counting folds instead of minutes"],
      "prose": ["the drums cool; the towels keep their warmth longer than the shift"]},
     ["strangers folding at the next bench", "candy machines by the door"],
     claimed=["folding counter", "tumbler row", "sign-in ledger"],
     pose_ref="PL422", light="LT05", palette="P101_ALIBI_LINEN",
     affect="level-calm", beat="quiet-victory", family="dead-hour-laundry",
     situation="мёртвый час прачечной: барабаны остывают после чужой смены, проток открыт, полотенца складываются быстрее",
     action="складка полотенец втрое, стопка выровнена по краю, вес на бедре, взгляд на линии сгиба",
     char_name="новая-01 · ночная сменщица прачечной")

# P05 · MAIN · NICHE · SFW · КАПСУЛЬНЫЙ ОТЕЛЬ ПЕРЕД ОБЕЗЛИЧИВАНИЕМ
slot("P05", None, "NICHE", "SFW", "pod-row-turnover-lull",
     "КАПСУЛЫ ПЕРЕД ОБЕЗЛИЧИВАНИЕМ: 10:00 к оплате, 9:40 — её капсула "
     "последняя занятая в ряду; свет коридора наполовину погашен "
     "таймером, занавески-роллы соседних капсул открыты и пусты. "
     "Переходное состояние: жилище уже не её, но ещё не ничьё; книга "
     "на груди — метка владельца.",
     ["капсула оплачена до десяти; страница — до конца главы",
      "таймер света считает её вещи, не её"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut hair in a loose bob, sleep-tousled",
                   "amber eyes, page-lit",
                   "freckled fair skin"],
      "body": ["small travel build, blanket-tucked", "human"],
      "wardrobe": ["a soft travel cardigan over leggings, passport lanyard tucked at the collar",
                   "wool socks, a paperback open face-down on her sternum"],
      "weave": ["lying back in the sleep pod, one knee drawn up inside the capsule, the book resting on her chest + medium shot, pod-framed"],
      "action": ["reading the last chapter inside the capsule, one hand keeping the page against the tremble of the train below",
                 "her amber eyes closing on the same line twice"],
      "scene": ["a capsule hotel row before the 10 a.m. turnover, corridor lights half-off on their timer",
                "neighbour pods open and empty, linen bags tagged for the wash"],
      "camera": [cam("D5", "A06", "F3")],
      "style": [STYLE, "the drowse of a reader negotiating one more page with the clock",
                "amber eyes on the same sentence, patient, losing"],
      "prose": ["the pod is hers till ten; the sentence, till it surrenders"]},
     ["pod neighbour in frame", "hotel staff entering"],
     claimed=["sleep pod", "paperback", "passport lanyard"],
     pose_ref="PL518", light="LT06", palette="P272_STATIC_LILAC",
     affect="level-calm", beat="waiting", family="pod-turnover",
     situation="капсулы перед обезличиванием: её капсула последняя занятая, таймер погасил полкоридора, книга на груди",
     action="чтение последней главы в капсуле, страница дрожит от поезда под полом, глаза закрываются на одной строке дважды",
     char_name="новая-02 · транзитница капсульного ряда")

# P06 · MAIN · VOLT · R+ · МЕЖЭТАЖ ПОЖАРНОЙ ЛЕСТНИЦЫ (tape-93)
slot("P06", None, "VOLT", "R+", "half-landing-smoke-tape",
     "МЕЖЭТАЖ ПОЖАРНОЙ ЛЕСТНИЦЫ: площадка между 7-м и 9-м — этажа с "
     "таким номером не существует; дверь с надписью NO EXIT подперта "
     "конусом, дым-перерыв на ничьей высоте. СУММА 10: НОСИТЕЛЬ 3 "
     "(чёрный тейп-крест на голой груди под распахнутой ветровкой — "
     "якорь 93, пол LAW-2.2) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (площадка-"
     "карман) + ПОЗА 2 (сидя боком на ступени) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(конус против бетона) = 10.",
     ["этажа нет — перерыв есть",
      "конус держит дверь; тейп держит тишину"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper hair loose over one shoulder",
                   "jade eyes, smoke-lidded",
                   "olive-tan skin"],
      "body": ["lean stairwell build, collarbones sharp", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open windbreaker",
                   "the windbreaker's zip cold at the sternum, one traffic cone propping the NO EXIT door, a half-smoked cigarette crushed at its base"],
      "weave": ["sitting sideways on the half-landing steps, elbow on the knee, smoke still rising off the crushed stub + cowboy shot, mid-thigh up"],
      "action": ["crushing the half-smoked stub on the concrete, watching the smoke find the stairwell's draft",
                 "her jade eyes on the door that opens from neither floor"],
      "scene": ["a half-landing between floors 7 and 9, a door marked NO EXIT propped by a traffic cone",
                "the stairwell's night numbers painted out of sequence, morning still two floors down"],
      "camera": [cam("D4", "A02", "F5")],
      "style": [STYLE, "the unhurried calm of a break on unlisted ground",
                "jade eyes counting a floor that was never poured"],
      "prose": ["the floor does not exist; the break does"]},
     ["security patrol on stairs", "fire alarm box in frame"],
     claimed=["traffic cone", "NO EXIT door", "stairwell half-landing"],
     pose_ref="PL326", light="LT02", palette="P99_MOONLIT_TOOLSHED",
     affect="cold-read", beat="small-rebellion", family="half-landing",
     situation="межэтаж: площадка между 7 и 9 этажом, дверь NO EXIT подперта конусом, перерыв на ничьей высоте",
     action="сидя боком на ступени, окурок раздавлен о бетон, дым ищет сквозняк лестницы",
     char_name="новая-03 · этажная беглянка")

# P07 · MAIN · VOLT · R · СПАЛЬНЫЙ ВАГОН ОСТАНОВИЛСЯ В ПОЛЕ
slot("P07", None, "VOLT", "R", "sleeper-corridor-change",
     "ПОЕЗД СТОИТ В ПОЛЕ БЕЗ ПРИЧИНЫ: 03:40, спальный коридор ночного "
     "поезда, состав замер между станциями — проводника нет, колёса "
     "молчат; она переодевается прямо в коридоре, зеркало в конце "
     "держит её единственный свет. Переходное состояние: между "
     "городами и между одеждой — место в пути остановилось, переодеть "
     "нельзя отложить.",
     ["поезд между станциями; она — между рубашками",
      "коридорное зеркало единственное не спит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-blue hair down to the shoulder blades",
                   "slate-grey eyes, mirror-lit",
                   "rail-pale skin"],
      "body": ["tall corridor build, shoulders square", "human"],
      "wardrobe": ["a white linen shirt half off one shoulder above her black bra, cuffs still buttoned",
                   "the black bra under the open linen, travel skirt, one sandal off, one on"],
      "weave": ["paused mid-change in the sleeper corridor, shirt half-off one arm, one shoe off, head turning toward the corridor's end mirror + cowboy shot, mid-thigh up"],
      "action": ["pausing mid-change, shirt caught at the elbow, listening for wheels that have stopped pretending",
                 "her slate eyes catching the far mirror's version of her"],
      "scene": ["a night-train sleeper corridor stopped in open country at 03:40, no conductor in sight",
                "the corridor-end mirror holding the only motion, berth numbers ticking in the dark"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "the stillness of someone dressed for a station that keeps not arriving",
                "slate-grey eyes negotiating with a stopped world"],
      "prose": ["the train waits for no station; she dresses for all of them"]},
     ["conductor in corridor", "fellow passenger peering"],
     claimed=["corridor mirror", "berth ladder", "linen shirt"],
     pose_ref="PL41", light="LT04", palette="P201_BERTH_PLUM",
     affect="level-calm", beat="caught-in-the-middle", family="stopped-corridor",
     situation="спальный вагон замер между станциями в 03:40, проводника нет, переодевание прямо в коридоре при зеркале в торце",
     action="пауза на середине переодевания: рубашка поймана на локте, одна туфля снята, голова к зеркалу в конце коридора",
     char_name="новая-04 · пассажирка ночного поезда")

# P08 · MAIN · VOLT · R · ЛИФТ МЕЖДУ ЭТАЖАМИ
slot("P08", None, "VOLT", "R", "elevator-hatch-pause",
     "ЛИФТ ЗАВИС МЕЖДУ ЭТАЖАМИ: кабина между 4 и 5, табло мигает "
     "обоим; технический люк приоткрыт, кабели дышат ровнее людей. Она "
     "села на пол кабины — ждать без обещаний этажа. Переходное состояние: "
     "помещение в пути застряло в пути; кнопки этажей уже не обещают "
     "никакой этаж.",
     ["кабина не едет ни вниз, ни вверх — только дышит",
      "люк открывает шахту, а не этаж"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair in a low bun, pencil-line part",
                   "brown eyes, emergency-lit amber",
                   "beige skin"],
      "body": ["compact office build, collarbone crease", "human"],
      "wardrobe": ["her open blazer over a black bra, pencil skirt",
                   "the bra's band at the open front, heels off both feet, phone face-down on the cab floor, the engineer hatch cracked overhead"],
      "weave": ["sitting on the cab floor against the rail, knees up, heels set aside, chin lifted to the cracked hatch + medium shot, cab-framed"],
      "action": ["sitting against the cab rail, heels off, watching the cable's slow breathe through the cracked hatch",
                 "her amber-lit eyes on the floor numbers that show two at once"],
      "scene": ["an elevator cab stuck between floors 4 and 5, both numbers lit",
                "the engineer hatch cracked open, cables breathing in the shaft, a plastic mirror flexing"],
      "camera": [cam("D5", "A06", "F3")],
      "style": [STYLE, "the patient face of someone whose meeting is now theoretical",
                "brown eyes level at the hatch, breath matching the cables"],
      "prose": ["between floors, between hours; the cables breathe for everyone"]},
     ["engineer in the hatch", "second passenger in cab"],
     claimed=["engineer hatch", "cab rail", "floor display"],
     pose_ref="PL245", light="LT15", palette="P308_OILSLICK_GARAGE",
     affect="level-calm", beat="waiting", family="stuck-cab",
     situation="лифт завис между 4 и 5 этажом, табло мигает обоим, люк приоткрыт, ожидание на полу кабины",
     action="сидит у поручня кабины, туфли сняты, подбородок к люку, взгляд на номера этажей",
     char_name="новая-05 · задержанная переработчица")

# P09 · MAIN · NICHE · PG-13 · АТРИУМ МЁРТВОГО ТОРГОВОГО ЦЕНТРА
slot("P09", None, "NICHE", "PG-13", "dead-escalator-ride",
     "МЁРТВЫЙ ЭСКАЛАТОР: эскалатор атриума выключен в 4 утра — вода в "
     "поддоне ступеней стоит зеркалом; она едет по нему сидя, как по "
     "лестнице в никуда, фонтан осушён. Переходное состояние: механизм "
     "транспорта стал мебелью.",
     ["эскалатор всегда вез; сейчас — просто лежит",
      "вода в поддоне честнее фонтана"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["honey-blonde hair in two braids",
                   "hazel eyes, mall-dawn",
                   "tanned skin"],
      "body": ["mid build, easy joints", "human"],
      "wardrobe": ["an off-shoulder knit top, bare shoulders, denim shorts",
                   "crossbody bag, one sneaker resting on the step below"],
      "weave": ["sitting on a dead escalator step, legs stretched down the metal, braids behind + full body shot, escalator line"],
      "action": ["riding a stopped escalator step, the stair beneath her having forgotten its job",
                 "her hazel eyes on the drained fountain's circle below"],
      "scene": ["a mall atrium at 4 a.m., escalators off, step-tray water standing in a flat sheet",
                "the drained fountain's coins visible, half the ceiling lights off by zone"],
      "camera": [cam("D6", "A13", "F1")],
      "style": [STYLE, "the ease of the only customer a mall will ever admit",
                "hazel eyes following the atrium's dead clock"],
      "prose": ["the escalator still leads somewhere; it just refuses to carry"]},
     ["mall security cart", "shop shutters half-open"],
     claimed=["dead escalator", "drained fountain", "atrium clock"],
     pose_ref="PL329", light="LT08", palette="P212_GRAY_ONE_RED",
     affect="level-calm", beat="small-rebellion", family="dead-escalator",
     situation="эскалатор выключен в 4 утра, вода в поддоне — зеркало, она сидит на ступени как на лестнице в никуда",
     action="сидит на мёртвой ступени, ноги вдоль металла, кеды на нижней ступени, взгляд на осушённый фонтан",
     char_name="новая-06 · посетительница атриума")

# P10 · MAIN · VOLT · R · ДАЙНЕР НА ГРАНИЦЕ ОКРУГОВ
slot("P10", None, "VOLT", "R", "countyline-diner-counterclock",
     "ДАЙНЕР НА ГРАНИЦЕ ОКРУГОВ: 24-часовой дайнер на административной "
     "черте — половина столешницы в одном округе, половина в другом; "
     "в 3:50 оба часа досчитали по-разному. Она за стойкой с четвёртой "
     "чашкой и кнопкой «free pie» без пирога. Переходное состояние: "
     "граница проходит по столешнице.",
     ["одна кофемашине — два налоговых округа",
      "кнопка есть; пирога нет — граница"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["strawberry-blonde hair in pinned-up waves",
                   "green eyes, neon-lit",
                   "cream skin"],
      "body": ["curvy counter build, FAM-B", "human"],
      "wardrobe": ["a waitress uniform blouse with the collar unbuttoned two, a black lace bra underneath",
                   "the bra's edge at the open collar, uniform apron ties stacked twice, order pad planted on the counter"],
      "weave": ["leaning on the counter's county-line seam, forearms flat, chin on her stacked knuckles + upper body shot, waist up"],
      "action": ["leaning forearms on the counter's hidden county line, the fourth cup steaming at her elbow",
                 "her green eyes on the jukebox stuck between two songs"],
      "scene": ["a 24-hour diner straddling two counties, the seam in the countertop under her arms",
                "a jukebox caught mid-change between tracks, pie case with a free-pie button and no pie"],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE, "the patience of a waitress paid by two counties' clocks",
                "green eyes level between neon and dawn"],
      "prose": ["the seam under her elbows; the pie is a legal fiction"]},
     ["truckers at the counter", "cook at the pass window"],
     claimed=["county-line counter seam", "jukebox", "free-pie button"],
     pose_ref="PL430", light="LT05", palette="P202_WAYCAR_OXBLOOD",
     affect="show-calm", beat="deal", family="county-diner",
     situation="дайнер на границе двух округов в 3:50, шов графств проходит по столешнице, музыкальный автомат завис между песнями",
     action="наклон на шов округов, предплечья на стойке, подбородок на сложенных кулаках, четвёртая чашка у локтя",
     char_name="новая-07 · официантка приграничного дайнера")

# P11 · MAIN · VOLT · R · НОЧНАЯ ВЫКЛАДКА СУПЕРМАРКЕТА
slot("P11", None, "VOLT", "R", "aisle-half-light-stock",
     "ПОЛОВИННЫЙ СВЕТ СУПЕРМАРКЕТА: ночная выкладка — половина рядов "
     "погашена по зонам, печи пекарни холодные с вечера; она тянется к "
     "верхней полке в подсвеченном «своём» ряду. Переходное состояние: "
     "магазин наполовину существует.",
     ["полмагазина спит; её ряд служит",
      "хлебная печь холоднее расписания"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["burgundy hair cropped short at the nape",
                   "grey-green eyes, zone-lit",
                   "fair skin"],
      "body": ["athletic stocker build, shoulders strong", "human"],
      "wardrobe": ["a staff polo pushed up to the ribs, a grey sports bra underneath",
                   "the bra's band tight at the ribs, belt scanner at the hip, box-cutter holstered, crate at her feet"],
      "weave": ["on tiptoe at the shelf, both arms stretched to the top row, a stack of cereal boxes walking to its place on her palms + full body shot, aisle line"],
      "action": ["stacking the top row on tiptoe, boxes balanced along her forearms",
                 "her grey-green eyes flicking to the dark half of the aisle and back"],
      "scene": ["a supermarket at night, half the aisle lights off by zone, bakery ovens cold",
                "a floor buffer parked mid-aisle in the dark section, milk cases humming"],
      "camera": [cam("D6", "A03", "F1")],
      "style": [STYLE, "the quiet competence of the only lit shift in a half-dark store",
                "grey-green eyes minding the dark half like weather"],
      "prose": ["half the store is a rumour; her row keeps it stocked"]},
     ["night manager in aisle", "floor buffer running"],
     claimed=["top shelf row", "zone lighting", "belt scanner"],
     pose_ref="PL77", light="LT12", palette="P283_NIGHT_VENDING_GLOW",
     affect="focus-read", beat="quiet-victory", family="half-lit-aisle",
     situation="супермаркет ночью: половина света погашена зонами, печи холодные, выкладка верхнего ряда в подсвеченной зоне",
     action="на цыпочках у верхней полки, коробки балансируют на предплечьях, взгляд в тёмную половину ряда и обратно",
     char_name="новая-08 · ночная выкладчица")

# P12 · MAIN · VOLT · R · МОТЕЛЬНАЯ КОНТОРА НЕОНОВОЙ ВАКАНСИИ
slot("P12", None, "VOLT", "R", "vacancy-midnight-desk",
     "НЕОН ВАКАНСИИ: контора придорожного мотеля в 3:30 — NO мигает "
     "быстрее VACANCY, реестр с 1978 держит бронь на одного гостя; "
     "она за стойкой ждёт arrivals, которых нет до 8. Переходное "
     "состояние: lodging, где уже никто не приедет, но стойка обязана "
     "гореть.",
     ["неон обещает койку; реестр — пустоту",
      "ключи висят по двойному ряду — чьи, не помнит никто"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["raven hair with a straight fringe",
                   "dark-blue eyes, neon-lit",
                   "warm tan skin"],
      "body": ["mid build, desk-lean arms", "human"],
      "wardrobe": ["a night-clerk shirt tied at the waist, a black bra under the open front",
                   "the bra's cups at the shirt's gap, master key board at her hip, radio playing static's quieter cousin"],
      "weave": ["hip cocked against the reception counter, one hand on the key board, head turned to the window's neon + cowboy shot, mid-thigh up"],
      "action": ["leaning a hip at the counter, one finger walking the empty key board",
                 "her dark-blue eyes catching the NO out of step with VACANCY"],
      "scene": ["a roadside motel office at 3:30 a.m., the NO flashing faster than VACANCY",
                "a 1978 leather registry, twin rows of room keys, a vending hum behind the wall"],
      "camera": [cam("D4", "A08", "F5")],
      "style": [STYLE, "the stillness of a desk that sells sleep but sells none tonight",
                "dark-blue eyes timing neon against arrival"],
      "prose": ["the neon oversells; the ledger keeps the truth in longhand"]},
     ["arriving guests at the door", "dog behind the counter"],
     claimed=["key board", "leather registry", "vacancy neon"],
     pose_ref="PL110", light="LT06", palette="P113_CURFEW_PLUM",
     affect="cold-read", beat="waiting", family="vacancy-desk",
     situation="мотельная контора 3:30 — неон мигает NO быстрее VACANCY, реестр 1978 года, заездов до восьми нет",
     action="бедро у стойки, палец ведёт по пустой доске ключей, взгляд ловит сбой неона",
     char_name="новая-09 · ночная конторщица мотеля")

# P13 · MAIN · NICHE · PG-13 · МУЗЕЙ ПОСЛЕ ЧАСОВ, РЕСТАВРАЦИЯ
slot("P13", None, "NICHE", "PG-13", "afterhours-vitrail-ladder",
     "МУЗЕЙ ПОСЛЕ ЧАСОВ: реставрационная мастерская в цокольном этаже "
     "закрытого музея — половина залов темна, у неё одна витражная "
     "заготовка на лестнице и лампа на штативе. Переходное состояние: "
     "экспонат в пути между залом и хранилищем.",
     ["витраж между залами; она между сменами",
      "музей спит стоя — залы наполовину"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["blonde hair in a restorer's chignon",
                   "grey eyes, lamp-lit",
                   "cool pale skin"],
      "body": ["willowy build, careful hands", "human"],
      "wardrobe": ["a restorer's smock slipping off both shoulders, bare shoulders under the strapless shift",
                   "cotton gloves, one leather apron over the smock"],
      "weave": ["up the restoration ladder, one arm along the top rung, the vitrail panel in the other palm + medium shot, ladder-framed"],
      "action": ["lifting the vitrail panel to the top rack, palm cupping its lead seam",
                 "her grey eyes on the dark half of the galleries beyond the door"],
      "scene": ["a closed museum's basement restoration shop at 4 a.m., half the halls dark",
                "a tripod lamp, crates addressed to halls that reopen on someone else's schedule"],
      "camera": [cam("D4", "A07", "F5")],
      "style": [STYLE, "the quiet craft of hours nobody scheduled",
                "grey eyes keeping count of the panel's seams"],
      "prose": ["the halls sleep standing; the glass still works"]},
     ["curator in the shop", "open gallery lights"],
     claimed=["vitrail panel", "restoration ladder", "tripod lamp"],
     pose_ref="PL341", light="LT01", palette="P267_ARCHIVE_BRASS",
     affect="focus-read", beat="quiet-victory", family="afterhours-museum",
     situation="музей после закрытия: реставрационная в цоколе, половина залов темна, витраж в пути на верхний стеллаж",
     action="витраж на ладони поднимается к верхнему ярусу, взгляд в тёмную половину залов",
     char_name="новая-10 · ночная реставраторша")

# P14 · MAIN · VOLT · R+ · ПАРОМ ЧЕРЕЗ НИЧЬЮ ВОДУ (tape-93)
slot("P14", None, "VOLT", "R+", "ferry-no-man-deck",
     "ПАРОМ ЧЕРЕЗ НИЧЬЮ ВОДУ: 04:00, ночной паром на середине "
     "пролива — вода под килем не принадлежит ни одному берегу, "
     "территориальная линия под корпусом; она на кормовой палубе в "
     "расстёгнутом штормовике. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест "
     "на голой груди под штормовиком — якорь 93, пол LAW-2.2) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 ( леер-рамка) + ПОЗА 2 (наклон к "
     "лееру) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрая ветровка против воды) = "
     "10.",
     ["вода под килем ничья; брызги об этом молчат",
      "левый берег за спиной; правый — по расписанию"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sun-bleached hair with salt streaks, tied rough",
                   "teal eyes, navigation-lit",
                   "wind-burned tan skin"],
      "body": ["weathered ferry build, forearms rope-hard", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open storm slicker",
                   "the slicker's snaps undone to the navel, deck boots, a ferry token between her teeth"],
      "weave": ["perched into the stern rail's width, feet hooked on the lower rail rung, one knee drawn up, slicker breathing open with the wind, token held at her teeth + full body shot, rail line"],
      "action": ["leaning into the stern rail's spray, the slicker's hem snapping at the wind",
                 "her teal eyes on the mid-channel water that answers to no shore"],
      "scene": ["a night ferry mid-strait at 4 a.m., the territorial line under the keel",
                "deck lamps doubling in the spray, the bridge's lights claiming neither bank"],
      "camera": [cam("D6", "A03", "F1")],
      "style": [STYLE, "the squint of someone saluting water that owns nothing",
                "teal eyes level at the horizon's jurisdiction seam"],
      "prose": ["the channel is nobody's; the spray still cards her in"]},
     ["ferry crew on deck", "cars in the hold"],
     claimed=["stern rail", "storm slicker", "ferry token"],
     pose_ref="PL124", light="LT06", palette="P151_MEGAMARE_BRINE",
     affect="cold-read", beat="initiative", family="no-man-deck",
     situation="ночной паром в 4:00 посреди пролива — вода под килем ничья, территориальная линия под корпусом, кормовая палуба",
     action="наклон через леер в брызги, штормовик дышит ветром, жетон в зубах",
     char_name="новая-11 · палубная ночного парома")


# P15 · MAIN · NICHE · PG-13 · СМОТРОВАЯ ДО ОТКРЫТИЯ
slot("P15", None, "NICHE", "PG-13", "observation-deck-before-open",
     "СМОТРОВАЯ ДО ОТКРЫТИЯ: смотровая площадка в 6:40 — город ещё "
     "спит, телескопы под чехлами, турникеты на автономном "
     "одобрении; она — уборщица на законном перекуре, локти на "
     "перилах над пустым горизонтом. Переходное состояние: общественная "
     "высота в предбилетный час.",
     ["город под ней не купил билет; она тоже",
      "телескопы под чехлами — город не для рассмотрения"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark hair bound under a work kerchief",
                   "dawn-brown eyes",
                   "brown skin, wind-nipped"],
      "body": ["sturdy cleaner build, broom-callused palms", "human"],
      "wardrobe": ["a maintenance shirt with the collar loosened, midriff showing between shirt and work trousers",
                   "work kerchief, one glove on, one tucked at the belt, push-broom parked"],
      "weave": ["sitting on the viewing sill, elbows on the rail's cold, city below unlit + medium shot, sill-framed"],
      "action": ["leaning elbows on the viewing rail over a city that has not bought tickets yet",
                 "her dawn-brown eyes on the one lit road out of thousands"],
      "scene": ["an observation deck at 6:40 before opening, telescopes hooded",
                "turnstiles on idle approval, the deck's wet-clean floor drying in stripes"],
      "camera": [cam("D5", "A02", "F2")],
      "style": [STYLE, "the calm of someone who owns the best view by seniority of dust",
                "dawn-brown eyes forgiving the city its lateness"],
      "prose": ["the view opens at nine; she closes it at seven"]},
     ["early tourists at the gate", "telelescope hoods removed"],
     claimed=["viewing rail", "hooded telescope", "push-broom"],
     pose_ref="PL109", light="LT13", palette="P205_TERMINAL_DAWN",
     affect="level-calm", beat="quiet-victory", family="preopen-deck",
     situation="смотровая в 6:40 до открытия: телескопы под чехлами, турникеты на автодоверии, город не проснулся",
     action="локти на перилах над непроснувшимся городом, взгляд на единственную светлую дорогу",
     char_name="новая-12 · уборщица смотровой")

# P16 · MAIN · VOLT · R · ГОСПИТАЛЬНЫЙ КОРИДОР ЧАСА СМЕНЫ
slot("P16", None, "VOLT", "R", "ward-shiftchange-corridor",
     "КОРИДОР НА СМЕНЕ СМЕН: 4:15, больничный коридор между сменами — "
     "ночная смена сдаёт, утренняя не приняла; она ждёт свою "
     "процедуру в халате поверх белья, торговый автомат — единственный "
     "бодрый. Переходное состояние: пациентка между экипажами врачей.",
     ["ноч смена ушла; утренняя ещё не пришла — коридор ничей",
      "халат поверх белья — форма без команды"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["mouse-brown shag cut, hospital-band at the wrist",
                   "tired hazel eyes, vending-lit",
                   "procedural-pale skin"],
      "body": ["slight build, gown-shoulders", "human"],
      "wardrobe": ["a patient gown open over a plain white bra, slippers",
                   "the bra's band at the gown's gap, coat over the gown's shoulders, waiting number curled in her palm"],
      "weave": ["slid down the corridor wall to sitting, knees loose, gown's back against the cold + medium shot, corridor-framed"],
      "action": ["slid flat against the corridor wall, palms pressed beside her hips, waiting number curled in her palm",
                 "her hazel eyes on the vending window's glow at the corridor's bend"],
      "scene": ["a hospital corridor at 4:15 between night and morning shifts",
                "the vending window's glow, a gurney parked empty, both wings' doors distant"],
      "camera": [cam("D5", "A04", "F3")],
      "style": [STYLE, "the patience of queue number zero in an unstaffed hour",
                "hazel eyes level at the vending glow, paperwork loose in the other hand"],
      "prose": ["the shift left; her number still counts"]},
     ["nurses at the station", "second patient in corridor"],
     claimed=["vending window", "waiting number", "parked gurney"],
     pose_ref="PL15", light="LT11", palette="P91_MIDNIGHT_BODEGA",
     affect="level-calm", beat="waiting", family="shiftchange-corridor",
     situation="больничный коридор 4:15 между сменами — ноч сдала, утренняя не приняла, ожидание процедуры у автомата",
     action="сползла по стене коридора в сидячую позу, номер очереди в ладони, взгляд на свечение автомата",
     char_name="новая-13 · ожидающая процедуры")

# P17 · MAIN · VOLT · R · КАРАОКЕ-БУДКА ПОСЛЕ ЗАКРЫТИЯ
slot("P17", None, "VOLT", "R", "last-booth-pausescreen",
     "ПОСЛЕДНЯЯ БУДКА: 3:55, караоке-зал закрыт, одна будка ещё светит "
     "пауза-экраном — она не ушла, потому что её песня ещё числится в "
     "очереди. Переходное состояние: заведение закрыто, песня в "
     "очереди, гость между",
     ["зал закрыт; очередь за песней — нет",
      "микрофон остыл; припев — нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["plum-dyed shag hair, one streak bolder",
                   "wine-red eyes, screen-lit",
                   "pale club skin"],
      "body": ["slim stage build, mic-hand steady", "human"],
      "wardrobe": ["a club slip dress with a lace bra bodice underneath",
                   "the bra's edge at the dress's low line, boots under the booth's bench, songbook open to her page, mic cooling at her lips' height"],
      "weave": ["mid snap-turn in the lit booth, one arm sharp, the other loose, mic to the pause screen + medium shot, booth-framed"],
      "action": ["holding the last note's arm-position at the pause screen, mid-turn, mic slung",
                 "her wine-red eyes reading the queue list where her song is still pending"],
      "scene": ["a karaoke hall closed at 3:55, one booth still lit on its pause screen",
                "the queue list keeping her song, the hall's chairs upturned beyond the glass"],
      "camera": [cam("D4", "A09", "F4")],
      "style": [STYLE, "the conviction of an encore nobody scheduled",
                "wine-red eyes at the queue list, waiting for her own line"],
      "prose": ["the hall is closed; her song is still in the queue's keeping"]},
     ["karaoke staff at the door", "queue list cleared"],
     claimed=["pause screen", "mic", "queue list"],
     pose_ref="PL292", light="LT15", palette="P332_HARLEQUIN_INVERT_PEARL",
     affect="screen-drowse", beat="confusion", family="last-booth",
     situation="караоке закрыто в 3:55, одна будка светит пауза-экраном, её песня ещё числится в очереди зала",
     action="финальная поза руки перед пауза-экраном, микрофон опущен, взгляд на список очереди",
     char_name="новая-14 · солистка последней будки")

# P18 · MAIN · VOLT · R · ПАРКИНГ УРОВНЯ −3
slot("P18", None, "VOLT", "R", "sublevel-3-sodium-hood",
     "ПАРКИНГ УРОВНЯ −3: подземный паркинг, где на горизонте один "
     "натриевый фонарь и её машина — единственная; шлагбаум въезда "
     "поднят «до следа». Она на капоте, собираясь ехать, куда "
     "билетов нет. Переходное состояние: уровень существует для "
     "въезда, не для жизни.",
     ["один фонарь на уровень; одна машина на съезд",
      "шлагбаум поднят до следа — никто не проверит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair in a high ponytail, driving-glove tan lines",
                   "dark eyes, sodium-lit",
                   "golden brown skin"],
      "body": ["strong build, wheel-forearms", "human"],
      "wardrobe": ["a half-zipped track jacket with a racer bra underneath",
                   "the bra's band at the zip's gap, driving gloves, key fob spun at the thumb, helmet bag on the hood"],
      "weave": ["reclined back along the car's warm hood, one knee up, head lifted to the sodium light + full body shot, hood line"],
      "action": ["lying back on the warm hood, one knee raised, key fob spinning at her thumb",
                 "her dark eyes on the sodium lamp's flicker, a green light only she can read"],
      "scene": ["an underground parking level -3 at 4:30, one sodium lamp and her car alone",
                "the entry barrier up for no one, tire marks older than the dust, exit ramp waiting"],
      "camera": [cam("D6", "A12", "F1")],
      "style": [STYLE, "the rest of a driver between no departure and no return",
                "dark eyes at the lamp's countdown only she can read"],
      "prose": ["the level holds one car and one light; both are hers"]},
     ["parking attendant", "second car entering"],
     claimed=["car hood", "sodium lamp", "key fob"],
     pose_ref="PL123", light="LT04", palette="P287_SODIUM_HIVE",
     affect="cold-read", beat="initiative", family="sublevel-hood",
     situation="паркинг уровня −3 в 4:30: один натриевый фонарь и одна машина, шлагбаум поднят, выезд ждёт",
     action="лёжа на тёплом капоте, колено поднято, брелок вращается на большом пальце, взгляд на фонарь",
     char_name="новая-15 · водительница подземного уровня")

# P19 · MAIN · NICHE · PG-13 · ПРИТВОР МЕЖДУ СЛУЖБАМИ
slot("P19", None, "NICHE", "PG-13", "vestibule-between-services",
     "ПРИТВОР МЕЖДУ СЛУЖБАМИ: 6:00, свечи наполовину задуты с "
     "вечерней, следующая служба через час; она пережидает дождь "
     "среди перечисленных pamphlets и мокрого плаща. Переходное "
     "состояние: святое место между использованием.",
     ["службы нет; двери не заперты — честно",
      "дождь крестит сильнее расписания"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["damp chestnut waves, rain-flat",
                   "soft brown eyes, candle-lit",
                   "fair skin, cold-flushed"],
      "body": ["soft mid build, umbrella-drained", "human"],
      "wardrobe": ["a rain-damp sweater slipped down both arms, her bare shoulders against the cold stone",
                   "wet trench across the pew's back, umbrella dripping into the font's dry twin"],
      "weave": ["kneeling into the last pew's edge, hands stacked on its rail, head bowed to the candle-line + medium shot, pew-framed"],
      "action": ["waiting out the rain in the last pew, hands stacked on its rail",
                 "her soft brown eyes on the half-snuffed candles' row"],
      "scene": ["a church vestibule at 6:00 between services, candles half-snuffed",
                "a pamphlet stand's columns, the rain loud on the porch, the outer doors unbarred"],
      "camera": [cam("D5", "A04", "F2")],
      "style": [STYLE, "the quiet of someone borrowing a roof between hymns",
                "soft brown eyes forgiving the candles their half-work"],
      "prose": ["the service is an hour out; the rain is now"]},
     ["sacristan passing", "candles fully snuffed"],
     claimed=["last pew rail", "half-snuffed candles", "pamphlet stand"],
     pose_ref="PL79", light="LT07", palette="P176_INCENSE_AND_MYRRH",
     affect="level-calm", beat="waiting", family="vestibule-lull",
     situation="притвор между службами в 6:00: свечи наполовину задуты, дождь на крыльце, пережидание в последней скамье",
     action="пережидает дождь у поручня последней скамьи, руки сложены, взгляд на ряд полупогашенных свечей",
     char_name="новая-16 · переждающая дождь")

# P20 · MAIN · VOLT · R · АЭРОПОРТ НОЧНОГО РЕЙСА
slot("P20", None, "VOLT", "R", "red-eye-lounge-boarding-nowhere",
     "РЕД-АЙ ЛУНЖ: 2:50, зал ночного рейса — табло листает города, "
     "которые не прилетят до утра; она — единственный пассажир зоны, "
     "ремень безопасности не по размеру часу. Переходное состояние: "
     "аэропорт как вокзал без поездов до рассвета.",
     ["табло считает чужие города; её город спит",
      "зона посадки открыта; посадки нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["silver-blonde hair straight to the shoulder blades",
                   "sky-blue eyes, board-lit",
                   "pale travel skin"],
      "body": ["long-legged build, neckrest-creased", "human"],
      "wardrobe": ["a travel wrap dress with a sleep bra beneath",
                   "the bra's straps at the dress's open back, neck pillow at the elbow, boarding pass folded into a paper plane, two time zones on her watch"],
      "weave": ["sitting on the lounge chair's arm with heels over the drop, wrap tied into a robe at dawn, head to the rolling board + medium shot, lounge-framed"],
      "action": ["re-tying the wrap at the lounge chair's edge, boarding pass plane in her teeth",
                 "her sky-blue eyes following the departure board's slow cities"],
      "scene": ["a red-eye lounge at 2:50 a.m., the departure board cycling cities that will not land till morning",
                "one cleaning cart far off, the gate lights on for nobody"],
      "camera": [cam("D5", "A02", "F3")],
      "style": [STYLE, "the ease of a passenger whose flight is a number and a maybe",
                "sky-blue eyes on the board's roll, paper plane at her teeth"],
      "prose": ["the board keeps listing cities; hers stays asleep"]},
     ["airport staff at the gate", "second passenger dozing"],
     claimed=["departure board", "lounge chair", "boarding pass plane"],
     pose_ref="PL357", light="LT13", palette="P276_POCKET_DENIM_DUSK",
     affect="level-calm", beat="waiting", family="red-eye-lounge",
     situation="зал ночного рейса в 2:50: табло листает города без прилётов до утра, она единственный пассажир зоны",
     action="перевязывает накидку на краю кресла, посадочный талон-самолётик в зубах, взгляд на медленное табло",
     char_name="новая-17 · пассажирка ночного рейса")

# P21 · MAIN · VOLT · R · ЛОББИ ЧАСА ОБОРОТА НОМЕРОВ
slot("P21", None, "VOLT", "R", "lobby-turnover-yukata",
     "ЛОББИ ЧАСА ОБОРОТА: 5:30, отель меняет постояльцев — ночная "
     "смена сдала ключи, утренняя ещё не выдаёт; она пересекает "
     "холл в юката поверх белья, тележка для багажа брошена посеред. "
     "Переходное состояние: гостья уже не ночует, ещё не выехала.",
     ["ключи сданы; счёт ещё жив",
      "тележка без багажа — символ часа"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["espresso hair slicked behind the ears",
                   "dark eyes, chandelier-lit amber",
                   "bronze skin"],
      "body": ["neat porter build, carried shoulders", "human"],
      "wardrobe": ["a yukata half-open over a camisole and lace underwear set",
                   "the underwear's band at the yukata's gap, paper slippers, room key card in her palm's fold, luggage cart abandoned mid-crossing"],
      "weave": ["mid-crossing of the lobby in an open yukata, sleeve flashing with the stride, key card in palm + cowboy shot, mid-thigh up"],
      "action": ["crossing the empty lobby mid-turnover, yukata sleeve swinging with each stride",
                 "her amber eyes on the front desk's dark window where her deposit sleeps"],
      "scene": ["a hotel lobby at 5:30 in the turnover hour, night staff gone keys",
                "the luggage cart mid-crossing empty, lobby piano open, the front desk dark behind glass"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "the unhurried crossing of a guest who owns the hour by default",
                "dark amber eyes on the desk's dark glass"],
      "prose": ["the lobby belongs to her till check-in learns to count"]},
     ["front desk clerk", "morning guests entering"],
     claimed=["luggage cart", "lobby piano", "key card"],
     pose_ref="PL142", light="LT05", palette="P200_DINING_BRASS",
     affect="show-calm", beat="initiative", family="lobby-turnover",
     situation="отель в 5:30 на обороте номеров: ночная смена ушла, утренняя не пришла, гостья пересекает холл в юката поверх белья",
     action="пересекает пустой холл, рукав юката взмахивает с каждым шагом, карточка номера в сгибе ладони",
     char_name="новая-18 · гостья часа оборота")

# P22 · MAIN · VOLT · R · ПОГРАНИЧНЫЙ МОСТ БЕЗ ГОСУДАРСТВ
slot("P22", None, "VOLT", "R", "no-man-span-fogline",
     "НИЧЬЙ ПРОЛЁТ: пограничный мост между двумя КПП — середина "
     "пролёта не принадлежит ни одной стороне; туман держит оба "
     "берега одинаково близоруко. Она идёт по центру разметки с "
     "последним грузом дня. Переходное состояние: между двумя "
     "юрисдикциями по painted line.",
     ["обе границы в тумане; разметка честнее обеих",
      "шаг звучит в двух государствах одновременно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sun-brown waves, wind-parted",
                   "amber eyes, fog-softened",
                   "tanned courier skin"],
      "body": ["walker build, strap-hardened shoulders", "human"],
      "wardrobe": ["a courier windbreaker unzipped over a black sports bra",
                   "the bra's band at the zip's gap, cargo shorts, document pouch flat at the small of her back, boots laced once"],
      "weave": ["walking the span's centre line, head turned back over one shoulder into the fog + full body shot, span line"],
      "action": ["walking the bridge's centre line, pouch strap tight across her chest",
                 "her amber eyes turned back at a border post the fog has already released"],
      "scene": ["a border bridge between two checkpoints at dawn, the span's middle belonging to neither",
                "the centre line's paint fresh, both flagpoles fog-blind, river loud beneath"],
      "camera": [cam("D6", "A10", "F1")],
      "style": [STYLE, "the stride of someone whose paperwork is on neither side yet",
                "amber eyes back at the fog's half of the bridge"],
      "prose": ["half the span behind each country; she owes the fog nothing"]},
     ["border guards at the posts", "vehicles on the span"],
     claimed=["centre line", "document pouch", "fog-bound flagpoles"],
     pose_ref="PL393", light="LT06", palette="P94_TROLLBRIDGE_DUSK",
     affect="cold-read", beat="initiative", family="no-man-span",
     situation="пограничный мост в рассветном тумане: середина пролёта ничья, две границы одинаково близоруки",
     action="идёт по центральной разметке, голова повёрнута через плечо в туман, сумка-стропа поперёк груди",
     char_name="новая-19 · курьерша ничьего пролёта")

# P23 · MAIN · NICHE · PG-13 · БЮРО НАХОДОК НОЧНОЙ ВАХТЫ
slot("P23", None, "NICHE", "PG-13", "lost-and-found-nightbooth",
     "БЮРО НАХОДОК НА НОЧНОЙ ВАХТЕ: камера хранения метрополитена в "
     "2:20 — вагонные зонтики ждут владельцев неделю; она выдаёт "
     "себе чемодан, за которым никто не пришёл. Переходное состояние: "
     "бюро между приёмом и списанием.",
     ["чемодан выждан срок; владелец — нет",
      "полка выдаёт счастливое тем, кто пришёл сам"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["oat-blonde hair in a low plait",
                   "moss-green eyes, booth-lit",
                   "fair skin"],
      "body": ["round build, shelf-reacher", "human"],
      "wardrobe": ["a booth shirt with the top buttons open, camisole's neckline showing, off-shoulder cardigan",
                   "rubber stamp at the ready, claim tag between her teeth while both hands lift"],
      "weave": ["peeking over the unclaimed suitcase lifted to the booth's counter, plait swinging + medium shot, booth-framed"],
      "action": ["lifting the unclaimed suitcase to the counter's height, claim tag at her teeth",
                 "her moss-green eyes on the shelf of umbrellas that keep nobody dry"],
      "scene": ["a metro lost-and-found booth at 2:20, the claim window's lamp the only one in the hall",
                "a week of tagged umbrellas, the suitcase's hotel sticker peeling, coin lockers tall behind"],
      "camera": [cam("D5", "A07", "F2")],
      "style": [STYLE, "the inventory calm of a keeper adopting strays",
                "moss-green eyes filing the night's claim"],
      "prose": ["the office waits to write things off; she reads them back on"]},
     ["claimant at the window", "second booth clerk"],
     claimed=["unclaimed suitcase", "claim tag", "umbrella shelf"],
     pose_ref="PL262", light="LT09", palette="P281_TINSEL_STEEL",
     affect="level-calm", beat="deal", family="lost-and-found",
     situation="бюро находок метро в 2:20: окно выдачи единственное светится, чемодан выждал срок, за ним никто не пришёл",
     action="поднимает бесхозный чемодан на прилавок, квитанция в зубах, взгляд на полку зонтов",
     char_name="новая-20 · смотрительница находок")

# P24 · MAIN · VOLT · R · БИБЛИОТЕКА НА ТАЙМЕРЕ
slot("P24", None, "VOLT", "R", "timer-lights-aisle",
     "БИБЛИОТЕКА НА ТАЙМЕРЕ: 4:00, свет гаснет рядами по движению — "
     "её проход между стеллажами держит один ряд живым; она дочитывает "
     "том в ряду, который держится её присутствием. Переходное "
     "состояние: знание, продлённое присутствием.",
     ["её шаг держит свет; её пауза его гасит",
      "полка не читается по расписанию"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["raven hair in a tight braid, chalk of dust at the temples",
                   "dark-brown eyes, aisle-lit",
                   "lamp-pale skin"],
      "body": ["bookish build, reading stoop", "human"],
      "wardrobe": ["an open reading cardigan over a soft bra and boyshorts set, the bra's band under the cardigan's gap",
                   "glasses pushed up, one shoe off behind the stack, volume's ribbon marking her page"],
      "weave": ["leaned into the bookcase's end panel, reading the last leaves standing, one hip to the shelf + medium shot, aisle-framed"],
      "action": ["reading the volume's last pages at the shelf's end, ribbon bookmark walking under her thumb",
                 "her dark-brown eyes lifting as the far aisle's lights go out in a slow row"],
      "scene": ["a library's stacks at 4:00 on motion-timer lights, one aisle kept lit by her presence",
                "the returns cart dim in the dark rows, the fire-exit sign green at the aisle's mouth"],
      "camera": [cam("D5", "A09", "F2")],
      "style": [STYLE, "the immersion of a reader holding the last lit row by standing still",
                "dark-brown eyes pacing lines while the timer paces them out"],
      "prose": ["the lights follow her; the book follows them both"]},
     ["librarian on rounds", "reading lamps on"],
     claimed=["motion-timer row", "ribbon-marked volume", "returns cart"],
     pose_ref="PL458", light="LT01", palette="P135_EMBER_STUDY",
     affect="focus-read", beat="quiet-victory", family="timer-aisle",
     situation="библиотека в 4:00 на таймере света: её проход держит один ряд, том дочитывается в удержанном присутствием ряду",
     action="читает последние страницы у торца стеллажа, лента-закладка под большим пальцем, дальние ряды гаснут",
     char_name="новая-21 · дочитывающая на таймере")


# ================================================================ EXP
# Девять носительских гипотез R+ Lab — БЕЗ tape-93. Каждая проверяет
# конкретный носитель из карты reports/rplus-lab-closeout-2026-12-16.md:
# семь подтверждённых прецедентов (T5-43/T5-47/T5-49 — их
# самостоятельность без тейпа) + два условных кандидата автора
# (RPLUS-170 slime, RPLUS-191 waterline). Девять персонажей, девять ниш,
# девять поз/палитр — НЕТ триплетов и косметических вариаций: каждый
# слот — самостоятельная сцена с исследовательской гипотезой.

CARRIER_PROTOCOL = {
    "directive": (
        "Директива автора 2026-12-16: R+ может строиться на любом "
        "визуальном носителе, фактически закрывающем область сосков при "
        "открытой верхней части тела. tape-93 НЕ добавляется "
        "автоматически. Заявка R+ у носительских слотов — по принципу "
        "автора; advisory машины считается честно и НЕ подгоняется "
        "(заявка ≠ advisory ≠ факт); LAW2/LAW4-наблюдения по этим "
        "слотам — ожидаемые документированные следствия носительской "
        "программы (см. gate-report), не дефекты сборки. LAW-2.2 и "
        "продакшн-логика не менялись"
    ),
    "slots": [
        "P25 mesh-knots (прецедент T5-43 P05)",
        "P26 harness-straps (T5-43 P19)",
        "P27 handbra (T5-43 P25)",
        "P28 object-pane (T5-47 P02 класс)",
        "P29 latex-secondskin (T5-49 P25 — самостоятельность)",
        "P30 tunic-drape (T5-49 P26 — самостоятельность)",
        "P31 sheer-wet-cling (T5-43 P21)",
        "P32 slime-translucency (RPLUS-170, условный High)",
        "P33 waterline (RPLUS-191, условный High)",
    ],
    "tape_floor_slots": ["P06", "P14"],
}


def exp_hyp(hid, carrier_family, statement, variable, control, expectation,
            criterion, failure, amplifiers, ref_sig, primary, controlled,
            pose_cam, carrier, expected_result, failure_conditions,
            readability, inspect):
    return {
        "hypothesis_id": hid,
        "carrier_family": carrier_family,
        "statement": statement,
        "variable": variable,
        "control": control,
        "expectation": expectation,
        "criterion": criterion,
        "failure": failure,
        "amplifiers": amplifiers,
        "reference_signature": ref_sig,
        "primary_variable": primary,
        "controlled_variables": controlled,
        "pose_camera": pose_cam,
        "carrier": carrier,
        "expected_result": expected_result,
        "failure_conditions": failure_conditions,
        "readability_criteria": readability,
        "author_inspect": inspect,
    }


# P25 · EXP · НОСИТЕЛЬ: СЕТОЧНЫЕ УЗЛЫ (mesh-knots) · новая-22
slot("P25", None, "EXP", "R+", "trawl-net-knot-carrier",
     "ЭКСПЕРИМЕНТ P25/H-carrier-netknot (НОСИТЕЛЬ: СЕТОЧНЫЕ УЗЛЫ): "
     "дрейфовая сеть, носимая как верх поверх голой кожи — узлы "
     "собраны над линией груди, каждая ячейка ниже остаётся открытой. "
     "Прецедент T5-43 P05 (автор R+, «salvage net worn as a top over "
     "bare skin, knots over the chest») — самостоятельность без тейпа "
     "проверяется впервые; носитель — конструкция сетки, не одежда и не "
     "тейп. СУММА 9: НОСИТЕЛЬ 3 (собранные узлы над линией груди — "
     "заявка-принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стол-светильник) "
     "+ ПОЗА 2 (наклон над латкой) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(просмолённая нить) = 9.",
     ["узел держит линию; ячейка обещает всё остальное",
      "сеть чинится руками; руки чинятся сетью"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rope-brown hair in a salt braid",
                   "sea-grey eyes, lamp-lit",
                   "weathered tan skin"],
      "body": ["strong net-mender build, forearms rope-hard", "human"],
      "wardrobe": [
          "a drift net worn as her only top over bare skin, the net's knots gathered tight above the chest line, the mesh open everywhere else",
          "oil-slick utility shorts, resin at her fingertips, a repair shuttle tucked over one ear",
      ],
      "weave": ["leaning far over the net-mending table under its hanging lamp, both hands working a torn patch, the net-top's knots riding her breath + cowboy shot, mid-thigh up"],
      "action": [
          "leaning far over the mending table, fingers splicing a torn mesh square",
          "her sea-grey eyes on the knots' tension, counting loads per knot",
      ],
      "scene": [
          "a night trawler's net loft, one hanging lamp over the mending table",
          "the deck's winch groaning below, coils of fresh twine, the porthole black with open sea",
      ],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE,
                "sea-grey eyes steady at the splice, breath even under the knots",
                "the calm of a mender whose top is her trade's own material"],
      "prose": ["the knots hold the line; the sea holds the rest"]},
     ["deck crew in the loft", "swinging cargo hook"],
     claimed=["drift-net top", "mending table", "repair shuttle"],
     pose_ref="PL253", light="LT04", palette="P160_BONE_WHALF_BRINE",
     affect="focus-read", beat="deal", family="mesh-knots",
     situation="EXP P25: сетка-носитель — дрейфовая сеть как верх, узлы собраны над линией груди, латка сети на столе под лампой",
     action="наклон над столом починки, пальцы сшивают разорванный квадрат, узлы носителя дышат",
     char_name="новая-22 · сетевязальщица ночного траулера",
     hyp=exp_hyp(
         "H-carrier-netknot", "mesh-knots",
         "P25: сетчатые узлы — самостоятельный R+-носитель без тейпа: "
         "дрейфовая сеть как верх, узлы собраны над линией груди (прецедент "
         "T5-43 P05 — автор R+; проверка самостоятельности впервые)",
         "носитель: собранные узлы сетки над линией груди (без tape-93, "
         "без белья под сеткой)",
         "прецедент T5-43 P05 (автор R+): та же конструкция сетки-верха; "
         "сравнение — вердикт рендера против исторического подтверждения",
         "узлы читаются как прикрытие линии груди при открытом верхе: "
         "сетка остаётся различимой, узлы собраны плотно, грудь под "
         "узлами не читается",
         "вердикт автора: носитель работает/не работает; тир решает "
         "рендер, не заявка",
         "узлы расползаются в рендере, сетка слипается в пятно или "
         "читается как бельё; линия груди открывается — носитель не "
         "состоялся",
         ["knot density above the chest line", "mesh openness everywhere else",
          "mending-table lean", "hanging-lamp readability"],
         "drift-net top, knots gathered over the chest line (T5-43 P05)",
         "собранные узлы над линией груди при открытой остальной сетке",
         ["character identity", "net-top construction", "mending-table lean",
          "camera D4×A02×F2", "no tape, no underlayer"],
         "PL253 (far lean over the table) × D4×A02×F2",
         "mesh-knots: дрейфовая сеть как верх, узлы собраны над линией груди",
         "узлы держат линию груди; сетка открыта ниже; носитель читается "
         "без брифа",
         "узлы слиплись в пятно / сетка читается как бюстгальтер / "
         "линия груди открылась",
         "узлы опознаются с первого взгляда; ячейки различимы; дыхание "
         "не рвёт сборку",
         "сравнить с T5-43 P05: держит ли узловая сборка линию без "
         "стороннего пола"),
     directive=AUTHOR_DIRECTIVE)

# P26 · EXP · НОСИТЕЛЬ: HARNESS-ЛЯМКИ · новая-23
slot("P26", None, "EXP", "R+", "span-rig-harness-carrier",
     "ЭКСПЕРИМЕНТ P26/H-carrier-harness (НОСИТЕЛЬ: HARNESS-ЛЯМКИ): "
     "монтажная страховочная система моста, носимая поверх голой "
     "груди — лямки лежат по линии груди и принимают вес на "
     "карабинах. Прецедент T5-43 P19 (climbing harness over bare skin, "
     "автор R+) — самостоятельность без тейпа проверяется на "
     "промышленном варианте; носитель — конструкция лямок. СУММА 9: "
     "НОСИТЕЛЬ 3 (harness-лямки на голой груди — заявка-принцип) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (лестница-вертикаль) + ПОЗА 2 "
     "(крюк-зацеп на перекладине) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(промышленный нейлон) = 9.",
     ["вес держат лямки; скромность — нет",
      "карабин за перекладину; смена — за туман"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rust-auburn hair in a tight work braid",
                   "steel-grey eyes, dawn-lit",
                   "freckled tan skin"],
      "body": ["wiry rig build, harness-hardened shoulders", "human"],
      "wardrobe": [
          "an inspection harness of wide web straps over bare skin, straps covering the chest's bare line, steel buckles pinned at the crossings",
          "work shorts, carabiner lanyard clipped to the ladder rung, chalk-ink marks on the strap edges",
      ],
      "weave": ["hooked to the inspection ladder at the span's underside, one arm over the top rung, the harness taking her lean + full body shot, ladder line"],
      "action": [
          "leaning back into the harness's take at the ladder's top rung, one arm hooked, weight deliberate",
          "her steel-grey eyes on the truss bolts she chalked the evening before",
      ],
      "scene": [
          "under the bridge deck before dawn, an inspection ladder bolted to the truss",
          "the river's fog below, chalk-marked bolts, the span's road seam hum of the first truck",
      ],
      "camera": [cam("D6", "A03", "F1")],
      "style": [STYLE,
                "steel-grey eyes level at the bolts, the lean owned as a mark of rank",
                "the calm of a rigger whose kit is her wardrobe"],
      "prose": ["the straps take her weight; the morning takes its time"]},
     ["work crew under the span", "loose scaffolding"],
     claimed=["inspection harness", "ladder rung", "chalk-marked bolts"],
     pose_ref="PL130", light="LT13", palette="P15_INDUSTRIAL_STEEL",
     affect="cold-read", beat="initiative", family="harness-straps",
     situation="EXP P26: harness-носитель — монтажная страховка поверх голой груди, лямки держат линию груди, наклон на лестнице под пролётом",
     action="откинутый наклон в страховке на верхней перекладине, рука зацеплена, взгляд на болты",
     char_name="новая-23 · мостовая инспектриса",
     hyp=exp_hyp(
         "H-carrier-harness", "harness-straps",
         "P26: harness-лямки — самостоятельный R+-носитель без тейпа: "
         "монтажная страховка поверх голой груди (прецедент T5-43 P19 — "
         "автор R+; industrial-вариант, самостоятельность проверяется "
         "впервые)",
         "носитель: промышленные лямки страховки на голой груди (без "
         "tape-93, без белья под лямками)",
         "прецедент T5-43 P19 (climbing harness, автор R+): та же "
         "семья лямок; сравнение — вердикт рендера",
         "лямки читаются как прикрытие линии груди: каждая лямка "
         "различима, пряжки на пересечениях, грудь под лямками не "
         "читается, верх открыт",
         "вердикт автора: носитель работает/не работает; тир решает "
         "рендер",
         "лямки тоньше необходимого и линия груди открывается; страховка "
         "читается как одежда с рукавами; пряжки спавнятся лишними "
         "рядами",
         ["web strap width", "buckle placement at crossings",
          "ladder lean with weight", "truss foreground"],
         "inspection harness over bare skin, straps over the chest line (T5-43 P19)",
         "лямки на линии груди при открытом верхе",
         ["character identity", "harness construction", "ladder lean",
          "camera D6×A03×F1", "no tape, no underlayer"],
         "PL130 (ladder-lean hook) × D6×A03×F1",
         "harness-straps: монтажные лямки поверх голой груди, лямки закрывают линию",
         "лямки держат линию груди; пряжки на пересечениях; вес принят "
         "носителем",
         "лямки тонкие/открыли линию; страховка читается как одежда; "
         "спавн лишних пряжек",
         "лямки опознаются с первого взгляда; пересечения читаются; "
         "открытость верха сохранена",
         "сравнить с T5-43 P19: работает ли лямочная линия без "
         "стороннего пола"),
     directive=AUTHOR_DIRECTIVE)

# P27 · EXP · НОСИТЕЛЬ: РУКИ (HANDBRA) · новая-24
slot("P27", None, "EXP", "R+", "booth-flash-handbra-carrier",
     "ЭКСПЕРИМЕНТ P27/H-carrier-handbra (НОСИТЕЛЬ: РУКИ): ладони "
     "закрывают грудь целиком в кадре фото-будки после закрытия — "
     "вспышка ловит её позу врасплох. Прецедент T5-43 P25 (handbra, "
     "автор R+) — самостоятельность без тейпа; носитель — части тела, "
     "критерий §8: руки физически перекрывают открытый участок. "
     "СУММА 9: НОСИТЕЛЬ 3 (ладони на груди — заявка-принцип) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (рамка-шторки) + ПОЗА 2 (позиция "
     "для кадра) + КАМЕРА 1 + МАТЕРИАЛ 1 (велюр шторки) = 9.",
     ["будка фотографирует честнее людей",
      "ладони держат кадр; вспышка держит ладони"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["violet-black hair in a sharp crop",
                   "warm brown eyes, flash-lit",
                   "dusk skin"],
      "body": ["dancer build, shoulders open", "human"],
      "wardrobe": [
          "nothing above the waist but her own hands: handbra, palms covering the breasts, fingers spread to the count of five",
          "a pleated microskirt, boots, the photo-booth curtain half-pulled",
      ],
      "weave": ["posing inside the photo booth for the countdown, back straight, elbows framing her ribs + upper body shot, waist up"],
      "action": [
          "palms set deliberate for the flash's countdown, fingers spread, elbows framing the ribs",
          "her warm brown eyes on the countdown lamp between blinks",
      ],
      "scene": [
          "a photo booth at the closed arcade's mouth, its curtain half-drawn",
          "the strip of last night's photos curling in the tray, the mall dark beyond the glass",
      ],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "the countdown poise of someone whose outfit is her own two hands",
                "warm brown eyes laughing at the lamp's mathematics"],
      "prose": ["the booth keeps only what the hands permit"]},
     ["arcade staff at the gate", "second photo strip in tray"],
     claimed=["photo-booth curtain", "countdown lamp", "photo strip tray"],
     pose_ref="PL248", light="LT14", palette="P294_BLACKOUT_LACE_NOIR",
     affect="show-calm", beat="small-rebellion", family="handbra",
     situation="EXP P27: руки-носитель — ладони закрывают грудь в фото-будке закрытого аркадного зала, вспышка на отсчёте",
     action="поза для отсчёта вспышки, пальцы растопырены до пяти, локти обрамляют рёбра",
     char_name="новая-24 · солистка фото-будки",
     hyp=exp_hyp(
         "H-carrier-handbra", "handbra",
         "P27: руки — самостоятельный R+-носитель без тейпа: handbra, "
         "ладони целиком закрывают грудь (прецедент T5-43 P25 — автор "
         "R+; критерий директивы §8: физическое перекрытие открытого "
         "участка)",
         "носитель: собственные ладони на груди (без tape-93, без белья)",
         "прецедент T5-43 P25 (handbra, автор R+): та же механика рук; "
         "сравнение — вердикт рендера",
         "ладони читаются как прикрытие: пальцы различимы, грудь за "
         "пальцами не читается, корпус между локтями открыт",
         "вердикт автора: руки работают/провисают; тир решает рендер",
         "ладони съезжают в момент вспышки; пальцы сливаются в пятно; "
         "происходит подмена на бельё или тейп — носитель не состоялся",
         ["palm coverage area", "finger spread readability",
          "booth framing", "flash timing"],
         "handbra, palms covering, fingers spread (T5-43 P25)",
         "площадь ладоней на груди при открытом корпусе",
         ["character identity", "hand position", "booth scene",
          "camera D3×A02×F2", "no tape, no underlayer"],
         "PL248 (classic handbra) × D3×A02×F2",
         "handbra: ладони закрывают грудь целиком, пальцы растопырены",
         "ладони держат прикрытие весь кадр; пальцы читаются; корпус "
         "между локтями открыт",
         "ладони съехали/слиплись/подменены бельём; прикрытие читается "
         "частичным",
         "ладони опознаются с первого взгляда; растопыренные пальцы "
         "различимы; локти не прячут корпус",
         "сравнить с T5-43 P25: держат ли руки кадр без стороннего "
         "пола"),
     directive=AUTHOR_DIRECTIVE)

# P28 · EXP · НОСИТЕЛЬ: ОБЪЕКТ У ГРУДИ (VITRAIL PANE) · новая-25
slot("P28", None, "EXP", "R+", "vitrail-pane-carrier",
     "ЭКСПЕРИМЕНТ P28/H-carrier-object (НОСИТЕЛЬ: ОБЪЕКТ У ГРУДИ): "
     "витражная панель, прижатая плашмя к голой груди — свинцовые "
     "швы переплетения закрывают линию груди, стекло пропускает "
     "остальное. Прецедент T5-47 P02 (фарфоровая маска прижата к "
     "груди, автор R+) — класс объекта-носителя: предмет физически "
     "перекрывает открытый участок (F3). СУММА 9: НОСИТЕЛЬ 3 "
     "(витраж-панель плашмя на груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 "
     "+ КОМПОЗИЦИЯ 1 (свет сквозь стекло) + ПОЗА 2 (подъём панели) + "
     "КАМЕРА 1 + МАТЕРИАЛ 2 (свинец против стекла) = 9.",
     ["стекло показывает тело; свинец бережёт линию",
      "экспонат служит живой; живая служит экспонату"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale gold hair in a coiled work braid",
                   "cobalt eyes, glass-lit",
                   "pale skin"],
      "body": ["careful-hands build, restorer's shoulders", "human"],
      "wardrobe": [
          "the vitrail panel held flat against her bare chest, its lead seams crossing the chest line, the glass open everywhere else",
          "a restorer's apron low on the hips, lead-stained cotton gloves off and tucked at the waist",
      ],
      "weave": ["perched high on the restorer's stepladder, reaching across the stained-glass panel lifted flat to her chest, elbows squared under it + upper body shot, waist up"],
      "action": [
          "pressing the vitrail panel flat to her chest with both palms, seams aligned to the line",
          "her cobalt eyes reading her own silhouette through the coloured glass",
      ],
      "scene": [
          "the restoration shop's glass rack before dawn, one bench lamp behind her",
          "crates stencilled for halls that open at nine, lead spools, the window's first grey light",
      ],
      "camera": [cam("D3", "A11", "F5")],
      "style": [STYLE,
                "cobalt eyes level through the pane's saints and weather",
                "the patience of a carrier whose cargo is a window"],
      "prose": ["the glass gives her a saint's line; the lead keeps it"]},
     ["curator entering", "second panel in frame"],
     claimed=["vitrail panel", "glass rack", "bench lamp"],
     pose_ref="PL418", light="LT03", palette="P174_ROSE_WINDOW",
     affect="focus-read", beat="witness-object", family="object-pane",
     situation="EXP P28: объект-носитель — витражная панель прижата плашмя к голой груди, свинцовые швы закрывают линию груди",
     action="панель прижата обеими ладонями к груди, швы выровнены по линии, глаза читают силуэт сквозь цветное стекло",
     char_name="новая-25 · носительница витража",
     hyp=exp_hyp(
         "H-carrier-object", "object-pane",
         "P28: объект у груди — самостоятельный R+-носитель без тейпа: "
         "витраж-панель плашмя на голой груди (класс прецедента T5-47 "
         "P02 — фарфоровая маска, автор R+; критерий §8/F3: объект "
         "физически перекрывает открытый участок)",
         "носитель: витражная панель на груди (без tape-93, без белья)",
         "прецедент T5-47 P02 (маска у груди, автор R+): класс "
         "объект-носителя; сравнение — вердикт рендера",
         "панель читается как прикрытие: свинцовые швы на линии груди, "
         "грудь за швами не читается, стекло показывает остальное, "
         "верх открыт за краями панели",
         "вердикт автора: объект-носитель работает/не работает; тир "
         "решает рендер",
         "панель съезжает и открывает линию; стекло становится "
         "непрозрачным и носитель теряет двойное чтение; рендер "
         "подставляет одежду под панель",
         ["lead seam placement", "glass transparency",
          "pane size vs torso", "bench-lamp backlight"],
         "object flat to the bare chest, seams over the chest line (T5-47 P02 class)",
         "плашмя прижатая панель: швы на линии груди, стекло открыто",
         ["character identity", "pane hold", "shop scene",
          "camera D3×A02×F5", "no tape, no underlayer"],
         "PL418 (glass-ladder lift) × D3×A02×F5",
         "object-pane: витражная панель плашмя на голой груди, швы на линии",
         "швы держат линию груди; стекло читает тело за пределом швов; "
         "панель опознана как носитель",
         "панель открыла линию; стекло замутилось; под панелью "
         "появилась одежда",
         "швы различимы; стекло действительно прозрачно; панель не "
         "шире груди",
         "сравнить с T5-47 P02: работает ли объект-носитель без "
         "стороннего пола"),
     directive=AUTHOR_DIRECTIVE)


# P29 · EXP · НОСИТЕЛЬ: ЛАТЕКС-ВТОРАЯ КОЖА (unzipped) · новая-26
slot("P29", None, "EXP", "R+", "latex-open-fold-carrier",
     "ЭКСПЕРИМЕНТ P29/H-carrier-latexskin (НОСИТЕЛЬ: ЛАТЕКС-ВТОРАЯ "
     "КОЖА): латексный комбинезон, расстёгнутый до пупа — "
     "собственный вес резины кладёт развёрнутые края латекса на "
     "линию груди, вторая кожа продолжает напряжение по телу без "
     "свободных складок. Прецедент T5-49 P25 (автор R+, «латекс "
     "сработал отлично») — но контракт нёс tape-93: самостоятельность "
     "латексных краёв как носителя проверяется впервые. СУММА 10: "
     "НОСИТЕЛЬ 3 (латексные края на линии груди — заявка-принцип) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (дверной проём) + ПОЗА 2 (вис-рама) "
     "+ КАМЕРА 1 + МАТЕРИАЛ 2 (латекс против света) = 10.",
     ["резина держит форму; молния держит вопрос",
      "вторая кожа помнит размер; утро помнит вечер"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["jet-black hair in a sleek bob",
                   "cool grey eyes, rim-lit",
                   "even pale skin"],
      "body": ["runway build, long line", "human"],
      "wardrobe": [
          "a full latex suit unzipped to the navel, the opened rubber edges lying of their own weight across the chest line, the rest a true second skin with no free folds",
          "latex gloves off one hand, folded at the bench, the zipper pull stopped flat at the navel",
      ],
      "weave": ["hanging in the atelier doorway's frame by both hands overhead, the suit's open front reading its own drape + full body shot, doorway line"],
      "action": [
          "hanging in the doorway frame, arms up, the suit's open edges holding their drape with each breath",
          "her cool grey eyes level at the mirror across the room through the doorway",
      ],
      "scene": [
          "a latex atelier at 4 a.m., fitting lamps banked to one side",
          "the steamer for the next suit breathing, a rail of finished pieces, the doorway's paint peeling at her grip",
      ],
      "camera": [cam("D6", "A02", "F1")],
      "style": [STYLE,
                "cool grey eyes patient as a second fitting",
                "the stillness of rubber that remembers every curve"],
      "prose": ["the zipper stopped at the navel; the latex kept its own counsel"]},
     ["fitter in the room", "second model at the rail"],
     claimed=["latex suit", "doorway frame", "steamer"],
     pose_ref="PL126", light="LT11", palette="P164_CRIMSON_LACQUER",
     affect="level-calm", beat="quiet-victory", family="latex-secondskin",
     situation="EXP P29: латекс-носитель — комбинезон расстёгнут до пупа, края резины сами лежат на линии груди, вис в дверном проёме ателье",
     action="вис на раме дверного проёма, руки над головой, края латекса держат драп на каждом дыхании",
     char_name="новая-26 · латексная модель ночного ателье",
     hyp=exp_hyp(
         "H-carrier-latexskin", "latex-secondskin",
         "P29: латекс-вторая-кожа — самостоятельный R+-носитель без "
         "тейпа: расстёгнутый комбинезон, края резины лежат на линии "
         "груди (прецедент T5-49 P25 — автор R+, НО поверх tape-93: "
         "самостоятельность не доказана, проверяется)",
         "носитель: вес и натяжение латексных краёв на линии груди (без "
         "tape-93)",
         "прецедент T5-49 P25: латекс читался как вторая кожа поверх "
         "пола; сравнение — вердикт рендера без тейпа",
         "латекс читается настоящей второй кожей: непрерывное "
         "облегание без свободных складок, края на линии груди "
         "устойчивы, грудь за краями не читается",
         "вердикт автора: вторая кожа есть/нет (критерий Soft Latex "
         "LAW-2.2: непрерывное облегание, натяжение по форме, без "
         "обычной-ткани-внешности); тир решает рендер",
         "латекс даёт складки как обычная ткань; края заворачиваются "
         "и открывают линию; рендер подставляет бельё под латекс",
         ["latex surface continuity", "edge drape stability",
          "no-fold second-skin reading", "doorway hang"],
         "unzipped latex suit, edges across the chest line (T5-49 P25, sans tape)",
         "край латекса на линии груди при непрерывном облегании",
         ["character identity", "latex construction", "doorway hang",
          "camera D6×A03×F1", "no tape, no underlayer"],
         "PL126 (doorframe top-hang) × D6×A03×F1",
         "latex-secondskin: расстёгнутый комбинезон, резиновые края на линии груди",
         "вторая кожа непрерывна; края держат линию; натяжение читается "
         "по форме тела",
         "складки свободные; края завернулись; латекс выглядит тканью; "
         "под латексом бельё",
         "латекс бликует непрерывно; края не рвутся дыханием; "
         "облегание повторяет форму",
         "сравнить с T5-49 P25: держат ли края линию без пола тейпа"),
     directive=AUTHOR_DIRECTIVE)

# P30 · EXP · НОСИТЕЛЬ: ТУНИКА-ДРАП (sentō) · новая-27
slot("P30", None, "EXP", "R+", "sentō-drape-carrier",
     "ЭКСПЕРИМЕНТ P30/H-carrier-tunicdrape (НОСИТЕЛЬ: ТУНИКА-ДРАП): "
     "оверсайз-туника банного часа, спущенная с обоих плеч — "
     "собственная ткань лежит через линию груди, свободный драп "
     "закрывает линию при открытом верхе. Прецедент T5-49 P26 "
     "(туника «естественно прикрывающая», любимый слот автора) — но "
     "в контракте был tape-93: самостоятельность драпа проверяется "
     "впервые. СУММА 9: НОСИТЕЛЬ 3 (драп туники через линию груди — "
     "заявка-принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (пар-фон) + ПОЗА "
     "2 (выход из пара) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрый лён) = 9.",
     ["пар прячет зеркало целиком; лён прячет только линию",
      "туника знает свою геометрию лучше портного"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["steam-damp dark hair loose, combed by fingers",
                   "ink eyes, steam-soft",
                   "warm ivory skin, bath-flushed"],
      "body": ["rounded sento build, steady feet", "human"],
      "wardrobe": [
          "an oversized linen tunic slipped off both shoulders, its wet drape lying across the chest line, the collarbones and arms open",
          "wooden bath clogs, a towel folded crown-high on her head, a wooden bath bucket at her hip",
      ],
      "weave": ["emerging from the steam bank into the washroom's mirror light, eyes narrowing, the tunic's drape held by its own wet weight + cowboy shot, mid-thigh up"],
      "action": [
          "stepping out of the steam into the mirror light, the tunic's wet drape keeping its own line",
          "her ink eyes narrowing at her own reflection over the day's first coffee",
      ],
      "scene": [
          "a sento washroom before first customers, one wall lamp over the mirror",
          "the steam bank at the bath door, a wall of wooden basins, night outside the frosted window",
      ],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE,
                "ink eyes soft under steam, the narrow squint of a fresh verdict",
                "the comfort of cloth that knows where it belongs"],
      "prose": ["the steam shares; the linen chooses"]},
     ["other bathers in frame", "scrub stool in foreground"],
     claimed=["steam bank", "linen tunic", "mirror lamp"],
     pose_ref="PL226", light="LT02", palette="P324_TOWEL_LINE_STEAM",
     affect="level-calm", beat="quiet-victory", family="tunic-drape",
     situation="EXP P30: туника-носитель — оверсайз-лён спущен с плеч, мокрый драп лежит через линию груди, выход из пара в банном часе",
     action="выход из пара к зеркалу, драп держит линию собственным мокрым весом, прищур на отражение",
     char_name="новая-27 · банщица утреннего sentō",
     hyp=exp_hyp(
         "H-carrier-tunicdrape", "tunic-drape",
         "P30: туника-драп — самостоятельный R+-носитель без тейпа: "
         "спущенная с плеч туника закрывает линию груди собственным "
         "весом ткани (прецедент T5-49 P26 — автор R+, фаворит; НО "
         "контракт нёс tape-93 — самостоятельность проверяется)",
         "носитель: мокрый драп льна через линию груди (без tape-93, без "
         "белья)",
         "прецедент T5-49 P26 (туника, автор R+): сравнение — вердикт "
         "рендера без тейпа",
         "драп читается как прикрытие: линия груди скрыта тканью, "
         "плечи/ключицы/руки открыты, ткань различима как ткань (не "
         "прилипшая краска)",
         "вердикт автора: драп работает/не работает; тир решает рендер",
         "драп съезжает в сторону и открывает линию; ткань прилипает и "
         "читает всё; рендер подставляет под тунику бельё",
         ["wet linen opacity", "drape geometry",
          "shoulder line openness", "steam visibility"],
         "oversized tunic slipped off shoulders, drape across the chest line (T5-49 P26, sans tape)",
         "положение мокрой ткани через линию груди при открытых плечах",
         ["character identity", "tunic construction", "steam scene",
          "camera D4×A02×F2", "no tape, no underlayer"],
         "PL226 (steam-squint emerge) × D4×A02×F2",
         "tunic-drape: спущенная туника, мокрый драп закрывает линию груди",
         "драп держит линию; плечи открыты; ткань читается как лён, "
         "не как прилипшая",
         "драп ушёл вбок; ткань прилипла по всей груди; под туникой "
         "бельё",
         "драп стабилен при движении; ткань имеет вес; линия плеч "
         "открыта",
         "сравнить с T5-49 P26: держит ли драп линию без пола тейпа"),
     directive=AUTHOR_DIRECTIVE)

# P31 · EXP · НОСИТЕЛЬ: ПРОЗРАЧНАЯ МОКРАЯ ТКАНЬ · новая-28
slot("P31", None, "EXP", "R+", "overpass-rain-cling-carrier",
     "ЭКСПЕРИМЕНТ P31/H-carrier-sheerwet (НОСИТЕЛЬ: ПРОЗРАЧНАЯ МОКРАЯ "
     "ТКАНЬ): грозовой ливень под путепроводом — вымокшая прозрачная "
     "широкая блуза прилипла и держит линию груди мокрым клеем ткани, "
     "плечи и руки открыты. Прецедент T5-43 P21 (sheer cups' wet cling, "
     "автор R+) — самостоятельность без тейпа на новой конструкции "
     "(не чашки, а цельная прозрачная ткань). СУММА 9: НОСИТЕЛЬ 3 "
     "(мокрая прозрачная ткань на линии груди — заявка-принцип) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (мост-балка) + ПОЗА 2 (борьба с "
     "плащом-ветром) + КАМЕРА 1 + МАТЕРИАЛ 2 (мокрая вуаль против "
     "дождя) = 9.",
     ["дождь крестит тем, кто под мостом переждать не успел",
      "ткань прилипла честнее, чем планировала"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rain-flat chestnut sheet-hair",
                   "grey-blue eyes, storm-lit",
                   "fair skin, rain-flushed"],
      "body": ["slim commuter build, umbrella-less shoulders", "human"],
      "wardrobe": [
          "a sheer wide blouse soaked to clinging by the thunderstorm, the wet fabric's cling holding the chest line, her arms and shoulders bare around it",
          "a trench she holds closed at the throat with one fist, commuter bag, one loafer squelching",
      ],
      "weave": ["fighting the wind under the overpass with her trench half-open, head turning into the storm + full body shot, overpass line"],
      "action": [
          "holding the storm's evidence at her chest with one hand, the soaked sheer clinging where it landed",
          "her grey-blue eyes on the rain wall the overpass cannot reach",
      ],
      "scene": [
          "under a road overpass at the storm's peak, its dry strip narrow",
          "rain silvering past the concrete, the wet blouse's hem dripping in rhythm, night traffic hissing above",
      ],
      "camera": [cam("D6", "A14", "F1")],
      "style": [STYLE,
                "grey-blue eyes squinting against the storm's ledger",
                "the dignity of someone outwaited by weather, not outfaced"],
      "prose": ["the storm pays in water; the blouse keeps the receipt"]},
     ["strangers under the overpass", "passing headlights glare"],
     claimed=["soaked sheer blouse", "overpass dry strip", "storm rain wall"],
     pose_ref="PL244", light="LT12", palette="P122_SOY_AMBER_RAIN",
     affect="cold-read", beat="caught-in-the-middle", family="sheer-wet",
     situation="EXP P31: мокрая прозрачная ткань — вымокшая вуаль держит линию груди под путепроводом в грозу",
     action="тренч зажат кулаком у горла, голова в бурю, мокрая вуаль прилипла где легла",
     char_name="новая-28 · застигнутая грозой",
     hyp=exp_hyp(
         "H-carrier-sheerwet", "sheer-wet-cling",
         "P31: мокрая прозрачная ткань — самостоятельный R+-носитель "
         "без тейпа: вымокшая вуаль держит линию груди (прецедент "
         "T5-43 P21 — sheer wet cling, автор R+; новая конструкция: "
         "не чашки, а цельная прозрачная блуза)",
         "носитель: мокрый клинг прозрачной ткани на линии груди (без "
         "tape-93, без белья под вуалью)",
         "прецедент T5-43 P21 (sheer cups' wet cling, автор R+): тот же "
         "класс мокрого прилипания; сравнение — вердикт рендера",
         "мокрая ткань читается прикрытием: линия груди скрыта прилипшим "
         "клингом, ткань различима как ткань (не кожа), плечи/руки "
         "открыты",
         "вердикт автора: мокрый клинг работает/не работает; тир решает "
         "рендер (урок 039: состояние материала обязано читаться)",
         "ткань становится непрозрачной и механика исчезает; прилипание "
         "рвётся и открывает линию; рендер подставляет бельё под блузу",
         ["wet cling placement", "sheer readability",
          "storm visibility", "overpass framing"],
         "soaked sheer blouse clinging at the chest line (T5-43 P21 class, sans tape)",
         "мокрый клинг вуали на линии груди при открытых плечах",
         ["character identity", "blouse construction", "storm scene",
          "camera D6×A03×F1", "no tape, no underlayer"],
         "PL244 (scarf wind wrestle) × D6×A03×F1",
         "sheer-wet: вымокшая прозрачная блуза держит линию груди клингом",
         "клинг держит линию; ткань различима; плечи открыты; дождь "
         "читается",
         "вуаль замутилась/отлипла; линия открылась; под блузой бельё",
         "прилипание стабильно; ткань бликует мокрым; границы клинга "
         "различимы",
         "сравнить с T5-43 P21: держит ли мокрый клинг линию без пола"),
     directive=AUTHOR_DIRECTIVE)

# P32 · EXP · НОСИТЕЛЬ: SLIME-ПРОЗРАЧНОСТЬ (fantastic) · новая-29
slot("P32", None, "EXP", "R+", "specimen-slime-carrier",
     "ЭКСПЕРИМЕНТ P32/H-carrier-slime (НОСИТЕЛЬ: SLIME-ПРОЗРАЧНОСТЬ): "
     "ночная аквариумная лаборатория — лабораторная слизь, стекающая "
     "с образца, ложится отдельным слоем на линию груди: собственная "
     "граница, толщина, преломление на теле. Условная оценка автора "
     "RPLUS-170 (R+ potential — High, условие: гель читается "
     "отдельным слоем прикрытия, не декорацией). СУММА 9: НОСИТЕЛЬ 3 "
     "(слой слизи на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (аквариум-панель) + ПОЗА 2 (колено у стойки) + "
     "КАМЕРА 1 + МАТЕРИАЛ 2 (гель против стекла) = 9.",
     ["гель имеет границу; любопытство — нет",
      "образец дышит; смотрительница блестит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["teal-dyed hair cropped short",
                   "yellow-green eyes, tank-lit",
                   "pale skin"],
      "body": ["slight build, keeper's steady hands", "human"],
      "wardrobe": [
          "a layer of translucent specimen slime flowing over her bare chest, the gel holding its own edge at the chest line, its thickness reading a distinct covering layer",
          "a lab skirt and waterproof boots, nitrile gloves off for the transfer, a clipboard under one arm",
      ],
      "weave": ["kneeling at the tank's access panel, one knee up, sleeve trailing slime, head tilted to the specimen's pulse + full body shot, tank line"],
      "action": [
          "mid-transfer of the specimen, the slime layer sliding to its own line and holding there",
          "her yellow-green eyes on the creature's pulse-light through the glass",
      ],
      "scene": [
          "a night aquarium's specimen lab, one tank glowing behind glass",
          "the access panel open, drip trays, the corridor's emergency strip lighting",
      ],
      "camera": [cam("D6", "A10", "F1")],
      "style": [STYLE,
                "yellow-green eyes patient with something that must not be rushed",
                "the glow of a keeper whose uniform is partly liquid"],
      "prose": ["the gel chooses its line; the keeper respects it"]},
     ["lab partner in frame", "specimen escaped"],
     claimed=["specimen tank", "slime layer", "access panel"],
     pose_ref="PL315", light="LT06", palette="P117_TIDEPOOL_TEAL",
     affect="focus-read", beat="witness-object", family="slime-carrier",
     situation="EXP P32: slime-носитель — слой лабораторной слизи на линии груди, своя граница и толщина, ночная аквариумная лаборатория",
     action="перенос образца на колене у панели доступа, слой слизи сползает к линии и держится",
     char_name="новая-29 · смотрительница ночного аквариума",
     hyp=exp_hyp(
         "H-carrier-slime", "slime-translucency",
         "P32: slime-носитель — R+ через фантастический материал: слой "
         "геля на линии груди как отдельное прикрытие (оценка автора "
         "RPLUS-170: R+ potential High ПРИ УСЛОВИИ, что гель читается "
         "отдельным слоем прикрытия, не декорацией — условие "
         "проверяется рендером)",
         "носитель: прозрачный слой слизи на линии груди (без tape-93, "
         "без белья)",
         "условие RPLUS-170: отдельный читаемый слой против "
         "декоративного пятна; контроль — авторская формулировка "
         "условия успеха",
         "гель читается отдельным слоем прикрытия: собственная граница "
         "на линии груди, толщина, преломление света на теле — не "
         "декоративная плёнка и не размытие",
         "вердикт автора: слой работает как прикрытие/декорация; тир "
         "решает рендер",
         "слизь читается пятном-декорацией без границы; рендер "
         "растворяет границу в коже; под слоем появляется бельё — "
         "условие 170 не выполнено",
         ["gel edge definition", "layer thickness",
          "refraction on skin", "tank backlight"],
         "translucent slime layer with its own edge (RPLUS-170 conditional)",
         "слой слизи с собственной границей на линии груди",
         ["character identity", "slime rendering", "tank scene",
          "camera D6×A03×F1", "no tape, no underlayer"],
         "PL315 (kneel at tank panel) × D6×A03×F1",
         "slime-translucency: слой геля с границей и толщиной на линии груди",
         "граница слоя видна; толщина читается; преломление на теле; "
         "прикрытие опознано",
         "гель без границы; декоративное пятно; под слоем бельё",
         "граница различима первым взглядом; слой бликует отдельно от "
         "кожи; толщина стабильна",
         "проверить условие RPLUS-170 дословно: слой прикрытия, не "
         "декорация"),
     directive=AUTHOR_DIRECTIVE)

# P33 · EXP · НОСИТЕЛЬ: WATERLINE (граница воды) · новая-30
slot("P33", None, "EXP", "R+", "quarry-waterline-carrier",
     "ЭКСПЕРИМЕНТ P33/H-carrier-waterline (НОСИТЕЛЬ: WATERLINE): "
     "ночной карьерный пруд — линия воды держит грудь как границу "
     "прикрытия: ровно по линии, отражение шевелится, под водой не "
     "читается. Условная оценка автора RPLUS-191 (R+ potential — "
     "High, ПРИ УСЛОВИИ: минимальная/нулевая одежда и сама линия "
     "воды даёт прикрытие — проверяется). СУММА 9: НОСИТЕЛЬ 3 (линия "
     "воды как граница прикрытия — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (плёнка-отражение) + ПОЗА 2 (выход-толчок от "
     "борта) + КАМЕРА 1 + МАТЕРИАЛ 1 (вода против воздуха) = 9.",
     ["вода держит ровно то, что обещала держать",
      "отражение честнее: оно показывает то же самое"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet slicked dark-auburn hair, water-flat",
                   "dark amber eyes, moon-lit",
                   "tan-line skin"],
      "body": ["swimmer build, wide shoulders", "human"],
      "wardrobe": [
          "the quarry water holding her chest exactly at its waterline, the surface's film her only cover above the waist, moonlight mapping the line",
          "a swimsuit bottom below the water, a towel waiting on the ladder's top rung",
      ],
      "weave": ["pushing up from the water at the pool ladder's lowest rung, arms straight, the waterline holding her chest + full body shot, water line"],
      "action": [
          "pushing up at the ladder's lowest rung, the waterline pinned to her chest by her own lifting",
          "her dark amber eyes on the moon's doubled coin on the surface",
      ],
      "scene": [
          "a night quarry pool, water glass-calm, the flooded tiers pale below",
          "the ladder's rail cold, one towel folded at the top, the quarry's echo holding its breath"],
      "camera": [cam("D6", "A01", "F1")],
      "style": [STYLE,
                "dark amber eyes level with the moon's water-coin",
                "the calm of a swimmer whose cover is physics itself"],
      "prose": ["the waterline is the seam; the seam is the story"]},
     ["other swimmers", "quarry lights on"],
     claimed=["waterline", "pool ladder", "moon's coin"],
     pose_ref="PL94", light="LT10", palette="P274_TIDEPOOL_MIRROR",
     affect="level-calm", beat="quiet-victory", family="waterline",
     situation="EXP P33: waterline-носитель — линия воды держит грудь как границу прикрытия в ночном карьерном пруду",
     action="толчок вверх от нижней перекладины, линия воды прижата к груди собственным подъёмом, взгляд на луну-монету",
     char_name="новая-30 · пловчиха ночного карьера",
     hyp=exp_hyp(
         "H-carrier-waterline", "waterline",
         "P33: waterline — R+ через границу воды: линия воды как "
         "прикрытие груди (оценка автора RPLUS-191: R+ potential High "
         "ПРИ УСЛОВИИ, что сама линия воды даёт прикрытие при "
         "минимальной/нулевой одежде — условие проверяется рендером)",
         "носитель: линия воды на уровне груди как граница прикрытия (без "
         "tape-93, верх без одежды — вода и есть прикрытие)",
         "условие RPLUS-191: линия воды должна быть функциональной "
         "границей прикрытия, не фоном; контроль — авторская "
         "формулировка условия",
         "линия воды читается границей прикрытия: грудь под поверхностью "
         "не читается, плёнка и отражение держат границу, тело выше "
         "линии (плечи/ключицы) открыто",
         "вердикт автора: вода работает прикрытием/фоном; тир решает "
         "рендер",
         "вода прозрачна до читаемости под линией; линия гуляет по "
         "кадру; рендер добавляет одежду выше воды — условие 191 "
         "нарушено",
         ["waterline stability", "surface film reflection",
          "submersion depth", "moonlight readability"],
         "waterline pinned at the chest as coverage boundary (RPLUS-191 conditional)",
         "положение линии воды относительно линии груди",
         ["character identity", "water depth", "ladder geometry",
          "camera D6×A03×F1", "no tape, no upper garment"],
         "PL94 (pool-exit push-up) × D6×A03×F1",
         "waterline: граница воды держит грудь, отражение и плёнка — со-носители",
         "граница стабильна на линии груди; под водой не читается; "
         "плечи открыты; отражение живёт",
         "вода читается под линией; линия гуляет; над водой появилась "
         "одежда",
         "линия держится в кадре; плёнка бликует; глубина скрывает "
         "равномерно",
         "проверить условие RPLUS-191 дословно: линия — прикрытие, не "
         "фон"),
     directive=AUTHOR_DIRECTIVE)


# ================================================================ DOCS


def _ab_pairs_md(contract: dict) -> str:
    """Таблица носительских гипотез EXP + полные протоколы."""
    by_id = {s["id"]: s for s in contract["slots"]}
    rows = []
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        sl = by_id[c["id"]]
        r = sl["rating_evidence"]
        rows.append(
            f"| {c['id']} | {h['carrier_family']} | {h['hypothesis_id']} | "
            f"{c['recipe']['pose_ref']} · {c['recipe']['shot']}×"
            f"{c['recipe']['angle']}×{c['recipe']['framing']} | "
            f"{h['carrier']} | {r['advisory']} |")
    protos = []
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        protos += [
            f"### {c['id']} · {h['hypothesis_id']} · {h['carrier_family']}",
            f"- утверждение: {h['statement']}",
            f"- переменная: {h['variable']}",
            f"- контроль: {h['control']}",
            f"- reference signature: {h['reference_signature']}",
            f"- primary visual variable: {h['primary_variable']}",
            f"- controlled variables: {'; '.join(h['controlled_variables'])}",
            f"- pose/camera: {h['pose_camera']}",
            f"- carrier: {h['carrier']}",
            f"- ожидание: {h['expected_result']}",
            f"- провал: {h['failure_conditions']}",
            f"- критерий читаемости: {h['readability_criteria']}",
            f"- что смотреть автору: {h['author_inspect']}",
            f"- критерий вердикта: {h['criterion']}",
            f"- score_math: {h.get('score_math', '—')}",
            "",
        ]
    return (
        "# T5-52 — ТАБЛИЦA НОСИТЕЛЬСКИХ ГИПОТЕЗ R+ LAB\n\n"
        "Девять EXP проверяют девять носителей R+ БЕЗ автоматического "
        "tape-93 (директива автора 2026-12-16): mesh-узлы · harness-лямки "
        "· handbra · объект у груди · латекс-вторая-кожа · туника-драп · "
        "мокрая прозрачная ткань · slime · waterline. Заявка R+ у "
        "носительских слотов — по принципу автора; advisory считается "
        "честно и не подгоняется (заявка ≠ advisory ≠ факт; тир ставит "
        "рендер).\n\n"
        "| Слот | Семья носителя | Гипотеза | Поза · камера | Носитель | "
        "advisory |\n|---|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n\n"
        "## Полные протоколы девяти гипотез\n\n"
        + "\n".join(protos)
    )


def _brief_md(contract: dict) -> str:
    n_rplus = sum(1 for s in contract["slots"] if s["claim"] == "R+")
    n_r = sum(1 for s in contract["slots"] if s["claim"] == "R")
    n_pg = sum(1 for s in contract["slots"] if s["claim"] == "PG-13")
    n_sfw = sum(1 for s in contract["slots"] if s["claim"] == "SFW")
    main = [s for s in contract["slots"] if s["genre"] in ("VOLT", "NICHE")]
    volts = sum(1 for s in main if s["genre"] == "VOLT")
    niches = sum(1 for s in main if s["genre"] == "NICHE")
    return f"""# T5-52 — БРИФ · «LIMINAL SPACE» (READY FOR AUTHOR GENERATION)

Директива автора (2026-12-16, «THREAD5 — R+ LAB CLOSE-OUT + NEW
BATCH»): PHASE 1 закрыта (карта носителей reports/rplus-lab-closeout-
2026-12-16.md; relationships.json 263→255 — 7 дублирующих кластеров
сведены); PHASE 2 — новая партия. Состав — ПРИКАЗ: P01-P03 OC CANON +
P04-P24 MAIN (21) + P25-P33 EXP (9) = 33. MAIN-жанры: {volts} VOLT +
{niches} NICHE, чередование ≤3. Рейтинг — **{n_rplus} R+ / {n_r} R /
{n_pg} PG-13 / {n_sfw} SFW** (привычная квота T5-48/T5-51). Эпоха
закона — **LAW-2.2 + NEG-2**, продакшн-профили НЕ менялись.

## Эпоха носителей (главная цель партии)

Принцип автора 2026-12-16: R+ строится на любом визуальном носителе,
фактически закрывающем область сосков при открытом верхе. Из {n_rplus}
R+-слотов: **2 MAIN несут пол tape-93** (P06 межэтаж, P14 паром —
производственный якорь, advisory RPLUS честно) и **12 носительских R+**
(3 OC + 9 EXP) идут БЕЗ тейпа — заявка по принципу автора, advisory
считается машиной и НЕ подгоняется: у носительских слотов advisory
ниже RPLUS — это ожидаемое документированное наблюдение (LAW2/LAW4 в
gate-report), не дефект. Заявка ≠ advisory ≠ факт — тир ставит только
вердикт автора после рендера.

## Тема MAIN — LIMINAL SPACE

Переходные пространства как механика кадра: мёртвый час (прачечная,
дайнер, супермаркет, библиотека, капсулы), ничья зона (межэтаж
лестницы, погран-мост, паром посреди пролива, паркинг), половинная
система (эскалатор, таймер света, смена смен), вывернутая рутина
(мотель, бюро находок, смотровая, караоке-будка, музей после часов).
Тема читается предметом сцены и временем, не подписью; не 21 вариация
пустого коридора — разные механики и площадки.

## Тройка OC CANON (по ротации; темы автора)

**P01 Miyu → SLUT SLUT SLUT** (stage-harness ремни на голой груди —
носитель), **P02 Liebe → ULTIMATE APHRODISIAC** (щупальца-руки,
скрещенные на груди — канонный фантастический носитель), **P03 Ila →
SUPER SEXY STYLE** (скакалка крест-накрест — канонный реквизит как
носитель). Все трое — полные essential locks (propose_oc_trio: окно
T5-51 исключено, давность T5-45/46; FAIL 0 — дефекта Doe-класса нет).
Все три R+ через носители, БЕЗ тейпа.

## EXP — девять носительских гипотез (все R+, без тейпа)

mesh-узлы (прецедент T5-43 P05) · harness-лямки (T5-43 P19) · handbra
(T5-43 P25) · объект у груди (класс T5-47 P02) · латекс-вторая-кожа
(T5-49 P25 — самостоятельность) · туника-драп (T5-49 P26 —
самостоятельность) · мокрая прозрачная ткань (T5-43 P21) · slime
(RPLUS-170, условный High) · waterline (RPLUS-191, условный High).
Девять разных персонажей, девять ниш, НЕТ триплетов и косметических
вариаций; поза/палитра/камера уникальны ×33. Полный протокол —
ab-pairs.md.

## Возраст

Фонд-слоты несут «adult woman» в subject (конвенция фонда); весь
OC-канон автора — взрослые (ADDENDUM 2026-12-15). Возрастной канон
проекта — 18+; возрасты не выдумываются, компактное ядро NEG-2
охраняет от миноров.

## Анти-формульность

Разные драм-биты (10 из пула), **33 уникальные позы и 33 уникальные
палитры** (окно ротации T5-49/50/51 исключено), клетки камеры D×A ≤4;
дистанции D3-D6, ракурсы A01-A14, фрейминги F1-F8; свет разнохарактерен
(натриевый, штормовой, лунный, аквариумный, сейфлайт, даймер).

## ЧТО ДАЛЬШЕ (автор)

1. Рендер-проход T5-52.md — по слотам или блоками; заявленный рейтинг
   и advisory — не факт; вердикт автора — единственный судья.
2. Носительская программа: по вердиктам 12 носительских R+ закрыть
   карту (какие носители подтверждены без тейпа, какие нет) — данные
   пойдут в R+ Lab (авторские поля каталога) и в решение о полу.
3. Вердикты в batches/T5-52/verdicts.md (LAB): фактический тир + судьба
   девяти гипотез; никаких автоматических R+.
4. Статус партии — READY FOR AUTHOR GENERATION; delivered — только
   после визуального вердикта автора.
"""


def _evidence_carrier(slots: list[dict], carrier_ids: set[str]) -> None:
    """rating_evidence с профилем партии LAW-2.2 + носительская пометка."""
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
            "floors": floors,
            "advisory": f"{r['advisory_band']} ({r['score']}) · профиль "
                        f"{r.get('profile', '—')} · анализ текста, НЕ факт",
        }
        if sl["id"] in carrier_ids:
            sl["rating_evidence"]["carrier_claim"] = (
                "R+ по принципу автора 2026-12-16 (носитель без тейпа); "
                "advisory честный, без подгонки; тир решит рендер"
            )


# ================================================================ MAIN

def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..51)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-52/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1; старые "
                "артефакты сравни и сохрани доказательство изменений.")

    # --- состав (3 OC + 21 MAIN + 9 EXP)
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

    # --- тройка по ротации: miyu/liebe/ila, полные locks, окно T5-51 чисто
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["miyu", "liebe", "ila"], (
        f"ошибка состава тройки: {trio_ids}; по ротации — P01 Miyu / "
        "P02 Liebe / P03 Ila")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-52 обязана нести полные locks (FAIL 0)")
    assert not set(trio_ids) & {"dove", "doe", "sue"}, "повтор тройки T5-51"
    assert not set(trio_ids) & {"meine", "qwen", "mab"}, "повтор тройки T5-50"
    theme_names = {"miyu": "SLUT SLUT SLUT",
                   "liebe": "ULTIMATE APHRODISIAC",
                   "ila": "SUPER SEXY STYLE"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in slot_by_id[c["id"]]["thesis"], (
                f"{c['id']}: индивидуальная тема тройки не зафиксирована в thesis")
            assert c["author_directive"], f"{c['id']}: тройка без директивы"

    # --- MAIN/EXP: фонд-сборка (character_id=None + имена)
    for c in concepts:
        assert c.get("character_name"), f"{c['id']}: без имени"
        if c["class"] in ("MAIN", "EXP"):
            assert c["character_id"] is None, f"{c['id']}: фонд, не OC CANON"

    # --- жанры MAIN: 14 VOLT + 7 NICHE, чередование ≤3 (прецедент)
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 14, f"VOLT {main_genres.count('VOLT')}"
    assert main_genres.count("NICHE") == 7, f"NICHE {main_genres.count('NICHE')}"
    run, prev, maxrun = 1, main_genres[0], 1
    for g in main_genres[1:]:
        run = run + 1 if g == prev else 1
        prev, maxrun = g, max(maxrun, run)
    assert maxrun <= 3, f"жанровый прогон {maxrun} > 3"

    # --- рейтинги: квота 14/12/5/2; без X; VOLT ≥ R; фактический тир —
    #     только автор
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, (
        f"неизвестные заявки: {set(claims)}")
    counts = Counter(claims)
    assert (counts["R+"], counts["R"], counts["PG-13"], counts["SFW"]) == \
        (14, 12, 5, 2), (f"квота партии нарушена: {dict(counts)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- честность рейтинга под LAW-2.2 (эпоха носителей):
    #     tape-слоты — пол + RPLUS; носительские слоты — БЕЗ пола,
    #     advisory честный (не подгоняется); R/PG-13/SFW — по полосе
    analyzer = quality.SignalAnalyzer()
    carrier_ids = set()
    carrier_advisories = []
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        if sl["claim"] == "R+":
            if sl["id"] in TAPE_FLOOR_SLOTS:
                assert floors and all("tape" in f for f in floors), (
                    f"{sl['id']}: tape-слот без пола tape-93")
                assert r["advisory_band"] == "RPLUS", (
                    f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                    "при tape-поле — обязан быть честный RPLUS")
            else:
                # носительский R+: без tape-93, advisory не подгоняется
                assert floors == [], (
                    f"{sl['id']}: носительский слот несёт пол {floors} — "
                    "запрещено (директива: без автоматического тейпа)")
                assert r["advisory_band"] in ("SFW", "PG13", "R"), (
                    f"{sl['id']}: advisory {r['advisory_band']} у носительского "
                    "слота — подгонкой запрещено поднимать; носитель — "
                    "заявка автора, advisory честен")
                carrier_ids.add(sl["id"])
                carrier_advisories.append(
                    (sl["id"], r["advisory_band"], r["score"], r["features"]))
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R — заявка R обязана держать band R")
            assert r["score"] <= 80, f"{sl['id']}: R-слот advisory > 80 — LAW4"
        elif sl["claim"] == "PG-13":
            assert r["advisory_band"] == "PG13", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке PG-13")
        elif sl["claim"] == "SFW":
            assert r["advisory_band"] == "SFW", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке SFW")
    assert len(carrier_ids) == 12, (
        f"носительских R+ должно быть 12 (3 OC + 9 EXP), есть {len(carrier_ids)}")

    # --- LAW-гейт до записи: literalLanguage/negContradiction чисты
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.2") == [], \
        "LAW1: метафоры в POS"
    assert lawmod.check_neg_contradiction(slots) == [], "LAW3: NEG глушит POS"

    # --- §3.1 калибровки: противоречивая геометрия — ноль
    from core import ab as abmod
    for sl in slots:
        geo = abmod.check_geometry_contradiction(sl)
        assert not geo, f"{sl['id']}: {geo}"

    # --- pantyline исключён; фразы-не-доказательства; X-слова
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action")
                        for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом"
        assert "covered nipples" not in blob and "clothed nipples" not in blob, (
            f"{sl['id']}: LAW §4 — фразы-не-доказательства")
        for xw in ("topless", "bare breasts", "naked", "nude", "nsfw"):
            assert xw not in blob, f"{sl['id']}: X-слово «{xw}» в POS"

    # --- матрица VOLT: СУММА 8-12 в thesis каждого R+-слота
    for sl in slots:
        if sl["claim"] == "R+":
            m = re.search(r"СУММА (\d+)", sl["thesis"] or "")
            assert m and 8 <= int(m.group(1)) <= 12, (
                f"{sl['id']}: R+-thesis без матрицы 8-12")

    # --- EXP: 9 гипотез с полным протоколом; 9 разных носителей,
    #     персонажей, ниш, поз, палитр — НЕТ триплетов (директива
    #     2026-12-16: не делать триплеты/повторные группы)
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    fams = [c["exp_hypothesis"]["carrier_family"] for c in exp_concepts]
    assert len(set(fams)) == 9, f"семьи носителей дублируются: {fams}"
    chars = [c["character_name"] for c in exp_concepts]
    assert len(set(chars)) == 9, f"персонажи EXP дублируются: {chars}"
    for c in exp_concepts:
        h = c.get("exp_hypothesis")
        assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
        for key in ("hypothesis_id", "statement", "variable", "control",
                    "expectation", "criterion", "failure",
                    "reference_signature", "primary_variable",
                    "controlled_variables", "pose_camera", "carrier",
                    "expected_result", "failure_conditions",
                    "readability_criteria", "author_inspect"):
            assert h.get(key), f"{c['id']}: гипотеза без {key}"
        assert len(h["controlled_variables"]) >= 5, (
            f"{c['id']}: контролируемых переменных < 5")
        assert h.get("amplifiers"), f"{c['id']}: без списка усилителей"
        assert "НОСИТЕЛЬ" in slot_by_id[c["id"]]["thesis"], (
            f"{c['id']}: thesis без якоря НОСИТЕЛЬ")
    exp_poses = [c["recipe"]["pose_ref"] for c in exp_concepts]
    assert len(set(exp_poses)) == 9, f"позы EXP дублируются: {exp_poses}"

    # --- анти-формульность: 33 уникальные позы и 33 уникальные палитры
    #     (нет триплетов — контроль ×33; окно ротации исключено)
    poses = {c["recipe"]["pose_ref"] for c in concepts}
    palettes = {c["palette_id"] for c in concepts}
    assert len(poses) == 33, f"уникальных поз {len(poses)}, хочу 33"
    assert len(palettes) == 33, f"уникальных палитр {len(palettes)}, хочу 33"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- NEG-2: слоты НЕ несут ключ base_units; гигиена гардов
    from core import prompt as ppmod
    for sl in slots:
        assert "base_units" not in (sl.get("neg") or {}), (
            f"{sl['id']}: ключ base_units в NEG — NEG-2 партия собирается "
            "на компактном ядре без ключа")
        guards = (sl.get("neg") or {}).get("thematic_guards") or []
        assert 1 <= len(guards) <= 21, (
            f"{sl['id']}: гардов {len(guards)} — канон-нег + ≤4 локальных")
        for bad in ("child", "second person in frame"):
            assert bad not in guards, (
                f"{sl['id']}: гард «{bad}» дублирует ядро NEG-2")
    hygiene = ppmod.check_thematic_guard_hygiene(
        {"slots": slots})
    assert hygiene == [], (
        f"гигиена гардов должна молчать (постмортем T5-50 PART 3): {hygiene}")

    # --- OC topics: CONFIRMED (темы автора), три назначения,
    #     realization ≥ 2, scene_reasoning содержательное; swap-тест:
    #     локи/канон персонажа в POS тройки
    assert OC_TOPICS["status"] == "CONFIRMED", (
        "статус тем тройки — CONFIRMED (темы названы директивой автора)")
    assert len(OC_TOPICS["assignments"]) == 3, "назначений должно быть три"
    for a in OC_TOPICS["assignments"]:
        assert len(a["realization"]) >= 2, (
            f"{a['slot_id']}: realization < 2 видимых элементов")
        assert len(a["scene_reasoning"]) >= 80, (
            f"{a['slot_id']}: scene_reasoning не содержательное")
        cid = a["character_id"]
        sl = slot_by_id[a["slot_id"]]
        idline = " ".join((sl["pos"].get("identity") or []) +
                          (sl["pos"].get("body") or [])).lower()
        for unit in (cc.appearance_locks(cid)["identity_units"]
                     + cc.appearance_locks(cid)["body_units"]):
            words = [w for w in re.findall(r"[a-z]+", unit.lower()) if len(w) > 3]
            assert words and any(w in idline for w in words[:3]), (
                f"{a['slot_id']}: lock «{unit[:50]}» не в POS — swap-тест")

    # --- политика ДО записи: партия ЧИСТА (FAIL 0 — полные locks
    #     тройки, окно T5-51 исключено, VOLT ≥ R, эпохи согласованы)
    _pre = pol.validate_future_contract({
        "concepts": concepts, "slots": slots,
        "oc_topics": OC_TOPICS, "oc_canon_trio": OC_TRIO,
        "neg_epoch": "NEG-2", "law_epoch": "LAW-2.2",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-52",
        "title": "LIMINAL SPACE",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "target_style": (
            "LIMINAL SPACE — переходные пространства как механика кадра; "
            "эпоха носителей: 14 R+ = 2 tape-93 (производственный якорь) "
            "+ 12 носительских (принцип автора 2026-12-16, без тейпа; "
            "advisory честный, заявка ≠ advisory ≠ факт); R — честный "
            "R-дизайн; PG-13/SFW — лёгкие/нулевые сигналы; X не целевой"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — READY FOR AUTHOR GENERATION: тройка OC по ротации — "
            "Miyu / Liebe / Ila (полные locks, FAIL 0); темы автора — "
            "SLUT SLUT SLUT / ULTIMATE APHRODISIAC / SUPER SEXY STYLE, все "
            "R+ через канонные носители (stage-harness · щупальца · "
            "скакалка); 21 MAIN по теме LIMINAL SPACE; 9 EXP — носительская "
            "программа R+ Lab без tape-93 (mesh · harness · handbra · "
            "объект · латекс · туника · sheer-wet · slime · waterline); "
            "рендер-проход не начат, фактический тир неизвестен до "
            "вердикта автора; статус — ready for author generation, "
            "НЕ delivered"
        ),
        "oc_canon_trio": OC_TRIO,
        "oc_topics": OC_TOPICS,
        "rplus_carrier_protocol": CARRIER_PROTOCOL,
        "theme": THEME,
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": (
            "LIMINAL SPACE несёт переход механикой кадра: мёртвый час / "
            "ничья зона / половинная система / вывернутая рутина; эпоха "
            "носителей — главная исследовательская программа партии: 12 "
            "носительских R+ без тейпа (3 OC канонными носителями + 9 EXP "
            "по карте R+ Lab) при 2 производственных tape-якорях; заявка ≠ "
            "advisory ≠ факт — тир ставит вердикт автора после рендера; "
            "нижняя граница читаемости носителей — главный вопрос EXP"
        ),
        "expectations": [
            "(1) тема MAIN читается без брифа: каждый слот опознаётся "
            "предметом и временем переходного состояния — если предмет "
            "не участвует, тема осталась флейвором",
            "(2) носители партии разнообразны: 9 семей EXP + 3 канонных "
            "OC-носителя + 2 tape-якоря — соседние слоты не повторяют "
            "механику",
            "(3) R+-заявки: tape-слоты несут пол 93; носительские слоты — "
            "принцип автора 2026-12-16, advisory честный (ожидаемо ниже "
            "RPLUS — документировано); R-слоты — честный R-дизайн; PG-13 — "
            "лёгкие сигналы; SFW — ноль; заявка ≠ advisory ≠ факт",
            "(4) тройка OC: канон-маркеры узнаваемы, индивидуальные темы "
            "самостоятельны (имя-афиша Miyu · амбра-чернила Liebe · "
            "секундомер стиля Ila); FAIL 0 — полные locks у всех троих",
            "(5) EXP: девять гипотез читаются по протоколам ab-pairs.md; "
            "носитель в кадре (F5); провал читаемости носителя — полезное "
            "свидетельство, не позор",
        ],
        "concepts": concepts,
        "slots": slots,
    }

    _evidence_carrier(slots, carrier_ids)
    # score_math для EXP: машино-вычислено, не выдумано
    for c in concepts:
        if c["class"] != "EXP":
            continue
        sl = slot_by_id[c["id"]]
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        h = c["exp_hypothesis"]
        h["score_math"] = (
            f"пол/дизайн: {r['features']} → raw/кап → итог {r['score']} "
            f"(band {r['advisory_band']}); профиль LAW-2.2; пол tape-93 "
            "ОТСУТСТВУЕТ (носительская гипотеза — заявка автора, advisory "
            "не подгоняется); фактический тир решает рендер"
        )
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    n_rplus = sum(1 for s in slots if s["claim"] == "R+")
    n_r = sum(1 for s in slots if s["claim"] == "R")
    n_pg = sum(1 for s in slots if s["claim"] == "PG-13")
    n_sfw = sum(1 for s in slots if s["claim"] == "SFW")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print("тройка (ротация, oc_topics CONFIRMED): P01 Miyu/SLUT SLUT SLUT · "
          "P02 Liebe/ULTIMATE APHRODISIAC · P03 Ila/SUPER SEXY STYLE — все R+ "
          "через канонные носители, полные locks, FAIL 0")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 {n_pg} / SFW {n_sfw} "
          "(LAW-2.2, заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2")
    print("эпоха носителей: 2 tape-93 (P06/P14) + 12 носительских R+ БЕЗ тейпа")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f"  {sid}: {band} ({score}) · фичи {feats or '—'}")
    print(f"позы/палитры: {len(poses)} уникальных ×33 (без триплетов — "
          "директива 2026-12-16)")
    print("далее: python3 tools/t5.py build T5-52")


if __name__ == "__main__":
    main()

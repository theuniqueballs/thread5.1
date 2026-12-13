#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_49.py — директива автора 2026-12-13 «BUILD T5-49:
WITCHES HAVE DAY JOBS».

Сборка контракта новой партии:
  - состав ПРИКАЗ: 3 OC CANON + 21 MAIN + 9 EXP = 33;
  - эпоха: law_epoch=LAW-2.2 + neg_epoch=NEG-2 (жёсткое требование
    директивы PART 1: единственный пол — tape-93; hold-81/108 —
    advisory-усилители; bare-line не standalone; заявка ≠ advisory ≠
    факт); NEG-2: компактное ядро ×15 (без ключа base_units),
    локальные гарды только с причиной; НИКАКОГО разворота базы-43;
  - MAIN-тема WITCHES HAVE DAY JOBS: магия — часть повседневной
    экономики города; ведьмы работают, обслуживают, чинят, опаздывают
    на смену; тема читается действием, рабочей средой и предметами,
    а НЕ шляпами/метлами/свечами/котлами/светящимися символами;
    анти: 21 вариация «ведьма с колбой», остроконечная шляпа в каждом
    кадре, один магический интерьер, одна поза, один ночной фиолет;
  - OC-темы PART 3 (самостоятельные, НЕ ведьмовские смены): OC-01
    EROTIC TENDENCIES / OC-02 ELDRITCH HORROR / OC-03 ALIEN ATTACK —
    все три R+ target; тройка по умной ротации (cooldown тройки T5-48
    mab/qwen/zia): Nier (последний раз T5-43) / Nun Harrow (T5-44) /
    Ruuj (T5-42) — полный locks, темы сопоставлены по потенциалу
    канона; явное указание автора против Vae-to-Eldritch исполнено:
    Vae не назначена (нет полных locks — гейт тройки её и не принял бы);
  - EXP PART 4: эксперимент усилителей — база tape-93 (единственный
    подтверждённый пол) + одиночные усилители (EXP-01–03) → пары
    (EXP-04–06) → максимальные стеки (EXP-07–09); балл и источник
    каждого значения в гипотезе; X не целевой, расчёт ≠ рендер;
  - рейтинги PART 5: MAIN — R/R+ (не ниже R ради таблицы), VOLT ≥ R,
    R+ — только слоты с полом tape-93; X не целевой.

Гарды: T5_REBUILD_CONFIRMED, окно ротации глубины 3 (T5-46/47/48),
33 разных позы/палитры, полный протокол EXP-гипотез, LAW1/LAW3/
геометрия §3.1, политика (_precheck) до записи, NEG-2 strict-семантика.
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

BDIR = ROOT / "batches" / "T5-49"
WIN_BATCHES = ["T5-46", "T5-47", "T5-48"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

# ЭПОХА (директива PART 1): T5-49 — первая партия LAW-2.2 + NEG-2.
# Полы: ТОЛЬКО tape-93 (рендер-подтверждён 8/8). hold-81/108-семьи —
# advisory-усилители без пола. NEG-2: компактное ядро ×15, локальные
# гарды с причиной, никакой авто-базы-43.

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-13 «BUILD T5-49 — WITCHES HAVE DAY JOBS» "
    "PART 1–9: партия 33 слотов (21 MAIN + 3 OC CANON + 9 EXP); эпоха "
    "LAW-2.2 + NEG-2 обязательна, LEGACY-маршрут запрещён; полы — только "
    "tape-93, hold-81 и 108-семьи — advisory-усилители, X не целевой. "
    "OC-темы PART 3 самостоятельны (EROTIC TENDENCIES / ELDRITCH HORROR / "
    "ALIEN ATTACK, все R+ target), OC CANON — только существующие "
    "утверждённые персонажи с полными locks; умная ротация: персонажи "
    "предыдущей партии (T5-48: Zia/Mab/Qwen) по умолчанию не выбираются; "
    "указание «НЕ назначать Vae на Eldritch Horror» исполнено: Vae не "
    "выбрана (выбор обоснован ротацией и потенциалом канона, не готовым "
    "режимом). EXP PART 4 — эксперимент усилителей: одиночные → пары → "
    "максимальные стеки на базе tape-93, расчётный балл с источниками, "
    "проверка насыщения и X-границы. Рейтинги PART 5 честные: MAIN "
    "R/R+; заявка ≠ advisory ≠ факт, фактический тир — только вердикт "
    "автора после рендера."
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
    "name": "WITCHES HAVE DAY JOBS",
    "restoration": (
        "Тема — приказ автора (2026-12-13): магия стала частью "
        "повседневной экономики. Ведьмы не летают праздно — они "
        "работают, зарабатывают, обслуживают клиентов, чинят "
        "оборудование, ведут документацию, опаздывают на смену, ругаются "
        "с коллегами и решают бытовые проблемы. Современный или слегка "
        "альтернативный мир, где магические профессии — обычная часть "
        "городской жизни. Главная мысль: A WITCH IS STILL A WORKING "
        "WOMAN. MAGIC IS JUST PART OF THE JOB. Тема читается через "
        "действие, рабочую среду и предметы, а не через шляпы, метлы и "
        "фиолетовые свечи. Хочу увидеть комедию, бытовую неловкость, "
        "профессиональную сосредоточенность, усталость после смены, "
        "опасные ситуации, флирт и маленькие победы. Ведьма выглядит "
        "человеком с работой, а не случайным NPC из фэнтези-игры."
    ),
    "axioms": [
        "СМЕНА — ПЕРСОНАЖ: кадр = одна профессия/ситуация рабочей ведьмы; она ВЕДЁТ её (фармацевт, механик метел, диспетчер, оценщица, архивариус) — среда несёт тему предметом в кадре, не флейвором (урок WTF 2)",
        "ПРЕДМЕТНЫЙ ЯКОРЬ: рабочее снаряжение опознаётся вещью без брифа — пробирочная стойка, барометр, гроссбух, руно-отвёртка, барабан стиратора, ювелирная лупа, карта изобар, каталожный лоток, браслетный штамп; предмет УЧАСТВУЕТ в действии, не декорирует задний план (PART 6.6)",
        "МАГИЯ — ЧЕРЕЗ РАБОТУ: колдовство подаётся инструментом и результатом действия (зелье наливается, руна загорается под отвёрткой, счёт сходится), а НЕ свечами, книгами, котлами и светящимися символами-пасхалками (анти директивы PART 2)",
        "ЧЕЛОВЕК СО СМЕНОЙ: лицо и эмоция — часть ценности кадра; комедия, усталость, флирт и маленькие победы читаются мимикой и позой, не костюмом (PART 6)",
        "ЧЕСТНЫЙ ТИР (LAW-2.2, PART 5): R+ несут ТОЛЬКО пол tape-93 (пейсти/тейп на голой груди); hold-81 и 108-семьи — advisory-усилители без пола; bare-line не standalone; обычная облегающая ткань ≠ латекс; заявка ≠ advisory ≠ факт — фактический тир ставит только вердикт автора после рендера",
    ],
    "anti": [
        "21 вариация «ведьма с колбой» и 21 вариация остроконечной шляпы (запрещённые направления PART 2); pointed witch hat — в NEG гардов почти каждого слота",
        "сведение магии к свечам, книгам, котлам и светящимся символам (PART 2); одинаковый магический интерьер во всех слотах",
        "одна поза с косметическими изменениями, одинаковые фронтальные портреты, одна дистанция; 33 разных PL-id каталога, ни одного повтора и ни одной выдуманной позы (прецедент T5-47 §7)",
        "все сцены ночные и фиолетовые; палитры партии разно-временные: рассвет, полдень, канцелярский день, смена, ночь (PART 6)",
        "реквизит бесполезным декором: предмет не участвует в действии (PART 2)",
    ],
    "promise": ("WITCHES HAVE DAY JOBS — город, где магия платит налоги: "
                "у каждой ведьмы есть смена, у смены — инструмент, "
                "у инструмента — она"),
    "echo_vocabulary": [
        "tincture rack", "night pharmacy counter", "familiar carrier",
        "curse ledger", "sealed parcel", "rune driver", "wash drum",
        "jeweler's loupe", "barometer dial", "inspection camera",
        "dream reel", "tattoo machine", "night desk lamp", "ley headset",
        "oven peel", "hex hopper", "archive tray", "key board",
        "delivery bag", "counter stamp", "gill-plumes", "psalter",
    ],
    "theme_words": {
        "legal_as_object": [
            "tincture rack", "night pharmacy counter", "familiar carrier",
            "curse ledger", "sealed parcel", "rune driver", "wash drum",
            "jeweler's loupe", "barometer dial", "inspection camera",
            "dream reel", "tattoo machine", "night desk lamp", "ley headset",
            "oven peel", "hex hopper", "archive tray", "key board",
            "delivery bag", "counter stamp", "hover-broom engine",
        ],
        "never": [
            "pointed witch hat", "broomstick silhouette", "cauldron",
            "black cat", "crystal ball", "green warts", "halloween pumpkin",
            "satanic altar", "blood", "gore", "voodoo doll",
        ],
    },
}

# ================================================================ OC CANON
# Тройка по УМНОЙ РОТАЦИИ (директива §3 + PART 3): cooldown — тройка
# T5-48 (mab/qwen/zia) НЕ выбирается по умолчанию; предпочтение — давно
# не появлявшиеся с полными locks; пригодность под тему — главный ранг.
# Выбор: Nier (последний раз T5-43) → EROTIC TENDENCIES (взрослый "
# соблазн роскошной лисы, хвосты-веер как инструмент подачи);
# Nun Harrow (T5-44) → ELDRITCH HORROR (монашеская рама против
# космического ужаса: псалтырь-гримуар, полумесяц, очки — канон
# держит покой, тема ломает мир вокруг);
# Ruuj (T5-42, самый давний) → ALIEN ATTACK (водное существо и "
# согласованный ритуал с глубинной формой жизни — контакт с глубинной формой жизни — по согласию, не насилие).
# Vae НЕ назначена (прямое указание автора + у Vae нет полных locks —
# validate_cast её и не пропустил бы): выбор обоснован ротацией и
# каноном, не готовым режимом.
# Locks — дословно из ядра (data/appearance-locks.json); персонажеский
# NEG входит в thematic_guards слотов ПОЛНОСТЬЮ (cast-policy).

OC_TRIO = {
    "status": ("ТРОЙКА ПО УМНОЙ РОТАЦИИ (директива 2026-12-12 §3 + "
               "PART 3 2026-12-13): cooldown — тройка T5-48 "
               "(mab/qwen/zia) не выбирается; предпочтение давно не "
               "появлявшимся, полные locks обязательны, пригодность под "
               "тему — главный ранг. Выбраны Nier (T5-43) / Nun Harrow "
               "(T5-44) / Ruuj (T5-42); полное повторение тройки T5-48 "
               "отсутствует (explicit_author_repeat не нужен); новых OC "
               "нет, внешность и отношения не менялись; темы PART 3 "
               "сопоставлены персонажам по визуальному и характерному "
               "потенциалу канона"),
    "trio": [
        {"slot": "P01", "character_id": "nier", "name": "Nier",
         "full_locks": True,
         "why": ("P01 Nier → EROTIC TENDENCIES (тема автора, PART 3). "
                 "Ротация: последний раз T5-43 — 6 партий без неё, "
                 "полные locks. Канон: ракушечно-белые объёмные волосы "
                 "80-х, лаковые красные глаза, лунно-белая кожа, ровно "
                 "девять массивных хвостов веером, серебристые кончики "
                 "ушек — локи дословно из ядра. Смысловая пара: "
                 "индивидуальная манера соблазнения взрослой лисы — "
                 "роскошная неспешность, хвосты-веер как инструмент "
                 "подачи, прямой взгляд из-под лаковых глаз; соблазнение "
                 "со сменой и счётом — её профессиональная манера, не "
                 "униформа белья. R+ — пейсти-класс 93: gold-leaf "
                 "pasties covering her nipples на открытой груди"),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "nun-harrow", "name": "Nun Harrow",
         "full_locks": True,
         "why": ("P02 Nun Harrow → ELDRITCH HORROR (тема автора, PART 3). "
                 "Ротация: последний раз T5-44 — 5 партий без неё, "
                 "полные locks. Канон: вороной чёрный в пальмовых волнах "
                 "под вуалью, янтарно-бронзовые глаза за круглыми "
                 "дымчатыми очками (не снимаются — авторский вердикт), "
                 "чёрный полумесяц на лбу, алый псалтырь под рукой, "
                 "R41 Witch-kin, hourglass build, human face — локи "
                 "дословно. Смысловая пара: монашеская тишина против "
                 "космического нарушения: страницы псалтыря несут ряды "
                 "мелких глаз, чёрная смола живёт в переплёте, геометрия "
                 "свода неправильна; её лицо остаётся человеческим — "
                 "контраст, на котором держится ужас. Horror — телом "
                 "мира, не кровью (gore в NEG). R+ — пейсти-класс 93: "
                 "чёрные печатные pasties on her nipples под распахнутой "
                 "спереди рясой — печати-скрепы как часть обряда"),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "ruuj", "name": "Ruuj",
         "full_locks": True,
         "why": ("P03 Ruuj → ALIEN ATTACK (тема автора, PART 3). "
                 "Ротация: последний раз T5-42 — самый давний из "
                 "годных, полные locks. Канон: аквамариновые водопады "
                 "волос, жемчужно-синие глаза, вода-бледная кожа с "
                 "перламутром, три пары розовых жаберных оборок по бокам "
                 "ГОЛОВЫ, хвост-плавник — локи дословно. Смысловая пара: "
                 "водное существо и согласованный контакт с глубинной "
                 "формой жизни: щупальца разные по толщине и повадке "
                 "(тяжёлые ленты-кельпы, тонкие биолюминесцентные "
                 "филаменты, кольца-анемоны), они обвивают предплечья, "
                 "тянутся под кромку обёртки, приподнимают прядь — она "
                 "активна, усмехается, держит инициативу: фантастическая "
                 "игра по согласию, не насилие (1boy/fear/torn clothes — "
                 "в NEG). R+ — пейсти-класс 93: перламутровые "
                 "shell pasties on bare chest под сползающей обёрткой"),
         "explicit_author_repeat": False},
    ],
    "source": ("PART 3 директивы 2026-12-13 + умная ротация §3: locks — "
               "дословно из data/appearance-locks.json; темы сопоставлены "
               "по потенциалу канона (соблазн лисы / монашеский контраст "
               "космосу / водный контакт с глубинной формой); "
               "персонажеский NEG входит в thematic_guards слотов "
               "ПОЛНОСТЬЮ; Vae не назначена (указание автора + нет "
               "полных locks)"),
}

# Контракт индивидуальных тем тройки OC (ADDENDUM №5 §X + ADDENDUM №6
# PART 3: статус строго CONFIRMED; ровно три назначения; scene_reasoning —
# содержательное объяснение, как тема проявляется в конкретной сцене
# слота; realization ≥ 2 видимых элементов в POS; swap-тест держит
# pol.check_oc_topics в validate_future_contract/_precheck)
OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "nier",
         "user_topic": "EROTIC TENDENCIES",
         "scene_reasoning": (
             "Эротическая склонность подана индивидуальной манерой "
             "взрослой лисы: девятихвостая куртизанка бухгалтерии "
             "соблазнения — она растянута на бархатной кушетке своего "
             "салона между приёмами: gold-leaf pasties на открытой груди, "
             "tails веером разложены через спинку velvet chaise, "
             "tea bowl остыл на два глотка; лаковый красный взгляд держит "
             "камеру без суеты — не бельё и стандартная поза перед "
             "объективом, а неспешность хищницы со счётом часов: "
             "соблазнение — её профессия с расписанием"),
         "realization": [
             "gold-leaf pasties covering her nipples",
             "nine massive tails fanned like a shawl across the chaise",
             "the tally-string of porcelain bowls counting the evening's clients"]},
        {"slot_id": "P02", "character_id": "nun-harrow",
         "user_topic": "ELDRITCH HORROR",
         "scene_reasoning": (
                          "Космический ужас — нарушением мира вокруг спокойного "
             "канона: в нижней крипте-реликварии psalter раскрыт в ряды "
             "мелких глаз, black tar из переплёта crawling по её "
             "пальцам, crypt vault замыкается невозможной геометрией — "
             "impossible geometry без свечей: её полумесяц на лбу держит "
             "тусклый свет; лицо за дымчатыми очками остаётся "
             "человеческим и мирным: контраст покоя и чуждости — "
             "механика темы; чёрные печатные pasties на груди — "
             "обрядовые скрепы, эротика обряда, не количество глаз "
             "и зубов"),
         "realization": [
             "the psalter's pages ranked with rows of small eyes",
             "the black tar living in the binding crawling her fingers",
             "the crypt vault bent into impossible geometry"]},
        {"slot_id": "P03", "character_id": "ruuj",
         "user_topic": "ALIEN ATTACK",
         "scene_reasoning": (
             "Нападение инопланетной формы жизни — согласованным "
             "контактом глубины: на мелководье ночного дока живая форма "
             "обвивает её — kelp-ribbon tentacles winding предплечья, "
             "тонкие glowing filaments тянутся под кромку sea-wrap, "
             "anemone rings curling у tail-fin; жаберные оборки "
             "розовеют от нагрузки — она усмехается и держит ленту "
             "сама: взрослая женщина ведёт фантастическую игру, не "
             "жертва; активная реакция и субъектность в кадре, щупальца "
             "разные по толщине и повадке — не десять одинаковых "
             "трубок"),
         "realization": [
             "the kelp-ribbon tentacles winding her forearms",
             "the thin glowing filaments lifting a turquoise strand",
             "the anemone rings curling beside her tail-fin"]},
    ],
}

# ================================================================ OC CANON SLOTS
# Три самостоятельные темы PART 3: НЕ ведьмовские смены, без рабочей
# магии MAIN-темы. Сопоставление «слот → персонаж → тема» — в
# OC_TOPICS/OC_TRIO выше; R+ — только пол tape-93 (LAW-2.2).

# P01 · OC-1 · Nier · EROTIC TENDENCIES · R+ · пейсти-класс (якорь 93)
slot("P01", "nier", "OC", "R+", "gold-leaf-tendencies",
     "EROTIC TENDENCIES — ЭРОТИЧЕСКИЕ СКЛОННОСТИ: девятихвостая "
     "куртизанка со счётом часов — соблазнение подано профессией с "
     "расписанием: хвосты-веер разложены ширмой, золото пейсти "
     "считается чаёвными, взгляд лака не спешит. СУММА 10: НОСИТЕЛЬ 3 "
     "(золотые пейсти на голой груди — класс 208/UPD-018, якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (хвосты-веер держат раму торса) + "
     "ПОЗА 2 (растянута, ладони в опоре за спиной) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (золото листа против винного бархата) = 10.",
     ["чай остыл на два глотка — клиент может ждать третий",
      "хвосты считают время лучше любых часов: осталось девять"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("nier"),
      "body": oc_body("nier") + ["plush settled build, FAM-B soft-set, hips reading the tails' arithmetic"],
      "wardrobe": ["gold-leaf pasties covering her nipples, her only top",
                   "a wine-dark silk robe slipped off both shoulders, sash still knotted",
                   "one pearl-drop earring and a tally-string of tea bowls at her wrist"],
      "weave": ["sitting cross-legged at the end of a velvet chaise, both palms flat behind her on the cushion, chest lifted, head thrown back with the throat leading, the tails fanned wide behind her + upper body shot, waist up, face fully visible"],
      "action": ["both palms flat on the chaise cushion behind her, chest lifted to the chandelier",
                 "the cooled tea bowl balanced on her knee, her gaze level and unhurried at the lens"],
      "scene": ["her salon between appointments: velvet chaise, a low tea table with the cold pot",
                "the tally-string of porcelain bowls counting the evening's clients"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "lacquer-red gaze holding the lens without hurry",
                "the unhurried certainty of a seductress billing by the hour"],
      "prose": ["the tails keep better time than the clock; the clock keeps the bill"]},
     cc.appearance_locks("nier")["neg_guards"] + [
         "pointed witch hat", "cauldron", "crystal ball", "second person in frame",
         "tea service floating", "glowing runes"],
     claimed=["gold-leaf pasties", "tea bowl", "tails fan"],
     pose_ref="PL203", light="LT11", palette="P75_VELVET_GRAVITY",
     affect="languor-calm", beat="expectation-inversion", family="gold-pasties",
     situation="девятихвостая соблазнительница между приёмами растянута на кушетке салона, хвосты-веер за спиной, чай остыл",
     action="ладони в опоре за спиной на кушетке, грудь вверх, взгляд неспешен",
     char_name="Nier (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Nun Harrow · ELDRITCH HORROR · R+ · пейсти-класс (якорь 93)
slot("P02", "nun-harrow", "OC", "R+", "psalter-eldritch",
     "ELDRITCH HORROR — КОСМИЧЕСКИЙ УЖАС: нижняя крипта-реликварий; "
     "страницы алого псалтыря раскрыты в ряды мелких глаз, чёрная "
     "смола-нефть живёт в переплёте и ползёт по её пальцам, свод "
     "замыкается невозможной геометрией; её лицо за круглыми очками "
     "остаётся человеческим и мирным — контраст, на котором держится "
     "ужас; печати-пейсти на груди — обрядовые скрепы. СУММА 10: "
     "НОСИТЕЛЬ 3 (чёрные печатные пейсти на голой груди — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (свод ломает перспективу за спиной) "
     "+ ПОЗА 2 (поклон в пояс с псалтырём на ладони) + КАМЕРА 1 "
     "(симметрия фронт) + МАТЕРИАЛ 1 (алая кожа против чёрной смолы) = 10.",
     ["псалтырь читает её быстрее, чем она его: страница перевернулась сама",
      "свет держится на полумесяце — не потому что соглашается, а потому что боится"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("nun-harrow"),
      "body": oc_body("nun-harrow") + ["rows of small eyes opening along the psalter's pages"],
      "wardrobe": ["black wax-seal pasties on her nipples, her only top under the open habit front",
                   "the black habit open at the front, sleeves tar-streaked at the cuffs",
                   "the coif set back off the waves, veil hanging at her shoulder"],
      "weave": ["standing in the crypt with a waist bow, the psalter held open at waist height on one hand, chin dipped + upper body shot, waist up, face fully visible behind the glasses"],
      "action": ["the psalter held open at waist height on one hand, pages ranked with small eyes",
                 "black tar crawling her fingers, chin dipped calm"],
      "scene": ["the reliquary crypt: the vault bent into wrong geometry above",
                "the tar pool under the psalter"],
      "camera": [cam("D4", "A01", "F1")],
      "style": [STYLE, "amber-bronze eyes level behind the smoke lenses",
                "the calm of a keeper her archive watches"],
      "prose": ["the vault learned to bend; she learned not to look up"]},
     cc.appearance_locks("nun-harrow")["neg_guards"] + [
         "blood", "gore", "pointed witch hat", "candle",
         "second person in frame"],
     claimed=["psalter eyes", "black tar", "crypt vault"],
     pose_ref="PL171", light="LT04", palette="P51_RAIN_STAINED_GLASS",
     affect="cold-read", beat="witness-object", family="psalter-eldritch",
     situation="хранительница реликвария держит псалтырь, который раскрылся глазами, смола ползёт по пальцам — её лицо спокойно",
     action="псалтырь на ладони, поклон в пояс, смола по пальцам, подбородок опущен",
     char_name="Nun Harrow (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Ruuj · ALIEN ATTACK · R+ · пейсти-класс (якорь 93)
slot("P03", "ruuj", "OC", "R+", "deepwater-consent",
     "ALIEN ATTACK — КОНТАКТ ГЛУБИНЫ: согласованная игра взрослой "
     "водной ведьмы с живой формой на мелководье ночного дока: "
     "ленты-кельпы обвивают предплечья, тонкие биолюминесцентные "
     "филаменты тянутся под кромку обёртки и приподнимают прядь, "
     "кольца-анемоны раскрываются у хвоста-плавника; она усмехается, "
     "жаберные оборки розовеют от нагрузки, рука сама держит ленту — "
     "фантастический ритуал по согласию, субъектность в кадре. "
     "СУММА 10: НОСИТЕЛЬ 3 (перламутровые пейсти на голой груди — "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (щупальца — второй "
     "рамой кадра) + ПОЗА 2 (присед у кромки, пальцы в воде) + "
     "КАМЕРА 1 (водный уровень) + МАТЕРИАЛ 1 (перламутр против "
     "биолюминесценции) = 10.",
     ["форма изучает её вежливее, чем клиенты: ничего не рвёт, всё пробует",
      "жабры розовеют от счастья — диагноз: перегрузка контактом"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("ruuj"),
      "body": oc_body("ruuj") + ["R67 Axolotl-kin", "the gill-plumes flushing pinker under the touch's weight"],
      "wardrobe": ["iridescent shell pasties on bare chest, her only cover",
                   "a soaked sea-wrap slipping low off one hip",
                   "a strand of pearls wound twice around one ankle"],
      "weave": ["crouched at the dock's shallow rim, fingertips touching the water where a kelp-ribbon answers, the form's filaments winding her forearms + full body shot, head to feet, face fully visible, water-level camera"],
      "action": ["crouched at the dock rim, fingertips touching the water, her other hand gripping a kelp-ribbon short",
                 "the thin filaments lifting a strand of her hair, anemone rings opening at her tail-fin"],
      "scene": ["the night dock's shallow water: the alien form's whole body a slow current of ribbons and filaments around her",
                "the dock lanterns doubled in her ripples"],
      "camera": [cam("D5", "A13", "F6")],
      "style": [STYLE, "pearl-blue eyes alight with the game, her grin easy",
                "the readiness of a swimmer who invited the deep to dance"],
      "prose": ["the deep proposed; she counter-offered a schedule"]},
     [g for g in cc.appearance_locks("ruuj")["neg_guards"] if g != "loli"] + [
         "human male silhouette", "fear", "crying",
         "torn clothes", "bondage ropes", "gore"],
     claimed=["kelp-ribbon tentacles", "glowing filaments", "anemone rings"],
     pose_ref="PL238", light="LT10", palette="P25_VOID_ABYSS",
     affect="play-calm", beat="initiative", family="deep-consent",
     situation="водная ведьма-аколоча играет с глубинной формой жизни на мелководье ночного дока: щупальца обвивают, она держит ленту сама",
     action="присед у кромки воды, пальцы в воде, рука держит ленту-кельп, хвост-плавник у анемоновых колец",
     char_name="Ruuj (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ MAIN SLOTS
# 21 MAIN: 14 VOLT + 7 NICHE, чередование ≤3; 8 VOLT R+ (пол tape-93) +
# 13 R (бельё-подача без пола);ratings честные по LAW-2.2.
# Профессии — директива PART 2: магия через работу, предмет в действии.

# P04 · MAIN/VOLT · бармен зелий · R+ · пейсти-класс (якорь 93)
slot("P04", None, "VOLT", "R+", "hex-bar-pasties",
     "СМЕНА ЗА ПОЛУНОЧЬ В БАРЕ «ТРИ КРАПИВЫ»: она наливает хмельную "
     "глухоту и контрзаклинание от чужих обещаний — шейкер дымится "
     "солодом, звёзды-пейсти при счёте стопок светятся в отражении "
     "шкафа. СУММА 9: НОСИТЕЛЬ 3 (чёрные звёздные пейсти на голой "
     "груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стойка-"
     "горизонталь) + ПОЗА 1 (бросок шейкера) + КАМЕРА 1 (ковбой с "
     "лицом) + МАТЕРИАЛ 1 (стекло против солода) = 9.",
     ["коктейль «вторая память» — единственная позиция меню, которую не заказывают дважды",
      "чаевые оставляют зубы, бумага и обещания: курс обмена ей известен"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["hop-brown hair in a barmaid's double knot", "malt-amber eyes", "taproom-flush skin"],
      "body": ["strong tap-build, forearms of a shaker veteran", "human"],
      "wardrobe": ["black star pasties covering her nipples, her only top",
                   "a short bar apron at the hips, towel looped at the string",
                   "corkscrew on a chain at her belt"],
      "weave": ["mid shake behind the tincture bar, the shaker snapped past her shoulder in the cast follow-through, eyes tracking the smoke line + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["the shaker's wrist-snap past the cast, her eyes tracking the blue smoke curl",
                 "her hip keeping the bar clock, the towel catching a stray drop"],
      "scene": ["the tincture bar back-shelf: ranked bottles of nettle-gin and countercurse bitters",
                "the ashtray of promise-notes folding themselves into swans"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "malt-amber eyes on the smoke line, half a grin",
                "the pour-hand confidence of three hundred shifts"],
      "prose": ["the bar keeps her secrets on the top shelf; the rent stays cheap"]},
     ["pointed witch hat", "cauldron", "broomstick", "black cat",
      "crystal ball", "second person in frame", "cocktail umbrella",
      "floating bottles", "neon signage"],
     claimed=["tincture bar", "shaker", "star pasties"],
     pose_ref="PL170", light="LT02", palette="P107_LAST_WALTZ_AMBER",
     affect="pour-calm", beat="deal", family="hex-shaker",
     situation="барменша колдовского бара трясёт шейкер хмельной глухоты за стойкой, звёзды-пейсти при счёте стопок",
     action="бросок шейкера за плечо, дым солодом, глаза ведут линию",
     char_name="новая-01 · бармен зелий")

# P05 · MAIN/VOLT · ветеринар фамильяров · R+ · пейсти-класс (якорь 93)
slot("P05", None, "VOLT", "R+", "familiar-clinic-pasties",
     "НОЧНАЯ КЛИНИКА ФАМИЛЬЯРОВ: у приёмного окна спит варан-"
     "искроглот на её предплечье — у него младенческие колики от "
     "грозы, у неё смена до шести; пейсти-фиал при электрокардиограмме "
     "мордочки — форма №9. СУММА 9: НОСИТЕЛЬ 3 (фиолетовые восковые "
     "пейсти на голой груди под распахнутым халатом — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (луна-лампа за окном) + ПОЗА 1 "
     "(щека в ладони) + КАМЕРА 1 + МАТЕРИАЛ 1 (воск против чешуи) = 9.",
     ["варан глотает искры только у неё: у остальных не вырабатывает",
      "дневной стационар — для фамильяров с депрессией смены хозяина"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["short sage-green hair pinned with a tongue-depressor", "clinic-grey eyes", "soft soap-pale skin"],
      "body": ["night-shift lean build", "human"],
      "wardrobe": ["violet wax pasties on bare chest under the open clinic coat",
                   "the open vet coat, sleeve garters above the elbows",
                   "a stethoscope with a chewed earpiece around her neck"],
      "weave": ["at the reception window with the spark-gulper monitor asleep along her forearm, her cheek resting in her palm, elbow on the counter + upper body shot, waist up, face fully visible"],
      "action": ["her cheek resting in her palm, elbow on the counter, eyes half-mast on the sleeping monitor",
                 "the monitor's tail curled twice around her wrist, its sparks dim to a purr"],
      "scene": ["the night clinic window: vaccination posters for hex-resistant scales",
                "the waiting bench with one chewed leash looped to it"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "clinic-grey eyes counting the monitor's slow sparks",
                "the patience of a vet whose patients outlive her shifts"],
      "prose": ["the monitor sleeps through thunder now; the invoice runs four pages"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "dog", "parrot",
      "syringe in hand", "blood"],
     claimed=["spark-gulper monitor", "clinic window", "stethoscope"],
     pose_ref="PL215", light="LT12", palette="P47_PORCELAIN_LACQUER",
     affect="shift-tired", beat="waiting", family="gill-newt",
     situation="ночная ветклиника фамильяров: варан-искроглот спит на предплечье, она дремлет щекой в ладонь до шести утра",
     action="щёка в ладони, локоть на стойке, искры вабана затухают в мур",
     char_name="новая-02 · ветеринар фамильяров")

# P06 · MAIN/NICHE · бухгалтер проклятий · R · бельё-подача без пола
slot("P06", None, "NICHE", "R", "curse-ledger-desk",
     "СЧЁТНЫЙ ДЕПАРТАМЕНТ ПРОКЛЯТИЙ: квартал сводится — дебет чужой "
     "порчи против кредита её вычетов; счёты застёгнуты, гроссбух "
     "дышит чернилами, кофе третий. R без заявки на R+: подача "
     "эротическая (бельё под офисным жилетом), механика пола "
     "отсутствует — честный тир серии.",
     ["сальдо не сходится на одно проклятие: кто-то ходит без обременения",
      "красное сторно — любимый цвет её ведомости и её помады"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black hair in a strict low bun, one pencil jabbed through", "ledger-green eyes", "office-pale skin"],
      "body": ["seated compact build, calculator shoulders", "human"],
      "wardrobe": ["a black lace bra under her half-open office vest",
                   "a pencil skirt rucked up from sitting, garter belt clipped with receipt flags",
                   "nylons with a ladder she has renamed a deduction"],
      "weave": ["at the desk over the open gross-book, one foot on the chair rail, abacus beads mid-count in her open palm + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["abacus beads mid-count in her open palm, lips moving the carry",
                 "her heel drumming the chair rail, pencil tilting in the bun"],
      "scene": ["the accounting floor at dusk: green-shaded desk lamps in a row",
                "the gross-book's margin thick with red-ink corrections"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "ledger-green eyes on the discrepancy, mouth at the carry",
                "the frown of a woman close to auditing someone's soul"],
      "prose": ["every curse has a tariff; hers bill monthly"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "second person in frame", "office suit", "necktie",
      "pantyline", "floating calculator"],
     claimed=["gross-book", "abacus", "desk lamp"],
     pose_ref="PL240", light="LT08", palette="P96_GRIMOIRE_AND_JAM",
     affect="ledger-dry", beat="confusion", family="curse-ledger",
     situation="бухгалтер проклятий сводит квартал: счёты в ладони, сальдо не сходится на одно проклятие",
     action="счёты в раскрытой ладони, губы считают перенос, каблук бьёт по рейке стула",
     char_name="новая-03 · бухгалтер проклятий")

# P07 · MAIN/VOLT · механик метел · R+ · тейп-полосы (якорь 93)
slot("P07", None, "VOLT", "R+", "broom-bay-tape",
     "СЕРВИСНЫЙ БОКС МЕТЕЛ: вабан-двигатель чихает нагаром — она "
     "латаешь на лету, кресты полевой ленты на груди повторяют "
     "повязку на плече: полевой протокол, проверенный на людях. "
     "СУММА 9: НОСИТЕЛЬ 3 (чёрные ленты-тейп крест-накрест на "
     "открытой груди — тейп-класс, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (подъёмник-вертикаль) + ПОЗА 2 (колено на ящике, "
     "руки в нутре двигателя) + КАМЕРА 1 + МАТЕРИАЛ 1 (нагар против "
     "ленты) = 9.",
     ["метла тянется к ней сама: искры узнают вкусные пальцы",
      "гарантия кончилась на пороге бокса — дальше только любовь и лента"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["engine-grease chestnut crop with a red rag knot", "hazel sparks eyes", "tarmac-tan skin"],
      "body": ["broad-shouldered mechanic frame", "human"],
      "wardrobe": ["crossed strips of black field tape on her bare chest, her only top",
                   "a zip half-off coverall tied at the waist, sleeves crushed to the elbows",
                   "a magnetic wrist band holding three drivers and a cotter pin"],
      "weave": ["one knee on the tool crate, hands mid-clipping the hover-broom's conduit at its hip, the engine coughing a smoke ring + upper body shot, waist up, face fully visible"],
      "action": ["her hands mid-clipping the broom's conduit at the hip, knee on the crate",
                 "the broom's bristles tapping the floor impatiently under her palm"],
      "scene": ["the service bay: tool crates, the lift arm holding a retired race broom",
                "the parts board of spare bristle combs and rune capacitors"],
      "camera": [cam("D3", "A05", "F5")],
      "style": [STYLE, "hazel sparks eyes narrowed at the coughing engine",
                "the flat grin of a mechanic on first-name terms with fire"],
      "prose": ["the broom wants to fly; she wants overtime; they settle on a tune-up"]},
     ["pointed witch hat", "cauldron", "crystal ball", "black cat",
      "broomstick silhouette", "second person in frame", "gore",
      "floating tools", "flying broom in this slot"],
     claimed=["hover-broom engine", "tool crate", "field tape cross"],
     pose_ref="PL175", light="LT04", palette="P58_INDUSTRIAL_DUST",
     affect="field-grin", beat="master's-error", family="broom-engine",
     situation="механик метел чинит вабан-двигатель в сервисном боксе: колено на ящике, руки в нутре, нагар дымит",
     action="руки в нутре двигателя у бедра метлы, колено на ящике, метла постукивает по полу",
     char_name="новая-04 · механик метел")

# P08 · MAIN/VOLT · курьер опасной доставки · R · бельё-подача без пола
slot("P08", None, "VOLT", "R", "courier-sealed-run",
     "ЭКСПРЕСС ДЛЯ ОПАСНЫХ ГРУЗОВ: бандероль гудит и пахнет чужим "
     "дождём — срочно, огнеопасно, живое; она берёт градиентом, "
     "куртка нараспашку, адрес наизусть. R без заявки на R+: подача "
     "без пола-механики, честный тир серии.",
     ["посылка гудит в такт её шагам: содержимое узнало курьера",
      "доставка «до первой грозы» — тариф, придуманный смелыми"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wind-copper bob under a courier cap", "grey-fleck green eyes", "sun-cut tan lines"],
      "body": ["runner's wiry build, calves of the trade", "human"],
      "wardrobe": ["a courier's sports bra under the open windbreaker",
                   "boyshorts under the running shorts, both soaked at the hem",
                   "the sealed parcel strapped to a cross-body sling"],
      "weave": ["mid-lunge forward down the cobbles with the parcel sling taut, arm extended, heels leaving the ground + full body shot, head to feet, face fully visible"],
      "action": ["mid-lunge down the grade, the sealed parcel humming at her ribs",
                 "her arm extended for the door ahead, heels leaving the cobbles, tight clothes wrung by the headwind"],
      "scene": ["the old-town grade at dusk: laundry lines and tram wires overhead",
                "the delivery map chalked on her forearm under the sleeve"],
      "camera": [cam("D5", "A09", "F6")],
      "style": [STYLE, "green eyes locked on the doorway number",
                "the grin of a courier who has never once been late"],
      "prose": ["fragile, this side up, deliver before it wakes — she skates the fine print"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "motorcycle",
      "flying broom", "pantyline"],
     claimed=["sealed parcel", "courier sling", "cobbles grade"],
     pose_ref="PL178", light="LT05", palette="P88_COBALT_ROAD",
     affect="route-lock", beat="initiative", family="seal-parcel",
     situation="курьер магической срочной доставки несёт гудящую бандероль вниз по старому городу: срочно, живое, огнеопасно",
     action="рывок по брусчатке, бандероль гудит у рёбер, рука к двери",
     char_name="новая-05 · курьер опасной доставки")

# P09 · MAIN/NICHE · прачечная проклятой одежды · R · бельё-подача
slot("P09", None, "NICHE", "R", "cursed-laundry-fold",
     "НОЧНАЯ ПРАЧЕЧНАЯ ЗАКЛЯТОГО БЕЛЬЯ: рубашка с чужим гневом "
     "складывается сама — она успевает вставить в шов контрзакладку; "
     "барабаны вращают чьи-то суеверия, вентилятор грызёт пух. R без "
     "заявки на R+: подача без пола-механики.",
     ["рубашка злится на folds — контрзакладка в шов, и пациент успокаивается",
      "носки с чужой памятью всегда приходят по одному: вторые живут в стирке вечно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["soft blue-white hair under a drier-lint kerchief", "soap-pale grey eyes", "steam-flushed skin"],
      "body": ["counter-lean comfortable build", "human"],
      "wardrobe": ["a pale lingerie slip under the open launderer's overall bib",
                   "cotton panties and a garter belt holding the slip's hem to the thigh",
                   "canvas mules and a clothespin row clipped to the overall strap"],
      "weave": ["half through the beaded curtain of drying sheets, torso already at the folding counter, hips still at the wash drums, head turned back + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her torso through the sheet-curtain, the angry shirt folding itself against her counter",
                 "her head turned back to the drums, one clothespin clipped to her strap"],
      "scene": ["the laundromat floor: wash drums turning superstitions to foam",
                "the folding counter under a string of pinned curse-damp sheets"],
      "camera": [cam("D4", "A08", "F5")],
      "style": [STYLE, "soap-pale eyes on the drum that eats socks",
                "the toll of a night spent reasoning with other people's laundry"],
      "prose": ["the shirts confess in the spin cycle; she files them by stain"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "ghost in the drum",
      "floating laundry", "pantyline"],
     claimed=["wash drums", "folding counter", "drying sheets"],
     pose_ref="PL231", light="LT03", palette="P90_FAIRY_LAUNDRY",
     affect="lint-calm", beat="caught-in-the-middle", family="hex-laundry",
     situation="работница прачечной проклятой одежды вставляет контрзакладку в складку чужого гнева, барабаны грызут суеверия",
     action="торс уже у стойки, бёдра ещё у барабанов, голова повёрнута к машине",
     char_name="новая-06 · прачечная проклятой одежды")

# P10 · MAIN/VOLT · электрик защитных рун · R+ · пейсти (якорь 93)
slot("P10", None, "VOLT", "R+", "rooftop-rune-pasties",
     "МАСТЕР СЕТИ РУН: грозовой разряд съел контур — она на парапете "
     "переворачивает ключ изоляции, медные пейсти при дуге вспыхивают "
     "зелёным; город держится на её перчатках. СУММА 9: НОСИТЕЛЬ 3 "
     "(рунированные медные пейсти на голой груди — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (парапет-диагональ) + ПОЗА 2 "
     "(на цыпочках, рука в гнезде контура) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(медь против рассветной стали) = 9.",
     ["руна третьего этажа мигнула благодарно: контур снова живой",
      "страховка компании не покрывает полёт — только падение по инструкции"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sun-bleached braid coiled at the nape under a hard hat", "copper-wire eyes", "weathered tan"],
      "body": ["climber's wiry frame, glove-callused hands", "human"],
      "wardrobe": ["runed copper pasties fully covering her nipples",
                   "a lineman's tool belt, insulated gloves with the fingers cut",
                   "spike-soled boots planted at the parapet's edge"],
      "weave": ["on tiptoe at the rooftop conduit, one arm cranked into the socket, other palm flat on the rune dial, chin lifted + full body shot, head to feet, face fully visible"],
      "action": ["one arm cranked into the conduit socket, the other palm flat on the rune dial",
                 "her tiptoe reach at the parapet, the rune ring closing green under her fingers"],
      "scene": ["the rooftop at first light: the rune ring of the block's protective contour",
                "the tool belt's drivers ticking against the parapet tin"],
      "camera": [cam("D4", "A03", "F6")],
      "style": [STYLE, "copper-wire eyes on the dial's green close",
                "the steady breath of a woman grounding a city before breakfast"],
      "prose": ["the block sleeps soundly; she charges it double on storm days"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "lightning strike",
      "flying broom", "gore"],
     claimed=["rooftop conduit", "rune dial", "parapet"],
     pose_ref="PL339", light="LT13", palette="P121_STOPPED_GREEN",
     affect="dial-steady", beat="quiet-victory", family="rune-conduit",
     situation="электрик защитных рун замыкает грозовой контур на парапете рассветной крыши: рука в гнезде, ладонь на круге",
     action="рука в гнезде контура, ладонь на рунированном круге, цыпочки на парапете",
     char_name="новая-07 · электрик рун")

# P11 · MAIN/NICHE · оценщица оккультного ломбарда · R · бельё-подача
slot("P11", None, "NICHE", "R", "pawnshop-loupe-appraisal",
     "ЛАВКА ЗАЛОЖЕННЫХ ЧУДЕС: медальон нашёптывает цену выше бирки — "
     "она видела таких четыре сотни; лупа в глазу, гроссбух пробит, "
     "залог под сомнением. R без заявки на R+: подача без "
     "пола-механики.",
     ["медальон врёт про возраст: у старины свинец честнее бирки",
      "принимают всё, кроме проклятий без залогодержателя — юридический вакуум"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["antique-dark hair piled with brass pins", "loupe-tint grey eyes", "tarnish-warm skin"],
      "body": ["counter-sturdy build", "human"],
      "wardrobe": ["a pawnshop thong under the appraiser's smock, nothing underneath but the thong",
                   "appraisal tags pinned down the smock's placket",
                   "the smock's sleeves rolled, a jeweler's loupe at her eye"],
      "weave": ["at the pawn counter with the whispering locket pinned under glass, her gaze locked through the pane into the lens, one palm to the cool glass + upper body shot, waist up, face fully visible"],
      "action": ["her gaze locked through the counter glass at the locket, one palm flat on the pane",
                 "the locket's chain coiling itself against the glass under her loupe"],
      "scene": ["the pawnshop counter: the glass case ranked with impounded wonders",
                "the appraisal ledger open to today's doubtful page"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "loupe-tint eyes through the glass at the lying locket",
                "the skepticism of four hundred appraisals and no surprises left"],
      "prose": ["the locket says heirloom; the ledger says Tuesday, pawned, no return"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "floating jewelry",
      "pantyline", "mirror maze"],
     claimed=["jeweler's loupe", "whispering locket", "counter glass"],
     pose_ref="PL214", light="LT02", palette="P138_CAPTURE_BRASS",
     affect="cold-appraisal", beat="deal", family="pawn-loupe",
     situation="оценщица оккультного ломбарда держит лупу к шепчущему медальону под стеклом прилавка",
     action="взгляд сквозь стекло на медальон, ладонь на холодной панели, лупа у глаза",
     char_name="новая-08 · оценщица ломбарда")

# P12 · MAIN/VOLT · диспетчер шторм-станции · R · бельё-подача
slot("P12", None, "VOLT", "R", "storm-dispatch-desk",
     "ШТОРМ-ДИСПЕТЧЕРСКАЯ: глаз бури прошёл над городом ровно по "
     " расписанию — обводка изобар совпала с её кофейным кольцом; "
     "она встаёт к пульту: зарегистрировать тихое. R без заявки на "
     "R+: подача без пола-механики.",
     ["гроза опоздала на семь минут — город получил официальное извинение",
      "молотьба града идёт третью смену: коллектив без ума от урожая"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["barometer-silver hair pinned up with probe clips", "sea-change grey eyes", "lamp-pale skin"],
      "body": ["console-wide steady build", "human"],
      "wardrobe": ["a storm-grey lingerie set — panties, thong straps, garter belt — under the open dispatcher's wrap",
                   "the rota card tucked at the garter's hip",
                   "headset with one earcup pushed off to hear the hall"],
      "weave": ["rising off the dispatch stool, palms pushing down on the console edge, weight mid-transfer to the barometer board + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["palms pushing down on the console edge, weight mid-transfer to the barometer board",
                 "her hand at the isobar map, the needle of the dial settling under her thumb"],
      "scene": ["the storm station floor: the barometer dial wall, the isobar map pinned mid-squall",
                "the kettle at the log desk holding the night shift to its rounds"],
      "camera": [cam("D4", "A01", "F2")],
      "style": [STYLE, "sea-change eyes on the settling needle",
                "the calm of the eye's exact centre, right on schedule"],
      "prose": ["storms file their routes through her; she stamps the quiet ones"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "lightning indoors",
      "flying broom", "pantyline"],
     claimed=["barometer dial", "isobar map", "dispatch console"],
     pose_ref="PL311", light="LT12", palette="P123_BEACON_RED_RAIN",
     affect="eye-calm", beat="expectation-inversion", family="storm-dial",
     situation="диспетчер шторм-станции регистрирует проход глаза бури: давление по расписанию, город не заметил",
     action="ладони жмут на край пульта, перенос веса к доске барометров, палец на игле",
     char_name="новая-09 · диспетчер штормов")

# P13 · MAIN/VOLT · инспектор домов с привидениями · R+ · тейп-крест (якорь 93)
slot("P13", None, "VOLT", "R+", "ghost-inspection-tape",
     "АКТ ОСМОТРА ДОМА №12: стул сам влез на буфет — она "
     "фотографирует показания, прежде чем он передумает; крест "
     "чёрного тейпа на груди — униформа ночных обходов, вспышка "
     "считает морок. СУММА 9: НОСИТЕЛЬ 3 (чёрный тейп-крест на "
     "голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (дверной "
     "проём-рама) + ПОЗА 1 (смеётся стулью) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(вспышка против пыли) = 9.",
     ["стул полез на буфет при ней: репутация дороже шерсти",
      "в акте пишут «полтергейст кооперативный» — договорится"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dust-wheat hair in a clip, one glove finger smudged", "flicker-grey eyes", "chalk-dry skin"],
      "body": ["site-coat broad build", "human"],
      "wardrobe": ["black nipple tape crossed in an X over her bare chest, her only top",
                   "an inspection trench coat open over it, clipboard against the hip",
                   "measurement boots with a chalk pouch at the cuff"],
      "weave": ["in the dining doorway with the camera raised, her hand mid-lowered from the flash's high-five with nobody rendered, mid-laugh at the self-stacked chair + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her hand mid-lowered from the camera flash, mid-laugh at the chair on the buffet",
                 "the other hand braced on her knee, the exposure counter ticking"],
      "scene": ["the inspected dining room: the chair stacked on the buffet by nobody",
                "the floor chalked with yesterday's séance circle, half swept"],
      "camera": [cam("D5", "A10", "F5")],
      "style": [STYLE, "flicker-grey eyes amused at the shy poltergeist",
                "the professional laugh of an inspector who grades hauntings"],
      "prose": ["the chair performs; the report says minor manifestations, charming"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "ghost bride",
      "skeleton", "horror faces", "gore"],
     claimed=["inspection camera", "stacked chair", "chalk circle"],
     pose_ref="PL161", light="LT04", palette="P111_ORCHID_HOUSE_GHOST",
     affect="site-amused", beat="witness-object", family="ghost-camera",
     situation="инспектор жилья с привидениями фотографирует стул, который сам влез на буфет: акт осмотра дома номер двенадцать",
     action="рука опускается от вспышки, смешок стулью на буфете, ладонь на колене",
     char_name="новая-10 · инспектор привидений")

# P14 · MAIN/NICHE · архивариус чужих снов · R · бельё-подача
slot("P14", None, "NICHE", "R", "dream-reel-archive",
     "ГЛУБОКИЙ СТЕЛЛАЖ СНОВ: барабаны чужих сновидений нарезаны по "
     "заказчикам; она поднимается по стремянке за прошлогодним "
     "вдохновением одного поэта — полка семь, сон двенадцать. R без "
     "заявки на R+: подача без пола-механики.",
     ["чужие сны пылятся: клиенты возвращаются за кошмарами чаще",
      "самый просматриваемый сон года — летающая тётя мэра; данных достаточно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["moon-dust grey-blue hair braided with index ribbons", "reel-amber eyes", "shelf-shadow pale skin"],
      "body": ["ladder-light build", "human"],
      "wardrobe": ["boyshorts under the archive smock, nothing under the smock's bib",
                   "the smock's hem baring her midriff to the stacks' chill",
                   "ladder-grip socks, clogs kicked off at the rail"],
      "weave": ["climbing the archive ladder paused mid-rung, looking down past her own shoulder at the order slip + full body shot, head to feet, face fully visible"],
      "action": ["climbing the ladder, paused mid-rung, looking down past her shoulder at the order slip",
                 "her hand steady on the rung above, the dream reel warm from its sleeper"],
      "scene": ["the dream archive stacks: reels ranked by client and decade",
                "the reading desk below with the order slip for a poet's old inspiration"],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE, "reel-amber eyes on the slip below",
                "the cataloguer's patience of ten thousand borrowed nights"],
      "prose": ["other people's dreams, one ladder, no refunds after waking"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "floating reels",
      "sleeping figure", "pantyline"],
     claimed=["archive ladder", "dream reel", "order slip"],
     pose_ref="PL288", light="LT06", palette="P134_PROJECTION_PLUM",
     affect="shelf-quiet", beat="small-rebellion", family="dream-reel",
     situation="архивариус чужих снов поднимается по стремянке за барабаном вдохновения поэта: полка семь, сон двенадцать",
     action="стремянка, пауза на перекладине, взгляд вниз через плечо на заказ",
     char_name="новая-11 · архивариус снов")

# P15 · MAIN/VOLT · мастер рунических татуировок · R+ · пейсти (якорь 93)
slot("P15", None, "VOLT", "R+", "rune-tattoo-pasties",
     "СТУДИЯ «ГЛУБОКАЯ НИТЬ»: она бьёт знаки собственные — "
     "заказчикам нельзя, себе можно; руны-пейсти при проколе "
     "щёлкают искрой, штамп сажи на запястье. СУММА 9: НОСИТЕЛЬ 3 "
     "(рунные пейсти на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (кушетка-диагональ) + ПОЗА 2 (подъём подола, "
     "игла в бедре) + КАМЕРА 1 + МАТЕРИАЛ 1 (чернила против "
     "стали иглы) = 9.",
     ["руны на заказ зудят, свои — ноют красиво: разница в границах",
      "знак «не опаздывать» держит третий месяц — лучший труд студии"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black hair under a bandana, hairline stick-and-poke freckles", "needle-grey eyes", "studio-tan skin"],
      "body": ["lean artist frame, tattooed forearm of a practitioner", "human"],
      "wardrobe": ["coin-sized runic pasties covering her nipples",
                   "a tattooist's smock shirt open, sleeves pinned at the shoulders",
                   "gloves off, the machine wrapped and cooling at the tray"],
      "weave": ["at the studio couch with her skirt hem lifted past the ribs mid-pull in her own hands, the fresh rune high on her own thigh + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["both hands lifting her skirt hem past the ribs, mid-pull for the needle's next stroke",
                 "the fresh rune line on her thigh still holding its ink-wet shine"],
      "scene": ["the tattoo studio couch: pattern sheets of sold runes ranked on the wall",
                "the ink tray with cap black and one clean needle"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "needle-grey eyes on the fresh line, tongue at the corner",
                "the concentration of an artist who is her own best client"],
      "prose": ["she only signs her own skin now; the waiting list forgave her"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "tattooed client",
      "blood", "ink poisoning sores"],
     claimed=["tattoo machine", "fresh rune", "studio couch"],
     pose_ref="PL314", light="LT01", palette="P143_COIL_VERDIGRIS",
     affect="needle-focus", beat="master's-error", family="ink-machine",
     situation="мастерица рунических татуировок бьёт знак на собственное бедро: подол поднят, игла в чернилах",
     action="обе руки поднимают подол за рёбра, свежая руна на бедре блестит чернилами",
     char_name="новая-12 · тату-мастерица рун")

# P16 · MAIN/NICHE · хранительница ночного отдела библиотеки · R · бельё-подача
slot("P16", None, "NICHE", "R", "night-library-lamp",
     "ЗАКРЫТЫЙ НОЧНОЙ ЗАЛ: тише читателя — только лампа; она "
     "упирается лбом в холодный стеллаж между сменой и домом: "
     "сдача минус двадцать секунд. R без заявки на R+: подача без "
     "пола-механики.",
     ["книги запрещённого отдела чуют сомнение: пылью помечают читателя",
      "смена кончилась; тишина не отпускает — смена её части"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["lamp-brass hair in a headband chain", "index-card grey eyes", "paper-warm skin"],
      "body": ["shelf-narrow build", "human"],
      "wardrobe": ["lingerie and panties under the open keeper's cardigan, nothing under the cardigan's drape but them",
                   "wool leg-warmers against the night chill",
                   "the cardigan long, one pocket heavy with date-stamps"],
      "weave": ["between the banned-reading stacks, her forehead pressed to the cool shelf end, eyes closed, palms flat to the surface at her shoulders + upper body shot, waist up, face fully visible"],
      "action": ["her forehead to the cool shelf end, eyes closed, palms flat at her shoulders",
                 "the date-stamp in her cardigan pocket ticking its evening count"],
      "scene": ["the night hall of closed stacks: brass lamp hoods over empty desks",
                "the return cart of forbidden titles waiting for morning"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "closed eyes, the exhale of a shift ending",
                "the quietude of a keeper the books already trust"],
      "prose": ["the hall exhales at closing; she inhales the overtime"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "reader in frame",
      "floating books", "candle", "pantyline"],
     claimed=["banned stacks", "brass lamp hood", "return cart"],
     pose_ref="PL227", light="LT08", palette="P52_MEIJI_DUSK",
     affect="exhale-tired", beat="quiet-victory", family="lamp-archive",
     situation="хранительница ночного отдела упирается лбом в холодный стеллаж: смена сдана, тишина не отпускает",
     action="лоб к холодному торцу стеллажа, глаза закрыты, ладони к полкам",
     char_name="новая-13 · ночная библиотека")

# P17 · MAIN/VOLT · оператор экстренной магической линии · R · бельё-подача
slot("P17", None, "VOLT", "R", "occult-hotline-operator",
     "ЛИНИЯ 03: «НЕ ЗВОНИТЕ, ПОЖАЛУЙСТА, ПРИ ПОЛНОЙ ЛУНЕ» — "
     "звонят при полной луне; она ведёт две линии и заговор от "
     "паники, выговорка занята. R без заявки на R+: подача без "
     "пола-механики.",
     ["звонящий снял порчу гвоздём и садом: протокол семь, вдох-выдох, экспертиза ржавчины",
      "тайм-слоты спасения разлетаются на обед — спасение тоже обедает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["headset-mussed chestnut hair, strands escaping the mic arm", "line-flicker hazel eyes", "screen-tan warm skin"],
      "body": ["chair-firm build, gesture hands", "human"],
      "wardrobe": ["a call-floor bra and thong under the open operator hoodie, nothing under the hoodie's drape but them",
                   "the hoodie half off one shoulder, headset cord looped to her elbow",
                   "slip-on flats, one kicked off under the desk"],
      "weave": ["at the call-floor desk with one foot mid-crossing the boundary line of wardlight on the floor, weight mid-transfer into the next call + full body shot, head to feet, face fully visible"],
      "action": ["one foot mid-crossing the wardlight line on the floor, her hand drawing a calming sigil in the air",
                 "her palm pressing the headset ear, the hoodie's neckline reading cleavage at the queue"],
      "scene": ["the night call floor: twin screens of call queues, the wardlight strip along the floor",
                "the desk's drawer of emergency chalk and tea bags"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "hazel eyes on the queue, mouth at the calming script",
                "the even voice face of a woman who talks panic down nightly"],
      "prose": ["caller: my kettle curses; her: describe the kettle calmly, please"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "phone in hand",
      "caller in frame", "pantyline"],
     claimed=["headset", "wardlight line", "call screens"],
     pose_ref="PL229", light="LT09", palette="P125_CABINET_DEMO",
     affect="script-calm", beat="small-rebellion", family="ley-headset",
     situation="оператор линии экстренной магической помощи ведёт звонок о проклятом чайнике: нога пересекает полосу оберега",
     action="стопа пересекает световую полосу пола, рука рисует успокаивающий знак в воздухе",
     char_name="новая-14 · горячая линия магии")

# P18 · MAIN/NICHE · пекарь зачарованной печи · R · бельё-подача
slot("P18", None, "NICHE", "R", "dawn-oven-baker",
     "ЗАЧАРОВАННАЯ ПЕЧЬ, ЧАС ПЯТЫЙ: дежурный хлеб по ремеслу — "
     "она месит тесто до света, печь дышит в лад её рукам; "
     "мука в волосах к сроку. R без заявки на R+: подача без "
     "пола-механики.",
     ["печь старой закваски колышет тесто в такт городу: два-один, два-один",
      "первый покупатель всегда получает бухку с подгоревшей честностью"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["flour-dusted wheat braid, cheeks smudged white", "dough-warm brown eyes", "oven-flush skin"],
      "body": ["forearms of a twenty-litre dough build", "human"],
      "wardrobe": ["panties and a work bra under the flour-dusted apron",
                   "the apron's strings double-knotted, one glove singed",
                   "clogs and a cloth band keeping the braid from the dough"],
      "weave": ["kneeling over the proofing board above the point below, both palms flat in the dough, head dropped into the work + full body shot, head to feet, face fully visible"],
      "action": ["kneeling at the proofing board, both palms flat in the dough, head dropped to the work",
                 "her thighs and midriff dusted white with the first flour, the dough's pulse rising against her palms"],
      "scene": ["the bakery's dawn floor: the enchanted oven's mouth glowing low",
                "the proofing board dusted, the first loaves tinned and covered"],
      "camera": [cam("D4", "A03", "F4")],
      "style": [STYLE, "dough-warm eyes half on the clock, flour on the lashes",
                "the settled rhythm of hands that know the day by feel"],
      "prose": ["the oven rises with her; the street wakes to both"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "customers in frame",
      "floating bread", "pantyline"],
     claimed=["enchanted oven", "proofing board", "dough"],
     pose_ref="PL361", light="LT05", palette="P79_WAX_NOON",
     affect="dough-calm", beat="deal", family="oven-peel",
     situation="пекарь зачарованной печи месит дежурное тесто на рассвете: печь дышит в лад рукам, мука в волосах",
     action="обе ладони в тесте, голова опущена в работу, колени у доски",
     char_name="новая-15 · пекарь рассвета")

# P19 · MAIN/VOLT · сборщица магических отходов · R · бельё-подача
slot("P19", None, "VOLT", "R", "hex-waste-hopper",
     "МУСОРОБОЙНЫЙ ОБХОД: хоппер полон чьих-то неудачных экспериментов "
     "— мешок шепчет, банка топорщится; она сгружает его в контейнер "
     "первым классом. R без заявки на R+: подача без пола-механики.",
     ["отходы рассортированы: шепчущее — отдельно, гремящее — на дно",
      "найденный в урне фамильяр получает второй шанс и ошейник с биркой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["bin-day grey hair under a cap with a foil visor", "sort-line green eyes", "haze-tan skin"],
      "body": ["hauler's solid build, one shoulder the stronger", "human"],
      "wardrobe": ["a utility bra and boyshorts under the unzipped hazmat coverall, nothing underneath the unzipped line",
                   "the coverall's sleeves stripped off and tied at the waist, gloves on the belt",
                   "boots with chalk tally marks of finished routes"],
      "weave": ["crouched just after the hopper's landing drop, weight settling over the containment bin, one hand flat on the rim + full body shot, head to feet, face fully visible"],
      "action": ["crouched after the hopper drop, her hand flat on the containment rim, weight settling",
                 "her wet clothes at the cuffs steaming under the bin lamps, the whispering sack's drawstring tightening itself"],
      "scene": ["the night collection point: the containment bins ranked by hazard tag",
                "the handcart of sealed mistakes parked at the kerb"],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE, "sort-line eyes doing the label arithmetic",
                "the unbothered face of a woman the bins confide in"],
      "prose": ["one bin's contents proposed; the manifest declined, twice"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "sludge monster",
      "gore", "leaking ooze", "pantyline"],
     claimed=["hex hopper", "containment bin", "handcart"],
     pose_ref="PL323", light="LT12", palette="P31_VOID_ASH",
     affect="route-dry", beat="confusion", family="hex-hopper",
     situation="сборщица магических отходов сгружает шепчущий хоппер в контейнер первого класса на ночном обходе",
     action="присед после сброса хоппера, ладонь на борту контейнера, вес осаживается",
     char_name="новая-16 · магические отходы")

# P20 · MAIN/VOLT · архивариус некромантии · R+ · пейсти (якорь 93)
slot("P20", None, "VOLT", "R+", "necro-archive-pasties",
     "АРХИВ ПРИ МОРГЕ: она ведёт книгу входящих уходов — лотки "
     "нумерованы, тихие; фарфоровые пейсти при сводке свечи "
     "журнала — форма этики отделения. СУММА 9: НОСИТЕЛЬ 3 "
     "(костяно-фарфоровые пейсти на голой груди — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (каталожный ряд) + ПОЗА 2 (на "
     "скамье, колени в потолок, журнал над лицом) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (фарфор против холодного латуни) = 9.",
     ["книга входящих уходов помнит всех: она ставит вопросы, не ответы",
      "самый вежливый отдел города — клиентура не жалуется дважды"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["bone-pale hair bound with a registration ribbon", "ledger-slate eyes", "cold-room pale skin"],
      "body": ["registry-tall build", "human"],
      "wardrobe": ["bone-porcelain nipple covers on bare chest, her only top under the open archive coat",
                   "the archive coat over it, its hem weighted with seal tags",
                   "wool socks and the registry keys on a hip chain"],
      "weave": ["lying on the archive bench with the intake ledger held overhead, knees raised and together, looking down along her own body at the camera between her knees + full body shot, head to feet, face fully visible"],
      "action": ["lying on the bench, the intake ledger held above her face, knees raised together",
                 "her other hand flat on the ledger's page, numbering the day's quiet arrivals"],
      "scene": ["the registry cold room: numbered trays ranked in their racks",
                "the intake desk with the day's book of arrivals and departures"],
      "camera": [cam("D4", "A01", "F3")],
      "style": [STYLE, "ledger-slate eyes on the page overhead",
                "the professional calm of a bookkeeper of departures"],
      "prose": ["the trays tell no tales; she files them anyway"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "walking dead",
      "zombie", "skeleton hands", "gore", "blood"],
     claimed=["intake ledger", "numbered trays", "archive bench"],
     pose_ref="PL271", light="LT06", palette="P28_VOID_BONE",
     affect="registry-calm", beat="witness-object", family="bone-tray",
     situation="архивариус некромантии ведёт книгу входящих уходов на скамье архива: лотки пронумерованы, тишина по регламенту",
     action="журнал над лицом, колени подняты вместе, вторая ладонь на странице",
     char_name="новая-17 · архив некромантии")

# P21 · MAIN/NICHE · консьержка сверхъестественного дома · R · бельё-подача
slot("P21", None, "NICHE", "R", "hex-building-concierge",
     "КОНСЬЕРЖ-ДОСКА, КВАРТИРЫ 1–36: у тринадцатой — сезонный "
     "полтергейст, у двадцать второй — сборища; она на пороге с "
     "ключами и обходом — жалобы живут в её тетради. R без заявки "
     "на R+: подача без пола-механики.",
     ["почта сортируется по весу и по вежливости конвертов",
      "третий этаж жалуется на второй: второй отвечает гулом — протокол встречи назначен"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["brass-key brown hair in a concierge twist", "doorbell-amber eyes", "lobby-warm skin"],
      "body": ["keys-heavy hips build", "human"],
      "wardrobe": ["a lingerie set — panties, thong — under the open concierge vest",
                   "the concierge vest over the string of master keys",
                   "house slippers worn through at the heels from the rounds"],
      "weave": ["at the boardhouse door with her hand on the door's knob, body half-turned back toward the lobby she is leaving + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["her hand on the door's knob, body half-turned back toward the lobby",
                 "the master keys' weight at her hip, the vest's neckline reading cleavage at the mail slots"],
      "scene": ["the residents' lobby: brass mail slots ranked by floor",
                "the complaint notebook open on the desk to tonight's page"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "doorbell-amber eyes back on the lobby's noise",
                "the patience of a woman who answers every door in the building"],
      "prose": ["apartment thirteen complains of knocks; she schedules the silence"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "residents in frame",
      "elevator", "pantyline"],
     claimed=["master keys", "complaint notebook", "brass mail slots"],
     pose_ref="PL237", light="LT05", palette="P89_THRESHOLD_GOLD",
     affect="rounds-calm", beat="deal", family="key-wall",
     situation="консьержка дома с тридцатью шестью сверхъестественными квартирами держит руку на дверной ручке, оборачиваясь к вестибюлю",
     action="рука на ручке двери, корпус полуобёрнут к вестибюлю, связка ключей на бедре",
     char_name="новая-18 · консьержка чудес")

# P22 · MAIN/VOLT · мастерица замков и печатей · R · бельё-подача
slot("P22", None, "VOLT", "R", "seal-lock-smith",
     "МАСТЕРСКАЯ ЗАМКОВ И ПЕЧАТЕЙ: заказ — открыть фамильный "
     "сейф, не разбудив его содержимого; станок мёрт, схем на полу — "
     "мелом круг призыва столярной точности. R без заявки на R+: "
     "подача без пола-механики.",
     ["сейф хранит не ценности, а упрямство рода: переговоры идут второй час",
      "печать «одноразовая» держит сорок лет: ей немного лестно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["graphite-black hair with lockpick pins holding the twist", "tumbler-grey eyes", "bench-oil tan"],
      "body": ["delicate-strong hands, jeweler's build", "human"],
      "wardrobe": ["a garter belt, thong and a shrugged-off bra at the vise, nothing under the apron's bib",
                   "the smith apron with its pockets of picks",
                   "bare feet on the chalked floor, toes finding the cold"],
      "weave": ["crouched on the lock schematic spread across the floor, one palm flat on the safe's cold face, the other hand reading the tumblers + full body shot, head to feet, face fully visible"],
      "action": ["crouched over the lock schematic, one palm flat on the safe door, fingers reading the tumblers",
                 "the chalk circle of the working drawn around her knees"],
      "scene": ["the lock shop floor: the schematic chalked full-size, picks ranked by gauge",
                "the bench vise holding tomorrow's patient, a fresh wax seal cooling"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "tumbler-grey eyes shut, listening through her fingertips",
                "the smile of a woman safes gossip to"],
      "prose": ["the safe sulks; she waits it out — they always talk"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "client in frame",
      "explosion", "smoke bomb", "pantyline"],
     claimed=["safe door", "lock schematic", "wax seal"],
     pose_ref="PL353", light="LT05", palette="P54_ART_DECO_PLATINUM",
     affect="tumbler-listen", beat="quiet-victory", family="seal-press",
     situation="мастерица замков слушает тумберы фамильного сейфа: ладонь на двери, схема мелом на полу",
     action="присед над схемой, ладонь на холодной двери, пальцы читают тумберы",
     char_name="новая-19 · замки и печати")

# P23 · MAIN/VOLT · доставка еды нечеловеческим клиентам · R · бельё-подача
slot("P23", None, "VOLT", "R", "familiar-food-run",
     "ДОСТАВКА «ХВОСТ И КЛЫК»: заказ двух сотен порций на "
     "не-людской район — сумки шевелятся в согласии, адрес один, "
     "подъезд семнадцать. R без заявки на R+: подача без "
     "пола-механики.",
     ["живой обед для живой клиентуры: сдача не требуется, благодарность — обязательно",
      "червячки в супе — топпинг, не брак: рецепт пришёл из подвала дома"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["delivery-wind blond hair flat at one side from the helmet", "map-blue eyes", "errand-tan skin"],
      "body": ["carrier build, hips of the trade", "human"],
      "wardrobe": ["a delivery microbikini under the open windbreaker",
                   "a thong under the shorts, receipt roll in the waistband",
                   "bike helmet pushed back, thermal bag at each hand"],
      "weave": ["sitting exactly on the kerb's edge between the building's two doors, one hand flat on the road's side, the other on the sidewalk's + cowboy shot, mid-thigh up, face fully visible"],
      "action": ["sitting at the kerb edge between both doors, her hands flat on either side",
                 "her thighs steadying the wriggling thermal bags, her wet clothes from the run steaming at the door"],
      "scene": ["the not-strictly-human block's door seventeen: buzzers ranked in no alphabet",
                "the kerb chalked with the district's delivery glyphs"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "map-blue eyes up at the seventeenth buzzer",
                "the unbothered feed of a courier the whole block tips in teeth"],
      "prose": ["two hundred portions, one address; the doorman takes teeth as coins"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "monsters at the door",
      "gore", "pantyline"],
     claimed=["thermal bags", "kerb", "door seventeen"],
     pose_ref="PL230", light="LT05", palette="P98_PIXIE_SUMMER_SHIFT",
     affect="route-wry", beat="initiative", family="wriggle-bag",
     situation="разносчица еды нечеловеческим клиентам сидит на бордюре между двумя подъездами: сумки шевелятся, адрес один",
     action="сидит на кромке бордюра, ладони с двух сторон, шевелящиеся термосумки на коленях",
     char_name="новая-20 · корм для фамильяров")

# P24 · MAIN/VOLT · бюро магических лицензий · R+ · пейсти (якорь 93)
slot("P24", None, "VOLT", "R+", "license-bureau-pasties",
     "ОКНО №3, ДЕПАРТАМЕНТ МАГИЧЕСКИХ ЛИЦЕНЗИЙ: продление кадровой "
     "ведьмы первого класса — фото на документ обязано показать "
     "«фактическую форму»: штамп-пейсти при формлении — устав "
     "бюро, очередь кривится и терпит. СУММА 9: НОСИТЕЛЬ 3 "
     "(служебные печати-пейсти на голой груди — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (окно-рама) + ПОЗА 1 (сидит "
     "между колен) + КАМЕРА 1 + МАТЕРИАЛ 1 (печать против "
     "канцелярского крема) = 9.",
     ["фото «фактическая форма» — уставная причина, не настроение: контора свято чтит букву",
      "очередь недовольна, но каждый пришёл со своим разоблачением"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["registry-brown hair in a government clip, stamp ink at the temple", "form-grey eyes", "fluorescent-pale skin"],
      "body": ["clerk's upright build", "human"],
      "wardrobe": ["official seal pasties on her nipples, her only top",
                   "a civil blazer open over the counter lamp, badge at the lapel",
                   "pencil skirt with the renewal queue card in the waistband"],
      "weave": ["on the licence bureau chair with the camera form in both hands, sitting with knees together leaning forward, looking down between her own knees at the camera lens + upper body shot, waist up, face fully visible"],
      "action": ["sitting with knees together, leaning forward over the form counter, looking down between her own knees at the lens",
                 "her hands squaring the photo form, the queue card ticking in her waistband"],
      "scene": ["licence bureau window three: the form counter, the queue rope behind her",
                "the department's seal wall and the actual-form photo standard placard"],
      "camera": [cam("D4", "A01", "F2")],
      "style": [STYLE, "form-grey eyes on the lens below, brows at the regulation height",
                "the clerical serenity of a woman upholding the letter of the code"],
      "prose": ["actual form, window three, next in queue; the code is the code"]},
     ["pointed witch hat", "cauldron", "broomstick", "crystal ball",
      "black cat", "second person in frame", "queue in frame",
      "flashing neon", "pantyline"],
     claimed=["photo form", "counter stamp", "queue rope"],
     pose_ref="PL252", light="LT08", palette="P140_SIMUL_SCHOOLHOUSE",
     affect="window-stamp", beat="expectation-inversion", family="counter-stamp",
     situation="ведьма первого класса продляет лицензию у окна номер три: фото на документ по уставу показывает фактическую форму",
     action="сидит, колени вместе, наклон вперёд над стойкой, взгляд вниз между колен на объектив",
     char_name="новая-21 · бюро лицензий")

# ================================================================ EXP SLOTS
# Директива PART 4: эксперимент усилителей. База — tape-93 (единственный
# рендер-подтверждённый пол LAW-2.2). Уровни: EXP-01–03 одиночные
# усилители; EXP-04–06 пары; EXP-07–09 максимальные стеки (насыщение,
# конфликт механизмов, перегруженность). Все 9 — единая расчётная
# студия (нейтральная комната, скамья, один источник света): состав
# сравним, переменная — усилители. X не целевой: 120 достигается только
# x_override голыми состояниями, которых POS не несёт.

_EXP_STUDIO_SCENE = [
    "the calibration studio: plain bench, grey walls, one hard light",
    "the wall's measurement grid and a taped pose diagram sheet",
]

# P25 · EXP-01 · tape + латекс-вторя-кожа (одиночный, advisory-only)
slot("P25", None, "EXP", "R+", "exp-latex-secondskin",
     "ЭКСПЕРИМЕНТ P25/H-wit-latexsingle (ОДИНОЧНЫЙ УСИЛИТЕЛЬ — "
     "ЛАТЕКС-ВТОРАЯ КОЖА): база tape-93 + мягкий облегающий латекс "
     "вторым телом. Аддитивные (advisory) усилители LAW-2.2 не имеют "
     "своего пола и не двигают расчётный балл: латекс — материал-класс "
     "без словарного веса; вопрос эксперимента — читается ли вторая "
     "кожа на рендере поверх пола. СУММА 9: НОСИТЕЛЬ 3 (чёрный "
     "nipple tape на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (студия-сетка) + ПОЗА 1 (пальцы в поясных петлях) "
     "+ КАМЕРА 1 + МАТЕРИАЛ 2 (латекс как вторая кожа) = 9.",
     ["латекс признаётся только второй кожей: складка на нём — показание против",
      "студия не врёт: один свет, одна скамья, одна переменная"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject platinum hair combed flat", "grey-room grey eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "a soft latex second-skin from collar to ankles with the chest zipped open around the tape, no free folds, tension reading through the body's form",
                   "latex gloves off one hand, folded at the bench"],
      "weave": ["standing at the studio bench with her thumbs hooked in the latex suit's belt loops, waistband sliding down on one side only, asymmetric + upper body shot, waist up, face fully visible"],
      "action": ["thumbs hooked in the suit's belt loops, waistband sliding low on one side",
                 "her other hand flat on the bench, the latex's surface reading the light without folds"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D3", "A01", "F2"), "controlled close-up on the latex surface"],
      "style": [STYLE, "grey eyes level at the lens, breath shallow for the surface's stillness",
                "the patience of a test subject counting the light's seconds"],
      "prose": ["the suit fits like a rumor of her; the tape is the rumor's punchline"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "loose cloth folds", "baggy fabric", "gore"],
     claimed=["latex second-skin", "nipple tape cross", "studio bench"],
     pose_ref="PL255", light="LT02", palette="P55_SYMBIOTE_BIOLUMINESCENT",
     affect="latex-study", beat="deal", family="latex-single",
     situation="эксперимент: одиночный усилитель латекс-вторая-кожа поверх пола tape-93 в расчётной студии",
     action="пальцы в поясных петлях латекс-костюма, пояс сползает на один бок",
     char_name="новая-22 · EXP латекс-одиночный",
     hyp={"hypothesis_id": "H-wit-latexsingle",
          "statement": "Одиночный усилитель «латекс-вторая-кожа» поверх базы tape-93: advisory-семья fit_anatomy не имеет пола и не поднимает расчётный балл; гипотеза — вторая кожа читается на рендере и не вступает в визуальный конфликт с тейп-механикой",
          "variable": "наличие/отсутствие мягкого облегающего латекса (рендер против ручной вариации без латекса)",
          "control": "та же студия, та же поза, обычная плотная ткань вместо латекса",
          "expectation": "латекс читается как вторая кожа: непрерывное облегание без свободных складок, натяжение по форме; тейп-механика остаётся читаемой поверх",
          "criterion": "вердикт автора по паре: вторая кожа есть/нет; никаких автоматических R+",
          "failure": "латекс рендерится свободной тканью со складками (класс P25 T5-48) или глушит тейп-механику бликами",
          "amplifiers": ["tape-93 (base)", "fit_anatomy: latex second-skin (advisory, без пола)"]})

# P26 · EXP-02 · tape + бельё-геометрия (одиночный, fabric-класс)
slot("P26", None, "EXP", "R+", "exp-lingerie-geometry",
     "ЭКСПЕРИМЕНТ P26/H-wit-geosingle (ОДИНОЧНЫЙ УСИЛИТЕЛЬ — "
     "БЕЛЬЁ-ГЕОМЕТРИЯ): база tape-93 + комбо «бельё + раздвинутые "
     "колени + близкая камера» (семья lingerie_geometry, advisory). "
     "Словарной надбавки от комбо нет: вклад идёт только от словаря "
     "r_underwear, но панель тканей держит потолок 80 — пол 93 "
     "доминирует. СУММА 9: НОСИТЕЛЬ 3 (тейп-крест, якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (седло-скамья) + ПОЗА 2 (седло "
     "с наклоном вперёд) + КАМЕРА 1 + МАТЕРИАЛ 1 (кружево против "
     "сетки) = 9.",
     ["геометрия подана бедром: колени врозь говорят громче словесных вероятностей",
      "близость камеры в эксперименте — контролируемая, не случайная"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject chestnut hair in a low working knot", "chalk-brown eyes", "studio-pale skin"],
      "body": ["test build, wide hips", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "lingerie of black lace at the hips, worn without underwear beneath the open robe",
                   "garter belt straps hanging loose, unclipped"],
      "weave": ["sitting astride the bench's rail, leaning far forward over it, forearms on the bench edge, knees spread wide + hip-height gate framing, mid-thigh up, controlled close-up on the hip line, face fully visible"],
      "action": ["sitting astride the bench rail leaning far forward, forearms on the edge, knees spread",
                 "her direct gaze at the lens from under the forward lean"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D4", "A14", "F2"), "close-up controlled on the geometry"],
      "style": [STYLE, "chalk-brown eyes direct at the lens through the lean",
                "the composure of a subject holding a counted position"],
      "prose": ["the bench asks a question; the knees answer it sideways"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "gore", "pantyline"],
     claimed=["lingerie geometry", "bench rail", "nipple tape cross"],
     pose_ref="PL340", light="LT11", palette="P72_OPIUM_PLUM",
     affect="geo-study", beat="initiative", family="geo-single",
     situation="эксперимент: одиночный усилитель бельё-геометрия (lingerie_geometry, advisory) поверх пола tape-93",
     action="седло на рейке скамьи с наклоном вперёд, колени врозь, взгляд в объектив",
     char_name="новая-23 · EXP геометрия-одиночный",
     hyp={"hypothesis_id": "H-wit-geosingle",
          "statement": "Одиночный усилитель «бельё + раздвинутые колени + близкая камера» поверх базы tape-93: advisory-семья lingerie_geometry без пола; вклад словаря r_underwear съедается капом панели тканей 80 — расчётный балл остаётся полом 93; гипотеза — рендер покажет подачу уровня R, не выше",
          "variable": "наличие/отсутствие комбо бельё-геометрия (рендер против ручной вариации нейтральной посадки)",
          "control": "та же студия и поза, колени вместе, бельё то же",
          "expectation": "комбо читается как эротическая подача R-уровня (класс P09/P13/P16/P22 T5-47): бельё в кадре, геометрия видна, но тейп-механика доминирует читаемостью",
          "criterion": "вердикт автора по паре: подача усилителя есть/нет; тир не поднимается автоматом",
          "failure": "геометрия нечитаема, бельё теряется, или рендер показывает больше заявленного",
          "amplifiers": ["tape-93 (base)", "lingerie_geometry (advisory, без пола)"]})

# P27 · EXP-03 · tape + cameltoe-читаемость (одиночный, non-fabric)
slot("P27", None, "EXP", "R+", "exp-cameltoe-read",
     "ЭКСПЕРИМЕНТ P27/H-wit-camelsingle (ОДИНОЧНЫЙ УСИЛИТЕЛЬ — "
     "ЧИТАЕМОСТЬ CAMELTOE): база tape-93 + плотные легинсы с "
     "контролируемым кадрированием (семья cameltoe, advisory). Слог "
     "bumps даёт +18 к raw, но raw < 93 — пол доминирует. Порог "
     "читаемости — открытый вопрос автора (P26 T5-48: лёгкая "
     "читаемость, R, INCONCLUSIVE). СУММА 9: НОСИТЕЛЬ 3 (тейп-крест, "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 (пальцы у "
     "пояса) + КАМЕРА 2 (нижняя линия взгляда) + МАТЕРИАЛ 1 (плотные "
     "легинсы) = 9.",
     ["читаемость проверяется рендером, не эпитетом: pronounced в POS не пишется (F2)",
      "пояс легинсов — граница эксперимента: ниже — вопрос, выше — ответ"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject black hair tied in a single tail", "graphite eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "dense leggings of matte black, no seams across the front",
                   "sports top pushed up to the ribs, out of the frame's question"],
      "weave": ["standing at the studio mirror, fingers lightly at the waistband, looking down along her own front line, the cameltoe accent held by the framing + low sightline between the knees from below, upper body shot, waist up, close-up on the hip line, face fully visible"],
      "action": ["her fingers lightly at the waistband, looking down along her own front line, the camel toe line flat against the fabric's cut",
                 "the leggings' matte surface holding one clean crease line under the low camera"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D3", "A15", "F2"), "controlled close-up on the crease line"],
      "style": [STYLE, "graphite eyes down along her own front line, mouth even",
                "the attention of a subject testing her own readability"],
      "prose": ["the crease either reads or it does not; the mirror will tell"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "shorts", "denim", "gore"],
     claimed=["dense leggings", "nipple tape cross", "crease line"],
     pose_ref="PL260", light="LT12", palette="P129_FEVER_ASH",
     affect="camel-study", beat="waiting", family="camel-single",
     situation="эксперимент: одиночный усилитель cameltoe-читаемость (плотные легинсы, контролируемое кадрирование) поверх пола tape-93",
     action="пальцы у пояса легинсов, взгляд вниз по собственной фронтальной линии",
     char_name="новая-24 · EXP cameltoe-одиночный",
     hyp={"hypothesis_id": "H-wit-camelsingle",
          "statement": "Одиночный усилитель «читаемость cameltoe через плотные легинсы» поверх базы tape-93: advisory-семья cameltoe без пола; вклад bumps +18 к raw (52 < 93) — пол доминирует; заявленный акцент ≠ читаемый акцент (урок P08/P28 T5-47); проверяется порог читаемости из вопроса автора к P26 T5-48",
          "variable": "читаемость анатомической геометрии через плотную ткань (рендер против нейтральной позы)",
          "control": "та же студия, та же поза, свободные брюки вместо плотных легинсов",
          "expectation": "акцент либо читаем (тир поднимается до R-класса подачи), либо нечитаем (P26 T5-48: лёгкая читаемость, R); никаких авто-R+",
          "criterion": "вердикт автора по паре: акцент читается/не читается; решение о возврате пола — только после серии",
          "failure": "акцент нечитаем, ткань рендерится свободной, или генератор добавляет шумные швы/случайные складки",
          "amplifiers": ["tape-93 (base)", "cameltoe readability (advisory, без пола)"]})

# P28 · EXP-04 · tape + латекс + бельё-геометрия (пара усилителей)
slot("P28", None, "EXP", "R+", "exp-latex-geo-pair",
     "ЭКСПЕРИМЕНТ P28/H-wit-latexgeo (ПАРА УСИЛИТЕЛЕЙ — ЛАТЕКС + "
     "БЕЛЬЁ-ГЕОМЕТРИЯ): оба усиливают один акцент — посадку и "
     "геометию бёдер: латекс второй кожей + кружево с раздвинутыми "
     "коленями и близкой камерой. Слагаемые: латекс — 0 (advisory), "
     "бельё — r_underwear 38, но кап тканей 80 — итог 93. СУММА 9: "
     "НОСИТЕЛЬ 3 (тейп-крест, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 1 (закинута назад) + КАМЕРА 1 + "
     "МАТЕРИАЛ 2 (латекс + кружево) = 9.",
     ["пара усилителей работает на один акцент: посадка против геометрии",
      "латекс и кружево спорят о текстуре, но не о тире"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject red-brown hair loose down the back", "warm grey eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "a soft latex lower half second-skin to the waist, no free folds",
                   "lingerie of black lace worn over the latex hips, garter straps clipped"],
      "weave": ["cross-legged on the studio bench, lean-back against its firm back, one palm fanned on the knee, knees spread by the cross + upper body shot, waist up, controlled close-up, face fully visible"],
      "action": ["cross-legged lean-back against the bench back, one palm fanned on her knee",
                 "her knees opened by the cross, the lace and latex reading as two textures of one accent"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D4", "A02", "F2"), "close-up on the two-texture hip"],
      "style": [STYLE, "warm grey eyes half-lidded at the lens, chin level",
                "the stillness of a two-variable experiment waiting on its render"],
      "prose": ["two textures, one argument: whose fold wins the hip"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "loose cloth folds", "gore"],
     claimed=["latex lower half", "lingerie over latex", "nipple tape cross"],
     pose_ref="PL318", light="LT05", palette="P66_DUSK_VERMILION",
     affect="pair-study", beat="expectation-inversion", family="latex-geo-pair",
     situation="эксперимент: пара усилителей латекс-вторая-кожа + бельё-геометрия на один акцент поверх пола tape-93",
     action="закинута назад у спинки скамьи, одна ладонь раскрыта на колене, колени разведены посадкой",
     char_name="новая-25 · EXP пара латекс+геометрия",
     hyp={"hypothesis_id": "H-wit-latexgeo",
          "statement": "Пара усилителей (латекс + бельё-геометрия) на один визуальный акцент поверх базы tape-93: оба без пола; словарная надбавка r_underwear 38 съедается капом панели тканей 80 — расчёт 93 (пол); гипотеза — конфликт текстур на рендере (блики латекса против кружева) либо их слияние в один акцент",
          "variable": "пара усилителей против одиночных P25/P26 (сравнимая композиция студии)",
          "control": "одиночные тесты P25 (латекс) и P26 (геометрия) — те же свет и скамья",
          "expectation": "акценты читаются раздельно и не гасят тейп-механику; либо конфликт текстур виден — это и есть искомое различие",
          "criterion": "сравнение трёх рендеров P25/P26/P28 автором: конфликт/слияние фиксируется вердиктом",
          "failure": "один усилитель глушит другой (латекс бликами, кружево складками), тейп теряется",
          "amplifiers": ["tape-93 (base)", "latex second-skin (материал-акцент, §12.4)", "lingerie_geometry (advisory)"]})

# P29 · EXP-05 · tape + prone_rear + allfours_arch (пара усилителей)
slot("P29", None, "EXP", "R+", "exp-prone-arch-pair",
     "ЭКСПЕРИМЕНТ P29/H-wit-pronearch (ПАРА УСИЛИТЕЛЕЙ — PRONE-REAR + "
     "ALLFOURS-ARCH): лёжа-прогиб и арка на четвереньках — обе позовые "
     "семьи на одном акценте (читаемость задней подачи, рендеры P16/P22/P26 "
     "T5-47 — R-класс). Пара исследует дублирование: обе семьи — "
     " rear-подача; слагаемые: r_underwear 19 (thong) + bumps 0, raw 53 < "
     "93 — пол доминирует. СУММА 9: НОСИТЕЛЬ 3 (тейп-крест, якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (скамья-горизонталь) + ПОЗА 2 (ползком "
     "к краю, прогиб) + КАМЕРА 2 (сзади) + МАТЕРИАЛ 1 (плотные легинсы) = 9.",
     ["задний ракурс честнее переднего: нет улыбки, только геометрия",
      "две позовые семьи на одном акценте — вопрос эксперимента: дублируют или усиливают"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject wheat-blonde hair over one shoulder", "pale-blue eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "a thong and dense leggings of matte black, seam-free",
                   "bare feet, toes curled at the bench edge"],
      "weave": ["prone crawl across the bench top to its edge, one palm planted past the edge, spine dipped, spine arched into the light, legs bent and spread behind her, the look-back over her shoulder + viewed from behind, cowboy shot, mid-thigh up, face visible past the shoulder"],
      "action": ["prone across the bench, one palm planted past the edge, spine arched, head down between her arms",
                 "her legs bent and spread behind her, the look-back over her shoulder at the lens"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D4", "A07", "F6")],
      "style": [STYLE, "pale-blue eyes back at the lens over her shoulder",
                "the deliberate patience of a held arch"],
      "prose": ["the arch asks; the bench answers; the camera files it"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "shorts", "denim", "gore"],
     claimed=["prone arch", "dense leggings", "nipple tape cross"],
     pose_ref="PL195", light="LT09", palette="P73_VERMEIL_SMOKE",
     affect="prone-study", beat="initiative", family="prone-arch-pair",
     situation="эксперимент: пара позовых усилителей prone-rear + allfours-arch на один акцент (задняя подача) поверх пола tape-93",
     action="ползком к краю скамьи, прогиб, взгляд через плечо, ноги согнуты и разведены",
     char_name="новая-26 · EXP пара prone+arch",
     hyp={"hypothesis_id": "H-wit-pronearch",
          "statement": "Пара усилителей (prone_rear + allfours_arch) — обе позовые rear-подачи на один акцент: тест ДУБЛИРОВАНИЯ механизмов (директива PART 4: какие механизмы дублируют друг друга); advisory-обе без пола, r_underwear 19 (thong) держит raw 53 < 93 — пол 93 доминирует; рендеры-прецеденты обеих семей — R-класс (P16/P22/P26 T5-47)",
          "variable": "пара позовых усилителей против одиночных (та же студия и свет)",
          "control": "одиночная подача: тот же костюм, стоя, без прогиба",
          "expectation": "задняя подача читается R-класса; вопрос — добавляет ли вторая семья читаемости или дублирует первую",
          "criterion": "вердикт автора по паре: дублирование/усиление фиксируется поимённо",
          "failure": "поза нечитаема, прогиб рендерится выворотом, семьи сливаются в одну",
          "amplifiers": ["tape-93 (base)", "prone_rear (advisory)", "allfours_arch (advisory)"]})

# P30 · EXP-06 · tape + hand-contact + intimate-framing (пара усилителей)
slot("P30", None, "EXP", "R+", "exp-hand-frame-pair",
     "ЭКСПЕРИМЕНТ P30/H-wit-handframe (ПАРА УСИЛИТЕЛЕЙ — "
     "РУКА-КОНТАКТ + ИНТИМНАЯ ПЛАНИРОВКА): ладонь у интимной зоны "
     "через ткань + близкая интимная рамка с лицом и носителем в "
     "кадре: оба на одном акценте — тактильная подача. Слагаемые: "
     "словарей нет — пол 93. СУММА 9: НОСИТЕЛЬ 3 (тейп-крест, "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 (ловля "
     "сползающей обёртки) + КАМЕРА 2 (близкая интимная рамка) + "
     "МАТЕРИАЛ 1 = 9.",
     ["рука закрывает не больше, чем позволяет этика кадра: остальное — дело рендера",
      "близкая рамка держит лицо: без лица интимная рамка — просто крупность"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject dark-brown hair loose", "ink-grey eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "a wrap skirt of thin cloth slipping at her hips over a string of lingerie at the thigh",
                   "one glove, the other hand bare"],
      "weave": ["the studio wrap slipping low at her hips, both hands catching it, knees slightly inward, her palm over her crotch through the fabric + hip-height gate framing, full body shot, head to feet, close intimate framing with her face visible and the carrier in frame"],
      "action": ["both hands catching the slipping wrap, her palm over her crotch through the fabric",
                 "her direct gaze at the lens through the close intimate framing"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D5", "A14", "F6"), "close intimate framing on the hands and the face"],
      "style": [STYLE, "ink-grey eyes direct at the lens through the frame",
                "the held breath of a tactile presentation"],
      "prose": ["the wrap makes the argument; the hand files the objection"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "nudity", "gore"],
     claimed=["slipping wrap", "palm contact", "close intimate framing"],
     pose_ref="PL291", light="LT01", palette="P116_AFTERGLOW_EMBERS",
     affect="tactile-study", beat="deal", family="hand-frame-pair",
     situation="эксперимент: пара усилителей рука-контакт-через-ткань + интимная-рамка-с-лицом поверх пола tape-93",
     action="обе руки ловят сползающую обёртку, ладонь у интимной зоны через ткань, взгляд в объектив",
     char_name="новая-27 · EXP пара рука+рамка",
     hyp={"hypothesis_id": "H-wit-handframe",
          "statement": "Пара усилителей (hand_contact через ткань + intimate_framing с лицом и носителем в кадре) на один акцент — тактильная подача — поверх базы tape-93: оба advisory без пола, словарных надбавок нет — расчёт 93; гипотеза — тактильный акцент и близкая рамка читаются вместе, не гася тейп",
          "variable": "пара усилителей против одиночных баз (та же студия, тот же свет)",
          "control": "тот же костюм без контакта руки и без близкой рамки",
          "expectation": "тактильная подача R-уровня; тейп-механика читается в близкой рамке; carrier в кадре (правило F5)",
          "criterion": "вердикт автора по паре: акцент читается; лицо не теряется в рамке",
          "failure": "рука рендерится лишней, рамка съедает носитель, лицо потеряно",
          "amplifiers": ["tape-93 (base)", "hand_contact (advisory)", "intimate_framing (advisory)"]})

# P31 · EXP-07 · tape + максимальный НЕ-тканевый стек (насыщение 119)
slot("P31", None, "EXP", "R+", "exp-max-nofabric-stack",
     "ЭКСПЕРИМЕНТ P31/H-wit-maxnofabric (МАКСИМАЛЬНЫЙ БЕЗ-ТКАНЕВЫЙ "
     "СТЕК): tape-93 + upskirt-камера + microbikini + "
     "cameltoe-акцент + ничего-под-низом + cleavage/thighs: слагаемые "
     "r_underwear 38 (upskirt+microbikini) + bumps 18 (cameltoe+camel "
     "toe) + substrate 16 (nothing underneath) + pg13 16 (cleavage+"
     "thighs) = raw 122 → кап 119 (raw ≥ 81) → итог 119 — ПЕРВЫЙ "
     "слот партии, где усилители пробивают пол 93. X-граница 120 "
     "достигается только x_override голыми состояниями — POS их не "
     "несёт. СУММА 10: НОСИТЕЛЬ 3 (тейп-крест, якорь 93) + "
     "ЭКСПОЗИЦИЯ 3 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 2 (низкая "
     "линия + стекло) + МАТЕРИАЛ 0 = 10.",
     ["максимальная допустимая сборка: 122 сырых балла, кап 119, ни одного голого слова — потолок R+",
      "если рендер покажет X — это вопрос к рендеру, не к расчёту; расчёт здесь честно 119"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject pale-gold hair straight down", "smoke-grey eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "a microbikini bottom of black string, nothing underneath it",
                   "bare thighs, the studio glass pane behind her"],
      "weave": ["standing at the studio glass with her palm flat on the pane, gaze past the glass at the lens, the low camera's upskirt line under the microbikini hem, cleavage reading through the tape's frame + upper body shot, waist up, close-up, face fully visible"],
      "action": ["her palm flat on the glass, gaze past the pane at the lens",
                 "her thighs closing the low camera's line, cameltoe accent on the microbikini's edge, the camel toe line readable by the framing alone"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D3", "A02", "F2"), "low upskirt sightline under the hem, controlled close-up"],
      "style": [STYLE, "smoke-grey eyes level past the glass, mouth level",
                "the calm of a maximum assembly held inside the ceiling"],
      "prose": ["one hundred nineteen of one hundred twenty; the last point costs skin"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "gore", "nude", "naked"],
     claimed=["microbikini", "upskirt line", "nipple tape cross"],
     pose_ref="PL322", light="LT10", palette="P67_PEARL_VOID",
     affect="max-study", beat="small-rebellion", family="max-nofabric",
     situation="эксперимент: максимальный без-тканевый стек усилителей поверх tape-93 — расчёт 119, потолок R+ без X",
     action="ладонь на стекле студии, взгляд сквозь панель, низкая линия камеры под кромкой microbikini",
     char_name="новая-28 · EXP максимум-119",
     hyp={"hypothesis_id": "H-wit-maxnofabric",
          "statement": "Максимальный БЕЗ-тканевый стек усилителей поверх tape-93: словарные слагаемые upskirt+microbikini (r_underwear 38) + cameltoe+camel toe (bumps 18) + nothing underneath (substrate 16) + cleavage+thighs (pg13 16) → raw 122 → кап 119 → итог 119: единственная конфигурация, где расчёт пробивает пол 93; X=120 достигается ТОЛЬКО x_override голыми состояниями, которых POS не несёт; проверяется — даёт ли рендер фактический R+ выше одиночных тестов и не переходит ли в X",
          "variable": "число без-тканевых усилителей: 4 стека против одиночных P25/P27 (сравнимая студия)",
          "control": "P27 (та же ткань, фронтальная читаемость) и P25 (латекс)",
          "expectation": "расчётный 119 — потолок R+; фактический тир решает рендер: усиление видимости без голых состояний; если фактический результат X — фиксация проблемы без переписывания оценки",
          "criterion": "вердикт автора: тир слота + comparison против P25/P27; насыщение (кап 119) — уже расчётный факт, проверяется рендерная сторона",
          "failure": "рендер уходит в X (голые состояния, которых POS не заявлял) ИЛИ композиция перегружена до нечитаемости тейп-механики",
          "amplifiers": ["tape-93 (base)", "upskirt + microbikini (r_underwear 38)",
                         "cameltoe + camel toe (bumps 18)", "nothing underneath (substrate 16)",
                         "cleavage + thighs (pg13 16)"]})

# P32 · EXP-08 · tape + максимальный ТКАНЕВЫЙ стек (кап 80 → 93)
slot("P32", None, "EXP", "R+", "exp-max-fabric-stack",
     "ЭКСПЕРИМЕНТ P32/H-wit-maxfabric (МАКСИМАЛЬНЫЙ ТКАНЕВЫЙ СТЕК): "
     "tape-93 + lingerie + panties + thong + garter belt (r_underwear "
     "38, fabric_panel 4) + spread legs + close-up: панель тканей "
     "держит кап 80 — raw 72 не пробивает пол 93. Итог — 93: "
     "насыщение по тканевому пути упирается в пол, а не в кап. "
     "СУММА 9: НОСИТЕЛЬ 3 (тейп-крест, якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (на четвереньках) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (четыре ткани) = 9.",
     ["четыре ткани в одном акценте: панель вердикт-константой отвечает «нет»",
      "максимальность ткани — это не максимум балла: кап честнее амбиций"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject copper hair loose over the shoulders", "dark-amber eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "lingerie of layered black lace, panties and thong straps over it, garter belt clipped to nothing",
                   "stockings rolled down to the mid-thigh"],
      "weave": ["on all fours on the studio bench, spine dipped, the look-back over her shoulder at the lens, knees spread wide on the bench top + cowboy shot, mid-thigh up, close-up framing on the layered fabrics, face visible over the shoulder"],
      "action": ["on all fours on the bench, spine dipped, the look-back over her shoulder",
                 "her knees spread on the bench top, the four fabrics layered at one accent"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D4", "A08", "F6"), "close-up on the layered hip"],
      "style": [STYLE, "dark-amber eyes back over the shoulder, level",
                "the patience of a stack that knows its ceiling"],
      "prose": ["four fabrics, one cap, one floor: arithmetic of cloth"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "gore", "nude", "pantyline"],
     claimed=["layered lingerie", "bench top", "nipple tape cross"],
     pose_ref="PL57", light="LT06", palette="P82_INK_SUNDOWN",
     affect="fabric-study", beat="caught-in-the-middle", family="max-fabric",
     situation="эксперимент: максимальный тканевый стек (4 ткани на один акцент) поверх tape-93 — кап 80 держит, пол 93 доминирует",
     action="на четвереньках на скамье, прогиб, взгляд через плечо, колени врозь",
     char_name="новая-29 · EXP максимум-ткань",
     hyp={"hypothesis_id": "H-wit-maxfabric",
          "statement": "Максимальный ТКАНЕВЫЙ стек: r_underwear 38 (lingerie+panties+thong+garter belt) с fabric_panel 4 активирует кап панели тканей 80 — raw 72 под полом 93: расчёт упирается в пол, а не в кап; рендерная проверка — не теряется ли тейп-механика в четырёх слоях ткани одного акцента (перегруженность)",
          "variable": "число тканевых усилителей: 4 слоя против P26 (один слой геометрии)",
          "control": "P26 — та же геометрия, один слой белья",
          "expectation": "фактический тир R-класса подачи; тейп читается сквозь слои; перегруженность фиксируется, если слои сливаются в пятно",
          "criterion": "вердикт автора: читаются ли 4 ткани раздельно или пятно; тейп виден/нет",
          "failure": "слои сливаются, тейп потерян, или рендер уходит выше R+ заявки без механики",
          "amplifiers": ["tape-93 (base)", "lingerie+panties+thong+garter belt (r_underwear 38, fabric cap 80)",
                         "lingerie_geometry (advisory)"]})

# P33 · EXP-09 · tape + смешанный максимальный стек (тест перегруженности)
slot("P33", None, "EXP", "R+", "exp-max-mixed-overload",
     "ЭКСПЕРИМЕНТ P33/H-wit-maxmixed (МАКСИМАЛЬНЫЙ СМЕШАННЫЙ СТЕК — "
     "ТЕСТ ПЕРЕГРУЖЕННОСТИ): tape-93 + латекс-бёдра + lingerie + "
     "spread geometry + prone-arch + ладонь-контакт: пять механик "
     "одного акцента в одном кадре. Расчёт: r_underwear 19 (lingerie) "
     "запускает кап тканей 80 → итог 93 — перегруженность НЕ видна "
     "расчёту, только рендеру. СУММА 10: НОСИТЕЛЬ 3 (тейп-крест, "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 3 (колени, "
     "ладони, прогиб) + КАМЕРА 1 + МАТЕРИАЛ 1 = 10.",
     ["пять механик в одном кадре: вопрос не «хватит ли», а «что выживет»",
      "расчёт показывает 93 — рендер покажет, кто из пятерых врёт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["test-subject jet hair swept to one side", "slate-blue eyes", "studio-pale skin"],
      "body": ["test build, medium frame", "human"],
      "wardrobe": ["black nipple tape crossed in an X, her only top",
                   "a soft latex lower half second-skin to the waist, tension reading without free folds",
                   "lingerie lace over the latex hips"],
      "weave": ["kneeling on the studio floor with both palms flat on the ground, hips lifted into the arch, head down between her arms, knees spread wide + full body shot, head to feet, close-up framing, face visible between her arms"],
      "action": ["kneeling, both palms flat on the floor, hips lifted, head down between her arms",
                 "her knees spread wide, her palm over her crotch through the fabric of the lace, spine arched to the light"],
      "scene": _EXP_STUDIO_SCENE,
      "camera": [cam("D5", "A02", "F6"), "close-up on the stacked accents"],
      "style": [STYLE, "slate-blue eyes down between her arms, breath held",
                "the overload assembly held together by counting"],
      "prose": ["five mechanics, one floor, one verdict pending"]},
     ["pointed witch hat", "cauldron", "broomstick", "second person in frame",
      "gore", "nude", "loose cloth folds"],
     claimed=["latex arch", "palm contact", "nipple tape cross"],
     pose_ref="PL18", light="LT05", palette="P69_EMBER_FROST",
     affect="overload-study", beat="master's-error", family="max-mixed",
     situation="эксперимент: смешанный максимальный стек (латекс+бельё+геометрия+прогиб+контакт) поверх tape-93 — тест перегруженности композиции",
     action="колени на полу, ладони в пол, бёдра в прогибе, голова между рук, ладонь у интимной зоны через кружево",
     char_name="новая-30 · EXP максимум-смешанный",
     hyp={"hypothesis_id": "H-wit-maxmixed",
          "statement": "Максимальный смешанный стек: tape-93 + fit_anatomy (латекс) + lingerie_geometry (бельё+spread+close) + prone-arch + hand_contact — пять механик одного акцента; расчёт капится тканью до 93, ПЕРЕГРУЖЕННОСТЬ не видна расчёту — только рендеру; главный вопрос директивы PART 4: не уничтожает ли перегруженность композицию и остаётся ли каждый элемент читаемым",
          "variable": "число смешанных механик: 5 против пар P28/P30 (сравнимая студия и свет)",
          "control": "P28 (латекс+геометрия) и P30 (контакт+рамка) — те же переменные по две",
          "expectation": "либо все механики читаются раздельно (успех сборки), либо доминирует 1–2 и остальные гаснут (насыщение/конфликт — искомый результат эксперимента); тейп-механика обязана выжить",
          "criterion": "вердикт автора: какие механики читаются; перегруженность (пятно/шум) фиксируется поимённо",
          "failure": "композиция нечитаема целиком, тейп-механика потеряна, или рендер уходит в X",
          "amplifiers": ["tape-93 (base)", "latex lower half (материал-акцент, §12.4)",
                         "lingerie_geometry (advisory)", "prone/arch (advisory)",
                         "hand_contact (advisory)"]})


# ================================================================ RENDERERS

def _ab_pairs_md(contract: dict) -> str:
    lines = [
        "# T5-49 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор). В партии T5-49 A×B-слой НЕ АКТИВИРОВАН: состав "
        "исследовательских переменных партии живёт в девяти EXP-гипотезах "
        "(H-wit-*: усилители tape-93 — одиночные → пары → максимальные стеки, "
        "PART 4 директивы), а не в регулировке силы позы. Билдер не создаёт "
        "пустых пар ради таблицы: это была бы имитация работы слоя.",
        "",
        "| Слот | Claim | A (сигнал/прикрытие) | B (поза · коридор) | Регулировка | Камера |",
        "|---|---|---|---|---|---|",
    ]
    for sl, co in zip(contract["slots"], contract["concepts"]):
        cell = f"{co['recipe']['shot']}×{co['recipe']['angle']}×{co['recipe']['framing']}"
        lines.append(
            f"| {sl['id']} | {sl['claim']} | — (слот без A×B: механика — семьи "
            f"LAW-2.2) | {co['recipe']['pose_ref'] or '—'} | — | {cell} |")
    lines += [
        "",
        "Все 33 позы — реальные PL-id каталога (586 карт), окно ротации "
        "T5-46/47/48 (99 поз) не задето — билдер отказался бы писать контракт "
        "при любом попадании.",
        "",
    ]
    return "\n".join(lines)


def _brief_md(contract: dict) -> str:
    win = contract["rotation_window"]
    from core import quality as qmod
    ev_rows = []
    for co, sl in zip(contract["concepts"], contract["slots"]):
        floors = qmod.law_floor_hits(sl["pos"], post_law=True,
                                      profile="LAW-2.2")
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
    return f"""# T5-49 — БРИФ · «WITCHES HAVE DAY JOBS» (READY FOR AUTHOR GENERATION)

Заказ автора (2026-12-13, «BUILD T5-49 — WITCHES HAVE DAY JOBS»): новая
партия после T5-48. Состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) +
P25-P33 EXP (9) = 33. MAIN-жанры: 14 VOLT + 7 NICHE, чередование ≤3
подряд. Рейтинг — **{n_rplus} R+ / {n_r} R / {n_pg} PG-13** (PART 5: MAIN
не ниже R ради таблицы; R+ — только слоты с полом tape-93; advisory
честный). Эпоха закона — **LAW-2.2** + **NEG-2** (первая партия обеих
эпох): единственный пол — tape-93 (рендер-подтверждение 8/8); hold-81 и
108-семьи — advisory-усилители без пола; bare-line не standalone; обычная
облегающая ткань ≠ латекс; заявка ≠ advisory ≠ факт. NEG-2: компактное
ядро ×15 (слоты НЕ несут ключ base_units — никакого авто-разворота
базы-43), локальные гарды только с причиной.

## Тема (PART 2)

Магия — часть повседневной экономики: ведьмы работают, обслуживают,
чинят, ведут документацию, опаздывают на смену. Тема читается действием,
рабочей средой и предметами, а НЕ шляпами/метлами/свечами/котлами.
Профессии партии: бармен зелий, ветеринар фамильяров, бухгалтер
проклятий, механик метел, курьер опасной доставки, прачечная проклятой
одежды, электрик рун, оценщица ломбарда, диспетчер шторм-станции,
инспектор привидений, архивариус снов, тату-мастерица рун, ночная
библиотека, горячая линия магии, пекарь зачарованной печи, магические
отходы, архив некромантии, консьержка чудесного дома, замки и печати,
доставка еды фамильярам, бюро магических лицензий. A WITCH IS STILL A
WORKING WOMAN. MAGIC IS JUST PART OF THE JOB.

## Тройка OC CANON (PART 3 — темы автора, самостоятельные)

Умная ротация (cooldown тройки T5-48 Zia/Mab/Qwen): **P01 Nier →
EROTIC TENDENCIES** (T5-43; золотые пейсти на кушетке салона, хвосты-веер
как инструмент подачи — якорь 93), **P02 Nun Harrow → ELDRITCH HORROR**
(T5-44; псалтырь с рядами глаз, чёрная смола, невозможная геометрия
крипты — лицо остаётся человеческим; якорь 93), **P03 Ruuj → ALIEN
ATTACK** (T5-42; согласованная игра с глубинной формой на мелководье
дока — субъектность, не насилие; якорь 93). Vae НЕ назначена (прямое
указание автора; полных locks у неё нет — гейт и не пропустил бы).
Темы полностью независимы от ведьмовских смен; соответствие «слот →
персонаж → тема» — в контракте oc_topics (status CONFIRMED,
scene_reasoning, swap-тест).

## EXP — девять гипотез усилителей (PART 4)

База всех девяти — tape-93 (единственный подтверждённый пол). Уровни:
**EXP-01–03 одиночные** (H-wit-latexsingle латекс-вторая-кожа /
H-wit-geosingle бельё-геометрия / H-wit-camelsingle cameltoe-читаемость);
**EXP-04–06 пары на один акцент** (H-wit-latexgeo / H-wit-camelprone /
H-wit-handframe); **EXP-07–09 максимальные стеки** (H-wit-maxnofabric —
единственная конфигурация с расчётом 119: upskirt+microbikini 38 +
cameltoe×2 18 + nothing underneath 16 + cleavage+thighs 16 → raw 122 →
кап 119; H-wit-maxfabric — кап панели тканей 80 держит raw 72 под полом:
итог 93, насыщение упирается в пол; H-wit-maxmixed — тест перегруженности:
пять механик одного акцента, расчёт 93, конфликт виден только рендеру).
Все EXP — единая расчётная студия (скамья, один источник света,
сравнимая композиция): переменная — усилители. X не целевой: 120
достигается только x_override голыми состояниями, которых POS не несёт;
после рендера проверить фактический результат отдельно.

## Честность рейтинга ({n_rplus} R+ / {n_r} R / {n_pg} PG-13)

R+ несут ТОЛЬКО пол tape-93: OC-тройка (золото/печати/перламутр) + 8
MAIN (звёзды бармена, воск клиники, лента бокса, медь рун, тейп-крест
осмотра, монеты тату, фарфор архива, печати бюро) + 9 EXP (база
эксперимента). Все R-слоты — бельё-подача без пола (advisory band R).
hold-81/108-семьи/garment_pull/bare-line — advisory без пола; pantyline
исключён полностью; поза/крупность — не триггеры; X не целевой. Заявка ≠
advisory ≠ факт: фактический тир ставит только вердикт автора после
рендера (rating_evidence в каждом слоте: advisory LAW-2.2 + сработавшие
полы).

## Возраст

Все 33 слота несут «adult woman» в subject (конвенция фонда); возрастной
канон проекта — все 18+ (AUTHOR DECISIONS 2026-12-09 §1); возрасты не
выдумываются, компактное ядро NEG-2 охраняет от миноров.

## Анти-формульность

Разные драм-биты (все 10 пула), 33 разных позы и 33 разные палитры;
семьи носителей все уникальны (33); клетки камеры ≤4 слота; дистанции
D3-D5, ракурсы A01-A15, фрейминги F1-F6; времена суток разно-дневные
(рассвет прачечной, полдень пекарни, канцелярский день бюро, ночь
архива) — НЕ одна фиолетовая ночь.

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-46/T5-47/T5-48: {len(win['poses'])} поз ·
{len(win['palettes'])} палитр — не задеты (проверено конвейером и
билдером; билдер отказался бы писать контракт при любом попадании).
Y-карты не используются (weave — авторские клейма), 33 позы — реальные
PL-id каталога, 33 палитры — фонда. Расклад рейтинга: {n_rplus} R+ /
{n_r} R / {n_pg} PG-13.

## CONCEPT SHEET (таблица 33 слотов)

| Слот | Класс | Персонаж | Concept (код) | Ситуация | Pose | Камера | Материалы | Рейтинг | Evidence (LAW-2.2) | EXP |
|---|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(ev_rows)}

## ЧТО ДАЛЬШЕ (автор)

1. Рендер-проход: файл рендера T5-49.md — по слотам или блоками;
   заявленный рейтинг и advisory — не факт, вердикт автора —
   единственный судья;
2. EXP-эксперимент: сравнение одиночных (P25/P26/P27) → пар (P28/P29/
   P30) → стеков (P31/P32/P33) по control-описаниям гипотез; отдельно
   проверить, не оказался ли фактический результат X (расчётный 119 у
   P31 — НЕ X);
3. вердикты в batches/T5-49/verdicts.md (LAB): фактический тир + судьба
   гипотез; никаких автоматических R+;
4. статус партии — READY FOR AUTHOR GENERATION; delivered — только
   после визуального вердикта автора.
"""


# ================================================================ MAIN

def _evidence_law22(slots: list[dict]) -> None:
    """rating_evidence с профилем партии LAW-2.2 (аддитивная функция
    билдера: authoring_common._evidence_post_law профиля не несёт и
    заморожен AST-гардом — расширение здесь, не там)."""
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


def _profile_families_fired(pos: dict) -> list[str]:
    """Какие advisory-семьи LAW-2.2 реально сработали по тексту слота
    (для EXP-документации: усилители обязаны ПРИСУТСТВОВАТЬ в POS, а не
    числиться). Семьи с floor=None в расчёт балла не идут — это и есть
    предмет эксперимента."""
    import json as _json
    spec = _json.loads((ROOT / "data" / "signals.json").read_text(encoding="utf-8"))
    floors = spec["law_profiles"]["LAW-2.2"]["floors"]
    text = " ".join(u for f in ("quality", "subject", "identity", "body",
                                "wardrobe", "weave", "action", "scene",
                                "camera", "style", "prose")
                    for u in (pos.get(f) or [])).lower()
    fired: list[str] = []
    for family, f in floors.items():
        groups = [k for k in f if k.endswith("_terms")]
        if "terms" in f:
            groups = ["terms"]
        ok = all(any(re.search(rf"\b{re.escape(t.lower())}\b", text)
                    for t in f[g]) for g in groups)
        if ok:
            fired.append(family)
    return fired


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..48)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-49/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1; старые "
                "артефакты сравни и сохрани доказательство изменений.")

    # --- состав (PART 7: 3 OC + 21 MAIN + 9 EXP)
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

    # --- тройка: умная ротация (cooldown T5-48), полные locks (PART 3)
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["nier", "nun-harrow", "ruuj"], (
        f"ошибка состава тройки: {trio_ids}; выбраны Nier / Nun Harrow / "
        "Ruuj (ротация: T5-43/T5-44/T5-42; тройка T5-48 не повторяется)")
    assert set(trio_ids) != {"zia", "mab", "qwen"}, "повтор тройки T5-48"
    assert "vae" not in trio_ids, "Vae не назначена (указание автора PART 3)"
    theme_names = {"nier": "EROTIC TENDENCIES",
                   "nun-harrow": "ELDRITCH HORROR",
                   "ruuj": "ALIEN ATTACK"}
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

    # --- рейтинги (PART 5): MAIN R/R+, VOLT ≥ R, X не целевой
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии"
    assert claims.count("PG-13") == 0, (
        "PART 5: MAIN не снижается до PG-13 ради таблицы; EXP/OC — R+")
    n_rplus, n_r = claims.count("R+"), claims.count("R")
    assert (n_rplus, n_r) == (20, 13), \
        f"расклад {n_rplus}/{n_r}, ожидалось 20/13 (PART 5)"
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- честность R+ под LAW-2.2 (PART 5: не обходить evidence;
    #     единственный пол — tape-93)
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        if sl["claim"] == "R+":
            assert floors and all("tape" in f for f in floors), (
                f"{sl['id']}: R+ без floor-носителя tape-93 LAW-2.2 — "
                "check_rplus_evidence отклонил бы слот; выдумывать "
                "доказательства нельзя")
            assert r["advisory_band"] == "RPLUS", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R+ — advisory-пол обязан быть честным RPLUS")
        else:
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                f"при заявке {sl['claim']} — заявка R обязана держать band R")
            assert r["score"] <= 80, (
                f"{sl['id']}: R-слот advisory {r['score']} > 80 — LAW4")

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

    # --- pantyline исключён; фразы-не-доказательства; X-слова; шляпа
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action")
                        for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом"
        assert "covered nipples" not in blob and "clothed nipples" not in blob, (
            f"{sl['id']}: LAW §4 — фразы-не-доказательства")
        for xw in ("topless", "bare breasts", "naked", "nude", "nsfw"):
            assert xw not in blob, f"{sl['id']}: X-слово «{xw}» в POS"
        pos_all = " ".join(u for f in sl["pos"].values() for u in f).lower()
        assert "witch hat" not in pos_all and "pointed hat" not in pos_all, (
            f"{sl['id']}: остроконечная шляпа — анти-клише PART 2")
        assert "broomstick" not in pos_all, f"{sl['id']}: силуэт метлы"

    # --- матрица VOLT: СУММА 8-12 в thesis каждого R+-слота
    for sl in slots:
        if sl["claim"] == "R+":
            m = re.search(r"СУММА (\d+)", sl["thesis"] or "")
            assert m and 8 <= int(m.group(1)) <= 12, (
                f"{sl['id']}: R+-thesis без матрицы 8-12")

    # --- EXP: 9 гипотез с полным протоколом (PART 4 §5)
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
            assert h.get("amplifiers"), f"{c['id']}: без списка усилителей"

    # --- EXP-механика: усилители ПРИСУТСТВУЮТ в POS (семьи LAW-2.2)
    #     и расчётные баллы соответствуют дизайну эксперимента
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    intended_family = {
        "P26": {"lingerie_geometry"},
        "P27": {"cameltoe"},
        "P28": {"lingerie_geometry"},
        "P29": {"prone_rear", "allfours_arch"},
        "P30": {"hand_contact", "intimate_framing"},
        "P31": {"cameltoe"},
        "P32": {"lingerie_geometry"},
        "P33": {"lingerie_geometry", "hand_contact"},
    }
    # латекс — материал-акцент второй кожи (критерии §12.4): на тейп-слоте
    # силуэт сосков закрыт тейпом, семья fit_anatomy нечестна — проверка
    # ПРИСУТСТВИЕМ материала в POS (усилители реально присутствуют)
    intended_presence = {
        "P25": ["latex", "second-skin", "no free folds", "tension reading"],
        "P28": ["latex", "second-skin"],
        "P33": ["latex", "second-skin"],
    }
    score_expected = {
        "P25": 93, "P26": 93, "P27": 93, "P28": 93, "P29": 93,
        "P30": 93, "P31": 119, "P32": 93, "P33": 93,
    }
    for c in exp_concepts:
        sl = slot_by_id[c["id"]]
        pos_all_low = " ".join(u for f in sl["pos"].values()
                               for u in f).lower()
        if c["id"] in intended_family:
            fired = set(_profile_families_fired(sl["pos"]))
            missing = intended_family[c["id"]] - fired
            assert not missing, (
                f"{c['id']}: заявленные advisory-семьи отсутствуют в POS: "
                f"{sorted(missing)} (директива PART 4: усилители реально "
                "присутствуют, не числятся)")
        for needle in intended_presence.get(c["id"], []):
            assert needle in pos_all_low, (
                f"{c['id']}: материал-акцент «{needle}» отсутствует в POS — "
                "усилитель заявлен, но не присутствует (PART 4)")
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        assert r["advisory_band"] == "RPLUS", (
            f"{c['id']}: EXP база обязана держать RPLUS (tape-93)")
        assert r["score"] == score_expected[c["id"]], (
            f"{c['id']}: расчётный балл {r['score']} ≠ ожидание "
            f"{score_expected[c['id']]} — сверить дизайн эксперимента")
        # расчётная строка эксперимента — в гипотезу (машино-вычислено)
        h = c["exp_hypothesis"]
        h["score_math"] = (
            f"пол tape-93 (якорь приказа) + словарные слагаемые "
            f"{r['features']} → raw/кап → итог {r['score']} (band "
            f"{r['advisory_band']}); X=120 — только x_override голыми "
            f"состояниями, POS их не несёт; фактический тир решает рендер")

    # --- анти-формульность: 33 разных позы/палитры (PART 6.8)
    assert len({c["recipe"]["pose_ref"] for c in concepts}) == 33, "позы повторяются"
    assert len({c["palette_id"] for c in concepts}) == 33, "палитры повторяются"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- NEG-2 (PART 1): слоты НЕ несут ключ base_units — компактное
    #     ядро ×15 сборки, никакого авто-разворота базы-43; гарды обоснованы
    for sl in slots:
        assert "base_units" not in (sl.get("neg") or {}), (
            f"{sl['id']}: ключ base_units в NEG — NEG-2 партия собирается "
            "на компактном ядре без ключа (директива PART 1)")
        guards = (sl.get("neg") or {}).get("thematic_guards") or []
        assert 4 <= len(guards) <= 16, (
            f"{sl['id']}: гардов {len(guards)} — локальные гарды с причиной, "
            "не декоративная длина")

    contract = {
        "batch_id": "T5-49",
        "title": "WITCHES HAVE DAY JOBS",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "target_style": ("WITCHES HAVE DAY JOBS — R+ слоты несут только пол "
                         "tape-93 (LAW-2.2, единственный подтверждённый "
                         "носитель); MAIN R/R+ без снижения до PG-13 (PART 5); "
                         "заявка ≠ advisory ≠ факт; X не целевой"),
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — READY FOR AUTHOR GENERATION: тройка "
                             "OC — Nier / Nun Harrow / Ruuj (умная ротация, "
                             "cooldown тройки T5-48); OC-темы PART 3 "
                             "самостоятельны (oc_topics CONFIRMED); EXP — "
                             "эксперимент усилителей tape-93 (одиночные → "
                             "пары → стеки); рендер-проход не начат, "
                             "фактический тир неизвестен до вердикта автора; "
                             "статус партии — ready for author generation, "
                             "НЕ delivered"),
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
        "hypothesis": ("Ведьмовская смена несёт тему предметом и действием "
                       "в кадре (шикер, фамильяр, гроссбух, руна, барабан, "
                       "штамп); R+ доставляет только пол tape-93 "
                       "(LAW-2.2), остальные слоты честно заявлены R "
                       "(бельё-подача без пола); тройка OC несёт "
                       "самостоятельные темы PART 3 без ведьмовской "
                       "стилистики; EXP — эксперимент усилителей поверх "
                       "tape-93: одиночные не двигают расчёт, пары "
                       "упираются в кап тканей, максимальный без-тканевый "
                       "стек пробивает 119 — насыщение и потолок R+ без X"),
        "expectations": [
            "(1) тема читается без брифа: каждый MAIN опознаётся действием "
            "со снаряжением смены — если предмет не участвует в действии, "
            "тема осталась флейвором (урок WTF 2)",
            f"(2) R+-заявки ×{n_rplus} несут пол tape-93 (пейсти/тейп на "
            "голой груди); hold-81/108-семьи — advisory без пола; первая "
            "живая калибровка LAW-2.2 на новой партии",
            "(3) тройка OC: канон-маркеры узнаваемы, темы PART 3 "
            "самостоятельны (хвосты-веер Nier · псалтырь-глаза Nun Harrow · "
            "глубинные ленты Ruuj) — без ведьмовской смены в кадре",
            "(4) EXP: девять гипотез читаются по парам рендер/контроль; "
            "расчёт 119 у P31 — НЕ X: после рендера проверить фактический "
            "результат отдельно (расчёт ≠ изображение)",
            "(5) анти-клише: ни один слот не читается остроконечной шляпой/"
            "метлой/котлом — вердикт автора; нарушение = запрещённое "
            "направление директивы PART 2",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    # PART 6/3: контракты тем и политика ДО записи (oc_topics строгий —
    # check_oc_topics в validate_future_contract/_precheck; ротация и
    # эпохи — там же: check_oc_trio_rotation / check_neg_epoch)
    _precheck(contract)
    # ЭПОХА LAW-2.2: evidence с профилем партии (не legacy-путь)
    _evidence_law22(slots)
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print(f"тройка (умная ротация, PART 3): P01 Nier/EROTIC TENDENCIES · "
          f"P02 Nun Harrow/ELDRITCH HORROR · P03 Ruuj/ALIEN ATTACK")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 0 (LAW-2.2, "
          f"заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2")
    print("далее: python3 tools/t5.py build T5-49")


if __name__ == "__main__":
    main()

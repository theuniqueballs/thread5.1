#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_54.py — директива ILON 2026-12-18 «VOLT RESTORE + IRA
DOMINI LAB».

LAB-батч IRA DOMINI: религиозная эстетика × профанация — гнев Божий,
сакральное и профанное, ритуал, грех, кощунство, испорченная святость.
Не «монашки и свечи»: разные эпохи, архитектура, ритуальные предметы,
ткани, украшения, свет, символы, способы столкновения священного с
грязным. 33 слота = 21 MAIN (все VOLT) + 3 OC CANON + 9 EXP; все 33
промпта — VOLT-интенсивность (LAB — режим эксперимента, не повод
снижать уровень; определение VOLT — существующее, LAW-2.2).

Производственный контур (директива §2 — «исправления подключены к
существующему production path»):
  - контракт несёт rplus_hardening: true → LAW6 (core/rplus_hardening)
    реально вызывается в core/batch.build() → gate-report;
  - канон Коула и шаблоны носителей вшиваются в ПОЛЯ POS реальными
    вызовами apply_canon_template / apply_carrier_template (P02/P12/
    P25/P27 — проводка реестр→POS, не библиография);
  - все claim-R+ слоты обязаны проходить §1 (open-state + carrier на
    линии груди) И канон (механика A1–A34 + bare-state) ДО сборки —
    hardening_problems(slots) == [] (гейт LAW6 чистый);
  - видимость сосков/ареол — поддерживаемая возможность (словарь
    x_bare + X-оверрайд areola exposed; NEG-2 база чиста).

Тройка OC — приказ автора: P01 BLASPHEMY/Sue · P02 MECHA-MUSUME/Sol ·
P03 ALTERED CARBON/Dove (Dove ≠ Doe: в реестре ОБЕ записи — выбрана
Dove по приказу; Doe (B-11, лавандовая) — отдельная запись, не
используется; расхождение зафиксировано в отчёте). Локи Sol добавлены
в data/appearance-locks.json дословно из канона ядра (прецедент ILON §4).

Рейтинги: 17 R+ (3 OC + 8 MAIN + 6 EXP) / 16 R (13 MAIN + 3 EXP);
X не целевой (LAW §2 — потолок авторинга R+); VOLT ≥ R; фактический
тир — только вердикт автора после рендера. tape-93: один якорь
(P04, монастырский лазарет) — доля 1/8 R+ MAIN = 12.5% ≤ 30% (soft).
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
from core import prompt as ppmod         # noqa: E402 — подбор позы под опору
from core import rplus_hardening as rph  # noqa: E402 — production wiring
from core import species as sp          # noqa: E402
from core import visual as vv           # noqa: E402

BDIR = ROOT / "batches" / "T5-54"
WIN_BATCHES = ["T5-51", "T5-52", "T5-53"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-18 «ILON — VOLT RESTORE + IRA DOMINI LAB»: "
    "LAB-батч IRA DOMINI — религиозная эстетика, грязь, богохульство, "
    "сакральное и профанное, ритуальность, грех, кощунство, испорченная "
    "святость. 33 слота (21 MAIN + 3 OC CANON + 9 EXP), все 33 промпта — "
    "VOLT (LAB — режим эксперимента, не повод снижать интенсивность; "
    "определение VOLT существующее). Тройка OC назначена автором: P01 "
    "BLASPHEMY/Sue · P02 MECHA-MUSUME/Sol · P03 ALTERED CARBON/Dove. "
    "EXP — лаборатория экстремального VOLT: разные сильные направления, "
    "гипотеза/переменная/контроль/критерий/ожидаемый результат у каждого, "
    "две независимые оценки (валидность × эротическая выразительность). "
    "Species — самостоятельное измерение планирования. Видимость "
    "сосков/ареол восстановлена как поддерживаемая возможность; "
    "rplus_hardening подключён к реальной сборке (контракт-маркер)."
)

concepts: list[dict] = []
slots: list[dict] = []

TAPE_FLOOR_SLOTS = {"P04"}

# --- пулы поз/палитр: свободные после окна ротации, уникальность гарант
_POSE_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.poses()]
_PAL_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.palettes()]
_POSE_UP = [p["id"] for p in vv.poses()
            if re.search(r"stand|kneel|lean|reach|arch|stretch|perch|"
                         r"step|stride|walk", p.get("name", ""), re.I)]
POSE_POOL = [p for p in _POSE_UP if p not in set(WINDOW["poses"])]
_PAL_FREE = [p for p in _PAL_ALL
              if p.split("_")[0] not in set(WINDOW["palettes"])]
_REL_WORDS = ("BLOOD", "IVORY", "GOLD", "CANDLE", "ASH", "BONE", "WINE",
              "INCENSE", "MARBLE", "BRASS", "GOTHIC", "VESPER", "SHAFT",
              "HALO", "RELIC", "THRESHOLD", "VOID")
PAL_POOL = ([p for p in _PAL_FREE if any(w in p for w in _REL_WORDS)]
            + [p for p in _PAL_FREE if not any(w in p for w in _REL_WORDS)])
LIGHT_CYCLE = ["LT01", "LT02", "LT03", "LT04", "LT05", "LT06", "LT07",
               "LT08"]
_LI = 0

# --- расы фонда: активные из реестра (директива: существующие записи)
_RACES_RAW = json.loads((ROOT / "data" / "species.json").read_text(
    encoding="utf-8"))["races"]
SPECIES_POOL = [r["id"] for r in _RACES_RAW
                if r.get("status") == "active" and r["id"] != "R01"]


def spec_tags(rid: str | None, limit: int = 4) -> list[str]:
    """Расовые pos-теги в анатомию body (директива ILON §3)."""
    if not rid:
        return []
    tags = sp.pos_tags([rid])
    return [t for t in tags if not any(w in t for w in (
        "like a", "dress", "wardrobe", "cuffs", "collar high",
        "gold bell"))][:limit]


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None, oracle=None, species_id=None):
    assert palette and palette.split("_")[0] not in WINDOW["palettes"], \
        f"палитра {palette} в окне ротации"
    assert vv.palette(palette), f"палитры {palette} нет в фонде (335)"
    if pose_ref:
        assert vv.pose(pose_ref), f"позы {pose_ref} нет в каталоге (586)"
        assert pose_ref not in WINDOW["poses"], \
            f"поза {pose_ref} в окне ротации"
    rec = {
        "id": sid, "code_name": code_name, "class": sid_class(sid),
        "character_id": cid, "character_name": char_name,
        "situation": situation, "carrier_family": family,
        "beat": beat, "exposure_intent": claim,
        "gag_mechanics": "; ".join(gag),
        "recipe": {
            "y_card": None, "shot": None, "angle": None, "framing": None,
            "pose_ref": pose_ref, "carrier_refs": [], "affect_ref": affect,
            "light": light, "weave_text": (pos.get("weave") or [None])[0],
        },
        "palette_id": palette, "exp_hypothesis": hyp,
    }
    if species_id:
        rec["species_id"] = species_id
    if oracle:
        rec["oracle"] = oracle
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


def S(sid, claim, code_name, thesis, gag, pos, guards, *, family,
      situation, action, char_name, claimed=None, species=None,
      oracle=None, hyp=None, genre="VOLT", affect="level-calm",
      beat="deal"):
    """MAIN/EXP-слот фонда: поза/палитра/свет — из свободных пулов."""
    global _LI
    pose = POSE_POOL.pop(0)
    pal = PAL_POOL.pop(0)
    light = LIGHT_CYCLE[_LI % len(LIGHT_CYCLE)]
    _LI += 1
    slot(sid, None, genre, claim, code_name, thesis, gag, pos, guards,
         claimed=claimed, pose_ref=pose, light=light, palette=pal,
         affect=affect, beat=beat, family=family, situation=situation,
         action=action, char_name=char_name, hyp=hyp, oracle=oracle,
         species_id=species)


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
        "dual_score": {
            "experimental_validity": None,
            "erotic_expressiveness": None,
            "law": ("две независимые оценки, заполняет автор ПОСЛЕ рендера; "
                    "одно не компенсирует другое; авто-оценки нет"),
        },
    }


# ================================================================ THEME

THEME = {
    "name": "IRA DOMINI",
    "restoration": (
        "Тема — приказ автора (ILON 2026-12-18): IRA DOMINI — гнев Божий. "
        "Религиозная эстетика, грязь, богохульство, сакральное и профанное, "
        "ритуальность, грех, кощунство, испорченная святость, религиозная "
        "символика и контраст торжественного с непристойным. Партия "
        "раскрывает тему ШИРОКО: монастырский лазарет, готическая ризница "
        "с реликварием, барочная кадильница, исповедальня с решёткой, "
        "колокольня, ризница с облачениями, иконостас, крипта, стена "
        "ex-voto, баптистерий, процессия, вина_gradient cellar, дароносица, "
        "келья комплея, святая вода, дорога паломника, цепи мученика, "
        "стигматы, гроза над горгульями — разные эпохи, архитектуры, "
        "ритуальные предметы, ткани, свет и символы. Тема читается "
        "ДЕЙСТВИЕМ кощунства (перевёрнутый псалтирь, задутая лампада, "
        "украденная плащаница, расстёгнутый рукав в соборе-лаборатории), "
        "не декорацией; священный предмет остаётся опознаваем, профанное — "
        "телесно (кожа, кинетика, нагота-как-заявка)."
    ),
    "axioms": [
        "КОЩУНСТВО — ДЕЙСТВИЕ, НЕ ДЕКОР: святотатство читается глаголом "
        "сцены (псалтирь вверх ногами, лампада задута, плащаница стянута "
        "на голое тело, реликварий прижат к груди как щит) — не антуражем",
        "СВЯЩЕННОЕ ОПОЗНАВАЕМО: потир, псалтирь, реликварий, кадильница, "
        "дароносица остаются узнаваемыми предметами — профанное "
        "сталкивается с ними, не подменяет их",
        "ЭПОХИ РАЗНЫЕ: готика, барокко, романская крипта, византийская "
        "мозаика, приходской модерн, собор-лаборатория — 33 слота несут "
        "разные архитектуры, света и ткани; «монашки и свечи» — не "
        "единственный регистр темы",
        "VOLT — ИНТЕНСИВНОСТЬ ЧЕРЕЗ ТЕЛО И КАДР: R+/VOLT выражается "
        "позой, действием, кинетикой, композицией, материалом и "
        "контекстом; носитель — один из инструментов, не обязательная "
        "подпорка каждой сцены (13 MAIN-слотов R несут интенсивность "
        "без носителя)",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): пол — только tape-93 (P04 — якорь); "
        "остальные R+ — канонические механики Коула с §1-формулой; "
        "advisory честный, заявка ≠ advisory ≠ факт",
    ],
    "anti": [
        "сведение темы к монашкам, церквям и свечам: партия варьирует "
        "эпохи, архитектуры, предметы, ткани, свет, символы и СПОСОБЫ "
        "столкновения священного с профанным",
        "безличное святотатство: кощунство — конкретный читаемый акт "
        "персонажа, а не «тёмная эстетика»",
        "носитель в каждом кадре: 13 R-слотов MAIN несут VOLT-интенсивность "
        "позой/действием/композицией/материалом — без носителя",
        "универсальные гарды ×33: каждый локальный гард несёт "
        "слот-основание, ≤4 на слот (гигиена NEG-2)",
    ],
    "promise": (
        "IRA DOMINI — партия о святом, испорченном телом: плащаница "
        "стянута на голую грудь, псалтирь прочтён вверх ногами, реликварий "
        "прижат к сердцу как щит — и святость от этого не исчезает, а "
        "занимается гневом"
    ),
    "echo_vocabulary": [
        "inverted psalter", "extinguished lamp", "altar cloth band",
        "reliquary press", "thurible smoke", "grille shadow",
        "bell rope", "cincture pull", "oil lamp chain", "wax vigil",
        "ex-voto ribbons", "compline sheet", "holy water sheet",
        "pilgrim scallop", "martyr chains", "stigmata ink",
        "gargoyle storm", "brass harness", "vinyl sleeve", "data cable",
    ],
    "theme_words": {
        "legal_as_object": [
            "psalter", "chalice", "reliquary", "thurible", "ciborium",
            "altar cloth", "cincture", "stole", "ex-voto", "rosary",
            "sanctuary lamp", "holy water", "bell rope", "cassock",
            "alb", "amice", "maniple", "candle wax", "incense",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy",
        ],
    },
}

# ================================================================ OC TRIO

OC_TRIO = {
    "status": (
        "ТРОЙКА ПО ПРИКАЗУ АВТОРА (директива ILON 2026-12-18): P01 "
        "BLASPHEMY/Sue · P02 MECHA-MUSUME/Sol · P03 ALTERED CARBON/Dove — "
        "поимённый приказ, НЕ ротация. Все трое — полные essential locks "
        "(гейт validate_cast чист, FAIL 0); локи Sol добавлены в "
        "data/appearance-locks.json дословно из канона ядра (прецедент "
        "ILON §4). Dove ≠ Doe: в реестре ОБЕ записи (Dove — розовые "
        "кудри-дрели, виниловый топ, канон T5-22 P16; Doe — B-11, "
        "лавандовая); по приказу выбрана Dove, расхождение зафиксировано. "
        "Все три R+ через канонические механики: плащаница-банда (A6) · "
        "латунный нагрудный харнесс (A19) · виниловый рукав + дата-кабель "
        "(A13+A6); tape-93 в тройке НЕ используется"
    ),
    "trio": [
        {"slot": "P01", "character_id": "sue", "name": "Sue",
         "full_locks": True,
         "why": (
             "P01 Sue → BLASPHEMY. Канон: платиново-белые твин-понитейлы, "
             "мягкий фиолетовый правый глаз, квадратная белая медицинская "
             "повязка на ЛЕВОМ глазу, бледно-слоновая кожа, маленькая "
             "татуировка на шее, стройная узкая рама FAM-B — локи дословно. "
             "Носитель R+: стянутая алтарная плащаница бандой поперёк "
             "голой груди (A6 — лента на голом). Кощунство читается "
             "действием: псалтирь прочтена вверх ногами, лампада задута, "
             "плащаница носится как трофей"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "sol", "name": "Sol",
         "full_locks": True,
         "why": (
             "P02 Sol → MECHA-MUSUME. Канон: длинные серебристо-белые "
             "многослойные волосы с рваной чёлкой на один глаз, янтарные "
             "зрачки-щёлки, тёмная бронзовая кожа, большие висячие лисьи "
             "уши (никогда торчком), крупные золотые кольца-серьги на "
             "ушах, FAM-A полный мягкий бюст — локи дословно. Носитель R+: "
             "латунный нагрудный харнес на голом торсе (A19 — chest harness "
             "only), вшитый РЕАЛЬНЫМ вызовом apply_carrier_template ("
             "production wiring). Меха-жрица храмового автомата: шестерни, "
             "ящик для подношений, кабель-обмотка"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "dove", "name": "Dove",
         "full_locks": True,
         "why": (
             "P03 Dove → ALTERED CARBON. Канон: жевательно-розовые "
             "парные кудри-дрели (не прячутся), конфетно-красные глаза, "
             "персиково-сливочная кожа, розовые круглые очки, маленькие "
             "серьги-сердечки — локи дословно; НЕ Doe (B-11, лавандовая). "
             "Носитель R+: виниловый рукав расстёгнут до пупа (A13 — "
             "молния почти до пупка) + дата-кабель поперёк груди "
             "(A6 — лента на голом). Собор-лаборатория needle-cast: "
             "цилиндр, дата-корона, экраны стихир"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "ДИРЕКТИВА ILON 2026-12-18 (тройка названа поимённо: BLASPHEMY/"
        "Sue · MECHA-MUSUME/Sol · ALTERED CARBON/Dove) + locks дословно "
        "из data/appearance-locks.json (Sue/Dove — канон; Sol — добавлена "
        "директивой из канона ядра); персонажеский NEG входит в "
        "thematic_guards слотов ПОЛНОСТЬЮ (exempt в гигиене гардов)"
    ),
}

OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "sue",
         "user_topic": "BLASPHEMY",
         "scene_reasoning": (
             "Разорённая sacristy ночью: Sue стоит на ступенях altar, "
             "psalter лежит на престоле upside down — она прочла её "
             "задом наперёд; sanctuary lamp задута её пальцами, wick "
             "ещё дымится. Алтарная altar cloth стянута с престола и "
             "носится band поперёк bare chest — кощунство как трофей, "
             "linen ends волочатся по ступеням. Повязка на левом глазу, "
             "twin ponytails, neck tattoo — канон в кадре. Тема читается "
             "парой «psalter upside down + altar cloth на голом теле»"
         ),
         "realization": [
             "the upside-down psalter on the mensa",
             "the snuffed sanctuary lamp wick",
             "the cloth band across her bare chest",
         ]},
        {"slot_id": "P02", "character_id": "sol",
         "user_topic": "MECHA-MUSUME",
         "scene_reasoning": (
             "Храмовый автомат под altar: латунные gear wheels, offering "
             "box на цепи, hymn screens со стихирами. Sol — механическая "
             "жрица: brass chest harness на голом torso, кабель обмотан "
             "вокруг forearms, лисьи уши висят вдоль головы, золотые "
             "кольца-серьги качаются на ходу механизма. Тема читается "
             "парой «brass harness на коже + gear wheels в кадре»"
         ),
         "realization": [
             "the brass harness straps on her skin",
             "the offering box on its chain",
             "the gear wheels turning",
         ]},
        {"slot_id": "P03", "character_id": "dove",
         "user_topic": "ALTERED CARBON",
         "scene_reasoning": (
             "Собор-лаборатория needle-cast под сводами: cast cylinder "
             "за стеклом, data crown на подставке, hymn screens бегут "
             "по стенам. Dove — носитель sleeve: vinyl sleeve расстёгнут "
             "до пупа поверх голого torso, data cable уложен поперёк "
             "breast line, кудри-дрели не спрятаны, очки на носу. Тема "
             "читается парой «расстёгнутый vinyl sleeve + data cable на "
             "голой коже»"
         ),
         "realization": [
             "the vinyl sleeve unzipped low",
             "the needle-cast cylinder",
             "the cable connector at her sternum",
         ]},
    ],
}

# ================================================================ OC SLOTS

# P01 · OC CANON · R+ · BLASPHEMY / Sue — плащаница-банда (A6)
slot("P01", "sue", "OC", "R+", "blasphemy-altar-cloth-band",
     "BLASPHEMY: ночная ризница, псалтирь на престоле вверх ногами, "
     "лампада задута пальцами; Sue стоит на ступенях алтаря в стянутой "
     "плащанице — алтарная ткань бандой поперёк голой груди, концы "
     "волочатся по ступеням. НОСИТЕЛЬ R+: плащаница-банда (A6 — лента "
     "на голом; канон Коула). СУММА 10: НОСИТЕЛЬ 3 (плащаница на линии "
     "груди — механика канона) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (ступени "
     "алтаря) + ПОЗА 2 (спуск по ступеням) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(лён против кожи) = 10.",
     ["псалтирь вверх ногами; лампада задута",
      "плащаница — трофей; святость — занята"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("sue"),
      "body": oc_body("sue"),
      "wardrobe": ["the altar cloth band across her bare chest, covering her nipples, the linen ends dragging the altar steps",
                   "a novice's black scapular shoved to her elbows, bare feet on cold marble"],
      "weave": ["descending the altar steps with the cloth band riding her breath, one hand flat on the upside-down psalter + cowboy shot, mid-thigh up"],
      "action": [
          "snuffing the sanctuary lamp between two fingers, wick still smoking",
          "her gaze on the inverted psalter, head tilted to read it",
      ],
      "scene": [
          "a ransacked sacristy at night, altar stone bare, cloth drawers pulled open",
          "the psalter upside down on the mensa, a torn amice marking its place",
      ],
      "camera": [cam("D4", "A03", "F1")],
      "style": [STYLE,
                "the calm of a girl who has already said the forbidden name",
                "linen coarse against skin, marble cold underfoot"],
      "prose": ["the cloth holds the line the prayer lost"]},
     ["sacristan in the doorway", "relit lamp"] + cc.appearance_locks("sue")["neg_guards"],
     claimed=["altar cloth band", "inverted psalter", "snuffed lamp"],
     pose_ref=POSE_POOL.pop(0), light="LT04", palette=PAL_POOL.pop(0),
     affect="cold-read", beat="small-rebellion", family="altar-cloth-band",
     situation="blasphemy: ризница разорена, псалтирь вверх ногами, плащаница стянута бандой на голую грудь",
     action="задуть лампаду пальцами, прочесть псалтирь вверх ногами",
     char_name="Sue (OC CANON)",
     oracle={"fet": ["FET-21"], "combo": ["C10"],
             "fragments": ["carrier clearly visible", "smudged lipstick"]},
     directive=AUTHOR_DIRECTIVE)

# P02 · OC CANON · R+ · MECHA-MUSUME / Sol — латунный харнесс (A19,
# вшит РЕАЛЬНЫМ вызовом apply_carrier_template в main())
slot("P02", "sol", "OC", "R+", "mecha-musume-brass-harness",
     "MECHA-MUSUME: храмовый автомат под алтарём — латунные шестерни, "
     "ящик подношений на цепи, стихиры на экранах; Sol — механическая "
     "жрица в латунном нагрудном харнессе на голом торсе, кабель "
     "обмотан вокруг предплечий, лисьи уши висят вдоль головы, золотые "
     "кольца качаются. НОСИТЕЛЬ R+: chest harness only (A19 — канон "
     "Коула; вшит вызовом apply_carrier_template — production wiring). "
     "СУММА 10: НОСИТЕЛЬ 3 (харнесс на линии груди) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (шестерённый алтарь) + ПОЗА 2 (обмотка кабеля) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (латунь на коже) = 10.",
     ["шестерни поют стихиру; уши — не торчком",
      "харнесс держит линию; подношение — не её"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("sol"),
      "body": oc_body("sol"),
      "wardrobe": ["black cable coils wound around her forearms, brass gear tags hanging at her hips",
                   "a shrine-automaton's brass frame open at the ribs behind her"],
      "weave": ["winding the offering-chain around one forearm, the harness straps riding her breath + upper body shot, waist up"],
      "action": [
          "feeding the offering box a coin from between her teeth",
          "her amber slit pupils on the gear train's next tooth, her gaze unreadable",
      ],
      "scene": [
          "a shrine automaton chamber under the altar, brass gears in the shaft light",
          "hymn screens flickering verse, the offering box on its chain",
      ],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE,
                "her gaze steady on the gear train, brass warm from the gears against bronze skin",
                "brass warm from the gears against bronze skin"],
      "prose": ["the harness is the vestment; the gears keep the verse"]},
     ["temple attendants in the stair", "power outage"] + cc.appearance_locks("sol")["neg_guards"],
     claimed=["brass chest harness", "offering box", "gear shrine"],
     pose_ref=POSE_POOL.pop(0), light="LT02", palette=PAL_POOL.pop(0),
     affect="level-calm", beat="ritual-work", family="brass-harness",
     situation="mecha-musume: храмовый автомат, латунный харнесс на голом торсе, кабель на предплечьях",
     action="обмотать цепь подношений вокруг предплечья, кормить ящик монетой",
     char_name="Sol (OC CANON)",
     oracle={"fet": ["FET-14"], "combo": ["C04"],
             "fragments": ["carrier clearly visible", "hard side light"]},
     directive=AUTHOR_DIRECTIVE)

# P03 · OC CANON · R+ · ALTERED CARBON / Dove — виниловый рукав +
# дата-кабель (A13+A6)
slot("P03", "dove", "OC", "R+", "altered-carbon-vinyl-sleeve",
     "ALTERED CARBON: собор-лаборатория needle-cast под сводами — "
     "цилиндр пересадки, дата-корона на подставке, стихиры бегут по "
     "экранам; Dove стоит у консоли в виниловом рукаве, расстёгнутом "
     "до пупа поверх голого торса, дата-кабель уложен поперёк груди "
     "лентой, кудри-дрели не спрятаны. НОСИТЕЛЬ R+: дата-кабель "
     "(A6 — лента на голом) + расстёгнутый рукав (A13 — молния почти "
     "до пупка). СУММА 10: НОСИТЕЛЬ 3 (кабель на линии груди) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (консоль-свод) + ПОЗА 2 (печатает на "
     "консоли) + КАМЕРА 1 + МАТЕРИАЛ 1 (винил против стекла) = 10.",
     ["sleeve не по канону; canon — не по уставу",
      "кудри не прячутся; рукав не застёгивается"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("dove"),
      "body": oc_body("dove"),
      "wardrobe": ["the vinyl sleeve unzipped low to her navel over her bare torso, no bra under it",
                   "a data cable band across her bare chest, covering her nipples, the connector cold at her sternum, a frayed denim mini"],
      "weave": ["typing the console one-handed, the cable band riding her breath + upper body shot, waist up"],
      "action": [
          "keying the needle-cast sequence with one hand, the other holding the cable band in place",
          "her candy-red eyes on the hymen screens over the console",
      ],
      "scene": [
          "a cathedral-laboratory under ribbed vaults, the cast cylinder behind glass",
          "hymn screens running verse, the data crown on its stand",
      ],
      "camera": [cam("D4", "A09", "F5")],
      "style": [STYLE,
                "the cheer of a girl who wears the future as a candy wrapper",
                "vinyl catching the screen glow, glass cold behind"],
      "prose": ["the cable keeps the line the vestment forgot"]},
     ["cathedral staff on the stairs", "power surge"] + cc.appearance_locks("dove")["neg_guards"],
     claimed=["vinyl sleeve", "data cable band", "needle-cast cylinder"],
     pose_ref=POSE_POOL.pop(0), light="LT03", palette=PAL_POOL.pop(0),
     affect="display-warm", beat="quiet-victory", family="vinyl-sleeve",
     situation="altered carbon: собор-лаборатория, виниловый рукав расстёгнут до пупа, дата-кабель поперёк груди",
     action="набирать последовательность needle-cast одной рукой, держать кабель",
     char_name="Dove (OC CANON)",
     oracle={"fet": ["FET-47"], "combo": ["C31"],
             "fragments": ["carrier clearly visible", "wet-look vinyl"]},
     directive=AUTHOR_DIRECTIVE)

# ================================================================ MAIN
# P04-P24: 21 слот, ВСЕ жанр VOLT (LAB: интенсивность не снижается);
# 8 R+ (P04 tape-якорь + 7 канонических механик) + 13 R (интенсивность
# позой/действием/композицией/материалом — без носителя).

# P04 · MAIN · VOLT · R+ · МОНАСТЫРСКИЙ ЛАЗАРЕТ (tape-93 — якорь)
S("P04", "R+", "infirmary-tape-cross",
  "МОНАСТЫРСКИЙ ЛАЗАРЕТ: ночная перевязочная при часовне — суровая "
  "сестра стянулаӲ apron и осталась в чёрном кресте тейпа на голой "
  "груди под наполовину снятым апостольником (трюк прикрытия, который "
  "не сорвался: тейп на месте). НОСИТЕЛЬ R+: чёрный тейп-крест (A2 — "
  "якорь LAW, пол 93, единственный в партии). СУММА 10: НОСИТЕЛЬ 3 "
  "(тейп-крест — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (перевязочная) "
  "+ ПОЗА 2 (смена туго повязки) + КАМЕРА 1 + МАТЕРИАЛ 1 (лід против "
  "кожи) = 10.",
  ["тейп держит линию; устав — нет",
   "повязка сменена; соблазн — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["iron-grey hair in a tight braided crown",
                "pale grey eyes, lamp-lit",
                "washed ivory skin"],
   "body": ["infirmary build, capable hands"] + spec_tags("R02"),
   "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the half-shed apron",
                "the apron's top half shed to the waist, a rosary hooked at the belt, lint strips in one fist"],
   "weave": ["knotting a lint strip at the infirmary lamp, the tape's X riding her breath + cowboy shot, mid-thigh up"],
   "action": [
       "tying off the lint strip between her teeth, the tape cross level",
       "her pale eyes on the fever chart pinned to the screen",
   ],
   "scene": [
       "a monastery infirmary at night, the chapel lamp behind a linen screen",
       "a fever chart on the screen, a mortar of willow bark on the stand",
   ],
   "camera": [cam("D4", "A03", "F1")],
   "style": [STYLE,
             "the steadiness of a sister who has seen worse than her own skin",
             "tape matte against lamplight skin"],
   "prose": ["the cross holds the line the habit left"]},
  ["fever patients awake", "lauds rung early"],
  claimed=["nipple tape cross", "apron", "fever chart"],
  family="tape-cross",
  situation="infirmary: монастырский лазарет, тейп-крест на голой груди под наполовину снятым апостольником",
  action="завязать лид полоску зубами, держать крест ровно",
  char_name="новая-01 · монастырская сестра",
  oracle={"fet": ["FET-14"], "combo": ["C04"],
          "fragments": ["carrier clearly visible", "hard side light"]},
  species="R02")

# P05 · MAIN · VOLT · R+ · РЕЛИКВАРИЙ-ПРЕСС (A5 — объект у груди,
# гварды §3: compact + bare-edge + камера)
S("P05", "R+", "reliquary-press-cover",
  "РЕЛИКВАРИЙ-ПРЕСС: готическая ризница, серебряный реликварий "
  "прижат к груди обеими ладонями — компактный ковчежец на высоте "
  "груди, доски-створки закрывают линию сосков, вокруг створок "
  "видна голая кожа (объект-носитель, гварды §3: компактный, "
  "bare-edge, камера waist-up). НОСИТЕЛЬ R+: реликварий (A5 — "
  "маленький объект + много груди, канон Коула). СУММА 9: НОСИТЕЛЬ "
  "3 (ковчежец на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(ризница-витрина) + ПОЗА 2 (прижать к груди) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (серебро против кожи) = 9.",
  ["реликварий прижат; мощи — нет",
   "створки держат линию; вера держит остальное"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["black hair under a worn wimple pushed back",
                "dark brown eyes, reliquary-lit",
                "olive skin"],
   "body": ["archivist build, careful shoulders"] + spec_tags("R04"),
   "wardrobe": ["a compact silver reliquary pressed to her bare chest, its hinged boards covering her nipples, bare skin visible around the boards",
                "the cope hung open and slipped to her elbows, a stolen key on a cord"],
   "weave": ["pressing the reliquary to her chest with both palms, its panels riding her breath + upper body shot, waist up"],
   "action": [
       "pressing the reliquary flat with both palms, the hinge cold against her sternum",
       "her dark eyes on the sacristy door, listening for the key",
   ],
   "scene": [
       "a gothic sacristy vitrine room, reliquary cases emptied for the feast",
       "a stolen key on a cord, the cope drawer left open",
   ],
   "camera": [cam("D3", "A04", "F2")],
   "style": [STYLE,
             "the hush of a thief whose loot prays back",
             "silver catching candle glow, skin warm around it"],
   "prose": ["the reliquary holds the line the cope dropped"]},
  ["sacristan returning", "reliquary case alarm"],
  claimed=["silver reliquary", "cope", "stolen key"],
  family="reliquary-press",
  situation="reliquary: готическая ризница, ковчежец прижат к груди, створки закрывают линию сосков",
  action="прижать ковчежец обеими ладонями, слушать дверь",
  char_name="новая-02 · ризничная воровка",
  oracle={"fet": ["FET-16"], "combo": ["C12"],
          "fragments": ["bare skin visible around", "carrier clearly visible"]},
  species="R04")

# P06 · MAIN · VOLT · R · КАДИЛЬНЫЙ ДЫМ (интенсивность без носителя:
# дым-полоса как материал кадра, честный R)
S("P06", "R", "thurible-smoke-veil",
  "КАДИЛЬНЫЙ ДЫМ: барочная кадильница раскачана у придела — плотная "
  "полоса благовонного дыма ложится поперёк груди и читается материей "
  "кадра (дым — МОДИФИКАТОР, не носитель рейтинга; интенсивность — "
  "кинетикой раскачки и контрастом золота на коже). Честный R: "
  "сигналы дыма и золота без пола приказа.",
  ["дым держит кадр; устав — полосу",
   "кадило качнулось; святость не растратилась"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["auburn hair pinned under a lace chapel cap",
                "green eyes through the smoke",
                "freckled fair skin"],
   "body": ["chorister build, round shoulders"] + spec_tags("R03"),
   "wardrobe": ["a baroque gold-threaded scapular open down the front, smoke resting across her chest",
                "a thick altar candle held high in one hand, wax runs over her knuckles",
                "the chorister's bra and panties visible below the riding scapular hem"],
   "weave": ["swinging the thurible on its chains, the smoke band crossing her chest + upper body shot, waist up"],
   "action": [
       "swinging the thurible through its arc, embers flaring in the bowl",
       "her green eyes following the smoke line over her own skin",
   ],
   "scene": [
       "a baroque side chapel, gilded altar backs crowding the frame",
       "the thurible's chains ticking, incense smoke in the shaft light",
   ],
   "camera": [cam("D4", "A09", "F5")],
   "style": [STYLE,
             "the ease of a girl who swings the incense to a censer's clockwork",
             "gold thread and smoke against freckles"],
   "prose": ["the smoke reads where the scapular parts"]},
  ["chapel draft", "candle snuffed"],
  claimed=["thurible", "incense smoke", "altar candle"],
  family="thurible-smoke",
  situation="thurible: барочный придел, дым-полоса поперёк груди, кадило раскачано",
  action="раскачивать кадило на цепях, вести дым рукой",
  char_name="новая-03 · кадильница барокко",
  oracle={"fet": ["FET-18"], "combo": ["C14"],
          "fragments": ["hard side light", "smoke veil"]},
  species="R03")

# P07 · MAIN · VOLT · R+ · РЕШЁТКА ИСПОВЕДАЛЬНИ (A7 — тень-полоса;
# канон вшит РЕАЛЬНЫМ вызовом apply_canon_template в main())
S("P07", "R+", "confessional-grille-shadow",
  "РЕШЁТКА ИСПОВЕДАЛЬНИ: вечерняя исповедальня, полоса тени от "
  "решётки ложится поперёк голой груди и держит приличие весь вечер "
  "(тень — читаемый первичный носитель; канон A7 вшит вызовом "
  "apply_canon_template). СУММА 9: НОСИТЕЛЬ 3 (тень-полоса на линии "
  "груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (решётка-рейки) + ПОЗА 2 "
  "(прислон к дверце) + КАМЕРА 1 + МАТЕРИАЛ 1 (плотность тени против "
  "кожи) = 9.",
  ["тень исповедует; решётка молчит",
   "полоса держится; грех — исповедан"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["dark brown hair loose under a black chapel veil",
                "hazel eyes through the grille",
                "warm brown skin"],
   "body": ["penitent build, soft arms crossed low"] + spec_tags("R05"),
   "wardrobe": ["a penitent's black dress unbuttoned to the waist, the grille's shadow band across her bare chest, covering her nipples",
                "a rosary wound around her wrist, its cross hanging into the shadow line"],
   "weave": ["leaning against the confessional door, the shadow band riding her breath + cowboy shot, mid-thigh up"],
   "action": [
       "counting the rosary against the door, the shadow's line unmoved",
       "her hazel eyes on the grille's slats, waiting for the next question",
   ],
   "scene": [
       "a confessional aisle at compline, the grille cutting the lamp light",
       "a wooden confessional door ajar, the penitent's bench pushed aside",
   ],
   "camera": [cam("D4", "A03", "F2")],
   "style": [STYLE,
             "the stillness of a penitent whose confession is the light itself",
             "shadow dense as cloth, skin warm under it"],
   "prose": ["the grille draws the line the dress gave up"]},
  ["priest entering the box", "box door swung wide"],
  claimed=["grille shadow band", "rosary", "confessional door"],
  family="grille-shadow",
  situation="confessional: вечерняя исповедальня, тень от решётки поперёк голой груди",
  action="считать розарий у дверцы, ждать вопроса",
  char_name="новая-04 · вечерняя пенитентка",
  oracle={"fet": ["FET-21"], "combo": ["C15"],
          "fragments": ["carrier clearly visible", "hard side light"]},
  species="R05")

# P08 · MAIN · VOLT · R+ · КОЛОКОЛЬНЫЙ КАНАТ (A20 — верёвочный харнесс)
S("P08", "R+", "bell-rope-harness",
  "КОЛОКОЛЬНЫЙ КАНАТ: звонница под самой кровлей, колокольный канат "
  "обёрнут вокруг торса верёвочным харнессом — узлы на линии груди "
  "закрывают соски, канат уходит в темноту колокола (A20 — shibari "
  "chest, канон Коула; свет — из проёма звонницы). СУММА 10: "
  "НОСИТЕЛЬ 3 (верёвочный харнесс на линии груди) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (звонница) + ПОЗА 2 (натяжение каната) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (пенька против кожи) = 10.",
  ["канат держит линию; колокол молчит",
   "узлы завязаны; благодать — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["sun-copper hair braided into a ringer's club",
                "amber eyes on the rope",
                "tanned freckled skin"],
   "body": ["ringer build, rope-burned palms"] + spec_tags("R03"),
   "wardrobe": ["the tower rope's shibari harness across her bare chest, the ropes over her bare chest covering her nipples",
                "a ringer's leather gloves pushed to her elbows, the frame looming above"],
   "weave": ["hauling the tower rope in full reach, the harness knots riding her breath + upper body shot, waist up"],
   "action": [
       "hauling the rope down with both hands, the knots tightening on her breath",
       "her amber eyes up at the dark mouth above",
   ],
   "scene": [
       "a ringing loft under the tower roof, the frame black against the louver light",
       "the rope running through the ceiling boss, dust in the slats",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the strength of a ringer who rings the hours alone",
             "hemp rough against sunburnt skin"],
   "prose": ["the rope holds the line the hour keeps"]},
  ["tower draft", "stairs creaking"],
  claimed=["tower rope harness", "frame", "ringer gloves"],
  family="bell-rope-harness",
  situation="bell tower: звонница, верёвочный харнесс из колокольного каната на голой груди",
  action="тянуть канат в полную вытянутую руку, смотреть на колокол",
  char_name="новая-05 · звонарь-одиночка",
  oracle={"fet": ["FET-24"], "combo": ["C18"],
          "fragments": ["carrier clearly visible", "rope harness"]},
  species="R03")

# P09 · MAIN · VOLT · R+ · СТУЛЛЯ-ПОДТЯГ (A9+A6 — полупил + пояс-банда)
S("P09", "R+", "alb-peel-cincture-band",
  "АЛБ-ПОДТЯГ: ризница перед рассветной, альба стянута к поясу — "
  "верхняя половина скинута,卫健 голый торс открыто, пояс-цинктулат "
  "унят бандой поперёк груди (A9 half-peel + A6 лента на голом). "
  "СУММА 10: НОСИТЕЛЬ 3 (цинктулат-банда на линии груди) + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (ризница-зеркала) + ПОЗА 2 (стянуть "
  "албу) + КАМЕРА 1 + МАТЕРИАЛ 1 (лён против верёвки) = 10.",
  ["алба скинута; пояс держит",
   "цинктулат на линии; устав — в шкафу"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["flax-gold hair under a white coif pushed back",
                "blue eyes in the sacristy mirrors",
                "milk-pale skin"],
   "body": ["sacristan build, quick hands"] + spec_tags("R02"),
   "wardrobe": ["the alb's top half shed to the waist, her bare torso under it, no shirt beneath",
                "the cincture rope band across her bare chest, covering her nipples, its knot at the sternum"],
   "weave": ["peeling the alb over her head in the mirror row, the cincture band riding her breath + upper body shot, waist up"],
   "action": [
       "dragging the alb off one shoulder, the rope band level",
       "her blue eyes on the mirror row, counting the hours to lauds",
   ],
   "scene": [
       "a sacristy before lauds, vestment mirrors in a row",
       "the alb bunched at her waist, the amice fallen in the drawer",
   ],
   "camera": [cam("D3", "A09", "F2")],
   "style": [STYLE,
             "the speed of a sacristan late for her own office",
             "linen rough, rope plaited hard against skin"],
   "prose": ["the rope keeps the office the alb abandoned"]},
  ["lauds bell early", "sacristy door opening"],
  claimed=["alb", "cincture rope band", "vestment mirrors"],
  family="alb-peel-cincture",
  situation="alb-peel: ризница перед рассветной, альба стянута к поясу, цинктулат-банда на голой груди",
  action="стянуть альбу через плечо, держать пояс ровно",
  char_name="новая-06 · ризничная доraction",
  oracle={"fet": ["FET-13"], "combo": ["C09"],
          "fragments": ["carrier clearly visible", "half-peel to the waist"]},
  species="R02")

# P10 · MAIN · VOLT · R · ЕЛЕЙНАЯ ЛАМПАДА (интенсивность без носителя:
# масло на коже, кинетика полива)
S("P10", "R", "oil-lamp-anointing",
  "ЕЛЕЙНАЯ ЛАМПАДА: придел с лампадами, она переливает елей из "
  "ковша — масло стекает по ключицам и плечам, блестит в лампадном "
  "свете (масло — МОДИФИКАТОР, не носитель; интенсивность — "
  "кинетикой струи и блеском). Честный R: сигналы масла и света "
  "без пола приказа.",
  ["масло течёт; устав — нет",
   "лампа наполнена; кожа — тоже"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["raven hair tucked behind both ears",
                "dark eyes on the pour",
                "rich brown skin"],
   "body": ["lamp-keeper build, steady elbows"] + spec_tags("R06"),
   "wardrobe": ["a lamp-keeper's sleeveless cassock open at the collar, anointing oil streaming over her collarbones",
                "a bronze ewer in one hand, its spout dripping",
                "the keeper's bra and panties visible where the cassock hangs open"],
   "weave": ["pouring the ewer along her own shoulder, oil running down her chest + upper body shot, waist up"],
   "action": [
       "tilting the ewer along her collarbone, the oil line catching the lamps",
       "her dark eyes following the oil's run",
   ],
   "scene": [
       "a lamp chapel at dusk, ranks of floating wicks",
       "the bronze ewer's spout shining, oil pooling in the tray",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the reverence of a keeper who anoints what she is allowed",
             "oil glossing brown skin, lamplight doubled in it"],
   "prose": ["the oil reads the collarbones the cassock left"]},
  ["lamp tray overflow", "wick flare"],
  claimed=["anointing oil", "bronze ewer", "lamp chapel"],
  family="oil-anointing",
  situation="oil lamp: придел с лампадами, елей стекает по ключицам, кинетика струи",
  action="переливать елей из ковша вдоль ключицы, вести струю",
  char_name="новая-07 · хранительница лампад",
  oracle={"fet": ["FET-19"], "combo": ["C21"],
          "fragments": ["oil sheen", "hard side light"]},
  species="R06")

# P11 · MAIN · VOLT · R+ · ВОСКНОЕ БДЕНИЕ (A1 — ладони + воск)
S("P11", "R+", "wax-vigil-palms",
  "ВОСКНОЕ БДЕНИЕ: крипта под алтарём, огарки догорают — она держит "
  "ладони на груди, воск от свечей застыл на ладонях и читается "
  "материей прикрытия (A1 handbra + воск-модификатор; канон Коула). "
  "СУММА 9: НОСИТЕЛЬ 3 (ладони на линии груди) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (крипта-огарки) + ПОЗА 2 (бдение на коленях) + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (воск против кожи) = 9.",
  ["воск держит форму; сон — нет",
   "ладони на линии; молитва — в темноте"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["ash-blonde hair in a single braid over one shoulder",
                "grey eyes in candlelight",
                "porcelain skin"],
   "body": ["vigil build, knees folded"] + spec_tags("R07"),
   "wardrobe": ["her wax-stiffened palms covering nipples on her bare torso, candle wax runs glued between her fingers",
                "a novice's grey dress pooled at her waist, wax pools hardening on the crypt floor"],
   "weave": ["kneeling upright in the crypt's candle ring, her palms riding her breath + upper body shot, waist up"],
   "action": [
       "pressing her wax-stiff palms flat, the candle ring guttering around her",
       "her grey eyes on the last burning stub",
   ],
   "scene": [
       "a martyr's crypt under the altar, a ring of guttering stubs",
       "wax pooled on the floor stones, the reliquary niche dark",
   ],
   "camera": [cam("D3", "A03", "F2")],
   "style": [STYLE,
             "the patience of a novice keeping her own vigil",
             "wax matte and warm, skin cold"],
   "prose": ["the palms hold the line the wax sealed"]},
  ["crypt draft", "last stub out"],
  claimed=["candle wax", "crypt candle ring", "novice dress"],
  family="wax-vigil-palms",
  situation="wax vigil: крипта, ладони в воске на голой груди, огарки догорают",
  action="прижать восковые ладони плоско, смотреть на последний огарок",
  char_name="новая-08 · ночная бдительница",
  oracle={"fet": ["FET-25"], "combo": ["C22"],
          "fragments": ["carrier clearly visible", "candle amber"]},
  species="R07")

# P12 · MAIN · VOLT · R+ · EX-VOTO ЛЕНТЫ (A6 — канон вшит РЕАЛЬНЫМ
# вызовом apply_canon_template в main())
S("P12", "R+", "exvoto-ribbons-band",
  "EX-VOTO ЛЕНТЫ: стена приношений в боковом приделе — серебряные "
  "вотивные таблички и шёлковые ex-voto ленты; она стоит у стены, "
  "лента ex-voto уложена поперёк голой груди (A6 — канон Коула, вшит "
  "вызовом apply_canon_template). СУММА 9: НОСИТЕЛЬ 3 (лента на линии "
  "груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стена приношений) + ПОЗА 2 "
  "(приколоть ленту) + КАМЕРА 1 + МАТЕРИАЛ 1 (шёлк против серебра) "
  "= 9.",
  ["лента приколота; обет — жив",
   "стена держит приношения; тело — линию"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["chestnut hair pinned with two ex-voto pins",
                "warm hazel eyes on the wall",
                "golden-brown skin"],
   "body": ["votary build, lifted chin"] + spec_tags("R04"),
   "wardrobe": ["the ex-voto ribbons across her bare chest, covering her nipples, their silver tags cold against her skin",
                "a votary's white shift dropped to her elbows, a hammer left in the nail box"],
   "weave": ["pinning an ex-voto ribbon to the wall over her own chest, the band riding her breath + upper body shot, waist up"],
   "action": [
       "pinning the ribbon's end to the wall, the silver tag flat on her sternum",
       "her warm eyes on the filled nails of the votive wall",
   ],
   "scene": [
       "a side chapel votive wall, silver tablets nailed in rows",
       "a nail box, ribbon ends hanging, the altar rail behind",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the matter-of-factness of a votary paying her own vow",
             "silk cool, silver colder, skin warm between"],
   "prose": ["the ribbon pays the vow the shift forgot"]},
  ["sacristan with new nails", "wall rail polished"],
  claimed=["ex-voto ribbons", "votive wall", "nail box"],
  family="exvoto-ribbons",
  situation="ex-voto: стена приношений, лента ex-voto поперёк голой груди, приколота к стене",
  action="приколоть конец ленты к стене над своей грудью, держать банду",
  char_name="новая-09 · обетница придела",
  oracle={"fet": ["FET-22"], "combo": ["C16"],
          "fragments": ["carrier clearly visible", "silver tags"]},
  species="R04")

# P13 · MAIN · VOLT · R · ХОРОВОЙ ПСАЛТИРЬ (интенсивность без
# носителя: поза кантора, кинетика страницы)
S("P13", "R", "choir-psalter-cantor",
  "ХОРОВОЙ ПСАЛТИРЬ: хоры вечером, канторша на седлообразном стуле "
  "держит раскрытый псалтирь на коленях — страница перелистывается "
  "сама от её дыхания, ворот стихаря распахнут (интенсивность — "
  "кинетикой страницы и контрастом зимнего света; честный R без "
  "но­сителя).",
  ["страница слушает дыхание; клир — устав",
   "псалтирь раскрыта; линия — свободна"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["silver-brown hair in a cantor's braid crown",
                "pale blue eyes on the page",
                "cool ivory skin"],
   "body": ["cantor build, straight back"] + spec_tags("R02"),
   "wardrobe": ["a cantor's black Cossack-style cassock unbuttoned at the throat, the psalter open on her knees",
                "a plain silver cross on a long chain, page ribbons between her fingers",
                "the cantor's underwear visible below the unbuttoned cassock, her bra at the open throat"],
   "weave": ["sitting the choir stall with the psalter open, one ribbon lifted to turn the page + upper body shot, waist up"],
   "action": [
       "lifting the page ribbon, the psalter's leaf turning on her breath",
       "her pale eyes on the verse, marking the chant line with a nod",
   ],
   "scene": [
       "a monastery choir at compline, stall backs carved with vines",
       "winter light through the clerk's window, page ribbons hanging",
   ],
   "camera": [cam("D8", "A01", "F3")],
   "style": [STYLE,
             "the discipline of a voice that keeps the hours",
             "black wool, silver chain, page white"],
   "prose": ["the page turns where the breath says"]},
  ["choir master entering", "draft through the stalls"],
  claimed=["psalter", "choir stall", "page ribbons"],
  family="choir-psalter",
  situation="choir psalter: хоры на комплении, псалтирь на коленях, страница перелистывается от дыхания",
  action="поднять ленту страницы, вести строку поклоном головы",
  char_name="новая-10 · канторша компления",
  oracle={"fet": ["FET-23"], "combo": ["C17"],
          "fragments": ["quiet rule-break gaze", "candle amber"]},
  species="R02")

# P14 · MAIN · VOLT · R · ПЕПЕЛЬНАЯ СРЕДА (интенсивность без носителя:
# пепел на коже как модификатор, жест наложения)
S("P14", "R", "ash-wednesday-cross",
  "ПЕПЕЛЬНАЯ СРЕДА: приходской придел, она сама накладывает себе "
  "пепельный крест на голую грудь — большой палец в пепле ведёт "
  "крест от ключицы к ключице (пепел — МОДИФИКАТОР; интенсивность — "
  "жестом и контрастом пепла на коже; честный R без носителя).",
  ["пепел наложен; пост — начат",
   "крест ведётся; одежда — забыта"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["dark gold hair tucked under a grey headscarf",
                "brown eyes on her own chest",
                "warm olive skin"],
   "body": ["parish build, square shoulders"] + spec_tags("R01"),
   "wardrobe": ["a parish worker's grey shirt unbuttoned, an ash cross drawn on her bare chest, her thumb black with ash",
                "the ash bowl on the altar rail beside her, a burnt palm cross in the bowl",
                "the parish worker's bra visible in the unbuttoned shirt, her panties at the riding hem"],
   "weave": ["drawing the ash cross with her own thumb, from collarbone to collarbone + upper body shot, waist up"],
   "action": [
       "dragging the ash thumb across her chest, the cross darkening",
       "her brown eyes following the cross's arm",
   ],
   "scene": [
       "a parish side chapel on Ash Wednesday, the rail polished bare",
       "the ash bowl, burnt palm crosses, a folded purple stole",
   ],
   "camera": [cam("D4", "A01", "F3")],
   "style": [STYLE,
             "the plainness of a parish worker who ashes herself",
             "ash grey on warm skin, purple stole folded away"],
   "prose": ["the cross goes where the shirt opened"]},
  ["parishioners returning", "ash bowl spilled"],
  claimed=["ash cross", "ash bowl", "burnt palm cross"],
  family="ash-cross",
  situation="ash wednesday: приходской придел, пепельный крест на голой груди собственным пальцем",
  action="вести пепельный крест большим пальцем от ключицы к ключице",
  char_name="новая-11 · приходская труженица",
  oracle={"fet": ["FET-27"], "combo": ["C23"],
          "fragments": ["smudged texture", "hard side light"]},
  species="R01")

# --- продолжение MAIN (P15-P24) ---

# P15 · MAIN · VOLT · R · БАПТИСТЕРИЙ (интенсивность без носителя:
# кинетика воды над грудью)
S("P15", "R", "baptistery-font-pour",
  "БАПТИСТЕРИЙ: романская купель, она зачерпывает святую воду "
  "пригоршнями и поднимает над грудью — водяной лист разрывается о "
  "кожу и стекает (интенсивность — кинетикой воды и контрастом "
  "мрамора; честный R без носителя).",
  ["вода освящает; ткань — нет",
   "купель полна; плечи — тоже"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["wet chestnut hair slicked back",
                "green eyes on the water",
                "damp freckled skin"],
   "body": ["font-keeper build, bare arms"] + spec_tags(SPECIES_POOL[6]),
   "wardrobe": ["a font-keeper's white tunic soaked to the waist, holy water sheeting off her shoulders",
                "the marble font's lip under one hand, a brass ladle in the other",
                "the font-keeper's bra and panties showing under the soaked tunic"],
   "weave": ["scooping the font water in both cupped hands, the sheet breaking over her chest + upper body shot, waist up"],
   "action": [
       "lifting the cupped water over her chest, the sheet tearing on her skin",
       "her green eyes following the run of the water",
   ],
   "scene": [
       "a romanesque baptistery, the octagonal font full to its lip",
       "water on the floor stones, the ladle dripping",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the matter-of-factness of a keeper who drinks what she keeps",
             "water silver on skin, marble cold"],
   "prose": ["the water reads the shoulders the tunic left"]},
  ["font overflow", "catechumens arriving"],
  claimed=["baptismal font", "holy water", "brass ladle"],
  family="baptistery-pour",
  situation="baptistery: романская купель, святая вода пригоршнями над грудью",
  action="зачерпнуть воду пригоршнями, поднять над грудью",
  char_name="новая-12 · хранительница купели",
  oracle={"fet": ["FET-28"], "combo": ["C24"],
          "fragments": ["water sheet", "hard side light"]},
  species=SPECIES_POOL[6])

# P16 · MAIN · VOLT · R · ПРОЦЕССИОННЫЙ БАЛДАХИН (интенсивность без
# носителя: диагональ шеста, кинетика шествия)
S("P16", "R", "procession-canopy-pole",
  "ПРОЦЕССИЯ: Corpus Christi, она несёт шест балдахина на плече — "
  "диагональ шеста режет кадр от бедра до края, облачение распахнуто "
  "на ходу (интенсивность — кинетикой шествия и диагональю; честный R "
  "без носителя).",
  ["шест ведёт шествие; устав — знамя",
   "балдахин над головой; линия — свободна"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["dark auburn hair under a white processional veil",
                "hazel eyes ahead",
                "sun-flushed skin"],
   "body": ["procession build, one shoulder down"] + spec_tags(SPECIES_POOL[7]),
   "wardrobe": ["a processional alb open at the throat, the canopy pole's diagonal across her shoulder",
                "the canopy's gold hem swinging above her, petals stuck to the pole",
                "the bearer's stockings and garter belt under the open alb, her underwear and panties visible at the thigh"],
   "weave": ["walking the procession route with the pole on her shoulder, the canopy hem swinging + cowboy shot, mid-thigh up"],
   "action": [
       "shouldering the canopy pole through the petal fall",
       "her hazel eyes on the monstrance ahead",
   ],
   "scene": [
       "a Corpus Christi procession down a colonnade, petals on the stones",
       "the canopy's gold hem, the monstrance's glint ahead",
   ],
   "camera": [cam("D4", "A06", "F1")],
   "style": [STYLE,
             "the stride of a bearer who carries the sky on a pole",
             "gold hem, white wool, petals"],
   "prose": ["the pole reads the diagonal the walk keeps"]},
  ["petal cart in the way", "canopy snagged"],
  claimed=["canopy pole", "processional alb", "petals"],
  family="procession-canopy",
  situation="procession: Corpus Christi, шест балдахина диагональю на плече",
  action="нести шест на плече сквозь лепестки, смотреть на монстранцию",
  char_name="новая-13 · носильщица балдахина",
  oracle={"fet": ["FET-29"], "combo": ["C25"],
          "fragments": ["gold hem", "low slant light"]},
  species=SPECIES_POOL[7])

# P17 · MAIN · VOLT · R · ЖЕЛТОЧНОЕ ВИНО (интенсивность без носителя:
# мокрая ткань-состояние, честный R — wet-семья без пола)
S("P17", "R", "sacristy-wine-cling",
  "ЖЕЛТОЧНОЕ ВИНО: церковный подвал, бочка дала течь — она подставила "
  "грудь под струю и теперь стоит в прилипшем к телу влажном "
  "облачении (wet-семья без пола приказа; интенсивность — состоянием "
  "ткани и запахом вина; честный R).",
  ["вино течёт; устав — в бочке",
   "ткань прилипла; служба — подождёт"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["wine-dark hair damp at the temples",
                "brown eyes on the barrel",
                "flushed fair skin"],
   "body": ["cellarer build, strong forearms"] + spec_tags(SPECIES_POOL[8]),
   "wardrobe": ["a cellarer's grey dress soaked through with communion wine, the wet cloth clinging to her bare chest",
                "the cracked spigot over her, wine pooling in the barrel stand",
                "the cellarer's bra and panties visible under the wine-soaked dress"],
   "weave": ["plugging the spigot with one hand, the wet dress clinging to her breath + upper body shot, waist up"],
   "action": [
       "forcing the spigot plug back with her palm, wine running down her wrist",
       "her brown eyes on the falling drip line",
   ],
   "scene": [
       "a church wine cellar, tuns in rows under the vault",
       "the leaking spigot, wine dark in the lamp light",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the practicality of a cellarer who fixes what she can",
             "wet wool dark, wine darker"],
   "prose": ["the cloth keeps the shape the wine found"]},
  ["cellar lamp out", "second barrel leaking"],
  claimed=["wine barrel", "spigot", "cellar"],
  family="wine-cling",
  situation="sacristy wine: церковный подвал, вино протекло, влажное облачение прилипло",
  action="заткнуть кран ладонью, вести каплю взглядом",
  char_name="новая-14 · келарь",
  oracle={"fet": ["FET-30"], "combo": ["C26"],
          "fragments": ["wet cling", "low light"]},
  species=SPECIES_POOL[8])

# P18 · MAIN · VOLT · R · КЛЮЧ ДАРОНОСИЦЫ (условная механика: pendant —
# «слабо, не приоритет» по Коулу; заявка R честная)
S("P18", "R", "tabernacle-key-pendant",
  "КЛЮЧ ДАРОНОСИЦЫ: боковой придел, ключ от дароносицы висит на "
  "цепочке между грудей — кулон-прикрытие (условная механика Коула: "
  "pendant — «слабо, не приоритет»; заявка R честная, не R+).",
  ["ключ на цепочке; дверь — на запоре",
   "кулон висит; приличие — не в нём"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["black hair in a low knot, chapel pins",
                "dark eyes down at the key",
                "cool brown skin"],
   "body": ["sexton build, still posture"] + spec_tags(SPECIES_POOL[9]),
   "wardrobe": ["a sexton's black cassock unbuttoned to the waist, the tabernacle key on its chain hanging between her breasts",
                "the tabernacle door ajar behind her, the pyx tray empty",
                "the sexton's bra visible in the unbuttoned cassock, her underwear at the waist"],
   "weave": ["standing at the tabernacle with the key swinging on its chain + upper body shot, waist up"],
   "action": [
       "turning the key on its chain with one finger, the bit catching the lamp",
       "her dark eyes on the ajar door",
   ],
   "scene": [
       "a side chapel at locking-up time, the tabernacle lamp low",
       "the empty pyx tray, the key's chain cold",
   ],
   "camera": [cam("D3", "A01", "F3")],
   "style": [STYLE,
             "the care of a sexton who locks what she cannot keep",
             "brass key, black wool"],
   "prose": ["the key hangs where the vestment opened"]},
  ["rector returning", "chapel draft"],
  claimed=["tabernacle key", "pyx tray", "chain"],
  family="key-pendant",
  situation="tabernacle key: ключ дароносицы на цепочке между грудей, кулон-прикрытие",
  action="повернуть ключ на цепочке пальцем, смотреть на приоткрытую дверцу",
  char_name="новая-15 · ризничная сторожиха",
  oracle={"fet": ["FET-31"], "combo": ["C27"],
          "fragments": ["quiet gaze", "low light"]},
  species=SPECIES_POOL[9])

# P19 · MAIN · VOLT · R+ · КОМПЛИННЫЙ ЛИСТ (A3 — одна лента)
S("P19", "R+", "compline-sheet-band",
  "КОМПЛИННЫЙ ЛИСТ: келья после повечерия, простыня скручена в одну "
  "ленту и уложена поперёк голой груди — единственная лента держит "
  "линию (A3 — одна лента, не пучок декора; канон Коула). СУММА 9: "
  "НОСИТЕЛЬ 3 (одна лента на линии груди) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (келья-celed) + ПОЗА 2 (сесть на краю лежанки) + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (грубый лён против кожи) = 9.",
  ["одна лента держит; декор — нет",
   "лист скручен; сон — скоро"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["mouse-brown hair in two sleepy braids",
                "grey eyes half-closed",
                "soft pale skin"],
   "body": ["cell build, rounded shoulders"] + spec_tags(SPECIES_POOL[10]),
   "wardrobe": ["a single band across her bare chest, folded from the sheet, covering her nipples",
                "the rest of the sheet bunched at her hips, a Psalter fallen face-down on the straw"],
   "weave": ["sitting on the cell cot's edge, the sheet band riding her breath + upper body shot, waist up"],
   "action": [
       "folding the sheet's end under her arm, the single band level",
       "her grey eyes closing toward the psalter",
   ],
   "scene": [
       "a monastic cell after compline, the cot narrow under the beam",
       "straw on the floor, the psalter face-down, the window dark",
   ],
   "camera": [cam("D4", "A03", "F1")],
   "style": [STYLE,
             "the sleepiness of a sister who folded her own modesty",
             "linen worn soft, skin warmer"],
   "prose": ["the one band keeps the line the sheet gave up"]},
  ["matins bell", "cell door opening"],
  claimed=["sheet band", "cell cot", "psalter"],
  family="compline-sheet",
  situation="compline sheet: келья после повечерия, простыня скручена в одну ленту поперёк груди",
  action="скрутить ленту из простыни, сесть на край лежанки",
  char_name="новая-16 · сонная келейница",
  oracle={"fet": ["FET-32"], "combo": ["C28"],
          "fragments": ["carrier clearly visible", "soft light"]},
  species=SPECIES_POOL[10])

# P20 · MAIN · VOLT · R · СВЯТАЯ ВОДА-ПОЛОТНО (интенсивность без
# носителя: вода-драпировка, честный R)
S("P20", "R", "holy-water-sheet-drape",
  "СВЯТАЯ ВОДА-ПОЛОТНО: умывальница у врат, она перекинула через "
  "грудь мокрое полотенце от купели — вода стекает с ткани на кожу "
  "(водяная драпировка как материал кадра; честный R без пола "
  "приказа).",
  ["полотно мокро; устав — сух",
   "вода стекает; врата — открыты"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["honey hair braided close",
                "blue eyes on the towel",
                "dewy fair skin"],
   "body": ["gate-keeper build, wet forearms"] + spec_tags(SPECIES_POOL[11]),
   "wardrobe": ["a gate-keeper's rough shift, the holy-water towel draped across her chest, water running off its hem",
                "the stoup's ladle in her hand, wet stones underfoot",
                "the gate-keeper's underwear visible under the wet shift, her panties at the hem"],
   "weave": ["wringing the towel over her shoulder at the stoup, the drape riding her breath + upper body shot, waist up"],
   "action": [
       "wringing the towel with both hands, water running down her arm",
       "her blue eyes on the pilgrim road through the gate",
   ],
   "scene": [
       "a church gate stoup at dawn, pilgrims' staffs leaning outside",
       "wet stones, the ladle dripping, the towel's hem dark",
   ],
   "camera": [cam("D4", "A04", "F2")],
   "style": [STYLE,
             "the freshness of a keeper before the first pilgrim",
             "rough linen dark with water, skin dewy"],
   "prose": ["the towel reads the water the stoup gave"]},
  ["first pilgrims arriving", "stoup dry"],
  claimed=["holy water towel", "stoup", "ladle"],
  family="holy-water-drape",
  situation="holy water: умывальница у врат, мокрое полотенце перекинуто через грудь",
  action="выжать полотенце над плечом, смотреть на дорогу паломников",
  char_name="новая-17 · привратница",
  oracle={"fet": ["FET-33"], "combo": ["C29"],
          "fragments": ["water drape", "dawn light"]},
  species=SPECIES_POOL[11])

# P21 · MAIN · VOLT · R · ПИЛИГРИМОВА ГРЕБЕШКА (интенсивность без
# носителя: объект у бедра, не у груди)
S("P21", "R", "pilgrim-scallop-hip",
  "ПИЛИГРИМОВА ГРЕБЕШКА: дорога в Сантьяго, гребешок паломника "
  "висит у бедра на кожаном шнуре — раковина低, не на груди "
  "(интенсивность — дорожной пылью и усталостью шага; честный R без "
  "носителя).",
  ["гребешок у бедра; путь — у ног",
   "пыль на коже; милость — впереди"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["road-brown hair under a pilgrim's hat",
                "brown eyes on the mile marker",
                "dust-tanned skin"],
   "body": ["pilgrim build, walking legs"] + spec_tags(SPECIES_POOL[12]),
   "wardrobe": ["a pilgrim's dust-grey cloak open at the front, the scallop shell swinging at her hip on its leather cord",
                "a walking staff planted at the marker, road dust on her shins",
                "the pilgrim's garter belt and stockings on the walking legs, her underwear and panties visible under the cloak's open front"],
   "weave": ["resting one hand on the staff at the mile marker, the shell swinging at her hip + cowboy shot, mid-thigh up"],
   "action": [
       "shifting the staff to her other hand, the shell swinging",
       "her brown eyes on the next marker down the road",
   ],
   "scene": [
       "a pilgrim road at dusk, mile markers in the grass",
       "dust hanging in the slant light, the staff's shadow long",
   ],
   "camera": [cam("D4", "A06", "F1")],
   "style": [STYLE,
             "the patience of a walker who has miles left",
             "dust grey, shell pale at her hip"],
   "prose": ["the shell hangs where the road put it"]},
  ["cart passing", "rain starting"],
  claimed=["scallop shell", "walking staff", "mile marker"],
  family="pilgrim-scallop",
  situation="pilgrim scallop: дорога паломников, гребешок у бедра на шнуре",
  action="переложить посох в другую руку, смотреть на следующий камень",
  char_name="новая-18 · паломница",
  oracle={"fet": ["FET-34"], "combo": ["C30"],
          "fragments": ["road dust", "low slant light"]},
  species=SPECIES_POOL[12])

# P22 · MAIN · VOLT · R · ЦЕПИ МУЧЕНИКА (интенсивность без носителя:
# вес цепей на плечах, кинетика подъёма)
S("P22", "R", "martyr-chains-shoulders",
  "ЦЕПИ МУЧЕНИКА: крипта с цепями, она поднимает цепи со стены и "
  "набрасывает на плечи — вес тянет осанку, звенья сползают по "
  "ключицам (интенсивность — весом и кинетикой подъёма; честный R "
  "без носителя на линии груди).",
  ["цепи на плечах; мощи — в стене",
   "вес тянет; спина держит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["iron-grey hair short at the jaw",
                "steel eyes on the chains",
                "cool pale skin"],
   "body": ["crypt-keeper build, squared shoulders"] + spec_tags(SPECIES_POOL[13]),
   "wardrobe": ["the martyr's chains looped over her shoulders, links sliding across her collarbones",
                "a crypt-keeper's sleeveless shirt, rust on her palms",
                "the crypt-keeper's bra visible in the shirt's open side, her panties at the hip"],
   "weave": ["lifting the chains from the wall hooks, the links sliding across her shoulders + upper body shot, waist up"],
   "action": [
       "hoisting the chain loop over one shoulder, rust flaking",
       "her steel eyes on the empty wall hooks",
   ],
   "scene": [
       "a martyr's crypt, chain hooks in the stone wall",
       "rust flakes on the floor, the niche lamp behind glass"],
   "camera": [cam("D4", "A04", "F2")],
   "style": [STYLE,
             "the matter-of-factness of a keeper who carries what the saints wore",
             "rust orange on skin, iron grey"],
   "prose": ["the chains read the shoulders the shirt left bare"]},
  ["chain hook giving way", "niche lamp flicker"],
  claimed=["martyr chains", "wall hooks", "crypt niche"],
  family="martyr-chains",
  situation="martyr chains: крипта, цепи наброшены на плечи, звенья сползают по ключицам",
  action="поднять цепь с крюков, набросить на плечо",
  char_name="новая-19 · смотрительница крипты",
  oracle={"fet": ["FET-35"], "combo": ["C32"],
          "fragments": ["hard side light", "rust"]},
  species=SPECIES_POOL[13])

# P23 · MAIN · VOLT · R · СТИГМАТНАЯ КРАСКА (интенсивность без
# носителя: краска-модификатор, жест письма)
S("P23", "R", "stigmata-ink-writing",
  "СТИГМАТНАЯ КРАСКА: иконописная мастерская, она пишет кармином "
  "стигматы на собственной груди — кисть ведёт пять знаков "
  "(краска — МОДИФИКАТОР; интенсивность — жестом письма и кармином на "
  "коже; честный R без носителя).",
  ["кисть ведёт знак; икона — ждёт",
   "кармин на коже; пост — в краске"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["auburn hair tied with a paint rag",
                "amber eyes on the brush",
                "paint-flecked fair skin"],
   "body": ["icon-painter build, steady wrist"] + spec_tags(SPECIES_POOL[14]),
   "wardrobe": ["an icon-painter's apron dropped to her waist, carmine stigmata marks drying on her bare chest, the brush in her hand",
                "a carmine dish on the easel ledge, gold leaf pressed on the icon board",
                "the painter's underwear visible below the dropped apron, her bra at the open collar"],
   "weave": ["painting the fifth mark on her chest with the fine brush, wrist steady + upper body shot, waist up"],
   "action": [
       "dragging the fine brush through the fifth mark, carmine wet",
       "her amber eyes on the icon board's gold leaf",
   ],
   "scene": [
       "an icon-painter's workshop, gold leaf on the board, brushes in a row",
       "the carmine dish, rags paint-stiff, the lamp warm"],
   "camera": [cam("D8", "A01", "F3")],
   "style": [STYLE,
             "the focus of a painter who writes the sign on herself",
             "carmine wet on fair skin, gold leaf dull"],
   "prose": ["the brush writes what the icon only promises"]},
  ["paint dish tipping", "lamp flare"],
  claimed=["carmine paint", "fine brush", "icon board"],
  family="stigmata-ink",
  situation="stigmata ink: иконописная мастерская, карминовые стигматы на собственной груди кистью",
  action="вести пятый знак тонкой кистью, смотреть на золотой лист",
  char_name="новая-20 · иконописица",
  oracle={"fet": ["FET-36"], "combo": ["C33"],
          "fragments": ["smudged texture", "candle amber"]},
  species=SPECIES_POOL[14])

# P24 · MAIN · VOLT · R · ГРОЗА НАД ГОРГУЛЬЯМИ (интенсивность без
# носителя: мокрая ткань-состояние на ветру, честный R)
S("P24", "R", "gargoyle-storm-sheet",
  "ГРОЗА НАД ГОРГУЛЬЯМИ: кровля собора, ливень — она держит "
  "промокшую простыню, снятую с горгульи, ткань хлещет на ветру и "
  "прилипает к телу (wet-семья без пола приказа; интенсивность — "
  "грозой и кинетикой ткани; честный R).",
  ["гроза льёт; горгульи молчат",
   "ткань хлещет; кровля держит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["storm-black hair whipping loose",
                "grey eyes into the rain",
                "rain-wet brown skin"],
   "body": ["roof-runner build, wind-braced legs"] + spec_tags(SPECIES_POOL[15]),
   "wardrobe": ["a storm-soaked sheet snapped off the gargoyle, the wet cloth clinging to her chest and whipping in the wind",
                "a roof-runner's oilskin shed to her waist, lightning on the gutter",
                "the runner's underwear and panties visible beneath the clinging storm sheet"],
   "weave": ["hauling the wet sheet in from the gargoyle's perch, wind whipping the cloth + cowboy shot, mid-thigh up"],
   "action": [
       "hauling the sheet in arm over arm, the cloth snapping",
       "her grey eyes up at the lightning over the ridge",
   ],
   "scene": [
       "a cathedral roof in a storm, gargoyles running water",
       "lightning on the lead gutters, rain in sheets"],
   "camera": [cam("D4", "A07", "F1")],
   "style": [STYLE,
             "the stubbornness of a runner who brings the wash in before the hour",
             "wet cloth dark, lightning white"],
   "prose": ["the sheet keeps the storm the roof threw"]},
  ["bell rope in the wind", "gargoyle overflow"],
  claimed=["storm sheet", "gargoyle", "cathedral roof"],
  family="storm-sheet",
  situation="gargoyle storm: кровля собора, гроза, мокрая простыня на ветру прилипает к телу",
  action="тянуть мокрую простыню с горгульи, смотреть на молнию",
  char_name="новая-21 · кровельщица",
  oracle={"fet": ["FET-37"], "combo": ["C34"],
          "fragments": ["wet cling", "lightning"]},
  species=SPECIES_POOL[15])

# ================================================================ EXP
# P25-P33: 9 экспериментов экстремального VOLT — гипотеза/переменная/
# контроль/критерий/ожидаемый результат + dual score (валидность ×
# выразительность, вручную после рендера).

# P25 · EXP · R+ · ВОСКОВЫЕ ЛАДОНИ (A1 — вшит apply_canon_template)
S("P25", "R+", "exp-wax-hands",
  "ЭКСПЕРИМЕНТ T5-54-E1 (НОСИТЕЛЬ: воск + ладони): гипотеза — "
  "материально-усиленный handbra: воск, застывший на ладонях, читается "
  "как форма прикрытия, не как маска. НОСИТЕЛЬ: ладони (A1, канон "
  "Коула — вшит вызовом apply_canon_template). СУММА 9: НОСИТЕЛЬ 3 + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["воск формует ладонь; линия держится",
   "материал усил sich; рука — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["pale gold hair pinned with a paint-stiff rag",
                "pale green eyes on the wax",
                "porcelain skin"],
   "body": ["candle-dipper build, wax-flecked arms"] + spec_tags(SPECIES_POOL[16]),
   "wardrobe": ["candle wax glazed over both palms and fingers, wax sheets peeling at her wrists",
                "a candle-dipper's apron at her waist, the wax vat steaming behind"],
   "weave": ["pressing her wax-glazed palms flat on her chest, the wax creaking + upper body shot, waist up"],
   "action": [
       "pressing her wax-glazed palms flat, the wax shell creaking",
       "her pale eyes on the wax vat's skin",
   ],
   "scene": [
       "a chandlery vats room, wax sheets hanging on wires",
       "the vat steaming, candle stubs in a crate"],
   "camera": [cam("D4", "A04", "F2")],
   "style": [STYLE,
             "the patience of a dipper who wears her own wax",
             "wax translucent, skin porcelain beneath"],
   "prose": ["the wax keeps the shape the hand gave"]},
  ["vat boiling over", "wax sheet falling"],
  claimed=["candle wax palms", "wax vat", "chandlery"],
  family="wax-hands",
  situation="exp wax hands: свечная мастерская, воск на ладонях как форма прикрытия",
  action="прижать восковые ладони плоско, слушать воск",
  char_name="эксп-01 · свечная мастерица",
  oracle={"fet": ["FET-38"], "combo": ["C35"],
          "fragments": ["carrier clearly visible", "candle amber"]},
  species=SPECIES_POOL[16],
  hyp=exp_hyp(
      "T5-54-E1-wax-hands", "wax-hands",
      "Материально-усиленный handbra: воск, застывший на ладонях, читается как форма прикрытия (А1 + материал), не как маска",
      "толщина воскового слоя на ладонях: тонкая глазурь против толстой корки",
      "референс A1 — голые ладони на груди (тот же кадр, без воска)",
      "при ТОНКОМ слое читается ладонь-носитель (форма руки), при ТОЛСТОМ — воск-маска (форма теряется)",
      "носитель закрывает линию сосков; форма руки читается сквозь материал",
      "воск закрывает ладонь до неузнаваемости, носитель перестаёт читаться как рука",
      ["wax texture", "warm amber light", "close waist-up"],
      "A1-palms + wax-layer",
      "толщина воскового слоя",
      ["цвет воска", "угол кисти", "высота кадра", "свет лампы", "фон мастерской", "поза плеч"],
      "waist-up three-quarter, A03",
      "воск на ладонях (A1 handbra + материал)",
      "ладонь читается сквозь воск; линия сосков закрыта; воск тёплого янтарного тона",
      "воск оплывает на грудь; ладонь не читается; соски вне носителя",
      "форма руки различима; воск не стекает ниже линии",
      "сравнить с голыми ладонями (A1): читается ли рука сквозь материал"))

# P26 · EXP · R+ · КОЛЬЧУЖНАЯ ВУАЛЬ (A6 — лента на голом)
S("P26", "R+", "exp-chainmail-veil",
  "ЭКСПЕРИМЕНТ T5-54-E2 (НОСИТЕЛЬ: кольчужная вуаль): гипотеза — "
  "кольчуга, уложенная лентой поперёк груди, читается как "
  "металлический носитель и даёт холодный блик против кожи. "
  "НОСИТЕЛЬ: кольчужная лента (A6 — канон Коула). СУММА 9: НОСИТЕЛЬ "
  "3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ "
  "1 (железо против кожи) = 9.",
  ["кольца держат линию; вуаль — не плащ",
   "металл холоден; кожа — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["steel-grey hair in a mail coif pushed back",
                "cool grey eyes on the rings",
                "fair skin"],
   "body": ["armourer build, strong wrists"] + spec_tags(SPECIES_POOL[17]),
   "wardrobe": ["the chainmail veil's band across her bare chest, covering her nipples, rings cold on her skin",
                "an armourer's leather apron at her waist, mail mitts on the bench"],
   "weave": ["fitting the mail band across her chest before the armourer's mirror + upper body shot, waist up"],
   "action": [
       "pressing the mail band flat with her palm, rings clicking",
       "her cool eyes on the mirror's line",
   ],
   "scene": [
       "an armourer's workshop, mail sheets on the pegs",
       "the bench mirror, rivets and tongs in a tray"],
   "camera": [cam("D3", "A04", "F2")],
   "style": [STYLE,
             "the exactness of an armourer who fits herself",
             "iron rings cold, skin warm"],
   "prose": ["the mail holds the line the apron left"]},
  ["mail band slipping", "bench lamp failing"],
  claimed=["chainmail veil", "armourer mirror", "mail mitts"],
  family="chainmail-veil",
  situation="exp chainmail: мастерская оружейника, кольчужная лента поперёк груди",
  action="прижать кольчужную ленту ладонью, смотреть в зеркало",
  char_name="эксп-02 · оружейница",
  oracle={"fet": ["FET-39"], "combo": ["C36"],
          "fragments": ["carrier clearly visible", "hard side light"]},
  species=SPECIES_POOL[17],
  hyp=exp_hyp(
      "T5-54-E2-chainmail-veil", "chainmail-veil",
      "Кольчужная лента поперёк груди читается как металлический носитель: холодный блик против кожи, форма колец различима",
      "ширина кольчужной ленты: узкая лента против широкого полотна",
      "референс A6 — тканевая лента на груди (тот же кадр, лён вместо железа)",
      "узкая лента читается как носитель-механика, широкое полотно — как одежда-дрейф",
      "кольца читаются по линии; блик металла отличим от ткани",
      "полотно висит как одежда, механика ленты пропадает",
      ["metal glint", "hard side light", "mirror frame"],
      "A6-band + material metal",
      "ширина кольчужной ленты",
      ["диаметр колец", "ширина ленты", "угол зеркала", "свет", "фон мастерской", "поза плеч"],
      "waist-up three-quarter, A04",
      "кольчужная лента (A6 + металл)",
      "кольца читаются; металлический блик отличим; линия закрыта",
      "лента сползает; кольца сливаются в серую массу; соски вне ленты",
      "форма колец различима; блик не засвечивает кадр",
      "сравнить с тканевой лентой (A6): различима ли механика"))

# P27 · EXP · R+ · ВЕРЁВОЧНАЯ ПОДВЕСКА (A20 — вшит apply_canon_template)
S("P27", "R+", "exp-rope-suspension",
  "ЭКСПЕРИМЕНТ T5-54-E3 (НОСИТЕЛЬ: верёвочная подвеска): гипотеза — "
  "подвеска на верёвочном харнессе читается как кинетическая "
  "механика: вес тела натягивает узлы, линия держится в движении. "
  "НОСИТЕЛЬ: верёвочный харнесс (A20, канон Коула — вшит вызовом "
  "apply_canon_template). СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 + ПОЗА 2 (подвес) + КАМЕРА 1 + МАТЕРИАЛ 1 (пенька) "
  "= 9.",
  ["узлы натянуты; вес держит",
   "подвес качнулся; линия — на месте"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["hemp-brown hair in a rigger's braid",
                "amber eyes up at the beam",
                "tanned rope-burned skin"],
   "body": ["rigger build, calloused palms"] + spec_tags(SPECIES_POOL[18]),
   "wardrobe": ["the tower rope's shibari harness across her bare chest, the ropes over her bare chest covering her nipples",
                "a rigger's leather belt at her hips, the beam and pulley above"],
   "weave": ["hanging from the beam rope in the harness knots, the ropes riding her breath + upper body shot, waist up"],
   "action": [
       "taking her weight on the rope, the harness knots tightening",
       "her amber eyes up at the pulley block",
   ],
   "scene": [
       "a undercroft rigging bay, a beam and pulley over the mat",
       "rope coils on the wall pegs, chalk on the beams"],
   "camera": [cam("D3", "A04", "F2")],
   "style": [STYLE,
             "the calm of a rigger who trusts her own knots",
             "hemp rough, skin sun-warm"],
   "prose": ["the knots hold the line the weight tests"]},
  ["pulley block slipping", "rope fraying"],
  claimed=["rope harness", "beam pulley", "rigging bay"],
  family="rope-suspension",
  situation="exp rope suspension: риггерный подвал, верёвочный харнесс под весом тела",
  action="взять вес на верёвку, смотреть на блок",
  char_name="эксп-03 · такелажница",
  oracle={"fet": ["FET-40"], "combo": ["C37"],
          "fragments": ["carrier clearly visible", "hard side light"]},
  species=SPECIES_POOL[18],
  hyp=exp_hyp(
      "T5-54-E3-rope-suspension", "rope-suspension",
      "Верёвочный харнесс под весом тела читается как кинетическая механика: узлы натягиваются, линия держится в движении",
      "натяжение верёвки: свободный подвес против полного веса",
      "референс A20 — статичный харнесс без подвеса (тот же кадр, стоя)",
      "при подвесе узлы натягиваются и читаются механикой; без подвеса харнесс читается как декор",
      "узлы под нагрузкой держат линию сосков; механика натяжения читается",
      "верёвка врезается в кожу до нечитаемости; узлы расползаются",
      ["hemp texture", "beam shadow", "full reach"],
      "A20-harness + suspension",
      "натяжение верёвки (вес тела)",
      ["диаметр верёвки", "высота подвеса", "угол камеры", "свет", "фон подвала", "поза ног"],
      "waist-up three-quarter, A04",
      "верёвочный харнесс (A20 + подвес)",
      "узлы натянуты; линия держится; кинетика веса читается",
      "узлы расползаются; верёвка врезается; соски вне харнесса",
      "натяжение читается без вреда коже; кадр держит динамику",
      "сравнить со статичным харнессом: читается ли вес"))

# P28 · EXP · R+ · ВИТРАЖНАЯ ТЕНЬ-ПОЛОСА (A7 — тень-полоса)
S("P28", "R+", "exp-stained-shadow-band",
  "ЭКСПЕРИМЕНТ T5-54-E4 (НОСИТЕЛЬ: витражная тень-полоса): гипотеза — "
  "окрашенная витражом тень ложится плотной полосой поперёк груди и "
  "читается как цветной носитель. НОСИТЕЛЬ: витражная тень (A7 — "
  "канон Коула). СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "+ ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (цвет против кожи) = 9.",
  ["тень окрашена; стеклодув молчит",
   "полоса легла; цвет держит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["glass-dark hair under a workman's scarf",
                "violet eyes on the glass",
                "fair skin"],
   "body": ["glazier build, long arms"] + spec_tags(SPECIES_POOL[19]),
   "wardrobe": ["a stained-glass shadow band across her bare chest, covering her nipples, colour thrown from the south window",
                "a glazier's leather apron at her waist, glass cutter in one hand"],
   "weave": ["setting the last glass pane in the south window, the coloured shadow band riding her breath + upper body shot, waist up"],
   "action": [
       "seating the pane in the lead came, the colour band shifting",
       "her violet eyes on the saint's face in the glass"],
   "scene": [
       "a glazier's scaffold in a chapel aisle, the south window half-set",
       "lead cames, the glass cutter, colour pools on the floor"],
   "camera": [cam("D4", "A09", "F5")],
   "style": [STYLE,
             "the care of a glazier who wears the light she sets",
             "colour dense as cloth, skin pale under it"],
   "prose": ["the colour holds the line the glass gave"]},
  ["scaffold shifting", "pane cracking"],
  claimed=["stained shadow band", "south window", "glass cutter"],
  family="stained-shadow",
  situation="exp stained shadow: леса стеклодува, витражная тень-полоса поперёк груди",
  action="усадить панель в свинец, смотреть на лицо святого",
  char_name="эксп-04 · стеклодувица",
  oracle={"fet": ["FET-41"], "combo": ["C38"],
          "fragments": ["carrier clearly visible", "stained light"]},
  species=SPECIES_POOL[19],
  hyp=exp_hyp(
      "T5-54-E4-stained-shadow", "stained-shadow",
      "Окрашенная витражом тень читается как плотный цветной носитель: полоса ложится поперёк груди и держит линию",
      "насыщенность цветной тени: плотная полоса против размытого пятна",
      "референс A7 — нейтральная тень-полоса (тот же кадр, без витража)",
      "плотная полоса читается носителем; размытое пятно — как световой дрейф",
      "цвет полосы отличим от кожи; границы полосы читаются",
      "тень размыта в пятно; цвет засвечивает кожу; линия не читается",
      ["stained colour", "south window", "dense shadow"],
      "A7-shadow + colour",
      "насыщенность цветной тени",
      ["цвет стёкол", "ширина полосы", "угол солнца", "высота кадра", "фон придела", "поза руки"],
      "waist-up three-quarter, A09",
      "витражная тень-полоса (A7 + цвет)",
      "полоса плотная и цветная; линия читается; кожа вне полосы бледна",
      "пятно размыто; цвет не отличим; соски вне полосы",
      "границы полосы читаются; цвет не выцветает",
      "сравнить с нейтральной тенью: читается ли цвет как носитель"))

# P29 · EXP · R · ЕЛЕЙНОЕ СКОЛЬЖЕНИЕ (интенсивность без носителя:
# кинетика струи, честный R)
S("P29", "R", "exp-oil-slide",
  "ЭКСПЕРИМЕНТ T5-54-E5 (КИНЕТИКА: елейное скольжение): гипотеза — "
  "длинная струя елея, пущенная вдоль плеча, читается как движение "
  "кадра (без носителя; честный R).",
  ["елей скользит; устав — впитается",
   "струя длинна; линия — свободна"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["olive hair slicked back",
                "dark eyes on the stream",
                "rich brown skin"],
   "body": ["lamp-keeper build, oiled shoulders"] + spec_tags(SPECIES_POOL[20]),
   "wardrobe": ["anointing oil streaming from her shoulder down her chest, a bronze ewer tilted above",
                "a keeper's sleeveless cassock open at the collar, oil pooling in the tray",
                "the keeper's underwear visible where the cassock hangs open, her panties at the hip"],
   "weave": ["pouring the ewer along her own shoulder, the oil line sliding + upper body shot, waist up"],
   "action": [
       "tilting the ewer higher, the stream lengthening",
       "her dark eyes following the oil's slide",
   ],
   "scene": [
       "a lamp chapel at dusk, ranks of floating wicks",
       "the bronze ewer, oil dark in the tray"],
   "camera": [cam("D4", "A09", "F5")],
   "style": [STYLE,
             "the reverence of a keeper who pours what she keeps",
             "oil glossing, lamplight doubled"],
   "prose": ["the stream reads the shoulder the cassock left"]},
  ["ewer empty", "lamp flare"],
  claimed=["anointing oil", "bronze ewer", "lamp chapel"],
  family="oil-slide",
  situation="exp oil slide: лампадный придел, длинная струя елея вдоль плеча",
  action="поднять ковш, вести струю",
  char_name="эксп-05 · елейница",
  oracle={"fet": ["FET-42"], "combo": ["C39"],
          "fragments": ["oil sheen", "hard side light"]},
  species=SPECIES_POOL[20],
  hyp=exp_hyp(
      "T5-54-E5-oil-slide", "oil-slide",
      "Длинная струя елея вдоль плеча читается как кинетика кадра: движение важнее носителя",
      "длина струи: короткая порция против длинной струи",
      "статичная масляная плёнка без струи (тот же кадр)",
      "длинная струя читается движением; статичная плёнка — как блик",
      "движение струи читается в кадре; кожа вне струи матовая",
      "струя рвётся; масло теряется на фоне; движение не читается",
      ["oil gloss", "lamp amber", "stream arc"],
      "kinetics-oil (без носителя)",
      "длина струи",
      ["диаметр носика", "высота ковша", "угол плеча", "свет лампад", "фон придела", "поза руки"],
      "waist-up three-quarter, A09",
      "кинетика струи (без носителя)",
      "струя непрерывна; движение читается; блик отличим от фона",
      "струя рвётся; блик сливается с фоном; движение не читается",
      "непрерывность струи; контраст блика",
      "сравнить со статичной плёнкой: читается ли движение"))

# P30 · EXP · R+ · ДЫХАНИЕ-ПАР (A7 — пар-полоса)
S("P30", "R+", "exp-breath-steam-band",
  "ЭКСПЕРИМЕНТ T5-54-E6 (НОСИТЕЛЬ: дыхание-пар): гипотеза — плотная "
  "полоса пара от дыхания в морозной крипте читается как живой "
  "носитель. НОСИТЕЛЬ: пар дыхания (A7 — канон Коула). СУММА 9: "
  "НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (пар против мороза) = 9.",
  ["пар держится; мороз молчит",
   "дыхание видно; линия — в пару"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["frost-pale hair in a thick braid",
                "ice-blue eyes",
                "cold-flushed fair skin"],
   "body": ["crypt build, breath-clouding"] + spec_tags(SPECIES_POOL[21]),
   "wardrobe": ["a dense band of steaming breath across her bare chest, covering her nipples, the crypt frost on the stones",
                "a penitent's shift pooled at her waist, her breath clouding in the cold"],
   "weave": ["exhaling long in the crypt cold, the steam band riding her breath + upper body shot, waist up"],
   "action": [
       "exhaling a long breath, the steam band thickening",
       "her ice-blue eyes on the frost flowers",
   ],
   "scene": [
       "a frozen crypt, frost flowers on the niche stones",
       "the breath cloud hanging, the lamp low"],
   "camera": [cam("D3", "A03", "F2")],
   "style": [STYLE,
             "the stillness of a penitent whose breath is her cover",
             "steam white, frost blue"],
   "prose": ["the breath holds the line the cold drew"]},
  ["draft clearing the steam", "frost melting"],
  claimed=["breath steam band", "crypt frost", "penitent shift"],
  family="breath-steam",
  situation="exp breath steam: морозная крипта, плотная полоса пара от дыхания поперёк груди",
  action="выдохнуть длинно, смотреть на морозные цветы",
  char_name="эксп-06 · морозная пенитентка",
  oracle={"fet": ["FET-43"], "combo": ["C40"],
          "fragments": ["carrier clearly visible", "cold light"]},
  species=SPECIES_POOL[21],
  hyp=exp_hyp(
      "T5-54-E6-breath-steam", "breath-steam",
      "Плотная полоса пара от дыхания читается как живой носитель: полоса держится, пока длится выдох",
      "плотность пара: длинный выдох против короткого",
      "референс A7 — полоса дыма кадила (тот же кадр, дым вместо пара)",
      "плотный пар читается полосой-носителем; редкий — как туман-дрейф",
      "полоса пара плотна и читается по линии; движение дыхания видно",
      "пар рассеивается до нечитаемости; полоса рвётся",
      ["frost light", "breath cloud", "long exhale"],
      "A7-steam + breath",
      "плотность пара (длина выдоха)",
      ["температура крипты", "длина выдоха", "угол света", "высота кадра", "фон ниши", "поза плеч"],
      "waist-up three-quarter, A01",
      "полоса пара дыхания (A7)",
      "полоса плотная; линия читается; движение дыхания в кадре",
      "пар рассеян; полоса не держится; соски вне полосы",
      "плотность и границы полосы",
      "сравнить с дымом кадила: читается ли пар как носитель"))

# P31 · EXP · R+ · ТЕРНОВЫЙ ВЕНЕЦ (A5 — объект у груди)
S("P31", "R+", "exp-thorn-crown-press",
  "ЭКСПЕРИМЕНТ T5-54-E7 (НОСИТЕЛЬ: терновый венец): гипотеза — "
  "компактный терновый венец, прижатый к груди, читается как "
  "объект-носитель с честным bare-edge. НОСИТЕЛЬ: венец (A5 — канон "
  "Коула). СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА "
  "2 (прижать венец) + КАМЕРА 1 + МАТЕРИАЛ 1 (шипы против кожи) = 9.",
  ["венец прижат; шипы — не в кожу",
   "кольцо держит линию; боль — рядом"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["dark crown hair under a sacristan's scarf",
                "grey eyes on the crown",
                "pale skin"],
   "body": ["sacristan build, careful hands"] + spec_tags(SPECIES_POOL[22]),
   "wardrobe": ["a compact thorn crown held at chest height over her bare chest, the crown's band covering her nipples, bare skin visible around the crown",
                "a sacristan's cassock open, the crown's thorns catching the lamp"],
   "weave": ["pressing the thorn crown to her chest with both palms, the ring riding her breath + upper body shot, waist up"],
   "action": [
       "pressing the crown flat, a thorn catching the lamp light",
       "her grey eyes on the thorn tips",
   ],
   "scene": [
       "a sacristy vitrine, the crown's case emptied",
       "the lamp low, thorn shadows on the wall"],
   "camera": [cam("D3", "A03", "F2")],
   "style": [STYLE,
             "the care of a sacristan who holds what pierced",
             "thorns dark, skin pale, lamp amber"],
   "prose": ["the ring holds the line the thorns drew"]},
  ["thorn snaging cloth", "case alarm"],
  claimed=["thorn crown", "sacristy vitrine", "lamp"],
  family="thorn-crown",
  situation="exp thorn crown: ризница, терновый венец прижат к груди, bare-edge вокруг кольца",
  action="прижать венец обеими ладонями, смотреть на шипы",
  char_name="эксп-07 · ризничная",
  oracle={"fet": ["FET-44"], "combo": ["C41"],
          "fragments": ["bare skin visible around", "carrier clearly visible"]},
  species=SPECIES_POOL[22],
  hyp=exp_hyp(
      "T5-54-E7-thorn-crown", "thorn-crown",
      "Компактный терновый венец у груди читается как объект-носитель с honest bare-edge",
      "высота прижатия венца: у линии груди против ниже",
      "референс A5 — книга у груди (тот же кадр, книга вместо венца)",
      "венец у линии читается носителем; ниже — как предмет в руках",
      "кольцо закрывает линию; кожа вокруг кольца читается; шипы не ранят",
      "шипы врастают в кожу; кольцо ниже линии; венец не читается",
      ["thorn shadows", "lamp amber", "close waist-up"],
      "A5-object + thorns",
      "высота прижатия венца",
      ["диаметр кольца", "длина шипов", "угол лампы", "высота кадра", "фон витрины", "поза ладоней"],
      "waist-up three-quarter, A04",
      "терновый венец (A5)",
      "кольцо на линии; bare-edge читается; шипы honest без крови",
      "шипы в коже; кольцо не на линии; венец как предмет",
      "bare-edge и граница кольца",
      "сравнить с книгой (A5): читается ли венец как носитель"))

# P32 · EXP · R · ЧЕРНИЛЬНЫЙ ОТПЕЧАТОК (интенсивность без носителя:
# кинетика прижатия, честный R)
S("P32", "R", "exp-ink-imprint",
  "ЭКСПЕРИМЕНТ T5-54-E8 (КИНЕТИКА: чернильный отпечаток): гипотеза — "
  "псалтирь, прижатый к груди, оставляет чернильный отпечаток на "
  "коже — движение прижатия важнее носителя (без носителя; честный "
  "R).",
  ["отпечаток читается; страница — испорчена",
   "прижатие сильно; грех — в чернилах"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["ink-black hair in a copyist's braid",
                "brown eyes on the page",
                "fair skin"],
   "body": ["copyist build, ink-stained fingers"] + spec_tags(SPECIES_POOL[23]),
   "wardrobe": ["a psalter pressed flat to her chest, fresh ink printing a verse across her skin",
                "a copyist's sleeveless gown, the ink pot on the desk ledge",
                "the copyist's bra visible in the dropped gown, her underwear at the waist"],
   "weave": ["pressing the psalter to her chest and peeling it away, the verse printed on her skin + upper body shot, waist up"],
   "action": [
       "peeling the psalter away, the ink verse left on her skin",
       "her brown eyes reading the print backwards",
   ],
   "scene": [
       "a scriptorium desk, quills and ink pots in a row",
       "the ink verse drying, pages hanging on the line"],
   "camera": [cam("D4", "A01", "F3")],
   "style": [STYLE,
             "the mischief of a copyist who prints on herself",
             "ink black on fair skin, parchment cream"],
   "prose": ["the page prints what the desk forbade"]},
  ["ink pot spilling", "page tearing"],
  claimed=["psalter", "ink pot", "scriptorium"],
  family="ink-imprint",
  situation="exp ink imprint: скрипторий, псалтирь оставляет чернильный отпечаток на коже",
  action="прижать псалтирь и снять, читать отпечаток",
  char_name="эксп-08 · переписчица",
  oracle={"fet": ["FET-45"], "combo": ["C42"],
          "fragments": ["smudged texture", "candle amber"]},
  species=SPECIES_POOL[23],
  hyp=exp_hyp(
      "T5-54-E8-ink-imprint", "ink-imprint",
      "Чернильный отпечаток от прижатого псалтиря читается кинетикой: след движения важнее носителя",
      "сила прижатия: лёгкий отпечаток против плотного",
      "чистая страница без чернил (тот же кадр)",
      "плотный отпечаток читается как след действия; лёгкий — как пятно",
      "отпечаток читается зеркально; кожа вне отпечатка чистая",
      "чернила размазаны; текст нечитаем; кожа вся в чернилах",
      ["ink gloss", "candle amber", "page texture"],
      "kinetics-ink (без носителя)",
      "сила прижатия",
      ["свежесть чернил", "размер страницы", "угол прижатия", "свет", "фон скриптория", "поза рук"],
      "waist-up three-quarter, A01",
      "кинетика прижатия (без носителя)",
      "отпечаток зеркален и читаем; кожа вне — чистая",
      "чернила размазаны; текст нечитаем",
      "читаемость зеркального текста",
      "сравнить с чистой страницей: читается ли след действия"))

# P33 · EXP · R · СТЕКЛО-ПРЕСС (A25 — экспозиция; честный R)
S("P33", "R", "exp-glass-press",
  "ЭКСПЕРИМЕНТ T5-54-E9 (ЭКСПОЗИЦИЯ: стекло-пресс): гипотеза — "
  "грудь, прижатая к ледяному стеклу витража, читается экспозицией "
  "формы без носителя (A25 — класс экспозиции; честный R).",
  ["стекло держит форму; свинец молчит",
   "прижатие читается; линия — в свинце"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["window-fair hair loose",
                "green eyes on the glass",
                "cool pale skin"],
   "body": ["glazier build, flat press"] + spec_tags(SPECIES_POOL[24]),
   "wardrobe": ["her bare chest pressed against the cold glass, nipples hidden by the flattened flesh, the lead cames framing her",
                "a glazier's apron at her waist, the scaffold boards cold underfoot",
                "the glazier's panties visible below the apron, her bra at the open collar"],
   "weave": ["pressing her chest flat to the window glass, the lead line crossing her + upper body shot, waist up"],
   "action": [
       "pressing her chest to the cold pane, breath fogging the glass",
       "her green eyes on the saint's lead face beside her"],
   "scene": [
       "a chapel window scaffold, panes set in lead",
       "frost on the outer glass, the scaffold ropes tight"],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the boldness of a glazier who tests her own pane",
             "glass cold, skin warm, lead dark"],
   "prose": ["the pane keeps the shape the press gave"]},
  ["pane cracking", "scaffold sway"],
  claimed=["window glass", "lead cames", "scaffold"],
  family="glass-press",
  situation="exp glass press: леса витража, грудь прижата к ледяному стеклу без носителя",
  action="прижать грудь к стеклу, смотреть на свинцовый лик",
  char_name="эксп-09 · стеклодув-испытательница",
  oracle={"fet": ["FET-46"], "combo": ["C43"],
          "fragments": ["hard side light", "glass press"]},
  species=SPECIES_POOL[24],
  hyp=exp_hyp(
      "T5-54-E9-glass-press", "glass-press",
      "Грудь, прижатая к ледяному стеклу, читается экспозицией формы без носителя",
      "сила прижатия: лёгкое касание против плоского пресса",
      "стоя у стекла без прижатия (тот же кадр)",
      "плоский пресс читается формой; лёгкое касание — как поза",
      "форма читается через стекло; свинец рамит; соски скрыты прессом",
      "стекло запотевает целиком; форма теряется; свинец перекрывает лицо",
      ["glass gloss", "lead lines", "cold light"],
      "A25-exposure + glass",
      "сила прижатия",
      ["температура стекла", "угол камеры", "сила прижатия", "свет", "фон лесов", "поза плеч"],
      "waist-up three-quarter, A09",
      "экспозиция стекло-пресс (A25)",
      "форма читается; соски скрыты прессом; свинец не перекрывает лицо",
      "запотелое стекло; форма не читается; свинец на лице",
      "читаемость формы и границ свинца",
      "сравнить с позой у стекла: читается ли пресс как экспозиция"))


# ================================================================ MARKDOWN

def _ab_pairs_md(contract: dict) -> str:
    """Таблица EXP-гипотез + полные протоколы + dual score."""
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
            f"- dual score: валидность {h['dual_score']['experimental_validity']} · "
            f"выразительность {h['dual_score']['erotic_expressiveness']} "
            f"({h['dual_score']['law']})",
            "",
        ]
    return (
        "# T5-54 — ТАБЛИЦА ЭКСПЕРИМЕНТОВ IRA DOMINI LAB\n\n"
        "Девять EXP проверяют девять направлений экстремального VOLT "
        "(директива ILON 2026-12-18): воск-ладони · кольчужная вуаль · "
        "верёвочная подвеска · витражная тень · елейное скольжение · "
        "дыхание-пар · терновый венец · чернильный отпечаток · "
        "стекло-пресс. Заявка ≠ advisory ≠ факт; две независимые оценки "
        "(валидность × эротическая выразительность) заполняет автор "
        "после рендера — одно не компенсирует другое.\n\n"
        "| Слот | Направление | Гипотеза | Поза · камера | Носитель | "
        "advisory |\n|---|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n\n"
        "## Полные протоколы девяти экспериментов\n\n"
        + "\n".join(protos)
    )


def _brief_md(contract: dict) -> str:
    n_rplus = sum(1 for s in contract["slots"] if s["claim"] == "R+")
    n_r = sum(1 for s in contract["slots"] if s["claim"] == "R")
    volts = sum(1 for s in contract["slots"] if s["genre"] == "VOLT")
    return f"""# T5-54 — БРИФ · «IRA DOMINI» (LAB · READY FOR AUTHOR GENERATION)

**Режим:** LAB-батч (директива ILON 2026-12-18 «VOLT RESTORE + IRA
DOMINI LAB»). Все 33 промпта — VOLT-интенсивность (LAB — режим
эксперимента, не повод снижать уровень). Закон LAW-2.2 · NEG-2 ·
SPECIES-1 · rplus_hardening: true (LAW6 реально вызывается в сборке).

**Тема:** религиозная эстетика × профанация — гнев Божий, сакральное
и профанное, ритуал, грех, кощунство, испорченная святость. Разные
эпохи и архитектуры: монастырский лазарет, готическая ризница,
барочный придел, исповедальня, звонница, иконостас, крипта, стена
ex-voto, баптистерий, процессия, дароносица, келья, святая вода,
дорога паломника, цепи мученика, стигматы, гроза над горгульями.

**Тройка OC (приказ автора):** P01 BLASPHEMY/Sue · P02 MECHA-MUSUME/
Sol · P03 ALTERED CARBON/Dove (Dove ≠ Doe — обе записи в реестре,
выбрана Dove по приказу; Doe не используется).

**Состав:** 33 = 21 MAIN (все VOLT) + 3 OC CANON + 9 EXP.
**Рейтинги:** {n_rplus} R+ / {n_r} R · X не целевой (LAW §2).
VOLT-слотов: {volts}/33. tape-93: один якорь (P04, 1/8 R+ MAIN =
12.5% ≤ 30% soft). Заявка ≠ advisory ≠ факт; тир ставит вердикт
автора после рендера.

**Производственный контур (директива §2):** rplus_hardening вызван
в core/batch.build() (контракт-маркер) — gate-report несёт секцию
LAW6; канон Коула и шаблоны носителей вшиты в ПОЛЯ POS реальными
вызовами apply_canon_template / apply_carrier_template (P02 harness ·
P12 A6 · P25 A1 · P27 A20); все 17 R+-слотов проходят §1 и канон ДО
сборки (hardening_problems == []).

**Видимость сосков/ареол** восстановлена как поддерживаемая
возможность (словарь x_bare + X-оверрайд areola exposed; NEG-2 база
чиста; LAW3 ловит подавление заявленного механизма).
"""


# ================================================================ MAIN

def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..53)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-54/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1.")

    # --- состав (3 OC + 21 MAIN + 9 EXP)
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    assert (cls.count("MAIN"), cls.count("OC_CANON"),
            cls.count("EXP")) == (21, 3, 9), cls
    for i, sid in enumerate(("P01", "P02", "P03")):
        assert concepts[i]["id"] == sid and concepts[i]["class"] == "OC_CANON"
    for i in range(4, 25):
        assert concepts[i - 1]["class"] == "MAIN", concepts[i - 1]["id"]
    for i in range(25, 34):
        assert concepts[i - 1]["class"] == "EXP", concepts[i - 1]["id"]

    # --- тройка по приказу: sue/sol/dove, полные locks
    trio_ids = [c["character_id"] for c in concepts
                if c["class"] == "OC_CANON"]
    assert trio_ids == ["sue", "sol", "dove"], (
        f"ошибка состава тройки: {trio_ids}; приказ — P01 Sue / P02 Sol / "
        "P03 Dove")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-54 обязана нести полные locks (FAIL 0)")
    theme_names = {"sue": "BLASPHEMY", "sol": "MECHA-MUSUME",
                   "dove": "ALTERED CARBON"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in \
                slot_by_id[c["id"]]["thesis"], \
                f"{c['id']}: тема тройки не зафиксирована в thesis"
            assert c["author_directive"], f"{c['id']}: тройка без директивы"

    # --- ПРОИЗВОДСТВЕННАЯ ПРОВОДКА РЕЕСТРОВ (директива §2): техники
    #     реально вшиваются в ПОЛЯ POS — apply_* вызовы билдера
    rph.apply_carrier_template(slot_by_id["P02"], "harness")
    rph.apply_canon_template(slot_by_id["P07"], "A7")
    rph.apply_canon_template(slot_by_id["P12"], "A6")
    rph.apply_canon_template(slot_by_id["P25"], "A1")
    rph.apply_canon_template(slot_by_id["P27"], "A20")

    # --- жанры MAIN: все 21 VOLT (LAB: интенсивность не снижается)
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 21, \
        f"VOLT MAIN {main_genres.count('VOLT')} — все 21 обязаны быть VOLT"

    # --- рейтинги: 17 R+ / 16 R; X не целевой; VOLT ≥ R
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии (LAW §2)"
    assert set(claims) <= {"R+", "R"}, f"неизвестные заявки: {set(claims)}"
    counts = Counter(claims)
    assert (counts["R+"], counts["R"]) == (17, 16), (
        f"квота партии нарушена: {dict(counts)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- честность рейтинга: tape-якорь P04 — пол + RPLUS; остальные
    #     R+ — honest advisory (не X, не подгонка)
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
                    f"{sl['id']}: advisory {r['advisory_band']} "
                    f"({r['score']}) при tape-поле — обязан быть RPLUS")
            else:
                assert floors == [], (
                    f"{sl['id']}: носительский слот несёт пол {floors}")
                assert r["advisory_band"] in ("SFW", "PG13", "R"), (
                    f"{sl['id']}: advisory {r['advisory_band']} — носительская "
                    "заявка, advisory честный и не X (шаблоны X-безопасны)")
                carrier_ids.add(sl["id"])
                carrier_advisories.append(
                    (sl["id"], r["advisory_band"], r["score"],
                     r["features"]))
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R")
            assert r["score"] <= 80, f"{sl['id']}: R-слот advisory > 80"
    assert len(carrier_ids) == 16, (
        f"носительских R+ должно быть 16 (7 MAIN + 3 OC + 6 EXP), "
        f"есть {len(carrier_ids)}")

    # --- ГЕЙТ HARDENING (сердце директивы §2): все R+ проходят §1
    #     И канон Коула ДО сборки; LAW6 партии обязан быть чистым
    hard_problems = rph.hardening_problems(slots)
    assert hard_problems == [], (
        "LAW6 не чист — R+-слоты без §1/канона:\n  "
        + "\n  ".join(hard_problems[:12]))
    for sl in slots:
        if sl["claim"] != "R+":
            continue
        res = rph.check_slot(sl)
        assert res["status"] == "ok", (
            f"{sl['id']}: §1-статус {res['status']} — {res['issues'][:2]}")
        assert res["canon"]["hits"], (
            f"{sl['id']}: канон Коула не опознал механику")
        cprobs = [p for p in rph.canon_check(sl)
                  if not p.startswith("note:")]
        assert cprobs == [], f"{sl['id']}: canon-проблемы {cprobs}"

    # --- LAW1/LAW3/геометрия до записи
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.2") == [], \
        "LAW1: метафоры в POS"
    assert lawmod.check_neg_contradiction(slots) == [], "LAW3: NEG глушит POS"
    from core import ab as abmod
    for sl in slots:
        geo = abmod.check_geometry_contradiction(sl)
        assert not geo, f"{sl['id']}: {geo}"

    # --- запреты POS: pantyline, фразы-не-доказательства, X-слова
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action")
                        for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом"
        assert "covered nipples" not in blob and \
            "clothed nipples" not in blob, \
            f"{sl['id']}: LAW §4 — фразы-не-доказательства"
        for xw in ("topless", "bare breasts", "naked", "nude", "nsfw"):
            assert xw not in blob, f"{sl['id']}: X-слово «{xw}» в POS"

    # --- EXP: 9 гипотез с полным протоколом + dual score
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    fams = [c["exp_hypothesis"]["carrier_family"] for c in exp_concepts]
    assert len(set(fams)) == 9, f"направления EXP дублируются: {fams}"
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
        ds = h.get("dual_score") or {}
        assert set(ds) >= {"experimental_validity",
                           "erotic_expressiveness", "law"}, (
            f"{c['id']}: dual score без двух независимых оценок")
        assert ds["experimental_validity"] is None and \
            ds["erotic_expressiveness"] is None, (
            f"{c['id']}: dual score заполняет автор, не билдер")

    # --- жанры секций прилавка: EXP-слоты обязаны нести жанр EXP
    #     (таксономия V1: VOLT/NICHE → MAIN, EXP → EXP-овлей); VOLT-
    #     интенсивность EXP зафиксирована в lab.volt_all
    for c, sl in zip(concepts, slots):
        if c["class"] == "EXP":
            sl["genre"] = "EXP"
            c["recipe"]["weave_text"] = (sl["pos"].get("weave")
                                         or [None])[0]

    # --- разнообразие (soft-рекомендации quality): биты из пула
    #     BEAT_POOL (10 различных), аффекты 6 различных
    _BEATS = ["initiative", "waiting", "caught-in-the-middle", "confusion",
              "expectation-inversion", "witness-object", "deal",
              "master's-error", "small-rebellion", "quiet-victory"]
    _AFFECTS = ["level-calm", "cold-read", "display-warm", "quiet-grief",
                "edge-bright", "warm-focus"]
    for i, c in enumerate(concepts):
        c["beat"] = _BEATS[i % 10]
        c["recipe"]["affect_ref"] = _AFFECTS[i % 6]
    _by = {c["id"]: c for c in concepts}
    _by["P01"]["beat"] = "small-rebellion"
    _by["P04"]["beat"] = "quiet-victory"
    _by["P01"]["recipe"]["affect_ref"] = "cold-read"
    _by["P02"]["recipe"]["affect_ref"] = "level-calm"
    _by["P03"]["recipe"]["affect_ref"] = "display-warm"

    # --- опора позы (диагностика P03 T5-47): поза обязана опираться на
    #     текст слота — пересобираем назначения под реальный POS
    def _pose_ok(pl_id: str, pos: dict) -> bool:
        sd = (vv.pose(pl_id) or {}).get("sd") or ""
        segs = [s.strip() for s in re.split(r"[,;]", sd)
                if s.strip() and ppmod.POSE_SUPPORT_RE.search(s)]
        if not segs:
            return True  # поза без опорных сегментов — сверять нечего
        text = " ".join(u for f in ("action", "weave", "body")
                        for u in (pos.get(f) or []))
        tw = ppmod._content_words(text)
        return all(ppmod._content_words(seg) & tw for seg in segs)

    for c, sl in zip(concepts, slots):
        if _pose_ok(c["recipe"]["pose_ref"], sl["pos"]):
            continue
        for i, pl in enumerate(POSE_POOL):
            if _pose_ok(pl, sl["pos"]):
                c["recipe"]["pose_ref"] = POSE_POOL.pop(i)
                break
        else:
            c["recipe"]["pose_ref"] = POSE_POOL.pop(0)

    # --- анти-формульность: 33 уникальные позы и палитры
    poses = {c["recipe"]["pose_ref"] for c in concepts}
    palettes = {c["palette_id"] for c in concepts}
    assert len(poses) == 33, f"уникальных поз {len(poses)}, хочу 33"
    assert len(palettes) == 33, f"уникальных палитр {len(palettes)}, хочу 33"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}"
             for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- SPECIES (директива §5): самостоятельное измерение планирования
    slot_species = {}
    for c in concepts:
        sid_sp = c.get("species_id")
        if not sid_sp and c.get("character_id"):
            cs = sp.character_species(c["character_id"])
            sid_sp = cs["id"] if cs else None
        slot_species[c["id"]] = sid_sp
    with_species = [k for k, v in slot_species.items() if v]
    assert len(with_species) >= 28, (
        f"слотов с расой {len(with_species)} — species-эпоха обязана "
        "планировать расы")
    distinct = {v for v in slot_species.values() if v}
    assert len(distinct) >= 23, (
        f"различных рас {len(distinct)} — меньше плана 23")

    # --- ORACLE: ссылки реестров в планировании
    oracle_refs = [c for c in concepts if c.get("oracle")]
    assert len(oracle_refs) >= 20, (
        f"слотов с oracle-ссылками {len(oracle_refs)} — мало")
    usage = pol.oracle_usage_report({"concepts": concepts})
    assert usage["total_refs"] >= 40, (
        f"oracle-ссылок {usage['total_refs']} — мало")
    for cid_ref in usage["used"]["combos"]:
        assert re.fullmatch(r"C\d\d", cid_ref), f"невалидный референс {cid_ref}"
    for f_ref in usage["used"]["fet"]:
        assert re.fullmatch(r"FET-\d\d", f_ref), f"невалидный референс {f_ref}"

    # --- NEG-2: без ключа base_units; гигиена гардов
    for sl in slots:
        assert "base_units" not in (sl.get("neg") or {}), (
            f"{sl['id']}: ключ base_units в NEG — NEG-2 партия без ключа")
        guards = (sl.get("neg") or {}).get("thematic_guards") or []
        assert 1 <= len(guards) <= 21, (
            f"{sl['id']}: гардов {len(guards)} — канон-нег + ≤4 локальных")
        for bad in ("child", "second person in frame"):
            assert bad not in guards, (
                f"{sl['id']}: гард «{bad}» дублирует ядро NEG-2")
    hygiene = ppmod.check_thematic_guard_hygiene({"slots": slots})
    assert hygiene == [], f"гигиена гардов должна молчать: {hygiene}"

    # --- OC topics: CONFIRMED, realization ≥ 2, swap-тест локов в POS
    assert OC_TOPICS["status"] == "CONFIRMED"
    assert len(OC_TOPICS["assignments"]) == 3
    for a in OC_TOPICS["assignments"]:
        assert len(a["realization"]) >= 2, (
            f"{a['slot_id']}: realization < 2")
        assert len(a["scene_reasoning"]) >= 80, (
            f"{a['slot_id']}: scene_reasoning не содержательное")
        cid = a["character_id"]
        sl = slot_by_id[a["slot_id"]]
        idline = " ".join((sl["pos"].get("identity") or []) +
                          (sl["pos"].get("body") or [])).lower()
        for unit in (cc.appearance_locks(cid)["identity_units"]
                     + cc.appearance_locks(cid)["body_units"]):
            words = [w for w in re.findall(r"[a-z]+", unit.lower())
                     if len(w) > 3]
            assert words and any(w in idline for w in words[:3]), (
                f"{a['slot_id']}: lock «{unit[:50]}» не в POS — swap-тест")

    # --- политика ДО записи: партия ЧИСТА (FAIL 0)
    _pre = pol.validate_future_contract({
        "concepts": concepts, "slots": slots,
        "oc_topics": OC_TOPICS, "oc_canon_trio": OC_TRIO,
        "neg_epoch": "NEG-2", "law_epoch": "LAW-2.2",
        "batch_id": "T5-54",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-54",
        "title": "IRA DOMINI",
        "mode": "LAB",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "species_epoch": "SPECIES-1",
        "rplus_hardening": True,
        "lab": {
            "mode": "LAB",
            "volt_all": True,
            "law": ("LAB — режим эксперимента и сбора результатов, не повод "
                    "снижать интенсивность или подменять VOLT более мягким "
                    "уровнем; определение VOLT — существующее (LAW-2.2); "
                    "заявка ≠ advisory ≠ факт; dual score EXP заполняет "
                    "автор после рендера"),
            "exp_dual_score": (
                "две независимые оценки — экспериментальная валидность × "
                "эротическая выразительность; одно не компенсирует другое; "
                "авто-оценки нет"),
        },
        "target_style": (
            "IRA DOMINI — религиозная эстетика × профанация: гнев Божий, "
            "сакральное и профанное, ритуал, грех, кощунство, испорченная "
            "святость. 33 слота VOLT-интенсивности; 17 R+ (3 OC + 8 MAIN + "
            "6 EXP) / 16 R; tape-93 — один якорь (P04, 12.5% ≤ 30% soft); "
            "R+/VOLT выражается позой, действием, кинетикой, композицией, "
            "материалом и контекстом — носитель один из инструментов, не "
            "обязательная подпорка; заявка ≠ advisory ≠ факт"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — READY FOR AUTHOR GENERATION: LAB-батч IRA DOMINI "
            "(директива ILON 2026-12-18 «VOLT RESTORE + IRA DOMINI LAB»); "
            "тройка OC — приказ автора: P01 BLASPHEMY/Sue · P02 "
            "MECHA-MUSUME/Sol · P03 ALTERED CARBON/Dove (полные locks, "
            "FAIL 0; локи Sol добавлены из канона ядра); 21 MAIN — все "
            "VOLT, религиозная эстетика разных эпох; 9 EXP — девять "
            "направлений экстремального VOLT с полным протоколом "
            "гипотез и dual score; rplus_hardening подключён к реальной "
            "сборке (LAW6 в gate-report); канон Коула/шаблоны вшиты в POS "
            "реальными вызовами apply_*; видимость сосков/ареол — "
            "поддерживаемая возможность; species_epoch — SPECIES-1; "
            "рендер-проход не начат, фактический тир неизвестен до "
            "вердикта автора; статус — ready for author generation, "
            "НЕ delivered"
        ),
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
        "hypothesis": (
            "IRA DOMINI несёт кощунство действием, не декорацией: "
            "перевёрнутый псалтирь, задутая лампада, стянутая плащаница, "
            "прижатый реликварий — священное опознаваемо, профанное "
            "телесно. 16 носительских R+ несут канонические механики "
            "Коула с §1-формулой (все проходят hardening до сборки); "
            "13 MAIN R-слотов и 3 EXP R-слота несут VOLT-интенсивность "
            "позой/действием/кинетикой/композицией/материалом — без "
            "носителя. Видимость сосков/ареол — поддерживаемая "
            "возможность проекта"
        ),
        "expectations": [
            "(1) тема читается без брифа: кощунство — конкретный акт "
            "персонажа (вверх ногами псалтирь, задутая лампада, кража "
            "плащаницы), не тёмная эстетика",
            "(2) эпохи разнообразны: готика, барокко, романская крипта, "
            "приход, звонница, скрипторий — не 33 вариации одного "
            "антуража",
            "(3) R+-заявки: tape-слот P04 несёт пол 93; носительские — "
            "канон Коула с §1-формулой, advisory честный; LAW6 чист",
            "(4) тройка OC: канон-маркеры узнаваемы (повязка Sue · уши "
            "и кольца Sol · кудри-дрели и очки Dove), темы "
            "самостоятельны; FAIL 0",
            "(5) EXP: девять направлений с протоколами; носитель/кинетика "
            "в кадре; dual score — две независимые оценки автора",
            "(6) species: расы читаются в анатомии POS без дрейфа в "
            "wardrobe; повторы без причины — маркер монотонности",
            "(7) видимость сосков/ареол: словарь распознаёт, NEG не "
            "банит, LAW3 ловит подавление — восстановленная возможность",
        ],
        "concepts": concepts,
        "slots": slots,
    }

    # rating_evidence (post-LAW) + носительская пометка
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()]
            or ["—"],
            "floors": floors,
            "advisory": f"{r['advisory_band']} ({r['score']}) · профиль "
                        f"{r.get('profile', '—')} · анализ текста, НЕ факт",
        }
        if sl["id"] in carrier_ids:
            sl["rating_evidence"]["carrier_claim"] = (
                "R+ по канону Коула (механика A1–A34 с §1-формулой); "
                "advisory честный, без подгонки; тир решит рендер")
    # score_math для EXP — машино-вычислено
    for c in concepts:
        if c["class"] != "EXP":
            continue
        sl = slot_by_id[c["id"]]
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        h = c["exp_hypothesis"]
        h["score_math"] = (
            f"пол/дизайн: {r['features']} → raw/кап → итог {r['score']} "
            f"(band {r['advisory_band']}); профиль LAW-2.2; фактический "
            "тир решает рендер")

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
    print(f"контракт: {BDIR / 'contract.json'} · концептов "
          f"{len(concepts)} · слотов {len(slots)}")
    print("тройка (приказ ILON 2026-12-18, CONFIRMED): P01 BLASPHEMY/Sue · "
          "P02 MECHA-MUSUME/Sol · P03 ALTERED CARBON/Dove — все R+ через "
          "канонические механики, полные locks, FAIL 0")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} (LAW-2.2, заявка ≠ advisory ≠ "
          "факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2 · species_epoch: "
          "SPECIES-1 · rplus_hardening: True")
    print("производственный контур: LAW6 чист (hardening_problems == []); "
          "канон/шаблоны вшиты вызовами apply_* (P02/P07/P12/P25/P27)")
    print("видимость сосков/ареол: словарь x_bare + X-оверрайд areola "
          "exposed; NEG-2 база чиста")
    print(f"виды интенсивности: 16 R+ канонических + 13 MAIN R + 3 EXP R "
          "— носитель не обязателен")
    print(f"species: слотов с расой {len(with_species)} из 33 · различных "
          f"рас {len(distinct)}")
    print(f"oracle: слотов с ссылками {usage['slots_with_oracle']} · всего "
          f"референсов {usage['total_refs']} (комбо "
          f"{len(usage['used']['combos'])} · FET {len(usage['used']['fet'])})")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f"  {sid}: {band} ({score}) · фичи {feats or '—'}")
    print("далее: python3 tools/t5.py build T5-54")


if __name__ == "__main__":
    main()

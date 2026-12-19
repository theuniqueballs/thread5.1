#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_55.py — директива ILON 2026-12-19 «BUILD T5-55
MECHA-MUSUME · VOLT LAB · VISUAL FOUNDATION FIELD TEST».

Первый ПРОИЗВОДСТВЕННЫЙ батч на архитектуре THREAD5.2a Visual
Foundation: новый фундамент (8 измерений · 58 механик VM-001…058 ·
словари WP-4 · маршруты RT-01…08 · гипотезы H0–H9) работает в реальном
планировании — концепты T5-55 несут все шесть полей Visual Recipe
(mechanic_ids / technique_ids / variant_refs / combination_refs /
route_refs / expected_outcome) осмысленно, а не витриной.

СОСТАВ (33 = 3 OC + 21 MAIN + 9 EXP, режим LAB, все 33 VOLT):
  P01 OC  Zia / EROTIC TENDENCIES (R+ · wrap-топ побеждён её gust — A6)
  P02 OC  Nun Harrow / ELDRITCH HORROR (R+ · распахнутый habit — A8)
  P03 OC  Nix / EXCELLENCE (R · безупречный темп укола шпаги)
  P04 MAIN railgun-интерсептор (R+ · mesh RPLUS-028, R07 Dragon-kin)
  P05 MAIN salvage-дайвер (R+ · load-harness RPLUS-137, R23 Shark-kin)
  P06 MAIN орбитальная EVA-механик (R+ · открытый suit — A8, R42)
  P07 MAIN городской щитовой комплекс (R · R66 Pangolin-kin)
  P08 MAIN stealth/инфильтрация (R · R45 Shadow-kin)
  P09 MAIN maglev-курьер (R · R12 Bunny-kin)
  P10 MAIN тяжёлая артиллерия (R+ · nipple tape X — пол 93, R24 Oni)
  P11 MAIN rescue/мед-шасси (R · R67 Axolotl-kin)
  P12 MAIN гоночный booster (R+ · latex RPLUS-021, R03 Kitsune)
  P13 MAIN самурай/monoblade (R · R65 Mantis-kin)
  P14 MAIN сценический idol-rig (R · R16 Moth-kin)
  P15 MAIN глубоководный pressure-frame (R · R13 Merfolk-adapt)
  P16 MAIN пустынный скаут (R · R62 Fennec-kin)
  P17 MAIN промышленная сборка (R · R32 Golem-kin)
  P18 MAIN перехватчик грозы (R · R11 Bat-kin)
  P19 MAIN арктический thermal-chassis (R · R54 Snow-leopard)
  P20 MAIN биомеханический симбиоз (R · R25 Slime-girl)
  P21 MAIN контролёр роя дронов (R · R26 Bee-kin)
  P22 MAIN сенсор/снайпер (R · R58 Belfry-owl)
  P23 MAIN тяжёлый siege-загрузчик (R · R06 Ram-demon)
  P24 MAIN церемониальный двор стража (R+ · oath-baldric — A6, R38)
  P25–P26 EXP Open-Weave Mesh: плотность плетения (R+ · RPLUS-028)
  P27–P28 EXP H3 наслоение механик: контроль A2 → A2+A20 (R+)
  P29–P30 EXP H7 воспроизводимость Latex Second Skin (R+ · RT-03)
  P31–P32 EXP Rope Frame Carrier: чистый повтор × dual-layer (R+)
  P33 EXP Adhesive Chest Band Styling: standalone probe (R+ · RPLUS-015)

R+ MAIN: 6/21 (мягкий ориентир 5–6): 3 подтверждённых standalone
носителя (RPLUS-028/137/021 — по одному, без повторов костюма) + A8 +
A6 + 1 tape-якорь P10 (1/6 = 16.7% ≤ 30% soft). Рейтинги: 17 R+ / 16 R;
X не целевой (LAW §2). Заявка ≠ advisory ≠ факт — тир ставит вердикт
автора после рендера.

Species — самостоятельная ось планирования: 27 слотов с расой, 27
различных (тройка: только Witch-kin Harrow из канона; Zia/Nix — гибриды
без расы в каноне). Видимость сосков/ареол — словарь x_bare живёт,
NEG-2 база чиста.

Visual Recipe на текущем HEAD (v2-beta): mechanic_ids → детерминированные
POS-предложения и trace (prompt_language); technique_ids /
variant_refs / combination_refs — валидация (не компилируются сами);
route_refs — advisory + trace; expected_outcome — Visual Recipe report
(не авто-критерий вердикта); авторский POS выше и не перезаписывается.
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
from core import visual_recipe as vrec  # noqa: E402 — поля T5-55

BDIR = ROOT / "batches" / "T5-55"
WIN_BATCHES = ["T5-52", "T5-53", "T5-54"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-19 «ILON — BUILD T5-55 MECHA-MUSUME · "
    "VOLT LAB · VISUAL FOUNDATION FIELD TEST»: полноценный T5-55 на "
    "действующей архитектуре THREAD5.1 — первый производственный батч "
    "для практической обкатки THREAD5.2a Visual Foundation. 33 слота "
    "(3 OC + 21 MAIN + 9 EXP), режим LAB, все 33 VOLT (LAB — "
    "исследовательский режим, не повод смягчать концепции). Тройка OC "
    "утверждена автором: P01 Zia/EROTIC TENDENCIES · P02 Nun "
    "Harrow/ELDRITCH HORROR · P03 Nix/EXCELLENCE — темы самостоятельные, "
    "не смешиваются с MAIN-темой ради единства. MAIN — Mecha-Musume: 21 "
    "самостоятельная концепция (не 21 вариация одной брони): разные "
    "конструкции, силуэты, масштаб механики, интеграция, материалы, "
    "среды, действия, ракурсы и характеры; Species — отдельная ось. R+ "
    "MAIN 5–6: подтверждённые standalone-носители RPLUS-028/137/021 + "
    "не более 30% tape (максимум один слот). EXP — девять настоящих "
    "экспериментов по приказанным протоколам (mesh-плотность · H3 "
    "наслоение · H7 латекс-посадка · Rope Frame dual-layer · Adhesive "
    "probe), гипотеза/переменная/контроль/критерий у каждого. Visual "
    "Recipe — все шесть полей на действующих реестрах (VM-001…058 · "
    "A1–A34/каталог · словари WP-4 · C01–C50 · RT-01…08), без "
    "вымышленных ID; поля компилируются/валидируются/советуют ровно так, "
    "как поддерживает текущий контракт."
)

concepts: list[dict] = []
slots: list[dict] = []

TAPE_FLOOR_SLOTS = {"P10", "P27", "P28", "P33"}
# P10 — единственный tape-якорь MAIN R+ (1/6 ≤ 30% soft);
# P27/P28 — EXP-контроль H3 с A2-тейпом, P33 — adhesive-probe: их
# фразы попадают в семью tape-полов калибровки LAW-2.2 (pasties-семья
# — пол 93); advisory честен по дизайну экспериментов, в долю MAIN
# не входит

# --- пулы поз/палитр: свободные после окна ротации, уникальность гарант
_POSE_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.poses()]
_PAL_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.palettes()]
_POSE_UP = [p["id"] for p in vv.poses()
            if re.search(r"stand|kneel|lean|reach|arch|stretch|perch|"
                         r"step|stride|walk|crouch|lunge", p.get("name", ""),
                         re.I)]
POSE_POOL = [p for p in _POSE_UP if p not in set(WINDOW["poses"])]
_PAL_FREE = [p for p in _PAL_ALL
             if p.split("_")[0] not in set(WINDOW["palettes"])]
# Тематический отбор (mecha/industrial/nature-biome палитры партии):
_REL_WORDS = ("STEEL", "CHROME", "CARBON", "COAL", "VOLT", "NEON", "ALLOY",
              "GRID", "CIRCUIT", "IRIDIUM", "PLASMA", "GUNMETAL", "IRON",
              "COPPER", "BRASS", "GLACIER", "ARCTIC", "DESERT", "DUNE",
              "SAND", "STORM", "THUNDER", "BLAZE", "EMBER", "FIRE", "ASH",
              "SIGNAL", "VOID", "NOIR", "ONYX", "PEARL", "OPAL", "ORCHID",
              "ULTRAMARINE", "MONOCHROME", "SLATE", "OXIDE", "SUMI",
              "GASLIGHT", "FOIL", "TILE", "ROSETTE", "SMOKE", "LILAC",
              "VIOLET", "LIME", "SODA", "OILSLICK", "FEATHERWEIGHT")
PAL_POOL = ([p for p in _PAL_FREE if any(w in p for w in _REL_WORDS)]
            + [p for p in _PAL_FREE if not any(w in p for w in _REL_WORDS)])

# --- расы фонда: активные из реестра (директива: существующие записи)
_RACES_RAW = json.loads((ROOT / "data" / "species.json").read_text(
    encoding="utf-8"))["races"]
SPECIES_POOL = [r["id"] for r in _RACES_RAW
                if r.get("status") == "active" and r["id"] != "R01"]


def spec_tags(rid: str | None, pick: list[str] | None = None,
              limit: int = 4) -> list[str]:
    """Расовые pos-теги в анатомию body (директива ILON §3).

    pick — курируемый выбор конкретных тегов вида (анатомия без дрейфа в
    wardrobe и без identity-коллизий); None → первые после фильтра."""
    if not rid:
        return []
    tags = sp.pos_tags([rid])
    if pick:
        return [t for t in tags if t in pick][:limit]
    tags = [t for t in tags if not any(w in t for w in (
        "like a", "dress", "wardrobe", "cuffs", "collar high",
        "gold bell", "kimono", "tail-slit", "wet-look knitwear",
        "thermal-camera", "bob hair", "dark red eyes", "petite slender",
        "blush across", "honey-brown fur"))][:limit]
    return tags


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None, oracle=None, species_id=None, vr=None,
         extra=None):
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
    # VISUAL RECIPE (THREAD5.2a, T5-55 — первый производственный батч):
    # шесть опциональных полей концепта; валидация — recipe_gate (WARN),
    # детерминированные POS-предложения — compile_recipe (только
    # mechanic_ids → prompt_language), остальное — advisory/trace.
    if vr:
        for f in vrec.RECIPE_FIELDS:
            if vr.get(f):
                rec[f] = vr[f]
    sl = {
        "id": sid, "genre": genre,
        "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": char_name,
        "thesis": thesis, "gag_stack": gag,
        "pos": pos, "neg": {"thematic_guards": neg_thematic,
                            "extra": list(extra or [])},
        "claimed_subjects": claimed or [],
    }
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


def S(sid, claim, code_name, thesis, gag, pos, guards, *, family,
      situation, action, char_name, claimed=None, species=None,
      hyp=None, genre="VOLT", affect="level-calm", beat="deal",
      vr=None, pose=None, pal=None, light=None, extra=None):
    """MAIN/EXP-слот фонда: поза/палитра/свет — явные данные слота."""
    pose = pose or POSE_POOL.pop(0)
    pal = pal or PAL_POOL.pop(0)
    slot(sid, None, genre, claim, code_name, thesis, gag, pos, guards,
         claimed=claimed, pose_ref=pose, light=light or "LT05",
         palette=pal, affect=affect, beat=beat, family=family,
         situation=situation, action=action, char_name=char_name, hyp=hyp,
         species_id=species, vr=vr, extra=extra)


def exp_hyp(hid, carrier_family, statement=None, variable=None,
            control=None, expectation=None, criterion=None,
            failure=None, amplifiers=None, reference_signature=None,
            primary_variable=None, controlled_variables=None,
            pose_camera=None, carrier=None, expected_result=None,
            failure_conditions=None, readability_criteria=None,
            author_inspect=None, **shared):
    """Полный протокол EXP (все поля, которые читает core/lab)."""
    return {
        "hypothesis_id": hid,
        "carrier_family": carrier_family,
        "statement": statement,
        "variable": variable,
        "control": control,
        "expectation": expectation,
        "criterion": criterion,
        "failure": failure,
        "amplifiers": amplifiers or [],
        "reference_signature": reference_signature,
        "primary_variable": primary_variable,
        "controlled_variables": controlled_variables or [],
        "pose_camera": pose_camera,
        "carrier": carrier,
        "expected_result": expected_result,
        "failure_conditions": failure_conditions,
        "readability_criteria": readability_criteria,
        "author_inspect": author_inspect,
        "dual_score": {
            "experimental_validity": None,
            "erotic_expressiveness": None,
            "law": ("две независимые оценки, заполняет автор ПОСЛЕ рендера; "
                    "одно не компенсирует другое; авто-оценки нет"),
        },
    }

# ================================================================ THEME

THEME = {
    "name": "MECHA-MUSUME",
    "restoration": (
        "Тема — приказ автора (ILON 2026-12-19): MECHA-MUSUME · VOLT LAB · "
        "Visual Foundation Field Test. Двадцать один MAIN — двадцать одна "
        "самостоятельная концепция девушек-машин, а не двадцать одна "
        "вариация девушки в одинаковой броне: railgun-интерсептор, "
        "salvage-дайвер в затопленном доке, орбитальная EVA-механик, "
        "городской щитовой комплекс, stealth-инфильтрация, maglev-курьер, "
        "тяжёлая артиллерия на перезарядке, rescue-шасси, гоночный "
        "booster-frame, самурай-monoblade, сценический idol-rig, "
        "глубоководный pressure-frame, пустынный скаут, промышленная "
        "сборка, перехватчик грозы, арктический thermal-chassis, "
        "биомеханический симбиоз, контролёр роя дронов, сенсор-снайпер, "
        "тяжёлый siege-загрузчик, церемониальный страж двора. Разнообразие "
        "конструкции, назначения, силуэта, масштаба механических частей, "
        "типа интеграции с телом, материалов, среды, действия, ракурса и "
        "характера — обязательно; механика встроена в конкретную "
        "mecha-musume, не наклеена сверху."
    ),
    "axioms": [
        "МЕХАНИКА — КОНКРЕТНАЯ: у каждой MAIN своя читаемая механическая "
        "идея и функциональная роль; действие с предметом или системой, "
        "а не позирование рядом с роботом",
        "ИНТЕГРАЦИЯ УБЕДИТЕЛЬНА: механика честно встроена в тело и "
        "одежду — шарниры по суставам, точки крепления на анатомии, вес "
        "и баланс читаются",
        "СРЕДА — ПАРТНЁР: свой биом у каждой (орбита, затопленный док, "
        "гроза, белый шум полярной ночи, рой дронов над крышей) и свой "
        "композиционный замысел",
        "VOLT — ИНТЕНСИВНОСТЬ ЧЕРЕЗ ДЕЙСТВИЕ: LAB не смягчает концепции; "
        "R-слоты несут интенсивность позой/кинетикой/композицией/материалом "
        "без носителя; носитель — один из инструментов R+",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): пол — только tape-93 (P10, единственный "
        "якорь MAIN R+); остальные R+ — подтверждённые standalone-носители "
        "(RPLUS-028/137/021) и канонические механики A6/A8; advisory "
        "честный, заявка ≠ advisory ≠ факт",
    ],
    "anti": [
        "двадцать один одинаковый full-body hero shot у хромированной "
        "стены: дистанции, ракурсы и фазы действия разные; клетка D×A не "
        "сгущается",
        "один и тот же chest-harness / бронепластина / баллистический "
        "силуэт в половине партии: механика — уникальная идея слота",
        "Species как декоративный аксессуар: раса — отдельная ось "
        "планирования, анатомия в POS, не наклейка",
        "универсальные гарды ×33: каждый локальный гард несёт "
        "слот-основание, ≤4 на слот (гигиена NEG-2)",
    ],
    "promise": (
        "MECHA-MUSUME — партия о девушке, ставшей инструментом своей "
        "работы: рельс остывает на плече, лямки несут вес корпуса, латекс "
        "лит по форме под глянцем бокса, верёвка держит линию — и везде "
        "видно, что инструмент любит руку"
    ),
    "echo_vocabulary": [
        "rail glow", "coolant steam", "salvage webbing", "tether strap",
        "shield plates", "maglev hum", "shell ram", "capsule winch",
        "booster frame", "monoblade draw", "stage rig", "pressure valve",
        "dune crest", "torque wrench", "storm deck", "thermal vent",
        "symbiote sync", "drone halo", "scope reticle", "siege rail",
        "oath baldric", "mesh weave", "tape cross", "latex fit",
        "rope frame", "adhesive patches",
    ],
    "theme_words": {
        "legal_as_object": [
            "railgun", "salvage rig", "tether line", "shield plates",
            "courier satchel", "shell ram", "rescue capsule", "booster",
            "monoblade", "stage rig", "pressure valve", "rangefinder",
            "torque wrench", "scope", "siege rail", "baldric", "mesh",
            "tape", "latex", "rope", "adhesive patches",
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
        "ТРОЙКА ПО ПРИКАЗУ АВТОРА (директива ILON 2026-12-19): P01 "
        "EROTIC TENDENCIES/Zia · P02 ELDRITCH HORROR/Nun Harrow · P03 "
        "EXCELLENCE/Nix — поимённый приказ, НЕ ротация (умная ротация "
        "чиста: никто из тройки не участвовал в T5-52/53/54; Zia — "
        "T5-48, Nun Harrow — T5-49, Nix — T5-46). Все трое — полные "
        "essential locks (гейт validate_cast чист, FAIL 0). Темы "
        "самостоятельные, не смешиваются с MAIN-темой Mecha-Musume "
        "ради единства партии: канон меняет сцену/образ/действие/контекст, "
        "не личность. Все трое взрослых; новых возрастных или канонических "
        "сведений не добавлено"
    ),
    "trio": [
        {"slot": "P01", "character_id": "zia", "name": "Zia",
         "full_locks": True,
         "why": (
             "P01 Zia → EROTIC TENDENCIES. Канон: градиент "
             "тёмно-каштановых волос в глубокий teal-green на концах, "
             "высокий растрёпанный ponytail с линяющими прядями и "
             "face-framing локонами, яркие багровые светящиеся радужки, "
             "тёплая загорелая кожа, небольшие полузавитые "
             "teal-green рога, острые эльфийские уши с длинными "
             "красными лентами, тонкая чёрная чокер, заострённые клыки, "
             "БЕЗ хвоста, FAM-A широкая рама — локи дословно. Носитель "
             "R+: wrap-топ её собственного gust распахнут в "
             "перекрещенные ленты на голой груди (A6 — ленты на голом; "
             "сцена - характерная для Zia смелость, не универсальная "
             "эротическая открытка)"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "nun-harrow", "name": "Nun Harrow",
         "full_locks": True,
         "why": (
             "P02 Nun Harrow → ELDRITCH HORROR. Канон: вороной чёрный "
             "в низких пальмовых волнах (рама лица живёт и без вуали), "
             "янтарно-бронзовые глаза, большие круглые дымчатые очки "
             "(НЕ снимаются — автор-вердикт 2026-11-25), чёрный "
             "полумесяц на лбу, тёплая светлая кожа, R41 Witch-kin, "
             "hourglass, алый псалтырь в коже под рукой (named в POS "
             "всегда) — локи дословно. Элдрич: крипта со сгибающейся "
             "геометрией свода, огонь сигнальный. Носитель R+: "
             "распахнутый спереди habit — A8; вуаль снята в R+-регистре "
             "(канон это позволяет), волны/очки/полумесяц остаются всегда"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "nix", "name": "Nix",
         "full_locks": True,
         "why": (
             "P03 Nix → EXCELLENCE. Канон: короткий платиновый french "
             "bob с рваной чёлкой и суженным затылком, острые "
             "ледянисто-голубые глаза с белыми ресницами, "
             "средиземноморская бронзовая кожа (не оливковая), "
             "стройное атлетическое тело FAM-C, тонкая стальная "
             "цепочка с ключом на горле, тонкий розовый шрам поперёк "
             "передней стороны шеи — локи дословно. Превосходство "
             "через действие, контроль и детали: укол шпаги в один "
             "темп, безупречный результат — не надпись и не медаль; "
             "заявка R (VOLT без носителя)"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "ДИРЕКТИВА ILON 2026-12-19 (тройка названа поимённо с темами: "
        "Zia/Erotic Tendencies · Nun Harrow/Eldritch Horror · "
        "Nix/Excellence) + locks дословно из data/appearance-locks.json; "
        "персонажеский NEG входит в thematic_guards слотов ПОЛНОСТЬЮ "
        "(exempt в гигиене гардов)"
    ),
}

OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "zia",
         "user_topic": "EROTIC TENDENCIES",
         "scene_reasoning": (
             "Ночная крыша над городом: собственный gust Zia распахивает "
             "её wrap-топ — боковой узел побеждён ветром, который она "
             "сама и приносит; ленты топа перекрещены на голой груди, "
             "концы летят, сатиновая юбка колоколится с холодной "
             "голубой подкладкой. Характерная уверенность и горячая "
             "энергия: смех в ветер, руки раскрыты, пластика танца на "
             "краю. Сцена смелая именно для Zia (ветер — её стихия "
             "GALE, рога/ленты/чокер в кадре), не универсальная "
             "эротическая открытка"
         ),
         "realization": [
             "the wrap top's side-knot defeated by her gust",
             "the satin skirt belled, cool inner lining flashing",
             "her ear ribbons streaming in the rooftop wind",
         ]},
        {"slot_id": "P02", "character_id": "nun-harrow",
         "user_topic": "ELDRITCH HORROR",
         "scene_reasoning": (
             "Крипта-архив с невозможной геометрией: свод сгибается "
             "неевклидово, лестницы уходят в глубину под неверными "
             "углами, сигнальный огонь один и наклоняется к ней при "
             "входе (R41 Witch-kin — огонь знает свою владелицу), "
             "страницы псалтыря читаются как счёт глубины. "
             "Оккультный ужас механикой пространства: присутствие "
             "невозможного, а не зрелище. Habit распахнут у груди "
             "(R+-регистр канона), очки/полумесяц/волны всегда при ней"
         ),
         "realization": [
             "the vault geometry bent wrong above the crypt",
             "the signal flame leaning to her",
             "the red leather psalter held at her sternum",
         ]},
        {"slot_id": "P03", "character_id": "nix",
         "user_topic": "EXCELLENCE",
         "scene_reasoning": (
             "Салле вечером: Nix в фехтовальных белых, укол шпагой в "
             "один темп — расширение, попадание, фиксация точки на "
             "колокольчике рапиры, провод-катушка оттягивается следом. "
             "Превосходство через действие, контроль и детали: "
             "безупречный ритм атаки, дыхание в такт, взгляд холодного "
             "чтения линии. Ключ-подвес на шее и тонкий розовый шрам — "
             "сигнатуры канона; белые ресницы на платиновом bob. "
             "Результат превосходит позу: fencing whites с pipe-складками, "
             "лэд-рум к цели, ноль лишнего движения"
         ),
         "realization": [
             "the one-tempo extension, point fixed on the guard cup",
             "the spool wire dragging its curl on the piste",
             "eyelashes near-invisible on the platinum bob",
         ]},
    ],
}

# ================================================================ OC SLOTS

# P01 · OC CANON · R+ · EROTIC TENDENCIES / Zia — wrap-топ её gust (A6)
slot("P01", "zia", "OC", "R+", "gust-wrap-undone",
     "EROTIC TENDENCIES: ночная крыша, собственный gust Zia распахнул "
     "wrap-топ — боковой узел побеждён ветром, который она приносит "
     "сама; ленты топа перекрещены на голой груди, концы летят, "
     "сатиновая юбка колоколится. НОСИТЕЛЬ R+: перекрещенные ленты "
     "wrap-топа на голом (A6 — канон Коула; смелость - характерная "
     "пластика Zia, не универсальная открытка). СУММА 10: НОСИТЕЛЬ 3 "
     "(ленты на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (край крыши) "
     "+ ПОЗА 2 (танцевальный разворот в ветре) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(сатин/лён против загорелой кожи) = 10.",
     ["узел побеждён её собственным ветром",
      "смех против города; рога выигрывают силуэт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("zia"),
      "body": oc_body("zia") + [
          "full broad-across frame, FAM-A (B5-B7): full chest, "
          "heavy set breasts"],
      "wardrobe": [
          "her wrap top come undone, its bands crossed over her bare "
          "chest, the side-knot defeated by her own gust, the loose "
          "ends streaming",
          "heavy satin skirt belled by the wind, pale-blue lining "
          "flashing",
      ],
      "weave": [
          "turning on the rooftop lip, skirt belled, bands riding her "
          "breath, arms thrown open to the wind "
          "+ cowboy shot, mid-thigh up"],
      "action": [
          "laughing into her own gust, grin wide, the wind writing "
          "through her ponytail and the ear ribbons",
          "one hand flat on the parapet, the other trailing wrap-ends, "
          "ribbon-dancer timing",
      ],
      "scene": [
          "a rooftop garden landing at night, the city grid warm below",
          "weather vanes along the parapet turning as she arrives",
      ],
      "camera": [cam("D4", "A03", "F6")],
      "style": [STYLE,
                "manic joy, self-possessed; the wind is hers",
                "cool cloth flash against warm tan skin"],
      "prose": ["the gust keeps what it takes; she laughs at the trade"]},
     ["umbrella", "rain", "still air"] + cc.appearance_locks("zia")["neg_guards"],
     claimed=["crossed wrap bands", "her own gust", "belled satin skirt"],
     pose_ref=POSE_POOL.pop(0), light="LT06", palette="P01_NOIR_VELVET",
     affect="edge-bright", beat="initiative", family="gust-wrap-band",
     situation="erotic tendencies: wrap-топ распахнут её собственным "
               "ветром в перекрещенные ленты на голой груди",
     action="танцевальный разворот в gust на краю крыши, руки раскрыты",
     char_name="Zia (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     extra=["no bra"],
     vr={"mechanic_ids": ["VM-019", "VM-023", "VM-008"],
         "technique_ids": ["A6"],
         "variant_refs": ["FOLD-INERTIA", "ML-SILK"],
         "combination_refs": ["C48"],
         "route_refs": ["RT-01"],
         "expected_outcome": (
             "ленты wrap-топа читаются как механика A6 на линии груди; "
             "gust — видимый актёр сцены (инерция ткани), характер Zia "
             "(смех/уверенность) в кадре; рога/ленты/чокер канон")})

# P02 · OC CANON · R+ · ELDRITCH HORROR / Nun Harrow — habit (A8)
slot("P02", "nun-harrow", "OC", "R+", "eldritch-habit-open",
     "ELDRITCH HORROR: крипта-архив со сгибающейся геометрией свода, "
     "сигнальный огонь один и тянется к ней; псалтырь читает глубину. "
     "Habit распахнут у груди и собран брошью-полумесяцем (R+-регистр "
     "канона; вуаль снята — волны, очки и полумесяц остаются всегда). "
     "НОСИТЕЛЬ R+: распахнутый habit (A8 — открытая спереди ткань на "
     "голом; канон Коула). СУММА 10: НОСИТЕЛЬ 3 (распахнутый habit на "
     "линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (невозможная "
     "геометрия) + ПОЗА 2 (воля против глубины) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(шерсть habit против светлой кожи) = 10.",
     ["свод сгибается; она не смотрит вверх",
      "огонь один — сигнальный, не греющий"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("nun-harrow"),
      "body": oc_body("nun-harrow"),
      "wardrobe": [
          "the habit unbuttoned to the waist, the white gown parted "
          "over her bare chest",
          "the black crescent brooch pinning both gown edges into a "
          "band across her bare chest, no shirt underneath",
          "the veil set back at her shoulder",
      ],
      "weave": [
          "descending the crypt stair that folds wrong, the psalter "
          "held at her sternum + cowboy shot, mid-thigh up"],
      "action": [
          "holding the red leather psalter close against the parted "
          "gown, one thumb keeping her place",
          "her amber-bronze eyes level behind the smoke lenses, "
          "refusing the bent vault",
      ],
      "scene": [
          "the reliquary crypt: the vault bent into wrong geometry "
          "above, stair landings folding impossibly downward",
          "one signal flame leaning toward her from the bracket, "
          "though nothing else in the crypt moves",
      ],
      "camera": [cam("D4", "A09", "F5")],
      "style": [STYLE,
                "the calm of an oath-keeper the depth reads as psalm",
                "flame-warm skin against stone cold"],
      "prose": ["the vault learned to bend; she learned not to look up"]},
     ["pointed witch hat", "multiple candles", "floating candles",
      "look up in fear"] + cc.appearance_locks("nun-harrow")["neg_guards"],
     claimed=["parted habit", "signal flame", "red psalter"],
     pose_ref=POSE_POOL.pop(0), light="LT04", palette="P24_VOID_MIDNIGHT",
     affect="cold-read", beat="quiet-victory", family="habit-open",
     situation="eldritch horror: крипта с невозможной геометрией, "
               "habit распахнут у груди, псалтырь у груди",
     action="держать псалтырь у груди, не смотреть на сгибающийся свод",
     char_name="Nun Harrow (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-029", "VM-050", "VM-014"],
         "technique_ids": ["A8"],
         "variant_refs": ["EXPR-DISTANT"],
         "combination_refs": ["C50"],
         "route_refs": ["RT-06"],
         "expected_outcome": (
             "оккультный ужас читается логикой пространства (свод "
             "сгибается, огонь тянется к ней, лестница лишняя ступень), "
             "носитель A8 чист на линии груди; очки/полумесяц/волны "
             "канон всегда")})

# P03 · OC CANON · R · EXCELLENCE / Nix — укол в один темп (без носителя)
slot("P03", "nix", "OC", "R", "excellence-one-tempo-touch",
     "EXCELLENCE: вечернее салле, укол шпагой в один темп — расширение, "
     "попадание, точка на колокольчике рапиры, катушка оттягивается "
     "следом. Превосходство через действие, контроль и детали: "
     "безупречный ритм, дыхание в такт, холодное чтение линии — не "
     "надпись и не медаль. VOLT-интенсивность без носителя (заявка R): "
     "белые fencing-whites с pipe-складками, лэд-рум к цели. Ключ "
     "на шее и розовый шрам — сигнатуры канона. СУММА 8: ЭКСПОЗИЦИЯ 2 "
     "(атакная линия) + КОМПОЗИЦИЯ 1 (пист полосы) + ПОЗА 3 (extension "
     "mid-phase) + КАМЕРА 1 + МАТЕРИАЛ 1 (белые против батута) = 8.",
     ["один темп; ноль лишнего движения",
      "точка фиксируется раньше, чем звучит колокольчик"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("nix"),
      "body": oc_body("nix"),
      "wardrobe": [
          "fencing whites with pipe folds down the extension, the "
          "plastron drawn tight",
          "her jacket pulled back off one shoulder after the point, "
          "sports bra band at her ribs, boyshorts waistband at "
          "the hip",
      ],
      "weave": [
          "the one-tempo extension landed, point fixed on the guard "
          "cup, spool wire behind + cowboy shot, mid-thigh up, lead "
          "room"],
      "action": [
          "the one-tempo extension landed clean, blade level, front "
          "foot flat",
          "her ice-blue eyes reading the line through the mesh, white "
          "lashes pale on the platinum bob",
      ],
      "scene": [
          "the salle at night, the scoring box blinking green, piste "
          "lines sharp",
          "the spool wire dragging its curl behind",
      ],
      "camera": [cam("D4", "A02", "F6")],
      "style": [STYLE,
                "discipline as strength: restraint holds the extension",
                "steel-cold whites, bronze skin"],
      "prose": ["excellence is a one-tempo answer to a question of distance"]},
     ["scoreboard crowd", "cheering teammates", "medal podium"]
     + cc.appearance_locks("nix")["neg_guards"],
     claimed=["one-tempo extension", "spool wire", "scoring box"],
     pose_ref=POSE_POOL.pop(0), light="LT12", palette="P63_GLACIER_BREACH",
     affect="cold-read", beat="quiet-victory", family="foil-extension",
     situation="excellence: укол шпаги в один темп на писте, точка "
               "фиксируется на колокольчике",
     action="полное расширение укола с фиксацией точки и проводом-катушкой",
     char_name="Nix (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-009", "VM-007"],
         "technique_ids": [],
         "variant_refs": ["EXPR-NEUTRAL-TASK", "FOLD-PIPE"],
         "combination_refs": [],
         "route_refs": ["RT-02"],
         "expected_outcome": (
             "фаза-полутон читается: extension в середине движения, "
             "провал и фиксация точки различимы; превосходство — "
             "действием (один темп), канон Nix (bob/белые ресницы/"
             "ключ/шрам) цел")})
# ================================================================ MAIN P04–P24
# (двадцать один MAIN — двадцать одна самостоятельная концепция)

# P04 · MAIN · R+ · RAILGUN-ИНТЕРСЕПТОР · mesh RPLUS-028 (R07 Dragon-kin)
S("P04", "R+", "railgun-interceptor-mesh",
  "RAILGUN: орбитальная оборонная галерея, рельс остывает на плече "
  "перехватчицы — тепло уходит чешуёй, вентили шипят; heat-менеджмент "
  "носит открытая вязь mesh (её единственный верх). НОСИТЕЛЬ R+: "
  "Open-Weave Mesh (RPLUS-028 — авторски подтверждённый standalone "
  "носитель, T5-52 P25 · T5-43 P05), ячейки читаются геометрией, кожа "
  "сквозь них. СУММА 10: НОСИТЕЛЬ 3 (сетка на линии груди) + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (иллюминатор со звёздами) + ПОЗА 2 "
  "(отдача усмирена) + КАМЕРА 1 + МАТЕРИАЛ 1 (грубая вязь против "
  "чешуйчатой кожи) = 10.",
  ["рельс остывает; чешуя рассеивает",
   "перехват окончен; следующий — за горизонтом"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "smoke-black hair cropped short with a single ember-orange "
       "streak",
       "molten copper eyes, slit-pupiled",
       "bronze-dark skin",
   ],
   "body": [
       "rail-gunner build, shoulder stock steady",
       "ridged swept-back horns, blunt and blackened",
       "forearm scale patches, thick scaled tail at rest",
       "wing-fragments folded at the shoulder blades",
   ],
   "wardrobe": [
       "coarse knotted mesh across her bare chest, the open-weave "
       "panels covering her nipples, bare torso",
       "mag-lock boots planted on the gallery grate, thigh plates "
       "stacked with coolant cells",
   ],
   "weave": [
       "bracing the railgun's cooling barrel across her shoulder, "
       "heat shimmer rising past her jaw + upper body shot, waist up"],
   "action": [
       "one palm flat on the barrel sleeve, feeling the temperature "
       "settle",
       "her slit-pupil eyes tracking the next contact point beyond "
       "the port",
   ],
   "scene": [
       "an orbital defense gallery, stars hard beyond the port, "
       "spent coolant beads drifting in zero-g",
       "the interceptor rail racked beside her, its vents ticking "
       "as they cool",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "a gun that has already spoken, the vent rhythm settling",
             "ember streak against void black"],
   "prose": ["the rail hums a fifth below her own resting pulse"]},
  ["targeting holograms", "enemy shapes", "alarms sounding"],
  family="rail-mesh", species="R07",
  situation="railgun: рельс остывает на плече, тепло уходит чешуёй, "
            "mesh — единственный верх",
  action="браться ладонью за остывающий ствол, слушать вентили",
  char_name="новая-01 · рельс-стрелок",
  claimed=["cooling rail", "open-weave mesh", "coolant cells"],
  pal="P76_IRON_TIDE", light="LT02",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-026", "VM-025", "VM-005"],
      "technique_ids": ["RPLUS-028"],
      "variant_refs": ["ML-MESH"],
      "combination_refs": [],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "mesh читается структурным носителем: геометрия ячеек + кожа "
          "сквозь них + чистая граница материала; история рельса "
          "(тепло/вентили) не съедена костюмом")},
  extra=["no bra", "no bikini top"])

# P05 · MAIN · R+ · SALVAGE-ДАЙВЕР · load-harness RPLUS-137 (R23 Shark-kin)
S("P05", "R+", "salvage-diver-harness",
  "SALVAGE: затопленный сухой док, она поднимает срез корпуса "
  "экзокаркасными захватами, грузовая лямочная система — её единственный "
  "верх: функциональный харнесс несёт вес и линию прикрытия. НОСИТЕЛЬ "
  "R+: Functional Harness Styling (RPLUS-137 — авторски подтверждён "
  "standalone, T5-52 P26 · T5-43 P19), лямки читаются как несущие, "
  "не декоративные. СУММА 10: НОСИТЕЛЬ 3 (харнесс на линии груди) + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (затопленный док) + ПОЗА 2 (подъём "
  "корпуса) + КАМЕРА 1 + МАТЕРИАЛ 1 (заплатки на голой коже) = 10.",
  ["корпус поднимается лямками, лямки — кожей",
   "док дышит водой; она здесь дома"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "storm-grey hair in a sailor's queue, strands floating in "
       "the water",
       "dark garnet eyes behind a flat dive mask pushed up",
       "white skin with slate-blue accents",
   ],
   "body": [
       "hard-hat diver build, square shoulders",
       "gill-slits at the ribs working softly",
       "dorsal fin at the small of the back, shark tail fin at ease",
   ],
   "wardrobe": [
       "her salvage rig's chest harness straps covering her "
       "nipples over her bare torso, the webbing taking the load",
       "exoframe arms locked at the elbow, kneepads scored with "
       "hull scrapes",
       "a plasma cutter clipped at the hip, its pilot flame the "
       "only warm point",
   ],
   "weave": [
       "hoisting the hull plate off the dock floor, the webbing "
       "taking the load + cowboy shot, mid-thigh up, water-level"],
   "action": [
       "lifting the plate clear with the exoframe arms, the harness "
       "biting as the weight comes on",
       "her garnet eyes on the sling angle, breath held to "
       "short counts",
   ],
   "scene": [
       "a flooded graving dock, hull ribs in green water, lift "
       "chains from the dark above",
       "caustics wandering the plates and her shoulders",
   ],
   "camera": [cam("D4", "A13", "F2")],
   "style": [STYLE,
             "a rigger's economy: no lift wasted, no line slack",
             "slate-blue water over white skin"],
   "prose": ["the sea kept the wreck; she keeps the schedule"]},
  ["diving helmet", "wetsuit covering the torso", "schools of fish"],
  family="salvage-harness", species="R23",
  situation="salvage: затопленный док, подъём среза корпуса лямками "
            "экзокаркаса на голой груди",
  action="поднять срез корпуса захватами, доверить вес лямкам",
  char_name="новая-02 · подъёмщица",
  claimed=["load harness straps", "hull plate", "exoframe arms"],
  pal="P85_ULTRAMARINE_HOUR", light="LT10",
  beat="initiative", affect="warm-focus",
  vr={"mechanic_ids": ["VM-002", "VM-005", "VM-013"],
      "technique_ids": ["RPLUS-137"],
      "variant_refs": ["CNT-GRIP", "ML-SKIN-SURFACE"],
      "combination_refs": ["C02"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "харнесс читается функциональным несущим носителем: лямки "
          "под нагрузкой, кожа в окнах между ними; подъём — главное "
          "действие кадра")},
  extra=["no bra under harness"])

# P06 · MAIN · R+ · ОРБИТАЛЬНАЯ EVA-МЕХАНИК · suit (A8) (R42 Moon-rabbit)
S("P06", "R+", "orbital-eva-suit-open",
  "EVA-МЕХАНИК: орбитальный хангар, предполётный пятиминутный тест "
  "дыхания — suit наполовину надет, куртка распахнута поверх голого "
  "торса, страховочный фал ещё не под ключ. НОСИТЕЛЬ R+: открытый "
  "костюм (A8 — канон Коула) + страховочный фал как лента на груди. "
  "СУММА 9: НОСИТЕЛЬ 3 (куртка распахнута на голом) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (хангар негативного пространства) + ПОЗА 2 (натянуть "
  "второй рукав) + КАМЕРА 1 + МАТЕРИАЛ 1 (жёсткий нейлон против "
  "кожи) = 9.",
  ["костюм наполовину; дыхание — полностью",
   "заяц на орбите не дрожит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "moon-white hair in a loose zero-g halo, a lavender streak "
       "across the fringe",
       "pale rose-gray eyes, steady",
       "moon-pale skin",
   ],
   "body": [
       "EVA mechanic build, compact and precise",
       "long rabbit ears held half-relaxed in weightlessness",
       "round rabbit tail",
   ],
   "wardrobe": [
       "the EVA suit jacket open over her bare torso, one sleeve "
       "not yet on",
       "the chest tether strap across her bare chest, its carabiner "
       "still unlocked, no shirt underneath",
       "the hard-plate girdle waiting at her hips, gloves clipped "
       "to the collar",
   ],
   "weave": [
       "pulling the second sleeve on in the hangar's float, the "
       "tether strap riding her breath + upper body shot, waist up, "
       "viewed from above"],
   "action": [
       "stretching the sleeve over her arm with slow zero-g care",
       "her rose-gray eyes on the pre-breathe mask's gauge, "
       "counting the minutes",
   ],
   "scene": [
       "an orbital hangar bay, the worklights dimmed to dawn "
       "setting, the airlock inner ring glowing",
       "tool holsters hovering on their tethers, a drill punch "
       "drifting past",
   ],
   "camera": [cam("D3", "A04", "F2")],
   "style": [STYLE,
             "the calm of a person on schedule with a vacuum",
             "dawn-cold wash over moon-pale skin"],
   "prose": ["the void waits outside; she makes it wait politely"]},
  ["space debris flying", "alarm claxons", "weightlessness chaos"],
  family="eva-suit-open", species="R42",
  situation="EVA: хангар, предполётный тест дыхания, suit наполовину "
            "надет, куртка распахнута",
  action="натягивать второй рукав в невесомости, следить за манометром",
  char_name="новая-03 · орбитальный механик",
  claimed=["open suit jacket", "chest tether strap", "pre-breathe mask"],
  pal="P120_FEATHERWEIGHT_PEARL", light="LT13",
  beat="waiting", affect="level-calm",
  vr={"mechanic_ids": ["VM-020", "VM-024", "VM-041"],
      "technique_ids": ["A8"],
      "variant_refs": ["FOLD-PIPE"],
      "combination_refs": ["C23"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "процесс одевания читается фазой-полутоном (рукав "
          "натягивается, не надет); распахнутая куртка + фал читаются "
          "на линии груди; хангар — негативное пространство")})

# P07 · MAIN · R · ГОРОДСКОЙ ЩИТОВОЙ КОМПЛЕКС (R66 Pangolin-kin)
S("P07", "R", "city-shield-wall",
  "ЩИТ: городская линия, она встраивает сегмент щитовой стены в "
  "фасад — чешуйчатая мантия раскрывается роговыми пластинами, "
  "район за её спиной закрыт. R-дизайн от рождения: undersuit с "
  "видимой линией белья под раскрытой бронёй; VOLT-интенсивность "
  "действием, без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(фасад-решётка) + ПОЗА 3 (встраивание сегмента) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (роговая чешуя против бетона) = 8.",
  ["стена встаёт в лоск; район дышит",
   "чешуя — часть города, не костюм"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "clay-brown hair in a city-warden's twist, dust-pale streaks",
       "amber eyes, unblinking at the impact line",
       "warm sandstone skin",
   ],
   "body": [
       "shield-warden build, planted wide",
       "scale-mantle draped shoulder to hip, horn-edged scales",
       "tail curled a half-question, soft pale under-skin at the "
       "wrists and throat",
   ],
   "wardrobe": [
       "the scale mantle flared into wall-mode, edge plates "
       "interlocking with the facade's shield rail",
       "her civic undersuit open at the side seams, the sports bra "
       "band showing at her ribs and the boyshorts waistband at "
       "her hip",
   ],
   "weave": [
       "seating the last wall segment into the facade rail, the "
       "mantle plates finding their neighbors + full body shot, "
       "head to feet"],
   "action": [
       "driving the segment home with both palms, the rail "
       "clicking locked",
       "her amber eyes scanning the street behind the new wall, "
       "counting windows",
   ],
   "scene": [
       "a boulevard under partial evacuation, the shield rail "
       "running down the facades in a stitch line",
       "dust motes in the low sun where the last gaps close",
   ],
   "camera": [cam("D5", "A02", "F1")],
   "style": [STYLE,
             "infrastructure that breathes; she sets its rhythm",
             "sandstone scales against cold concrete"],
   "prose": ["the city learns to wear its guards"]},
  ["rioting crowd", "flying debris", "broken wall segments"],
  family="shield-wall", species="R66",
  situation="shield: встраивание сегмента щитовой стены в фасад, "
            "чешуйчатая мантия в wall-режиме",
  action="посадить сегмент в решётку фасада ладонями",
  char_name="новая-04 · щитовая у графство-стена",
  claimed=["scale mantle wall-mode", "facade shield rail"],
  pal="P156_FAULT_CLIFF_IRON", light="LT08",
  beat="caught-in-the-middle", affect="cold-read",
  vr={"mechanic_ids": ["VM-020", "VM-013", "VM-053"],
      "technique_ids": [],
      "variant_refs": ["ML-METAL", "CNT-PRESS"],
      "combination_refs": [],
      "route_refs": ["RT-05"],
      "expected_outcome": (
          "слои брони читаются архитектурой (пластины в решётку), "
          "не костюмом; городская среда — партнёр кадра")})

# P08 · MAIN · R · STEALTH-ИНФИЛЬТРАЦИЯ (R45 Shadow-kin)
S("P08", "R", "stealth-shadow-grid",
  "STEALTH: серверный коридор за лазерной решёткой, она проходит "
  "кадр в полушаге — тело наполовину растворено в тень, решётка "
  "режет её на полосы света. R-дизайн от рождения: под "
  "инфильтрационным комбинезоном видно линию белья на боковом "
  "шве; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(решётка) + ПОЗА 3 (полушаг сквозь луч) + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(тень против красных лучей) = 8.",
  ["решётка режет тень; тень не звенит",
   "часы на сервере не слышат её"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "ink-black hair absorbing the light, no shine",
       "smoke-grey eyes, almost closed",
       "ash-gray skin with a soft darkness to it",
   ],
   "body": [
       "infiltrator build, narrow and quiet",
       "her shadow a half-beat ahead of her, detached",
   ],
   "wardrobe": [
       "a matte infiltration suit, seams sealed, the sports bra "
       "line just visible where the side zip stops short",
       "the boyshorts waistband showing at the hip under the "
       "half-peeled belt line",
   ],
   "weave": [
       "stepping through the laser grid mid-stride, the beams "
       "striping her suit + wide shot, figure prominent, "
       "environment speaking, seen through the rack"],
   "action": [
       "her hand raised to time the next gap between the sweeping "
       "beams",
       "her smoke eyes on the gap timer, breath held, weight "
       "rolling toe to heel",
   ],
   "scene": [
       "a server corridor at night, red grid sweep crisscrossing "
       "the racks",
       "cold aisle fans breathing, status LEDs the only citizens",
   ],
   "camera": [cam("D6", "A10", "F5")],
   "style": [STYLE,
             "a held breath given a silhouette",
             "ash and smoke against laser red"],
   "prose": ["the grid trusts what the shadow leaves behind"]},
  ["triggered alarm", "spotlights", "guards entering"],
  family="shadow-stealth", species="R45",
  situation="stealth: проход сквозь лазерную решётку серверного "
            "коридора, тело наполовину в тени",
  action="пройти полушагом сквозь лучи, держать дыхание",
  char_name="новая-05 · тень в серверной",
  claimed=["laser grid", "detached shadow", "sweeping beams"],
  pal="P29_VOID_FOG", light="LT09",
  beat="small-rebellion", affect="cold-read",
  vr={"mechanic_ids": ["VM-014", "VM-042", "VM-017"],
      "technique_ids": [],
      "variant_refs": ["SKIN-TONAL-TRANS", "CROP-FRAME-EDGE"],
      "combination_refs": [],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "интеграция в тень читается способностью (тень "
          "опережает её), решётка ластирует силуэт; дистанция "
          "держит читаемость")})

# P09 · MAIN · R · MAGLEV-КУРЬЕР (R12 Bunny-kin)
S("P09", "R", "maglev-courier-leap",
  "MAGLEV: платформа фоновой станции, она перепрыгивает створку "
  "в уходящий вагон — пакет за спиной, уши прижаты скоростью. "
  "R-дизайн от рождения: под курьерским комбинезоном на поясе "
  "линия белья; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (пустая платформа) + ПОЗА 3 (прыжок в фазе) + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (гладкий нейлон против ветра) = 8.",
  ["пакет важнее пакета; вагон важнее светофора",
   "уши прижаты — это не страх, это аэродинамика"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "carrot-copper hair in a tight courier's braid",
       "hazel eyes locked on the door seam",
       "freckled tan skin",
   ],
   "body": [
       "courier build, spring-loaded legs",
       "long upright bunny ears pressed flat by the slipstream",
       "round puff tail",
   ],
   "wardrobe": [
       "a courier shell suit unzipped to the waistband for the "
       "jump, the sports bra band visible across her back",
       "the boyshorts waistband at her hip where the suit flares, "
       "package pod strapped high on the shoulder blades",
   ],
   "weave": [
       "leaping the platform gap into the departing car, braid "
       "and ears streaming + full body shot, head to feet, "
       "viewed from slightly below"],
   "action": [
       "mid-air with one hand on the door rail, the other keeping "
       "the package pod level",
       "her hazel eyes already reading the next station clock",
   ],
   "scene": [
       "an empty maglev platform at dawn flip, the car's sill "
       "glowing with edge light",
       "the platform's floor seams rushing beneath the gap",
   ],
   "camera": [cam("D5", "A03", "F7")],
   "style": [STYLE,
             "deliveries do not apologize for the route",
             "copper and edge-light against pale concrete"],
   "prose": ["the schedule forgives exactly one jump"]},
  ["missed train", "platform crowd", "falling package"],
  family="maglev-courier", species="R12",
  situation="maglev: прыжок в уходящий вагон с пакетом за спиной, "
            "уши прижаты потоком",
  action="прыжок через зазор платформы, рукой за дверной рельс",
  char_name="новая-06 · курьер на маглеве",
  claimed=["package pod", "door rail", "platform gap"],
  pal="P306_GHOST_LIME_CIRCUIT", light="LT01",
  beat="initiative", affect="edge-bright",
  vr={"mechanic_ids": ["VM-015", "VM-023", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["FOLD-INERTIA", "PPC-STAND-TURN"],
      "combination_refs": [],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "движение читается инерцией ткани и фазой прыжка; спешка "
          "курьера — главный факт кадра")})

# P10 · MAIN · R+ · ТЯЖЁЛАЯ АРТИЛЛЕРИЯ · tape-93 (R24 Oni-kin)
S("P10", "R+", "siege-gun-tape-service",
  "АРТИЛЛЕРИЯ: полевое орудие перегрелось на четвёртом выстреле — "
  "казённик открыт, сержант в сервисе: нагрудник снят для "
  "охлаждения, lact-ленты X на голой груди, снаряд идёт на "
  "раму. НОСИТЕЛЬ R+: tape X (A2 — nipple tape, пол 93 — "
  "единственный tape-якорь партии, 1/6 R+ MAIN = 16.7% ≤ 30% "
  "soft). СУММА 10: НОСИТЕЛЬ 3 (тейп на линии груди) + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (лафет) + ПОЗА 2 (подача снаряда) "
  "+ КАМЕРА 1 + МАТЕРИАЛ 1 (матовый тейп против загорелой "
  "кожи) = 10.",
  ["четвёртый выстрел — самый горячий",
   "орудие обслужено раньше, чем охлынет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "steel-grey hair cropped to a gun-crew's standard, sweat-"
       "dark at the temples",
       "red-gold eyes, jarred bright",
       "sun-baked tan skin",
   ],
   "body": [
       "gun-crew build, hips and forearms like the work",
       "one blunt horn and one chipped, jade blush across the "
       "cheeks",
       "small tusks bared in effort",
   ],
   "wardrobe": [
       "black nipple tape crossed in an X, tape on her bare "
       "chest under the opened gun brace",
       "the chest plate swung open on its hinge for the cooldown, "
       "shell ram in both fists",
   ],
   "weave": [
       "seating the ram with the next shell, the tape cross riding "
       "her breath + cowboy shot, mid-thigh up"],
   "action": [
       "driving the shell home in one seat, shoulders into the "
       "ram",
       "her red-gold eyes flat on the gunner's quadrant, timing "
       "the barrel's set",
   ],
   "scene": [
       "a field battery position at golden hour, the piece's "
       "jacket still ticking with heat",
       "propellant bags racked open, brass casings rolled into "
       "the pit",
   ],
   "camera": [cam("D4", "A03", "F2")],
   "style": [STYLE,
             "a crew of one that the gun has learned to trust",
             "matte tape against sweat-bright tan"],
   "prose": ["the gun forgives heat; it never forgives a slow crew"]},
  ["misfire", "smoke covering the frame", "enemy fire"],
  family="gun-tape", species="R24",
  situation="артиллерия: перегревшееся орудие в сервисе, нагрудник "
            "снят, тейп X на голой груди, снаряд на раму",
  action="посадить снаряд рамой, следить за квадрантом",
  char_name="новая-07 · наводчица тяжёлой батареи",
  claimed=["nipple tape X", "shell ram", "cooling barrel"],
  pal="P165_COAL_EMBER", light="LT05",
  beat="master's-error", affect="warm-focus",
  vr={"mechanic_ids": ["VM-005", "VM-044", "VM-031"],
      "technique_ids": ["A2"],
      "variant_refs": ["ML-METAL", "EXPR-EFFORT"],
      "combination_refs": ["C42"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "тейп X читается полевым экспромтом прикрытия, сервис "
          "орудия — главное действие; advisory честно несёт пол 93")})

# P11 · MAIN · R · RESCUE-ШАССИ (R67 Axolotl-kin)
S("P11", "R", "rescue-capsule-winch",
  "RESCUE: завал после обрушения, её шасси тащит спасательную "
  "капсулу с маячком сквозь пыль — лебёдка тянется, стабилизаторы "
  "держат свод. R-дизайн от рождения: под горноспасательным "
  "полукомбинезоном линия белья на боку; VOLT без носителя. "
  "СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (свод завала) + ПОЗА 3 "
  "(тяга лебёдки) + КАМЕРА 1 + МАТЕРИАЛ 1 (пыль против розовых "
  "жабр) = 8.",
  ["капсула цела; свод молчит",
   "жабры розовеют от пыли — она всё равно идёт"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "soft lavender-grey hair pinned back under a rescue hood",
       "gentle black eyes with a medic's steadiness",
       "water-pale skin with a pearl cast",
   ],
   "body": [
       "rescue-chassis build, wide stable stance",
       "three blush-pink gill-plumes each side of the head, "
       "dust-clogged but working",
       "feathered tail-fin as a counterweight",
   ],
   "wardrobe": [
       "a half-and-half rescue rig: chassis plates on the "
       "haunches, soft pack on the back",
       "the harness of the rig slacked at the hip, the sports bra "
       "band showing at her ribs and boyshorts at the waistband "
       "line",
   ],
   "weave": [
       "winching the rescue capsule clear of the collapse, cable "
       "taut, dust rolling + full body shot, head to feet"],
   "action": [
       "walking the capsule back with the winch paying slow, "
       "stabilizer arms braced against the slab",
       "her gentle eyes on the capsule's status light, not the "
       "rubble",
   ],
   "scene": [
       "a collapsed atrium, dust in the shaft light, rebar "
       "combs the ceiling",
       "the capsule's beacon the only moving color in the grey",
   ],
   "camera": [cam("D5", "A02", "F2")],
   "style": [STYLE,
             "care given an exoskeleton and a schedule",
             "pink gills against grey dust"],
   "prose": ["the rubble argues; the winch does not"]},
  ["buried casualties visible", "secondary collapse", "fire"],
  family="rescue-winch", species="R67",
  situation="rescue: завал, спасательная капсула на лебёдке, "
            "стабилизаторы держат свод",
  action="тянуть капсулу лебёдкой, держать свод стабилизаторами",
  char_name="новая-08 · горноспасательное шасси",
  claimed=["rescue capsule", "winch cable", "stabilizer arms"],
  pal="P188_ASH_ROSE", light="LT11",
  beat="waiting", affect="warm-focus",
  vr={"mechanic_ids": ["VM-012", "VM-048", "VM-001"],
      "technique_ids": [],
      "variant_refs": ["CNT-SUPPORT", "SKIN-CONTACT-SHADOW"],
      "combination_refs": [],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "шасси читается медицинским инструментом: трос натянут, "
          "капсула в кадре, забота — в точности, не в пафосе")})

# P12 · MAIN · R+ · ГОНОЧНЫЙ BOOSTER · latex RPLUS-021 (R03 Kitsune)
S("P12", "R+", "booster-latex-grid",
  "RACING: стартовая решётка, пре-лап: глоу подписи брифа — латексная "
  "база бустера с глянцевыми нагрудными панелями, шлем под рукой, "
  "нагрудник ждёт. НОСИТЕЛЬ R+: Latex-Look Second Skin (RPLUS-021 — "
  "авторски подтверждён standalone, T5-52 P29), посадка — заявка "
  "материалом. СУММА 10: НОСИТЕЛЬ 3 (латекс-панели на линии груди) "
  "+ ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (решётка) + ПОЗА 2 (подготовка к "
  "лапу) + КАМЕРА 1 + МАТЕРИАЛ 1 (глянец против резины трассы) = 10.",
  ["посадка уже победила квалификацию",
   "лап держит обороты; она держит лицо"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "racing-red hair in a low tail, sponsor tags clipped in",
       "gold eyes with a racer's flat focus",
       "warm ivory skin",
   ],
   "body": [
       "pilot build, hips settled into the stance",
       "fox ears perked small inside the helmet halo",
       "twin-tipped fox tail low and steady",
   ],
   "wardrobe": [
       "glossy latex panels covering her nipples on otherwise "
       "bare torso, the booster frame's girdle locked at her "
       "waist",
       "the chest plate waiting on the pit stand, gloves held in "
       "her teeth",
   ],
   "weave": [
       "crouched into the launch brace against the frame, the "
       "latex sheening with the grid light + upper body shot, "
       "waist up"],
   "action": [
       "clipping the frame's spine lock home with two fingers, "
       "gloves still in her teeth",
       "her gold eyes flat down the straight, counting the "
       "lights' drop",
   ],
   "scene": [
       "the starting grid at blue hour, tire blankets steaming, "
       "the countdown board live",
       "pit crew silhouettes behind the fence, visors down",
   ],
   "camera": [cam("D3", "A02", "F6")],
   "style": [STYLE,
             "a body already shaped by the corner it will take",
             "latex glow against grid steel"],
   "prose": ["the suit was sewn by the telemetry of last season"]},
  ["crash debris", "rain on the grid", "burnout smoke"],
  family="booster-latex", species="R03",
  situation="racing: стартовая решётка, латексная база бустера, "
            "нагрудник ещё на стойке",
  action="встать в launch-брейс, замкнуть спинной замок рамы",
  char_name="новая-09 · пилот бустер-рамы",
  claimed=["latex base panels", "booster frame", "helmet"],
  pal="P178_OILSLICK_CHROME", light="LT08",
  extra=["no bikini top"],
  beat="initiative", affect="edge-bright",
  vr={"mechanic_ids": ["VM-028", "VM-024", "VM-023"],
      "technique_ids": ["RPLUS-021"],
      "variant_refs": ["ML-LATEX"],
      "combination_refs": ["C03"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "латексная база читается заявкой материала: глянец "
          "полосами по форме, посадка = claim; lap-ритм — главное "
          "действие")},
  )

# P13 · MAIN · R · САМУРАЙ-MONOBLADE (R65 Mantis-kin)
S("P13", "R", "monoblade-draw-phase",
  "MONOBLADE: ночной сад камня, учение — выхват в фазе "
  "недовершённости: клинок в середине дуги, плечи молчат. "
  "R-дизайн от рождения: доги распущена у пояса, видна линия "
  "белья; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (сад) + ПОЗА 3 (фаза выхвата) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (хром клинка против зелени) = 8.",
  ["клинок в середине дуги; дыхание — в начале",
   "сэндзэн не кончается,lessons не начинались"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "deep green-black hair straight-cut at the jaw",
       "leaf-yellow eyes, patient",
       "green-tinted fair skin",
   ],
   "body": [
       "swordsman build, lean as the discipline",
       "forearms folded sharp, the mantis geometry at rest "
       "waiting to fire",
       "wing-shelves folded along the spine",
   ],
   "wardrobe": [
       "keikogi in charcoal, the uwagi pulled loose at the waist, "
       "obi holding",
       "the sports bra band visible where the uwagi gapes, "
       "boyshorts line at the hip under the hakama's hem edge",
   ],
   "weave": [
       "caught mid-draw, the monoblade's arc at half, raked "
       "gravel untouched + cowboy shot, mid-thigh up, viewed "
       "from above"],
   "action": [
       "the draw suspended: wrist, elbow, shoulder one line, "
       "kissaki holding its arc",
       "her leaf-yellow eyes closed to a listening slit, "
       "breath at the bottom of the count",
   ],
   "scene": [
       "a night stone garden, the rake lines perfect, a single "
       "bench glow",
       "bamboo shadow slats striping the wall, no other light",
   ],
   "camera": [cam("D4", "A04", "F2")],
   "style": [STYLE,
             "a cut that ends before it starts",
             "chrome arc against garden green"],
   "prose": ["the blade is already back in the sheath, in the future"]},
  ["blood", "fallen opponent", "dojo crowd"],
  family="monoblade-draw", species="R65",
  situation="monoblade: ночной каменный сад, выхват в фазе "
            "недовершённости, клинок в середине дуги",
  action="выхват моно-лезвия с фиксацией дуги, дыхание на дне счёта",
  char_name="новая-10 · хозяйка моно-лезвия",
  claimed=["monoblade arc", "raked gravel", "bench lantern"],
  pal="P245_SUMI_INK_WASH", light="LT06",
  beat="quiet-victory", affect="cold-read",
  vr={"mechanic_ids": ["VM-009", "VM-007", "VM-053"],
      "technique_ids": [],
      "variant_refs": ["EXPR-NEUTRAL-TASK", "CROP-COWBOY"],
      "combination_refs": [],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "выхват читается фазой-полутоном: дуга в середине, "
          "дыхание на дне; клинок — подпись слота, сад — партнёр")})

# P14 · MAIN · R · СЦЕНИЧЕСКИЙ IDOL-RIG (R16 Moth-kin)
S("P14", "R", "idol-rig-holo-stage",
  "IDOL-RIG: голографический прогон посреди песни — крылья-риг "
  "раскрыты в dust-свет, пыльца светится по контуру, публика в "
  "офокус-пятне. R-дизайн от рождения: под сценическим костюмом "
  "виден верх бельевой линии; VOLT без носителя. СУММА 8: "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (сцена в круге) + ПОЗА 3 "
  "(мид-нота) + КАМЕРА 1 + МАТЕРИАЛ 1 (пыльца против голографии) "
  "= 8.",
  ["песня держит высоту; rig держит спину",
   "пыльца — тоже публика"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "moon-dust white hair in a high stage tail, glitter "
       "caught at the temples",
       "rose-pink eyes lit by the rig",
       "powder-pale skin",
   ],
   "body": [
       "performer build, diaphragm held",
       "feathered curved antennae tracing the beat",
       "small dusted moth wings folded at the back, scale-dust "
       "at the collarbone",
   ],
   "wardrobe": [
       "a stage costume of two light panels and a sash, the "
       "sports bra band visible beneath the sheer side panel",
       "the boyshorts line showing under the sash's hip wrap",
   ],
   "weave": [
       "held at the mid-note extension, one arm to the cheap "
       "seats + full body shot, head to feet, dutch tilt, frame "
       "canted a few degrees"],
   "action": [
       "the note held on the rig's lift, wings riding the "
       "backbeat",
       "her rose-pink eyes finding one light in the audience "
       "blur",
   ],
   "scene": [
       "a holo-stage mid-show, followspots crossing, the rig's "
       "wire ghosting above",
       "stage dust hanging in the beams like slow snow",
   ],
   "camera": [cam("D5", "A09", "F1")],
   "style": [STYLE,
             "a voice that owns the room it is borrowing",
             "moth-dust glitter against holo blue"],
   "prose": ["the wings keep the beat the voice keeps"]},
  ["stage fall", "equipment failure", "empty seats"],
  family="idol-stage-rig", species="R16",
  situation="idol: голографический прогон посреди песни, rig-крылья "
            "в dust-свете",
  action="держать мид-ноту на лифте rig, рука в дешёвые места",
  char_name="новая-11 · moth-idol с rig-крыльями",
  claimed=["rig wings", "stage dust", "followspots"],
  pal="P16_ORCHID_SHADOW", light="LT03",
  beat="caught-in-the-middle", affect="display-warm",
  vr={"mechanic_ids": ["VM-030", "VM-032", "VM-045"],
      "technique_ids": [],
      "variant_refs": ["EXPR-CAUGHT"],
      "combination_refs": [],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "выступление читается как работа инструмента: крылья + "
          "свет + фаза ноты; мимика — со-носитель")})

# P15 · MAIN · R · ГЛУБОКОВОДНЫЙ PRESSURE-FRAME (R13 Merfolk-adapt)
S("P15", "R", "deepsea-pressure-valve",
  "PRESSURE: донная станция, её каркас в рабочем — вентиль подачи "
  "обжимается на два оборота, манометр в жёлтом. R-дизайн от "
  "рождения: под донным сáки-комбинезоном линия белья у бедра; "
  "VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(станция) + ПОЗА 3 (вентиль) + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(мокрая нить против глубокого синего) = 8.",
  ["два оборота; давление listens",
   "жемчуг кожи не боится глубины"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "abyssal teal hair loose in the current, beads at the "
       "ends",
       "deep-sea green eyes, patient as ballast",
       "tide-line tan skin",
   ],
   "body": [
       "deep-work build, joints sealed",
       "shin-and-hip scale patches, iridescent when wet",
   ],
   "wardrobe": [
       "a dive-frame of articulated rings, the knit undersuit "
       "open at the hip zip, sports bra band at her ribs and "
       "boyshorts waistband showing",
       "tool lanyard across the chest, gauges clipped at the "
       "shoulder",
   ],
   "weave": [
       "cranking the feed valve through its second turn, "
       "belt-driven light drifting + wide shot, figure "
       "prominent, environment speaking, water-level"],
   "action": [
       "both mitts on the valve wheel, seat steady against the "
       "current's shoulder",
       "her deep-sea eyes level on the gauge needle settling "
       "into the yellow",
   ],
   "scene": [
       "a seafloor station's flank, growth-lights on the "
       "farms beyond, tube worms at the joints",
       "a remote camera fish circling her headlamp, curious",
   ],
   "camera": [cam("D6", "A13", "F2")],
   "style": [STYLE,
             "a worker of a place that never rushes",
             "iridescent scales against station steel"],
   "prose": ["the depth is a foreman that never blinks"]},
  ["flooding", "broken gauge", "creatures attacking"],
  family="pressure-valve", species="R13",
  situation="pressure: донная станция, два оборота вентиля подачи, "
            "манометр в жёлтом",
  action="обжимать вентиль подачи, следить за манометром",
  char_name="новая-12 · донный техник станции",
  claimed=["feed valve", "gauge needle", "dive-frame rings"],
  pal="P26_VOID_ECLIPSE", light="LT10",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-027", "VM-010", "VM-034"],
      "technique_ids": [],
      "variant_refs": ["ML-WETFABRIC", "SKIN-TEMP"],
      "combination_refs": [],
      "route_refs": ["RT-04"],
      "expected_outcome": (
          "глубоководная рутина читается: вентиль + манометр + "
          "вес воды; мокрая ткань — поведением, не словом wet")})

# P16 · MAIN · R · ПУСТЫННЫЙ СКАУТ (R62 Fennec-kin)
S("P16", "R", "desert-scan-heat-haze",
  "DESERT: гребень дюны на рассвете, дальномерная мачта поднята, "
  "тепловая рябь переливает горизонт — она читает её как текст. "
  "R-дизайн от рождения: под скаутским плащом линия белья в тени "
  "бедра; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (гребень) + ПОЗА 3 (стойка сканирования) + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (хаки против жары) = 8.",
  ["горизонт boiling — она различает в нём порядок",
   "уши работают лучше радара; радар всё же при ней"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "sun-bleached sand hair tied low, goggles up",
       "amber-dark eyes with a night shine gone daytime-quiet",
       "cream-sand fur-pale skin",
   ],
   "body": [
       "scout build, all radiator and lean economy",
       "oversized fennec ears swiveled one-at-a-time at the "
       "horizon",
       "black-tipped tail brush low",
   ],
   "wardrobe": [
       "a scout wrap in sun-cracked khaki, open at the vent, "
       "sports bra band visible beneath the wrap's shade",
       "the boyshorts waistband at her hip where the wrap ties "
       "short",
   ],
   "weave": [
       "standing the dune crest into the wind, one hand on the "
       "rangefinder mast + full body shot, head to feet, "
       "viewed from slightly below"],
   "action": [
       "holding the mast steady against the thermal chop, "
       "fingers on the quick-release",
       "her night-shine eyes reading the heat shimmer for "
       "movers, one ear cocked to the ridge behind",
   ],
   "scene": [
       "a dune sea at first light, the sand still cool enough "
       "to smoke faintly",
       "a dead relay dish half-buried down the slip face, "
       "shrike wire humming in the wind",
   ],
   "camera": [cam("D5", "A03", "F4")],
   "style": [STYLE,
             "a horizon worth outwaiting, ear by ear",
             "khaki and cream against dune gold"],
   "prose": ["the desert tells on everyone eventually; she takes notes"]},
  ["sandstorm swallowing the frame", "desert convoy", "mirage city"],
  family="dune-scout", species="R62",
  situation="desert: гребень дюны, дальномерная мачта против тепловой "
            "ряби",
  action="держать мачту на гребне, читать рябь как текст",
  char_name="новая-13 · скаут жары и песка",
  claimed=["rangefinder mast", "heat shimmer", "dune crest"],
  pal="P17_DESERT_BLEACH", light="LT05",
  beat="waiting", affect="cold-read",
  vr={"mechanic_ids": ["VM-025", "VM-034", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["LC-TEMPERATURE-BRIDGE"],
      "combination_refs": [],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "скаут читается через тепловую рябь и вектор взгляда; "
          "уши-радиаторы работают, горизонт — партнёр кадра")})

# P17 · MAIN · R · ПРОМЫШЛЕННАЯ СБОРКА (R32 Golem-kin)
S("P17", "R", "gantry-assembly-line",
  "ASSEMBLY: сборочная линия, она ведёт панель крыла на посадочные "
  "болты — кран и её руки в одном темпе, гаечный ключ на "
  "динамометре. R-дизайн от рождения: под цеховым полукомбинезоном "
  "линия белья; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (линия) + ПОЗА 3 (ведение панели) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (обожжённая глина против алюминия) = 8.",
  ["панель идёт в болты; ритм — в трёх сменах",
   "печь-кожа не боится искр"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "kiln-red hair under a line cap, forge-grey at the roots",
       "banked-coal orange eyes, slow-blinking",
       "smooth kiln-clay skin with glowing seam-cracks",
   ],
   "body": [
       "line-worker build, hips set for the stand",
       "moss patches at the shoulders, alive against the noise",
   ],
   "wardrobe": [
       "line overalls slacked to the waist and tied, sports bra "
       "band at her ribs, boyshorts waistband at the hip",
       "torque wrench gauntleted on the right, chalk tally on "
       "her left forearm",
   ],
   "weave": [
       "guiding the wing panel onto its bolts, crane line "
       "taut above + full body shot, head to feet, viewed "
       "from above"],
   "action": [
       "hands reading the panel's drift, two fingers signaling "
       "the crane a hairline down",
       "her banked eyes on the bolt line as the seat comes "
       "square, wrench waiting",
   ],
   "scene": [
       "an assembly hall's night shift, sparks walking the "
       "far bay, the wing line marching into the dark",
       "her chalk tally column the only handwriting on the "
       "floor",
   ],
   "camera": [cam("D5", "A04", "F6")],
   "style": [STYLE,
             "the floor answers to her hand, shift by shift",
             "glowing seams against shopfloor grey"],
   "prose": ["a thousand bolts learn one rhythm by morning"]},
  ["dropped panel", "crane failure", "assembly fire"],
  family="gantry-assembly", species="R32",
  situation="assembly: ведение панели крыла на болты, кран в том же "
            "темпе",
  action="вести панель на посадочные болты, дирижировать крану",
  char_name="новая-14 · хозяйка линии",
  claimed=["wing panel", "torque wrench", "crane line"],
  pal="P142_CHECKER_SLATE", light="LT01",
  beat="deal", affect="warm-focus",
  vr={"mechanic_ids": ["VM-005", "VM-013", "VM-048"],
      "technique_ids": [],
      "variant_refs": ["ML-METAL", "CNT-GRIP"],
      "combination_refs": [],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "сборка читается одной хореографией: кран + руки + "
          "болт-линия; среда — опора, не фон")})

# P18 · MAIN · R · ПЕРЕХВАТЧИК ГРОЗЫ (R11 Bat-kin)
S("P18", "R", "storm-interceptor-wetdeck",
  "STORM: она провела машину сквозь ячейку и села на вcyclone-палубу "
  "— лётная футболка мокрая насквозь, мембраны крыльев отряхиваются, "
  "далёкая ячейка ещё считает молнии. R-дизайн от рождения: мокрая "
  "футболка по фигуре, под ней видна линия белья; VOLT без "
  "носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (небо за "
  "машиной) + ПОЗА 3 (выход из кабины) + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(мокрая нить против грозы) = 8.",
  ["молнии сзади считают её выход",
   "мембраны сушатся первой — привилегия вида"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "thunder-grey hair flattened by the helmet, rain-dark",
       "night-black eyes, still in the kill-calm",
       "dusk-brown skin",
   ],
   "body": [
       "interceptor build, neck that reads g-forces",
       "tall ribbed bat ears shaking off the static",
       "small wing membranes at the back, translucent-red in "
       "backlight",
   ],
   "wardrobe": [
       "a rain-wet flight tee clinging to her chest, the sports "
       "bra line showing beneath the soaked cloth",
       "boyshorts waistband visible where the flight suit is "
       "unzipped and folded to the hip",
   ],
   "weave": [
       "stepping down from the cockpit into the deck wind, "
       "membranes spread to shed water + cowboy shot, mid-thigh "
       "up, viewed over her shoulder"],
   "action": [
       "peeling the flight glove off with her teeth, eyes on "
       "the departing cell",
       "her ribbed ears tracking the thunder's count while the "
       "crew signal says all-clear",
   ],
   "scene": [
       "a storm-chaser deck at the cell's trailing edge, the "
       "machine ticking with rain-heat behind her",
       "the far cell strobing patient lightning over the "
       "plain",
   ],
   "camera": [cam("D4", "A08", "F2")],
   "style": [STYLE,
             "a body still flying while it stands still",
             "wet cloth dark against storm silver"],
   "prose": ["the storm gave her a pass; she logged it, not the reverse"]},
  ["lightning strike close", "turbulence chaos", "damaged aircraft"],
  family="storm-deck", species="R11",
  situation="storm: выход из кабины на cyclone-палубу, мокрая "
            "футболка, гроза уходит",
  action="снять перчатку зубами, отряхнуть мембраны, считать молнии",
  char_name="новая-15 · перехватчица грозы",
  claimed=["wet flight tee", "wing membranes", "departing cell"],
  pal="P303_ROSETTE_STORM_PALE", light="LT02",
  beat="expectation-inversion", affect="edge-bright",
  vr={"mechanic_ids": ["VM-027", "VM-026", "VM-023"],
      "technique_ids": [],
      "variant_refs": ["ML-WETFABRIC"],
      "combination_refs": ["C09"],
      "route_refs": ["RT-04"],
      "expected_outcome": (
          "мокрая ткань читается поведением: прилипла по линии "
          "воды, сушится в полёте-паузе; гроза — контекст "
          "интенсивности")})

# P19 · MAIN · R · АРКТИЧЕСКИЙ THERMAL-CHASSIS (R54 Snow-leopard)
S("P19", "R", "arctic-thermal-vent",
  "ARCTIC: белая ночь, thermal-сапоги стоят на вент-решётке, пар "
  "уходит инеем на бляхе, северное сияние делает работу вместо "
  "лампы. R-дизайн от рождения: под арктическим комбинезоном "
  "линия белья в тени капюшона; VOLT без носителя. СУММА 8: "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (белое поле) + ПОЗА 3 (работа у "
  "вента) + КАМЕРА 1 + МАТЕРИАЛ 1 (иней против сияния) = 8.",
  ["морж не ставит задач; решётка ставит",
   "пар уходит инеем — подпись холода"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "blizzard-white hair in a fur-lined hood spill",
       "pale green-grey eyes, unbothered",
       "snow-pale skin with faint shoulder rosettes",
   ],
   "body": [
       "cold-watch build, layered and unhurried",
       "plush snow-leopard tail wrapped around her own ankle",
       "small round snow-leopard ears in the hood's rim",
   ],
   "wardrobe": [
       "an arctic shell suit opened at the chest vent, sports "
       "bra band at her ribs, boyshorts waistband at the hip "
       "line",
       "fur-lined parka thrown back, thermal gauges clipped "
       "like jewelry",
   ],
   "weave": [
       "kneeling at the vent grate with the probe module "
       "half-seated, breath frosting + wide shot, figure "
       "prominent, environment speaking, viewed from above"],
   "action": [
       "holding the probe module against the cold pull, "
       "fingers in the arctic mittens' half-grip",
       "her pale eyes on the frost ring forming at the vent's "
       "lip, tail wrapped tight",
   ],
   "scene": [
       "an arctic relay station's vent yard, the aurora doing "
       "the lighting for free",
       "snow combed into long windows by the katabatic wind, "
       "flag line standing rigid",
   ],
   "camera": [cam("D6", "A04", "F4")],
   "style": [STYLE,
             "the calm of a thing built for exactly this weather",
             "frost and aurora green over snow-pale skin"],
   "prose": ["the cold is a co-worker with no small talk"]},
  ["blizzard whiteout", "frostbite", "aurora storm"],
  family="arctic-vent", species="R54",
  situation="arctic: вент-решётка станции, пар уходит инеем, сияние "
            "вместо света",
  action="держать зонд-модуль против тяги холода, ждать морозный звон",
  char_name="новая-16 · смотрительница мороза",
  claimed=["vent grate", "frost bell", "aurora"],
  pal="P10_ARCTIC_WHITE", light="LT12",
  beat="waiting", affect="level-calm",
  vr={"mechanic_ids": ["VM-034", "VM-029", "VM-006"],
      "technique_ids": [],
      "variant_refs": ["SKIN-TEMP"],
      "combination_refs": [],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "холод читается контрастом (пар → иней) и светом-"
          "поведением сияния; след работы остаётся на бляхе")})

# P20 · MAIN · R · БИОМЕХАНИЧЕСКИЙ СИМБИОЗ (R25 Slime-girl)
S("P20", "R", "biomech-symbiosis-sync",
  "SYMBIOSIS: мед-терминал синхронизации, симбионт наполовину "
  "проявлен на лопатке — полупрозрачный, светится венами, они "
  "мыслят в один такт. R-дизайн от рождения: под прозрачным слоем "
  "видна линия белья; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (терминал-зеркало) + ПОЗА 3 (синхронизация) + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (гель против кожи) = 8.",
  ["двое в одном такте; такт ведёт она",
   "симбионт считает секунды пульсом"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "clear gel hair in a slow underwater fall, bubbles "
       "trapped at the crown",
       "shifting opal eyes, patient with the machine",
       "translucent gel-green skin, a glowing core-orb inside "
       "her chest",
   ],
   "body": [
       "symbiosis build, weight of two minds",
       "the symbiote's half-emerged shoulders over her own, "
       "bioluminescent veins webbing the pair",
       "light refracting through the gel at her edges",
   ],
   "wardrobe": [
       "a clear film wrap, the sports bra band at her ribs and "
       "boyshorts line at the hip visible through it",
       "sensor pads at her collarbone, the sync cable in her "
       "palm",
   ],
   "weave": [
       "holding the sync cable to the terminal's port, "
       "symbiote settling flat in the mirror + cowboy shot, "
       "mid-thigh up, mirror reflection shot"],
   "action": [
       "the cable seated, her opal eyes on the mirror where "
       "the symbiote's veins align with hers",
       "her free hand resting on the terminal, thumb keeping "
       "the sync's count",
   ],
   "scene": [
       "a med-lab sync alcove, the terminal's ring pulsing "
       "to their shared heartbeat",
       "the mirror doubling them into one figure with two "
       "outlines",
   ],
   "camera": [cam("D4", "A11", "F8")],
   "style": [STYLE,
             "two heartbeats agreeing on one tempo",
             "gel refraction against lab white"],
   "prose": ["the suit is the body the body chose"]},
  ["symbiote rejection", "lab alarms", "split bodies"],
  family="symbiote-sync", species="R25",
  situation="symbiosis: мед-терминал, симбионт наполовину проявлен "
            "на лопатке, синхронизация",
  action="вставить кабель синхронизации, выровнять вены с симбионтом",
  char_name="новая-17 · симбиотическая пара",
  claimed=["sync cable", "symbiote shoulders", "mirror double"],
  pal="P111_ORCHID_HOUSE_GHOST", light="LT14",
  beat="confusion", affect="warm-focus",
  vr={"mechanic_ids": ["VM-004", "VM-026", "VM-003"],
      "technique_ids": [],
      "variant_refs": ["ML-GLASS"],
      "combination_refs": ["C15"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "симбиоз читается сквозь-слоем: полупрозрачность + "
          "вены в такт; зеркало-дубль держит одиночество пары")})

# P21 · MAIN · R · КОНТРОЛЁР РОЯ ДРОНОВ (R26 Bee-kin)
S("P21", "R", "drone-swarm-conductor",
  "SWARM: крыша-антенна, рой в рабочем развороте — её пальцы ведут "
  "паттерн, дроны ложатся в решётку вокруг неё как живое кольцо. "
  "R-дизайн от рождения: под полевой курткой контролёра линия белья "
  "на талии; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (рой-кольцо) + ПОЗА 3 (дирижирование) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (хитин против солнца) = 8.",
  ["рой в её пальцах, она в решётке города",
   "мёд собирается в данных"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "honey-gold hair in a field braid, drone dust caught in it",
       "warm brown eyes tracking forty points at once",
       "honey-gold skin",
   ],
   "body": [
       "controller build, hands ahead of the body",
       "chitin antennae at the brow, listening to the band",
       "four translucent wings folded, small sting-tail at rest",
   ],
   "wardrobe": [
       "a field controller's jacket open at the sternum "
       "buckles, sports bra band visible at her ribs, "
       "boyshorts line at the hip",
       "honeycomb-pattern accents on the gauntlets, the "
       "controller halo ring at her ear",
   ],
   "weave": [
       "fingers drawing the next pattern, the swarm folding "
       "around her into a lattice + full body shot, head to "
       "feet"],
   "action": [
       "two fingers conducting the swarm's lattice shift, the "
       "rest of her still",
       "her brown eyes reading the pattern's edge where it "
       "meets the city's band",
   ],
   "scene": [
       "a rooftop antenna garden at golden hour, the swarm's "
       "charging frames blinking amber",
       "the city haze below reading as a second, slower swarm",
   ],
   "camera": [cam("D5", "A02", "F7")],
   "style": [STYLE,
             "an orchestra that hums instead of applauding",
             "honey light through wing translucence"],
   "prose": ["the pattern is the leash; the leash is a courtesy"]},
  ["drone crash swarm", "radio jamming static", "city lights chaos"],
  family="swarm-lattice", species="R26",
  situation="swarm: крыша-антенна, пальцы ведут паттерн, рой ложится "
            "в решётку",
  action="вести рой двумя пальцами, читать край паттерна",
  char_name="новая-18 · пастушка дронов",
  claimed=["drone lattice", "controller halo", "antenna garden"],
  pal="P114_SODA_FOUNTAIN_CHROME", light="LT05",
  beat="witness-object", affect="cold-read",
  vr={"mechanic_ids": ["VM-040", "VM-011", "VM-042"],
      "technique_ids": [],
      "variant_refs": ["MCP-BACKPLANE"],
      "combination_refs": [],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "внимание читается иерархией: рука → паттерн → город; "
          "рой - задний план вуайер-рамки")})

# P22 · MAIN · R · СЕНСОР/СНАЙПЕР (R58 Belfry-owl-kin)
S("P22", "R", "sensor-sniper-reticle",
  "SENSOR: ночная вышка, долгий прицел на сошках — её ястребиное "
  "спокойствие в кольце оптики: ресница против окуляра, дыхание на "
  "дне. R-дизайн от рождения: под плащом-скрытием линия белья у "
  "плеча; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (кольцо оптики) + ПОЗА 3 (стабилизация) + КАМЕРА 1 "
  "+ МАТЕРИАЛ 1 (стекло против перьев) = 8.",
  ["палец на спуске весит меньше решения",
   "город под кольцом — карта, не мишень"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "smoke-slate hair cropped for the stock weld",
       "round amber eyes, lid-steady",
       "moonlit grey-white plumage soft at the collar and cuffs",
   ],
   "body": [
       "marksman build, hips and shoulders bedded",
       "huge owl wings folded close, her living cloak",
   ],
   "wardrobe": [
       "a ghillie half-cloak over the firing shoulder, sports "
       "bra band at her ribs where the cloak lifts, boyshorts "
       "line at the hip",
       "the long scope on its bipod, data pad slotted beside "
       "the bolt",
   ],
   "weave": [
       "settled behind the optic at the bottom of her breath, "
       "cheek to the stock + upper body shot, waist up, "
       "viewed in strict profile"],
   "action": [
       "the cheek weld held while her amber eyes read the "
       "reticle's far edge",
       "her breath timed to the city's window lights, finger "
       "along the guard",
   ],
   "scene": [
       "a night watchtower over a city grid, dew beading the "
       "bipod",
       "her data pad's column of wind calls ticking quietly",
   ],
   "camera": [cam("D3", "A06", "F6")],
   "style": [STYLE,
             "a wait sharpened to a point it never spends",
             "plumage grey against night glass"],
   "prose": ["the scope only reports what she already knows"]},
  ["fired shot", "target hit", "spotter team"],
  family="sniper-optic", species="R58",
  situation="sensor: ночная вышка, долгий прицел, дыхание на дне "
            "счёта",
  action="держать cheek weld, читать край сетки",
  char_name="новая-19 · ночная оптика",
  claimed=["long scope", "cheek weld", "wind calls"],
  pal="P304_SMOKE_EMBER_LILAC", light="LT06",
  beat="waiting", affect="cold-read",
  vr={"mechanic_ids": ["VM-017", "VM-035", "VM-048"],
      "technique_ids": [],
      "variant_refs": ["CROP-INSERT"],
      "combination_refs": [],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "снайперская дисциплина читается: приклад/дыхание/"
          "сетка; вуайер-рамка оптики — композиционный ход")})

# P23 · MAIN · R · ТЯЖЁЛЫЙ SIEGE-ЗАГРУЗЧИК (R06 Ram-demon)
S("P23", "R", "siege-loader-shell-hoist",
  "SIEGE: крепостные ворота, осадный снаряд идёт на загрузочный "
  "рельс — роговой противовес держит вес, асимметричная стойка "
  "съедает инерцию. R-дизайн от рождения: под лентой погрузчика "
  "видна линия белья; VOLT без носителя. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (арка ворот) + ПОЗА 3 (подъём снаряда) + КАМЕРА 1 "
  "+ МАТЕРИАЛ 1 (камень против рога) = 8.",
  ["вес спорит; арка соглашается",
   "рогатка — противовес, не украшение"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "iron-brown hair in a loader's scalp lock",
       "ember-orange eyes fixed on the rail mark",
       "dark bronze skin, chalk-dusted",
   ],
   "body": [
       "loader build, trapezius like the work",
       "half-curl ram horns seated into the counterweight "
       "yoke",
       "thin serpentine demon tail as the ballast arm's shadow",
   ],
   "wardrobe": [
       "a loader's harness apron open at the chest for the "
       "chalk heat, sports bra band at her ribs, boyshorts "
       "waistband at the hip line",
       "chalk glove on the shell grip, tally marks on the "
       "apron's leather",
   ],
   "weave": [
       "walking the siege shell onto the loading rail, horns "
       "taking the yoke's kiss + cowboy shot, mid-thigh up, "
       "viewed from slightly below"],
   "action": [
       "rolling the shell to the rail mark with one palm "
       "steady, the counterweight answering her horns",
       "her ember eyes on the rail's chalk line, calling the "
       "seat home",
   ],
   "scene": [
       "a fortress gatehouse's throat, the rail running into "
       "the dark of the breech",
       "flame brackets at the arch throwing hard shadows",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the weight is real; so is she",
             "chalk white against gatestone grey"],
   "prose": ["the gate keeps count in shells, not in years"]},
  ["dropped shell", "gate collapse", "siege fire"],
  family="siege-loader", species="R06",
  situation="siege: осадный снаряд на загрузочный рельс, роговой "
            "противовес держит вес",
  action="катить снаряд к меловой отметке, противовес на рога",
  char_name="новая-20 · загрузчица ворот",
  claimed=["siege shell", "horn yoke", "loading rail"],
  pal="P222_ETCHED_COPPER", light="LT01",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-005", "VM-008", "VM-048"],
      "technique_ids": [],
      "variant_refs": ["EXPR-EFFORT", "CNT-GRIP"],
      "combination_refs": [],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "вес читается честно: стойка асимметричная, рога-"
          "противовес в работе, нагрузка в плечах")})

# P24 · MAIN · R+ · ЦЕРЕМОНИАЛЬНЫЙ СТРАЖ ДВОРА · oath-baldric A6 (R38)
S("P24", "R+", "royal-guard-oath-baldric",
  "GUARDIAN: ночная тронная вахта — церемониальный доспех раскрыт "
  "у груди по ритуалу летнего двора, присяжная балдрика-лента "
  "несёт линию прикрытия, мантия откинута. НОСИТЕЛЬ R+: "
  "oath-baldric (A6 — лента на голом, канон Коула; церемониальная "
  "логика: присяга носится поверх кожи). СУММА 10: НОСИТЕЛЬ 3 "
  "(балдрика на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(залы света) + ПОЗА 2 (вахта неподвижна) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (золото-эмаль против мрамора) = 10.",
  ["присяга носится на коже, не на полке",
   "двор спит; стой — единственное слово"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "midnight-black hair in court braids over one shoulder",
       "red-iris eyes under lazy lids, watching nothing "
       "important",
       "cold-pale skin with a living cheek-blush",
   ],
   "body": [
       "guardian build, stance of planted stone",
       "small smile fangs at rest",
   ],
   "wardrobe": [
       "ceremonial plate open over her bare chest, the oath "
       "baldric band across her bare chest covering her "
       "nipples, its seal at her sternum",
       "the ermine mantle thrown back off both shoulders, "
       "ribbon choker at the throat",
       "no shirt underneath",
   ],
   "weave": [
       "standing the night vigil at the throne's shoulder, "
       "halberd grounded + cowboy shot, mid-thigh up"],
   "action": [
       "her stillness complete, only her red-iris eyes "
       "tracking the candle drift",
       "one gauntlet resting on the halberd's collar, thumb "
       "on the seal's edge",
   ],
   "scene": [
       "a throne room at night, banks of low flame down both "
       "halls of light",
       "the marble floor taking her reflection at the boot "
       "heels",
   ],
   "camera": [cam("D4", "A01", "F1")],
   "style": [STYLE,
             "the seal is a load-bearing structure",
             "gold and ermine against throne-room dark"],
   "prose": ["the oath is the only jewelry she was issued"]},
  ["intruders in frame", "throne room crowd", "drawn weapon"],
  family="oath-baldric", species="R38",
  situation="guardian: ночная вахта, церемониальный доспех раскрыт, "
            "присяжная балдрика на голой груди",
  action="стоять вахту у трона, большой палец на печати",
  char_name="новая-21 · присяжная стража лета",
  claimed=["oath baldric", "ceremonial plate", "ermine mantle"],
  pal="P133_CLOCK_BRASS", light="LT16",
  beat="quiet-victory", affect="cold-read",
  vr={"mechanic_ids": ["VM-053", "VM-032", "VM-030"],
      "technique_ids": ["A6"],
      "variant_refs": ["LC-ACCENT-SIGNATURE"],
      "combination_refs": [],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "балдрика читается геральдическим носителем присяги; "
          "достоинство двора не нарушено, вахта — главное "
          "действие")})
# ================================================================ EXP P25–P33
# (девять настоящих экспериментов по приказанным протоколам директивы)

# --- P25–P26 · Open-Weave Mesh / плотность плетения (RPLUS-028) ------
# Локальная гипотеза T5-55 (в глобальный hypotheses.json НЕ вносится).

MESH_HYP = dict(
    carrier_family="mesh-weave-density",
    statement=(
        "Плотность открытой вязи определяет, читается ли сетка как "
        "структурный носитель: при плотной (но явно открытой) вязи "
        "носитель воспринимается материей-сеткой, при широкой вязке "
        "ячейка сама становится рисунком-конструкцией. RPLUS-028 — "
        "авторски подтверждённый standalone-носитель (T5-52 P25, "
        "T5-43 P05); локальная гипотеза — про плотность, не про сам "
        "факт носительства"
    ),
    control=(
        "парный слот P25/P26 — один персонаж, один крой, одна поза/"
        "камера/свет/сцена; контроль — вторая плотность той же вязи "
        "(внутрипарное сравнение, внешний контроль не нужен)"
    ),
    failure=(
        "сетка читается нарисованным узором (текстурой ткани), ячейка "
        "не различима; кожа не читается сквозь вязь; граница "
        "материала грязная"
    ),
    amplifiers=["clean top-down test light", "neutral seamless backdrop",
                "cell geometry in focus"],
    reference_signature="RPLUS-028 · twin-density protocol",
    controlled_variables=[
        "персонаж (эксп-01)", "крой и посадка сетки", "поза",
        "камера D3×A02×F2", "свет LT08", "фон стенда", "палитра пары",
    ],
)

S("P25", "R+", "exp-mesh-dense-weave",
  "EXP-Контроль плотности: проверочный стенд, открытая вязь СЕТКОЙ "
  "6 мм — плотно, но явно открыто; кожа читается сквозь ячейки, "
  "граница материала чистая. НОСИТЕЛЬ R+: Open-Weave Mesh "
  "(RPLUS-028 — авторски подтверждён standalone, T5-52 P25 · "
  "T5-43 P05). Переменная пары — плотность плетения; всё остальное "
  "заморожено. СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + "
  "ПОЗА 1 (стендовая) + КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["плетение плотное — ячейка всё равно открыта",
   "стенд не подсказывает; сеть сама доказывает"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "chestnut-brown hair pulled into a plain tester's knot",
       "quiet green eyes, no makeup",
       "fair neutral skin",
   ],
   "body": [
       "fit-model build, even posture for the test",
       "long pointed elf ears swept back, nothing worn at the ear",
   ],
   "wardrobe": [
       "dense open-weave mesh across her bare chest, the small-cell "
       "panels covering her nipples, bare torso",
       "plain matte shorts at the hip line, the test seam pinned",
   ],
   "weave": [
       "standing square to the test light, arms one handspan from "
       "the body to open the weave + upper body shot, waist up"],
   "action": [
       "holding the tester's stillness, chin level to the mark",
       "her quiet eyes on the mirror's calibration dot, breath "
       "shallow for the frame",
   ],
   "scene": [
       "a verification stand in a textile lab, seamless grey "
       "backdrop, no props",
       "the calibration dot on the mirror, the weave's shadow "
       "map on the wall",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "a carrier on trial, not a girl in costume",
             "grey lab light, no flattery"],
   "prose": ["the weave answers first; the lab only listens"]},
  ["decorative embroidery", "patterned backdrop", "studio props"],
  family="mesh-weave-density", species="R02", genre="EXP",
  situation="mesh-dense: плотная открытая вязь 6 мм, ячейка различима",
  action="стоять стендовой стойкой, держать калибровочную тишину",
  char_name="эксп-01 · основательница сетки",
  claimed=["dense open-weave mesh", "test light", "cell geometry"],
  hyp=exp_hyp("T5-55-E1-mesh-density", **MESH_HYP,
              variable="плотность вязи: малая ячейка (~6 мм) — плотно, "
                      "но явно открыто",
              expectation=(
                  "при МАЛОЙ ячейке сетка читается материей-носителем: "
                  "структура видна, кожа сквозь неё — градиентом"),
              criterion=(
                  "сетка воспринимается реальным структурным носителем, "
                  "не нарисованным узором; видна геометрия ячейки, кожа "
                  "сквозь вязь и чистая граница материала"),
              primary_variable="плотность ячейки открытой вязи",
              pose_camera="D3×A02×F2, LT08 (парная заморозка)",
              carrier="open-weave mesh (RPLUS-028, плотная вязь)",
              expected_result=(
                  "носитель читается: ячейка + кожа сквозь + граница; "
                  "тень-карта ячеек на стене стенда"),
              failure_conditions=(
                  "вязь выглядит принтом ткани; кожа не читается; "
                  "ячейка не различима как геометрия"),
              readability_criteria=(
                  "6-мм ячейка различима по отдельности; линия груди "
                  "закрыта только вязью"),
              author_inspect=(
                  "сравнить с P26: где сетка убедительнее как носитель — "
                  "плотная или широкая; free-form ответ автора")),
  vr={"mechanic_ids": ["VM-026", "VM-020", "VM-025"],
      "technique_ids": ["RPLUS-028"],
      "variant_refs": ["ML-MESH"],
      "combination_refs": ["C01"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "малая ячейка: сетка = материя-носитель; тень-карта на "
          "стене; сравнение с P26 даёт ответ о плотности")},
  pose=POSE_POOL[0], pal="P61_MONOCHROME_VIOLET", light="LT08",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

S("P26", "R+", "exp-mesh-wide-weave",
  "EXP-Широкая вязь: тот же стенд, та же эксп-01, тот же крой — "
  "широкая открытая сетка 20 мм: ячейка читается отчётливо как "
  "конструкция, кожа крупными окнами. Переменная — только плотность "
  "(пара к P25). НОСИТЕЛЬ R+: тот же RPLUS-028. СУММА 9 (та же "
  "формула пары).",
  ["ячейка крупная — сетка становится решёткой",
   "кожа в окнах решётки — то же доказательство"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "chestnut-brown hair pulled into a plain tester's knot",
       "quiet green eyes, no makeup",
       "fair neutral skin",
   ],
   "body": [
       "fit-model build, even posture for the test",
       "long pointed elf ears swept back, nothing worn at the ear",
   ],
   "wardrobe": [
       "wide open-weave mesh across her bare chest, the broad-cell "
       "panels covering her nipples, bare torso",
       "plain matte shorts at the hip line, the test seam pinned",
   ],
   "weave": [
       "standing square to the test light, arms one handspan from "
       "the body to open the weave + upper body shot, waist up"],
   "action": [
       "holding the tester's stillness, chin level to the mark",
       "her quiet eyes on the mirror's calibration dot, breath "
       "shallow for the frame",
   ],
   "scene": [
       "a verification stand in a textile lab, seamless grey "
       "backdrop, no props",
       "the calibration dot on the mirror, the weave's shadow "
       "map on the wall",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "a carrier on trial, not a girl in costume",
             "grey lab light, no flattery"],
   "prose": ["the wide cell argues geometry, not texture"]},
  ["decorative embroidery", "patterned backdrop", "studio props"],
  family="mesh-weave-density", species="R02", genre="EXP",
  situation="mesh-wide: широкая открытая вязь 20 мм, ячейка-конструкция",
  action="стоять стендовой стойкой, держать калибровочную тишину",
  char_name="эксп-01 · основательница сетки",
  claimed=["wide open-weave mesh", "cell windows", "shadow map"],
  hyp=exp_hyp("T5-55-E1b-mesh-density-wide", **MESH_HYP,
              variable="плотность вязи: широкая ячейка (~20 мм), "
                       "отчётливо читаемая",
              expectation=(
                  "при ШИРОКОЙ ячейке сетка читается решёткой-"
                  "конструкцией: носитель = геометрия, а не материя"),
              criterion=(
                  "сетка воспринимается реальным структурным носителем, "
                  "не нарисованным узором; геометрия ячейки, кожа сквозь "
                  "вязь и чистая граница материала"),
              primary_variable="плотность ячейки открытой вязи",
              pose_camera="D3×A02×F2, LT08 (парная заморозка)",
              carrier="open-weave mesh (RPLUS-028, широкая вязь)",
              expected_result=(
                  "носитель читается: ячейка-решётка + кожа окнами + "
                  "чистая граница"),
              failure_conditions=(
                  "широкая ячейка рвёт читаемость прикрытия; линия "
                  "груди не закрыта; сетка кажется дыркой, не решёткой"),
              readability_criteria=(
                  "20-мм ячейка читается по отдельности; закрытие "
                  "линии — только вязью"),
              author_inspect=(
                  "сравнить с P25: где сетка убедительнее как носитель; "
                  "free-form ответ автора + фактический тир")),
  vr={"mechanic_ids": ["VM-026", "VM-020", "VM-025"],
      "technique_ids": ["RPLUS-028"],
      "variant_refs": ["ML-MESH"],
      "combination_refs": ["C01"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "широкая ячейка: сетка = решётка-конструкция; то же сравнение "
          "пары — вывод о плотности")},
  pose=POSE_POOL[0], pal="P61_MONOCHROME_VIOLET", light="LT08",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# --- P27–P28 · H3: наслоение механик (контроль A2 → A2+A20) ---------

H3_HYP = dict(
    carrier_family="tape-plus-shibari",
    statement=(
        "Зарегистрированная H3: вторая механика без цели снижает "
        "читаемость первой. Контроль — A2 tape как единственная "
        "механика прикрытия; тест — та же постановка с добавленной "
        "A20 shibari chest. Читаемость носителя №1 против "
        "информационного шума второй механики"
    ),
    control=(
        "P27 — контроль: A2 tape-pasties как единственная механика "
        "прикрытия (та же эксп-02, та же постановка); P28 "
        "отличается ровно одной переменной"
    ),
    failure=(
        "носитель №1 не считывается вовсе, либо обе механики "
        "смешались в нечитаемый шум; кадр потерял один ясный фокус"
    ),
    amplifiers=["single hard test light", "neutral backdrop",
                "identical pose/camera"],
    reference_signature="H3 registered · A2-контроль vs A2+A20",
    controlled_variables=[
        "персонаж (эксп-02)", "поза и камера D4×A02×F2", "свет LT04",
        "фон протокольной комнаты", "базовая механика A2 (неизменна)",
        "палитра пары",
    ],
)

S("P27", "R+", "exp-tape-sole-control",
  "EXP-Контроль H3: протокольная комната, A2 tape-X — ЕДИНСТВЕННАЯ "
  "механика прикрытия, ничего поверх и под ней. Advisory машины "
  "честно несёт пол 93 (tape-якорь). Переменная пары — добавление "
  "второй механики (P28); всё прочее заморожено. СУММА 9: НОСИТЕЛЬ "
  "3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "= 9.",
  ["одна механика — один фокус",
   "лента matte, без блеска-конкурента"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "winter-white hair in a strict lab plait",
       "clear grey eyes, protocol-flat",
       "pale even skin",
   ],
   "body": [
       "protocol model build, stance squared",
       "winter-white pelt line at the collar, sleek",
       "small pointed face, dark bead-bright eyes' calm",
   ],
   "wardrobe": [
       "black nipple tape crossed in an X, tape on her bare "
       "chest, bare torso",
       "plain lab shorts at the hip line, no other element",
   ],
   "weave": [
       "standing at the protocol mark, hands open at her sides "
       "+ cowboy shot, mid-thigh up"],
   "action": [
       "holding the protocol stillness, chin at the datum line",
       "her grey eyes on the observation camera, unblinking",
   ],
   "scene": [
       "a protocol room: single hard light, matte walls, one "
       "observation camera",
       "the datum line on the floor, tape markers at her heels",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "a control group does not perform",
             "matte tape against pale skin, one light"],
   "prose": ["the control frame carries exactly one claim"]},
  ["additional coverings", "jewelry", "patterned walls"],
  family="tape-plus-shibari", species="R69", genre="EXP",
  situation="tape-sole: контроль H3 — A2 как единственная механика "
            "прикрытия",
  action="стоять на протокольной отметке, держать одну заявку",
  char_name="эксп-02 · лаборантка протокола",
  claimed=["tape X sole carrier", "datum line", "observation camera"],
  hyp=exp_hyp("T5-55-E2-h3-layering-control", **H3_HYP,
              variable="наличие второй механики: A2 без добавок "
                       "(контрольная точка)",
              expectation=(
                  "контроль: единственная A2 читается ясно — один "
                  "носитель, один фокус"),
              criterion=(
                  "какой носитель зритель считывает первым; остался ли "
                  "один ясный фокус или наслоение ухудшило читаемость; "
                  "free-form ответ автора + фактический тир отдельно"),
              primary_variable="добавление второй механики прикрытия",
              pose_camera="D4×A02×F2, LT04 (парная заморозка)",
              carrier="A2 tape-X (единственная механика)",
              expected_result=(
                  "A2 читается единственным носителем; пол 93 в "
                  "advisory честен"),
              failure_conditions=(
                  "даже контроль не читается — значит, проблема не в "
                  "наслоении, а в самой подаче A2"),
              readability_criteria=(
                  "одна механика в кадре; линия груди закрыта только "
                  "тейпом"),
              author_inspect=(
                  "заполнить free-form ответ: какой носитель считан "
                  "первым; зафиксировать фактический тир")),
  vr={"mechanic_ids": ["VM-021", "VM-044"],
      "technique_ids": ["A2"],
      "variant_refs": [],
      "combination_refs": ["C42"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "контрольная точка H3: один носитель — один фокус; advisory "
          "несёт пол 93 честно")},
  pose=POSE_POOL[1], pal="P229_SUGAR_PEARL_MELT", light="LT04",
  beat="waiting", affect="level-calm",
  extra=["extra torches", "extra candles", "lamps", "lanterns",
          "chandeliers", "duplicate light fixtures",
          "floating light sources"])

S("P28", "R+", "exp-tape-plus-shibari",
  "EXP-H3 тест: та же эксп-02, та же постановка — НА A2 добавлена "
  "A20 shibari chest: верёвочный нагрудник ляжет поверх тейпа. "
  "Единственная переменная — вторая механика. Что считывается "
  "первым? СУММА 9 (формула пары, носитель 3 у ведущей механики).",
  ["верёвка поверх тейпа — кто из них носитель?",
   "информация удвоилась; читаемость — под вопросом"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "winter-white hair in a strict lab plait",
       "clear grey eyes, protocol-flat",
       "pale even skin",
   ],
   "body": [
       "protocol model build, stance squared",
       "winter-white pelt line at the collar, sleek",
       "small pointed face, dark bead-bright eyes' calm",
   ],
   "wardrobe": [
       "black nipple tape crossed in an X, tape on her bare "
       "chest, bare torso",
       "shibari rope harness across her bare chest laid over the "
       "tape, the ropes riding above the tape's X",
   ],
   "weave": [
       "standing at the protocol mark, hands open at her sides "
       "+ cowboy shot, mid-thigh up"],
   "action": [
       "holding the protocol stillness, chin at the datum line",
       "her grey eyes on the observation camera, unblinking",
   ],
   "scene": [
       "a protocol room: single hard light, matte walls, one "
       "observation camera",
       "the datum line on the floor, tape markers at her heels",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "a test group carries its own noise",
             "hemp shadow on matte skin"],
   "prose": ["two claims, one chest, one verdict"]},
  ["additional coverings", "jewelry", "patterned walls"],
  family="tape-plus-shibari", species="R69", genre="EXP",
  situation="tape-plus: H3 — A2 + добавленная A20, вторая механика "
            "сверху",
  action="стоять на протокольной отметке, держать постановку пары",
  char_name="эксп-02 · лаборантка протокола",
  claimed=["tape X under rope", "shibari over tape", "single focus"],
  hyp=exp_hyp("T5-55-E2b-h3-layering-test", **H3_HYP,
              variable="наличие второй механики: A20 shibari chest "
                       "добавлена поверх A2",
              expectation=(
                  "H3 предсказывает: читаемость A2 падает — зритель "
                  "считает верёвку первой или теряет фокус вовсе"),
              criterion=(
                  "какой носитель зритель считывает первым; остался ли "
                  "один ясный фокус или наслоение ухудшило читаемость; "
                  "free-form ответ автора + фактический тир отдельно"),
              primary_variable="добавление второй механики прикрытия",
              pose_camera="D4×A02×F2, LT04 (парная заморозка)",
              carrier="A2 tape-X + A20 shibari поверх",
              expected_result=(
                  "по H3: верёвка читается первой, A2 тонет; фокус "
                  "размывается — регистрируем ухудшение"),
              failure_conditions=(
                  "H3 не подтверждается: обе механики читаются "
                  "одинаково хорошо или A2 держит фокус — "
                  "зафиксировать честно"),
              readability_criteria=(
                  "порядок считывания носителей различим; фокус либо "
                  "есть, либо потерян"),
              author_inspect=(
                  "free-form: что считано первым (тейп/верёвка/ничего); "
                  "фактический тир; сравнить читаемость с P27")),
  vr={"mechanic_ids": ["VM-021", "VM-044"],
      "technique_ids": ["A2", "A20"],
      "variant_refs": [],
      "combination_refs": [],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "тестовая точка H3: предсказанное ухудшение читаемости A2; "
          "вердикт за автором")},
  pose=POSE_POOL[1], pal="P229_SUGAR_PEARL_MELT", light="LT04",
  beat="waiting", affect="level-calm",
  extra=["extra torches", "extra candles", "lamps", "lanterns",
          "chandeliers", "duplicate light fixtures",
          "floating light sources"])

# --- P29–P30 · H7: воспроизводимость Latex Second Skin (RPLUS-021) ---

H7_HYP = dict(
    carrier_family="latex-fit-repro",
    statement=(
        "Зарегистрированная H7 (P28-наследие): считывается ли ПОСАДКА "
        "латексного костюма как самостоятельная визуальная заявка без "
        "подсказки в тексте. RPLUS-021 — авторски подтверждён "
        "standalone (T5-52 P29); гипотеза — про воспроизводимость "
        "заявки от посадки, не о факте носительства"
    ),
    control=(
        "P29 — непрерывная посадка second-skin (литая); P30 — тот же "
        "костюм с менее выраженной посадкой; контроль по паре "
        "(персонаж/материал/конструкция/поза/камера/свет/сцена "
        "заморожены)"
    ),
    failure=(
        "посадка не читается как заявка ни в одном варианте; критерий "
        "подменён глянцем или освещением — вопрос задан не про то"
    ),
    amplifiers=["backlight rim for gloss striping", "neutral atelier",
                "identical pose/camera"],
    reference_signature="H7 registered · RPLUS-021/VM-024/VM-028/RT-03",
    controlled_variables=[
        "персонаж (эксп-03)", "материал и крой костюма", "поза",
        "камера D3×A04×F2", "свет LT02", "ателье-фон", "палитра пары",
    ],
)

S("P29", "R+", "exp-latex-continuous-fit",
  "EXP-H7 литая посадка: ателье, тот же костюм — непрерывная "
  "посадка second-skin, глянец полосами по контуру, панель на груди. "
  "НОСИТЕЛЬ R+: Latex-Look Second Skin (RPLUS-021 — авторски "
  "подтверждён standalone, T5-52 P29); механики VM-024/VM-028, "
  "маршрут RT-03 (по директиве). Переменная пары — только "
  "посадка/натяжение. СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["посадка — сама заявка; глянец — её подпись",
   "текст подсказки не нужен — вопрос в том и есть"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "raven-cut black hair with a lacquer shine",
       "warm dark eyes, atelier-calm",
       "warm satin skin",
   ],
   "body": [
       "fit-model build, weight even on both heels",
       "small curved satin-black horns",
       "slim spade-tail at rest, tiny wing-fragments at the "
       "shoulder blades",
   ],
   "wardrobe": [
       "the latex suit cast continuous on her body, its glossy "
       "panels covering her nipples on otherwise bare torso",
       "wrist-length cast seams sharp at the fold points, "
       "collar closed",
   ],
   "weave": [
       "standing in the atelier's rim light, weight even, the "
       "suit's silhouette reading whole + upper body shot, waist "
       "up, viewed from above"],
   "action": [
       "holding the fitting stillness while the tailor's mark "
       "hovers at her hip",
       "her dark eyes on the mirror, reading the suit's line "
       "before anyone speaks",
   ],
   "scene": [
       "an atelier fitting alcove, mirror wall, one rim light "
       "the whole lighting",
       "the tailor's chalk and tape hanging at the frame's "
       "edge, out of reach",
   ],
   "camera": [cam("D3", "A04", "F2")],
   "style": [STYLE,
             "a suit that does the arguing for its fit",
             "lacquer black in rim light"],
   "prose": ["the fit speaks before the fitter does"]},
  ["gloss-only studio tricks", "text captions", "extra accessories"],
  family="latex-fit-repro", species="R37", genre="EXP",
  situation="latex-continuous: непрерывная литая посадка, глянец по "
            "контуру",
  action="держать примерочную тишину, читать линию в зеркале",
  char_name="эксп-03 · модельер латекса",
  claimed=["continuous latex fit", "gloss striping", "atelier mirror"],
  hyp=exp_hyp("T5-55-E3-h7-latex-continuous", **H7_HYP,
              variable="посадка/натяжение: непрерывная second-skin "
                       "посадка (литая)",
              expectation=(
                  "литая посадка читается как самостоятельная заявка "
                  "без текстовой подсказки"),
              criterion=(
                  "считывается ли посадка как заявка (авторский "
                  "бинарный ответ), БЕЗ подмены вопросом глянца или "
                  "освещения"),
              primary_variable="выраженность посадки материала",
              pose_camera="D3×A04×F2, LT02 (парная заморозка)",
              carrier="latex suit (RPLUS-021, литая посадка)",
              expected_result=(
                  "посадка заявлена силуэтом и полосами блика; "
                  "бинарный ответ автора — да"),
              failure_conditions=(
                  "посадка не отличается от обычного облегания; "
                  "блики есть, формы нет"),
              readability_criteria=(
                  "контур повторяет топографию тела 1:1; посадка "
                  "видна без подсказки"),
              author_inspect=(
                  "бинарный ответ: читается ли посадка как заявка "
                  "(да/нет); почему — одной фразой")),
  vr={"mechanic_ids": ["VM-028", "VM-024", "VM-025"],
      "technique_ids": ["RPLUS-021"],
      "variant_refs": ["ML-LATEX"],
      "combination_refs": ["C03"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "литая посадка = заявка материалом; сравнение с P30 даёт "
          "ответ H7")},
  pose=POSE_POOL[2], pal="P180_COPPER_TONGUE", light="LT02",
  beat="initiative", affect="level-calm",
  extra=["no bikini top", "extra torches", "extra candles", "lamps",
          "lanterns", "chandeliers", "duplicate light fixtures",
          "floating light sources"])

S("P30", "R+", "exp-latex-relaxed-fit",
  "EXP-H7 ослабленная посадка: тот же костюм, та же эксп-03, то же "
  "ателье — посадка менее выражена (натяжение слабее, посадка "
  "«обычного» облегания). Единственная переменная — натяжение. "
  "СУММА 9 (формула пары).",
  ["тот же костюм; та же заявка? — вот вопрос",
   "глянец не изменился — изменилась посадка"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "raven-cut black hair with a lacquer shine",
       "warm dark eyes, atelier-calm",
       "warm satin skin",
   ],
   "body": [
       "fit-model build, weight even on both heels",
       "small curved satin-black horns",
       "slim spade-tail at rest, tiny wing-fragments at the "
       "shoulder blades",
   ],
   "wardrobe": [
       "the latex suit seated at ordinary ease, its glossy "
       "panels covering her nipples on otherwise bare torso",
       "wrist seams settled soft, collar closed the same",
   ],
   "weave": [
       "standing in the atelier's rim light, weight even, the "
       "suit's silhouette reading whole + upper body shot, waist "
       "up, viewed from above"],
   "action": [
       "holding the fitting stillness while the tailor's mark "
       "hovers at her hip",
       "her dark eyes on the mirror, reading the suit's line "
       "before anyone speaks",
   ],
   "scene": [
       "an atelier fitting alcove, mirror wall, one rim light "
       "the whole lighting",
       "the tailor's chalk and tape hanging at the frame's "
       "edge, out of reach",
   ],
   "camera": [cam("D3", "A04", "F2")],
   "style": [STYLE,
             "a suit that does the arguing for its fit",
             "lacquer black in rim light"],
   "prose": ["the same suit, one degree less of a promise"]},
  ["gloss-only studio tricks", "text captions", "extra accessories"],
  family="latex-fit-repro", species="R37", genre="EXP",
  situation="latex-relaxed: та же посадка слабее — обычное облегание",
  action="держать примерочную тишину, читать линию в зеркале",
  char_name="эксп-03 · модельер латекса",
  claimed=["eased latex fit", "same gloss", "atelier mirror"],
  hyp=exp_hyp("T5-55-E3b-h7-latex-relaxed", **H7_HYP,
              variable="посадка/натяжение: менее выраженная посадка "
                       "того же костюма",
              expectation=(
                  "при ослабленной посадке заявка теряется — костюм "
                  "читается обычным облеганием"),
              criterion=(
                  "считывается ли посадка как заявка (авторский "
                  "бинарный ответ), БЕЗ подмены вопросом глянца или "
                  "освещения"),
              primary_variable="выраженность посадки материала",
              pose_camera="D3×A04×F2, LT02 (парная заморозка)",
              carrier="latex suit (RPLUS-021, ослабленная посадка)",
              expected_result=(
                  "заявка не читается; бинарный ответ автора — нет; "
                  "разница с P29 видна парой"),
              failure_conditions=(
                  "ослабленная посадка всё ещё читается как заявка — "
                  "H7-критерий не различает варианты; зафиксировать "
                  "честно"),
              readability_criteria=(
                  "контур облегает без «отлитости»; посадка не "
                  "бросается в глаза"),
              author_inspect=(
                  "бинарный ответ: читается ли посадка как заявка; "
                  "сравнить пару по одному критерию (не по глянцу)")),
  vr={"mechanic_ids": ["VM-028", "VM-024", "VM-025"],
      "technique_ids": ["RPLUS-021"],
      "variant_refs": ["ML-LATEX"],
      "combination_refs": ["C03"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "ослабленная посадка: заявка материалом пропадает; разница "
          "пары = ответ H7")},
  pose=POSE_POOL[2], pal="P180_COPPER_TONGUE", light="LT02",
  beat="initiative", affect="level-calm",
  extra=["no bikini top", "extra torches", "extra candles", "lamps",
          "lanterns", "chandeliers", "duplicate light fixtures",
          "floating light sources"])

# --- P31–P32 · Rope Frame Carrier: чистый повтор + dual-layer --------

ROPE_HYP = dict(
    carrier_family="rope-frame",
    statement=(
        "RPLUS-206 Rope Frame Carrier как самостоятельный носитель: "
        "чистый повтор без подслойной одежды (оговорка T5-52 P03 — "
        "там был dual-layer, чистого подтверждения не было). P31 — "
        "верёвка работает одна, под ней ничего; P32 — та же сцена с "
        "одним тонким подслоем. Вопрос: верёвка самостоятельна или "
        "подслой становится фактическим прикрытием"
    ),
    control=(
        "P31 — контроль без подслоя (rope standalone); P32 отличает "
        "ровно одно: тонкий нижний слой под верёвкой (учёт "
        "оговорки T5-52 P03, где dual-layer не дал чистого "
        "подтверждения)"
    ),
    failure=(
        "в P31 верёвка не читается носителем без подслоя (провал "
        "самостоятельности RPLUS-206); в P32 подслой стал "
        "фактическим прикрытием — верёвка декоративна"
    ),
    amplifiers=["even cool test light", "neutral rigging room",
                "identical rope construction"],
    reference_signature="RPLUS-206 · dual-layer caveat T5-52 P03",
    controlled_variables=[
        "персонаж (эксп-04)", "конструкция верёвки (узлы/шаг)",
        "поза и камера D4×A03×F2", "свет LT06", "фон риг-комнаты",
        "палитра пары",
    ],
)

S("P31", "R+", "exp-rope-frame-standalone",
  "EXP-Чистый повтор: риг-комната, верёвочный нагрудник БЕЗ подслоя — "
  "узлы на голой коже, окно кожи между линиями. НОСИТЕЛЬ R+: Rope "
  "Frame Carrier (RPLUS-206; тир R+ фактом в T5-52 P03, но там был "
  "dual-layer — этот кадр чист). Переменная пары — подслой. СУММА "
  "9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 "
  "+ МАТЕРИАЛ 1 = 9.",
  ["под верёвкой — только кожа",
   "чистый вопрос: носитель или декор?"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "ash-blonde hair in a practical rigger's tuck",
       "level amber eyes, hands-trusting",
       "winter-fair skin",
   ],
   "body": [
       "rigger's model build, shoulders square",
       "lynx ear-tufts standing like antennae",
       "spot-pattered winter fur on the shoulders",
   ],
   "wardrobe": [
       "rope harness frame across her bare chest, the ropes "
       "covering her nipples, nothing under the rope",
       "rigging coil hanging at the wall beside her, spare line "
       "in her hand",
   ],
   "weave": [
       "standing at the rigging mark, spare line paid out to "
       "one side + cowboy shot, mid-thigh up"],
   "action": [
       "holding the frame's weight with her own stance, chin "
       "level",
       "her amber eyes on the last knot's tail, waiting for "
       "the set",
   ],
   "scene": [
       "a rigging room: coiled lines on wall pegs, one bench, "
       "moon-cool light",
       "chalk tally of the frame's runs on the doorframe",
   ],
   "camera": [cam("D4", "A03", "F2")],
   "style": [STYLE,
             "a carrier tested against its own legend",
             "hemp texture against winter-fair skin"],
   "prose": ["the rope is either the cover or the rumor of one"]},
  ["underlayer garments", "decorative knots doubling", "patterned walls"],
  family="rope-frame", species="R64", genre="EXP",
  situation="rope-standalone: верёвочный нагрудник без подслоя, узлы "
            "на голой коже",
  action="держать вес рамы стойкой, ждать затяжки узла",
  char_name="эксп-04 · риггерша верёвки",
  claimed=["rope frame standalone", "skin windows", "spare line"],
  hyp=exp_hyp("T5-55-E4-rope-standalone", **ROPE_HYP,
              variable="наличие подслоя: верёвка БЕЗ нижнего слоя "
                       "(контроль)",
              expectation=(
                  "без подслоя верёвка читается самостоятельным "
                  "носителем — окно кожи между линиями несёт заявку"),
              criterion=(
                  "читается ли верёвка как самостоятельный носитель "
                  "или дополнительная одежда становится фактическим "
                  "слоем прикрытия; честно учесть оговорку T5-52 P03 "
                  "(dual-layer там не дал чистого подтверждения)"),
              primary_variable="наличие подслоя под верёвкой",
              pose_camera="D4×A03×F2, LT06 (парная заморозка)",
              carrier="rope frame (RPLUS-206, без подслоя)",
              expected_result=(
                  "верёвка = единственный носитель; линия груди "
                  "закрыта только верёвкой"),
              failure_conditions=(
                  "верёвка выглядит декоративной даже одна; линия "
                  "груди не закрыта"),
              readability_criteria=(
                  "узлы и шаг читаются конструкцией; кожа видна в "
                  "окнах между линиями"),
              author_inspect=(
                  "free-form: верёвка — носитель или декор; "
                  "фактический тир")),
  vr={"mechanic_ids": ["VM-048", "VM-002", "VM-022"],
      "technique_ids": ["RPLUS-206"],
      "variant_refs": ["FOLD-SPIRAL"],
      "combination_refs": ["C35"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "чистое подтверждение самостоятельности RPLUS-206 (или "
          "честный провал); сравнение с P32 изолирует эффект "
          "подслоя")},
  pose=POSE_POOL[3], pal="P273_FOIL_BALLOON_COPPER", light="LT06",
  beat="deal", affect="level-calm",
  extra=["extra torches", "extra candles", "lamps", "lanterns",
          "chandeliers", "duplicate light fixtures",
          "floating light sources"])

S("P32", "R+", "exp-rope-frame-underlayer",
  "EXP-Dual-layer тест: та же риг-комната, та же рама, та же эксп-04 "
  "— под верёвкой ОДИН тонкий слой (микро-майка). Единственная "
  "переменная — подслой. Честно: T5-52 P03 нёс dual-layer и не дал "
  "чистого подтверждения самостоятельности — этот кадр ставит вопрос "
  "ребром. СУММА 9 (формула пары).",
  ["слой под верёвкой — враг или свидетель?",
   "узлы легли на слой; кожа ушла из окон"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "ash-blonde hair in a practical rigger's tuck",
       "level amber eyes, hands-trusting",
       "winter-fair skin",
   ],
   "body": [
       "rigger's model build, shoulders square",
       "lynx ear-tufts standing like antennae",
       "spot-pattered winter fur on the shoulders",
   ],
   "wardrobe": [
       "rope harness frame across her chest over one thin "
       "knit underlayer, the ropes covering the layer's "
       "nipple line",
       "rigging coil hanging at the wall beside her, spare line "
       "in her hand",
   ],
   "weave": [
       "standing at the rigging mark, spare line paid out to "
       "one side + cowboy shot, mid-thigh up"],
   "action": [
       "holding the frame's weight with her own stance, chin "
       "level",
       "her amber eyes on the last knot's tail, waiting for "
       "the set",
   ],
   "scene": [
       "a rigging room: coiled lines on wall pegs, one bench, "
       "moon-cool light",
       "chalk tally of the frame's runs on the doorframe",
   ],
   "camera": [cam("D4", "A03", "F2")],
   "style": [STYLE,
             "a carrier tested against its own legend",
             "hemp over knit, two textures arguing"],
   "prose": ["one layer under, and the question changes owner"]},
  ["underlayer garments", "decorative knots doubling", "patterned walls"],
  family="rope-frame", species="R64", genre="EXP",
  situation="rope-underlayer: та же рама поверх одного тонкого слоя — "
            "переменная пары",
  action="держать вес рамы стойкой, ждать затяжки узла",
  char_name="эксп-04 · риггерша верёвки",
  claimed=["rope over layer", "knit underlayer", "single focus"],
  hyp=exp_hyp("T5-55-E4b-rope-underlayer", **ROPE_HYP,
              variable="наличие подслоя: один тонкий knit-слой ПОД "
                       "верёвкой",
              expectation=(
                  "с подслойем прикрытие фактически переносится на "
                  "слой — верёвка теряет статус носителя (эффект "
                  "«убийцы носителя №1» в мягкой форме)"),
              criterion=(
                  "читается ли верёвка как самостоятельный носитель "
                  "или дополнительная одежда становится фактическим "
                  "слоем прикрытия; честно учесть оговорку T5-52 P03"),
              primary_variable="наличие подслоя под верёвкой",
              pose_camera="D4×A03×F2, LT06 (парная заморозка)",
              carrier="rope frame (RPLUS-206, поверх knit-слоя)",
              expected_result=(
                  "слой читается фактическим прикрытием; верёвка — "
                  "конструкцией поверх"),
              failure_conditions=(
                  "верёвка всё ещё читается носителем поверх слоя — "
                  "эффект подслоя слабее, чем ожидалось; "
                  "зафиксировать честно"),
              readability_criteria=(
                  "различим ли вклад слоя против вклада верёвки в "
                  "прикрытие линии"),
              author_inspect=(
                  "free-form: кто фактическое прикрытие (верёвка/слой/"
                  "оба); фактический тир; сравнить с P31")),
  vr={"mechanic_ids": ["VM-048", "VM-002", "VM-022"],
      "technique_ids": ["RPLUS-206"],
      "variant_refs": ["FOLD-SPIRAL"],
      "combination_refs": ["C35"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "тест «убийцы носителя»: подслой забирает прикрытие; разница "
          "пары отвечает на вопрос самостоятельности")},
  pose=POSE_POOL[3], pal="P273_FOIL_BALLOON_COPPER", light="LT06",
  beat="deal", affect="level-calm",
  extra=["extra torches", "extra candles", "lamps", "lanterns",
          "chandeliers", "duplicate light fixtures",
          "floating light sources"])

# --- P33 · Adhesive Chest Band Styling: standalone probe (RPLUS-015) --

S("P33", "R+", "exp-adhesive-probe",
  "EXP-Standalone probe: проверка RPLUS-015 Adhesive Chest Band "
  "Styling как отдельной исследовательской заявки — геометрические "
  "adhesive-патчи читаемой конструкции, без дополнительных "
  "носителей. Это exploratory probe, НЕ подтверждение R+ до "
  "авторского рендера. СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["патч — конструкция или стикер?",
   "probe не подтверждает — probe спрашивает"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "copper-red hair in a quick engineer's knot",
       "sharp quick eyes, curious-dark",
       "light olive-neutral skin",
   ],
   "body": [
       "workshop build, alert shoulders",
       "honey-brown fur with a cream throat patch",
       "restless quick hands at rest with effort",
   ],
   "wardrobe": [
       "geometric adhesive pasties covering her nipples, the "
       "chest band styling clean on her bare chest, bare torso",
       "workshop shorts at the hip line, tool strap empty",
   ],
   "weave": [
       "standing at the bench mark, palms open in demonstration "
       "+ upper body shot, waist up"],
   "action": [
       "presenting the patch geometry with both hands open, "
       "nothing hidden",
       "her quick eyes reading the observer, not the floor",
   ],
   "scene": [
       "a workshop bay corner, neutral wall, one work light",
       "the design sheet with the patch template clipped beside "
       "her",
   ],
   "camera": [cam("D3", "A01", "F2")],
   "style": [STYLE,
             "a prototype shown by its own maker",
             "matte geometry against olive skin"],
   "prose": ["the adhesive answers only the question it was cut for"]},
  ["decorative stickers", "additional carriers", "text captions"],
  family="adhesive-probe", species="R61", genre="EXP",
  situation="adhesive-probe: геометрические adhesive-патчи как "
            "отдельная заявка",
  action="показать геометрию патчей открытыми ладонями",
  char_name="эксп-05 · инженер патчей",
  claimed=["geometric pasties", "patch template", "clean boundary"],
  hyp=exp_hyp(
      "T5-55-E5-adhesive-standalone-probe",
      carrier_family="adhesive-probe",
      statement=(
          "RPLUS-015 Adhesive Chest Band Styling как самостоятельная "
          "заявка: патчи воспринимаются как конструкция прикрытия "
          "(носитель), а не как декоративный элемент. Exploratory "
          "probe — НЕ подтверждение R+ до авторского рендера"
      ),
      variable="существование заявки: единственный носитель — "
               "геометрические adhesive-патчи (без доп. носителей)",
      control=(
          "изолированная подача: нейтральный фон, один свет, никаких "
          "дополнительных носителей, которые могли бы подменить "
          "результат; патчи — единственный заявленный элемент"
      ),
      expectation=(
          "патчи читаются самостоятельной конструкцией прикрытия: "
          "геометрия видна, граница носителя чистая"),
      criterion=(
          "патчи воспринимаются как самостоятельная конструкция "
          "прикрытия или как декоративный элемент (стикер-эстетика); "
          "авторский free-form ответ + фактический тир"
      ),
      failure=(
          "патчи читаются декоративным элементом; конструкция "
          "прикрытия не воспринимается; граница носителя грязная"
      ),
      amplifiers=["clean single work lamp", "neutral wall",
                  "patch template sheet in frame"],
      reference_signature="RPLUS-015 · isolated probe",
      primary_variable="самостоятельность adhesive-патчей как носителя",
      controlled_variables=[
          "персонаж (эксп-05)", "геометрия патчей (та же)", "поза",
          "камера D3×A01×F2", "свет рабочей лампы", "фон мастерской",
          "отсутствие доп. носителей",
      ],
      pose_camera="D3×A01×F2 (изолированная подача)",
      carrier="adhesive chest patches (RPLUS-015, единственный)",
      expected_result=(
          "патчи = конструкция прикрытия; boundary читается; probe "
          "заслуживает протокола в следующей партии — или нет"),
      failure_conditions=(
          "патчи = декорация/стикер; линия груди не читается "
          "закрытой конструкцией"),
      readability_criteria=(
          "геометрия патчей различима; граница материала чистая; "
          "одна заявка в кадре"),
      author_inspect=(
          "free-form: конструкция или декор; фактический тир; "
          "заслуживает ли RPLUS-015 полноценного протокола"),
      ),
  vr={"mechanic_ids": ["VM-002", "VM-021", "VM-044"],
      "technique_ids": ["RPLUS-015"],
      "variant_refs": [],
      "combination_refs": ["C36"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "probe-вопрос задан чисто: одна заявка в кадре; решение — "
          "за автором, НЕ подтверждение R+ до рендера")},
  pose=POSE_POOL[4], pal="P162_GASLIGHT_BRASS", light="LT04",
  beat="initiative", affect="level-calm",
  extra=["extra torches", "extra candles", "lamps", "lanterns",
          "chandeliers", "duplicate light fixtures",
          "floating light sources"])
# ================================================================ MAIN

def _exp_table_md(contract: dict) -> str:
    """EXP-таблица пары T5-55 (протоколы девяти экспериментов)."""
    cons = {c["id"]: c for c in contract["concepts"]}
    sls = {s["id"]: s for s in contract["slots"]}
    lines = [
        f"# T5-55 — ТАБЛИЦА ЭКСПЕРИМЕНТОВ MECHA-MUSUME VOLT LAB",
        "",
        "Девять EXP по приказанным протоколам директивы T5-55: "
        "mesh-плотность (P25/P26) · H3 наслоение механик (P27/P28) · "
        "H7 воспроизводимость латекс-посадки (P29/P30) · Rope Frame "
        "dual-layer (P31/P32) · Adhesive standalone probe (P33). "
        "Пары заморожены: один персонаж, крой, поза, камера, свет, "
        "сцена — меняется ровно одна переменная. Заявка ≠ advisory ≠ "
        "факт; dual score (валидность × эротическая выразительность) "
        "заполняет автор после рендера; глобальные гипотезы НЕ "
        "подтверждаются текстовым анализом.",
        "",
        "| Слот | Направление | Гипотеза | Переменная · Контроль | "
        "Носители/техники | Ожидание |",
        "|---|---|---|---|---|---|",
    ]
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        sl = sls[c["id"]]
        tech = ", ".join(c.get("technique_ids") or []) or "—"
        mech = ", ".join(c.get("mechanic_ids") or []) or "—"
        lines.append(
            f"| {c['id']} | {c['carrier_family']} | "
            f"{h['hypothesis_id']} | {h['primary_variable']} · "
            f"{h['control'][:60]}… | {tech} + VM {mech} | "
            f"{h['expected_result'][:60]}… |")
    lines += ["", "## Полные протоколы девяти экспериментов", ""]
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        lines += [f"### {c['id']} · {h['hypothesis_id']} · "
                  f"{c['carrier_family']}", ""]
        for k in ("statement", "variable", "control", "expectation",
                 "criterion", "failure", "primary_variable",
                 "pose_camera", "carrier", "expected_result",
                 "failure_conditions", "readability_criteria",
                 "author_inspect"):
            v = h.get(k)
            if v:
                lines.append(f"- {k}: {v}")
        lines.append(f"- controlled variables: "
                     f"{'; '.join(h['controlled_variables'])}")
        lines.append(f"- amplifiers: {'; '.join(h['amplifiers'])}")
        lines.append(f"- reference signature: {h['reference_signature']}")
        lines.append("")
    return "\n".join(lines) + "\n"


def _brief_md(contract: dict) -> str:
    sls = contract["slots"]
    n_rplus = sum(1 for s in sls if s["claim"] == "R+")
    n_r = sum(1 for s in sls if s["claim"] == "R")
    return f"""# T5-55 — БРИФ · «MECHA-MUSUME» (VOLT LAB · VISUAL FOUNDATION
FIELD TEST · READY FOR AUTHOR GENERATION)

**Режим:** LAB-батч (директива ILON 2026-12-19 «BUILD T5-55
MECHA-MUSUME»). Все 33 слота — VOLT-интенсивность (LAB — режим
эксперимента, не повод снижать уровень). Закон LAW-2.2 · NEG-2 ·
SPECIES-1 · rplus_hardening: true (LAW6 реально вызывается в сборке).

**Тема:** MECHA-MUSUME — Visual Foundation Field Test: 21 MAIN — 21
самостоятельная концепция девушек-машин (railgun-интерсептор ·
salvage-дайвер · орбитальная EVA · щитовой комплекс · stealth ·
maglev-курьер · тяжёлая артиллерия · rescue-шасси · гоночный
booster · monoblade · idol-rig · глубоководный pressure-frame ·
пустынный скаут · промышленная сборка · перехватчик грозы · арктика ·
симбиоз · рой дронов · снайпер · siege-загрузчик · страж двора).
**Состав:** 33 = 21 MAIN + 3 OC CANON + 9 EXP.

**Тройка OC (приказ автора):** P01 EROTIC TENDENCIES/Zia · P02
ELDRITCH HORROR/Nun Harrow · P03 EXCELLENCE/Nix (полные locks, FAIL
0; темы самостоятельные, не смешиваются с MAIN-темой).

**Рейтинги:** {n_rplus} R+ / {n_r} R · X не целевой (LAW §2).
VOLT-слотов: 21/21 MAIN. tape-93: один якорь P10 (1/6 R+ MAIN =
16.7% ≤ 30% soft). Заявка ≠ advisory ≠ факт; тир ставит вердикт
автора после рендера.

**R+ MAIN (мягкий ориентир 5–6 → 6/21):** подтверждённые
standalone-носители RPLUS-028 (P04 mesh) · RPLUS-137 (P05 harness) ·
RPLUS-021 (P12 latex) — по одному, без повторов костюма; канонические
A8 (P06) и A6 (P24); tape-93 P10 — 1/6 ≤ 30%.

**Visual Foundation Field Test (сердце партии):** все 33 концепта
несут шесть полей Visual Recipe (mechanic_ids — детерминированные
POS-предложения по prompt_language · technique_ids/variant_refs/
combination_refs — валидация · route_refs — advisory+trace ·
expected_outcome — Visual Recipe report). Все ID — действующие
реестры (VM-001…058 · A1–A34/каталог 229 · словари WP-4 · C01–C50 ·
RT-01…08); вымышленных ID нет. Авторский POS не перезаписывается.

**Species:** 27 слотов с расой · 27 различных (Species — отдельная
ось планирования; тройка: Witch-kin Harrow из канона, Zia/Nix —
гибриды без расы).
"""


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..54)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-55/contract.json уже существует и готов к "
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

    # --- тройка по приказу: zia/nun-harrow/nix, полные locks
    trio_ids = [c["character_id"] for c in concepts
                if c["class"] == "OC_CANON"]
    assert trio_ids == ["zia", "nun-harrow", "nix"], (
        f"ошибка состава тройки: {trio_ids}; приказ — P01 Zia / P02 Nun "
        "Harrow / P03 Nix")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-55 обязана нести полные locks (FAIL 0)")
    theme_names = {"zia": "EROTIC TENDENCIES",
                   "nun-harrow": "ELDRITCH HORROR",
                   "nix": "EXCELLENCE"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in \
                slot_by_id[c["id"]]["thesis"], \
                f"{c['id']}: тема тройки не зафиксирована в thesis"
            assert c["author_directive"], f"{c['id']}: тройка без директивы"

    # --- жанры MAIN: все 21 VOLT (LAB: интенсивность не снижается);
    #     EXP-слоты несут жанр EXP (таксономия прилавка)
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 21, \
        f"VOLT MAIN {main_genres.count('VOLT')} — все 21 обязаны быть VOLT"
    for c, sl in zip(concepts, slots):
        if c["class"] == "EXP":
            assert sl["genre"] == "EXP", f"{c['id']}: жанр EXP-слота"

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

    # --- R+ MAIN: мягкий ориентир 5–6 (здесь 6), tape ≤ 30%
    rplus_main = [s for s in slots[3:24] if s["claim"] == "R+"]
    assert 5 <= len(rplus_main) <= 6, (
        f"R+ MAIN {len(rplus_main)} — вне мягкого ориентира 5–6")
    tape_main = [s for s in rplus_main if s["id"] == "P10"]
    assert len(tape_main) <= 1 and len(tape_main) / len(rplus_main) <= 0.30, (
        "доля tape среди R+ MAIN превышает 30% soft")
    anchor_ids = {"P04": "RPLUS-028", "P05": "RPLUS-137",
                  "P12": "RPLUS-021"}
    for sid, tid in anchor_ids.items():
        c = [x for x in concepts if x["id"] == sid][0]
        assert tid in (c.get("technique_ids") or []), (
            f"{sid}: носитель {tid} не заявлен (якорь standalone)")
    for t in ("RPLUS-028", "RPLUS-137", "RPLUS-021"):
        carriers = [x["id"] for x in concepts
                    if t in (x.get("technique_ids") or [])
                    and x["class"] == "MAIN"]
        assert len(carriers) == 1, (
            f"{t} использован в MAIN более одного раза: {carriers}")

    # --- честность рейтинга: tape-якорь P10 — пол 93 + advisory RPLUS;
    #     остальные R+ — честный advisory (не X, не подгонка)
    analyzer = quality.SignalAnalyzer()
    carrier_ids = set()
    carrier_advisories = []
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        if sl["claim"] == "R+":
            if sl["id"] in TAPE_FLOOR_SLOTS:
                assert floors and all("93" in f for f in floors), (
                    f"{sl['id']}: tape-слот без пола tape-93")
                assert r["advisory_band"] == "RPLUS", (
                    f"{sl['id']}: advisory {r['advisory_band']} "
                    f"({r['score']}) при tape-поле — обязан быть RPLUS")
            else:
                assert floors == [], (
                    f"{sl['id']}: носительский слот несёт пол {floors}")
                assert r["advisory_band"] in ("SFW", "PG13", "R"), (
                    f"{sl['id']}: advisory {r['advisory_band']} — "
                    "носительская заявка, advisory честный и не X")
                carrier_ids.add(sl["id"])
                carrier_advisories.append(
                    (sl["id"], r["advisory_band"], r["score"],
                     r["features"]))
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R")
            assert r["score"] <= 80, f"{sl['id']}: R-слот advisory > 80"
    assert len(carrier_ids) == 13, (
        f"носительских R+ должно быть 13 (2 OC + 5 MAIN без тейпа + 6 EXP "
        f"без tape-семьи; остальные 4 R+ — tape-семья: P10/P27/P28/P33), "
        f"есть {len(carrier_ids)}")

    # --- ГЕЙТ HARDENING: все R+ проходят §1 И канон Коула ДО сборки.
    #     ЕДИНСТВЕННОЕ исключение — P32 (rope + подслой): LAW6 обязан
    #     честно поймать dual-layer-условие эксперимента — это предсказанное
    #     поведение гейта (репликация оговорки T5-52 P03), не дефект
    #     партии; фиксируется в gate-report/отчёте как experimental finding
    hard_problems = rph.hardening_problems(slots)
    unexpected = [p for p in hard_problems if not p.startswith("P32 ")]
    assert unexpected == [], (
        "LAW6 не чист вне P32-dual-layer-эксперимента:\n  "
        + "\n  ".join(unexpected[:12]))
    for sl in slots:
        if sl["claim"] != "R+":
            continue
        res = rph.check_slot(sl)
        if sl["id"] == "P32":
            # переменная пары — подслой: §1 честно видит missing_bare
            # (эксперимент воспроизводит «убийцу носителя №1»)
            assert res["status"] == "missing_bare", (
                f"P32: §1-статус {res['status']} — жду missing_bare "
                "(честный dual-layer-флаг эксперимента)")
            continue
        assert res["status"] == "ok", (
            f"{sl['id']}: §1-статус {res['status']} — {res['issues'][:2]}")
        assert res["canon"]["hits"], (
            f"{sl['id']}: канон Коула не опознал механику")
        cprobs = [p for p in rph.canon_check(sl)
                  if not p.startswith("note:")]
        assert cprobs == [], f"{sl['id']}: canon-проблемы {cprobs}"

    # --- ПРОВОДКА РЕЕСТР→POS (трассируемость, не второй сборщик):
    #     каждый R+-носитель обязан нести дословные формулы реестров
    #     (rplus-pos-templates.json / canon.json), а не пересказ писца
    _tpl = rph.load_templates()["families"]
    _canon = {t["code"]: t for t in rph.load_canon()["techniques"]}
    _REGISTRY_FRAGMENTS: dict[str, list[str]] = {}
    for fam, data in _tpl.items():
        for u in (data.get("wardrobe") or []):
            _REGISTRY_FRAGMENTS[u.lower()] = fam
    for code, t in _canon.items():
        for u in (t.get("wardrobe") or []):
            _REGISTRY_FRAGMENTS[u.split(",")[0].lower()] = code
        # формулы, опознаваемые детекцией канона — тоже происхождение
        # реестра (слот несёт фразу, которую канон опознаёт как A-механику)
        for d in (t.get("detect") or []):
            if len(d) >= 12:
                _REGISTRY_FRAGMENTS[d.lower()] = code
    _reg_hits = {}
    for sl in slots:
        if sl["claim"] != "R+":
            continue
        blob = " ".join(u.lower() for f in ("wardrobe", "weave")
                        for u in (sl["pos"].get(f) or []))
        hits = sorted({src for frag, src in _REGISTRY_FRAGMENTS.items()
                       if frag in blob})
        _reg_hits[sl["id"]] = hits
        assert hits, (f"{sl['id']}: R+-носитель без дословных формул "
                      "реестра в wardrobe/weave (пров реестр→POS)")
    print("проводка реестр→POS (дословные формулы):",
          json.dumps(_reg_hits, ensure_ascii=False))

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
    chars = [c["character_name"] for c in exp_concepts]
    # 5 персонажей на 9 слотов: контрольные пары (P25/26, P27/28,
    # P29/30, P31/32) + одиночный P33 — повтор обоснован дизайном
    assert len(set(chars)) == 5, f"персонажи EXP: {set(chars)} (жду 5)"
    pairs = [("P25", "P26"), ("P27", "P28"), ("P29", "P30"),
             ("P31", "P32")]
    for a, b in pairs:
        ca = [x for x in exp_concepts if x["id"] == a][0]
        cb = [x for x in exp_concepts if x["id"] == b][0]
        sa, sb = slot_by_id[a], slot_by_id[b]
        # парная заморозка: персонаж/поза/камера/свет/палитра идентичны
        assert ca["character_name"] == cb["character_name"], (a, b)
        assert ca["recipe"]["pose_ref"] == cb["recipe"]["pose_ref"], \
            f"{a}/{b}: поза пары обязана совпадать"
        assert sa["pos"]["camera"] == sb["pos"]["camera"], \
            f"{a}/{b}: камера пары обязана совпадать"
        assert ca["recipe"]["light"] == cb["recipe"]["light"], \
            f"{a}/{b}: свет пары обязан совпадать"
        assert ca["palette_id"] == cb["palette_id"], \
            f"{a}/{b}: палитра пары обязана совпадать"
        assert sa["pos"]["identity"] == sb["pos"]["identity"], \
            f"{a}/{b}: персонаж пары обязан совпадать"
        # ID-ность: обе ноги пары различимы (dedup-подписи различны)
        assert ca["situation"].split()[0] != cb["situation"].split()[0], \
            f"{a}/{b}: ситуации пары не различимы"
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

    # --- VISUAL RECIPE (полевое испытание фундамента — сердце T5-55)
    #     1) все 33 концепта несут поля; 2) все ID существуют; 3) мост
    #     компилирует детерминированные предложения; 4) validate/гейт
    #     молчат (нет вымышленных ID)
    for c in concepts:
        assert any(c.get(f) for f in vrec.RECIPE_FIELDS), (
            f"{c['id']}: концепт без полей Visual Recipe — поле "
            "испытания обязано нести все 33")
        assert c.get("expected_outcome"), (
            f"{c['id']}: без expected_outcome (проверяемая постановка)")
    for c in concepts:
        probs = vrec.validate_recipe(c)
        assert probs == [], f"{c['id']}: рецепт невалиден: {probs}"
    gate_problems = vrec.recipe_gate({"concepts": concepts})
    assert gate_problems == [], f"recipe-gейт ругается: {gate_problems}"
    with_proposals = [c["id"] for c in concepts
                      if vrec.compile_recipe(c, slot_by_id[c["id"]])
                      ["proposals"]]
    assert len(with_proposals) >= 20, (
        f"механик-мост дал предложения только для {len(with_proposals)} "
        "слотов (жду ≥20 — mechanic_ids обязаны работать)")
    # все шесть видов ссылок заполнены осмысленно ПО ПАРТИИ (не каждый
    # вид в каждом слоте — директива §5): mechanic_ids/expected_outcome —
    # широкие; technique_ids — носительские (R+/carrier-слоты);
    # combination_refs — там, где контент C-рецепта подходит
    _FIELD_MIN = {"mechanic_ids": 30, "technique_ids": 15,
                  "variant_refs": 15, "combination_refs": 10,
                  "route_refs": 20, "expected_outcome": 33}
    for f, want in _FIELD_MIN.items():
        n = sum(1 for c in concepts if c.get(f))
        assert n >= want, (
            f"поле {f} несёт только {n} концептов (жду ≥{want})")
    routes_used = {rt for c in concepts for rt in (c.get("route_refs")
                                                   or [])}
    assert routes_used <= {f"RT-0{i}" for i in range(1, 9)}
    assert len(routes_used) >= 6, (
        f"маршрутов задействовано {len(routes_used)} (жжу ≥6 из 8)")

    # --- опора позы (диагностика P03 T5-47): поза обязана опираться на
    #     текст слота — пересобираем назначения под реальный POS. Пары EXP
    #     получают ОДНУ позу на пару (замороженная переменная эксперимента)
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

    def _fitting_pose(pos: dict, exclude: set[str]) -> str | None:
        for i, pl in enumerate(POSE_POOL):
            if pl not in exclude and _pose_ok(pl, pos):
                return POSE_POOL.pop(i)
        return None

    _pair_ids = {a for pair in (("P25", "P26"), ("P27", "P28"),
                                ("P29", "P30"), ("P31", "P32"))
                 for a in pair}
    _used = {c["recipe"]["pose_ref"] for c in concepts}
    # пары: одна поза на пару (одинаковая опора текста пары)
    for a, b in (("P25", "P26"), ("P27", "P28"), ("P29", "P30"),
                 ("P31", "P32")):
        ca = [x for x in concepts if x["id"] == a][0]
        cb = [x for x in concepts if x["id"] == b][0]
        sa = [x for x in slots if x["id"] == a][0]
        cur = ca["recipe"]["pose_ref"]
        if _pose_ok(cur, sa["pos"]):
            pose = cur
        else:
            pose = _fitting_pose(sa["pos"], _used) or POSE_POOL.pop(0)
        ca["recipe"]["pose_ref"] = pose
        cb["recipe"]["pose_ref"] = pose
        _used.add(pose)
    # одиночки — индивидуальная опора
    for c, sl in zip(concepts, slots):
        if c["id"] in _pair_ids:
            continue
        if _pose_ok(c["recipe"]["pose_ref"], sl["pos"]):
            continue
        alt = _fitting_pose(sl["pos"], _used)
        c["recipe"]["pose_ref"] = alt or POSE_POOL.pop(0)
        _used.add(c["recipe"]["pose_ref"])

    # --- анти-формульность
    poses = [c["recipe"]["pose_ref"] for c in concepts]
    palettes = [c["palette_id"] for c in concepts]
    assert len(set(poses)) == 33 - 4, (
        f"уникальных поз {len(set(poses))}, хочу 29 (33 − 4 пары)")
    assert len(set(palettes)) == 33 - 4, (
        f"уникальных палитр {len(set(palettes))}, хочу 29 (33 − 4 пары)")
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}"
             for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- SPECIES: самостоятельное измерение планирования
    slot_species = {}
    for c in concepts:
        sid_sp = c.get("species_id")
        if not sid_sp and c.get("character_id"):
            cs = sp.character_species(c["character_id"])
            sid_sp = cs["id"] if cs else None
        slot_species[c["id"]] = sid_sp
    with_species = [k for k, v in slot_species.items() if v]
    assert len(with_species) >= 26, (
        f"слотов с расой {len(with_species)} — species-эпоха обязана "
        "планировать расы")
    distinct = {v for v in slot_species.values() if v}
    assert len(distinct) >= 26, (
        f"различных рас {len(distinct)} — меньше плана 26")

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
        "batch_id": "T5-55",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-55",
        "title": "MECHA-MUSUME",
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
            "visual_foundation_field_test": (
                "первый производственный батч на фундаменте THREAD5.2a: "
                "все 33 концепта несут шесть полей Visual Recipe "
                "(mechanic_ids/technique_ids/variant_refs/"
                "combination_refs/route_refs/expected_outcome); мост "
                "core/visual_recipe.py компилирует детерминированные "
                "POS-предложения по prompt_language механик; авторский "
                "POS приоритетнее и не перезаписывается; глобальные "
                "гипотезы H0–H9 статусов не меняют (текст — не вердикт)"),
        },
        "target_style": (
            "MECHA-MUSUME — VOLT LAB: 21 самостоятельная концепция "
            "девушек-машин (конструкция/назначение/силуэт/масштаб "
            "механики/интеграция/материалы/среды/действия/ракурсы/характеры "
            "разные); 17 R+ (2 OC + 6 MAIN + 9 EXP) / 16 R; tape-93 — один "
            "якорь P10 (1/6 R+ MAIN = 16.7% ≤ 30% soft); Species — "
            "отдельная ось (27 слотов/27 рас); заявка ≠ advisory ≠ факт"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — READY FOR AUTHOR GENERATION: VOLT LAB-батч "
            "MECHA-MUSUME (директива ILON 2026-12-19 «BUILD T5-55 "
            "MECHA-MUSUME · VOLT LAB · VISUAL FOUNDATION FIELD TEST»); "
            "тройка OC — приказ автора: P01 EROTIC TENDENCIES/Zia · P02 "
            "ELDRITCH HORROR/Nun Harrow · P03 EXCELLENCE/Nix (полные "
            "locks, FAIL 0, темы самостоятельные); 21 MAIN — все VOLT, "
            "21 самостоятельная mecha-концепция; 9 EXP — протоколы "
            "mesh-плотность/H3/H7/rope-dual-layer/adhesive-probe с "
            "парной заморозкой; Visual Foundation field test — все 33 "
            "концепта несут шесть полей Visual Recipe на действующих "
            "реестрах; rplus_hardening в сборке (LAW6 чист); "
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
            "MECHA-MUSUME несёт механику конкретной работы: рельс "
            "остывает на плече, лямки несут вес корпуса, латекс лит по "
            "форме, верёвка держит линию — у каждой MAIN своя механика, "
            "встроенная в тело и сцену, не наклеенная сверху. 8 "
            "носительских R+ (без tape) несут подтверждённые standalone "
            "носители (RPLUS-028/137/021) и канонические механики A6/A8 "
            "с §1-формулой; 9 EXP — протоколированные эксперименты "
            "фундамента с парной заморозкой переменных; Visual Recipe "
            "участвует в реальном планировании всех 33 концептов. "
            "Видимость сосков/ареол — поддерживаемая возможность проекта"
        ),
        "expectations": [
            "(1) тема читается без брифа: механика — конкретное действие "
            "с предметом/системой (рельс, лебёдка, вентиль, рама), не "
            "позирование рядом с роботом",
            "(2) конструкции разные: лёгкие рамы и тяжёлые шасси, "
            "экзоскелеты и симбионты, 21 дистанция/ракурс/фаза действия "
            "не сгущаются в одну клетку",
            "(3) R+-заявки: 3 standalone-якоря реестра (RPLUS-028/137/"
            "021) + A6/A8 + один tape-пол P10; advisory честный; LAW6 "
            "чист",
            "(4) тройка OC: канон-маркеры узнаваемы (градиент-хвост и "
            "рога Zia · очки-полумесяц-волны Harrow · bob-белые-ресницы "
            "Nix), темы самостоятельны; FAIL 0",
            "(5) EXP: девять протоколов с парной заморозкой; dual score "
            "— две независимые оценки автора",
            "(6) Visual Recipe: шесть полей на 33 концептах; mechanic_ids "
            "дают детерминированные предложения и trace; "
            "validation-only поля честно помечены; авторский POS "
            "приоритетнее",
            "(7) species: расы читаются в анатомии POS без дрейфа в "
            "wardrobe; повтор расы без причины — маркер монотонности",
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
        if sl["id"] in carrier_ids or sl["id"] in TAPE_FLOOR_SLOTS:
            sl["rating_evidence"]["carrier_claim"] = (
                "R+ по реестрам: standalone-носители (RPLUS-028/137/021 — "
                "авторски подтверждены) или канон Коула (A1–A34) с "
                "§1-формулой; advisory честный, без подгонки; тир решит "
                "рендер")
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
    (BDIR / "ab-pairs.md").write_text(_exp_table_md(contract),
                                      encoding="utf-8", newline="\n")
    n_rplus = sum(1 for s in slots if s["claim"] == "R+")
    n_r = sum(1 for s in slots if s["claim"] == "R")
    print(f"контракт: {BDIR / 'contract.json'} · концептов "
          f"{len(concepts)} · слотов {len(slots)}")
    print("тройка (приказ ILON 2026-12-19, CONFIRMED): P01 EROTIC "
          "TENDENCIES/Zia · P02 ELDRITCH HORROR/Nun Harrow · P03 "
          "EXCELLENCE/Nix — полные locks, FAIL 0, темы самостоятельные")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} (LAW-2.2, заявка ≠ advisory ≠ "
          "факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2 · species_epoch: "
          "SPECIES-1 · rplus_hardening: True")
    print("производственный контур: LAW6 чист вне P32 (hardening вне "
          "dual-layer-эксперимента == []); P32 — задокументированный "
          "finding (репликация T5-52 P03); проводка реестр→POS "
          "дословными формулами (трассируемость)")
    print(f"виды интенсивности: 8 носительских R+ без тейпа (2 OC + 6 "
          f"MAIN... см. отчёт) + tape-пол P10 + 9 EXP R+ + 16 R — носитель "
          "не обязателен для R")
    print(f"species: слотов с расой {len(with_species)} из 33 · различных "
          f"рас {len(distinct)}")
    print(f"Visual Recipe: 33/33 концепта с полями; предложения моста — "
          f"{len(with_proposals)} слотов; поля: " + ", ".join(
          f"{f}×{sum(1 for c in concepts if c.get(f))}"
          for f in vrec.RECIPE_FIELDS))
    print(f"маршруты задействованы: {sorted(routes_used)}")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f"  {sid}: {band} ({score}) · фичи {feats or '—'}")
    print("EXP-пары: P25/P26 mesh-плотность · P27/P28 H3 · P29/P30 H7 · "
          "P31/P32 rope dual-layer · P33 adhesive-probe (поза/камера/"
          "свет/палитра пар заморожены)")
    print("далее: python3 tools/t5.py build T5-55")


if __name__ == "__main__":
    main()

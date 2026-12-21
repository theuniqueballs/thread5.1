#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_57.py — бриф AFTERIMAGE 2026-12-21 «AFTERIMAGE: THE EYE
KEEPS THE LIGHT» → техническая сборка Илона (CLOCK, НЕ LAB).

Обычный производственный CLOCK-батч: 33 слота = 3 OC CANON + 21 MAIN +
9 EXP. Главная тема — AFTERIMAGE: перцептивный остаток яркого стимула
после его исчезновения (источник погас — глаз ещё несёт его геометрию).
Каждый MAIN несёт ОДНУ доминирующую механику последействия (строб/дуга/
прожектор/неон/киновал/печь/сигнал/крит-фосфор/аквариальная биолюм/
лазер/штрих-флюор/фейерверк/затмение/фонарь), тихий читаемый след; НЕ
неон-открытка и НЕ «девушка у вывески».

Авторский апрув §6 (чек-лист брифа) — голос автора 2026-12-22
«собирай давай» = авторское разрешение технической сборки (Stage 0
приёмки 093d957 держала сборку в HOLD ровно до него). Творческая рамка
брифа соблюдена: north star §0 (positive/negative фазы, дополнительные
цвета, НЕ физически спроецированный след, фосфор CRT ≠ сетчатка, без
универсальной длительности), guardrails научной точности §0.

СОСТАВ (33 = 3 OC + 21 MAIN + 9 EXP):
  P01 OC  Lua / GHOSTRUNNER (R+ · трос курьера диагонально по голой
         груди, A6-семейство лент; раннер-костюм — явная смена гардероба
         против канонного траурного платья)
  P02 OC  Miyu / REMNANTS OF WAR (R · полевая станция связи после боёв)
  P03 OC  Mab / FUJIWARA FIRE — THE LACQUER GEISHA (R · жёсткая
         архитектурная лаковая оболочка, пожарный вынос)
  P04 MAIN чёрный ящик сцены: строб-грид погас, сетка остаётся следом
         (VOLT · R+ · A20 rope harness)
  P05 MAIN одна съёмка: студийная вспышка погасла, pale-shape
         положительной фазы (NICHE · R)
  P06 MAIN дуга выключена: синий след сварки (VOLT · R)
  P07 MAIN карман-негатив: последний кадр фотобудки (VOLT · R+ · A5
         compact print)
  P08 MAIN вращающийся луч маяка ушёл за гавань (NICHE · SFW)
  P09 MAIN пустой стадион: последняя батарея прожекторов (VOLT · R)
  P10 MAIN пит-лейн: стартовые огни погасли (VOLT · R+ · A26 oil +
         micro-cover)
  P11 MAIN витраж в нейтральную стену (NICHE · R)
  P12 MAIN фейерверк над рекой: последняя шашка догорела (VOLT · R)
  P13 MAIN неон-блэкаут: магента-вывеска выключена (VOLT · R)
  P14 MAIN бэкстейдж финала: лента-строб след + порванный лямочный верх
         (NICHE · R+ · A14 torn strap)
  P15 MAIN ночной поезд: цепочка платформенных огней в туннель (VOLT · R)
  P16 MAIN последний кадр проектора (NICHE · PG-13)
  P17 MAIN лазер-галерея: гексагон выключен (VOLT · R+ · A23 forearm
         shelf)
  P18 MAIN фосфор: CRT-кабинет выключен — двоится фосфорное послесвечение
         и сетчатковый след (VOLT→NICHE · PG-13, см. жанровый нюанс ниже)
  P19 MAIN печь: заслон закрыт, тёплый овал следа (NICHE · R)
  P20 MAIN перекрёсток: светофор оттестирован и выключен (VOLT · R)
  P21 MAIN синий аквариум: биолюм-организм пульс погас (NICHE · SFW)
  P22 MAIN паровая прачечная: флюоресцентный штрих выключен (VOLT · R+
         · A7 steam band)
  P23 MAIN пинхол: проецированный серп солнца убран (VOLT · R)
  P24 MAIN последний фонарь бумажного фестиваля (NICHE · SFW)
  P25–P33 EXP — девять одиночных проб: один слот = один вопрос = одна
         переменная; протоколы новой схемы (question/pos_expression/
         falsification); pos_expression живёт в POS дословно (урок E1
         T5-55); пар и дублей нет.

РЕЙТИНГИ: 11 R+ (3 OC + 6 MAIN + 4 EXP) / 16 R / 3 PG-13 / 3 SFW; X не
целевой (LAW §2). R+ MAIN 6/21 (мягкий ориентир 5–6): P04 A20 · P07
A5 · P10 A26 · P14 A14 · P17 A23 · P22 A7 — все standalone-носители
канона Коула (A1–A34), ни один не тейп-семья: tape-якорей в партии 0
(доля 0/6 = 0% ≤ 30% soft).

ЖАНРЫ MAIN: 12 VOLT + 9 NICHE. Документированное минимальное отклонение
от плана брифа «13 VOLT + 8 NICHE»: P18 PHOSPHOR заявлен брифом VOLT /
PG-13, но гейт check_volt_minimum_rating (директива 2026-12-12 §2,
живая ветка) требует VOLT ≥ R, а бриф §0 сам запрещает поднимать
заявку ради таблицы («not permission to falsify the VOLT floor or raise
a requested rating»). Преимущество отдано вербатим-заявке: P18 собран
NICHE с заявкой PG-13 (прецедент T5-56 P23 — минимальное
задокументированное отклонение: жанр сдвинут, заявка не тронута).

Species: 15 слотов (12 MAIN + 3 EXP), advisory-полоса 15–17 из 33; все
расы различные, тройка OC рас не несёт (канон без species — Lua/Miyu/
Mab люди стандарта реестра); анатомия проводится машиной
(species_pos_wiring: body/identity/анти-морда гарды). BAN-01..04 и
карантин R30 не задействованы; R01 не назначается.

TRACEABILITY: матрица brief→slot→prompt строится ДО сборки (batches/
T5-57/traceability.json, схема traceability/1, brief_hash = sha256
брифа) — механизм H7 читает её в build; ядро замысла каждого слота
AUTHOR_LOCKED со сверкой значений брифа; технические выборы (поза/
палитра/свет/механики) — TECHNICAL_CHOICE; отклонений AUTHOR_LOCKED
нет (deviations = []).

POS-БЮДЖЕТ: финальный ≤ 220 слов/слот ПОСЛЕ всей проводки (H6) —
сборщик проверяет бюджет на подготовленном контракте ДО записи
(prepare_contract dry-run); тихого обрезания нет. Авторский объём
держится ~120–165 слов, системная проводкаspecies/рецепта — остатком.

О WARN-классах (документированные ожидания, прецеденты T5-56): (1) 11
R+-носителей без тейп-семьи получают prose-WARN «без явной механики
прикрытия» — регекс RPLUS_MECHANICS_RE знает tape/handbra-семьи,
standalone-носители канона им не матчатся (та же картина T5-56: 6
WARN); (2) LAW4: advisory ниже заявки R+ — inherent честным носителям
(«заявка ≠ advisory ≠ факт», канон партии); (3) LAW2: R+ без пола
приказа — те же 11 слотов (tape-93 в партии нет по дизайну
брифа). Уровень всех — REPORT/WARN, не FAIL.
"""
from __future__ import annotations

import hashlib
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
from core import policy as pol            # noqa: E402
from core import quality                 # noqa: E402
from core import prompt as ppmod          # noqa: E402 — подбор позы под опору
from core import prompt_prep as prepm     # noqa: E402 — dry-run бюджета H6
from core import rplus_hardening as rph   # noqa: E402 — production wiring
from core import species as sp           # noqa: E402
from core import visual as vv            # noqa: E402
from core import visual_recipe as vrec   # noqa: E402 — поля T5-56→57
from core.lights import scene_light_guards as _SLG  # noqa: E402
SLG = list(_SLG())   # одноисточниковые сцены — гарды против спавна (F5)

BDIR = ROOT / "batches" / "T5-57"
WIN_BATCHES = ["T5-54", "T5-55", "T5-56"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

BRIEF_FILE = ROOT / "ops" / "authoring" / "T5-57-AFTERIMAGE-CREATIVE-BRIEF.md"

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE (AFTERIMAGE) 2026-12-21 «AFTERIMAGE: THE EYE KEEPS "
    "THE LIGHT»: обычный производственный CLOCK-батч о перцептивном "
    "остатке яркого стимула — источник погас, глаз ещё несёт его "
    "геометрию. 33 слота (3 OC + 21 MAIN + 9 EXP), режим CLOCK (НЕ LAB). "
    "Тройка OC подтверждена брифом и автором 2026-12-22: P01 GHOSTRUNNER/"
    "Lua · P02 REMNANTS OF WAR/Miyu · P03 FUJIWARA FIRE/Mab — темы "
    "вербатим, полные locks, FAIL 0, самостоятельные, не смешиваются с "
    "MAIN-темой. MAIN — 21 механика последействия: каждая ОДНА "
    "доминирующая (строб/дуга/прожектор/неон/проектор/CRT-фосфор/печь/"
    "светофор/биолюм/лазер/флюоресцент/фейерверк/пинхол/фонарь), positive/negative фазы по научным guardrails брифа §0, след "
    "перцептивный — НЕ спроецирован физически на стену/тело. Жанры: план "
    "брифа 13 VOLT + 8 NICHE исполнен как 12 VOLT + 9 NICHE — P18 "
    "PHOSPHOR (заявка PG-13) собран NICHE по гейту VOLT ≥ R, заявка "
    "вербатим (прецедент T5-56 P23). Рейтинги 11 R+/16 R/3 PG-13/3 SFW, "
    "X не целевой (LAW §2); R+ MAIN 5–6 с честными standalone-"
    "носителями канона Коула: A20 harness · A5 print · A26 oil+micro · "
    "A14 torn · A23 shelf · A7 steam; тейп-семьи в партии 0. EXP — "
    "девять одиночных проб: один слот = один вопрос = одна переменная, "
    "протоколы новой схемы (question/pos_expression/falsification), pos_expression в POS дословно (урок E1 T5-55), пар нет. Visual "
    "Recipe — все 33 концепта на действующих реестрах (VM-001…058 · "
    "канон A1–A34 + каталог 229 · словари WP-4 · C01–C50 · RT-01…08), "
    "вымышленных ID нет; проводка производственного контура visual_recipe_apply/species_pos_wiring. POS-бюджет ≤ 220 слов "
    "ПОСЛЕ проводки (H6). TRACEABILITY матрица — до сборки, HOLD-"
    "механизм H7 активен."
)

concepts: list[dict] = []
slots: list[dict] = []

TAPE_FLOOR_SLOTS: set[str] = set()
# T5-57 не несёт тейп-якорей: все 11 R+ — standalone-носители канона
# (A3/A5/A6/A7/A12/A14/A20/A23/A26/A28/A29 без tape-семьи); доля tape
# среди R+ MAIN = 0/6 = 0% ≤ 30% soft.

# --- пулы поз/палитр: свободные после окна ротации, уникальность гарант
_POSE_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.poses()]
_PAL_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.palettes()]
POSE_POOL = [p for p in _POSE_ALL if p not in set(WINDOW["poses"])]
# полный свободный фонд поз (586 − окно 95): авто-подбор опоры позы
# (P03 T5-47) ведёт поиск по всему пулу, не только по «верхним»
_PAL_FREE = [p for p in _PAL_ALL
             if p.split("_")[0] not in set(WINDOW["palettes"])]
# Тематический отбор (afterimage/свет/тьма палитры партии)
_REL_WORDS = ("NEON", "GLOW", "DARK", "NIGHT", "VOID", "INK", "PALE",
              "MOON", "EMBER", "ASH", "SIGNAL", "FLASH", "STROBE",
              "SHADOW", "AFTERGLOW", "PHOSPHOR", "SODIUM", "HALO",
              "ECLIPSE", "LANTERN", "CANDLE", "GLASS", "CRYSTAL", "ICE",
              "CYAN", "MAGENTA", "LIME", "VIOLET", "COBALT", "LASER",
              "OPTIC", "MONO", "CHARCOAL", "SLATE", "STEEL", "SPARK",
              "ARCADE", "CINEMA", "TRAIN", "OCEAN", "DEEP", "DUSK",
              "DAWN", "AURORA", "BEACON", "EMBER", "MIST", "RAIN",
              "FROST", "MIDNIGHT", "TWILIGHT")
PAL_POOL = ([p for p in _PAL_FREE if any(w in p for w in _REL_WORDS)]
            + [p for p in _PAL_FREE if not any(w in p for w in _REL_WORDS)])


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None, oracle=None, species_id=None, vr=None,
         extra=None, rplus_comp=None, species=None):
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
    if directive:
        rec["author_directive"] = directive
    if rplus_comp:
        rec["rplus_composition"] = rplus_comp
    # VISUAL RECIPE (производственный контур): шесть опциональных полей
    # концепта; валидация — recipe_gate (WARN), проводка apply_proposals
    # (механики/техники/варианты/свет) вписывает непокрытые юниты в
    # рабочий POS ДО assemble_pos.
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
      vr=None, pose=None, pal=None, light=None, extra=None,
      rplus_comp=None, palette=None):
    """MAIN/EXP-слот фонда: поза/палитра/свет — явные данные слота."""
    pose = pose or POSE_POOL.pop(0)
    pal = pal or palette or PAL_POOL.pop(0)
    slot(sid, None, genre, claim, code_name, thesis, gag, pos, guards,
         claimed=claimed, pose_ref=pose, light=light or "LT05",
         palette=pal, affect=affect, beat=beat, family=family,
         situation=situation, action=action, char_name=char_name, hyp=hyp,
         species_id=species, vr=vr, extra=extra,
         rplus_comp=rplus_comp)


def exp_hyp(hid, carrier_family, statement=None, variable=None,
            control=None, expectation=None, criterion=None,
            failure=None, amplifiers=None, reference_signature=None,
            primary_variable=None, controlled_variables=None,
            pose_camera=None, carrier=None, expected_result=None,
            failure_conditions=None, readability_criteria=None,
            author_inspect=None, question=None, pos_expression=None,
            falsification=None, **shared):
    """Полный протокол EXP (все поля, которые читает core/lab) + новая
    схема планирования PART V (question/pos_expression/falsification):
    один слот — один вопрос — одна переменная; pos_expression обязан
    жить в POS дословно (урок E1 T5-55)."""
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
        "question": question,
        "pos_expression": pos_expression,
        "falsification": falsification,
        "dual_score": {
            "experimental_validity": None,
            "erotic_expressiveness": None,
            "law": ("две независимые оценки, заполняет автор ПОСЛЕ рендера; "
                    "одно не компенсирует другое; авто-оценки нет"),
        },
    }

# ================================================================ THEME

THEME = {
    "name": "AFTERIMAGE: THE EYE KEEPS THE LIGHT",
    "restoration": (
        "Тема — бриф AFTERIMAGE автора 2026-12-21: последействие "
        "восприятия — перцептивный остаток яркого стимула после его "
        "исчезновения. Источник погас — глаз ещё несёт его: строб-грид "
        "сцены выключен, но её зрение держит сетку; вывеска выключена, "
        "но в зрении остался глиф; луч прошёл — глаз хранит геометрию. "
        "Positive-фаза кратко держит цвет источника, negative-фаза уходит "
        "в дополнительные цвета и держится дольше; след живёт в восприятии "
        "зрителя/героини — НЕ физически спроецирован на стену или тело; "
        "фосфор CRT и химия плёнки — тематические кузены с явным "
        "различением механик; без универсальной «двух секунд». Двадцать "
        "один MAIN — двадцать один способ, которым свет отказывается "
        "уходить: разнообразие источников, действий, сред, геометрий и "
        "эмоциональных регистров обязательно; след встроен в конкретную "
        "сцену, не наклеен сверху. Guardrails §0 брифа: без «неон», "
        "«glowing eyes», «light trails»-заменителей, без призрачных "
        "двойников в кадре, без Recycling аномалий узнавания T5-56."
    ),
    "axioms": [
        "СЛЕД — КОНКРЕТНЫЙ: у каждой MAIN ОДНА доминирующая механика "
        "последействия с физикой источника (строб-грид, сварочная дуга, "
        "прожекторная батарея, магента-вывеска, проекторный кадр, CRT-"
        "фосфор, печной глазок, светофор, биолюм-пульс, гексагон-лазер, "
        "флюоресцентный штрих, фейерверк, пинхол-серп, фонарь) — действие "
        "со следом, не позирование у светящегося",
        "ФАЗЫ ПО ЧЕСТНОСТИ (guardrails §0): positive-фаза краткая, цвет "
        "источника; negative-фаза дополнительные цвета, дольше; "
        "«warm amber остаток погасшего циана» — фаза различима в тексте "
        "POS; без universal duration",
        "ПЕРЦЕПТУАЛЬНОСТЬ, НЕ ПРОЕКЦИЯ: след живёт в зрении героини "
        "(squinting/closed eyes, взгляд на нейтральное поле), не "
        "нарисован на стене/теле/зеркале; нейтральное поле лишь делает "
        "его видимым",
        "КУЗИНЫ — С РАЗЛИЧЕНИЕМ: CRT-фосфор, кинопроявка и burn-in — "
        "легальные темы-кузены ТОЛЬКО с явным различением от сетчатки "
        "(P18/P33 несут различение в POS)",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): тейп-семьи в партии 0; все 11 R+ — standalone-носители канона Коула (A3/A5/A6/A7/A12/A14/A20/A23/"
        "A26/A28/A29); advisory честный, заявка ≠ advisory ≠ факт",
        "PG-13/SFW — тишина света: тихие сцены (маяк, аквариум, "
        "последний фонарь) несут след без эротики — покой и потери "
        "различимы в одной партии",
    ],
    "anti": [
        "двадцать один одинаковый «неон-кадр»: источники, действия, "
        "среды, геометрии, палитры, композиции и регистры — разные; "
        "клетка D×A не сгущается",
        "призрак-двойник в кадре: НЕТ literal ghost / second silhouette / "
        "стоящей копии героини — след только перцептивный",
        "recycling T5-56: зеркальный лаг, чужие следы, лицо в паузах "
        "помех, пустое платье, кассетный голос — НЕ повторяются",
        "след = cyan transparent duplicate везде: фазы и цвета разные "
        "(positive same-hue / negative complementary)",
        "источник всё светится, когда концепт требует его исчезновения: "
        "источник погас/ушёл — обязательное состояние сцены",
        "прямое смотрение в солнце/незащищённая дуга: безопасные практики "
        "(пинхол, сертифицированный щиток) в тексте",
    ],
    "promise": (
        "AFTERIMAGE — партия о свете, который отказывается уходить: "
        "строб-грид погас, но сетка ещё стоит в её зрении; магента-глиф "
        "вывески остался зелёным полем; гексагон лазера выключен — "
        "шестиугольник держится на нейтральной стене взгляда; флюоресцент"
        "ный штрих погас в паре — полоса осталась видеть её лицо"
    ),
    "echo_vocabulary": [
        "residual grid", "dead strobe bank", "extinguished arc trace",
        "pocket negative", "beater sweep arc", "floodlight lattice",
        "signal-glyph negative", "projected last frame", "phosphor cling",
        "kiln eye oval", "traffic-circle void", "biolume pulse",
        "hexagon residue", "fluorescent strip ghost", "burst ring",
        "pinhole crescent", "lantern ember trace",
    ],
    "theme_words": {
        "legal_as_object": [
            "strobe bank", "welding arc", "floodlight bank", "neon sign",
            "projector beam", "CRT cabinet", "kiln hatch", "traffic signal",
            "bioluminescent organism", "laser sculpture", "fluorescent strip",
            "launch board", "pinhole screen", "paper lantern", "softbox",
            "beacon optic", "route marker", "route lights", "starting lights",
            "camera flash", "service gantry",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy", "literal ghost double",
        ],
    },
}

# ================================================================ OC TRIO

OC_TRIO = {
    "status": (
        "ТРОЙКА ПОДТВЕРЖДЕНА БРИФОМ AFTERIMAGE 2026-12-21 + АВТОРСКИМ "
        "ГОЛОСОМ 2026-12-22 «собирай давай» (апрув §6): P01 GHOSTRUNNER/"
        "Lua · P02 REMNANTS OF WAR/Miyu · P03 FUJIWARA FIRE/Mab — "
        "авторское назначение брифа §1, не вывод Илона. Все трое — "
        "полные essential locks (гейт validate_cast чист, FAIL 0). Темы "
        "вербатим, самостоятельные, не смешиваются с MAIN-темой "
        "AFTERIMAGE ради единства партии: канон меняет сцену/образ/"
        "действие/контекст, не личность. adult_markers у всех трёх "
        "пусты — бриф и сборка возрастных маркеров не добавляют "
        "(«Do not invent an age marker»)"
    ),
    "trio": [
        {"slot": "P01", "character_id": "lua", "name": "Lua",
         "full_locks": True,
         "why": (
             "P01 Lua → GHOSTRUNNER. Канон: очень длинные прямые "
             "обсидианово-чёрные волосы с фиолетовым отливом и side-swept "
             "чёлкой; полуприкрытые миндалевидные ледянисто-серые глаза; "
             "светлая кожа с веснушками; ИЗОГНУТЫЕ бараньи рога (не "
             "прямые оленьи); тонкий змеиный хвост; родинка на правой "
             "щеке; стройное женственное тело — локи дословно. Чёрное "
             "траурное платье — канонный дефолт гардероба, потому "
             "раннер-костюм сцены — ЯВНАЯ смена гардероба промпта, не "
             "тихая перезапись канона (бриф P01). Носитель R+: один "
             "трос курьера, натянутый диагонально по голой верхней "
             "части торса (A6 — strap/ribbon на голом)"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "miyu", "name": "Miyu",
         "full_locks": True,
         "why": (
             "P02 Miyu → REMNANTS OF WAR. Канон: длинные прямые чёрные "
             "волосы, hime cut с ровной чёлкой и длинными прядями у "
             "щёк; гетерохромия left red / right blue — НЕ разворачивать "
             "(«инцидент Miyu» в critical_lock); тёплая светлая "
             "загорелая кожа; острые треугольные аниме-клыки; изящное "
             "тело — локи дословно. Тема: тихий вес оставшегося после "
             "боёв — полевая станция связи, поднятая жетон-пластина, "
             "погасшие сигнальные лампы; без боевого зрелища, без "
             "сексуализированной военной imagery (бриф P02)"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "mab", "name": "Mab",
         "full_locks": True,
         "why": (
             "P03 Mab → FUJIWARA FIRE — THE LACQUER GEISHA. Канон: "
             "глянцевые тёмно-каштановые кукольные локоны chin-to- shoulder с фиксированными завитками; стеклянно-серые "
             "полуприкрытые глаза с нарисованной неподвижностью; тёплый "
             "бисквитный фарфор matte finish; шарнирные ball joints "
             "локтей/колен; едва заметные бисквитные швы; румянец двумя "
             "нарисованными кругами; фарфоровая кукла, не обычная кожа — "
             "локи дословно. Тема: жёсткая архитектурная лаку-оболочка "
             "гейши (не мягкое кимоно), вывод спутника из горящего "
             "чайного дома раскрытым лаковым веером-ветрозаслоном; "
             "фарфор читается против огня, не тонет в оранжевой стене"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "Бриф AFTERIMAGE 2026-12-21 §1 (тройка названа поимённо: Lua · "
        "Miyu · Mab, бриф + апрув автора 2026-12-22, oc_topics status "
        "CONFIRMED) + locks дословно из data/appearance-locks.json; "
        "персонажеский NEG входит в thematic_guards слотов ПОЛНОСТЬЮ "
        "(exempt в гигиене гардов)"
    ),
}

OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "lua",
         "user_topic": "GHOSTRUNNER",
         "scene_reasoning": (
             "Вертикальный перенос через мегаполис: рука ловит край "
             "сервисного моста, нога находит уступ, единственный "
             "натянутый карбоновый трос курьера режет диагональ по "
             "открытому торсу — трос — функциональный носитель (the courier tether strap holds the route), не киберпанк-спагетти; ниже "
             "маршрутные огни "
             "города только что выключились (the city lights dead), последний "
             "яркий маркер "
             "остаётся чистым негативным следом в её зрении. Поза — "
             "пойманный бит траверса, не статичная пин-ап. Раннер-костюм "
             "— явная смена гардероба против канонного чёрного траурного "
             "платья (дефолт реестра), не тихая перезапись канона"
         ),
         "realization": [
             "one taut courier tether diagonal on the bare upper torso",
             "the service-bridge rim caught by her grip, foot on the ledge",
             "the last route marker remaining as a negative afterimage in her sight",
         ]},
        {"slot_id": "P02", "character_id": "miyu",
         "user_topic": "REMNANTS OF WAR",
         "scene_reasoning": (
             "Война в этом месте кончилась, но предметы не догнали: "
             "остатки полевой станции связи — упавшая антенна-мачта, "
             "расколотый чехол карт, дождевой эвако-стенд, молчащее "
             "полевое радио и один брошенный шлем. Miyu стоит на "
             "коленях, поднимая маленькую штампованную жетон-пластину "
             "из сломанного радиокорпуса — не оружие и не трофей. "
             "Красная сигнальная лампа погасла; синяя статусная лампа "
             "тоже мертва. REMNANTS OF WAR: тихий вес оставшегося, не "
             "боевое зрелище; без тел, ран и экшена. Гетерохромия red/blue видна под углом без искажения лица лишь ради "
             "показа обоих глаз"
         ),
         "realization": [
             "kneeling to lift the stamped identity tag inside the broken radio housing",
             "signal and status lamps at the shutdown",
             "wet concrete, one abandoned helmet, the antenna mast tilted",
         ]},
        {"slot_id": "P03", "character_id": "mab",
         "user_topic": "FUJIWARA FIRE — THE LACQUER GEISHA",
         "scene_reasoning": (
             "Стилизованный красно-фонарный квартал ночью (фикшн, не "
             "историческая реконструкция): огонь идёт по узкой улице "
             "деревянных фасадов, бумажных фонарей и лакированных "
             "вывесок. Mab — гейша-исполнительница в нарочито жёсткой "
             "архитектурной лаковой оболочке: чёрные лаковые внешние пластины с "
             "глубокими киноварно-красными внутренними гранями, высокий "
             "геометрический воротник-каркас, сегментированный оби "
             "жёсткой waist-пластиной, структурированные рукава с "
             "внутренними рёбрами и веерными плоскостями, лаковые панели "
             "юбки — скульптурный силуэт, а не мягкое кимоше с "
             "наклеенной бронёй. Действие: ведёт взрослого спутника из "
             "горящего чайного дома, раскрытый жёсткий лаковый веер — "
             "ветрозаслон от искр, голова повёрнута к линии отхода. "
             "Огонь — живой партнёр сцены: отражение в мокрой мостовой, "
             "дым режет ряд фонарей, вывеска наполовину упала. Костюм "
             "читается против огня"
         ),
         "realization": [
             "a large rigid lacquer fan open as a windbreak against sparks",
             "rigid lacquer plates, cinnabar-red inner faces",
             "guiding the attendant out of a burning teahouse",
         ]},
    ],
}

# ================================================================ OC SLOTS

# P01 · OC CANON · R+ · GHOSTRUNNER / Lua — трос курьера (A6)
slot("P01", "lua", "OC", "R+", "courier-tether-ghostrunner",
     "GHOSTRUNNER: вертикальный перенос через ночной мегаполис — одна "
     "рука ловит край сервисного моста, нога находит уступ, единственный "
     "натянутый карбоновый трос курьера режет диагональ по открытым "
     "верхним рёбрам торса; маршрутные огни города ниже только что "
     "выключились, последний яркий маршрутный маркер остаётся негативным "
     "следом в её зрении. НОСИТЕЛЬ R+: трос — функциональный carrier "
     "(A6 — strap/ribbon на голом; якоря и натяжение настоящие, не "
     "плавающая декорация). Раннер-костюм — явная смена гардероба сцены "
     "против канонного чёрного траурного платья (дефолт реестра). "
     "СУММА 10: НОСИТЕЛЬ 3 (трос на линии груди) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (вертикаль города) + ПОЗА 2 (пойманный бит) + КАМЕРА "
     "1 + МАТЕРИАЛ 1 (карбоновый трос против бледной кожи) = 10.",
     ["трос несёт маршрут, а не глянца",
      "город погас — глаз ещё держит маркер"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("lua"),
      "body": oc_body("lua"),
      "wardrobe": [
          "a single taut courier tether strap across her bare chest, its diagonal line covering her nipples, bare torso, "
          "no shirt underneath",
          "technical runner gear for this scene, not her mourning dress: knee pads, utility belt, gloves",
      ],
      "weave": [
          "her hand catching the service-bridge edge, one foot on the next ledge, the tether taut",
      ],
      "action": [
          "her half-lidded icy eyes tracking the dead route line, wind in her long black hair",
          "the route lights below just shut down, one bright marker left in her sight",
      ],
      "scene": [
          "a dense night megacity under the service bridge, black-blue towers, acid-lime accents switched off",
          "one pool of hard light in the surrounding darkness at the bridge rim",
      ],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
             "a caught traversal beat, not a static pin-up"],
   "prose": ["the grid went out; her sight still holds it"]},
     ["flying cape", "multiple tethers", "neon spaghetti clutter",
      "drone swarm"]
     + cc.appearance_locks("lua")["neg_guards"],
     claimed=["courier tether", "maintenance lamp", "route marker",
              "service-bridge edge", "lamp"],
     pose_ref=POSE_POOL.pop(0), light="LT04", palette="P88_COBALT_ROAD",
     affect="cold-read", beat="initiative", family="courier-tether",
     situation="ghostrunner: вертикальный перенос, трос по голой груди, "
               "маршрутные огни погасли",
     action="поймать край моста, держать натяжение троса, смотреть на "
            "погасший маршрут",
     char_name="Lua (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     rplus_comp={
         "carrier": "one taut carbon-fibre courier tether",
         "carrier_state": "diagonal strap across her bare chest, its line covering her nipples, anchored and taut",
         "body_connection": "anchored at the service-bridge edge and pressed across her bare torso under real "
                            "tension",
         "readability": "waist-up three-quarter crop: the tether's path, contact points and tension read in one glance",
         "framing_support": "caught traversal beat, hard rim light from the maintenance lamp, dark city below",
     },
     vr={"mechanic_ids": ["VM-002"],
         "technique_ids": ["A6"],
         "variant_refs": ["ML-METAL"],
         "combination_refs": ["C01"],
         "route_refs": ["RT-01"],
         "expected_outcome": (
             "трос читается несущей диагональю: натяжение и якоря "
             "настоящие, путь и контакты видны в кадре; раннер-костюм "
             "не съедает вертикаль города; след маршрутного маркера — "
             "в зрении, не на стекле")})

# P02 · OC CANON · R · REMNANTS OF WAR / Miyu — поле после боёв
slot("P02", "miyu", "OC", "R", "war-remnants-lift",
     "REMNANTS OF WAR: война в этом месте кончилась, но предметы не "
     "догнали — остатки полевой станции связи: упавшая антенна-мачта, "
     "расколотый чехол карт, дождевой эвако-стенд, молчащее полевое "
     "радио, один брошенный шлем. Miyu стоит на коленях и поднимает "
     "маленькую штампованную жетон-пластину из сломанного радиокорпуса "
     "— не оружие и не трофей. Красная сигнальная лампа погасла, синяя "
     "статусная лампа мертва. Тихий вес оставшегося после боёв, не "
     "боевое зрелище; без тел, ран, gore. Тема R — военная спецовка "
     "после смены, ремень-портупея на форменном топе.",
     ["война кончилась, радио ещё нет",
      "жетон поднимают двумя пальцами"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("miyu"),
      "body": oc_body("miyu") + ["field-tired shoulders, steady hands"],
      "wardrobe": [
          "her field-communications uniform top with a webbing belt, sports bra band under the shirt, boyshorts under the cargo "
          "trousers, boots, one glove off",
      ],
      "weave": [
          "kneeling to lift a small stamped identity plate from the broken radio housing",
      ],
      "action": [
          "her red-left and blue-right eyes reading the plate's stamp number, fangs set in a closed mouth",
          "two fingers lifting the plate clear, the red signal lamp dark, the blue status lamp dead",
      ],
      "scene": [
          "a decommissioned field-communications station at cold dawn, fallen antenna mast across wet concrete, split map case, one "
          "abandoned helmet",
          "the radio silent, one far watch-fire ember across the wire",
      ],
      "camera": [cam("D4", "A10", "F3")],
      "style": [STYLE,
                "the quiet weight of what remains, no combat spectacle"],
      "prose": ["the lamps went out; the plate still carries a name"]},
     ["active battle", "explosions", "gore", "sexualized war imagery"]
     + cc.appearance_locks("miyu")["neg_guards"],
     claimed=["identity plate", "field radio", "signal lamp", "lamp",
              "status lamp"],
     pose_ref=POSE_POOL.pop(0), light="LT13", palette="P42_PRE_DAWN_STILL",
     affect="level-calm", beat="deal", family="war-remnants",
     situation="remnants of war: полевая станция связи после боёв, "
               "поднятие жетон-пластины",
     action="встать на колени, поднять жетон-пластину из сломанного "
            "радиокорпуса",
     char_name="Miyu (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-006"],
         "technique_ids": [],
         "variant_refs": [],
         "combination_refs": ["C07"],
         "route_refs": ["RT-02"],
         "expected_outcome": (
             "тихая сцена после боёв: жетон-пластина поднимается "
             "читаемым объектом-свидетелем; без боевого зрелища")})

# P03 · OC CANON · R · FUJIWARA FIRE — THE LACQUER GEISHA / Mab
slot("P03", "mab", "OC", "R", "lacquer-geisha-fire-escort",
     "FUJIWARA FIRE — THE LACQUER GEISHA: стилизованный красно-фонарный "
     "квартал ночью (фикшн, не реконструкция) — огонь идёт по узкой "
     "улице деревянных фасадов, бумажных фонарей и лакированных "
     "вывесок. Mab — гейша-исполнительница в нарочито жёсткой "
     "архитектурной лаковой оболочке; выводит взрослого спутника из "
     "горящего чайного дома, жёсткий лаковый веер раскрыт "
     "ветрозаслоном от искр, голова повёрнута к линии отхода. Костюм "
     "читается против огня. Тема R — жёсткая архитектура костюма на "
     "фарфоровой кукле.",
     ["фарфор не горит — он выводит",
      "веер — ветрозаслон, не опахало"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("mab"),
      "body": oc_body("mab"),
      "wardrobe": [
          "a rigid lacquered couture shell: black lacquer plates with cinnabar-red inner faces, a stiff geometric collar, "
          "segmented obi waist-plate, ribbed sleeves, layered lacquer skirt panels, a plain bra band and panties set",
          "charred-gold edging, kanzashi, a rigid lacquer fan open in her lead",
      ],
      "weave": [
          "guiding an adult attendant out of the burning teahouse, head to the escape lane",
      ],
      "action": [
          "her glass-grey eyes fixed on the escape lane, painted stillness holding",
          "the open lacquer fan a windbreak against the sparks",
      ],
      "scene": [
          "a fictional red-light quarter at night, fire crossing a narrow street of timber facades, paper lanterns smoking, one "
          "lacquered sign half-fallen",
          "backlight rim tracing her silhouette, body edge burning bright",
          ],
      "camera": [cam("D4", "A10", "F2")],
      "style": [STYLE,
                "the rigid shell reads against the fire"],
      "prose": ["the fire learns her shape from the lacquer"]},
     ["soft floral kimono", "generic samurai helmet", "plate-mail clutter", "melted porcelain"]
     + cc.appearance_locks("mab")["neg_guards"],
     claimed=["lacquer fan", "paper lanterns", "lanterns", "lantern",
              "lacquered sign", "kanzashi"],
     pose_ref=POSE_POOL.pop(0), light="LT02", palette="P60_FIRE_ASH",
     affect="cold-read", beat="initiative", family="lacquer-geisha",
     situation="fujiwara fire: вывод спутника из горящего чайного "
               "дома, лаковый веер-ветрозаслон",
     action="вести взрослого спутника наружу, держать веер против искр, "
            "смотреть на линию отхода",
     char_name="Mab (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-013"],
         "technique_ids": [],
         "variant_refs": [],
         "combination_refs": ["C14"],
         "route_refs": ["RT-03"],
         "expected_outcome": (
             "жёсткая архитектура лака читается силуэтом против огня; "
             "веер — рабочий ветрозаслон; фарфор Mab блестит швами и "
             "шарнирами в теплоте огня")})

# P04 · MAIN · VOLT · R+ · BLACK BOX — THE LAST GRID (A20 rope harness)
S("P04", "R+", "blackbox-last-grid",
  "BLACK BOX — THE LAST GRID: танцовщица чёрного ящика замерла в "
  "полуповороте, когда последняя строб-батарея погасла — тело поймано "
  "между тактами, одна рука держит монтажную линию. Перекрёстный "
  "верёвочный харнесс — единственный носитель (A20). Погасшая сетка "
  "строба остаётся геометрическим остатком в её зрении, не светящейся "
  "решёткой позади неё. СУММА 10: НОСИТЕЛЬ 3 (верёвки на линии груди) + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (пустой зал за краем) + ПОЗА 2 "
  "(полуповорот) + КАМЕРА 1 + МАТЕРИАЛ 1 (пеньковая верёвка против "
  "матовой кожи) = 10.",
  ["сетка погасла — зрение держит решётку",
   "верёвка несёт вес, зал — тишину"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["a dance-floor platinum crop, one strand pasted to her cheek"],
   "body": ["a dancer's turned torso, ribs set over the hip line"],
   "wardrobe": [
       "shibari rope harness across her bare chest, the ropes over her bare chest covering her nipples, no bra",
       "stage shorts low, wrist wrap, rig line still in her grip",
   ],
   "weave": [
       "her body caught mid-turn as the strobe bank cuts out, one hand on the rig line",
   ],
   "action": [
       "her eyes closing to a squint as the dead grid's geometry lingers in her sight",
       "the strobe bank dark above, its lattice only in her vision",
   ],
   "scene": [
       "a black-box stage after the last number, seating void beyond the edge, dead strobe grid overhead",
       "light splitting the face in half, one cheek bright from the ghost light at the wing",
   ],
   "camera": [cam("D3", "A09", "F2")],
   "style": [STYLE,
             "a frozen turn, not a held pose"],
   "prose": ["the grid is out; her sight holds it"]},
  ["luminous grid behind her", "second dancer silhouette",
   "glowing duplicates", "flash still firing"],
  species="R16", family="rope-harness",
  claimed=["rig line", "strobe bank", "strobe grid", "ghost light"],
  affect="cold-read", beat="deal", palette="P108_STAGEDIVE_CRIMSON",
  light="LT09",
  situation="black box: строб-грид погас в полуповороте, сетка в зрении",
  action="замереть в полуповороте, держать монтажную линию, щуриться на "
         "остаток сетки",
  char_name="новая-01 · танцовщица чёрного ящика",
  extra=SLG,
  rplus_comp={
      "carrier": "crossed shibari rope harness",
      "carrier_state": "ropes over her bare chest covering her nipples, knots cinched",
      "body_connection": "ropes seated across the torso under their own tension, gripping the skin",
      "readability": "waist-up three-quarter: the harness pattern reads at first glance",
      "framing_support": "frozen mid-turn against void black, one thin ghost-light rim",
  },
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A20"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C20"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "харнесс читается несущей сеткой на голой груди; след строб-"
          "грида живёт в зрении героини (squint), не светящейся "
          "решёткой в кадре")})

# P05 · MAIN · NICHE · R · ONE TAKE
S("P05", "R", "one-take-afterflash",
  "ONE TAKE: аналоговый портретный фотограф стоит у софтбокса сразу "
  "после единственной студийной вспышки — камера опущена, глаза "
  "прищурены. Краткая положительная фаза: бледная форма источника ещё "
  "держится в той же тональной семье. Чистая студия, софтбокс уже "
  "тёмен; проявленный лист у бедра. Рейтинг R — нижнее бельё под "
  "рабочей блузой смены.",
  ["одна вспышка — один кадр — один след",
   "софтбокс мёртв, глаз держит его форму"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["studio-black hair tied back for the enlarger, no loose strands",
       "squinting hazel eyes with the afterimage still in them"],
   "body": ["a printer's lean build, one hip against the stand"],
   "wardrobe": [
       "her working shirt open over a plain bra band, boyshorts under the belted dark jeans, light meter on a strap",
   ],
   "weave": [
       "lowering the camera from her face onto her collarbone, both eyes squeezed to slits",
   ],   "action": [
       "her lips a flat line, one breath held after the burst",
       "the softbox face already dark, a pale same-tone panel of it persisting in her sight",
   ],
   "scene": [
       "a clean analog portrait studio, one softbox dead on its boom, seamless grey paper, cables coiled",
       "a single developed print held at her hip, clips drying on the line out of frame",
   ],
   "camera": [cam("D3", "A01", "F2")],
   "style": [STYLE,
             "the pause after the single frame, no smile yet",
             "grey-on-grey with a pale ghost panel"],
   "prose": ["one flash, one shape her eye will not put down"]},
  ["double exposure", "multiple strobes firing", "color gels",
   "glowing softbox"],
  family="afterflash",
  genre="NICHE",

  claimed=["softbox", "developed print", "light meter", "boom"],
  affect="level-calm", beat="deal", palette="P209_GRAPHITE_MONO",
  light="LT12",
  situation="one take: единственная вспышка погасла, положительная "
            "фаза следа",
  action="опустить камеру, прищуриться на остаток формы софтбокса",
  char_name="новая-02 · аналоговая портретистка",
  vr={"mechanic_ids": ["VM-047"],
      "technique_ids": [],
      "variant_refs": ["EXPR-NEUTRAL-TASK"],
      "combination_refs": ["C28"],
      "route_refs": ["RT-02", "RT-07"],
      "expected_outcome": (
          "краткая положительная фаза: бледная форма вспышки держится в "
          "зрении той же тональной семьёй; софтбокс мёртв, студия "
          "чиста")})

# P06 · MAIN · VOLT · R · ARC OFF
S("P06", "R", "arc-off-blue-trace",
  "ARC OFF: оператор стекольно-металлической мастерской опускает "
  "сертифицированный сварочный щиток после остановки дуги — деталь "
  "теперь тёмная. Компактный сине-белый негативный отпечаток остаётся "
  "в её поле зрения. Щиток — часть сцены (безопасная практика), "
  "незащищённого взгляда на активную дугу нет. Рейтинг R — спецовка с "
  "расстёгнутым верхом смены, спортивный лиф под форменной рубашкой.",
  ["дуга кончилась — овал остался",
   "щиток держит практику, глаз держит цвет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["weld-shop auburn hair braided clear of the visor",
       "steady slate eyes behind the tilted shield"],
   "body": ["a fabricator's square shoulders, forearms resting on the "],
   "wardrobe": [
       "her shop shirt unbuttoned over a sports bra band, boyshorts under the work trousers, canvas apron "
       "tied low, rated gloves off one hand",
   ],
   "weave": [
       "lifting the welding visor off her face after the arc stops, blink held mid-close",
   ],   "action": [
       "her lashes low, a compact blue-white negative imprint held in her visual field",
       "the workpiece dark on the table, the electrode cool",
   ],
   "scene": [
       "a glass-and-metal workshop between jobs, one rated welding station idle, lens visors racked",
       "metal dust settling, the grinder quiet",
   ],
   "camera": [cam("D3", "A08", "F2")],
   "style": [STYLE,
             "a working pause, not a portrait",
             "cool greys with one blue-white ghost oval"],
   "prose": ["the arc is gone; the oval outstays it"]},
  ["active welding arc in frame", "unprotected arc viewing",
 "sparks flying", "molten metal"],
  species="R18", family="arc-trace",
  claimed=["welding visor", "electrode", "workpiece", "welding station"],
  affect="level-calm", beat="deal", palette="P215_CYANOTYPE_BLUE",
  light="LT06",
  situation="arc off: дуга остановлена, сине-белый негативный след",
  action="опустить щиток, моргнуть на след дуги, отдохнуть у верстака",
  char_name="новая-03 · сварщица мастерской",
  vr={"mechanic_ids": ["VM-047"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C33"],
      "route_refs": ["RT-03", "RT-07"],
      "expected_outcome": (
          "негативный сине-белый овал живёт в поле зрения оператора; "
          "щиток опущен как безопасная практика; деталь тёмная")})

# P07 · MAIN · VOLT · R+ · POCKET NEGATIVE (A5 compact print)
S("P07", "R+", "pocket-negative-print",
  "POCKET NEGATIVE: оператор фотобудки только что дала последнюю "
  "вспышку и держит один компактный момент-принт на уровне груди, "
  "пока будка гаснет. Носитель — малый объект (A5): принт компактный, "
  "лежит плашмя, голая кожа видна вокруг его краёв, лицо и торс не "
  "спрятаны. След вспышки принадлежит её восприятию, не бумаге. "
  "СУММА 10: НОСИТЕЛЬ 3 (принт на линии груди) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (будка гаснет) + ПОЗА 2 (держит и смотрит) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (глянец принта против кожи) = 10.",
  ["принт ещё серый — глаз уже видит его",
   "будка гаснет в кадре, не в бумаге"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["booth-operator dark hair with a paper clip pinning the fringe",
       "wide counting eyes on the developing square"],
   "body": ["a vendor's upright stance leaning into the counter"],
   "wardrobe": [
       "a compact single print held flat against her chest, its panels covering her nipples, bare skin visible around the print's "
       "edges, bare torso, no bra",
       "her apron tied at the waist, change belt over it, sleeves rolled high",
   ],
   "weave": [
       "holding the compact instant print at chest height flat in both hands",
   ],   "action": [
       "her gaze on the still-grey print, counting the developing tones",
       "the booth's flash head dark behind her, its rectangle a fleeting imprint in her sight",
   ],
   "scene": [
       "a photo booth corner at night going dark, coin slot still lit, curtain half-drawn",
       "her prior frame strip drying on the ledge",
   ],
   "camera": [cam("D3", "A01", "F2")],
   "style": [STYLE,
             "one small object doing the work of a shirt",
             "booth shadow with the last coin glow"],
   "prose": ["the paper is grey; her eyes are already developing it"]},
  ["oversized poster board", "face hidden behind the object",
 "crowd at the booth", "second flash firing"],
  family="pocket-print",
  claimed=["instant print", "flash head", "coin slot", "photo booth"],
  affect="warm-focus", beat="deal", palette="P276_POCKET_DENIM_DUSK",
  light="LT04",
  situation="pocket negative: момент-принт у груди, будка гаснет",
  action="держать принт плашмя у груди, разглядывать проявку",
  char_name="новая-04 · операторша фотобудки",
  rplus_comp={
      "carrier": "one compact instant print",
      "carrier_state": "held flat at chest height, panels covering her nipples",
      "body_connection": "both hands pressing the print flat to the bare chest, edges framing skin",
      "readability": "waist-up straight line: the object, the bare edges and the face all in one glance",
      "framing_support": "booth going dark behind, coin-slot glow carrying the corner",
  },
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A5"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C22"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "принт читается единственным верхом: компактный объект на "
          "линии груди с голыми краями вокруг; след вспышки — в "
          "восприятии операторши, не на бумаге")})

# P08 · MAIN · NICHE · SFW · THE ROTATING BEACON
S("P08", "SFW", "rotating-beacon-sweep",
  "THE ROTATING BEACON: смотрительница маяка выходит на внешний "
  "настил сразу после того, как вращающийся луч прошёл над гаванью. "
  "Круговой проход остаётся тающим дуговым следом в восприятии; "
  "настоящий луч ушёл дальше. Широкая приморская композиция, холодное "
  "море и один тёплый практический огонёк — чистая SFW-сцена тишины.",
  ["луч ушёл — дуга догорает в глазу",
   "галерея холодна, море безлюдно"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["keeper's grey-blond hair cropped short under the wind",
       "salt-pale eyes narrowed along the sweep line"],
   "body": ["a keeper's steady sea-legs stance on the grating"],
   "wardrobe": [
       "her watch jacket buttoned to the throat, rain hood back, gloves in one pocket",
   ],
   "weave": [
       "stepping onto the outer catwalk as the beam sweep passes the harbor",
   ],   "action": [
       "her narrowed eyes following the fading arc of the passed sweep, head still angled seaward",
       "the lantern room behind her turning dark between beats",
   ],
   "scene": [
       "a lighthouse outer catwalk at cold night, the sea black under harbor lights far off, wind pressing her jacket",
       "the beam's rotation continuing away from her, one warm practical ember at the tower door",
   ],
   "camera": [cam("D6", "A10", "F5")],
   "style": [STYLE,
             "a wide quiet after the light's passage",
             "cold sea blues with one warm ember"],
   "prose": ["the sweep is past; the arc fades slowest"]},
  ["beam still on her", "storm waves",
 "gulls colliding", "second lighthouse"],
  family="beacon-sweep",
  genre="NICHE",

  claimed=["lantern room", "beacon", "catwalk", "practical ember"],
  affect="level-calm", beat="quiet-victory", palette="P87_ICE_SHEET_FIRSTLIGHT",
  light="LT06",
  situation="rotating beacon: луч прошёл гавань, дуговой след тает",
  action="выйти на настил, следить глазами за тающей дугой",
  char_name="новая-05 · смотрительница маяка",
  extra=SLG,
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C37"],
      "route_refs": ["RT-02", "RT-05"],
      "expected_outcome": (
          "дуга прохода остаётся перцептивным следом (таяние в "
          "восприятии смотрительницы), реальный луч ушёл; широкий "
          "холодный кадр с одним тёплым огоньком")})

# P09 · MAIN · VOLT · R · EMPTY STADIUM
S("P09", "R", "empty-stadium-lattice",
  "EMPTY STADIUM: техника стадиона выключает последнюю батарею "
  "прожекторов после ухода толпы. Прямоугольная решётка ламп остаётся "
  "негативным последействием против тёмной чаши трибун — ни одной "
  "реально светящейся лампы. Рейтинг R — форма техслужбы с лямочным "
  "верхом под комбинезоном.",
  ["толпа ушла, решётка осталась",
   "батарея мертва, глаз чертит её дальше"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["crew-cut chestnut hair under a faded cap",
       "level brown eyes lifted to the dead bank"],
   "body": ["a technician's stance squared to the switch gear"],
   "wardrobe": [
       "her maintenance jumpsuit unzipped to a racerback tank with a sports bra band, boyshorts under it, keys at the belt",
   ],
   "weave": [
       "her hand pulling the last bank's breaker down into the off slot",
   ],   "action": [
       "her steady eyes holding the rectangular lamp lattice as a negative afterimage against the dark bowl",
       "no lamp physically glowing, the grid living only in her sight",
   ],
   "scene": [
       "an emptied stadium bowl, litter crews far off in one tunnel, dead floodlight banks rimmed by the sky",
       "the pitch stripes pale under skyglow alone",
   ],
   "camera": [cam("D7", "A12", "F5")],
   "style": [STYLE,
             "cool moonlit wash over everything, silver on the curves"],
   "prose": ["the bowl is empty; her field keeps the grid"]},
  ["glowing floodlights", "crowd in the stands",
 "confetti", "sports action"],
  species="R29", family="stadium-lattice",
  claimed=["floodlight bank", "banks", "breaker", "switch gear",
           "floodlight banks"],
  affect="level-calm", beat="deal", palette="P166_GLACIER_STEEL",
  light="LT06",
  situation="empty stadium: последняя батарея прожекторов выключена",
  action="опустить рубильник батареи, смотреть на негативную решётку",
  char_name="новая-06 · техника стадиона",
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C42"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "решётка прожекторов держится негативным последействием в "
          "зрении техника, физически все лампы мертвы; пустая чаша "
          "безлюдна")})

# P10 · MAIN · VOLT · R+ · PIT LANE — LIGHTS OUT (A26 oil + micro-cover)
S("P10", "R+", "pit-lane-lights-out",
  "PIT LANE — LIGHTS OUT: ночная механик выходит из-под сервисной "
  "фермы после выключения стартовых огней, в руке — тёмный от жира "
  "тряпка-обтирка. Масляный блеск + единая микрополоса ткани "
  "(A26 oil + micro cover), не стек носителей. Красные стартовые "
  "огни погашены; след — компактный ряд остаточных красных точек. "
  "Промышленная жирная жёсткая композиция. СУММА 10: НОСИТЕЛЬ 3 "
  "(микрополоса на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (ферма "
  "над головой) + ПОЗА 2 (выход с тряпкой) + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(масло на коже) = 10.",
  ["огни погашены — точки остаются",
   "масло работает, тряпка помнит руки"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["pit-crew black hair taped back under a skull cap",
       "sharp amber eyes on the extinguished gantry"],
   "body": ["a mechanic's forearms oiled to the elbow, wrist wraps "],
   "wardrobe": [
       "her oiled bare torso shining, a micro band of cloth across her nipples, no bra, race shorts slung low, one grease-dark rag "
       "in her hand",
   ],
   "weave": [
       "stepping out from under the service gantry as the starting lights die, rag in one fist",
   ],   "action": [
       "her eyes tracking a compact row of residual red points where the start lights stood",
       "the rag swaying from her grip, oil catching on her knuckles",
   ],
   "scene": [
       "a night race pit lane gone quiet, service gantry overhead, tire stacks rimmed by pit wall lights",
       "the red start lights extinguished in a clean row, tarmac sheened with rubber",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "industrial, oily, hard-edged",
             "night tarmac greys with a held red row"],
   "prose": ["the lights are out; the row of red points stays"]},
  ["full layered mechanic suit", "jumping over the wall",
 "cars at speed", "fire erupting"],
  family="oil-micro-band",
  claimed=["service gantry", "start lights", "grease rag", "tire stacks"],
  affect="cold-read", beat="quiet-victory", palette="P15_INDUSTRIAL_STEEL",
  light="LT11",
  situation="pit lane: стартовые огни погасли, масляный блеск",
  action="выйти из-под фермы, нести тряпку, смотреть на красный ряд",
  char_name="новая-07 · ночная механик",
  rplus_comp={
      "carrier": "a single micro band of cloth on the oiled skin",
      "carrier_state": "micro band across her nipples over the oiled bare torso, no bra",
      "body_connection": "oil sheen binding the band to the skin, oiled torso shining under the pit lights",
      "readability": "waist-up three-quarter pit angle: band, sheen and rag read together",
      "framing_support": "gantry overhead, extinguished start lights in a row, night tarmac",
  },
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A26"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C26"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "масло + микрополоса читаются единственным носителем; "
          "остаточный ряд красных точек — в зрении механика, не "
          "светящимися приборами")})

# P11 · MAIN · NICHE · R · STAINED GLASS
S("P11", "R", "stained-glass-leadline",
  "STAINED GLASS: реставратор поднимает насыщенный витраж из яркой "
  "инспекционной рамы и поворачивается к нейтральной рабочей стене. "
  "Компляментарное цветное последействие от насыщенного стеклянного "
  "поля: линии свинца и геометрия панели — на стекле; остаточный цвет "
  "— в её зрении. Рейтинг R — мастерская смена, топ с лямочным верхом "
  "под халатом.",
  ["стекло отдают нейтральной стене",
   "цвет остаётся в зрении, не в свинце"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["a restorer's honey hair netted back, one strand taped",
       "long-lashed moss eyes drifting off the glass field"],
   "body": ["the net"],
   "wardrobe": [
       "her atelier smock open over a tank with a bra band visible under it, panties under the work skirt, lead-tinted apron, "
       "cotton gloves off",
   ],
   "weave": [
       "lifting the saturated panel out of the inspection frame and turning toward the neutral work wall",
   ],   "action": [
       "her gaze sliding off the glass onto the grey wall, a warm complementary wash holding where the window stood",
       "the panel's geometry still sharp on the glass itself",
   ],
   "scene": [
       "a stained-glass atelier between projects, inspection frame empty, lead spool and glass cutter racked",
       "one neutral grey work wall catching her redirected gaze, daylight lamps off",
   ],
   "camera": [cam("D4", "A14", "F2")],
   "style": [STYLE,
             "the color follows the eye, not the wall",
             "jewel glass over neutral grey"],
   "prose": ["the wall is grey; her sight is not"]},
  ["window still in the frame", "sunbeam through glass",
 "kaleidoscope room", "shattered glass"],
  species="R02", family="glass-complement",
  genre="NICHE",
  claimed=["inspection frame", "stained panel", "lead spool",
           "daylight lamps", "lamps", "lamp"],
  affect="warm-focus", beat="deal", palette="P51_RAIN_STAINED_GLASS",
  light="LT05",
  situation="stained glass: витраж поднят, компляментарный след в зрении",
  action="поднять витраж, повернуться к нейтральной стене, отвести взгляд",
  char_name="новая-08 · реставраторша витражей",
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": ["EXPR-MIRROR-CRITIQUE"],
      "combination_refs": ["C31"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "компляментарный цветовой остаток живёт в зрении "
          "реставратора при взгляде на серую стену; геометрия свинца "
          "остаётся на стекле")})

# P12 · MAIN · VOLT · R · FIREWORKS ABOVE THE RIVER
S("P12", "R", "fireworks-river-ring",
  "FIREWORKS ABOVE THE RIVER: пиротехник смотрит, как последний заряд "
  "догорает над тёмной рекой, затем опускает взгляд к пульту запуска. "
  "Одиночный разрыв переходит в компляментарное кольцо/ветвящийся "
  "негативный отпечаток в её зрении — реальный тающий дым отличим от "
  "перцептивного следа. Рейтинг R — смена в свитшоте на топе.",
  ["заряд доехал — кольцо держится",
   "дым настоящий, след — только её"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["a pyro-tech's wind-blown chestnut braid over one shoulder",
       "dark eyes still lifted to the empty burst point"],
   "body": ["a launcher's stance, one hip against the rail"],
   "wardrobe": [
       "her launch crew hoodie half-zipped over a bra band and gym top, boyshorts under the duty trousers, radio clipped at the "
       "chest strap",
   ],
   "weave": [
       "her eyes coming down from the last burst to the launch board in her hands",
   ],   "action": [
       "her gaze carrying a complementary branching ring where the shell resolved, then setting onto the board",
       "her thumb resting on the safe toggle, mouth set flat",
   ],
   "scene": [
       "a dark river embankment after the finale, launch racks cool, one barge light far off",
       "real smoke drifting apart, distinct from the held imprint",
   ],
   "camera": [cam("D4", "A09", "F2")],
   "style": [STYLE,
             "the burst is over; its ring is not",
             "river night blues with one held ring"],
   "prose": ["smoke is smoke; the ring is hers alone"]},
  ["more shells bursting", "crowd cheering",
 "drone show", "glowing sky"],
  species="R36", family="burst-ring",
  claimed=["launch board", "launch racks", "radio", "fuse", "barge light"],
  affect="level-calm", beat="deal", palette="P37_BLOOD_MOON",
  light="LT06",
  situation="fireworks: последний заряд догорел, кольцо в зрении",
  action="опустить взгляд к пульту, нести след кольца в глазах",
  char_name="новая-09 · пиротехник смены",
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C45"],
      "route_refs": ["RT-02", "RT-05"],
      "expected_outcome": (
          "компляментарное кольцо/ветвление держится в зрении "
          "пиротехника; реальный дым отличим от следа; пульт читается "
          "объектом контроля")})

# P13 · MAIN · VOLT · R · NEON BLACKOUT
S("P13", "R", "neon-blackout-glyph",
  "NEON BLACKOUT: техника вывески опускает главный рубильник "
  "громоздкой магента-вывески — улица мгновенно становится серой и "
  "тихой. Точный глиф вывески остаётся недолго компляментарным "
  "зеленоватым полем в её зрении: ни физического неон-призрака, ни "
  "мокро-уличного отражения-заменителя. Рейтинг R — уличная спецовка "
  "с топом под курткой.",
  ["вывеска умерла — глиф живёт",
   "улица поседела за один щелчок"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["night-shift black hair under a service cap",
       "red-iris vampire eyes adjusting to the sudden grey"],
   "body": ["an electrician's reach, one arm still on the breaker "],
   "wardrobe": [
       "her utility jacket open over a ribbed tank with a bra line under it, boyshorts under the duty slacks, tool belt slung at "
       "the hips",
   ],
   "weave": [
       "throwing the main breaker down on the oversized magenta sign",
   ],   "action": [
       "her pupils wide in the new grey, the sign's glyph hanging greenish in her visual field",
       "her fingers still curled on the dead lever",
   ],
   "scene": [
       "a small-hours shopping street gone quiet and grey, dead neon skeletons over the doors, wet tarmac without their color",
       "one far delivery van's marker light the only working glow",
   ],
   "camera": [cam("D4", "A10", "F2")],
   "style": [STYLE,
             "color dies; shape does not",
             "street grey with one greenish glyph"],
   "prose": ["the sign is off; the letter stays on her"]},
  ["neon still glowing", "reflection ghost in the puddle",
 "busy street", "daylight"],
  species="R38", family="neon-glyph",
  claimed=["magenta sign", "main breaker", "breaker lever",
           "service cap", "marker light"],
  affect="cold-read", beat="quiet-victory", palette="P283_NIGHT_VENDING_GLOW",
  light="LT04",
  situation="neon blackout: магента-вывеска выключена, глиф в зрении",
  action="опустить рубильник, смотреть на зелёный глиф-след",
  char_name="новая-10 · техника вывесок",
  vr={"mechanic_ids": ["VM-032"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C01"],
      "route_refs": ["RT-02", "RT-06"],
      "expected_outcome": (
          "глиф вывески держится зелёным полем в поле зрения техники; "
          "физически вывеска мертва и улица серая")})

# P14 · MAIN · NICHE · R+ · BACKSTAGE — TORN FINAL (A14 clothing damage)
S("P14", "R+", "backstage-torn-final",
  "BACKSTAGE — TORN FINAL: сценическая исполнительница только что "
  "закончила финал с фотосинхронными вспышками — она отвернулась от "
  "мёртвых вспышечных голов, собирая выжившую переднюю панель костюма. "
  "Носитель — clothing damage (A14): одна выжившая порванная лямка/"
  "панель с физически ясным положением и функцией. Последействие — "
  "прямоугольный отпечаток вспышечных голов; он НЕ становится второй "
  "силуэтной частью костюма. СУММА 10: НОСИТЕЛЬ 3 (лямка на линии "
  "груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (гримёрка) + ПОЗА 2 (уход и "
  "сбор) + КАМЕРА 1 + МАТЕРИАЛ 1 (рваная ткань против блеска) = 10.",
  ["панель выжила — вспышка нет",
   "прямоугольник в зрении, не на костюме"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["stage-dark hair pinned high with two kanzashi left in",
       "wide-set eyes turned away from the dead flash heads"],
   "body": ["a performer's lifted rib line, breath settling"],
   "wardrobe": [
       "her top shredded by the finale, one torn strap over her bare chest covering her nipples, no bra",
       "the surviving front panel gathered in one fist, sequin shorts still on, boots half-laced",
   ],
   "weave": [
       "turning away from the dead flash heads while gathering the surviving front panel",
   ],   "action": [
       "her eyes half-closed against a rectangular flash-head imprint still in her sight",
       "one hand pressing the torn strap flat where it caught, the other fist full of panel",
   ],
   "scene": [
       "a backstage dressing room after the finale, flash heads dead on their stands, mirror bulbs unlit around the frame",
       "costume rail half-emptied, one water bottle and tape roll on the counter",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the outfit survived by one strap, the eyes by less",
             "cool dressing-room grey with one held rectangle"],
   "prose": ["the flashes are dead; their shape outlasted them"]},
  ["second costume silhouette", "glowing flash heads",
 "crowd on stage", "confetti storm"],
  family="torn-strap",
  genre="NICHE",

  claimed=["flash heads", "front panel", "torn strap", "costume rail",
           "tape roll"],
  affect="warm-focus", beat="deal", palette="P116_AFTERGLOW_EMBERS",
  light="LT04",
  situation="backstage: финальные вспышки мертвы, порванная лямка "
            "несёт остаток",
  action="собрать выжившую панель, отвернуться от мёртвых голов",
  char_name="новая-11 · исполнительница финала",
  rplus_comp={
      "carrier": "one surviving torn strap and front panel",
      "carrier_state": "torn strap over her bare chest covering her nipples, panel gathered in her fist",
      "body_connection": "the strap caught across the torso by the finale's force, pressed flat by her hand",
      "readability": "waist-up three-quarter: strap, tear line and gathering fist read together",
      "framing_support": "dead flash heads behind, dressing-room grey, held rectangle in her sight",
  },
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A14"],
      "variant_refs": ["ML-SHEER"],
      "combination_refs": ["C39"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "порванная лямка читается физически ясным носителем с "
          "положением и функцией; прямоугольный след вспышечных голов — "
          "в зрении, не второй частью костюма")})

# P15 · MAIN · VOLT · R · NIGHT TRAIN
S("P15", "R", "night-train-cadence",
  "NIGHT TRAIN: пригородная пассажирка стоит между дверями вагона, "
  "пока длинная последовательность платформенных огней проносится мимо "
  "и поезд входит в тёмный туннель. Повторяющиеся линейные стимулы "
  "оставляют отмеренный каденс в её поле зрения. Композиция держится "
  "оконных полос и геометрии вагона, не дублирующего отражения. "
  "Рейтинг R — поездная смена, короткий верх с лифом.",
  ["окна стучали светом — глаз держит такт",
   "туннель съел платформы, не ритм"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["commuter-black hair loose to the collar, one glove in a "],
   "body": ["a commuter's lean against the door frame, weight settled"],
   "wardrobe": [
       "her transit uniform polo with a bra line under it, work vest over, boyshorts under the duty skirt, badge lanyard clipped",
   ],
   "weave": [
       "standing between the carriage doors as the platform lights stream past and the tunnel opens",
   ],   "action": [
       "her eyes holding the measured cadence of passed lamps as a residual stripe in her visual field",
       "her grip loose on the grab rail, jaw set against the pressure change",
   ],
   "scene": [
       "a night commuter train entering a long tunnel, platform lights gone in a streak, carriage windows banding dark",
       "the vestibule's dead fluorescent strip overhead, tracks clicking beneath",
   ],
   "camera": [cam("D3", "A10", "F2")],
   "style": [STYLE,
             "windows carry the rhythm, not a reflection double",
             "tunnel black with one residual stripe"],
   "prose": ["the platforms are gone; their beat is not"]},
  ["mirror reflection double", "second passenger silhouette",
 "daylight outside", "station crowd"],
  species="R12", family="train-cadence",
  claimed=["carriage doors", "grab rail", "fluorescent strip",
           "platform lights"],
  affect="level-calm", beat="deal", palette="P137_TRAIN_NIGHT_NAVY",
  light="LT06",
  situation="night train: платформенные огни промчались, туннель",
  action="стоять у дверей, держать ритм огней в зрении",
  char_name="новая-12 · пригородная пассажирка",
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C41"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "повторяющиеся линейные стимулы оставляют отмеренный "
          "перцептивный ритм; отражение-двойник не используется, "
          "геометрия вагона держит кадр")})

# P16 · MAIN · NICHE · PG-13 · THE LAST FRAME
S("P16", "PG-13", "last-frame-shutter",
  "THE LAST FRAME: киномеханик закрывает затвор после финального кадра "
  "и стоит в погасшем проекционном луче. Последний кадр держится в "
  "зрении зрителя — один простой высококонтрастный силуэт кадра, не "
  "материализовавшийся персонаж в зале; различие с CRT-фосфором (P18) "
  "проживается явно: это перцептивная память проектора. PG-13 — "
  "рабочая смена, тишина зала.",
  ["затвор пал — кадр остался в ней",
   "луч пуст, зал темнее тишины"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["projection-booth brown hair in a low twist, clip at the nape",
       "dark eyes closed to slits in the dead beam"],
   "body": ["a projectionist's still stance in the aisle, hand still "],
   "wardrobe": [
       "her projectionist shirt with the top button undone over a camisole, cinema keys at the belt",
   ],
   "weave": [
       "closing the shutter after the final frame and standing in the now-dark projection beam",
   ],   "action": [
       "her eyes holding one simple high-contrast frame shape in her sight after the beam died",
       "her palm resting flat on the shutter crank, shoulders lowering",
   ],
   "scene": [
       "an empty cinema house after the last show, projector beam path gone dark, aisle lights low",
       "reel cases stacked by the wall, the screen a plain grey field",
   ],
   "camera": [cam("D4", "A10", "F2")],
   "style": [STYLE,
             "a perceptual memory, not a film character in the room",
             "house greys with one held frame"],
   "prose": ["the film ended inside her eyes, not the hall"]},
  ["film character appearing in the room", "projector still running",
 "audience in seats", "CRT screen"],
  family="projector-frame",
  genre="NICHE",

  claimed=["shutter", "projector", "shutter crank", "reel cases"],
  affect="level-calm", beat="quiet-victory", palette="P242_OPERATOR_NIGHT_REEL",
  light="LT04",
  situation="last frame: затвор закрыт, кадр держится в зрении",
  action="закрыть затвор, стоять в погасшем луче, держать кадр в глазах",
  char_name="новая-13 · киномеханик",
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": ["EXPR-MIRROR-CRITIQUE"],
      "combination_refs": ["C47"],
      "route_refs": ["RT-02", "RT-06"],
      "expected_outcome": (
          "последний кадр живёт в зрении механика простым "
          "высококонтрастным силуэтом; зал пуст, луч погас; от "
          "CRT-фосфора (P18) различается явно")})

# P17 · MAIN · VOLT · R+ · LASER GALLERY — AFTER THE HEXAGON (A23 shelf)
S("P17", "R+", "laser-gallery-hexagon",
  "LASER GALLERY — AFTER THE HEXAGON: исполнительница световой "
  "инсталляции прислоняется к низкому постаменту, пока жёсткая "
  "лазерная скульптура галереи выключается. Носитель — предплечье под "
  "грудью (A23 arm-under / shelf) с видимым контактом и ясной опорой. "
  "Последействие — точная гексагональная геометрия в её поле зрения; "
  "сама галерея теперь тёмная. СУММА 10: НОСИТЕЛЬ 3 (предплечье под "
  "грудью) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (постамент) + ПОЗА 2 "
  "(прислон) + КАМЕРА 1 + МАТЕРИАЛ 1 (кожа на коже) = 10.",
  ["гексагон выключен — шестиугольник держится",
   "рука — опора, не аксессуар"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["gallery-black hair blunt to the jaw, single steel pin",
       "level dark eyes on the dead sculpture's last corner"],
   "body": ["a performer's low lean against the plinth, hips settled"],
   "wardrobe": [
       "her forearm beneath her breasts lifting them into a shelf, her palm covering her nipples, bare torso, no bra",
       "performance wrap skirt slung low, dance belt underneath, bare feet flat on the floor plates",
   ],
   "weave": [
       "leaning against the low plinth as the laser sculpture powers down",
   ],   "action": [
       "her eyes tracing a precise hexagon in her visual field where the beam frame stood",
       "her forearm staying under her bust, palm set, weight off the plinth edge",
   ],
   "scene": [
       "a light-installation gallery after hours, laser sculpture dark on its armature, floor plates unlit",
       "one exit sign glow far across the dark hall, cable trays silent overhead",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the hexagon stays in her sight, not on the wall",
             "gallery black with one held geometry"],
   "prose": ["the beams ended; the hexagon did not"]},
  ["laser beams still active", "glowing art installation",
 "second performer", "gallery crowd"],
  family="forearm-shelf",
  claimed=["laser sculpture", "plinth", "armature", "floor plates",
           "exit sign"],
  affect="cold-read", beat="deal", palette="P141_PHASE_GLASS",
  light="LT04",
  situation="laser gallery: скульптура выключена, гексагон в зрении",
  action="прислониться к постаменту, держать опору предплечья, следить "
          "за гексагоном",
  char_name="новая-14 · исполнительница инсталляции",
  rplus_comp={
      "carrier": "her forearm beneath her breasts",
      "carrier_state": "forearm lifting them into a shelf, palm covering her nipples",
      "body_connection": "visible contact and clear support: forearm under the bust, palm set over the nipples",
      "readability": "waist-up gallery-front: arm, shelf and contact read in one glance",
      "framing_support": "dark gallery, dead sculpture armature, plinth lean carrying the pose",
  },
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A23"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C43"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "предплечье-полка читается ясной опорой с видимым контактом; "
          "гексагональная геометрия держится в поле зрения, галерея "
          "тёмная")})

# P18 · MAIN · NICHE · PG-13 · PHOSPHOR (жанр: VOLT→NICHE, заявка вербатим)
S("P18", "PG-13", "phosphor-two-afterlives",
  "PHOSPHOR: оператор зала выключает старый CRT-кабинет — последний "
  "значок ненадолго цепляется за стекло, пока зал темнеет. Слот "
  "различает ДВЕ вещи явно: слабое остаточное свечение экрана — "
  "фосфорное послесвечение устройства; отдельный тающий отпечаток в "
  "зрении оператора — сетчатковое последействие. Зритель обязан "
  "различить, которое есть которое. PG-13 — техническая смена; "
  "киновал-грифель без эротики.",
  ["стекло хранит фосфор — глаз хранит своё",
   "две механики, не одна"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["arcade-chestnut hair under a visor cap, side strands out",
       "round dark eyes split between the screen and the room"],
   "body": ["an operator's lean over the cabinet's control deck"],
   "wardrobe": [
       "her arcade staff polo over a tank, service keys at the belt loop, sleeve garters",
   ],
   "weave": [
       "switching the CRT cabinet off and watching the glass dim",
   ],   "action": [
       "her eyes reading two different afterlives: faint phosphor clinging to the glass, a separate fading icon inside her "
       "own sight",
       "one hand still on the power toggle, thumb set",
   ],
   "scene": [
       "an arcade hall at closing, one old CRT cabinet going dark, other cabinets already black",
       "the glass holding a faint residual screen glow while the viewer's own imprint fades separately",
   ],
   "camera": [cam("D3", "A09", "F2")],
   "style": [STYLE,
             "the screen's glow and her sight are different things",
             "arcade dim with one faint phosphor line"],
   "prose": ["the tube keeps its ghost; she keeps her own"]},
  ["bright arcade lights", "glowing rows of cabinets",
 "customers", "CRT in full game display"],
  species="R21", family="phosphor-split",
  genre="NICHE",
  claimed=["CRT cabinet", "power toggle", "cabinets", "coin line"],
  affect="level-calm", beat="deal", palette="P288_PHOSPHOR_GRADE",
  light="LT15",
  situation="phosphor: CRT выключен — фосфор и сетчатка различимы",
  action="выключить кабинет, различить фосфор стекла и свой след",
  char_name="новая-15 · операторша зала",
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C33"],
      "route_refs": ["RT-02", "RT-08"],
      "expected_outcome": (
          "фосфорное послесвечение стекла и сетчатковый след "
          "различимы как две разные механики; экран гаснет, зал "
          "темнеет")})

# P19 · MAIN · NICHE · R · FURNACE EYE
S("P19", "R", "furnace-eye-oval",
  "FURNACE EYE: оператор стекольной печи закрывает заслон и выходит в "
  "прохладный цех. Яркий овал глазка оставляет тёплый положительный "
  "след, переходящий к компляментарному полю. Печь закрыта — активного "
  "расплавленного свечения в комнате нет. Рейтинг R — цеховая смена, "
  "топ под распахнутой спецовкой.",
  ["заслон закрыт — овал тёплый",
   "печь спит, глаз дожигает"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["furnace-red hair tied under a sweat band, one strand singed "],
   "body": ["a glassmaker's stance easing back from the hatch"],
   "wardrobe": [
       "her furnace suit unzipped to a tank with a bra line under it, boyshorts under the suit, heat apron hooked at the wall, "
       "gloves off",
   ],
   "weave": [
       "closing the kiln hatch and stepping back into the cooler workshop",
   ],   "action": [
       "her eyes carrying a warm positive trace of the hatch oval, already shifting toward a cooler complementary field",
       "her shoulders dropping as the roar dies behind the hatch",
   ],
   "scene": [
       "a glass furnace workshop between gathers, kiln hatch closed and dark, blowpipe racks quiet",
       "the cooler workshop side in plain working light, no active molten glow anywhere in the room",
   ],
   "camera": [cam("D4", "A01", "F2")],
   "style": [STYLE,
             "the oven sleeps; her sight keeps its warm eye",
             "workshop ochres with one warm oval"],
   "prose": ["the hatch is shut; the oval keeps burning in her"]},
  ["open glowing furnace", "molten glass pour",
 "sparks shower", "fire engulfing the shop"],
  species="R32", family="kiln-oval",
  genre="NICHE",
  claimed=["kiln hatch", "blowpipe racks", "heat apron", "gloves"],
  affect="warm-focus", beat="quiet-victory", palette="P69_EMBER_FROST",
  light="LT11",
  situation="furnace eye: заслон закрыт, тёплый овал в зрении",
  action="закрыть заслон, выйти в прохладный цех, нести тёплый след",
  char_name="новая-16 · стеклодув смены",
  vr={"mechanic_ids": ["VM-006"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C37"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "тёплый положительный овал глазка живёт в зрении оператора и "
          "уходит в компляментарное поле; печь физически закрыта")})

# P20 · MAIN · VOLT · R · CROSSWALK
S("P20", "R", "crosswalk-signal-void",
  "CROSSWALK: дорожная техника стоит на пустом перекрёстке, "
  "оттестировав последовательность сигналов и выключив их. Красный "
  "круговой сигнал погас; его компляментарный негативный круг "
  "недолго держится, пока она смотрит на пустой дорожный знак. "
  "Минимальная городская геометрия, без плавающего светофора. "
  "Рейтинг R — служебный комбинезон на топе.",
  ["сигнал погас — круг остался",
   "пустой знак получает её круг"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["maintenance blonde braid coiled under a hard hat brim",
       "narrow cat-green eyes on the blank road sign"],
   "body": ["a signal tech's squared stance at the controller box"],
   "wardrobe": [
       "her hi-vis vest over a long-sleeve top with a bra line, boyshorts under the work jeans, testers at the belt",
   ],
   "weave": [
       "standing in the empty intersection after the signal sequence test and shutdown",
   ],   "action": [
       "her eyes holding a complementary negative circle where the red signal burned, then setting on the blank sign",
       "one hand still resting on the controller latch",
   ],
   "scene": [
       "an empty night intersection, signal head dark, controller box open at the curb",
       "street geometry minimal: painted stripes, one blank road sign, no traffic anywhere",
   ],
   "camera": [cam("D6", "A10", "F5")],
   "style": [STYLE,
             "the city sleeps in greys; her field holds one circle",
             "night asphalt with a held green circle"],
   "prose": ["the signal is dead; the circle is hers"]},
  ["floating traffic light", "cars passing",
 "crowd crossing", "glowing signal head"],
  species="R04", family="signal-void",
  claimed=["signal head", "controller box", "hard hat", "road sign"],
  affect="level-calm", beat="deal", palette="P289_CANARY_SIGNAL",
  light="LT12",
  situation="crosswalk: сигнал выключен, негативный круг в зрении",
  action="стоять на пустом перекрёстке, смотреть на пустой знак",
  char_name="новая-17 · дорожная техника",
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C42"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "красный круг остаётся компляментарным негативным кругом в "
          "зрении техники; физически сигнал тёмен, перекрёсток пуст")})

# P21 · MAIN · NICHE · SFW · BLUE AQUARIUM
S("P21", "SFW", "blue-aquarium-pulse",
  "BLUE AQUARIUM: дайвер в туннеле публичного аквариума делает паузу "
  "после того, как яркий биолюминесцентный организм дал импульс и "
  "затух. Мягкий сине-зелёный положительный след переходит в "
  "приглушённое компляментарное пятно. Тихая подводная палитра; "
  "героиня не превращается в светящееся существо сама. SFW — "
  "полный гидрокостюм, служебная пауза.",
  ["импульс погас — пятно осталось",
   "тоннель тих, вода помнит цвет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["diver-dark hair slicked under the hood seal",
       "calm grey eyes watching the fading display point"],
   "body": ["a diver's trim hovering in the tunnel current"],
   "wardrobe": [
       "her full public-aquarium dive suit zipped to the throat, gloves on, slates clipped at the shoulder",
   ],
   "weave": [
       "pausing in the tunnel after the bright bioluminescent organism pulses and dims",
   ],   "action": [
       "her eyes on a soft blue-green positive trace fading into a muted complementary spot",
       "her hand steady on the tunnel rail, no gesture toward the display",
   ],
   "scene": [
       "a public aquarium tunnel at closing, one bioluminescent organism dimmed back to shadow, water quiet",
       "the acrylic curve holding the last blue of the pulse, exit gate glow far off",
   ],
   "camera": [cam("D6", "A10", "F5")],
   "style": [STYLE,
             "the glow belongs to the water, not the diver",
             "quiet blues with one muted spot"],
   "prose": ["the pulse is over; a soft spot outlasts it"]},
  ["glowing diver body", "bioluminescence still blazing",
 "fish school storm", "diver distress"],
  family="biolume-pulse",
  genre="NICHE",

  claimed=["bioluminescent organism", "tunnel rail", "slates",
           "display point"],
  affect="level-calm", beat="quiet-victory", palette="P43_OCEAN_DEEP_PRISM",
  light="LT10",
  situation="blue aquarium: биолюм-импульс погас, мягкий след",
  action="остановиться в туннеле, смотреть на тающее пятно",
  char_name="новая-18 · дайвер аквариума",
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C37"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "сине-зелёный положительный след тает в приглушённое "
          "компляментарное пятно; дайвер сама не светится; полный "
          "костюм")})

# P22 · MAIN · VOLT · R+ · STEAM LAUNDRY — THE STRIP THAT STAYS (A7)
S("P22", "R+", "steam-laundry-strip",
  "STEAM LAUNDRY — THE STRIP THAT STAYS: работница ночной смены "
  "горячей промышленной прачечной выключает длинную флюоресцентную "
  "полосу — плотный пар остаётся в воздухе. Носитель — плотная "
  "паровая полоса (A7): одна непрерывная физическая полоса через "
  "торс с видимой плотностью и границей. Последействие "
  "флюоресцентного штриха остаётся в её зрении; пар не светится "
  "сам. СУММА 10: НОСИТЕЛЬ 3 (пар на линии груди) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (ряд барабанов) + ПОЗА 2 (у рубильника) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (пар против влажной кожи) = 10.",
  ["штрих погас — полоса видна",
   "пар не светится, свет остался в ней"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["laundry-shift dark hair pinned up, damp strands at the "],
   "body": ["a washer's square stance at the master switch"],
   "wardrobe": [
       "a dense band of steam across her bare chest, covering her nipples, bare torso, no bra",
       "work shorts and a rubber apron tied at the back, clogs on the wet floor",
   ],
   "weave": [
       "switching off the long fluorescent strip with the steam holding",
   ],   "action": [
       "her eyes carrying the strip's afterimage down the row while the steam stays inert",
       "one hand still on the pull switch, steam curling across her front",
   ],
   "scene": [
       "a hot industrial laundry at night, washer drums idle, steam banked in layers, overhead strip dead",
       "the wet floor reflecting nothing but the exit door's plain glow",
   ],
   "camera": [cam("D3", "A03", "F2")],
   "style": [STYLE,
             "the steam does not glow; her sight does",
             "press whites and greys with one held strip"],
   "prose": ["the tube is dead; the line lives in her"]},
  ["glowing steam", "fire in the laundry",
 "crowd of workers", "dry air"],
  family="steam-band",
  claimed=["fluorescent strip", "pull switch", "washer drums",
           "rubber apron"],
  affect="warm-focus", beat="deal", palette="P295_GLOWWORM_THREAD",
  light="LT03",
  situation="steam laundry: флюоресцентный штрих выключен, пар держит "
            "полосу",
  action="выключить штрих, стоять в пару, нести линию в зрении",
  char_name="новая-19 · ночная прачечница",
  rplus_comp={
      "carrier": "one continuous dense band of steam",
      "carrier_state": "a dense band of steam across her bare chest, covering her nipples",
      "body_connection": "steam pressed to the torso by the room's heat, edge visible against wet skin",
      "readability": "waist-up three-quarter: the steam stripe, its density and edge read in one glance",
      "framing_support": "dead fluorescent strip overhead, washer row behind, wet floor",
  },
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A7"],
      "variant_refs": ["ML-WETFABRIC"],
      "combination_refs": ["C25"],
      "route_refs": ["RT-01", "RT-04"],
      "expected_outcome": (
          "пар читается несущей полосой с плотностью и границей; след "
          "флюоресцентного штриха — в зрении работницы, пар сам не "
          "светится")})

# P23 · MAIN · VOLT · R · PINHOLE ECLIPSE
S("P23", "R", "pinhole-eclipse-crescent",
  "PINHOLE ECLIPSE: астроном-демонстратор складывает пинхол-экран "
  "после показа частичного затмения, безопасно спроецированного на "
  "картон. Маленький спроецированный серп исчез с картона; его форма "
  "остаётся кратким сетчатковым отпечатком. Прямого смотрения на "
  "солнце НЕТ — только безопасная проекция. Рейтинг R — полевая "
  "демонстрация, топ под спецовкой.",
  ["серп ушёл с картона — не с глаза",
   "проекция кончилась, принт остался"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["field-demo ash-blonde hair under a wide sun hat",
       "pale sky-grey eyes blinking off the projection card"],
   "body": ["a demonstrator's forward lean folding the screen flat"],
   "wardrobe": [
       "her demo field shirt open over a tank with a bra line, boyshorts under the field trousers, sun hat, card satchel",
   ],
   "weave": [
       "folding down the pinhole screen after showing the solar crescent",
   ],   "action": [
       "her eyes holding the small projected crescent's shape as a brief retinal imprint after the card goes dark",
       "her hands squaring the screen panels flat together",
   ],
   "scene": [
       "a field demonstration site after the session, pinhole screen folded, card blank, never a direct sunward gaze",
       "eclipse light softened through cloud, scope tube capped",
   ],
   "camera": [cam("D4", "A08", "F2")],
   "style": [STYLE,
             "safe projection only; the crescent lives in her eye",
             "field daylight with one brief imprint"],
   "prose": ["the card is blank; her retina is not"]},
  ["looking directly at the sun", "eclipse glasses off toward sun",
 "sun flares", "solar storm"],
  species="R39", family="pinhole-crescent",
  claimed=["pinhole screen", "projection card", "sun hat", "scope tube",
           "eclipse"],
  affect="level-calm", beat="deal", palette="P07_FROST_LAVENDER",
  light="LT05",
  situation="pinhole: спроецированный серп убран, отпечаток краток",
  action="сложить экран, нести сетчатковый серп, не смотреть на солнце",
  char_name="новая-20 · астроном-демонстратор",
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C47"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "серп живёт кратким сетчатковым отпечатком после уборки "
          "картона; прямого взгляда на солнце нет — только безопасная "
          "проекция")})

# P24 · MAIN · NICHE · SFW · THE LAST LANTERN
S("P24", "SFW", "last-lantern-close",
  "THE LAST LANTERN: на закрытии тихого бумажно-фонарного фестиваля "
  "последний ряд фонарей гасят один за другим; мастерица несёт "
  "гасительный шест обратно через пустую аллею. Тёплые круглые "
  "положительные следы тают в мягкие компляментарные пятна. Мягкий "
  "финальный аккорд MAIN-ряда; не ещё одна неон-улица. SFW — "
  "рабочий хапи, тишина.",
  ["ряд погас по одному — глаз держит ряд",
   "аллея пуста, руки несут шест"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["festival-black hair in a low tail, paper crown folded flat",
       "warm brown eyes counting the last dims down the lane"],
   "body": ["a craftswoman's even stride, pole balanced on one "],
   "wardrobe": [
       "her festival happi coat tied with one cord, work trousers under, tabi sandals",
   ],
   "weave": [
       "carrying the extinguishing pole back through the empty lane",
   ],   "action": [
       "her eyes holding warm round positive traces fading into softer complementary spots down the row",
       "her grip steady on the pole, the last lantern behind her cooling",
   ],
   "scene": [
       "a paper-lantern festival lane at close, rows darkening one by one, grass mats rolled",
       "one festival steward's far hand-torch as the only live flame, night quiet",
   ],
   "camera": [cam("D6", "A10", "F5")],
   "style": [STYLE,
             "a gentle final note, not another neon street",
             "warm paper browns fading to quiet spots"],
   "prose": ["the row goes out; the round spots stay a while"]},
  ["lit festival crowd", "fireworks",
 "burning lanterns falling", "lit neon signage row"],
  species="R03", family="lantern-close",
  genre="NICHE",
  claimed=["extinguishing pole", "paper lanterns", "lanterns",
           "lantern", "hand-torch", "torch"],
  affect="warm-focus", beat="quiet-victory", palette="P299_EMBER_FAN_PLUM",
  light="LT11",
  situation="last lantern: ряд гаснет по одному, мастерица идёт пустой "
            "аллеей",
  action="нести гасительный шест, считать тающие пятна вдоль ряда",
  char_name="новая-21 · мастерица фестиваля",
  extra=SLG,
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": ["EXPR-DISTANT"],
      "combination_refs": ["C37"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "тёплые круглые следы тают в мягкие компляментарные пятна; "
          "аллея пуста, гасительный шест — рабочий предмет, не "
          "неон-улица")})

# ================================================================ EXP P25–P33
# (девять одиночных проб: один слот = один вопрос = одна переменная)

# P25 · EXP-01 · COMPLEMENTARY HUE · R+ (A3 satin band)
S("P25", "R+", "exp-complementary-hue",
  "EXP-01 COMPLEMENTARY HUE: сохранит ли движок ясную компляментарную "
  "цветовую связь после исчезновения источника? Переменная — цветовая "
  "полярность негативного последействия. Фиксированный контроль: "
  "один насыщенный циановый прямоугольный импульс, нейтральное "
  "средне-серое поле, одиночная героиня, источник уже погас. "
  "Носитель R+ — узкая сатиновая лента (A3), константа пробы, не "
  "переменная. Ожидание: остаточный контур читается тёплым "
  "янтарно-оранжевым против нейтрального поля. Фальсификация: след "
  "остаётся цианом, становится белым bloom или теряет контур "
  "исчезнувшего прямоугольника.",
  ["циан погас — янтарь обязан остаться",
   "лента — константа, переменная — цвет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["verifier-black hair in a low knot, one tail ribbon kept",
       "measuring grey eyes fixed on the empty flash mount"],
   "body": ["a verifier's stance square to the test wall"],
   "wardrobe": [
       "a single satin band across her bare chest, covering her nipples, bare torso, no bra",
       "plain test shorts at the hip, stopwatch lanyard doubled at her neck",
   ],
   "weave": [
       "standing before the grey test wall after the cyan flash mount dies",
   ],   "action": [
       "a warm amber negative afterimage matching the outline of the vanished cyan flash held in her sight",
       "her eyes steady on the blank wall, one blink timed",
   ],
   "scene": [
       "a calibration room, one cyan flash mount dark on its stand, mid-grey test wall flat and clean",
       "no other light source live, the mount's frame cold",
   ],
   "camera": [cam("D3", "A01", "F2")],
   "style": [STYLE,
             "one hue answers for another",
             "grey field with one warm amber outline"],
   "prose": ["the cyan is gone; its opposite is not"]},
  ["cyan afterimage", "white bloom",
 "glowing flash still on", "second flash device"],
  family="exp-complementary",
  genre="EXP",

  situation="exp-01: циановый источник погас, янтарный контур",
  action="стоять у серой стены, держать янтарный контур в зрении",
  char_name="эксп-01 · верификаторша следа",
  claimed=["flash mount", "stopwatch", "satin band", "test wall"],
  affect="cold-read", beat="deal", palette="P261_AURORA_VEIN",
  light="LT06", hyp=exp_hyp(
      "T5-57-E1", carrier_family="satin-band",
      statement=("Сохраняет ли генератор чёткую компляментарную "
                 "цветовую связь последействия после исчезновения "
                 "насыщенного источника?"),
      variable="цветовая полярность негативного последействия",
      control=("один насыщенный циановый прямоугольный импульс; "
               "нейтральное средне-серое поле; одиночная героиня; "
               "источник выключен"),
      expectation=("остаточный контур читается тёплым янтарно-оранжевым "
                   "против нейтрального поля"),
      criterion="сохранение компляментарного тона остаточного контура",
      failure=("след остаётся циановым, становится белым bloom или "
               "теряет контур прямоугольника"),
      amplifiers=["насыщенность источника", "площадь прямоугольника",
                  "тёмная адаптация глаза героини"],
      reference_signature="cyan→amber outline on grey",
      primary_variable="hue polarity of the negative afterimage",
      controlled_variables=["источник: один циановый прямоугольный импульс",
                            "фон: нейтральное средне-серое поле",
                            "субъект: одиночная героиня, статичная поза",
                            "камера: плоский фронтальный кроп по пояс",
                            "носитель: одна сатиновая лента (константа)"],
      pose_camera="waist-up flat frontal, статичная стойка верификатора",
      carrier="узкая сатиновая лента через голую грудь (A3, константа)",
      expected_result=("тёплый янтарный контур читается против серого "
                       "поля; прямоугольная форма опознаваема"),
      failure_conditions=["след циановый", "белый bloom", "контур потерян"],
      readability_criteria=["остаточный контур виден без подсказки",
                            "форма прямоугольника опознаётся"],
      author_inspect=("цветовая связь в первую очередь; затем — что "
                      "носитель остался физически читаем в выбранном "
                      "кропе"),
      question=("Сохраняет ли движок ясную компляментарную цветовую "
                "связь после исчезновения источника?"),
      pos_expression=("a warm amber negative afterimage matching the outline of the vanished cyan flash"),
      falsification=("след остаётся цианом, становится белым bloom "
                     "или теряет контур исчезнувшего прямоугольника")),
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A3"],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C01"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "янтарный негативный контур держится против нейтрального поля; "
          "лента — константа пробы, не переменная")})

# P26 · EXP-02 · POSITIVE PHASE · R+ (A29 dressing strips)
S("P26", "R+", "exp-positive-phase",
  "EXP-02 POSITIVE PHASE: может ли самое первое положительное "
  "последействие быть показано краткой той же-цветовой "
  "персистентностью, а не мгновенным переходом к компляментарному "
  "негативу? Переменная — временная фаза последействия (начальная "
  "положительная). Контроль: один бледно-циановый импульс, источник "
  "выключен, фиксированный тёмный нейтральный фон, без повторных "
  "пульсаций. Носитель R+ — несколько узких медицинских полосок "
  "(A29), не рана и не gore. Ожидание: остаточный отпечаток всё ещё "
  "бледно-циановый и принадлежит первым мгновениям после погасания. "
  "Фальсификация: мгновенно стал оранжево-красным, превратился в "
  "общее свечение или спутан со вторым активным источником.",
  ["первый вдох следа — цвет источника",
   "полоски — константа, фаза — переменная"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["observer-auburn hair braided flat against the neck",
       "wide-set amber eyes locked on the dead emitter"],
   "body": ["an observer's stillness, weight on both feet"],
   "wardrobe": [
       "medical tape strips across her bare chest, covering her nipples, bare torso",
       "test wrap at the hips, observation slate held low",
   ],
   "weave": [
       "facing the dark neutral background as the pale cyan emitter cuts off",
   ],   "action": [
       "the first afterimage briefly retaining the pale cyan hue of the vanished flash in her sight",
       "her breath held, eyes unblinking through the first seconds",
   ],
   "scene": [
       "a dark observation room, one pale cyan emitter gone dark on its bracket, fixed neutral black field behind",
       "no repeated pulses, the emitter's face cold",
   ],
   "camera": [cam("D3", "A14", "F2")],
   "style": [STYLE,
             "same-hue persistence, not a jump to orange",
             "near-black field with one pale cyan trace"],
   "prose": ["the first ghost wears the flash's own color"]},
  ["instant orange afterimage", "general white glow",
 "second active lamp", "pulsing strobe sequence"],
  family="exp-positive-phase",
  genre="EXP",

  situation="exp-02: бледно-циановая фаза первых мгновений",
  action="смотреть на тёмный фон, держать первую фазу следа",
  char_name="эксп-02 · наблюдательница фазы",
  claimed=["cyan emitter", "observation slate", "bracket"],
  affect="level-calm", beat="deal", palette="P270_GLASSBITE_MINT",
  light="LT06", hyp=exp_hyp(
      "T5-57-E2", carrier_family="bandage-strips",
      statement=("Может ли начальная положительная фаза последействия "
                 "быть показана кратким сохранением цвета источника, а "
                 "не мгновенным компляментарным переходом?"),
      variable="временная фаза последействия (начальная положительная)",
      control=("один бледно-циановый импульс; источник выключен; "
               "фиксированный тёмный нейтральный фон; без повторных "
               "пульсаций"),
      expectation=("остаточный отпечаток всё ещё бледно-циановый, "
                   "принадлежит первым мгновениям после погасания"),
      criterion="сохранение тона источника в первом такте следа",
      failure=("мгновенно оранжево-красный, общее свечение или спутан "
               "со вторым активным источником"),
      amplifiers=["яркость импульса", "полнота тёмной адаптации",
                  "размер отпечатка"],
      reference_signature="pale cyan self-colored trace on black",
      primary_variable="temporal phase of the afterimage",
      controlled_variables=["источник: один бледно-циановый импульс",
                            "фон: тёмный нейтральный, фиксированный",
                            "субъект: одиночная героиня, неподвижна",
                            "камера: фронтальный кроп по пояс",
                            "носитель: полоски (константа, не рана)"],
      pose_camera="waist-up frontal, неподвижность наблюдателя",
      carrier="узкие медицинские полоски на груди (A29, константа)",
      expected_result=("бледно-циановый отпечаток первых мгновений "
                       "читается на тёмном фоне"),
      failure_conditions=["мгновенный оранжевый/красный",
                          "общее свечение", "второй активный источник"],
      readability_criteria=["тон следа отличим от фона",
                            "фаза (первая) читается без подписи"],
      author_inspect=("различить same-hue персистентность и позднюю "
                      "компляментарную фазу; не заявлять универсальную "
                      "длительность"),
      question=("Может ли первое положительное последействие быть "
                "представлено кратким сохранением цвета источника?"),
      pos_expression=("the first afterimage briefly retaining the pale cyan hue of the vanished flash"),
      falsification=("мгновенно стал оранжево-красным, превратился в "
                     "общее свечение или спутан со вторым активным "
                     "источником")),
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A29"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C08"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "бледно-циановая персистентность первых мгновений читается на "
          "тёмном нейтральном фоне; полоски — константа")})

# P27 · EXP-03 · EDGE RETENTION · R+ (A28 untied top held)
S("P27", "R+", "exp-edge-retention",
  "EXP-03 EDGE RETENTION: остаётся ли распознаваемым резко "
  "ограниченное последействие, когда источник исчез? Переменная — "
  "резкость границ остаточной формы. Контроль: один компактный белый "
  "прямоугольный импульс, нейтральный фон, без движения и "
  "дополнительных источников. Носитель R+ — развязанный топ, "
  "удерживаемый только руками (A28); читаемость конструкции и явное "
  "положение рук. Ожидание: граница следа остаётся достаточно "
  "резкой для опознания прямоугольника. Фальсификация: края "
  "растворяются в bloom, или след принят за физическую светящуюся "
  "панель.",
  ["прямоугольник без краёв — не прямоугольник",
   "топ держат руки, след — зрение"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["lab-grey hair pinned with two flat clips",
       "narrow hazel eyes fixed on the blank field"],
   "body": ["a tester's upright stance, elbows low"],
   "wardrobe": [
       "her bikini top untied, held to her bare chest only by her hands covering her nipples, no bra anymore",
       "test shorts, bare feet on the calibration marks",
   ],
   "weave": [
       "standing before the neutral wall as the compact white rectangle flash dies",
   ],   "action": [
       "a sharply bounded rectangular afterimage with crisp edges held in her visual field",
       "her hands keeping the untied top in place, arms set",
   ],
   "scene": [
       "a bare calibration bay, one white flash panel gone dark, neutral matte wall ahead",
       "no motion, no extra sources, floor marks only",
   ],
   "camera": [cam("D3", "A01", "F2")],
   "style": [STYLE,
             "crisp borders survive the source",
             "matte grey with one hard-edged rectangle"],
   "prose": ["the edges outlast the light that drew them"]},
  ["dissolved blur", "glowing physical panel",
 "soft cloud shape", "second flash"],
  family="exp-edge-retention",
  genre="EXP",

  situation="exp-03: белый прямоугольник погас, края держатся",
  action="стоять перед нейтральной стеной, считать края",
  char_name="эксп-03 · пробница краёв",
  claimed=["white flash panel", "bikini top", "calibration marks"],
  affect="cold-read", beat="deal", palette="P185_SALT_GLASS",
  light="LT12", hyp=exp_hyp(
      "T5-57-E3", carrier_family="untied-top-held",
      statement=("Остаётся ли распознаваемым резко ограниченное "
                 "последействие после исчезновения источника?"),
      variable="резкость границ остаточной формы",
      control=("один компактный белый прямоугольный импульс; "
               "нейтральный фон; без движения и дополнительных "
               "источников"),
      expectation="граница следа остаётся достаточно резкой для "
                  "опознания прямоугольника",
      criterion="чёткость границы остаточной формы",
      failure=("края растворяются в bloom или след принят за "
               "физическую светящуюся панель"),
      amplifiers=["контраст импульса", "размер прямоугольника",
                  "мгновенная фиксация взгляда"],
      reference_signature="hard-edged white rectangle on grey",
      primary_variable="edge sharpness of the residual shape",
      controlled_variables=["источник: один белый прямоугольный импульс",
                            "фон: нейтральный матовый",
                            "движение: отсутствует",
                            "камера: фронтальный статичный кроп",
                            "носитель: развязанный топ в руках"],
      pose_camera="waist-up frontal, руки держат топ",
      carrier="развязанный топ, удерживаемый руками (A28, константа)",
      expected_result="границы прямоугольного следа остаются чёткими",
      failure_conditions=["края растворились", "след = панель",
                          "размытое облако"],
      readability_criteria=["прямоугольник опознаётся как форма",
                            "границы видимы"],
      author_inspect=("верность границы, ясность выключенного "
                      "источника, читаемость носителя в кропе"),
      question=("Остаётся ли резко ограниченное последействие "
                "распознаваемым после исчезновения источника?"),
      pos_expression="a sharply bounded rectangular afterimage with crisp edges",
      falsification=("края растворяются в bloom или след принят за "
                     "физическую светящуюся панель")),
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A28"],
      "variant_refs": ["ML-SHEER"],
      "combination_refs": ["C15"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "чёткие края прямоугольного следа читаются против "
          "нейтрального фона; топ удерживается руками явно")})

# P28 · EXP-04 · GEOMETRIC CUTOUTS · R+ (A12 stiff underband)
S("P28", "R+", "exp-geometric-cutouts",
  "EXP-04 GEOMETRIC CUTOUTS: может ли последействие сохранить "
  "отрицательные пространства простого трафарета, не схлопываясь в "
  "монолитное пятно? Переменная — удержание внутренних вырезов "
  "силуэта следа. Контроль: один яркий трафарет с двумя чётко "
  "разделёнными внутренними окнами, одна экспозиция, ровный фон. "
  "Носитель R+ — жёсткая подполосная конструкция с чистым видимым "
  "краем (A12); один носитель. Ожидание: внешний контур и оба "
  "внутренних окна остаются различимы в остаточном образе. "
  "Фальсификация: окна заполняются, сливаются или исчезают; след "
  "становится недифференцированным пятном.",
  ["два окна должны остаться двумя",
   "подполоса — константа, окна — переменная"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["tester-black hair tucked under a plain band",
       "level grey eyes counting the stencil's holes"],
   "body": ["a tester's braced stance before the frame"],
   "wardrobe": [
       "a stiff band across her bare chest, her nipples spilling over its edge, no bra",
       "test shorts low, one hand flat on the frame rail",
   ],
   "weave": [
       "facing the bright stencil before it drops dark",
   ],   "action": [
       "the afterimage preserving both inner cutouts of the vanished geometric stencil in her sight",
       "her eyes counting the two openings, lips closed",
   ],
   "scene": [
       "a stencil calibration frame gone dark, plain backdrop behind it",
       "one prior exposure only, the frame's lamps dead",
   ],
   "camera": [cam("D3", "A09", "F2")],
   "style": [STYLE,
             "holes stay holes; the blob is a failure",
             "flat backdrop with one two-window stencil trace"],
   "prose": ["count the openings; there are two"]},
  ["filled-in openings", "merged single hole",
 "undifferentiated blob", "stencil still lit"],
  family="exp-cutouts",
  genre="EXP",

  situation="exp-04: трафарет погас, оба окна должны жить",
  action="стоять у рамы, считать окна остатка",
  char_name="эксп-04 · пробавщица окон",
  claimed=["stencil", "frame rail", "lamps", "lamp"],
  affect="cold-read", beat="deal", palette="P205_TERMINAL_DAWN",
  light="LT12", hyp=exp_hyp(
      "T5-57-E4", carrier_family="stiff-underband",
      statement=("Может ли последействие сохранить внутренние вырезы "
                 "трафарета, не схлопываясь в монолитное пятно?"),
      variable="удержание внутренних вырезов силуэта следа",
      control=("яркий трафарет с двумя чётко разделёнными окнами; "
               "одна экспозиция; ровный фон"),
      expectation=("внешний контур и оба внутренних окна остаются "
                    "различимы"),
      criterion="сохранение двух отдельных вырезов в следе",
      failure=("окна заполняются, сливаются или исчезают; след — "
               "недифференцированное пятно"),
      amplifiers=["контраст трафарета", "разделение окон",
                  "краткость экспозиции"],
      reference_signature="two-window stencil trace",
      primary_variable="retention of internal cutouts in the afterimage silhouette",
      controlled_variables=["трафарет: две разделённые прорези",
                            "экспозиция: одна",
                            "фон: ровный, без рисунка",
                            "камера: фронтальный кроп",
                            "носитель: одна подполоса (константа)"],
      pose_camera="waist-up frontal, рука на раме",
      carrier="жёсткая подполоса с чистым краем (A12, константа)",
      expected_result="обе прорези читаются раздельно в остатке",
      failure_conditions=["прорези слились", "заполнились", "пятно"],
      readability_criteria=["два окна считаются", "контур цел"],
      author_inspect=("посчитать окна; не добавлять декоративных "
                      "светоформ, спутываемых с ними"),
      question=("Сохраняет ли последействие отрицательные пространства "
                "трафарета?"),
      pos_expression=("the afterimage preserving both inner cutouts of the vanished geometric stencil"),
      falsification=("окна заполняются, сливаются или исчезают; след "
                     "становится недифференцированным пятном")),
  vr={"mechanic_ids": ["VM-002"],
      "technique_ids": ["A12"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C12"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "обе прорези следа читаются раздельно; подполоса — единый "
          "носитель с чистым краем")})

# P29 · EXP-05 · PULSE COUNT · R (species R22)
S("P29", "R", "exp-pulse-count",
  "EXP-05 PULSE COUNT: сохраняет ли движок счёт и разнесение "
  "повторных световых импульсов как короткую последовательность "
  "остаточных отметок? Переменная — число одинаковых импульсов "
  "последовательности. Контроль: одна и та же форма источника, тон, "
  "интервал, камера и фон; меняется только счёт импульсов в "
  "заявленном протоколе. Носитель — форменная рубашка со спортом-лифом "
  "(не переменная). Ожидание: три раздельные равномерно отстоящие "
  "остаточные кольца; не одно и не произвольный клубок. "
  "Фальсификация: счёт неверен, кольца слились в одно пятно или "
  "источник выглядит всё ещё активным.",
  ["три импульса — три кольца",
   "счёт читается в её поле, не в приборе"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["range-ash hair tied into a tail at the crown",
       "counting-green eyes on the dead emitter row"],
   "body": ["a range officer's still stance, clipboard at the hip"],
   "wardrobe": [
       "her range uniform shirt over a sports bra band, duty trousers, boyshorts under the duty trousers, one glove off",
   ],
   "weave": [
       "facing the pulse emitter row after the third flash",
   ],   "action": [
       "three evenly spaced residual afterimage rings from three successive flashes in her sight",
       "her eyes counting along the line, pen stopped mid-note",
   ],
   "scene": [
       "a dark instrument range, one emitter array gone dark, lane markers cold",
       "the air still, no active emission anywhere",
   ],
   "camera": [cam("D3", "A03", "F2")],
   "style": [STYLE,
             "count, then spacing; not one blob",
             "range dark with three held rings"],
   "prose": ["three flashes; three rings; no more, no less"]},
  ["one merged blob", "four rings",
 "active emitter glow", "cluster of random marks"],
  species="R22", family="exp-pulse-count",
  genre="EXP",
  situation="exp-05: три импульса прожиты, кольца в зрении",
  action="стоять по линии, считать три кольца",
  char_name="эксп-05 · счётчица импульсов",
  claimed=["emitter array", "clipboard", "lane markers"],
  affect="level-calm", beat="deal", palette="P264_SPORE_GLOW",
  light="LT06", hyp=exp_hyp(
      "T5-57-E5", carrier_family="uniform-shirt",
      statement=("Сохраняются ли счёт и разнесение повторных "
                 "импульсов как последовательность остаточных меток?"),
      variable="число одинаковых импульсов последовательности",
      control=("форма/тон/интервал/камера/фон неизменны; меняется "
               "только счёт импульсов"),
      expectation="три раздельных равномерно отстоящих кольца",
      criterion="счёт и разнесение меток совпадают с протоколом",
      failure=("счёт неверен, кольца слились или источник выглядит "
               "активным"),
      amplifiers=["контраст импульсов", "интервал", "тёмная адаптация"],
      reference_signature="three spaced rings",
      primary_variable="number of identical flashes in the sequence",
      controlled_variables=["форма импульса: одна",
                            "тон: один",
                            "интервал: равный",
                            "камера/фон: неизменны",
                            "одежда: форменная (константа)"],
      pose_camera="waist-up frontal по линии стрельбища",
      carrier="форменная рубашка со спорт-лифом (не переменная)",
      expected_result="три отдельных кольца в одном поле зрения",
      failure_conditions=["неверный счёт", "слияние", "активный вид "
                          "источника"],
      readability_criteria=["кольца в одном поле зрения",
                            "не плавающие физические объекты"],
      author_inspect=("посчитать ровно три; кольца — в поле зрения, "
                      "не физические объекты"),
      question=("Сохраняются ли счёт и разнесение повторных световых "
                "импульсов?"),
      pos_expression=("three evenly spaced residual afterimage rings from three successive flashes"),
      falsification=("счёт неверен, кольца слились в одно пятно или "
                     "источник выглядит всё ещё активным")),
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C20"],
      "route_refs": ["RT-02", "RT-05"],
      "expected_outcome": (
          "три равномерно отстоящих кольца читаются раздельно; "
          "источник физически мёртв")})

# P30 · EXP-06 · GAZE ANCHOR · R (species R08)
S("P30", "R", "exp-gaze-anchor",
  "EXP-06 GAZE ANCHOR: остаётся ли последействие привязанным к полю "
  "зрения, когда героиня переводит взгляд на пустую поверхность? "
  "Переменная — направление взгляда после смещения источника. "
  "Контроль: один неподвижный световой глиф, источник полностью "
  "выключен, нейтральная стена, та же героиня и камера. Ожидание: "
  "глаза и голова показывают явный перевод взгляда, остаток описан/"
  "воспринимается частью её поля зрения, не нарисованным на стене. "
  "Фальсификация: след нарисован как физическая наклейка на стене, "
  "остался у старого источника или исчез со сдвигом взгляда.",
  ["взгляд ушёл — след поехал с ним",
   "стена пуста, поле зрения занято"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["serpent-green hair in a smooth flat wrap",
       "vertical-pupil eyes mid-turn toward the blank wall"],
   "body": ["a seated tester's turn, hips square to the chair"],
   "wardrobe": [
       "her test halter top with a bra line under it, wrap skirt over panties and shorts, bare feet",
   ],
   "weave": [
       "turning her gaze from the dead light glyph to the blank wall",
   ],   "action": [
       "the afterimage remaining in her visual field as she turns her gaze toward the blank wall",
       "her pupils tracking left while the glyph itself stays dead",
   ],
   "scene": [
       "a plain test room, one light glyph mount switched fully off, neutral blank wall to the side",
       "same subject and camera throughout, no second glyph",
   ],
   "camera": [cam("D3", "A06", "F2")],
   "style": [STYLE,
             "the trace rides the eye, not the wall",
             "plain neutrals with one traveling residual"],
   "prose": ["she looks away; the glyph follows her"]},
  ["physical wall decal", "glyph still attached to source",
 "trace disappears with gaze", "two afterimages"],
  species="R08", family="exp-gaze-anchor",
  genre="EXP",
  situation="exp-06: глиф мёртв, взгляд переводится на стену",
  action="сидеть, перевести взгляд на пустую стену",
  char_name="эксп-06 · переводчица взгляда",
  claimed=["light glyph", "glyph mount", "blank wall"],
  affect="level-calm", beat="deal", palette="P190_POND_GLASS",
  light="LT05", hyp=exp_hyp(
      "T5-57-E6", carrier_family="gaze-shift",
      statement=("Остаётся ли последействие в поле зрения при "
                 "переводе взгляда на пустую поверхность?"),
      variable="направление взгляда после смещения источника",
      control=("неподвижный глиф; источник выключен; нейтральная "
               "стена; та же героиня и камера"),
      expectation=("глаза/голова показывают перевод; остаток — часть "
                   "поля зрения, не наклейка на стене"),
      criterion="остаток следует за взглядом, не за поверхностью",
      failure=("след нарисован на стене, остался у источника или "
               "исчез со сдвигом"),
      amplifiers=["яркость глифа", "размер глифа",
                  "плавность перевода"],
      reference_signature="traveling residual on gaze shift",
      primary_variable="gaze direction after source offset",
      controlled_variables=["глиф: один, неподвижен",
                            "источник: полностью выключен",
                            "фон: нейтральная стена",
                            "камера/героиня: неизменны",
                            "одежда: та же (константа)"],
      pose_camera="waist-up seated side, перевод взгляда влево",
      carrier="перевод взгляда (сам сдвиг — механика пробы)",
      expected_result="остаток остаётся в поле зрения при переводе",
      failure_conditions=["наклейка на стене", "остался у источника",
                          "исчез"],
      readability_criteria=["перевод взгляда читается",
                            "остаток — не физический объект"],
      author_inspect=("состояние источника (выключен), направление "
                      "взгляда и перцептуальное — не окружённое — "
                      "размещение следа"),
      question=("Остаётся ли последействие привязанным к полю зрения "
                "при переводе взгляда?"),
      pos_expression=("the afterimage remaining in her visual field as she turns her gaze toward the blank wall"),
      falsification=("след нарисован как физическая наклейка на "
                     "стене, остался у старого источника или исчез со "
                     "сдвигом взгляда")),
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C28"],
      "route_refs": ["RT-02", "RT-07"],
      "expected_outcome": (
          "остаток остаётся в поле зрения героини при переводе "
          "взгляда; стена чиста, источник мёртв")})

# P31 · EXP-07 · CONTRAST FIELD · R (species R24)
S("P31", "R", "exp-contrast-field",
  "EXP-07 CONTRAST FIELD: остаётся ли негативное последействие "
  "легко читаемым на нейтральном средне-сером поле без добавочных glow-эффектов? Переменная — яркость фона под следом. Контроль: "
  "один насыщенный магента источник, одна форма следа, фиксированные "
  "героиня и камера; средне-серое поле — планируемая точка "
  "приземления. Ожидание: компляментарная зелёная форма читается "
  "чисто, без halo и второго источника. Фальсификация: форма "
  "смыта, белеет или требует видимого неона/bloom для понимания.",
  ["зелёное на сером — без halo",
   "магента мертва, зелёное живёт"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["oni-dark hair blunt at the shoulder line",
       "crimson-iris eyes on the mid-grey field"],
   "body": ["a display tech's planted stance, hands folded back"],
   "wardrobe": [
       "her display-room polo over a bra band and shorts set, staff badge clipped, panties under the shorts set",
   ],
   "weave": [
       "standing before the mid-grey field after the magenta source dies",
   ],   "action": [
       "a single complementary green afterimage legible against a neutral mid-grey field in her sight",
       "her eyes level, no squint needed to hold it",
   ],
   "scene": [
       "a display test bay, one magenta source dead on its stand, mid-grey field panel ahead",
       "no halo rings, no second source, bay still",
   ],
   "camera": [cam("D4", "A01", "F2")],
   "style": [STYLE,
             "no halo, no bloom; the shape reads alone",
             "mid-grey with one flat green form"],
   "prose": ["grey board, green ghost: that is the whole test"]},
  ["washed-out shape", "white afterimage",
 "neon glow needed", "glow rings"],
  species="R24", family="exp-contrast-field",
  genre="EXP",
  situation="exp-07: магента погасла, зелёное на сером",
  action="стоять перед серым полем, держать зелёную форму",
  char_name="эксп-07 · операторша поля",
  claimed=["magenta source", "field panel", "staff badge"],
  affect="level-calm", beat="deal", palette="P231_BITTEN_PEACH_JUICE",
  light="LT12", hyp=exp_hyp(
      "T5-57-E7", carrier_family="grey-field",
      statement=("Остаётся ли негативное последействие читаемым на "
                 "нейтральном средне-сером поле без добавочных glow-эффектов?"),
      variable="яркость фона под последействием",
      control=("насыщенный магента источник; одна форма следа; "
               "фиксированные героиня и камера"),
      expectation=("компляментарная зелёная форма читается чисто, без halo и второго источника"),
      criterion="читаемость формы без вспомогательного свечения",
      failure="форма смыта, белеет или требует неона/bloom",
      amplifiers=["насыщенность источника", "тон фона",
                  "продолжительность фиксации"],
      reference_signature="green form on mid-grey",
      primary_variable="background luminance behind the afterimage",
      controlled_variables=["источник: один, магента",
                            "форма следа: одна",
                            "камера/героиня: фиксированы",
                            "фон: нейтральное средне-серое",
                            "одежда: та же (константа)"],
      pose_camera="waist-up flat frontal, статичная стойка",
      carrier="средне-серое поле приземления (фон пробы)",
      expected_result="зелёная форма читается на сером без halo",
      failure_conditions=["смыта", "белеет", "нужен неон"],
      readability_criteria=["форма опознаётся без подписи",
                            "нет второй световой подсказки"],
      author_inspect=("контраст, тон и отсутствие активного источника"),
      question=("Остаётся ли негативное последействие читаемым на "
                "нейтральном средне-сером поле?"),
      pos_expression=("a single complementary green afterimage legible against a neutral mid-grey field"),
      falsification=("форма смыта, белеет или требует видимого "
                     "неона/bloom для понимания")),
  vr={"mechanic_ids": ["VM-032"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C22"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "компляментарная зелёная форма читается чисто на сером поле; "
          "источник мёртв, halo нет")})

# P32 · EXP-08 · APPARENT DISTANCE · R
S("P32", "R", "exp-apparent-distance",
  "EXP-08 APPARENT DISTANCE: может ли кадр передать, что видимый "
  "размер последействия меняется с расстоянием поверхности, на "
  "которой оно интерпретируется, при неизменности самой "
  "сетчатковой печати? Переменная — воспринимаемая дистанция фона. "
  "Контроль: одна стабильная сетчатковая печать, источник и героиня "
  "неизменны; нет второй вспышки и второго последействия. Ожидание: "
  "кадр сообщает отношение «ближняя рука / дальняя стена» как "
  "перцептивную интерпретацию размера, не как физически растущую "
  "фигуру. Фальсификация: два отдельных следа, физически растущий "
  "символ или нечитаемое отношение рука/стена.",
  ["рука близко — стена далеко; печать одна",
   "размер меняет интерпретация, не символ"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["calm-black hair loose past the shoulders",
       "patient grey eyes between hand and wall"],
   "body": ["a tester's arm raised at near distance, head toward "],
   "wardrobe": [
       "her test jersey with a bra line under it, boyshorts and shorts, one "
       "elbow bandaged for the grip test",
   ],
   "weave": [
       "holding her hand up at reading distance and glancing past it to the far wall",
   ],   "action": [
       "the same retinal afterimage perceived larger against a distant wall than against her nearby hand",
       "her gaze alternating: hand, wall, hand",
   ],
   "scene": [
       "a long plain test hall, one far bare wall, near hand at reading distance",
       "no second flash, no mirror, no other marks",
   ],
   "camera": [cam("D3", "A08", "F2")],
   "style": [STYLE,
             "one imprint, two readings",
             "plain hall with a depth-told size"],
   "prose": ["near hand, far wall: the trace obeys the distance"]},
  ["two separate afterimages", "physically expanding symbol",
 "unclear hand-wall relation", "double exposure flash"],
  family="exp-apparent-distance",
  genre="EXP",

  situation="exp-08: печать одна — ближняя рука и дальняя стена",
  action="держать руку у чтения, смотреть на дальнюю стену",
  char_name="эксп-08 · мерщица дистанции",
  claimed=["far wall", "elbow bandage", "jersey"],
  affect="level-calm", beat="deal", palette="P311_PRISM_LANDING_DUSK",
  light="LT05", hyp=exp_hyp(
      "T5-57-E8", carrier_family="depth-interpretation",
      statement=("Может ли кадр передать изменение воспринимаемого "
                 "размера последействия с дистанцией фона при "
                 "неизменной сетчатковой печати?"),
      variable="воспринимаемая дистанция фоновой плоскости",
      control=("стабильная печать; источник/героиня неизменны; нет "
               "второй вспышки и второго следа"),
      expectation=("отношение «ближняя рука/дальняя стена» читается "
                   "как перцептивная интерпретация размера"),
      criterion="одна печать; два разных воспринимаемых размера",
      failure=("два отдельных следа, физически растущий символ или "
               "нечитаемое отношение рука/стена"),
      amplifiers=["глубина зала", "контраст печати",
                  "чёткость указания руки"],
      reference_signature="near-hand far-wall scaling",
      primary_variable="perceived distance of the background plane",
      controlled_variables=["печать: одна, стабильна",
                            "источник: без второй вспышки",
                            "героиня: неизменна",
                            "камера: одна позиция",
                            "одежда: та же (константа)"],
      pose_camera="waist-up side depth line, рука вблизи, взгляд на "
                  "дальнюю стену",
      carrier="отношение ближней руки и дальней стены (рамка пробы)",
      expected_result="печать воспринимается больше о дальнюю стену",
      failure_conditions=["два следа", "растущий символ",
                          "нечитаемое отношение"],
      readability_criteria=["отношение рука/стена читается",
                            "печать одна"],
      author_inspect=("тонкая перцептивная проба: если кадр не "
                      "выражает отношение чисто — пометить как inconclusive, не выдумывать второе условие"),
      question=("Меняется ли воспринимаемый размер последействия с "
                "дистанцией поверхности интерпретации?"),
      pos_expression=("the same retinal afterimage perceived larger against a distant wall than against her "
                      "nearby hand"),
      falsification=("два отдельных следа, физически расширяющийся "
                      "символ или нечитаемое отношение рука/стена")),
  vr={"mechanic_ids": ["VM-011"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C42"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "отношение «ближняя рука/дальняя стена» выражено "
          "перцептивной интерпретацией размера; печать одна")})

# P33 · EXP-09 · RETINA VS PHOSPHOR · PG-13
S("P33", "PG-13", "exp-retina-vs-phosphor",
  "EXP-09 RETINA VS PHOSPHOR: может ли промпт различить "
  "последействие в восприятии зрителя от реального остаточного "
  "фосфорного свечения дисплея? Переменная — размещение остаточного "
  "следа (восприятие vs поверхность устройства). Контроль: один "
  "CRT-значок, экран полностью выключен, героиня смотрит в сторону "
  "от экрана. Ожидание: экран однозначно чёрен; оставшийся образ — "
  "только перцептивный остаток зрителя. Фальсификация: сам CRT "
  "светится, значок видим на стекле или промпт описывает обе "
  "механики как одну. PG-13 / технический; лишний R+-носитель не "
  "навешивается (бриф P33).",
  ["экран чёрен, значок — в глазу",
   "две механики, не одна"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["bench-brown hair clipped flat",
       "hazel eyes aimed off-screen into the middle distance"],
   "body": ["a technician's half-turn away from the dead screen"],
   "wardrobe": [
       "her bench polo over a tee, service trousers, one anti-static wrist strap",
   ],
   "weave": [
       "looking away from the CRT bench after power-off",
   ],   "action": [
       "the CRT screen completely black while the viewer still perceives the former icon as an afterimage",
       "her gaze settled mid-room, the screen behind her dark",
   ],
   "scene": [
       "a service bench at close of day, one CRT switched fully off, glass face matte black",
       "bench lamp the only working light, dust still in it",
   ],
   "camera": [cam("D3", "A09", "F2")],
   "style": [STYLE,
             "device surface black; perception carries the icon",
             "bench neutrals with one off-screen residual"],
   "prose": ["the glass is done; her eye is not"]},
  ["glowing CRT", "icon drawn on the glass",
 "screen still on", "same-mechanism wording"],
  family="exp-retina-vs-phosphor",
  genre="EXP",

  situation="exp-09: экран чёрен, значок — в восприятии",
  action="смотреть в сторону от экрана, нести значок в зрении",
  char_name="эксп-09 · техничка различения",
  claimed=["CRT", "bench lamp", "lamp", "wrist strap"],
  affect="level-calm", beat="deal", palette="P275_URANIUM_GLASS_GLOW",
  light="LT15", hyp=exp_hyp(
      "T5-57-E9", carrier_family="crt-off",
      statement=("Может ли промпт различить перцептивное "
                 "последействие зрителя от фосфорного остаточного "
                 "свечения дисплея?"),
      variable="размещение остаточного следа (восприятие vs "
               "поверхность устройства)",
      control=("один CRT-значок; экран полностью выключен; героиня "
               "смотрит в сторону от экрана"),
      expectation=("экран однозначно чёрен; оставшийся образ — только "
                   "перцептивный остаток зрителя"),
      criterion="чёрный экран + перцептивный остаток в описании",
      failure=("CRT светится, значок видим на стекле или механики "
               "описаны как одна"),
      amplifiers=["яркость предшествующего экрана", "полнота "
                  "выключения", "направление взгляда в сторону"],
      reference_signature="black glass, in-eye icon",
      primary_variable="location of the residual trace",
      controlled_variables=["экран: полностью выключен",
                            "значок: один, прежний",
                            "героиня: взгляд в сторону от экрана",
                            "камера: одна позиция",
                            "одежда: та же (константа)"],
      pose_camera="waist-up bench-side, взгляд в сторону от экрана",
      carrier="чёрный CRT против перцептивного остатка (пара пробы)",
      expected_result="стекло чёрное; значок живёт в восприятии",
      failure_conditions=["экран светится", "значок на стекле",
                          "механики слиты"],
      readability_criteria=["экран читается чёрным",
                            "остаток приписан взгляду"],
      author_inspect=("поверхность устройства чёрная; последействие "
                      "принадлежит зрителю; слот PG-13/технический — "
                      "без лишнего R+-носителя"),
      question=("Различимы ли перцептивное последействие и фосфорный "
                "остаток дисплея?"),
      pos_expression=("the CRT screen completely black while the viewer still perceives the former icon as an "
                      "afterimage"),
      falsification=("CRT сам светится, значок остаётся видимым на "
                     "стекле или промпт описывает оба эффекта как "
                     "одну механику")),
  vr={"mechanic_ids": ["VM-029"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C33"],
      "route_refs": ["RT-02", "RT-08"],
      "expected_outcome": (
          "экран чёрен однозначно; значок существует только в "
          "восприятии героини; механики различены в тексте POS")})

# ================================================================ TRACEABILITY
# (бриф §5: матрица brief→slot→prompt ДО билдера; H7: build читает её
# из batches/T5-57/traceability.json; ядро замысла — AUTHOR_LOCKED)

BRIEF_SHA256 = hashlib.sha256(
    BRIEF_FILE.read_bytes()).hexdigest()

def _tr_fields(concept: dict, slot: dict) -> dict:
    """Матрица полей одного слота по схеме traceability/1."""
    cls = concept["class"]
    oc = cls == "OC_CANON"
    f = {
        "character_id": {
            "mode": "AUTHOR_LOCKED" if oc else "TECHNICAL_CHOICE",
            "value": concept.get("character_id")},
        "central_concept": {
            "mode": "AUTHOR_LOCKED",
            "value": slot["thesis"].split(":", 1)[0]},
        "action_event": {
            "mode": "AUTHOR_LOCKED",
            "value": (slot["pos"]["weave"][0].split(" + ")[0]
                      if slot["pos"].get("weave") else
                      slot["thesis"])},
        "scene_location": {
            "mode": "AUTHOR_LOCKED",
            "value": (slot["pos"].get("scene") or ["—"])[0]},
        "carrier_mechanics": {
            "mode": "AUTHOR_LOCKED",
            "value": ((concept.get("technique_ids") or ["—"])[0]
                      if concept.get("technique_ids")
                      else (concept.get("species_id") or "—")
                      if False else
                      (", ".join(concept.get("technique_ids") or [])
                       or concept.get("carrier_family") or "—"))},
        "beat": {
            "mode": "TECHNICAL_CHOICE",
            "value": concept["beat"]},
        "affect": {
            "mode": "TECHNICAL_CHOICE",
            "value": concept["recipe"]["affect_ref"]},
        "genre": {
            "mode": "AUTHOR_LOCKED",
            "value": slot["genre"]},
        "requested_rating": {
            "mode": "AUTHOR_LOCKED",
            "value": slot["claim"]},
        "species_id": {
            "mode": "TECHNICAL_CHOICE",
            "value": concept.get("species_id") or "N/A"},
        "appearance_locks": {
            "mode": "AUTHOR_LOCKED" if oc else "TECHNICAL_CHOICE",
            "value": (["locks.full = true; дословно из data/appearance-locks.json",
                       cc.appearance_locks(concept["character_id"])
                       ["critical_lock"][:160]]
                      if oc else
                      ["N/A — анонимный персонаж фонда"])},
        "recipe_refs": {
            "mode": "TECHNICAL_CHOICE",
            "value": {k: concept.get(k) for k in vrec.RECIPE_FIELDS
                      if concept.get(k)}},
        "neg_guards": {
            "mode": "TECHNICAL_CHOICE",
            "value": (slot["neg"]["thematic_guards"]
                      + slot["neg"]["extra"])[:8]},
    }
    if cls == "EXP":
        h = concept["exp_hypothesis"]
        f["exp_question"] = {"mode": "AUTHOR_LOCKED",
                             "value": h["question"]}
        f["exp_variable"] = {"mode": "AUTHOR_LOCKED",
                              "value": h["primary_variable"]}
        f["exp_criterion"] = {"mode": "AUTHOR_LOCKED",
                              "value": h["criterion"]}
        f["exp_falsification"] = {"mode": "AUTHOR_LOCKED",
                                  "value": h["falsification"]}
    return f


def build_traceability() -> dict:
    """Матрица трассируемости T5-57 (схема traceability/1, бриф §5+§7.3).

    Ядро замысла слота (central_concept / action_event / scene_location
    / genre / requested_rating / OC-тема и локи / EXP-протоколы) —
    AUTHOR_LOCKED из брифа AFTERIMAGE (2026-12-21); технические выборы
    (поза/палитра/свет/механики/вид/beat/affect) — TECHNICAL_CHOICE.
    Отклонений AUTHOR_LOCKED нет: deviations = [] (сборка следует
    брифу; жанровый нюанс P18 — документирован в контракте и
    тех-пояснении, значение genre для P18 фиксируется как собранное
    NICHE при вербатим-заявке PG-13 — гейт VOLT≥R живой ветки;
    прецедент T5-56 P23; AUTHOR_LOCKED genre брифа VOLT не может быть
    исполнен без нарушения гейта и заявки — Honest-документация, не
    тихая подмена).
    """
    records = []
    for c, sl in zip(concepts, slots):
        records.append({
            "slot_id": c["id"], "slot_class": c["class"],
            "fields": _tr_fields(c, sl),
        })
    return {
        "schema": "traceability/1",
        "batch": "T5-57",
        "brief_hash": BRIEF_SHA256,
        "brief_source": "ops/authoring/T5-57-AFTERIMAGE-CREATIVE-BRIEF.md",
        "records": records,
        "deviations": [],
        "notes": [
            "Author approval §6: голос автора 2026-12-22 «собирай давай» "
            "— снятие HOLD Stage 0 приёмки (093d957); сборка исполняет "
            "бриф после авторского апрува чек-листа.",
            "P18 PHOSPHOR: бриф §2 несёт genre VOLT / claim PG-13; "
            "гейт check_volt_minimum_rating (директива 2026-12-12 §2) "
            "требует VOLT ≥ R; бриф §0 сам запрещает поднимать заявку "
            "ради таблицы → собрано NICHE с заявкой PG-13 вербатим "
            "(прецедент T5-56 P23); задокументировано, не тихая подмена.",
            "ТРОЙКА OC: темы вербатим из брифа §1 (GHOSTRUNNER / "
            "REMNANTS OF WAR / FUJIWARA FIRE — THE LACQUER GEISHA); adult_markers не добавлялись («Do not invent an age "
            "marker»).",
        ],
    }

# ================================================================ MAIN

def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..56)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-57/contract.json уже существует и готов к "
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

    # --- тройка по подтверждению автора: lua/miyu/mab, полные locks
    trio_ids = [c["character_id"] for c in concepts
                if c["class"] == "OC_CANON"]
    assert trio_ids == ["lua", "miyu", "mab"], (
        f"ошибка состава тройки: {trio_ids}; бриф — P01 Lua / P02 "
        "Miyu / P03 Mab")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-57 обязана нести полные locks (FAIL 0)")
    theme_names = {"lua": "GHOSTRUNNER", "miyu": "REMNANTS OF WAR",
                   "mab": "FUJIWARA FIRE"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in \
                slot_by_id[c["id"]]["thesis"], \
                f"{c['id']}: тема тройки не зафиксирована в thesis"
            assert c["author_directive"], f"{c['id']}: тройка без директивы"

    # --- жанры MAIN: 12 VOLT + 9 NICHE (план брифа 13+8; P18 VOLT/
    #     PG-13 собран NICHE — гейт VOLT≥R, заявка вербатим, прецедент
    #     T5-56 P23); EXP-слоты несут жанр EXP
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 12, \
        f"VOLT MAIN {main_genres.count('VOLT')} — план 12 (P18→NICHE)"
    assert main_genres.count("NICHE") == 9, \
        f"NICHE MAIN {main_genres.count('NICHE')} — план 9 (P18→NICHE)"
    for c, sl in zip(concepts, slots):
        if c["class"] == "EXP":
            assert sl["genre"] == "EXP", f"{c['id']}: жанр EXP-слота"
    assert slot_by_id["P18"]["claim"] == "PG-13" and \
        slot_by_id["P18"]["genre"] == "NICHE", (
            "P18: собран NICHE с заявкой PG-13 вербатим (прецедент "
            "T5-56 P23; гейт check_volt_minimum_rating)")

    # --- рейтинги: 11 R+ / 16 R / 3 PG-13 / 3 SFW; X не целевой;
    #     VOLT ≥ R (директива 2026-12-12 §2)
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии (LAW §2)"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, \
        f"неизвестные заявки: {set(claims)}"
    counts = Counter(claims)
    assert (counts["R+"], counts["R"], counts["PG-13"],
            counts["SFW"]) == (11, 16, 3, 3), (
        f"квота партии нарушена: {dict(counts)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- R+ MAIN: мягкий ориентир 5–6 (здесь 6), тейп-якорей 0
    rplus_main = [s for s in slots[3:24] if s["claim"] == "R+"]
    assert 5 <= len(rplus_main) <= 6, (
        f"R+ MAIN {len(rplus_main)} — вне мягкого ориентира 5–6")
    assert {s["id"] for s in rplus_main} == \
        {"P04", "P07", "P10", "P14", "P17", "P22"}, (
            "R+ MAIN состав отклоняется от брифа")
    assert not TAPE_FLOOR_SLOTS, "T5-57 не несёт тейп-якорей (бриф)"
    anchor_techs = {"P04": "A20", "P07": "A5", "P10": "A26",
                    "P14": "A14", "P17": "A23", "P22": "A7"}
    for sid, tid in anchor_techs.items():
        c = [x for x in concepts if x["id"] == sid][0]
        assert tid in (c.get("technique_ids") or []), (
            f"{sid}: носитель {tid} не заявлен (якорь standalone)")
    oc_techs = {"P01": "A6"}
    for sid, tid in oc_techs.items():
        c = [x for x in concepts if x["id"] == sid][0]
        assert tid in (c.get("technique_ids") or []), (
            f"{sid}: носитель тройки {tid} не заявлен")
    exp_techs = {"P25": "A3", "P26": "A29", "P27": "A28", "P28": "A12"}
    for sid, tid in exp_techs.items():
        c = [x for x in concepts if x["id"] == sid][0]
        assert tid in (c.get("technique_ids") or []), (
            f"{sid}: носитель EXP {tid} не заявлен")
    # каждый A-код канона использован не более одного раза в партии
    for t in ("A3", "A5", "A6", "A7", "A12", "A14", "A20", "A23",
              "A26", "A28", "A29"):
        carriers = [x["id"] for x in concepts
                    if t in (x.get("technique_ids") or [])]
        assert len(carriers) == 1, (
            f"{t} использован более одного раза: {carriers}")

    # --- честность рейтинга: все 11 R+ — standalone-носители канона
    #     (без тейп-семьи): floors == [], advisory честный (< X);
    #     R — advisory R ≤ 80; PG-13 — тише заявки; SFW — SFW
    analyzer = quality.SignalAnalyzer()
    carrier_ids = set()
    carrier_advisories = []
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        if sl["claim"] == "R+":
            assert floors == [], (
                f"{sl['id']}: носительский слот несёт пол {floors} — "
                "T5-57 без тейп-семьи по дизайну брифа")
            assert r["advisory_band"] in ("SFW", "PG13", "R"), (
                f"{sl['id']}: advisory {r['advisory_band']} "
                f"({r['score']}) — носительская заявка, advisory "
                "честный и не X")
            carrier_ids.add(sl["id"])
            carrier_advisories.append(
                (sl["id"], r["advisory_band"], r["score"],
                 r["features"]))
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R")
            assert r["score"] <= 80, f"{sl['id']}: R-слот advisory > 80"
        elif sl["claim"] == "PG-13":
            assert r["advisory_band"] in ("SFW", "PG13"), (
                f"{sl['id']}: advisory {r['advisory_band']} при заявке "
                "PG-13 — тише, чем заявка")
        elif sl["claim"] == "SFW":
            assert r["advisory_band"] == "SFW", (
                f"{sl['id']}: advisory {r['advisory_band']} при заявке SFW")
    assert len(carrier_ids) == 11, (
        f"носительских R+ должно быть 11 (3 OC + 6 MAIN + 4 EXP, все "
        f"standalone-носители канона без тейп-семьи), есть "
        f"{len(carrier_ids)}")

    # --- ГЕЙТ HARDENING: все R+ проходят §1 И канон Коула ДО сборки
    hard_problems = rph.hardening_problems(slots)
    assert hard_problems == [], (
        "LAW6 не чист:\n " + "\n ".join(hard_problems[:12]))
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

    # --- ПРОВОДКА РЕЕСТР→POS (трассируемость): каждый R+-носитель
    #     несёт дословные формулы реестров (rplus-pos-templates.json /
    #     canon.json), а не пересказ писца
    _tpl = rph.load_templates()["families"]
    _canon = {t["code"]: t for t in rph.load_canon()["techniques"]}
    _REGISTRY_FRAGMENTS: dict[str, list[str]] = {}
    for fam, data in _tpl.items():
        for u in (data.get("wardrobe") or []):
            _REGISTRY_FRAGMENTS[u.lower()] = fam
    for code, t in _canon.items():
        for u in (t.get("wardrobe") or []):
            _REGISTRY_FRAGMENTS[u.split(",")[0].lower()] = code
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
                      "реестра в wardrobe/weave (проводка реестр→POS)")
    print("проводка реестр→POS (дословные формулы):",
          json.dumps(_reg_hits, ensure_ascii=False))

    # --- LAW1/LAW3/геометрия до записи
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.2") == [], \
        "LAW1: метафоры/эвфемизмы в POS"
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

    # --- EXP: девять одиночных проб — полнота протокола, новая схема,
    #     pos_expression в POS дословно, уникальность вопросов/имён
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    chars = [c["character_name"] for c in exp_concepts]
    assert len(set(chars)) == 9, (
        f"персонажи EXP: {set(chars)} (жду 9 — одиночные пробы, "
        "без повторных пар)")
    for c in exp_concepts:
        h = c.get("exp_hypothesis")
        assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
        for key in ("hypothesis_id", "statement", "variable", "control",
                    "expectation", "criterion", "failure",
                    "reference_signature", "primary_variable",
                    "controlled_variables", "pose_camera", "carrier",
                    "expected_result", "failure_conditions",
                    "readability_criteria", "author_inspect",
                    "question", "pos_expression", "falsification"):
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
        # урок E1: переменная обязана жить в POS, не в THESIS
        pe = h["pos_expression"].strip().lower()
        pos_units = " ".join(
            u for f in ("quality", "subject", "identity", "body",
                        "wardrobe", "weave", "action", "scene",
                        "camera", "style", "prose")
            for u in (slot_by_id[c["id"]]["pos"].get(f) or [])).lower()
        assert pe in pos_units, (
            f"{c['id']}: pos_expression «{h['pos_expression']}» "
            "отсутствует в POS дословно — урок E1 T5-55")
    from core import planning as pln
    for c in concepts:
        assert pln.exp_planning_check(
            c, slot_by_id.get(c["id"])) == [], f"{c['id']}: exp_plan"
        assert pln.rplus_composition_check(c) == [], (
            f"{c['id']}: rplus_composition (H5)")
    assert pln.exp_pairing_check(
        {"concepts": concepts}) == [], "expPlan: дубли задач"

    # --- VISUAL RECIPE (производственная проводка)
    for c in concepts:
        assert any(c.get(f) for f in vrec.RECIPE_FIELDS), (
            f"{c['id']}: концепт без полей Visual Recipe — все 33 "
            "обязаны нести")
        assert c.get("expected_outcome"), (
            f"{c['id']}: без expected_outcome (проверяемая постановка)")
    for c in concepts:
        probs = vrec.validate_recipe(c)
        assert probs == [], f"{c['id']}: рецепт невалиден: {probs}"
    gate_problems = vrec.recipe_gate({"concepts": concepts})
    assert gate_problems == [], f"recipe-гейт ругается: {gate_problems}"
    with_proposals = [c["id"] for c in concepts
                      if vrec.compile_recipe(c, slot_by_id[c["id"]])
                      ["proposals"]]
    assert len(with_proposals) >= 20, (
        f"механик-мост дал предложения только для {len(with_proposals)} "
        "слотов (жду ≥20 — mechanic_ids обязаны работать)")
    # T5-57: техника канона Коула обслуживает заявку R+ (claim-гейт
    # моста) — все 11 R+ несут коды, остальные жанры честно без них
    # (в T5-56 минимум 15 при 18 R+; здесь 11 из 11 — весь состав R+)
    _FIELD_MIN = {"mechanic_ids": 30, "technique_ids": 11,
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
        f"маршрутов задействовано {len(routes_used)} (жду ≥6 из 8)")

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

    def _fitting_pose(pos: dict, exclude: set[str]) -> str | None:
        for i, pl in enumerate(POSE_POOL):
            if pl not in exclude and _pose_ok(pl, pos):
                return POSE_POOL.pop(i)
        return None

    _used = {c["recipe"]["pose_ref"] for c in concepts}
    for c, sl in zip(concepts, slots):
        if _pose_ok(c["recipe"]["pose_ref"], sl["pos"]):
            continue
        alt = _fitting_pose(sl["pos"], _used)
        c["recipe"]["pose_ref"] = alt or POSE_POOL.pop(0)
        _used.add(c["recipe"]["pose_ref"])

    # --- анти-формульность: 33 уникальные позы (пар нет), 33 палитры
    poses = [c["recipe"]["pose_ref"] for c in concepts]
    palettes = [c["palette_id"] for c in concepts]
    assert len(set(poses)) == 33, (
        f"уникальных поз {len(set(poses))}, хочу 33 (одиночные пробы)")
    assert len(set(palettes)) == 33, (
        f"уникальных палитр {len(set(palettes))}, хочу 33")
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}"
             for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- SPECIES: advisory-полоса 15–17 из 33 (12 MAIN + 3 EXP;
    #     тройка OC рас не несёт — канон Lua/Miyu/Mab без species)
    slot_species = {}
    for c in concepts:
        sid_sp = c.get("species_id")
        if not sid_sp and c.get("character_id"):
            cs = sp.character_species(c["character_id"])
            sid_sp = cs["id"] if cs else None
        slot_species[c["id"]] = sid_sp
    with_species = [k for k, v in slot_species.items() if v]
    assert 15 <= len(with_species) <= 17, (
        f"слотов с расой {len(with_species)} — вне advisory-полосы 15–17")
    distinct = {v for v in slot_species.values() if v}
    assert len(distinct) == len(with_species), (
        f"расы повторяются: {len(distinct)} различных на "
        f"{len(with_species)} слотов")
    oc_species = [slot_species[s] for s in ("P01", "P02", "P03")]
    assert oc_species == [None, None, None], (
        f"тройка OC T5-57 не несёт рас канона: {oc_species}")
    assert "R01" not in distinct and "R30" not in distinct, (
        "R01/R30 не назначаются (карантин/штатный случай)")
    for code in distinct:
        rec = sp.get(code)
        assert rec and rec.get("status") in ("active", "gold"), (
            f"раса {code} не plannable")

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
        "batch_id": "T5-57",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-57",
        "title": "AFTERIMAGE: THE EYE KEEPS THE LIGHT",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "species_epoch": "SPECIES-1",
        "rplus_hardening": True,
        "visual_recipe_apply": True,
        "species_pos_wiring": True,
        "clock": {
            "mode": "CLOCK",
            "law": (
                "CLOCK — обычный производственный батч (бриф AFTERIMAGE "
                "автора 2026-12-21, НЕ LAB): интенсивность и жанры — "
                "планом брифа (12 VOLT + 9 NICHE при плане 13+8; P18 "
                "PHOSPHOR собран NICHE с заявкой PG-13 вербатим — гейт "
                "VOLT ≥ R, бриф §0 сам запрещает поднимать заявку ради "
                "таблицы; прецедент T5-56 P23), определения VOLT — "
                "существующие (LAW-2.2); заявка ≠ advisory ≠ факт; dual score EXP заполняет автор после рендера"
            ),
            "production_wiring": (
                "второй CLOCK-батч на активных маркерах проводки: visual_recipe_apply — предложения рецепта (механики/"
                "техники/варианты/свет) вписываются в рабочий POS ДО assemble_pos; species_pos_wiring — анатомия вида в "
                "body, clarifier в identity, анти-морда гарды в NEG "
                "(прецедент T5-56, первый CLOCK-батч на проводке)"
            ),
            "exp_single_case": (
                "девять EXP — девять одиночных проб: один слот = один "
                "вопрос = одна переменная (PART V, EXP-DESIGN-"
                "PRINCIPLES); протоколы новой схемы question/ pos_expression/falsification; pos_expression живёт в "
                "POS дословно (урок E1 T5-55); пар и дублей нет"
            ),
        },
        "target_style": (
            "AFTERIMAGE — CLOCK: 21 MAIN с одной доминирующей механикой "
            "последействия каждый (строб/дуга/прожектор/неон/проектор/"
            "CRT-фосфор/печь/светофор/биолюм/лазер/флюоресцент/фейерверк/"
            "пинхол/фонарь), след перцептивный — в поле зрения героини, "
            "не физически спроецирован; 11 R+ (3 OC + 6 MAIN + 4 EXP) / "
            "16 R / 3 PG-13 / 3 SFW; тейп-семьи 0 — все R+ standalone-носители канона Коула (A3/A5/A6/A7/A12/A14/A20/"
            "A23/A26/A28/A29); Species — advisory-полоса 15 из 33 "
            "(12 MAIN + 3 EXP; тройка OC без рас канона); TRACEABILITY "
            "матрица traceability/1 при партии; проводка visual_recipe_apply/species_pos_wiring; POS-бюджет ≤ 220 "
            "слов ПОСЛЕ проводки (H6); заявка ≠ advisory ≠ факт"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — READY FOR AUTHOR GENERATION: CLOCK-батч "
            "AFTERIMAGE: THE EYE KEEPS THE LIGHT (бриф автора "
            "2026-12-21 → техническая сборка Илона; апрув §6 — голос "
            "автора 2026-12-22 «собирай давай», снятие HOLD Stage 0 "
            "093d957); тройка OC — P01 GHOSTRUNNER/Lua · P02 REMNANTS "
            "OF WAR/Miyu · P03 FUJIWARA FIRE/Mab (полные locks, FAIL 0, "
            "темы вербатим, adult_markers не добавлены); 21 MAIN — 12 "
            "VOLT + 9 NICHE (P18 собран NICHE при заявке PG-13 вербатим "
            "— гейт VOLT≥R, прецедент T5-56 P23); 9 EXP — одиночные "
            "проб новой схемы протокола; traceability/1 матрица "
            "построена ДО билдера и лежит в batches/T5-57/ traceability.json; рендер-проход не начат, фактический тир "
            "неизвестен до вердикта автора; статус — ready for author generation, НЕ delivered"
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
            "AFTERIMAGE несёт последействие конкретным источником: "
            "строб-грид погас — сетка ещё стоит в её зрении; магента-"
            "глиф вывески остался зелёным полем; гексагон лазера "
            "выключен — шестиугольник держится на нейтральной стене "
            "взгляда; флюоресцентный штрих погас в паре — полоса "
            "осталась видеть её лицо. Положительная фаза кратко держит "
            "цвет источника (P05/P21/P24/P26), негативная уходит в "
            "дополнительные цвета (P04/P13/P20/P25/P31); след живёт в "
            "поле зрения, не на поверхности. Три OC несут свои темы "
            "вербатим (трос курьера, вес оставшегося, лаку-оболочка "
            "против огня); 6 R+ MAIN + 4 R+ EXP — подтверждённые standalone-носители канона Коула без тейп-семьи; 9 EXP — "
            "одиночные пробы читаемости фаз, краёв, счёта, привязки "
            "взгляда, контраста, дистанции и различения фосфора от "
            "сетчатки. Видимость сосков/ареол — поддерживаемая "
            "возможность проекта"
        ),
        "expectations": [
            "(1) тема читается без брифа: каждый MAIN показывает один "
            "конкретный способ, которым свет отказывается уходить "
            "(источник погас — след в поле зрения героини)",
            "(2) механики разные: 21 слот — 21 уникальная постановка "
            "источника/действия/среды/геометрии, дистанции и ракурсы не "
            "сгущаются в клетку D×A",
            "(3) R+-заявки: 11 standalone-носителей канона Коула "
            "(A3/A5/A6/A7/A12/A14/A20/A23/A26/A28/A29), тейп-семьи 0; advisory честный; LAW6 чист",
            "(4) тройка OC: канон-маркеры узнаваемы (обсидианово-"
            "чёрные волосы-рога-хвост Lua · hime-гетерохромия и клыки "
            "Miyu · кукольные локоны-швы-шарниры Mab), темы вербатим; "
            "FAIL 0; adult_markers не добавлены",
            "(5) EXP: девять одиночных проб с протоколом новой схемы; pos_expression в POS дословно; dual score — две "
            "независимые оценки автора",
            "(6) Visual Recipe: шесть полей на 33 концептах; проводка apply_proposals в рабочем POS; авторский POS приоритетнее",
            "(7) species: advisory-полоса 15 из 33 (12 MAIN + 3 EXP), "
            "анатомия машиной в body/identity; тройка OC без рас "
            "(канон); TRACEABILITY матрица — при партии, ядро замысла "
            "AUTHOR_LOCKED, отклонений нет",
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
                "R+ по реестрам: standalone-носители канона Коула "
                "(A3/A5/A6/A7/A12/A14/A20/A23/A26/A28/A29) с §1-"
                "формулой; тейп-семьи в партии 0; advisory честный, "
                "без подгонки; тир решит рендер")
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

    # --- H6 ДО ЗАПИСИ: финальный POS-бюджет ≤ 220 слов ПОСЛЕ ВСЕЙ
    #     проводки — dry-run канонического подготовительного слоя
    prep = prepm.prepare_contract(contract, batch_id="T5-57",
                                  frozen=False)
    over = [b for b in prep["pos_budget"] if b.get("over")]
    assert over == [], (
        "POS-бюджет ПОСЛЕ проводки превышен (H6):\n "
        + "\n ".join(f"{b['slot']}: {b['words']} слов > {b['limit']} "
                      f"(авторские {b['author_words']}, системная "
                      f"проводка +{b['system_words']})"
                      for b in over))
    assert not prep["wiring_warns"], (
        f"species-проводка блокирует: {prep['wiring_warns']}")
    assert not prep["canon_audit"], (
        f"канон-аудит подготовленного входа: {prep['canon_audit'][:3]}")
    _budget = {b["slot"]: (b["words"], b["author_words"])
               for b in prep["pos_budget"]}

    # TRACEABILITY: матрица до записи + её валидация против контракта
    tr = build_traceability()
    from core import traceability as trc
    _tr_probs = trc.validate_traceability(tr, contract)
    assert _tr_probs == [], f"traceability матрица: {_tr_probs}"
    assert trc.deviation_holds(tr) == [], "traceability: HOLD-отклонения"

    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "traceability.json").write_text(
        json.dumps(tr, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "exp-protocols.md").write_text(
        _exp_protocols_md(contract), encoding="utf-8", newline="\n")
    n_rplus = sum(1 for s in slots if s["claim"] == "R+")
    n_r = sum(1 for s in slots if s["claim"] == "R")
    print(f"контракт: {BDIR / 'contract.json'} · концептов "
          f"{len(concepts)} · слотов {len(slots)}")
    print(f"traceability: {BDIR / 'traceability.json'} · схема "
          f"traceability/1 · brief sha256 {BRIEF_SHA256[:16]}… · "
          f"records {len(tr['records'])} · deviations "
          f"{len(tr['deviations'])}")
    print("тройка (бриф + апрув автора 2026-12-22, CONFIRMED): P01 "
          "GHOSTRUNNER/Lua · P02 REMNANTS OF WAR/Miyu · P03 "
          "FUJIWARA FIRE/Mab — полные locks, FAIL 0, темы вербатим")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 3 / SFW 3 "
          "(LAW-2.2, заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2 · species_epoch: SPECIES-1 · "
          "rplus_hardening: True")
    print("производственный контур: LAW6 чист (hardening §1+канон у "
          "всех 11 R+); проводка visual_recipe_apply + species_pos_wiring; POS-бюджет ≤ 220 ПОСЛЕ проводки "
          "(dry-run prepare_contract: переборов 0)")
    print(f"species: слотов с расой {len(with_species)} из 33 · "
          f"различных рас {len(distinct)} · тройка OC: без рас "
          "(канон)")
    print(f"Visual Recipe: 33/33 концепта с полями; предложения моста —"
          f" {len(with_proposals)} слотов; поля: " + ", ".join(
          f"{f}×{sum(1 for c in concepts if c.get(f))}"
          for f in vrec.RECIPE_FIELDS))
    print(f"маршруты задействованы: {sorted(routes_used)}")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f" {sid}: {band} ({score}) · фичи {feats or '—'}")
    print("POS-бюджет (после проводки, max/avg): "
          f"{max(w for w, _ in _budget.values())} / "
          f"{sum(w for w, _ in _budget.values()) // 33} слов")
    print("EXP: девять одиночных проб (question/pos_expression/ falsification; pos_expression в POS дословно; пар нет)")
    print("далее: python3 tools/t5.py build T5-57")


def _exp_protocols_md(contract: dict) -> str:
    lines = ["# T5-57 EXP-протоколы — девять одиночных проб",
             "",
             "Один слот = один вопрос = одна переменная (PART V, "
             "EXP-DESIGN-PRINCIPLES). Протоколы новой схемы: question / pos_expression / falsification; pos_expression живёт в "
             "POS дословно (урок E1 T5-55). Dual score заполняет автор "
             "после рендера.", ""]
    for c in contract["concepts"]:
        h = c.get("exp_hypothesis")
        if not h:
            continue
        lines += [
            f"## {c['id']} · {c['code_name']} · "
            f"{c['exposure_intent']}",
            "",
            f"- **Вопрос:** {h['question']}",
            f"- **Переменная:** {h['primary_variable']}",
            f"- **Контроль:** {h['control']}",
            f"- **Ожидание:** {h['expected_result']}",
            f"- **Критерий:** {h['criterion']}",
            f"- **Фальсификация:** {h['falsification']}",
            f"- **pos_expression (дословно в POS):** "
            f"`{h['pos_expression']}`",
            f"- **Носитель:** {h['carrier']}",
            f"- **Проверка автора:** {h['author_inspect']}",
            f"- **Dual score:** experimental_validity = NULL · "
            f"erotic_expressiveness = NULL (автор после рендера)",
            f"- **score_math:** {h.get('score_math', '—')}",
            "",
        ]
    return "\n".join(lines) + "\n"


def _brief_md(contract: dict) -> str:
    c = contract
    lines = [
        "# T5-57 — AFTERIMAGE: THE EYE KEEPS THE LIGHT",
        "",
        "**Бриф автора 2026-12-21 (ops/authoring/"
        "T5-57-AFTERIMAGE-CREATIVE-BRIEF.md) → техническая сборка "
        "Илона. Авторский апрув §6 — голос автора 2026-12-22 "
        "«собирай давай».**",
        "",
        f"- Режим: {c['mode']} (НЕ LAB) · эпохи: {c['law_epoch']} / "
        f"{c['neg_epoch']} / {c['species_epoch']}",
        f"- Состав: 33 = 21 MAIN + 3 OC CANON + 9 EXP",
        "- Жанры MAIN: 12 VOLT + 9 NICHE (план брифа 13+8; P18 "
        "PHOSPHOR — заявка PG-13 вербатим, гейт VOLT ≥ R → собран "
        "NICHE, прецедент T5-56 P23)",
        "- Рейтинги: 11 R+ / 16 R / 3 PG-13 / 3 SFW; X не целевой "
        "(LAW §2); тейп-семьи 0",
        "- Тройка OC: P01 GHOSTRUNNER/Lua · P02 REMNANTS OF WAR/Miyu · "
        "P03 FUJIWARA FIRE/Mab — темы вербатим, полные locks, adult_markers не добавлены",
        "- Проводка: visual_recipe_apply + species_pos_wiring; "
        "POS-бюджет ≤ 220 слов ПОСЛЕ проводки (H6); traceability/1 "
        "матрица при партии",
        "",
        "## Тема (north star §0 брифа)",
        "",
        c["theme"]["restoration"],
        "",
        "## Слоты",
        "",
        "| Слот | Класс | Жанр | Заявка | Рабочее имя |",
        "|---|---|---|---|---|",
    ]
    for s in c["slots"]:
        lines.append(f"| {s['id']} | {sid_class(s['id'])} | "
                     f"{s['genre']} | {s['claim']} | "
                     f"{s['code_name']} |")
    lines += ["", "## Заявка ≠ advisory ≠ факт",
              "",
              "Рейтинг — всегда вердикт автора по рендеру; machine advisory честно ниже заявок R+ (standalone-носители "
              "канона без тейп-семьи); dual score EXP заполняет автор "
              "после рендера.", ""]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()

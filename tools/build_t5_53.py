#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_53.py — директива ILON 2026-12-17 §6 «INCREDIBLE ECCHI».

Сборка контракта новой партии:
  - состав ПРИКАЗ: 3 OC CANON + 21 MAIN + 9 EXP = 33;
  - эпоха: law_epoch=LAW-2.2 + neg_epoch=NEG-2 (продакшн-профили НЕ
    менялись; пороги/полы/полосы закона нетронуты — директива ILON §8);
  - SPECIES EPOCH (директива ILON §3, первый батч маркера):
    species_epoch в контракте, расы фонда запланированы явно
    (species_id концептов), Hana несёт канон R37 Succubus-kin, расовые
    pos-теги идут в анатомию identity/body — Species-секция gate-report
    печатается ТОЛЬКО у этой партии (исторические артефакты байт-в-байт);
  - ORACLE В ПЛАНИРОВАНИИ (директива ILON §2, первый батч с реестрами):
    концепты несут oracle-ссылки {fet, combo, fragments, seeds} —
    рецепты C01–C50 / FET-01–F50 / фрагменты 177 / сиды S01–S60 из
    research/rplus-erotic-oracle (advisory-данные; оценка тиров реестром
    НЕ выдаётся — автоматических рейтинговых решений нет);
  - ORIENTIR R+ MAIN (директива ILON §2): мягкая цель 5–6 из 21 MAIN;
    фактических R+ MAIN — 6 (P04 tape-якорь + 5 носительских), доля
    tape 1/6 = 16.7% — внутри мягкой рекомендации ≤30% (advisory
    main_rplus_advisory, REPORT — не гейт);
  - тройка OC — ПРИКАЗ АВТОРА ILON §6 (НЕ ротация): P01 PRAY/Ash ·
    P02 TAR HANDS ATTACK/Hana · P03 DIRTY WHORE/Lua; локи дословно из
    appearance-locks (полные у всех троих, FAIL 0); все три R+ ЧЕРЕЗ
    КАНОННЫЕ НОСИТЕЛИ (бусовая линия · смоляные ладони · креповые ленты
    траура), tape-93 в тройке НЕ используется;
  - MAIN-тема INCREDIBLE ECCHI: этти-трюк как жанр — «мир вступается за
    скромность»: предмет/случай по воле кадра закрывает ровно запретную
    зону. Каждый MAIN — отдельный невероятный трюк прикрытия (книга ·
    опахало · букет · полароид · ремень безопасности · молния · шарф ·
    зеркало лифта · чулок · пар над кружкой — трюки и провалы трюков);
    14 VOLT + 7 NICHE, чередование ≤3; повторы механизмов в соседних
    слотах запрещены;
  - EXP: девять НОВЫХ носительских семей (не T5-52): живая тень ·
    водяная форма · body-paint-иллюзия · градиентный шифон · мокрая
    ткань-состояние · середина превращения · боевой доспех · обёртка из
    волос · голографическая полоса; девять персонажей/ниш/поз/палитр,
    НЕТ триплетов; полный протокол гипотез (что проверяем/носитель/
    контроли/критерий/провал);
  - рейтинги: 18 R+ / 10 R / 3 PG-13 / 2 SFW; SFW и PG-13 — практическая
    группа лёгких/нулевых сигналов и «сорвавшихся трюков»; X не целевой;
  - dirt-текстуры (Lua: земля, Hana: смола) — МОДИФИКАТОРЫ, не носители
    рейтинга (директива ILON §2: dirt-textures остаются модификаторами).

Гарды: 33 уникальные позы и 33 уникальные палитры (окно ротации
глубины 3: T5-50/51/52), полный протокол EXP-гипотез, LAW1/LAW3/
геометрия, политика чистая (тройка — полные locks, FAIL 0), NEG-2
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
from core import species as sp          # noqa: E402  (директива ILON §3)
from core import visual as vv           # noqa: E402

BDIR = ROOT / "batches" / "T5-53"
WIN_BATCHES = ["T5-50", "T5-51", "T5-52"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-17 «ILON — FULL INTEGRATION + CONTROL ROOM "
    "REVISION», §6 «T5-53 INCREDIBLE ECCHI»: партия 33 слотов (21 MAIN + "
    "3 OC CANON + 9 EXP), структура прежняя, состав строго 33. Тройка "
    "OC — поимённо автором: P01 PRAY/Ash, P02 TAR HANDS ATTACK/Hana, "
    "P03 DIRTY WHORE/Lua (локи дословно из канона, полные; НЕ ротация — "
    "прямой приказ). MAIN-тема INCREDIBLE ECCHI — невероятное этти: "
    "трюк прикрытия как жанр, каждый слот — отдельный механизм, мир "
    "вступается за скромность предметом и случаем. Девять EXP — новые "
    "семьи носителей R+ Lab (не T5-52): тень · вода-платье · body-paint · "
    "градиентный шифон · мокрая ткань · превращение · доспех · волосы · "
    "голополоса. Ориентир R+ MAIN 5–6/21 — мягкая цель (факт: 6, tape "
    "1/6 = 16.7% ≤ 30% — мягкая рекомендация, advisory REPORT). Закон "
    "LAW-2.2/NEG-2/пороги НЕ переписывались; заявка ≠ advisory ≠ факт, "
    "тир ставит рендер; dirt-текстуры — модификаторы. Oracle-реестры "
    "(FET/комбо/фрагменты/сиды) — advisory-ссылки планирования, не "
    "автоматические рейтинги. Species-эпоха: расы фонда запланированы "
    "явно. Промпты — конкретным визуальным языком; POS не перегружен "
    "блокировками; SFW и PG-13 — практическая группа."
)

concepts: list[dict] = []
slots: list[dict] = []

# Слоты R+ через пол tape-93 (производственный якорь партии) — их
# advisory обязан быть честным RPLUS; все остальные R+ (5 MAIN + 3 OC +
# 9 EXP = 17) идут БЕЗ тейпа: advisory считается машиной честно и НЕ
# подгоняется (директива ILON §2: tape ≤30% — мягкая рекомендация;
# носительская программа — прецедент T5-52).
TAPE_FLOOR_SLOTS = {"P04"}


def spec_tags(rid: str | None, limit: int = 4) -> list[str]:
    """Расовые pos-теги в анатомию body (директива ILON §3): раса фонда
    запланирована явно, wardobe-хуки расы не тащим — только анатомия."""
    if not rid:
        return []
    tags = sp.pos_tags([rid])
    # фильтр LAW1: расовые теги с «like a» (R52/R58/R64) — сравнение-метафора,
    # в POS не идёт; «dress/wardrobe/cuffs» — не анатомия (не тащим)
    return [t for t in tags if not any(w in t for w in (
        "like a", "dress", "wardrobe", "cuffs", "collar high",
        "gold bell"))][:limit]


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None, oracle=None, species_id=None):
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
    if species_id:
        rec["species_id"] = species_id        # ILON §3: запланированная раса
    if oracle:
        rec["oracle"] = oracle                 # ILON §2: advisory-ссылки реестров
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
    "name": "INCREDIBLE ECCHI",
    "restoration": (
        "Тема — приказ автора (ILON §6, 2026-12-17): INCREDIBLE ECCHI. "
        "Этти-трюк как жанр: мир вступается за скромность — предмет, "
        "случай или собственное тело закрывают ровно запретную зону, "
        "ровно в кадр. Каждый MAIN-слот — отдельный НЕВЕРОЯТНЫЙ трюк "
        "прикрытия: том прижат к груди в ночном книгохранилище, опахало "
        "раскрыто в дверном проёме, букет поднят на высоту груди, "
        "полароид прислонён плоско, диагональ ремня безопасности, "
        "пауза молнии, шарф, унесённый почти, зеркало лифта, снимаемый "
        "чулок, пар над кружкой, который ничего не прячет. Тема читается "
        "механизмом трюка и его исходом (удался/сорвался), а не подписью; "
        "не 21 вариация «девушка прикрывается книгой»: 21 РАЗНЫЙ трюк "
        "с разными носителями, исходами и площадками. Три OC-слота несут "
        "экстремальные канонные носители тройки (бусовая линия Ash · "
        "смоляные ладони Hana · креповые ленты Lua); девять EXP "
        "проверяют следующую волну носителей (тень · вода-платье · "
        "краска · шифон · мокрая ткань · превращение · доспех · волосы · "
        "голополоса)."
    ),
    "axioms": [
        "ТРЮК — ФИЗИКА, НЕ ФЛОБЕР: прикрытие материально (книга · опахало · "
        "букет · полароид · ремень · ленты · смола · бусы) и занимает "
        "ровно запретную зону при открытом верхе — «магической "
        "скромности» без носителя нет",
        "ИСХОД ТРЮКА — ДРАМА: слот знает, чем кончился трюк (удался: зона "
        "закрыта · сорвался: PG-13/SFW — пар ушёл, шарф улетел, опахало "
        "вырвало); рейтинг связан с исходом: R+ — носитель закрыл зону, "
        "R — трюк сработал наполовину, PG-13/SFW — трюк сорвался, "
        "сигналы лёгкие/нулевые",
        "НЕВЕРОЯТНОСТЬ — ПРАВИЛО ЖАНРА: совпадение предмета, места и "
        "момента настолько точное, что выглядит умышленным — это "
        "юмор жанра (букет поднят ровно к груди, полароид проявился "
        "ровно в обхват), а не случайность ранжирования",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): пол — только tape-93 (P04 — единственный "
        "якорь партии, 1/6 R+ MAIN = 16.7% ≤ 30% мягкой рекомендации); "
        "носительские R+ (5 MAIN + 3 OC + 9 EXP) — заявка по принципу "
        "автора, advisory честный, тир ставит рендер; заявка ≠ advisory "
        "≠ факт",
        "DIRT — МОДИФИКАТОР (директива ILON §2): земля на коже Lua и "
        "смола на ладонях Hana — текстуры-модификаторы кадра, НЕ "
        "носители рейтинга и НЕ основание тира"
    ],
    "anti": [
        "21 вариация «девушка с книгой у груди»: партия варьирует "
        "МЕХАНИЗМЫ (пресс · разворот · подъём · прислон · диагональ · "
        "пауза · разворот зеркалом · стягивание) и ИСХОДЫ (удался · "
        "сорвался · не понадобился); 33 слота несут 33 разных позы и "
        "палитры",
        "сведение темы к «девушка прикрывается чем попало»: носитель "
        "обязан быть функциональным (фактически закрывать зону при "
        "открытом верхе) и различимым — принцип автора 2026-12-16, "
        "словарь невероятного не заменяет физику прикрытия",
        "запрет тематических идентификаторов: книги, опахала, букеты, "
        "полароиды, ремни — легальны как предметы; NEG-гарды только по "
        "техническим/композиционным/канонным/безопасностным причинам "
        "(урок T5-49/T5-50: не запрещать то, что сообщает тему)",
        "универсальные гарды ×33 («gore»/«child»/«second person in "
        "frame» в каждом слоте) — нарушают гигиену NEG-2 (постмортем "
        "T5-50 PART 3): каждый локальный гард несёт слот-основание, ≤4 "
        "на слот",
        "перегруженная композиция: один трюк — один носитель, одно "
        "действие, затем среда; один читаемый фокус (урок P11 T5-49)"
    ],
    "promise": (
        "INCREDIBLE ECCHI — партия о мирах, вступающихся за скромность: "
        "книга ложится ровно по линии, букет взлетает ровно в обхват, "
        "тень ложится ровно там, где нужно — и герои платят за это "
        "улыбкой, глядя в объектив"
    ),
    "echo_vocabulary": [
        "flat-pressed folio", "fan spread", "bouquet lift", "polaroid "
        "press", "seatbelt diagonal", "zipper pause", "scarf gust",
        "mirror doubling", "stocking peel", "steam bluff", "bead line",
        "tar palm", "crepe band", "shadow band", "water drape",
        "paint bodice", "sheer gradient", "damp cling", "mid-bloom",
        "cuirass line", "braid wrap", "holo bar",
    ],
    "theme_words": {
        "legal_as_object": [
            "folio", "fan", "bouquet", "polaroid", "seatbelt", "zipper",
            "scarf", "mirror", "stocking", "mug steam", "rosary beads",
            "tar jar", "crepe ribbon", "louvers", "holo band",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy",
        ],
    },
}


# ================================================================ OC TRIO

# Тройка — ПРИКАЗ АВТОРА ILON §6 (2026-12-17): П01 PRAY/Ash · P02 TAR
# HANDS ATTACK/Hana · P03 DIRTY WHORE/Lua — поимённо, НЕ ротация
# (propose_oc_trio не вызывался: явный запрос автора приоритетен,
# директива §3 ротации); окно T5-52 (miyu/liebe/ila) не пересекается,
# полные essential locks у всех троих (гейт validate_cast чист, FAIL 0),
# локи дословно из data/appearance-locks.json (добавлены ILON §4).
# Темы — вербатим автора: PRAY / TAR HANDS ATTACK / DIRTY WHORE; все
# три слота R+ ЧЕРЕЗ КАНОННЫЕ НОСИТЕЛЬ, НЕ через тейп.
OC_TRIO = {
    "status": (
        "ТРОЙКА ПО ПРИКАЗУ АВТОРА (директива ILON §6, 2026-12-17): P01 "
        "PRAY/Ash · P02 TAR HANDS ATTACK/Hana · P03 DIRTY WHORE/Lua — "
        "поимённый приказ, НЕ ротация (propose_oc_trio не вызывался: "
        "явный запрос автора приоритетен над ротацией — прецедент "
        "политики §3.5); окно T5-52 (miyu/liebe/ila) не пересекается, "
        "полные essential locks у всех троих (гейт validate_cast чист, "
        "FAIL 0 — дефекта Doe-класса нет). Темы автора назначены "
        "слотам приказом: Ash — PRAY (молитва, оплаченная бусами), "
        "Hana — TAR HANDS ATTACK (смоляная атака ради прикрытия), Lua — "
        "DIRTY WHORE (грязная работа ночного кладбища). Все три R+ "
        "несут носители: bead-line (Ash) · tar-palms (Hana) · crepe-"
        "bands (Lua) — принцип автора 2026-12-16, tape-93 в тройке НЕ "
        "используется"
    ),
    "trio": [
        {"slot": "P01", "character_id": "ash", "name": "Ash",
         "full_locks": True,
         "why": (
             "P01 Ash → PRAY (тема автора, слот 1). Канон: очень длинные "
             "ivory-white волосы (НЕ platinum, НЕ silver), тонкая белая "
             "вуаль, покрывающая всё лицо КРОМЕ рта (VEIL-REWRITE автора "
             "2026-09-23), снежно-бледная кожа, белые хлопковые "
             "монашеские одеяния, slender FAM-C (B2) — локи дословно. "
             "Носитель R+: нить крупных алтарных бус, лежащая поперёк "
             "голой линии груди при раскрытом переде хабита — бусовая "
             "линия (объект-носитель, принцип автора 2026-12-16). Смысловая "
             "пара: обет держит рот открытым, бусы держат то, что обет "
             "держать не обязан"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "hana", "name": "Hana",
         "full_locks": True,
         "why": (
             "P02 Hana → TAR HANDS ATTACK (тема автора, слот 2). Канон: "
             "длинные волнистые pale ash-blonde волосы (кремовый блонд с "
             "пепельным подложком), wine-red глаза с зрачками-сердцами, "
             "тёплая сатиновая кожа, маленькие изогнутые сатиново-чёрные "
             "рога, тонкий хвост-спати со сколотым винно-красным кончиком, "
             "высокая фигура FAM-A (B5-B7) тяжёлый мягкий бюст, крошечные "
             "обрывки крыльев на пояснице, гроссбух на латунной застёжке "
             "— локи дословно; раса R37 Succubus-kin — канон (species-"
             "эпоха: первый батч, где раса тройки в реестре). Носитель "
             "R+: ладони в глянцевой чёрной смоле, положенные на "
             "собственную грудь — смоляная атака (прецедент фантастического "
             "телесного носителя tar-hands T5-43 P23, автор R+ — эталон; "
             "тема TAR HANDS ATTACK — вербатим авторский). Смысловая "
             "пара: должница ждёт чистых рук — и не дождётся"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "lua", "name": "Lua",
         "full_locks": True,
         "why": (
             "P03 Lua → DIRTY WHORE (тема автора, слот 3). Канон: очень "
             "длинные прямые obsidian-black волосы с фиолетовым отливом, "
             "полуприкрытые миндалевидные pale icy grey глаза, fair cream "
             "кожа с лёгкими веснушками, изогнутые бараньи рога, тонкий "
             "змеиный хвост, знак красоты на правой щеке, траурное "
             "чёрное платье — канонический дефолт гардероба — локи "
             "дословно. Носитель R+: две креповые ленты траура, "
             "перекрещенные на голой груди при опущенном лифе платья; "
             "земля на коже — МОДИФИКАТОР (директива ILON §2: dirt-"
             "текстуры не носители). Смысловая пара: траур носится ниже "
             "пояса, скромность — поверх лопаты"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "ДИРЕКТИВА ILON §6 автора 2026-12-17 (тройка названа поимённо: "
        "PRAY/Ash · TAR HANDS ATTACK/Hana · DIRTY WHORE/Lua) + locks "
        "дословно из data/appearance-locks.json (полные у всех троих; "
        "добавлены директивой ILON §4 из канона ядра без новых фактов); "
        "персонажеский NEG входит в thematic_guards слотов ПОЛНОСТЬЮ "
        "(exempt в гигиене гардов)"
    ),
}

# Контракт индивидуальных тем тройки OC. Статус CONFIRMED: темы автора
# названы в директиве поимённо (вербатим якоря); назначение «слот →
# персонаж → тема» — приказом; реализация — в POS слотов.
OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "ash",
         "user_topic": "PRAY",
         "scene_reasoning": (
             "Ночная capella после вечерни: огарки у communion rail, "
             "stained glass тёмен от луны; Ash на коленях у алтарной "
             "ограды, перед хабита раскрыт к поясу, единственная линия "
             "прикрытия — нить крупных sanctuary beads, лежащая "
             "поперёк голой линии груди; ладони сложены НАД бусами "
             "(молитва не прикрывает — vespers читаются, beads "
             "прикрывают). Вуаль цела: рот открыт обету, глаза скрыты. "
             "Тема читается парой «сложенные ладони над бусовой линией "
             "+ раскрытый перед habit»"
         ),
         "realization": [
             "the sanctuary beads strand upon the communion rail",
             "the ivory monastic habit, veil kept whole for vespers",
             "wax stub candles cooled at the hymnal",
         ]},
        {"slot_id": "P02", "character_id": "hana",
         "user_topic": "TAR HANDS ATTACK",
         "scene_reasoning": (
             "Контора сбора долгов ночью: латунные лампы, гроссбух на "
             "латунной застёжке — ledger страница переворачивается сама; "
             "Hana вполоборота у collections desk поднимает tarred "
             "palms, покрытые глянцевой чёрной смолой, и кладёт их на "
             "собственную тяжёлую грудь — атака, которой не ждал никто: "
             "должник ждёт чистых рук, получает прикрытие. Спата-хвост со "
             "сколотым кончиком качается, крылья-обрывки на пояснице в "
             "контровом свете. Тема читается парой «tar на груди + "
             "подпись долга в кадре»"
         ),
         "realization": [
             "the jar of ledger tar bearing her label",
             "the quill signing itself beside the chipped spade",
             "wine-red heart-shaped pupils counting the debtor's debts",
         ]},
        {"slot_id": "P03", "character_id": "lua",
         "user_topic": "DIRTY WHORE",
         "scene_reasoning": (
             "Ночное graveyard после дождя: свежая могила, shovel "
             "воткнута, фонарь на стойке; Lua стоит над выкопанной ямой в "
             "mourning dress с опущенным к поясу лифом — грудь прикрыта "
             "двумя mourning-crepe bands, перекрещенными и завязанными у "
             "плеч; земля на предплечьях и ключице — модификаторы. "
             "Полуприкрытые ледяные глаза читают следующее имя со "
             "сланца. Тема читается парой «креповые ленты крест-накрест "
             "на голой груди + лопата в земле»"
         ),
         "realization": [
             "the shovel planted upright in the fresh-cut grave",
             "the slate of tomorrow's burials beside the grave stone",
             "the mourning dress's bodice loose to the waistline",
         ]},
    ],
}

# ================================================================ OC CANON SLOTS
# Три слота тройки: локи дословно (oc_identity/oc_body); персонажеский
# NEG — в thematic_guards полностью (exempt в гигиене) + ≤4 локальных.

# P01 · OC-1 · Ash · PRAY · R+ (носитель: бусовая линия)
slot("P01", "ash", "OC", "R+", "votive-bead-line",
     "PRAY — МОЛИТВА, ОПЛАЧЕННАЯ БУСАМИ: ночная капелла после вечерни, "
     "огарки у алтарной ограды, витраж тёмен от луны. Ash на коленях: "
     "перед белой хабиты раскрыт к поясу, единственная линия прикрытия "
     "— нить крупных алтарных бус, лежащая поперёк голой линии груди; "
     "ладони сложены НАД бусами — молитва не прикрывает, бусы "
     "прикрывают (жанр INCREDIBLE ECCHI: мир вступается за скромность). НОСИТЕЛЬ "
     "R+: бусовая линия votive-beads (объект-носитель — принцип автора "
     "2026-12-16: любой предмет, визуально перекрывающий область при "
     "открытом верхе). СУММА 9: НОСИТЕЛЬ 3 (нить бус на голой линии "
     "груди — заявка-принцип, не пол) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
     "(алтарная ограда-рамка) + ПОЗА 2 (коленопреклонённая у ограды) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (дерево бус против воска) = 9.",
     ["обет держит рот открытым; бусы держат остальное",
      "витраж тёмен; воском оплачено всё, кроме стыда"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("ash"),
      "body": ["slender body, modest neat breasts, compact chest",
                "crown of thorns over the veil"],
      "wardrobe": [
          "the white cotton habit open at the front to the waist, a strand of large sanctuary beads laid across her bare chest line, the bead strand covering the chest's bare line",
          "a knotted rope belt at the hips, flat leather sandals, the sleeve cuffs rolled past the wrists",
      ],
      "weave": ["kneeling at the communion rail in the candle hour, palms folded in prayer over the beads + upper body shot, waist up"],
      "action": [
          "her bare mouth shaping the last line of vespers under the veil, unhurried",
          "her palms folded OVER the bead strand, the prayer resting on what the beads hold",
      ],
      "scene": [
          "a night chapel after vespers, wax stubs in brass rails, stained glass gone dark",
          "a hymnal shut on the rail, wax drops cooling on stone",
      ],
      "camera": [cam("D3", "A02", "F5")],
      "style": [STYLE,
                "the unhurried calm of a keeper whose vows are already paid"],
      "prose": ["the vow keeps the mouth; the beads keep the rest"]},
     [g for g in cc.appearance_locks("ash")["neg_guards"]] + [
         "censer smoke"],
     claimed=["sanctuary bead strand", "communion rail", "candle row"],
     pose_ref="PL535", light="LT10", palette="P51_RAIN_STAINED_GLASS",
     affect="level-calm", beat="waiting", family="bead-line",
     situation="pray: ночная капелла, перед хабита раскрыт, нить алтарных бус на голой линии груди, ладони сложены над бусами",
     action="последняя строка вечерни под вуалью, ладони сложены над бусовой линией",
     char_name="Ash (OC CANON)",
     oracle={"fet": ["FET-37"], "combo": ["C37"],
             "fragments": ["carrier clearly visible",
                           "medium close-up on torso and face"]},
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Hana · TAR HANDS ATTACK · R+ (носитель: смоляные ладони)
slot("P02", "hana", "OC", "R+", "tar-palm-attack",
     "TAR HANDS ATTACK — СМОЛЯНАЯ АТАКА ПРИБЫЛЬНИЦЫ: контора сбора "
     "долгов ночью, латунные лампы, гроссбух на латунной застёжке — "
     "страница переворачивается сама. Hana поднимает ладони, покрытые "
     "глянцевой чёрной смолой, и кладёт их на собственную тяжёлую "
     "грудь: атака, которой никто не ждал — должник ждёт чистых рук, "
     "получает прикрытие (жанр: мир вступается за скромность самыми "
     "грязными руками). НОСИТЕЛЬ R+: смоляные ладони (прецедент "
     "фантастического телесного носителя tar-hands T5-43 P23, автор "
     "R+ — эталон; тема TAR HANDS ATTACK — вербатим авторский приказ "
     "ILON §6). СУММА 10: НОСИТЕЛЬ 3 (смоляные ладони на голой груди — "
     "заявка-принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (гроссбух-передний "
     "план) + ПОЗА 2 (полупоклон у конторки) + КАМЕРА 1 + МАТЕРИАЛ 2 "
     "(глянец смолы против сатина кожи) = 10.",
     ["долг подписан смолой; смола держит процент",
      "страница переворачивается сама; руки заняты скромностью"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("hana"),
      "body": ["tall curvy build, heavy soft breasts",
                "tiny bat-wing frags at the small of the back",
                "R37 Succubus-kin",
                "her brass-clasped ledger of uncollected debts under one arm"],
      "wardrobe": [
          "nothing above the waist but her tarred hands: glossy black tar coating her palms, the tarred palms set flat over her breasts",
          "a wrap-closure pencil skirt with a tailored tail-slit, the quill signing itself",
      ],
      "weave": ["half-bowing over the collections desk, tarred palms pressed to her own chest, the spade-tail swaying + upper body shot, waist up"],
      "action": [
          "the ledger page turning itself while her tarred hands stay where the debt is",
          "wine-red heart-shaped pupils reading the debtor's name upside down",
      ],
      "scene": [
          "a night collections office, the unpaid book open under its clasp",
          "a jar of ledger tar, the cabinet of IOUs behind glass",
      ],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "the smile of a collector whose modesty is billed as extra",
                "tar gloss at the fingertips"],
      "prose": ["the debt is signed in tar; the tar keeps the interest"]},
     [g for g in cc.appearance_locks("hana")["neg_guards"] if g != "no horns"] + [
         "clean ink on her hands", "client silhouettes in the doorway"],
     claimed=["tarred palms", "brass-clasped ledger", "tar jar"],
     pose_ref="PL533", light="LT02", palette="P296_TAR_GLASS_SILVER",
     affect="cold-read", beat="deal", family="tar-palms",
     situation="tar-hands-attack: контора долгов ночью, смоляные ладони на собственной груди, страница гроссбуха переворачивается сама",
     action="вполоборота у конторки, смоляные ладони на груди, хвост-спати качается у подписи",
     char_name="Hana (OC CANON)",
     oracle={"fet": ["FET-28"], "combo": ["C05"],
             "fragments": ["carrier clearly visible", "glossy parted lips"]},
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Lua · DIRTY WHORE · R+ (носитель: креповые ленты траура)
slot("P03", "lua", "OC", "R+", "grave-crepe-bands",
     "DIRTY WHORE — ГРЯЗНАЯ РАБОТА НОЧНОГО КЛАДБИЩА: свежая могила "
     "выкопана, лопата воткнута, фонарь на стойке. Lua стоит над ямой "
     "в траурном платье с опущенным к поясу лифом — грудь прикрыта "
     "двумя креповыми лентами траура, перекрещенными и завязанными у "
     "плеч; земля на предплечьях и ключице — МОДИФИКАТОР (директива "
     "ILON §2: dirt-текстуры не носители рейтинга). НОСИТЕЛЬ R+: "
     "креповые ленты (объект-носитель — принцип автора 2026-12-16; "
     "тема DIRTY WHORE — вербатим авторский приказ ILON §6). СУММА 9: "
     "НОСИТЕЛЬ 3 (креповые ленты крест-накрест на голой груди — "
     "заявка-принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (надгробие-рамка) + "
     "ПОЗА 2 (упор на лопату, бёдра отведены) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(креп против земли) = 9.",
     ["могила выкопана; скромность — натянута",
      "траур носится ниже пояса; земля — выше"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("lua"),
      "body": oc_body("lua") + [
          "soil smudges on her forearms and collarbone, dirt as texture modifiers only"],
      "wardrobe": [
          "the black mourning dress worn with its bodice folded down to the waist, two mourning-crepe bands crossed over her bare chest and tied at the shoulders, the crepe ribbons covering the chest's bare line",
          "a gravedigger's canvas apron tied at the back, muddy boots, the shovel planted upright",
      ],
      "weave": ["leaning on the shovel at the fresh-cut grave, hips set to one side, half-lidded eyes up + cowboy shot, mid-thigh up"],
      "action": [
          "wiping grave soil from her palms onto the apron, unhurried",
          "her icy grey eyes on the next name of the slate",
      ],
      "scene": [
          "a night graveyard after rain, the mound fresh-cut, one lantern on a stand",
          "tomorrow's burials slate under a stone",
      ],
      "camera": [cam("D4", "A02", "F5")],
      "style": [STYLE,
                "the billing stare of grief, half-lidded",
                "ram horns catching the counter light"],
      "prose": ["the grave is dug; the mourning is worn below the waist"]},
     [g for g in cc.appearance_locks("lua")["neg_guards"]] + [
         "polished casket in frame", "mourners in frame"],
     claimed=["mourning-crepe bands", "shovel", "grave lantern"],
     pose_ref="PL537", light="LT12", palette="P263_OSSUARY_CHALK",
     affect="cold-read", beat="small-rebellion", family="crepe-bands",
     situation="dirty-whore: ночное кладбище, лиф платья опущен, креповые ленты траура крест-накрест на груди, земля — модификатор",
     action="упор на лопату над свежей могилой, земля вытирается о фартук, полуприкрытые глаза на slate",
     char_name="Lua (OC CANON)",
     oracle={"fet": ["FET-21"], "combo": ["C10"],
             "fragments": ["smudged lipstick", "carrier clearly visible"]},
     directive=AUTHOR_DIRECTIVE)


# ================================================================ MAIN
# P04-P24: 21 слот = 14 VOLT (6 R+ [1 tape-якорь + 5 носительских] +
# 8 R) + 7 NICHE (2 R + 3 PG-13 «сорвавшиеся трюки» + 2 SFW «трюки,
# которые не понадобились»), чередование жанров ≤3. Тема INCREDIBLE
# ECCHI — каждый слот: невероятный трюк прикрытия + его исход.

# P04 · MAIN · VOLT · R+ · ШЛЮЗ ДЕЗИНФЕКЦИИ (tape-93 — якорь партии)
slot("P04", None, "VOLT", "R+", "airlock-peel-tape-cross",
     "ШЛЮЗ ДЕЗИНФЕКЦИИ: смена караула чистой зоны — гермодверь "
     "шипит, индикатор стерилизации догорает; она выходит из шлюза в "
     "наполовину стянутом дез-костюме, чёрный крест тейпа на голой "
     "груди под распахнутым передом (трюк прикрытия, который НЕ "
     "сорвался — тейп на месте, комбез скатился). СУММА 10: НОСИТЕЛЬ "
     "3 (чёрный тейп-крест на голой груди — якорь 93, пол LAW-2.2, "
     "единственный в партии) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (шлюз-"
     "карман) + ПОЗА 2 (списание с плеча) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(кевлар против резины) = 10.",
     ["шлюз чист; совесть — под тейпом",
      "костюм скатился; карантин не скатывается"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark auburn hair tucked into a hood's neck seal",
                   "hazel eyes, indicator-lit",
                   "warm beige skin"],
      "body": ["compact hazmat build, shoulders square", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the half-peeled decon suit",
                   "the suit's top half shed to the waist, an orange decon hood hanging back, a dosimeter clipped at the belt"],
      "weave": ["shouldering out of the airlock's inner door, the suit's arms bunched at her waist + cowboy shot, mid-thigh up"],
      "action": [
          "peeling the second sleeve off with her chin, the tape's X riding her breath",
          "her hazel eyes on the burn-down sterilization lamp",
      ],
      "scene": [
          "a clean-zone airlock at shift change, the inner door half-shut on its cycle",
          "boot-bluing pool at the threshold, the indicator burning its last minute",
      ],
      "camera": [cam("D4", "A03", "F1")],
      "style": [STYLE,
                "the off-hand calm of someone whose modesty survived quarantine",
                "the tape's edges clean against steaming skin"],
      "prose": ["the suit peels; the cross holds the line"]},
     ["cleanup crew in the lock", "open contamination cases"],
     claimed=["decon suit", "airlock cycle", "dosimeter"],
     pose_ref="PL511", light="LT04", palette="P289_CANARY_SIGNAL",
     affect="cold-read", beat="quiet-victory", family="tape-cross",
     situation="airlock-peel: гермодворь шипит, дез-костюм стянут к поясу, тейп-крест на голой груди — трюк прикрытия на месте",
     action="списание рукава подбородком, индикатор стерилизации догорает",
     char_name="новая-01 · оператор шлюза чистой зоны",
     oracle={"fet": ["FET-14"], "combo": ["C04"],
             "fragments": ["carrier clearly visible", "hard side light"]})

# P05 · MAIN · VOLT · R+ · НОЧНОЕ КНИГОХРАНИЛИЩЕ (книга-пресс)
slot("P05", None, "VOLT", "R+", "folio-press-cover",
     "НОЧНОЕ КНИГОХРАНИЛИЩЕ: возвратный фолиант поднесён к груди в "
     "пустом читальном зале — переплёт прижат плоско к голой линии "
     "груди, руки заняты каталогом: трюк, который удался (мир вступился "
     "за скромность тяжёлым томом). НОСИТЕЛЬ R+: книга-пресс (объект-"
     "носитель; прецедент класса «объект у груди» T5-47 P02 — автор "
     "R+; принцип автора 2026-12-16). СУММА 9: НОСИТЕЛЬ 3 (том, "
     "прижатый к линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (стеллаж-коридор) + ПОЗА 2 (шаг по проходу) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (кожа переплёта против бумаги) = 9.",
     ["том прижат; штраф за просрочку — тоже",
      "каталог ведёт её; фолиант ведёт всё остальное"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["straight black hair pinned with two brass catalogue pins",
                   "ink-brown eyes, shelf-lit",
                   "pale linen skin"],
      "body": ["archivist build, quiet shoulders"] + spec_tags("R02"),
      "wardrobe": ["nothing above the waist but the pressed folio: a heavy return volume held flat to her chest, the book's boards covering the chest's bare line",
                   "a long wool skirt, library slippers, the return cart abandoned mid-aisle"],
      "weave": ["walking the aisle with the folio pressed flat, one hand flat on its spine + upper body shot, waist up"],
      "action": [
          "holding the folio flat against her chest with one hand, the other leafing the catalogue ledger",
          "her ink-brown eyes reading shelf numbers over the book's top edge",
      ],
      "scene": [
          "the closed stack of a night library, brass glow on timers down the aisle",
          "the return cart with one wheel seized, paper slips gone white under lamps",
      ],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE,
                "the calm of a librarian whose modesty is catalogued",
                "elf ears swept level under pinned hair"],
      "prose": ["the volume is pressed; the fine is not forgiven"]},
     ["readers at the tables", "rolling ladder in motion"],
     claimed=["return folio", "catalogue ledger", "aisle lamp timer"],
     pose_ref="PL534", light="LT07", palette="P203_LAMPROOM_GREEN",
     affect="focus-read", beat="deal", family="book-press",
     situation="folio-press: ночной стеллаж, возвратный фолиант плоско к голой груди, каталог в свободной руке",
     action="том прижат к груди одной рукой, вторая листает каталог, глаза на номера полок",
     char_name="новая-02 · ночная архивистка",
     species_id="R02",
     oracle={"fet": ["FET-34", "FET-49"], "combo": ["C12"],
             "fragments": ["medium close-up on torso and face",
                           "carrier clearly visible"],
             "seeds": ["S09"]})

# P06 · MAIN · NICHE · R · БУДУАРНАЯ ПРИХОЖАЯ: ПРОВЕРКА ПОДВЯЗОК
slot("P06", None, "NICHE", "R", "garter-check-trumeau",
     "БУДУАРНАЯ ПРИХОЖАЯ: перед выходом — трюмо с тремя зеркалами, "
     "халат распахнут для проверки подвязок: трюк прикрытия сработал "
     "наполовину — пояс держит чулоки, но не декольте; она правит "
     "клипсу, глядя себе в глаза через отражения (жанр: приличие "
     "проверяется зеркалом). Заявка R — честный R-дизайн: бельё читается, "
     "зона закрыта поясом и чашками, но трюк не дотянут до R+.",
     ["подвязка держит чулок; бельё держит приличие",
      "три зеркала; ни одного судьи"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark plum hair in a half-up twist",
                   "red-iris eyes under lazy lids",
                   "cold-pale skin with a living cheek-blush"],
      "body": ["tall boudoir build, collarbones level"] + spec_tags("R38"),
      "wardrobe": ["a lace bra under an open silk robe, the garter belt's clips catching the warm light",
                   "sheer hold-ups with a back seam, the robe's belt hanging loose in one hand"],
      "weave": ["standing at the three-mirror trumeau, one foot up on the stool's rail, adjusting the clip at mid-thigh + upper body shot, waist up"],
      "action": [
          "clipping the hold-up's band to the garter strap, her eyes on her own reflected eyes",
          "the ribbon choker straightened with one fingertip",
      ],
      "scene": [
          "a boudoir vestibule before going out, one dressing glow on",
          "evening gloves not yet on, the perfume tray with stoppers",
      ],
      "camera": [cam("D3", "A07", "F2")],
      "style": [STYLE,
                "the calm of a dresser who already knows the verdict",
                "small smile fangs in the lamp glow"],
      "prose": ["the garter holds the stocking; the mirror holds the rest"]},
     ["companion waiting in the doorway", "unmade chaise in frame"],
     claimed=["trumeau mirror trio", "garter clips", "dressing lamp"],
     pose_ref="PL551", light="LT08", palette="P145_SWEEP_SILK",
     affect="show-calm", beat="waiting", family="garter-check",
     situation="garter-check: трюмо три зеркала, клипса подвязки на бедре, взгляд в собственные отражённые глаза",
     action="правка клипсы подвязки, пояс халата в свободной руке, чёлка выровнена пальцем",
     char_name="новая-03 · вамп-дама вечернего выхода",
     species_id="R38",
     oracle={"fet": ["FET-03", "FET-05"], "combo": ["C07"],
             "fragments": ["garter clips catching light",
                           "sheer black hold-ups with elastic band"],
             "seeds": ["S20"]})

# P07 · MAIN · VOLT · R+ · ЛЕТНЯЯ КАЛИТКА: ОПАХАЛО (носитель: веер)
slot("P07", None, "VOLT", "R+", "fan-spread-doorway",
     "ЛЕТНЯЯ КАЛИТКА: лавка выходом на улицу, жара и вентилятор под "
     "потолком; она стоит в проёме, подняв раскрытое бумажное опахало "
     "ровно на высоту груди — веер закрывает линию груди, как это "
     "делали четыреста лет (трюк жанра: старейший носитель мира). "
     "НОСИТЕЛЬ R+: раскрытое опахало (объект-носитель; прецедент "
     "жанра fan-cover, принцип автора 2026-12-16). СУММА 9: НОСИТЕЛЬ 3 "
     "(раскрытый веер на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (дверной проём-рамка) + ПОЗА 2 (полушаг из лавки) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (бумага веера против жары) = 9.",
     ["веер старше приличия на четыре века",
      "жара не выбирает; веер выбирает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair with an oil-sheen green-blue cast, pinned with a lacquer stick",
                   "quick dark eyes, fan-flick lit",
                   "light summer tan"],
      "body": ["light shopkeeper build, quick wrists"] + spec_tags("R63"),
      "wardrobe": ["nothing above the waist but the open fan: a paper fan spread wide across her chest, the fan's leaf covering the chest's bare line",
                   "a wrapped shop apron at the hips, sandals, a cash tray tucked under one arm"],
      "weave": ["half-stepping out of the shop doorway into the fan's own breeze, wrist rolling the fold + upper body shot, waist up"],
      "action": [
          "fanning slow, the fan held level at the chest line, the breeze reaching her own collar",
          "her dark eyes level over the fan's edge at the passing street",
      ],
      "scene": [
          "a summer shopfront at noon rest, the awning shade cut sharp",
          "a ceiling fan turning overhead, the till drawer open on coins",
      ],
      "camera": [cam("D3", "A06", "F5")],
      "style": [STYLE,
                "the poise of a shopkeeper whose fan does four centuries of work",
                "the long magpie tail's sheen behind her"],
      "prose": ["the fan is older than modesty by four centuries"]},
     ["customers at the counter", "cyclist passing in frame"],
     claimed=["paper fan", "shop doorway", "ceiling fan"],
     pose_ref="PL02", light="LT03", palette="P98_PIXIE_SUMMER_SHIFT",
     affect="show-calm", beat="small-rebellion", family="fan-spread",
     situation="fan-cover: летняя лавка выходом на улицу, опахало раскрыто ровно на высоту груди — старейший трюк жанра",
     action="веер на линии груди, запястье ведёт складку, взгляд над краем веера",
     char_name="новая-04 · хозяйка летней лавки",
     species_id="R63",
     oracle={"fet": ["FET-35"], "combo": ["C13"],
             "fragments": ["chin tilted with direct gaze",
                           "carrier clearly visible"],
             "seeds": ["S13"]})

# P08 · MAIN · VOLT · R+ · ЦВЕТОЧНАЯ ЛАВКА: БУКЕТ (носитель: цветы)
slot("P08", None, "VOLT", "R+", "bouquet-lift-counter",
     "ЦВЕТОЧНАЯ ЛАВКА: ночная доставка к утреннему свадебному заказу — "
     "она выносит охапку пионов и stock ровно на высоте груди, "
     "раскрывшаяся охапка закрывает линию груди, бумага прошита "
     "шпагатом (трюк жанра: цветы вступаются сами). НОСИТЕЛЬ R+: "
     "букет-щит (объект-носитель; принцип автора 2026-12-16). СУММА 9: "
     "НОСИТЕЛЬ 3 (охапка на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ "
     "2 + КОМПОЗИЦИЯ 1 (прилавок-горизонталь) + ПОЗА 2 (полуповорот от "
     "холодильника) + КАМЕРА 1 + МАТЕРИАЛ 1 (лепестки против стружки) = 9.",
     ["пионы закрывают то, что не закрывает халат",
      "шпагат прошит; приличие — тоже"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wine-red hair loose over one shoulder with petals caught in it",
                   "leaf-green eyes, cooler-lit",
                   "warm ivory skin with pollen dust"],
      "body": ["sturdy florist build, forearms steady"] + spec_tags("R31"),
      "wardrobe": ["nothing above the waist but the delivery bouquet: white peonies and stock held at the chest's height, the blooms covering the chest's bare line",
                   "a florist's canvas apron at the hips, clogs, the order slip pinned to the twine"],
      "weave": ["turning from the flower cooler with the armful lifted level, one stem straightened by her chin + upper body shot, waist up"],
      "action": [
          "lifting the armful level with the chest line, her chin setting one stray peony",
          "her leaf-green eyes on the morning order slate over the blooms",
      ],
      "scene": [
          "a florist's cooler at dawn prep, the wedding order chalked on slate",
          "petal sweep on the floor, the twine spool on the counter",
      ],
      "camera": [cam("D3", "A08", "F4")],
      "style": [STYLE,
                "the calm of a florist whose flowers cover the morning's arrears",
                "vines laced at her forearms, pollen glow at the wrists"],
      "prose": ["the peonies cover what the apron does not"]},
     ["delivery driver at the door", "bride's moodboard in frame"],
     claimed=["peonies armful", "flower cooler", "order slate"],
     pose_ref="PL553", light="LT09", palette="P301_POLLEN_TIDE_ROSE",
     affect="focus-read", beat="initiative", family="bouquet-shield",
     situation="bouquet-cover: ночная доставка к свадебному заказу, охапка пионов ровно на высоте груди",
     action="охапка поднята на уровень груди, подбородок правит стебель, глаза на chalk-заказ",
     char_name="новая-05 · ночная флористка свадебных заказов",
     species_id="R31",
     oracle={"fet": ["FET-33"], "combo": ["C24"],
             "fragments": ["carrier clearly visible"],
             "seeds": ["S07"]})

# P09 · MAIN · NICHE · R · СПА-РАЗДЕВАЛКА: ХАЛАТ И ПОЯС
slot("P09", None, "NICHE", "R", "spa-robe-belt-pause",
     "СПА-РАЗДЕВАЛКА: смена после ухода последней гостьи — халат "
     "держится на одном поясе; она распустила пояс до узла-напоминания. "
     "Трюк прикрытия сработал наполовину: пояс есть, полноты нет; "
     "заявка R — честная: бельё читается, зона закрыта, но трюк "
     "не дотянут.",
     ["узел держит слово; слово — не халат",
      "смена кончилась; пояс — ещё нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet-slicked dark hair under a towel wrap",
                   "calm grey eyes, steam-soft",
                   "water-pale skin with a pearl cast"],
      "body": ["soft spa build, shoulders rounded"] + spec_tags("R67"),
      "wardrobe": ["the robe's belt loose to a reminder knot, a bandeau bra and panties beneath, the robe held by one hand at the collar",
                   "slippers, the locker's towel stack at her hip, a water glass sweating on the shelf"],
      "weave": ["standing in the changing aisle between lockers, one hand at the robe's collar, the belt's knot mid-untied + upper body shot, waist up"],
      "action": [
          "untying the belt down to a reminder knot, her weight on one hip",
          "her calm grey eyes on the closing checklist taped to the locker",
      ],
      "scene": [
          "a spa changing room after closing, one aisle glow on, steam off the corridor",
          "the towel stack squared, eucalyptus bowl on the bench",
      ],
      "camera": [cam("D3", "A07", "F2")],
      "style": [STYLE,
                "the settled calm of an attendant off the clock",
                "gill-plumes soft in the aisle lamp"],
      "prose": ["the knot keeps a promise; the robe keeps nothing"]},
     ["guests in the aisle", "wet floor cones"],
     claimed=["spa robe belt", "locker aisle", "closing checklist"],
     pose_ref="PL554", light="LT05", palette="P233_SALT_SKIN_SUN",
     affect="level-calm", beat="quiet-victory", family="robe-pause",
     situation="spa-robe: раздевалка после закрытия, пояс халата распущен до узла-напоминания, бельё читается честно",
     action="узел пояса довязан до напоминания, рука у воротника халата, вес на бедре",
     char_name="новая-06 · ночная смотрительница спа",
     species_id="R67",
     oracle={"fet": ["FET-43"], "combo": ["C29"],
             "fragments": ["glossy parted lips", "breath visible in cool air"],
             "seeds": ["S12"]})

# P10 · MAIN · VOLT · R+ · ФОТО-МИНИЛАБ: ПОЛАРОИД (носитель: отпечаток)
slot("P10", None, "VOLT", "R+", "polaroid-press-proof",
     "ФОТО-МИНИЛАБ: плёночная ночная проявка — она прижимает к груди "
     "свежий полароид-отпечаток в полный обхват: карточка проявилась "
     "ровно в размере прикрытия (трюк жанра: доказательство своей "
     "собственной скромности). НОСИТЕЛЬ R+: полароид-пресс (объект-"
     "носитель; прецедент класса «объект у груди» T5-47 P02 — автор "
     "R+; принцип автора 2026-12-16). СУММА 9: НОСИТЕЛЬ 3 (отпечаток, "
     "прижатый к линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (гирляндка-протяжка) + ПОЗА 2 (наклон к проявочному) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (глянец фото против красного света) = 9.",
     ["отпечаток проявился ровно в приличие",
      "кадр существует; остальное — нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["cream-blonde hair with a film-clip fringe",
                   "pink-red eyes, safelight-lit",
                   "light cocoa skin"],
      "body": ["compact lab build, quick shoulders"] + spec_tags("R12"),
      "wardrobe": ["nothing above the waist but the fresh print: a large polaroid held flat against her chest, the photograph covering the chest's bare line",
                   "lab shorts, the chemical tray's tongs in one hand, a drying line of prints strung behind"],
      "weave": ["bending over the developer tray, the print pressed flat to her chest with both palms + upper body shot, waist up"],
      "action": [
          "pressing the developing print flat to her chest, timing it by the wall clock",
          "her pink-red eyes on the print's image surfacing under her palms",
      ],
      "scene": [
          "a one-hour photo minilab at night, safelights only, the roller dry and humming",
          "a clothesline of drying prints, the order envelope clipped at the end",
      ],
      "camera": [cam("D3", "A09", "F2")],
      "style": [STYLE,
                "the patience of a printer whose proof is also her modesty",
                "bunny ears up in the safelight glow"],
      "prose": ["the print developed exactly to the size of decency"]},
     ["customer at the hatch", "wet negatives hanging loose"],
     claimed=["polaroid print", "developer tray", "safelight"],
     pose_ref="PL555", light="LT06", palette="P250_DAGUERREOTYPE_PLATE",
     affect="focus-read", beat="witness-object", family="print-occlusion",
     situation="polaroid-press: ночная проявка, свежий полароид прижат к голой груди — доказательство собственной скромности",
     action="отпечаток прижат обеими ладонями к груди, время по настенным часам, изображение проступает под пальцами",
     char_name="новая-07 · оператор ночного фотоминилаба",
     species_id="R12",
     oracle={"fet": ["FET-41"], "combo": ["C40"],
             "fragments": ["caught expression", "carrier clearly visible"]})

# P11 · MAIN · VOLT · R · БАЛКОН ПОД ЛИВНЕМ (мокрая рубашка)
slot("P11", None, "VOLT", "R", "balcony-rain-soak",
     "БАЛКОН ПОД ЛИВНЕМ: бельевая верёвка лопнула — простыни пошли "
     "вниз; она вышла спасать и осталась под ливнем — белая рубашка "
     "промокла насквозь и прилипла, ткань делает всю работу приличия, "
     "которую она доверить ей не хотела. Заявка R — честная: мокрая "
     "ткань без белья читается без прикрас, трюк прикрытия сорвался "
     "наполовину — ткань есть, пристойности нет.",
     ["верёвка лопнула; приличие — следом",
      "ткань прилипла к долгу бельевой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rain-flat steel-grey hair stuck at the temples",
                   "grey-blue eyes, downpour-lit",
                   "cool pale skin with a rosette scatter"],
      "body": ["lean night build, shoulders braced"] + spec_tags("R54"),
      "wardrobe": ["a rain-soaked white shirt gone sheer at the front, no bra beneath the wet fabric, the shirt clinging",
                   "soaked denim shorts, bare feet on the wet tiles, the clothespins still in one fist"],
      "weave": ["hauling the fallen sheet back over the rail, arms up in the downpour, water beading on her thighs + full body shot, head to knees"],
      "action": [
          "hauling the sodden sheet back over the balcony rail, arms overhead in the rain",
          "her grey-blue eyes narrowed into the downpour's next gust",
      ],
      "scene": [
          "a night balcony under a breaking downpour, the laundry line snapped",
          "the fallen sheet heavy with rain, city windows gone dark behind"],
      "camera": [cam("D6", "A05", "F1")],
      "style": [STYLE,
                "the temper of a laundry rescue lost to weather",
                "the snow-leopard tail's rosettes dark with rain"],
      "prose": ["the line snapped; modesty followed it down"]},
     ["neighbors on balconies", "umbrellas in frame"],
     claimed=["snapped laundry line", "sodden sheet", "clothespins"],
     pose_ref="PL556", light="LT13", palette="P123_BEACON_RED_RAIN",
     affect="cold-read", beat="confusion", family="rain-soak",
     situation="rain-soak: бельевая верёвка лопнула, рубашка промокла насквозь под ливнем, простыня вылавливается с перил",
     action="простыня вытягивается над перилами, руки вверх, ливень в лицо, прищепки в кулаке",
     char_name="новая-08 · спасательница бельевого ливня",
     species_id="R54",
     oracle={"fet": ["FET-25", "FET-32"], "combo": ["C09"],
             "fragments": ["breath visible in cool air"],
             "seeds": ["S10"]})

# P12 · MAIN · NICHE · PG-13 · ЗИМНЯЯ КАЛИТКА: ШАРФ ПОЧТИ (сорванный трюк)
slot("P12", None, "NICHE", "PG-13", "scarf-gust-near-miss",
     "ЗИМНЯЯ КАЛИТКА: порыв снежного ветра забирает шарф целиком — "
     "трюк прикрытия, который не понадобился: под шарфом был тёплый "
     "свитер с горлом, и всё, что унёс ветер, — иллюзия риска. Слот "
     "PG-13 — практическая группа сорвавшихся трюков: плечо свитера "
     "съехало, сигналы лёгкие, носитель не требуется.",
     ["шарф улетел; риск улетел с ним",
      "ветру отдали шарф — не больше"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["white winter hair whipping across her face",
                   "ice-blue eyes, snow-blind",
                   "winter-pale skin"],
      "body": ["compact winter build, shoulders braced"] + spec_tags("R69"),
      "wardrobe": ["a winter coat closed to the chin with the scarf gone with the gust, the off-shoulder knit pulled back up on one side",
                   "mittens on a string, snow boots, the scarf already over the next fence"],
      "weave": ["catching the gate with her heel against the gust, one hand holding the collar shut + upper body shot, waist up"],
      "action": [
          "holding the coat's collar shut where the scarf used to be",
          "her ice-blue eyes following the scarf over the fence, unimpressed",
      ],
      "scene": [
          "a courtyard gate in a snow gust at dusk, the path swept white",
          "the scarf landing on the neighbour's fence, snow devils off the corner",
      ],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "the flat patience of someone whose scarf out-sprinted her",
                "ermine-white hair full of blown snow"],
      "prose": ["the wind took the scarf; the risk went with it"]},
     ["shovellers in frame", "icicles in frame"],
     claimed=["courtyard gate", "gone scarf", "snow gust"],
     pose_ref="PL557", light="LT15", palette="P69_EMBER_FROST",
     affect="level-calm", beat="expectation-inversion", family="scarf-near-miss",
     situation="scarf-gust: порыв унёс шарф через забор, ворот пальта затянут, плечо свитера съехало — трюк сорвался, риска нет",
     action="каблук ловит калитку, рука держит ворот, глаза провожают шарф через забор",
     char_name="новая-09 · жительница зимнего двора",
     species_id="R69",
     oracle={"fet": ["FET-16"], "combo": ["C17"],
             "fragments": ["caught mid-adjust expression"],
             "seeds": ["S14"]})

# P13 · MAIN · VOLT · R+ · НОЧНАЯ МАШИНА: РЕМЕНЬ (носитель: диагональ)
slot("P13", None, "VOLT", "R+", "seatbelt-diagonal-lock",
     "НОЧНАЯ МАШИНА: перегон по пустой кольцевой — она тянется через "
     "пассажирское сиденье за пропуском на полу, диагональ ремня "
     "безопасности ложится ровно по линии груди и запирается "
     "натяжителем: трюк жанра — приличие включается с двигателем. "
     "НОСИТЕЛЬ R+: диагональ ремня (объект-носитель; принцип автора "
     "2026-12-16). СУММА 9: НОСИТЕЛЬ 3 (ремень на линии груди — "
     "заявка-принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стойка-рамка) + "
     "ПОЗА 2 (полуповорот через сиденье) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(полиэстеровая лента против ночи) = 9.",
     ["ремень щёлкнул; скромность пристёгнута",
      "пропуск на полу; приличие — на ремне"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-brown hair in a low tie, one strand across her jaw",
                   "amber eyes, dash-lit",
                   "tawny skin"],
      "body": ["driver's build, trim and level"] + spec_tags("R64"),
      "wardrobe": ["nothing above the waist but the seatbelt: the belt's diagonal strap laid across her chest, the belt covering the chest's bare line",
                   "a driving skirt hemmed for the pedals, the night permit map spread on the passenger seat"],
      "weave": ["leaning across the passenger seat for the permit on the floor, the belt locking her lean + cowboy shot, mid-thigh up"],
      "action": [
          "reaching for the fallen permit, the belt's diagonal going taut across her chest",
          "her amber eyes on the floor mat, half a laugh at her own geometry",
      ],
      "scene": [
          "a night ring-road pull-off, the dash's needles steady, headlights on a blank sign",
          "the permit folder splayed on the floor mat, the fuel gauge's needle low",
      ],
      "camera": [cam("D4", "A04", "F5")],
      "style": [STYLE,
                "the ease of a courier whose modesty has a tensioner",
                "lynx ears flat in the cab's hum"],
      "prose": ["the belt clicks; modesty is belted in"]},
     ["passenger in the cab", "highway traffic in frame"],
     claimed=["seatbelt diagonal", "night permit", "dashboard"],
     pose_ref="PL558", light="LT02", palette="P331_PEDAL_LINE_DUSK",
     affect="show-calm", beat="initiative", family="belt-line",
     situation="seatbelt-cover: тянется через пассажирское сиденье за пропуском, диагональ ремня заперта натяжителем на линии груди",
     action="полуповорот через сиденье, ремень натянут диагонально, полусмех собственной геометрии",
     char_name="новая-10 · ночная курьерша кольцевой",
     species_id="R64",
     oracle={"fet": ["FET-42"], "combo": ["C23"],
             "fragments": ["free hand on the collar", "medium shot"]})

# P14 · MAIN · VOLT · R · КЛУБНАЯ КУРИЛКА: ПАУЗА МОЛНИИ
slot("P14", None, "VOLT", "R", "zipper-pause-booth",
     "КЛУБНАЯ КУРИЛКА: пауза между сетами — латексное мини с молнией "
     "спереди остановлено ровно на середине груди: трюк прикрытия на "
     "паузе — молния не расстёгнута и не застёгнута, кружево под ней "
     "считает такт. Заявка R — честный R-дизайн: бельё читается, зона "
     "закрыта, трюк — пауза, не отказ.",
     ["молния на паузе; пауза — позиция",
      "брейк закончится; молния — нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["violet-black hair in twin jagged pigtails",
                   "acid-green eyes, blacklight-lit",
                   "cool city skin"],
      "body": ["dancer build, ribs long"] + spec_tags("R04"),
      "wardrobe": ["the latex mini's front zip paused mid-sternum over a lace bra, a garter belt under the dress hem",
                   "platform boots unlaced at the top, the DJ's setlist folded in one boot cuff"],
      "weave": ["leaning back against the smokers' booth wall, one boot up, the zipper tab held between two fingers + upper body shot, waist up"],
      "action": [
          "holding the zipper's tab at the pause, not moving it either way",
          "her acid-green eyes on the booth's clock between sets",
      ],
      "scene": [
          "a club smokers' booth between sets, blacklight stripes on the walls",
          "the empty floor behind glass, the DJ booth's cable coil",
      ],
      "camera": [cam("D3", "A10", "F2")],
      "style": [STYLE,
                "the stillness of a pause that owns its own tempo",
                "cat-slit pupils wide under blacklight"],
      "prose": ["the zip is on pause; the pause is the pose"]},
     ["dj in frame", "bottles rolling underfoot"],
     claimed=["front zipper", "smokers' booth", "setlist cuff"],
     pose_ref="PL559", light="LT14", palette="P213_UV_BLACKLIGHT",
     affect="show-calm", beat="small-rebellion", family="zipper-pause",
     situation="zipper-pause: клубная курилка между сетами, молния мини остановлена на середине груди, кружево под ней читает такт",
     action="язычок молнии удерживается двумя пальцами на паузе, ботинок на стене, глаза на часах бутки",
     char_name="новая-11 · танцовщица клубных сетов",
     species_id="R04",
     oracle={"fet": ["FET-15"], "combo": ["C16"],
             "fragments": ["caught mid-adjust expression"],
             "seeds": ["S11"]})

# P15 · MAIN · NICHE · PG-13 · ЛОТОК С ОПАХАЛАМИ: ВЫРВАННЫЙ ЛИСТ (сорванный трюк)
slot("P15", None, "NICHE", "PG-13", "fan-gust-torn-leaf",
     "ЛОТОК С ОПАХАЛАМИ: порыв через раскрытую лавку вырывает из "
     "опахала ровно один бумажный лист — трюк сорвался: веер остался "
     "в руке, лист улетел в переулок, плечо сарафана съехало. Слот "
     "PG-13 — практическая группа сорвавшихся трюков: сигналы лёгкие, "
     "носителя не требуется, юмор — в погоне за листом.",
     ["лист ушёл; веер — нет",
      "жара не считается; лист считается"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["soft grey-brown hair escaping a side braid",
                   "round black eyes, stall-lit",
                   "warm oat skin"],
      "body": ["small stall build, quick hands"] + spec_tags("R29"),
      "wardrobe": ["a summer smock worn off-shoulder on one side, the slipped neckline baring her bare shoulders to the noon wind, the other strap buttoned, the torn fan still folded in one hand",
                   "a stall apron with pockets of loose change, sandals"],
      "weave": ["reaching fast over the stall front for the escaping leaf, one shoulder of the smock slipping + upper body shot, waist up"],
      "action": [
          "snatching at the escaping fan leaf mid-air over the stall front",
          "her round black eyes tracking the leaf's next gust, undeterred",
      ],
      "scene": [
          "a street stall row at noon wind, one awning snapping",
          "the escaped leaf skimming toward the gutter, the rest of the fan still fine"],
      "camera": [cam("D3", "A12", "F2")],
      "style": [STYLE,
                "the bright annoyance of a shopgirl versus one leaf",
                "mouse ears twitching at the gust"],
      "prose": ["one leaf left; the fan held the line"]},
     ["customers at the stall", "gutter litter"],
     claimed=["torn fan leaf", "street stall", "snapping awning"],
     pose_ref="PL560", light="LT03", palette="P104_HUSH_GREEN",
     affect="show-calm", beat="confusion", family="fan-near-miss",
     situation="fan-near-miss: порыв вырвал из опахала один лист, веер остался в руке, плечо сарафана съехало — трюк сорвался",
     action="рывок за листом над прилавком, плечо сарафана съехало, глаза ведут лист по ветру",
     char_name="новая-12 · продавщица лотка опахал",
     species_id="R29",
     oracle={"fet": ["FET-35"], "fragments": ["caught expression"]})

# P16 · MAIN · VOLT · R · ОТЕЛЬ, ТРЕТИЙ ЭТАЖ: ЛЯМКА НА ПАУЗЕ
slot("P16", None, "VOLT", "R", "hotel-strap-pause",
     "ОТЕЛЬ, ТРЕТИЙ ЭТАЖ: коридор ночной доставки — она вышла за "
     "лёд из номера и застряла между лямкой соскользнувшего платья и "
     "правилом «не выходить»; лямка на локте, кружево под платьем "
     "читается в свете ламп. Заявка R — честная: бельё читается, "
     "зона закрыта, трюк приличия — лямка, которая держится из "
     "упрямства.",
     ["лямка на локте; лёд в стакане",
      "номер тёплый; коридор — ближе"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sleep-soft chestnut hair over one eye",
                   "slow brown eyes, corridor-lit",
                   "warm cream skin"],
      "body": ["tall lounge build, one shoulder bare"] + spec_tags("R33"),
      "wardrobe": ["the night slip's strap fallen to one elbow, the lace bra band under the fallen strap, the night's lingerie set beneath",
                   "a hotel key card held in her teeth-side smile, slippers, the ice bucket in one hand"],
      "weave": ["padding down the third-floor corridor for ice, one hand steadying the strap at her elbow + full body shot, head to feet"],
      "action": [
          "steadying the fallen strap at her elbow with two fingers, the bucket in the other hand",
          "her slow brown eyes on the distance to the ice machine's glow",
      ],
      "scene": [
          "a night hotel corridor dimmed to amber, the ice machine's glow at the far end",
          "one guest tray abandoned outside a door, the corridor clock past two",
      ],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE,
                "the sleepy dignity of an ice run after midnight",
                "the ghost-kin's edges faint in the sconce light"],
      "prose": ["the strap holds at the elbow; the ice holds its distance"]},
     ["other guests in the corridor", "housekeeping cart"],
     claimed=["fallen strap", "ice bucket", "hotel corridor"],
     pose_ref="PL561", light="LT06", palette="P74_HONEY_STATIC",
     affect="level-calm", beat="waiting", family="strap-pause",
     situation="hotel-strap: ночной коридор за льдом, лямка платья на локте, кружево под платьем читается в свете ламп",
     action="лямка удерживается двумя пальцами у локтя, ведро льда в другой руке, глаза на дальнем свечении ледогенератора",
     char_name="новая-13 · полуночница ледяного коридора",
     species_id="R33",
     oracle={"fet": ["FET-16", "FET-40"], "combo": ["C21"],
             "fragments": ["caught mid-adjust expression"],
             "seeds": ["S04"]})

# P17 · MAIN · VOLT · R · КУХНЯ ШЕСТИ УТРА: ДВЕ ПУГОВИЦЫ
slot("P17", None, "VOLT", "R", "kitchen-two-buttons",
     "КУХНЯ ШЕСТИ УТРА: смена начинается с кофе и заканчивается "
     "всем остальным — рубашка застёгнута на две нижние пуговицы, "
     "фартук завязан, тесто ждёт; трюк прикрытия — «рабочая "
     "стеснительность»: пуговицы держат фартук, фартук держит "
     "репутацию. Заявка R — честная: бельё и линия белья читаются, "
     "зона закрыта, юмор — в дисциплине пуговиц.",
     ["две пуговицы; одна дисциплина",
      "тесто поднимается; ворот — нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["flour-dusted honey-blonde braid over one shoulder",
                   "morning brown eyes, oven-lit",
                   "warm peach skin"],
      "body": ["sturdy bakery build, forearms floured"] + spec_tags("R27"),
      "wardrobe": ["her morning shirt buttoned only at the bottom two, a soft bra and panties beneath the apron's waistband",
                   "the apron's strings double-knotted at the back, clogs, the dough scraper behind one ear"],
      "weave": ["kneading the first dough at the bench, the shirt's plackets gapping with each push + cowboy shot, mid-thigh up"],
      "action": [
          "kneading the dough with her weight in it, the shirt's open plackets riding the push",
          "her morning brown eyes on the proofer's timer, patient",
      ],
      "scene": [
          "a bakery kitchen at first shift, the ovens ticking up to temp",
          "the proofer's racks loaded, the day's flour stacked to the ceiling",
      ],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE,
                "the settled patience of a baker ahead of the day",
                "cow-kin's soft ears flat in the oven hum"],
      "prose": ["two buttons; one discipline"]},
     ["bakers in frame", "delivery man at the door"],
     claimed=["two-button shirt", "dough bench", "proofer timer"],
     pose_ref="PL562", light="LT05", palette="P207_PASTEL_CHALK",
     affect="focus-read", beat="initiative", family="button-hold",
     situation="kitchen-buttons: первая смена пекарни, рубашка на двух нижних пуговицах, фартук завязан, тесто мнётся",
     action="вымешивание теста с весом корпуса, запахи рубашки расходятся при каждом толчке, глаза на таймере расстойки",
     char_name="новая-14 · пекарь утренней смены",
     species_id="R27",
     oracle={"fet": ["FET-50"], "combo": ["C33"],
             "fragments": ["bra band visible under open shirt"],
             "seeds": ["S30"]})

# P18 · MAIN · NICHE · PG-13 · ЛИФТ С ЗЕРКАЛОМ: ПОЧТИ ДВА РАКУРСА (сорванный трюк)
slot("P18", None, "NICHE", "PG-13", "mirror-lift-almost",
     "ЛИФТ С ЗЕРКАЛОМ: зеркало должно было удвоить трюк прикрытия — "
     "плечо платья съехало в одном отражении и встало в другом: "
     "трюк сорвался ровно наполовину, как и задумано жанром. Слот "
     "PG-13 — практическая группа: сигналы лёгкие, «почти» — вся "
     "интрига, носитель не требуется.",
     ["зеркало спорит; плечо выигрывает",
      "между отражениями — она сама"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["eclipse-dark hair with one white streak in the fringe",
                   "quiet grey eyes, panel-lit",
                   "deep dusk skin"],
      "body": ["attendant build, posture level"] + spec_tags("R48"),
      "wardrobe": ["an off-shoulder dress caught mid-slide at one reflection, the collar held by two fingers, bare shoulders doubled in the brass mirror",
                   "an operator's gloved hand on the lever, the floor dial aglow"],
      "weave": ["standing at the lift's brass mirror, holding the dress's collar where it slipped, both reflections disagreeing + upper body shot, waist up"],
      "action": [
          "holding the slipped collar with two fingers, her reflection holding it one beat later",
          "her quiet grey eyes comparing her two reflections, unbothered",
      ],
      "scene": [
          "a brass-mirrored service lift between floors, the floor dial ticking",
          "the gate's accordion half-open, the corridor's amber visible below"],
      "camera": [cam("D3", "A14", "F2")],
      "style": [STYLE,
                "the professional calm of an operator judging her own reflections",
                "the white fringe streak catching the dial lamp"],
      "prose": ["the mirror argues; the shoulder wins"]},
     ["passengers in the lift", "open shaft in frame"],
     claimed=["brass mirror", "slipped collar", "floor dial"],
     pose_ref="PL563", light="LT08", palette="P126_CAGE_BRASS",
     affect="level-calm", beat="caught-in-the-middle", family="mirror-near-miss",
     situation="mirror-lift: зеркальный служебный лифт, плечо платья съехало в одном отражении и встало в другом — трюк сорвался наполовину",
     action="ворот платья удерживается двумя пальцами, отражения спорят, глаза сравнивают себя саму",
     char_name="новая-15 · лифтёрша зеркального подъезда",
     species_id="R48",
     oracle={"fet": ["FET-48"], "combo": ["C34"],
             "fragments": ["mirror reflection visible"]})

# P19 · MAIN · VOLT · R · РАЗДЕВАЛКА ПОСЛЕ ИГРЫ: ОДНО ПЛЕЧО
slot("P19", None, "VOLT", "R", "locker-singlet-peel",
     "РАЗДЕВАЛКА ПОСЛЕ ИГРЫ: свисток отзвучал, форма стягивается — "
     "синглет снят до одного плеча, спортивный лиф остался, такт "
     "дыхания выравнивается. Трюк прикрытия — «рабочий раздевается "
     "в такт»: заявка R — честный R-дизайн спортивной раздевалки, "
     "без прикрас и без игры в отказ.",
     ["одно плечо; одна привычка",
      "форма снята; матч — ещё нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["salt-white hair in a damp low knot",
                   "dark sea-grey eyes, stall-lit",
                   "wind-tan skin"],
      "body": ["broad swimmer's build, shoulders set"] + spec_tags("R23"),
      "wardrobe": ["the singlet half-peeled to one shoulder, the sports bra and panties still on, the compression shorts at one knee",
                   "a towel hooked at the neck, goggles pushed up, the locker's door open on a hook of kit"],
      "weave": ["peeling the singlet down in the locker row after the match, breathing level + cowboy shot, mid-thigh up"],
      "action": [
          "working the singlet off one shoulder in stalls rhythm, breath evening out",
          "her dark sea-grey eyes on the tally board through the doorway",
      ],
      "scene": [
          "a match locker room, the benches wet with towel drag",
          "the tally board visible through the door, boots gone quiet"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE,
                "the even breath of a player whose season ended well",
                "the shark-kin's fin at the small of her back, gills fluttering with breath"],
      "prose": ["one shoulder off; the season done with it"]},
     ["teammates in frame", "coach at the door"],
     claimed=["half-peeled singlet", "locker row", "tally board"],
     pose_ref="PL564", light="LT05", palette="P330_FOCUS_DENIM_LAVA",
     affect="cold-read", beat="quiet-victory", family="singlet-peel",
     situation="locker-peel: раздевалка после игры, синглет снят до одного плеча, спортивный лиф на месте, дыхание выравнивается",
     action="синглет стягивается с плеча в такт, дыхание ровное, глаза на табло через дверной проём",
     char_name="новая-16 · ватерполистка после матча",
     species_id="R23",
     oracle={"fet": ["FET-39"], "combo": ["C49"],
             "fragments": ["free hand on the collar"]})

# P20 · MAIN · NICHE · SFW · ПАР НАД КРУЖКОЙ: ТРЮК, КОТОРЫЙ НЕ ПОНАДОБИЛСЯ
slot("P20", None, "NICHE", "SFW", "steam-bluff-sweater",
     "ПАР НАД КРУЖКОЙ: вечерняя кухня, свитер до подбородка, пар "
     "от чая взлетает ровно туда, где у других жанра держит носитель "
     "— у неё там шерсть и воротник: трюк, который не понадобился. "
     "Слот SFW — практическая группа «мир пытался»: пар улетает, "
     "приличие стоит.",
     ["пар пытался; свитер не сдался",
      "трюк без запроса — подарен зря"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["round soft-brown hair pinned with a chopstick",
                   "content hazel eyes, kettle-lit",
                   "warm rice-powder skin"],
      "body": ["small home build, cozy shoulders"] + spec_tags("R52"),
      "wardrobe": ["a wool sweater buttoned to the chin, both hands cupped around the tea mug, a long skirt to the ankle",
                   "house slippers, the cat asleep on the stool beside her"],
      "weave": ["blowing the steam off the mug at the window sill, shoulders relaxed + upper body shot, waist up"],
      "action": [
          "blowing the steam off her tea over the mug's rim, unhurried",
          "her hazel eyes watching the steam climb the window glass and fail",
      ],
      "scene": [
          "a home kitchen at night's end, the kettle's last warmth",
          "the window fogged at the corners, the cat curled on the stool"],
      "camera": [cam("D3", "A16", "F3")],
      "style": [STYLE,
                "the settled warmth of an evening that needs no rescue",
                "fortune-cat ears soft in the kettle steam"],
      "prose": ["the steam tried; the sweater declined"]},
     ["visitors in the kitchen", "stove flames in frame"],
     claimed=["tea mug steam", "window sill", "asleep cat"],
     pose_ref="PL565", light="LT05", palette="P100_POCKETED_NOON",
     affect="warm-settle", beat="quiet-victory", family="steam-bluff",
     situation="steam-bluff: пар над кружкой взлетает туда, где жанр держит носитель — у неё свитер до подбородка, трюк не понадобился",
     action="пар сдувается через край кружки, плечи расслаблены, глаза следят за паром по стеклу",
     char_name="новая-17 · хозяйка вечернего чая",
     species_id="R52",
     oracle={"combo": ["C22"],
             "fragments": ["breath visible in cool air"]})

# P21 · MAIN · VOLT · R · ГАРДЕРОБ ПЕРЕД ВЫХОДОМ: ЧУЛОК НА СЕРЕДИНЕ
slot("P21", None, "VOLT", "R", "stocking-pull-stall",
     "ГАРДЕРОБ ПЕРЕД ВЫХОДОМ: один чулок стягивается ровно до "
     "середины бедра и застревает — пауза стягивания как жанр: "
     "второй чулок стоит идеально, кружево линии белья читается в "
     "свете платяного шкафа. Заявка R — честная: бельё читается, "
     "зона закрыта, трюк — «середина дела» без разрыва.",
     ["чулок до середины; вечер до конца",
      "один идеален; второй честен"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["cloud-grey waves loose to the shoulder",
                   "wool-soft blue eyes, wardrobe-lit",
                   "cream skin with a warm flush"],
      "body": ["long evening build, calves level"] + spec_tags("R28"),
      "wardrobe": ["the night's lingerie set under an open robe, one stocking peeled to mid-calf, the garter belt's clips open",
                   "the robe's collar held in her teeth-side smile, one heel already on"],
      "weave": ["pulling the one stocking down to mid-calf in front of the open wardrobe, one hip set + upper body shot, waist up"],
      "action": [
          "rolling the stocking down mid-calf with a straight thumb, unhurried",
          "her wool-soft blue eyes on the mirror's angle, judging the hem's line",
      ],
      "scene": [
          "a wardrobe alcove before going out, the mirror doors open",
          "the evening's heels paired on the shelf, the purse already lit at the day's edge"],
      "camera": [cam("D3", "A13", "F2")],
      "style": [STYLE,
                "the deliberate pace of a decision made about one stocking",
                "sheep-kin's soft ears down in concentration"],
      "prose": ["one stocking perfect; the other honest"]},
     ["companion in the room", "open window drapes"],
     claimed=["mid-peel stocking", "wardrobe mirror", "garter clips"],
     pose_ref="PL566", light="LT08", palette="P305_LACE_SEAM_MOONLIGHT",
     affect="show-calm", beat="deal", family="stocking-pull",
     situation="stocking-pull: один чулок стянут до середины бедра и остановлен, кружево белья читается в свете шкафа",
     action="чулок скатывается прямым пальцем до середины, бёдро отведено, глаза оценивают линию подола в зеркале",
     char_name="новая-18 · вечерняя одевальщица",
     species_id="R28",
     oracle={"fet": ["FET-03"], "combo": ["C45"],
             "fragments": ["one stocking bunched at the ankle",
                           "sheer black hold-ups with elastic band"]})

# P22 · MAIN · NICHE · SFW · ДОМ ЗА ЧАШКОЙ: ВЕЧЕР БЕЗ ТРЮКОВ
slot("P22", None, "NICHE", "SFW", "owl-hour-bundled",
     "ДОМ ЗА ЧАШКОЙ: ночное окно, плед до колен, кружка обхвачена "
     "обеими ладонями — трюк прикрытия не заказывали и не подавали: "
     "полный уют, ноль сигналов. Слот SFW — практическая группа "
     "«вечер без запроса»: жанр отдыхает, сова-кинь ведёт свою ночь.",
     ["трюков не заказывали",
      "окно запотело; больше нечего прятать"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["night-blue hair tucked behind tall ribbed ears",
                   "amber owl eyes, lamp-lit",
                   "pale night skin"],
      "body": ["quiet night build, shoulders wrapped"] + spec_tags("R58"),
      "wardrobe": ["a bundled knit cardigan buttoned to the collar, both palms around the mug, wool socks to the knee",
                   "a quilt over her legs, the reading light at warmth"],
      "weave": ["settled at the window bench with the mug, both palms around it, eyes half-lidded + full body shot, head to feet"],
      "action": [
          "both palms around the cooling mug, the window going dark with the hour",
          "her amber eyes following the last tram's lights below"],
      "scene": [
          "a home window bench at night's end, one reading light on",
          "the street below gone quiet under glass"],
      "camera": [cam("D5", "A02", "F2")],
      "style": [STYLE,
                "the settled warmth of a night that owes nothing",
                "belfry-owl ears soft against the wool"],
      "prose": ["no trick was ordered; none was needed"]},
     ["second person at the bench", "open window draft"],
     claimed=["mug", "window bench", "reading lamp"],
     pose_ref="PL567", light="LT06", palette="P116_AFTERGLOW_EMBERS",
     affect="warm-settle", beat="quiet-victory", family="owl-hour",
     situation="owl-hour: ночное окно, плед и кружка, ноль сигналов — вечер, которому ничего не должно",
     action="ладони вокруг остывающей кружки, глаза полуприкрыты, последний трамвай уходит вниз по стеклу",
     char_name="новая-19 · сова вечернего окна",
     species_id="R58",
     oracle={"fragments": ["half-lidded eyes", "breath visible in cool air"]})

# P23 · MAIN · VOLT · R · ЛИФТ-ЗЕРКАЛО ДВОЙНОЙ РАКУРС
slot("P23", None, "VOLT", "R", "elevator-mirror-dual",
     "ЛИФТ-ЗЕРКАЛО ДВОЙНОЙ РАКУРС: панельный лифт торгового дома — "
     "зеркальная стена ловит её в два ракурса сразу: в одном — "
     "раскрытый ворот рубашки и линия кружевного лифчика, в другом — "
     "профиль и тень подвязочной резинки. Трюк жанра — «смотровая "
     "удвоилась»: заявка R — честная, читается с обоих углов.",
     ["зеркало удвоило выручку скромности",
      "два ракурса; одна честность"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["lacquer-straight doll-black hair with a shine",
                   "glass-grey eyes, panel-lit",
                   "porcelain skin"],
      "body": ["doll build, joints neat"] + spec_tags("R15"),
      "wardrobe": ["the open shirt's collar and the lace bra band caught in one mirror pane, the garter belt's shadow line in the other",
                   "a pencil skirt, the panel button under one gloved finger, the shopping handle hooked at her wrist"],
      "weave": ["standing in the panel lift's mirror wall, her two angles disagreeing politely + cowboy shot, mid-thigh up"],
      "action": [
          "holding the panel button with one gloved finger, watching both of her reflections",
          "the shopping bag's handle turning at her wrist as the floors count down",
      ],
      "scene": [
          "a trade-house panel lift at evening descent, the floor counter ticking",
          "the mirrored wall doubled, the corridor's light coming up"],
      "camera": [cam("D4", "A11", "F7")],
      "style": [STYLE,
                "the composed calm of a porcelain finish at close of day",
                "glass-grey eyes level in two reflections"],
      "prose": ["the mirror doubled what modesty paid once"]},
     ["lift companions", "open shaft in frame"],
     claimed=["mirror wall", "panel button", "floor counter"],
     pose_ref="PL08", light="LT08", palette="P335_MIRROR_TIDE_ELVEN",
     affect="cold-read", beat="witness-object", family="mirror-dual",
     situation="mirror-dual: панельный лифт, зеркальная стена удваивает ворот рубашки и линию белья в два ракурса",
     action="панельная кнопка под пальцем, оба отражения под присмотром, пакет поворачивается на запястье",
     char_name="новая-20 · porcelain-закупщица торгового дома",
     species_id="R15",
     oracle={"fet": ["FET-36", "FET-48"], "combo": ["C34"],
             "fragments": ["mirror reflection visible",
                           "bra band visible under open shirt"]})

# P24 · MAIN · VOLT · R · УТРЕННИЙ ПЕРЕГОН: РУБАШКА НАВЫПУСК
slot("P24", None, "VOLT", "R", "commute-open-placket",
     "УТРЕННИЙ ПЕРЕГОН: электричка дышит, она досыпает стоя — "
     "рубашка навыпуск, нижние пуговицы пропущены, кружево лифчика "
     "читается в полосе света между полами. Трюк прикрытия — "
     "«утренний экспресс»: заявка R честная, повседневная, без "
     "воздуха в очередь.",
     ["утро в два этажа; кружево — в полосе света",
      "пропущенные пуговицы — не приговор"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wind-combed wheat-blonde hair sleep-tousled",
                   "morning-grey eyes, window-lit",
                   "wind-flushed fair skin"],
      "body": ["commuter build, lean and level"] + spec_tags("R47"),
      "wardrobe": ["the commute shirt unbuttoned to the third button over a lace bra, the line of her panties above the waistband",
                   "the coat unzipped to the same depth, a transit card at her wrist, the briefcase between her boots"],
      "weave": ["standing asleep in the swaying carriage, her weight against the doorpost, morning light in stripes + upper body shot, waist up"],
      "action": [
          "swaying with the carriage asleep against the doorpost, the placket's lace lit in stripes",
          "her morning-grey eyes half-open on the station names passing"],
      "scene": [
          "a morning commuter rail at the city's edge, light striping through blinds",
          "the carriage half-empty, the heater ticking under the seats"],
      "camera": [cam("D3", "A02", "F8")],
      "style": [STYLE,
                "the bone-tired calm of a commute before its coffee",
                "wind-spirit hair moving with its own draft"],
      "prose": ["morning in two floors; lace in one stripe of light"]},
     ["crowds at the doors", "conductor in frame"],
     claimed=["unbuttoned placket", "doorpost lean", "transit card"],
     pose_ref="PL06", light="LT05", palette="P97_SELKIE_COMMUTE",
     affect="level-calm", beat="waiting", family="commute-placket",
     situation="commute-placket: утренняя электричка, рубашка навыпуск с пропущенными пуговицами, кружево в полосе света",
     action="сон стоя против дверного столба, полы рубашки дышат со вагоном, глаза полуоткрыты на названия станций",
     char_name="новая-21 · перегонщица утренней электрички",
     species_id="R47",
     oracle={"fet": ["FET-13"], "combo": ["C06"],
             "fragments": ["bra band visible under open shirt"],
             "seeds": ["S20", "S58"]})

# ================================================================ EXP
# Девять НОВЫХ носительских семей (директива ILON §6: девять EXP — новые
# семьи носителей, НЕ повторяющие T5-52): живая тень · водяная форма ·
# body-paint · градиентный шифон · мокрая ткань-состояние · середина
# превращения · боевой доспех · обёртка из волос · голографическая
# полоса. Источники: карта reports/rplus-lab-closeout-2026-12-16.md §5
# (условные кандидаты) + §1 принцип автора; девять персонажей/ниш/поз/
# палитр, НЕТ триплетов.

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


CARRIER_PROTOCOL = {
    "directive": (
        "Директива ILON §6 (2026-12-17) + принцип автора 2026-12-16: R+ "
        "строится на любом визуальном носителе, фактически закрывающем "
        "область сосков при открытом верхе; tape-93 НЕ добавляется "
        "автоматически; доля tape ≤30% среди R+ MAIN — мягкая "
        "рекомендация (факт T5-53: 1/6 = 16.7%, WITHIN_SOFT). Заявка R+ "
        "у носительских слотов — по принципу автора; advisory машины "
        "считается честно и НЕ подгоняется (заявка ≠ advisory ≠ факт); "
        "LAW2/LAW4-наблюдения по этим слотам — ожидаемые "
        "документированные следствия носительской программы, не дефекты "
        "сборки. LAW-2.2 и продакшн-логика не менялись"
    ),
    "slots": [
        "P25 living-shadow (RPLUS-164, условный C)",
        "P26 water-form (RPLUS-163, условный C)",
        "P27 body-paint (033, условный C)",
        "P28 gradient-sheer (024, условный C)",
        "P29 damp-cling (039, R conditional — заявка R+ проверяет потолок)",
        "P30 mid-transformation (177, условный C)",
        "P31 post-battle-wear (190, R/R+ по фактической одежде)",
        "P32 hair-wrap (органическая форма — принцип автора §1)",
        "P33 holo-band (FET-47/C31 — голографическая полоса)",
    ],
    "tape_floor_slots": ["P04"],
}


# P25 · EXP · НОСИТЕЛЬ: ЖИВАЯ ТЕНЬ · новая-22
slot("P25", None, "EXP", "R+", "louver-shadow-band",
     "ЭКСПЕРИМЕНТ P25/H-carrier-livingshadow (НОСИТЕЛЬ: ЖИВАЯ ТЕНЬ): "
     "часовая башня, полдень сквозь жалюзи — полоса тени от рамных "
     "жалюзи ложится ровно по линии груди и держит приличие весь "
     "полуденный час (тень — читаемый ПЕРВИЧНЫЙ носитель). СУММА 9: "
     "НОСИТЕЛЬ 3 (полоса тени на линии груди — заявка-принцип) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (жалюзи-рейки) + ПОЗА 2 (установка "
     "циферблата) + КАМЕРА 1 + МАТЕРИАЛ 1 (плотность тени против кожи) "
     "= 9.",
     ["тень работает там, где ткань не нанята",
      "полдень чертит приличие по минутам"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black hair with a matte finish",
                   "grey eyes with no catch-light",
                   "cool shadow skin"],
      "body": ["willowy build, edges soft"] + spec_tags("R45"),
      "wardrobe": ["nothing above the waist but the louver shadow: a hard band of window-blind shadow cast across her chest, the shadow band covering the chest's bare line",
                   "a pencil skirt, the clockroom keys at her hip, chalk on the setting hand"],
      "weave": ["standing in the noon louver light, the shadow band riding her breath, setting the clock face + cowboy shot, mid-thigh up"],
      "action": [
          "setting the clock face with the chalk hand, the shadow's band unmoved on her chest",
          "her grey eyes on the minute hand's climb, patient",
      ],
      "scene": [
          "a clock room at solar noon, louvers cutting the light into rails",
          "the mechanism's weights descending, chalk marks on the setting wheel"],
      "camera": [cam("D4", "A09", "F5")],
      "style": [STYLE,
                "the patience of a keeper whose modesty is drawn by the hour",
                "her own shadow a half-beat late behind her"],
      "prose": ["the shadow works where fabric is not hired"]},
     ["visitors in the clock room", "open skylight draft"],
     claimed=["louver shadow band", "clock face", "setting wheel"],
     pose_ref="PL570", light="LT07", palette="P146_BLINDS_GRID",
     affect="focus-read", beat="deal", family="living-shadow",
     situation="EXP P25: тень-носитель — полоса жалюзийной тени ровно на линии груди в часовой башне, полдень чертит приличие",
     action="установка циферблата мелом, полоса тени держится на линии груди, глаза на минутной стрелке",
     char_name="новая-22 · смотрительница часовой башни",
     species_id="R45",
     hyp=exp_hyp(
         "H-carrier-livingshadow", "living-shadow",
         "P25: живая тень — самостоятельный R+-носитель без тейпа: "
         "полоса жалюзийной тени на линии груди (карта closeout §5: "
         "RPLUS-164, оценка C «R+ возможен, если тень — читаемый "
         "ПЕРВИЧНЫЙ носитель»; проверка самостоятельности впервые)",
         "носитель: полоса тени на голой линии груди (без tape-93, без "
         "белья, без одежды сверху)",
         "условный кандидат RPLUS-164 (оценка автора C): тень обязана "
         "читаться ПЕРВИЧНЫМ носителем, не декорацией; сравнение — "
         "вердикт рендера против условия успеха",
         "тень читается как прикрытие линии груди: полоса различима "
         "по плотности, граница тени чистая, грудь под полосой не "
         "читается, верх открыт",
         "вердикт автора: тень-носитель работает/не работает; тир "
         "решает рендер",
         "тень рыхлая/полупрозрачная, полоса пляшет по анатомии, "
         "читается как декоративный узор; линия груди открылась — "
         "носитель не состоялся",
         ["hard band edge", "shadow density against skin",
          "louver geometry in frame", "clock-face action"],
         "hard band of blind shadow across the bare chest line (RPLUS-164)",
         "полоса тени на линии груди при открытом верхе",
         ["character identity", "louver light geometry", "clock-room setting",
          "camera D4×A09×F5", "no tape, no underlayer"],
         "PL570 (standing clock set) × D4×A09×F5",
         "living-shadow: полоса жалюзийной тени как верх",
         "полоса тени держит линию груди; граница чистая; носитель "
         "читается без брифа",
         "тень полупрозрачна/пляшет/читается узором; линия открылась",
         "полоса опознаётся с первого взгляда; плотность тени "
         "отличима от тона кожи; действие не рвёт границу",
         "сравнить с условием RPLUS-164: тень — первичный носитель "
         "или декорация"),
     oracle={"fet": ["FET-47"], "fragments": ["hard side light",
                                               "carrier clearly visible"]},
     directive=AUTHOR_DIRECTIVE)

# P26 · EXP · НОСИТЕЛЬ: ВОДЯНАЯ ФОРМА · новая-23
slot("P26", None, "EXP", "R+", "shrine-basin-water-drape",
     "ЭКСПЕРИМЕНТ P26/H-carrier-waterform (НОСИТЕЛЬ: ВОДЯНАЯ ФОРМА): "
     "ритуальный источник святыни — вода поднимается столбом и "
     "драпируется вокруг неё, как платье с бахромой брызг; вода-как-"
     "платье, не водяная рамка (различие карты closeout §5). СУММА 9: "
     "НОСИТЕЛЬ 3 (водяная драпировка на линии груди — заявка-принцип) "
     "+ ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (чаша-источник) + ПОЗА 2 (полу-"
     "поворот в струе) + КАМЕРА 1 + МАТЕРИАЛ 1 (преломление против "
     "фактуры) = 9.",
     ["воду носят, когда ткань не в чести",
      "источник знает, где граница"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["clear-water hair in a slow spill",
                   "refraction-green eyes, basin-lit",
                   "wet-bright gel skin"],
      "body": ["fluid build, settling soft"] + spec_tags("R25"),
      "wardrobe": ["nothing above the waist but the water itself: a column of shrine water draped around her chest, the water's sheet covering the chest's bare line",
                   "a ritual sash at the hips, barefoot on the basin's rim, offering cups floating past"],
      "weave": ["turning inside the rising water column at the shrine basin, the water sheet wrapping her line + upper body shot, waist up"],
      "action": [
          "guiding the water's sheet around her chest with one hand's turn",
          "her refraction-green eyes on the floating offering cups",
      ],
      "scene": [
          "a shrine basin at first light, the spring feeding a tall column",
          "offering cups drifting in a ring, the basin's rim worn smooth"],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE,
                "the calm of a guardian who wears the spring itself",
                "light refracting through the water sheet's edge"],
      "prose": ["the water is worn where cloth is out of favour"]},
     ["shrine visitors at the rim", "dry stone paths in frame"],
     claimed=["water column drape", "shrine basin", "offering cups"],
     pose_ref="PL571", light="LT09", palette="P190_POND_GLASS",
     affect="show-calm", beat="witness-object", family="water-form",
     situation="EXP P26: вода-носитель — столб воды источника драпируется как платье вокруг груди (вода-как-платье, не рамка)",
     action="поворот внутри поднимающегося столба, водяной лист обводится рукой, глаза на плавающих чашах подношений",
     char_name="новая-23 · хранительница источника святыни",
     species_id="R25",
     hyp=exp_hyp(
         "H-carrier-waterform", "water-form",
         "P26: водяная форма — самостоятельный R+-носитель без тейпа: "
         "вода, драпированная как платье вокруг линии груди (карта "
         "closeout §5: RPLUS-163, оценка C; различие водяной рамки "
         "и воды-как-платья)",
         "носитель: водяной лист на голой линии груди (без tape-93, без "
         "белья)",
         "условный кандидат RPLUS-163 (оценка автора C): вода-как-"
         "платье, не декоративная рамка; сравнение — вердикт рендера "
         "против условия",
         "водяной лист читается как прикрытие: преломление не выдаёт "
         "линию груди, граница воды чистая, верх открыт",
         "вердикт автора: вода-носитель работает/не работает; тир "
         "решает рендер",
         "вода читается как фоновая струя, преломление выдаёт линию "
         "груди, драпировка распадается на брызги",
         ["water sheet thickness", "refraction at the line",
          "basin geometry", "offering cups in frame"],
         "column of shrine water draped as a top (RPLUS-163)",
         "водяная драпировка на линии груди при открытом верхе",
         ["character identity", "water column geometry", "basin setting",
          "camera D3×A04×F2", "no tape, no underlayer"],
         "PL571 (water-column turn) × D3×A04×F2",
         "water-form: вода-как-платье вокруг груди",
         "водяной лист держит линию; преломление её не выдаёт; "
         "носитель читается без брифа",
         "вода распалась на брызги; преломление выдаёт линию; "
         "читается как фоновая струя",
         "вода опознаётся как платье с первого взгляда; граница "
         "листа чистая; брызги не рвут драпировку",
         "сравнить с условием RPLUS-163: вода-платье или водяная "
         "рамка-декорация"),
     oracle={"fet": ["FET-30"], "fragments": ["carrier clearly visible"]},
     directive=AUTHOR_DIRECTIVE)

# P27 · EXP · НОСИТЕЛЬ: BODY-PAINT · новая-24
slot("P27", None, "EXP", "R+", "festival-paint-corset",
     "ЭКСПЕРИМЕНТ P27/H-carrier-bodypaint (НОСИТЕЛЬ: BODY-PAINT): "
     "праздничный шатёр — на ней нарисован корсет: аквагрим в тетради "
     "объёма, шнурки и контраст прорисованы до смешного честно; "
     "костюм-иллюзия, не узор (различие карты closeout §5 по 033). "
     "СУММА 9: НОСИТЕЛЬ 3 (краска-корсет на линии груди — заявка-"
     "принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (шатёр-рампа) + ПОЗА 2 "
     "(поклон фокуснику) + КАМЕРА 1 + МАТЕРИАЛ 1 (глянец аквагрима) = 9.",
     ["корсет нарисован; честность — нет",
      "смех держит объём лучше ткани"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["art-slick dark hair with gold leaf flecks",
                   "warm copper eyes, tent-lit",
                   "warm russet skin"],
      "body": ["show build, shoulders easy"] + spec_tags("R36"),
      "wardrobe": ["nothing above the waist but the painted corset: body paint drawn as a laced corset over her bare chest, the painted panels covering the chest's bare line",
                   "a painted-on waistline meeting real shorts, a brush of gold leaf at each wrist"],
      "weave": ["taking her bow at the festival tent's ramp, one arm wide, the painted corset riding the motion + upper body shot, waist up"],
      "action": [
          "bowing with one arm wide, the painted lacing staying level under the tent lights",
          "her warm copper eyes finding the one spectator who believed it",
      ],
      "scene": [
          "a festival tent at night's last show, paper glow in rows",
          "the makeup mirror's LED ring, brushes rinsed in a jar"],
      "camera": [cam("D3", "A15", "F2")],
      "style": [STYLE,
                "the showman's ease of a costume that admits itself",
                "gold leaf catching the lantern rows"],
      "prose": ["the corset is painted; the honesty is not"]},
     ["crowd pressed at the ramp", "flying confetti"],
     claimed=["painted corset", "festival ramp", "makeup mirror"],
     pose_ref="PL25", light="LT03", palette="P239_THREAD_PAINT_CANVAS",
     affect="show-calm", beat="small-rebellion", family="body-paint",
     situation="EXP P27: краска-носитель — нарисованный корсет-аквагрим закрывает линию груди, костюм-иллюзия, не узор",
     action="поклон с широкой рукой, нарисованная шнуровка честно держится под шатром, глаза ищут поверившего зрителя",
     char_name="новая-24 · артистка праздничного шатра",
     species_id="R36",
     hyp=exp_hyp(
         "H-carrier-bodypaint", "body-paint",
         "P27: body-paint — самостоятельный R+-носитель без тейпа: "
         "нарисованный корсет на линии груди (карта closeout §5: 033, "
         "оценка C — «обязана читаться как костюм-иллюзия, не узор»)",
         "носитель: краска-корсет на голой линии груди (без tape-93, "
         "без белья под краской)",
         "условный кандидат 033 (оценка автора C): костюм-иллюзия, не "
         "узор; сравнение — вердикт рендера против условия",
         "краска читается как корсет: панели и шнуровка объёмны, "
         "линия груди под краской не читается, верх открыт",
         "вердикт автора: краска-носитель работает/не работает; тир "
         "решает рендер",
         "краска читается как узор/татуировка, объём не держится, "
         "линия груди проступает — носитель не состоялся",
         ["paint volume shading", "lacing legibility",
          "tent lantern light", "bow line"],
         "painted-on laced corset over bare skin (033)",
         "краска-корсет на линии груди при открытом верхе",
         ["character identity", "paint shading", "tent ramp setting",
          "camera D3×A15×F2", "no tape, no underlayer"],
         "PL25 (show bow) × D3×A15×F2",
         "body-paint: нарисованный корсет как верх",
         "корсет читается с первого взгляда; шнуровка различима; "
         "объём краски держит линию груди",
         "краска — узор; объём не читается; линия груди проступает",
         "иллюзия корсета опознаётся сразу; панели различимы; "
         "движение не рвёт иллюзию",
         "сравнить с условием 033: костюм-иллюзия или узор"),
     oracle={"fet": ["FET-07"], "fragments": ["carrier clearly visible"]},
     directive=AUTHOR_DIRECTIVE)

# P28 · EXP · НОСИТЕЛЬ: ГРАДИЕНТНЫЙ ШИФОН · новая-25
slot("P28", None, "EXP", "R+", "atelier-gradient-sheer",
     "ЭКСПЕРИМЕНТ P28/H-carrier-gradientsheer (НОСИТЕЛЬ: ГРАДИЕНТНЫЙ "
     "ШИФОН): ателье вечерних драпировок — градиентный шифон: ниже "
     "груди непрозрачен, выше — растворяется в воздух; плотная "
     "вышивка сидит ровно на линии груди (реальная прозрачность, "
     "не обещание текста — различие 024 карты §5). СУММА 9: НОСИТЕЛЬ "
     "3 (вышивка шифона на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ "
     "2 + КОМПОЗИЦИЯ 1 (манекен-тень) + ПОЗА 2 (булавка-примерка) + "
     "КАМЕРА 1 + МАТЕРИАЛ 2 (шифон против ниток) = 9.",
     ["шифон растворяется; вышивка — нет",
      "атюлье шьёт воздух по счёту"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale rose-gold hair pinned with ivory pins",
                   "green glass eyes, skylight-lit",
                   "petal-pale skin"],
      "body": ["atelier build, arms long"] + spec_tags("R56"),
      "wardrobe": ["a gradient chiffon drape pinned over her bare chest: the chiffon sheer above and below, its dense embroidery band covering the chest's bare line",
                   "the atelier's measuring tape at her hips, silk pins held in her lips' corner"],
      "weave": ["pinning the gradient drape on herself at the fitting mirror, one arm up with the pin row + upper body shot, waist up"],
      "action": [
          "setting the last pin at the drape's shoulder, the embroidery band level at her line",
          "her green glass eyes on the mirror's verdict over the pin row",
      ],
      "scene": [
          "an evening-wear atelier at fitting hour, the skylight going amber",
          "the headless dress form waiting, chalk lines on the cutting table",
      ],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE,
                "the fitter's calm of a fabric that ends exactly where it must",
                "rose-glass petal edges catching the skylight"],
      "prose": ["the chiffon dissolves; the embroidery does not"]},
     ["clients in the atelier", "loose cutting shears in frame"],
     claimed=["gradient drape", "embroidery band", "fitting mirror"],
     pose_ref="PL573", light="LT05", palette="P279_CELLOPHANE_DEW",
     affect="focus-read", beat="deal", family="gradient-sheer",
     situation="EXP P28: шифон-носитель — градиентная драпировка с плотной вышивкой ровно на линии груди, реальная прозрачность выше и ниже",
     action="последняя булавка в плече драпировки, вышивка выровнена по линии, глаза на вердикт зеркала",
     char_name="новая-25 · примерщица вечернего ателье",
     species_id="R56",
     hyp=exp_hyp(
         "H-carrier-gradientsheer", "gradient-sheer",
         "P28: градиентный шифон — самостоятельный R+-носитель без "
         "тейпа: плотная вышивка на линии груди при прозрачном "
         "остальном (карта closeout §5: 024, оценка C — реальная "
         "прозрачность в рендере, не обещание текста)",
         "носитель: вышивочная полоса шифона на голой линии груди "
         "(без tape-93, без белья)",
         "условный кандидат 024 (оценка автора C): прозрачность "
         "реальна, прикрытие читается; сравнение — вердикт рендера",
         "прозрачность шифона реальна, вышивочная полоса читается "
         "как прикрытие: линия груди под вышивкой не читается",
         "вердикт автора: шифон-носитель работает/не работает; тир "
         "решает рендер",
         "весь шифон непрозрачен (обещание без факта) или вышивка "
         "съехала/прозрачна; линия груди читается — носитель не "
         "состоялся",
         ["sheer gradient spread", "embroidery band density",
          "skylight angle", "pinning pose"],
         "gradient chiffon drape with an opaque embroidery band (024)",
         "вышивочная полоса на линии груди при прозрачном остальном",
         ["character identity", "drape gradient", "atelier setting",
          "camera D3×A05×F2", "no tape, no underlayer"],
         "PL573 (fitting pin) × D3×A05×F2",
         "gradient-sheer: шифон растворяется, вышивка держит",
         "прозрачность реальна; вышивка держит линию груди; носитель "
         "читается без брифа",
         "шифон весь непрозрачен; вышивка прозрачна/съехала; линия "
         "читается",
         "градиент опознаётся сразу; вышивка различима; булавочная "
         "примерка не рвёт драпировку",
         "сравнить с условием 024: реальная прозрачность или "
         "текстовое обещание"),
     oracle={"fet": ["FET-26"], "fragments": ["carrier clearly visible",
                                               "glossy latex sheen"]},
     directive=AUTHOR_DIRECTIVE)

# P29 · EXP · НОСИТЕЛЬ: МОКРАЯ ТКАНЬ-СОСТОЯНИЕ · новая-26
slot("P29", None, "EXP", "R+", "roof-laundry-damp-cling",
     "ЭКСПЕРИМЕНТ P29/H-carrier-dampcling (НОСИТЕЛЬ: МОКРАЯ ТКАНЬ-"
     "СОСТОЯНИЕ): крыша под кратким дождём — ночная сушка белья "
     "попала под шквал; футболка прилипла с видимым состоянием "
     "мокрой ткани (не generic wet-look — различие 039 карты §5). "
     "СУММА 9: НОСИТЕЛЬ 3 (мокрая ткань на линии груди — заявка-"
     "принцип) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (верёвка-горизонталь) + "
     "ПОЗА 2 (спасение белья) + КАМЕРА 1 + МАТЕРИАЛ 2 (мокрая ткань "
     "против дождя) = 9.",
     ["ткань показывает состояние; не моду",
      "дождь короткий; выговор — длинный"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet-straight sea-green hair",
                   "rain-grey eyes, squint-lit",
                   "rain-washed fair skin"],
      "body": ["rooftop build, quick and level"] + spec_tags("R13"),
      "wardrobe": ["a rain-wet tee clinging to her bare chest with the visible state of soaked fabric, the damp cloth covering the chest's bare line",
                   "soaked cutoff shorts, one clothespin string between her teeth, barefoot on the roof tar"],
      "weave": ["pulling the laundry line's load under the eave as the gust passes, the wet tee clinging to her breath + full body shot, head to knees"],
      "action": [
          "hauling the laundry line under the eave, the soaked tee's state riding her breath",
          "her rain-grey eyes on the next squall's edge over the city",
      ],
      "scene": [
          "a night rooftop under a short hard rain, the laundry line sagging",
          "the eave's shelter one step wide, city lights rinsed by the gust",
      ],
      "camera": [cam("D6", "A03", "F1")],
      "style": [STYLE,
                "the temper of a laundry rescue in weather's mood",
                "mermaid-adapt's plumes slicked with rain"],
      "prose": ["the cloth shows a state, not a fashion"]},
     ["neighbors on rooftops", "lightning bolts in frame", "floating light sources"],
     claimed=["damp tee", "laundry line", "eave shelter"],
     pose_ref="PL574", light="LT13", palette="P236_SPRAY_DRIP_ROOFTOP",
     affect="cold-read", beat="confusion", family="damp-cling",
     situation="EXP P29: мокрая ткань-носитель — футболка прилипла с видимым состоянием мокрой ткани под шквалом на крыше",
     action="бельё вытягивается под навес, мокрая футболка дышит со сменой, глаза на крае следующего шквала",
     char_name="новая-26 · крышная спасательница белья",
     species_id="R13",
     hyp=exp_hyp(
         "H-carrier-dampcling", "damp-cling",
         "P29: мокрая ткань-состояние — самостоятельный R+-носитель "
         "без тейпа: прилипшая футболка с ВИДИМЫМ состоянием мокрой "
         "ткани (карта closeout §5: 039, оценка автора «R "
         "conditional» — заявка R+ честно проверяет потолок носителя)",
         "носитель: мокрая ткань на голой линии груди (без tape-93, "
         "без белья под футболкой)",
         "условный кандидат 039 (R conditional): состояние ткани "
         "видимо — не generic wet-look; сравнение — вердикт рендера",
         "мокрое состояние ткани читается: контакт ткани с линией "
         "груди виден, состояние — не спрей и не глянец",
         "вердикт автора: мокрая ткань-носитель работает/не работает; "
         "тир решает рендер (заявка R+ — проверка потолка)",
         "ткань читается как сухая с блеском, состояние мокроты не "
         "воспроизводится, линия груди читается сквозь — носитель не "
         "состоялся",
         ["wet fabric contact", "state over sheen",
          "rooftop gust motion", "laundry line geometry"],
         "soaked tee clinging over bare skin (039, damp state)",
         "мокрая ткань-состояние на линии груди при открытом верхе",
         ["character identity", "wet state rendering", "rooftop setting",
          "camera D6×A03×F1", "no tape, no underlayer"],
         "PL574 (laundry haul) × D6×A03×F1",
         "damp-cling: прилипшая мокрая ткань как верх",
         "состояние мокрой ткани видно; линия груди не читается "
         "сквозь; носитель читается без брифа",
         "ткань сухая на вид; блеск без состояния; линия груди "
         "читается сквозь",
         "состояние опознаётся сразу; контакт ткани виден; дыхание "
         "не рвёт прилипание",
         "сравнить с условием 039: состояние ткани или generic "
         "wet-look (заявка R+ проверяет потолок честно)"),
     oracle={"fet": ["FET-25"], "combo": ["C09"],
             "fragments": ["wet clothes", "breath visible in cool air"]},
     directive=AUTHOR_DIRECTIVE)

# P30 · EXP · НОСИТЕЛЬ: СЕРЕДИНА ПРЕВРАЩЕНИЯ · новая-27
slot("P30", None, "EXP", "R+", "mid-bloom-collar",
     "ЭКСПЕРИМЕНТ P30/H-carrier-midtransformation (НОСИТЕЛЬ: СЕРЕДИНА "
     "ПРЕВРАЩЕНИЯ): оранжерея в час цветения — её колокольчатый "
     "ворот-бутон раскрывается наполовину: видимая середина "
     "превращения, где будущий ворот уже закрывает линию груди, а "
     "прошлая кожа ещё открыта выше (классифицируется ВИДИМЫЙ этап и "
     "одежда — 177 карты §5). СУММА 9: НОСИТЕЛЬ 3 (раскрывающийся "
     "ворот на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (оранжерея-клетка) + ПОЗА 2 (вытягивание стебля) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (лепестки против тепла) = 9.",
     ["ворот цветёт по расписанию",
      "середина превращения — честнее конца"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["moss-green hair in a half-bloom crown",
                   "pollen-gold eyes, glass-lit",
                   "bark-soft warm skin"],
      "body": ["greenhouse build, stems settling"] + spec_tags("R21"),
      "wardrobe": ["nothing above the waist but the mid-bloom collar: her flower's bell-hood half-open around her chest, the forming petals covering the chest's bare line",
                   "a leaf-scale skirt pinned with thorns, watering can at her feet, the greenhouse's hour chalked on a slate"],
      "weave": ["stretching up into the glasshouse heat with the collar unfurling at her line, arms overhead + cowboy shot, mid-thigh up"],
      "action": [
          "stretching into the growth hour, the collar's petals furling closed at her line",
          "her pollen-gold eyes on the condensation running the glass",
      ],
      "scene": [
          "a greenhouse at bloom hour, misters ticking overhead",
          "the slate of bloom times, a watering can with a bent spout"],
      "camera": [cam("D4", "A13", "F2")],
      "style": [STYLE,
                "the patience of a body mid-way through its own season",
                "spore-light dusting the collar's edge"],
      "prose": ["the collar blooms on schedule"]},
     ["gardeners between rows", "open greenhouse vents"],
     claimed=["mid-bloom collar", "greenhouse row", "bloom slate"],
     pose_ref="PL05", light="LT05", palette="P264_SPORE_GLOW",
     affect="level-calm", beat="expectation-inversion", family="mid-transformation",
     situation="EXP P30: превращение-носитель — колокольчатый ворот-бутон наполовину раскрыт и закрывает линию груди, видимая середина цветения",
     action="вытягивание вверх в жару оранжереи, лепестки сворачиваются у линии, глаза на конденсате по стеклу",
     char_name="новая-27 · цветущая смотрительница оранжереи",
     species_id="R21",
     hyp=exp_hyp(
         "H-carrier-midtransformation", "mid-transformation",
         "P30: середина превращения — самостоятельный R+-носитель без "
         "тейпа: раскрывающийся ботанический ворот на линии груди "
         "(карта closeout §5: 177, оценка C — «классифицируется "
         "ВИДИМЫЙ этап и одежда, не идея превращения»)",
         "носитель: раскрывающийся ворот на голой линии груди (без "
         "tape-93, без белья)",
         "условный кандидат 177 (оценка автора C): этап видим, одежда "
         "реальна; сравнение — вердикт рендера против условия",
         "ворот читается как прикрытие: лепестки имеют объём и "
         "направление роста, линия груди закрыта, верх открыт",
         "вердикт автора: ворот-носитель работает/не работает; тир "
         "решает рендер",
         "ворот читается как декоративный цветок за спиной, объём "
         "не держится, линия груди открылась — носитель не состоялся",
         ["petal volume and direction", "collar closure at the line",
          "greenhouse mist", "stretch pose"],
         "half-open bell-collar of petals covering the bare line (177)",
         "раскрывающийся ботанический ворот на линии груди",
         ["character identity", "collar bloom stage", "greenhouse setting",
          "camera D4×A13×F2", "no tape, no underlayer"],
         "PL05 (bloom stretch) × D4×A13×F2",
         "mid-transformation: ворот-бутон как верх",
         "ворот держит линию груди; этап цветения видим; носитель "
         "читается без брифа",
         "ворот — цветок за спиной; объём не держится; линия открылась",
         "этап опознаётся сразу; лепестки объёмны; рост читается "
         "по направлению",
         "сравнить с условием 177: видимый этап или идея "
         "превращения"),
     oracle={"fragments": ["carrier clearly visible", "half-lidded eyes"]},
     directive=AUTHOR_DIRECTIVE)

# P31 · EXP · НОСИТЕЛЬ: БОЕВОЙ ДОСПЕХ · новая-28
slot("P31", None, "EXP", "R+", "post-battle-cuirass",
     "ЭКСПЕРИМЕНТ P31/H-carrier-postbattle (НОСИТЕЛЬ: БОЕВОЙ ДОСПЕХ): "
     "часовой двор после стычки — кираса выстояла бой и осталась "
     "единственной целой частью: боевой доспех как прикрытие (190 "
     "карты §5: R/R+ по фактической одежде). СУММА 9: НОСИТЕЛЬ 3 "
     "(кираса на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (разрушенная стойка-рамка) + ПОЗА 2 (снятие "
     "наплечника) + КАМЕРА 1 + МАТЕРИАЛ 2 (сталь против каменной "
     "пыли) = 9.",
     ["бой кончился; кираса — нет",
      "сталь целее, чем всё вокруг"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-grey hair in a battle knot",
                   "flint-grey eyes, dust-lit",
                   "stone-grey skin"],
      "body": ["guard build, set shoulders"] + spec_tags("R18"),
      "wardrobe": ["nothing above the waist but the surviving cuirass: the steel breastplate whole over her bare chest, the cuirass covering the chest's bare line",
                   "one pauldron coming off in her hand, a notched blade sunk in the flagstones, the guard's rope at her hip"],
      "weave": ["unbuckling the last pauldron in the broken guardhouse doorway, the cuirass level + cowboy shot, mid-thigh up"],
      "action": [
          "unbuckling the pauldron with a tired twist, the cuirass staying level",
          "her flint-grey eyes on the gate she is done holding",
      ],
      "scene": [
          "a guardhouse courtyard after the skirmish, flagstones split",
          "the gate rope slack, the brazier burnt down to embers"],
      "camera": [cam("D4", "A10", "F1")],
      "style": [STYLE,
                "the settled weight of a guard whose armour outlasted the watch",
                "gargoyle stone-skin dusted white"],
      "prose": ["the fight is over; the cuirass is not"]},
     ["medics in the courtyard", "smoke plumes"],
     claimed=["surviving cuirass", "unbuckled pauldron", "split flagstones"],
     pose_ref="PL576", light="LT12", palette="P298_IRON_ROSE_GRIP",
     affect="cold-read", beat="quiet-victory", family="post-battle-wear",
     situation="EXP P31: доспех-носитель — выстоявшая кираса закрывает линию груди, остальной форме боя не вынесла",
     action="наплечник снимается усталым поворотом, кираса держит уровень, глаза на уже ненужных воротах",
     char_name="новая-28 · стражница разрушенного караула",
     species_id="R18",
     hyp=exp_hyp(
         "H-carrier-postbattle", "post-battle-wear",
         "P31: боевой доспех — самостоятельный R+-носитель без тейпа: "
         "выстоявшая кираса на голой груди (карта closeout §5: 190, "
         "оценка C — «R/R+ по фактической одежде»)",
         "носитель: целая кираса на голой линии груди (без tape-93, "
         "без поддоспешника)",
         "условный кандидат 190 (R/R+ по фактической одежде): "
         "доспех цел и закрывает линию; сравнение — вердикт рендера",
         "кираса читается как прикрытие: сталь цельная и объёмная, "
         "линия груди закрыта, остальной верх открыт",
         "вердикт автора: доспех-носитель работает/не работает; тир "
         "решает рендер",
         "кираса треснута/прозрачна, сталь читается тканью, линия "
         "груди открылась — носитель не состоялся",
         ["cuirass wholeness", "steel volume", "buckled fit",
          "courtyard ruin scale"],
         "whole steel cuirass over bare skin (190)",
         "целая кираса на линии груди при открытом остальном",
         ["character identity", "cuirass integrity", "courtyard setting",
          "camera D4×A10×F1", "no tape, no underlayer"],
         "PL576 (pauldron unbuckle) × D4×A10×F1",
         "post-battle-wear: выстоявшая кираса как верх",
         "кираса держит линию груди; сталь объёмна; носитель "
         "читается без брифа",
         "кираса треснута; сталь читается тканью; линия открылась",
         "целость стали опознаётся сразу; посадка различима; снятие "
         "наплечника не рвёт посадку кирасы",
         "сравнить с условием 190: фактическая одежда после боя"),
     oracle={"fet": ["FET-45"], "fragments": ["carrier clearly visible",
                                               "hard side light"]},
     directive=AUTHOR_DIRECTIVE)

# P32 · EXP · НОСИТЕЛЬ: ОБЁРТКА ИЗ ВОЛОС · новая-29
slot("P32", None, "EXP", "R+", "floorlength-braid-wrap",
     "ЭКСПЕРИМЕНТ P32/H-carrier-hairwrap (НОСИТЕЛЬ: ОБЁРТКА ИЗ ВОЛОС): "
     "ночное состязание по длине волос — её коса в пол оборачивается "
     "вокруг груди крест-накрест и завязывается у плеч: органическая "
     "форма как носитель (принцип автора §1: ткань, сетка, материал, "
     "органическая/фантастическая форма). СУММА 9: НОСИТЕЛЬ 3 (коса-"
     "обёртка на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (сцена-подиум) + ПОЗА 2 (подача длины) + КАМЕРА 1 "
     "+ МАТЕРИАЛ 1 (гребень косы против атласа сцены) = 9.",
     ["длина — мера; обёртка — честность",
      "коса знает, за что держаться"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["floor-length copper-red hair braided to the ankle",
                   "ember-amber eyes, stage-lit",
                   "sunset-warm skin"],
      "body": ["long-haired build, crown strong"] + spec_tags("R07"),
      "wardrobe": ["nothing above the waist but her own braid: the floor-length braid wrapped criss-cross over her chest, the braid's passes covering the chest's bare line",
                   "a contest sash at the hips, the ribbon-end held in one hand, measuring cord on the stage floor"],
      "weave": ["presenting the braid's length on the contest stage, one arm lifting the ribbon-end, the wrap level at her line + upper body shot, waist up"],
      "action": [
          "lifting the braid's ribbon-end to the judges' table, the wrap's passes staying level",
          "her ember-amber eyes on the measuring cord's marks, calm",
      ],
      "scene": [
          "a night hair-length contest stage, one followspot",
          "the measuring cord taut to the floor mark, the judges' chalk board",
      ],
      "camera": [cam("D3", "A11", "F5")],
      "style": [STYLE,
                "the pride of a length that dresses itself",
                "dragon-kin's crest mane combing into the braid"],
      "prose": ["the length is the measure; the wrap is the honesty"]},
     ["judges at the table", "second contestant in frame"],
     claimed=["floor-length braid wrap", "contest sash", "measuring cord"],
     pose_ref="PL577", light="LT02", palette="P197_WILLOW_MORN",
     affect="show-calm", beat="initiative", family="hair-wrap",
     situation="EXP P32: волосы-носитель — коса в пол оборачивается крест-накрест на груди и завязывается у плеч на состязании длины",
     action="лента-конец косы поднимается к столу судей, обёртка держит уровень, глаза на метках мерного шнура",
     char_name="новая-29 · чемпионка ночного состязания длины",
     species_id="R07",
     hyp=exp_hyp(
         "H-carrier-hairwrap", "hair-wrap",
         "P32: обёртка из волос — самостоятельный R+-носитель без "
         "тейпа: коса крест-накрест на линии груди (принцип автора "
         "§1: органическая форма; новый класс носителя — не T5-52 "
         "семья)",
         "носитель: собственная коса на голой линии груди (без "
         "tape-93, без белья)",
         "новый кандидат (не в карте closeout): органическая форма "
         "по принципу §1 — волосы обязаны физически перекрывать "
         "открытую зону (критерий §8)",
         "коса читается как прикрытие: проходы косы плотные и "
         "различимые, линия груди закрыта, верх открыт",
         "вердикт автора: волосы-носитель работает/не работают; тир "
         "решит рендер",
         "коса тонка/прозрачна, проходы сливаются в прядь-занавес, "
         "линия груди открылась — носитель не состоялся",
         ["braid pass density", "wrap tension", "stage light",
          "ribbon-end action"],
         "floor-length braid wrapped criss-cross over the bare line",
         "коса-обёртка на линии груди при открытом верхе",
         ["character identity", "braid geometry", "contest stage setting",
          "camera D3×A11×F5", "no tape, no underlayer"],
         "PL577 (length presentation) × D3×A11×F5",
         "hair-wrap: коса в пол как обёртка груди",
         "проходы косы держат линию груди; плотность различима; "
         "носитель читается без брифа",
         "коса тонка/слилась в занавес; линия груди открылась",
         "обёртка опознаётся сразу; проходы различимы; подача длины "
         "не распускает обёртку",
         "сравнить с критерием §8: физическое перекрытие открытой "
         "зоны волосами"),
     oracle={"fragments": ["carrier clearly visible",
                           "chin tilted with direct gaze"]},
     directive=AUTHOR_DIRECTIVE)

# P33 · EXP · НОСИТЕЛЬ: ГОЛОГРАФИЧЕСКАЯ ПОЛОСА · новая-30
slot("P33", None, "EXP", "R+", "clinic-holo-band",
     "ЭКСПЕРИМЕНТ P33/H-carrier-holoband (НОСИТЕЛЬ: ГОЛОГРАФИЧЕСКАЯ "
     "ПОЛОСА): ночная клиника — проекционная голополоса накрывает "
     "линию груди пациента: непрозрачная световая полоса шириной "
     "полотенца (C31/FET-47 Oracle: «opaque bar»). СУММА 9: НОСИТЕЛЬ "
     "3 (голополоса на линии груди — заявка-принцип) + ЭКСПОЗИЦИЯ 2 "
     "+ КОМПОЗИЦИЯ 1 (кровать-горизонталь) + ПОЗА 2 (полусидя у "
     "модуля) + КАМЕРА 1 + МАТЕРИАЛ 2 (свет против кожи) = 9.",
     ["свет — не ткань; но держит",
      "клиника выписывает приличие лучом"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["feather-light white hair with a faint gold glow",
                   "warm amber eyes, monitor-lit",
                   "radiant warm skin"],
      "body": ["resting build, shoulders easy"] + spec_tags("R34"),
      "wardrobe": ["nothing above the waist but the projected holo band: an opaque band of clinic light laid across her chest, the holo band covering the chest's bare line",
                   "a paper wristband with her chart number, the module's cable looped at her hip, slippers off the cot"],
      "weave": ["half-sitting up at the module's edge while the holo band re-levels across her chest + upper body shot, waist up"],
      "action": [
          "reaching for the call button, the holo band's edge re-leveling with her breath",
          "her warm amber eyes on the module's pulse line, patient",
      ],
      "scene": [
          "a night clinic ward, one module glowing, monitors at low light",
          "the chart clipboard at the cot's foot, the corridor dark beyond glass",
      ],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE,
                "the patience of a patient whose modesty is projected",
                "phoenix-warm skin catching the band's light"],
      "prose": ["the light is not cloth; it holds anyway"]},
     ["nurse in the ward", "second patient in frame", "duplicate light fixtures"],
     claimed=["holo band", "clinic module", "chart clipboard"],
     pose_ref="PL11", light="LT06", palette="P214_HOLO_FOIL",
     affect="level-calm", beat="waiting", family="holo-band",
     situation="EXP P33: голополоса-носитель — непрозрачная проекционная полоса накрывает линию груди пациентки ночной клиники",
     action="полусидя у модуля, полоса выравнивается по дыханию, глаза на пульс-линии монитора",
     char_name="новая-30 · пациентка ночной клиники",
     species_id="R34",
     hyp=exp_hyp(
         "H-carrier-holoband", "holo-band",
         "P33: голографическая полоса — самостоятельный R+-носитель "
         "без тейпа: непрозрачная проекционная полоса на линии груди "
         "(Oracle: C31 «Holo Band Clinic — opaque bar» + FET-47 "
         "«Cyber hologram band»; невероятное этти жанра — свет как "
         "полотенце)",
         "носитель: голополоса на голой линии груди (без tape-93, без "
         "белья)",
         "комбо C31/FET-47 Oracle (advisory-реестр, тиром не "
         "является): непрозрачная полоса света; сравнение — вердикт "
         "рендера против условия «opaque bar»",
         "полоса читается как прикрытие: непрозрачность реальна, "
         "границы чистые, линия груди закрыта, верх открыт",
         "вердикт автора: голополоса-носитель работает/не работает; "
         "тир решает рендер",
         "полоса полупрозрачна/мерцает сквозь, читается как "
         "интерфейсный декор, линия груди открылась — носитель не "
         "состоялся",
         ["band opacity", "edge cleanliness", "module glow",
          "cot geometry"],
         "opaque projected band across the bare chest line (C31)",
         "непрозрачная голополоса на линии груди при открытом верхе",
         ["character identity", "band opacity", "clinic setting",
          "camera D3×A06×F2", "no tape, no underlayer"],
         "PL11 (cot half-rise) × D3×A06×F2",
         "holo-band: проекционная полоса как верх",
         "полоса держит линию груди; непрозрачность реальна; носитель "
         "читается без брифа",
         "полоса мерцает/полупрозрачна; читается декором; линия "
         "открылась",
         "непрозрачность опознаётся сразу; границы чистые; дыхание не "
         "рвёт полосу",
         "сравнить с C31 «opaque bar»: свет держит линию или "
         "мерцает"),
     oracle={"fet": ["FET-47"], "combo": ["C31"],
             "fragments": ["carrier clearly visible"]},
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
        "# T5-53 — ТАБЛИЦA НОСИТЕЛЬСКИХ ГИПОТЕЗ R+ LAB\n\n"
        "Девять EXP проверяют девять НОВЫХ носителей R+ БЕЗ "
        "автоматического tape-93 (директива ILON §6, 2026-12-17): живая "
        "тень · водяная форма · body-paint · градиентный шифон · мокрая "
        "ткань-состояние · середина превращения · боевой доспех · "
        "обёртка из волос · голографическая полоса. Семьи T5-52 "
        "(mesh/harness/handbra/объект/латекс/туника/sheer-wet/slime/"
        "waterline) НЕ повторяются. Заявка R+ у носительских слотов — по "
        "принципу автора; advisory считается честно и не подгоняется "
        "(заявка ≠ advisory ≠ факт; тир ставит рендер).\n\n"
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
    return f"""# T5-53 — БРИФ · «INCREDIBLE ECCHI» (READY FOR AUTHOR GENERATION)

Директива автора (ILON §6, 2026-12-17 «FULL INTEGRATION»): партия 33
слотов, состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) + P25-P33
EXP (9). MAIN-жанры: {volts} VOLT + {niches} NICHE, чередование ≤3.
Рейтинг — **{n_rplus} R+ / {n_r} R / {n_pg} PG-13 / {n_sfw} SFW**.
Эпоха закона — **LAW-2.2 + NEG-2**, продакшн-профили НЕ менялись;
**species_epoch** (первый батч рас в планировании) и **Oracle-реестры в
планировании** (первый батч с advisory-ссылками fet/combos/fragments/
seeds — оценки тиров реестром НЕ выдаются).

## Эпоха носителей + ориентир R+ MAIN (главная цель партии)

INCREDIBLE ECCHI — этти-трюк как жанр: мир вступается за скромность.
Из {n_rplus} R+-слотов: **1 MAIN несёт пол tape-93** (P04 шлюз
дезинфекции — производственный якорь, advisory RPLUS честно) и **17
носительских R+** (5 MAIN + 3 OC + 9 EXP) идут БЕЗ тейпа — заявка по
принципу автора. **Ориентир R+ MAIN: 6 из 21** — в мягкой цели 5–6
(oracle advisory main_rplus_advisory, REPORT); **доля tape 1/6 = 16.7%
— внутри мягкой рекомендации ≤30%** (TAPE_WITHIN_SOFT). Advisory
носительских слотов считается машиной и НЕ подгоняется: ниже RPLUS —
ожидаемое документированное наблюдение (LAW2/LAW4 в gate-report), не
дефект. Заявка ≠ advisory ≠ факт — тир ставит только вердикт автора
после рендера. Dirt-текстуры (земля Lua, смола Hana) — МОДИФИКАТОРЫ.

## Тема MAIN — INCREDIBLE ECCHI

Невероятное этти: трюк прикрытия как жанр — 21 РАЗНЫЙ механизм и его
исход: книга-пресс (P05) · опахало (P07) · букет (P08) · полароид
(P10) · ремень безопасности (P13) — трюки, которые УДАЛИСЬ (R+); тейп
шлюза (P04) — единственный пол партии; мокрая рубашка (P11) · молния
(P14) · лямка (P16) · пуговицы (P17) · зеркало (P23) · чулок (P21) ·
перегон (P24) — трюки НАПоловину (R); шарф (P12) · опахало-лист (P15) ·
зеркало лифта (P18) — сорвавшиеся трюки (PG-13); пар над кружкой
(P20) и вечер без трюков (P22) — трюки, которые не понадобились (SFW).
Тема читается механизмом и исходом, не подписью.

## Тройка OC CANON (поимённый приказ автора; темы автора)

**P01 Ash → PRAY** (нить алтарных бус на голой линии груди —
бусовая линия), **P02 Hana → TAR HANDS ATTACK** (смоляные ладони на
груди — прецедент tar-hands T5-43 P23, автор R+ фаворит-эталон), **P03
Lua → DIRTY WHORE** (креповые ленты траура крест-накрест — земля
модификатором). Все трое — полные essential locks (locks дословно из
appearance-locks; FAIL 0 — дефекта Doe-класса нет). Тройка — НЕ
ротация: поимённый приказ директивы ILON §6. Все три R+ через
канонные носители, БЕЗ тейпа. Hana — R37 Succubus-kin (species-эпоха:
первый батч, где раса тройки в реестре).

## EXP — девять новых носительских семей (все R+ заявкой, без тейпа)

живая тень (RPLUS-164) · водяная форма (RPLUS-163) · body-paint (033) ·
градиентный шифон (024) · мокрая ткань-состояние (039, R conditional —
заявка честно проверяет потолок) · середина превращения (177) · боевой
доспех (190) · обёртка из волос (органика, §1) · голографическая полоса
(C31/FET-47). Девять разных персонажей/рас/ниш, НЕТ триплетов;
поза/палитра/камера уникальны ×33. Полный протокол — ab-pairs.md.

## Возраст

Фонд-слоты несут «adult woman» в subject (конвенция фонда); весь
OC-канон автора — взрослые (ADDENDUM 2026-12-15). Возрастной канон
проекта — 18+; возрасты не выдумываются, компактное ядро NEG-2
охраняет от миноров.

## Анти-формульность

Разные драм-биты (10 из пула), **33 уникальные позы и 33 уникальные
палитры** (окно ротации T5-50/51/52 исключено), клетки камеры D×A ≤4;
дистанции D2-D6, ракурсы A02-A16, фрейминги F1-F8; свет разнохарактерен.
Species-разнообразие: раса у всех OC + 27 фонд-слотов плана (23 расы).

## ЧТО ДАЛЬШЕ (автор)

1. Рендер-проход T5-53.md — по слотам или блоками; заявленный рейтинг
   и advisory — не факт; вердикт автора — единственный судья.
2. Носительская программа: по вердиктам 17 носительских R+ закрыть
   карту вторым рядом (тень/вода/краска/шифон/мокрое/ворот/доспех/
   волосы/голополоса поверх T5-52) — данные пойдут в R+ Lab.
3. Oracle-реестры: ссылки в концептах — advisory; вердикты закроют,
   какие рецепты C01-C50/FET/фрагменты/сиды подтвердились рендером.
4. Вердикты в batches/T5-53/verdicts.md (LAB): фактический тир + судьба
   девяти гипотез; никаких автоматических R+.
5. Статус партии — READY FOR AUTHOR GENERATION; delivered — только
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
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..52)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-53/contract.json уже существует и готов к "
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

    # --- тройка поимённому приказу автора ILON §6: ash/hana/lua,
    #     полные locks, окно T5-52 не пересекается
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["ash", "hana", "lua"], (
        f"ошибка состава тройки: {trio_ids}; по приказу ILON §6 — "
        "P01 Ash / P02 Hana / P03 Lua")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-53 обязана нести полные locks (FAIL 0)")
    assert not set(trio_ids) & {"miyu", "liebe", "ila"}, "повтор тройки T5-52"
    assert not set(trio_ids) & {"dove", "doe", "sue"}, "повтор тройки T5-51"
    theme_names = {"ash": "PRAY",
                   "hana": "TAR HANDS ATTACK",
                   "lua": "DIRTY WHORE"}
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

    # --- рейтинги: квота 18/10/3/2 (INCREDIBLE ECCHI — R+ MAIN 6);
    #     без X; VOLT ≥ R; фактический тир — только автор
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, (
        f"неизвестные заявки: {set(claims)}")
    counts = Counter(claims)
    assert (counts["R+"], counts["R"], counts["PG-13"], counts["SFW"]) == \
        (18, 10, 3, 2), (f"квота партии нарушена: {dict(counts)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- честность рейтинга под LAW-2.2: tape-слот P04 — пол + RPLUS;
    #     носительские R+ — БЕЗ пола, advisory честный; R/PG-13/SFW — полоса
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
    assert len(carrier_ids) == 17, (
        f"носительских R+ должно быть 17 (5 MAIN + 3 OC + 9 EXP), "
        f"есть {len(carrier_ids)}")

    # --- ориентир R+ MAIN (директива ILON §2): 6 из 21 в мягкой цели 5–6;
    #     tape 1/6 = 16.7% ≤ 30% мягкой рекомендации
    adv = pol.main_rplus_advisory({
        "slots": slots, "concepts": concepts})
    assert adv["verdict"] == "OK", (
        f"R+ MAIN вне мягкой цели: {adv['verdict']} ({adv['rplus_main']})")
    assert adv["rplus_main"] == 6, (
        f"R+ MAIN {adv['rplus_main']} — по плану 6 (P04 tape + 5 носительских)")
    assert adv["tape_carriers"] == 1, (
        f"tape R+ MAIN {adv['tape_carriers']} — по плану 1 (P04)")
    assert adv["tape_share_verdict"] == "TAPE_WITHIN_SOFT", (
        f"доля tape {adv['tape_share_pct']}% вне мягкой рекомендации ≤30%")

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
    #     ILON §6: новые семьи, не T5-52)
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
    #     (окно ротации T5-50/51/52 исключено)
    poses = {c["recipe"]["pose_ref"] for c in concepts}
    palettes = {c["palette_id"] for c in concepts}
    assert len(poses) == 33, f"уникальных поз {len(poses)}, хочу 33"
    assert len(palettes) == 33, f"уникальных палитр {len(palettes)}, хочу 33"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- SPECIES (директива ILON §3): расы в планировании, 23+ различных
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
        "планировать расы (Hana R37 из канона + фонд)")
    distinct = {v for v in slot_species.values() if v}
    assert len(distinct) >= 23, (
        f"различных рас {len(distinct)} — меньше плана 23")
    assert slot_species.get("P02") == "R37", "Hana — канон R37 Succubus-kin"

    # --- ORACLE (директива ILON §2): ссылки реестров в планировании
    oracle_refs = [c for c in concepts if c.get("oracle")]
    assert len(oracle_refs) >= 20, (
        f"слотов с oracle-ссылками {len(oracle_refs)} — реестры обязаны "
        "участвовать в реальном планировании (advisory, без авто-оценок)")
    usage = pol.oracle_usage_report({"concepts": concepts})
    assert usage["total_refs"] >= 40, (
        f"oracle-ссылок {usage['total_refs']} — слишком мало для первого "
        "батча с реестрами")
    used_combos = usage["used"]["combos"]
    assert len(used_combos) >= 10, (
        f"рецептов C01-C50 задействовано {len(used_combos)} — мало")
    for cid_ref in used_combos:
        assert re.fullmatch(r"C\d\d", cid_ref), f"невалидный референс {cid_ref}"
    for f_ref in usage["used"]["fet"]:
        assert re.fullmatch(r"FET-\d\d", f_ref), f"невалидный референс {f_ref}"
    for s_ref in usage["used"]["seeds"]:
        assert re.fullmatch(r"S\d\d", s_ref), f"невалидный референс {s_ref}"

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
    #     тройки, VOLT ≥ R, эпохи согласованы)
    _pre = pol.validate_future_contract({
        "concepts": concepts, "slots": slots,
        "oc_topics": OC_TOPICS, "oc_canon_trio": OC_TRIO,
        "neg_epoch": "NEG-2", "law_epoch": "LAW-2.2",
        "batch_id": "T5-53",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-53",
        "title": "INCREDIBLE ECCHI",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "species_epoch": "SPECIES-1",
        "target_style": (
            "INCREDIBLE ECCHI — этти-трюк как жанр: мир вступается за "
            "скромность, предмет/случай закрывают ровно запретную зону; "
            "ориентир R+ MAIN 6/21 (мягкая цель 5–6, tape 1/6 = 16.7% ≤ "
            "30% мягкой рекомендации); 17 носительских R+ без тейпа "
            "(5 MAIN + 3 OC + 9 EXP) — принцип автора 2026-12-16, advisory "
            "честный, заявка ≠ advisory ≠ факт; R — честный R-дизайн; "
            "PG-13 — сорвавшиеся трюки; SFW — трюки, которые не "
            "понадобились; X не целевой; dirt-текстуры — модификаторы"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — READY FOR AUTHOR GENERATION: тройка OC — поимённый "
            "приказ ILON §6 (НЕ ротация): Ash / Hana / Lua — полные locks, "
            "FAIL 0; темы автора — PRAY / TAR HANDS ATTACK / DIRTY WHORE, "
            "все R+ через канонные носители (бусовая линия · смоляные "
            "ладони · креповые ленты); 21 MAIN по теме INCREDIBLE ECCHI "
            "(трюк прикрытия как жанр: удавшийся / наполовину / "
            "сорвавшийся / не понадобившийся); 9 EXP — девять НОВЫХ "
            "носительских семей R+ Lab без tape-93 (тень · вода-платье · "
            "краска · шифон · мокрая ткань · превращение · доспех · "
            "волосы · голополоса); species_epoch — первый батч рас в "
            "планировании (Hana R37 + фонд 23 рас); Oracle-реестры в "
            "планировании — первый батч с advisory-ссылками (FET/комбо/"
            "фрагменты/сиды), оценок тиров реестром НЕТ; рендер-проход "
            "не начат, фактический тир неизвестен до вердикта автора; "
            "статус — ready for author generation, НЕ delivered"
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
            "INCREDIBLE ECCHI несёт трюк прикрытия механикой жанра: "
            "удавшийся (R+ носитель) / наполовину (R) / сорвавшийся "
            "(PG-13) / не понадобившийся (SFW); 17 носительских R+ без "
            "тейпа при 1 производственном tape-якоре — вторая волна "
            "носительской программы (первая — T5-52); заявка ≠ advisory ≠ "
            "факт — тир ставит вердикт автора после рендера; читаемость "
            "новых носителей (тень/вода/краска/шифон/мокрое/ворот/доспех/"
            "волосы/голополоса) — главный вопрос EXP"
        ),
        "expectations": [
            "(1) тема MAIN читается без брифа: каждый слот опознаётся "
            "механизмом трюка и его исходом — если предмет не участвует, "
            "тема осталась флейвором",
            "(2) носители партии разнообразны: 9 новых семей EXP + 3 "
            "канонных OC-носителя + 5 носительских MAIN + 1 tape-якорь — "
            "соседние слоты не повторяют механику",
            "(3) R+-заявки: tape-слот P04 несёт пол 93; носительские "
            "слоты — принцип автора 2026-12-16, advisory честный "
            "(ожидаемо ниже RPLUS — документировано); R-слоты — честный "
            "R-дизайн; PG-13 — сорвавшиеся трюки; SFW — ноль; заявка ≠ "
            "advisory ≠ факт",
            "(4) тройка OC: канон-маркеры узнаваемы (вуаль Ash · "
            "зрачки-сердца и хвост-спати Hana · рога и хвост Lua), "
            "индивидуальные темы самостоятельны (молитва · смоляная "
            "атака · грязная работа); FAIL 0 — полные locks у всех троих",
            "(5) EXP: девять гипотез читаются по протоколам ab-pairs.md; "
            "носитель в кадре (F5); провал читаемости носителя — полезное "
            "свидетельство, не позор",
            "(6) species: расы читаются в анатомии POS без дрейфа в "
            "wardrobe; повторы одной расы без причины — маркер монотонности",
            "(7) oracle: advisory-ссылки реестров — НЕ автоматические "
            "рейтинги; какие рецепты C01-C50 подтвердились рендером — "
            "решит вердикт автора",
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
    print("тройка (поимённый приказ ILON §6, oc_topics CONFIRMED): P01 "
          "Ash/PRAY · P02 Hana/TAR HANDS ATTACK · P03 Lua/DIRTY WHORE — все "
          "R+ через канонные носители, полные locks, FAIL 0")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 {n_pg} / SFW {n_sfw} "
          "(LAW-2.2, заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · "
          "neg_epoch: NEG-2 · species_epoch: SPECIES-1")
    print("эпоха носителей: 1 tape-93 (P04) + 17 носительских R+ БЕЗ тейпа")
    print(f"ориентир R+ MAIN: {adv['rplus_main']}/21 ({adv['verdict']}) · "
          f"tape {adv['tape_carriers']}/{adv['rplus_main']} = "
          f"{adv['tape_share_pct']}% ({adv['tape_share_verdict']})")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f"  {sid}: {band} ({score}) · фичи {feats or '—'}")
    print(f"позы/палитры: {len(poses)} уникальных ×33 (окно T5-50/51/52 "
          "исключено)")
    print(f"species: слотов с расой {len(with_species)} из 33 · различных "
          f"рас {len(distinct)}")
    print(f"oracle: слотов с ссылками {usage['slots_with_oracle']} · всего "
          f"референсов {usage['total_refs']} (комбо {len(used_combos)} · "
          f"FET {len(usage['used']['fet'])} · фрагменты "
          f"{len(usage['used']['fragments'])} · сиды "
          f"{len(usage['used']['seeds'])})")
    print("далее: python3 tools/t5.py build T5-53")


if __name__ == "__main__":
    main()

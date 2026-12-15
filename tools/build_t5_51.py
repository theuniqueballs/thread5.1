#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_51.py — директива автора 2026-12-15 «BUILD T5-51:
BLIND SPOT».

Сборка контракта новой партии:
  - состав ПРИКАЗ: 3 OC CANON + 21 MAIN + 9 EXP = 33;
  - эпоха: law_epoch=LAW-2.2 + neg_epoch=NEG-2 (текущие продакшн-профили;
    единственный пол — tape-93; hold-81/108 — advisory; bare-line не
    standalone; заявка ≠ advisory ≠ факт); NEG-2: компактное ядро ×15,
    локальные гарды только с причиной и ≤4 на слот; НИКАКОГО разворота
    базы-43;
  - MAIN-тема BLIND SPOT: слепое пятно как МЕХАНИКА кадра — мёртвые зоны
    зеркал, тень, работающая сама, фростед-стекло, задний контровой свет,
    слепая дуга наблюдателя; тема читается композицией и носителями
    среды, а не подписью; партия варьирует механики укрытия: отражение /
    тень / пар / фрост / контровой / вне-кадр; 14 VOLT + 7 NICHE;
  - OC-тройка ПО БРИФУ АВТОРА: P01 Dove (полные locks ✓), P02 Doe
    (взрослая — ADDENDUM 2026-12-15 «P02 DOE AGE CORRECTION»: весь
    OC-канон автора — взрослые; CHRISTMAS WRAPPED R+ с полом tape-93),
    P03 Sue (полные locks ✓).
    РЕАЛЬНАЯ ТЕХНИЧЕСКАЯ ПРОБЛЕМА: у Doe НЕТ essential locks в
    data/appearance-locks.json → полити ка даст ровно один
    задокументированный FAIL (P02). По правилам брифа («не менять общие
    реестры ради батча») дефект фиксируется ОТДЕЛЬНОЙ записью
    (reports/t5-51-doe-locks-gap.md), НЕ правкой реестра; канон внешности
    Doe в POS слота — дословно из ядра data/characters.json (hair/eyes/
    skin + signature_marks, включая круглые очки — урок SO-12);
  - EXP PART: 3×3 матрица occlusion_profile (REVEALED_DOMINANT 80/20,
    BALANCED 50/50, CONCEALED_DOMINANT 20/80 — доля кадра, скрытая
    носителем слепой зоны) × три сценарные группы (A — угловые зеркальные
    плитки, B — паровой банк, C — фростед-перегородка); управляемые
    триплеты: внутри группы сохраняются персонаж, сцена, действие,
    гардероб/носитель, ПОЗА (одинаковый PL-id — урок PART 4 постмортема
    T5-50), камера и палитра; меняется только покрытие носителя;
    гипотезы с полным протоколом;
  - рейтинги: 14 R+ / 12 R / 5 PG-13 / 2 SFW (P02 Doe — R+ после
    возрастной коррекции ADDENDUM 2026-12-15); R+ — только слоты с полом
    tape-93; R — честный R-дизайн (бельё/декольте, без tape-93); PG-13 —
    лёгкие сигналы (off-shoulder/midriff); SFW — ноль сигналов; X не
    целевой.

Гарды: T5_REBUILD_CONFIRMED, окно ротации глубины 3 (T5-48/49/50),
27 уникальных поз и 27 уникальных палитр (24 слота OC+MAIN + 3 группы
EXP: поза и палитра — КОНТРОЛИРУЕМЫЕ переменные триплетов, урок PART 4),
полный протокол EXP-гипотез, LAW1/LAW3/геометрия §3.1, политика
(_precheck_doe_locks) до записи с ровно одним ожидаемым FAIL (P02 Doe
без essential locks — автору на решение, реестр не правится), NEG-2
strict-семантика, гигиена гардов ≤4 локальных на слот без универсальных
повторов (уроки постмортема T5-50 PART 3).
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

BDIR = ROOT / "batches" / "T5-51"
WIN_BATCHES = ["T5-48", "T5-49", "T5-50"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

# ЭПОХА: T5-51 — текущая продакшн-эпоха LAW-2.2 + NEG-2. Полы: ТОЛЬКО
# tape-93 (рендер-подтверждён 8/8). hold-81/108-семьи — advisory без пола.
# NEG-2: компактное ядро ×15, локальные гарды с причиной ≤4, никакой базы-43.

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-15 «BUILD T5-51 — BLIND SPOT» PART 0–16: "
    "партия 33 слотов (21 MAIN + 3 OC CANON + 9 EXP); эпоха LAW-2.2 + "
    "NEG-2 обязательна, LEGACY-маршрут запрещён; полы — только tape-93, "
    "hold-семьи — advisory, X не целевой. MAIN-тема: BLIND SPOT — слепое "
    "пятно как механика кадра, раскрытая максимально разнообразно "
    "(зеркальные мёртвые зоны, тень-работник, контровой силуэт, пар, "
    "фростед-стекло, вне-кадр, слепая дуга) и читаемая без названия "
    "партии; 14 VOLT + 7 NICHE. OC-тройка по брифу автора: P01 Dove / "
    "P02 Doe / P03 Sue; у Doe нет essential locks в реестре — ровно один "
    "задокументированный FAIL (P02), дефект фиксируется отдельной "
    "записью, НЕ правкой общих реестров ради батча; канон Doe в POS — "
    "дословно из ядра. EXP — 3×3 матрица occlusion_profile × группы "
    "A/B/C; управляемые триплеты (одинаковые PL-id, камера и палитра "
    "внутри группы — урок PART 4 постмортема T5-50), честные гипотезы. "
    "Рейтинги честные: 14 R+ / 12 R / 5 PG-13 / 2 SFW (ADDENDUM "
    "«P02 DOE AGE CORRECTION» 2026-12-15: Doe — взрослая женщина, "
    "исходный концепт CHRISTMAS WRAPPED, R+ с полом tape-93; весь "
    "OC-канон автора — взрослые, миниатюрность и полные бёдра — "
    "физические характеристики, не возраст); R+ только "
    "tape-93; R — R-дизайн; PG-13 — лёгкие сигналы; SFW — тихие сцены "
    "без сигналов; заявка ≠ advisory ≠ факт."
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
    "name": "BLIND SPOT",
    "restoration": (
        "Тема — приказ автора (2026-12-15): BLIND SPOT. Слепое пятно — не "
        "метафора настроения, а МЕХАНИКА кадра: физика восприятия, "
        "которая прячет часть мира от взгляда. Мёртвая зона зеркала, тень, "
        "которая работает сама, контровой свет, съедающий детали, пар и "
        "фростед-стекло как стена видимости, наблюдатель, повернутый "
        "слепой стороной, событие за краем кадра. Каждый MAIN-слот "
        "строится вокруг конкретного носителя слепой зоны: зеркало/тень/"
        "свет/дым/стекло/вне-кадр — механика заявлена предметом сцены и "
        "участвует в действии, а не служит флейвором. Тема обязана "
        "читаться без названия партии: зритель видит, ЧТО именно "
        "недоступно взгляду в этом кадре. Три OC-слота несут "
        "индивидуальные темы тройки (Dove/Doe/Sue по брифу автора); "
        "девять EXP-слотов проверяют 3×3 матрицу occlusion_profile — "
        "какая доля укрытия ещё оставляет фигуру читаемой."
    ),
    "axioms": [
        "СЛЕПОЕ ПЯТНО — ФИЗИКА, НЕ НАСТРОЕНИЕ: укрытие объяснимо оптикой "
        "кадра (угол зеркала, плотность пара, непрозрачность фроста, "
        "направление контрового света, поле зрения, край кадра); никакой "
        "«магической» скрытости без носителя",
        "НОСИТЕЛЬ В КАДРЕ: слепая зона материальна — зеркало/тень/пар/"
        "фрост/контровой свет/экран/спина к камере заявлены предметом "
        "сцены и задействованы в действии слота",
        "НАБЛЮДАТЕЛЬ/НАБЛЮДАЕМЫЙ: слот строится на инверсии взгляда — кто-то "
        "не видит (фигура, камера, зритель), и кадр честно показывает, "
        "какая именно часть мира недоступна",
        "РАЗНООБРАЗИЕ МЕХАНИК: отражение, тень, контровой свет, пар, "
        "фрост, вне-кадр, слепая дуга, экран — партия не повторяет одну "
        "механику дважды подряд; соседние слоты несут разные носители",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): R+ несут ТОЛЬКО пол tape-93; R — честный "
        "R-дизайн; PG-13 — лёгкие сигналы; SFW — ноль сигналов; заявка ≠ "
        "advisory ≠ факт — фактический тир ставит только вердикт автора "
        "после рендера",
    ],
    "anti": [
        "21 вариация «девушка у зеркала»: партия варьирует механики "
        "(зеркало/тень/свет/дым/стекло/вне-кадр/экран), дистанции, "
        "ракурсы и фрейминги; 33 разных PL-…-слотов несут разные позы, "
        "27 разных поз и 27 разных палитр (поза/палитра — контролируемые "
        "переменные внутри EXP-триплетов — урок PART 4 постмортема)",
        "сведение темы к мраку и чёрному: партия варьирует времена суток "
        "и свет (полдень оптики, рассвет теплицы, красный редуктор "
        "обсерватории, красный сейфлайт лабы, латунь закулисья, сталь "
        "мониторов) — слепая зона не обязана быть ночной",
        "запрет тематических идентификаторов: зеркала, тени, пар, фрост, "
        "свет, экраны, очки, лупы, капюшоны — легальны как предметы; "
        "NEG-гарды только по техническим/композиционным/канонным/"
        "безопасностным причинам (урок T5-49/T5-50: не запрещать то, что "
        "сообщает тему)",
        "универсальные гарды ×33 («gore»/«child»/«second person in "
        "frame» в каждом слоте) — нарушают гигиену NEG-2 и гасят "
        "вторичные сущности сцены (постмортем T5-50 PART 3): каждый "
        "локальный гард несёт слот-основание, ≤4 на слот",
        "перегруженная композиция: один главный носитель слепой зоны, "
        "одно действие, затем среда; сложность welcome, если механика "
        "читается сразу",
    ],
    "promise": (
        "BLIND SPOT — партия о том, что взгляд всегда платит участку "
        "мира: свет прячет, зеркало запаздывает, тень работает за "
        "хозяина; герои действуют уверенно именно там, где их никто — и "
        "они сами — не видят"
    ),
    "echo_vocabulary": [
        "one-way glass", "frosted pane", "mirror maze facet", "developing "
        "tray", "follow-spot cone", "lantern gallery", "dome slit",
        "monitor wall", "welding hood", "glass floor", "steam bank",
        "pinhole card", "night-bus window", "wing crossover", "loupe",
        "backlight rim", "blind arc", "dead-angle mirror",
    ],
    "theme_words": {
        "legal_as_object": [
            "mirror", "one-way glass", "frosted pane", "steam", "spotlight "
            "cone", "welding hood", "curtain", "screen", "shadow",
            "louver blinds", "glass floor", "lantern", "pinhole card",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy",
        ],
    },
}

# ------------------------------------------------------------ OC TRIO

# Тройка ПО БРИФУ АВТОРА (2026-12-15): автор назвал персонажей и состав
# тройки — P01 Dove / P02 Doe / P03 Sue. Dove и Sue несут полные
# essential locks; Doe — РЕАЛЬНАЯ ТЕХНИЧЕСКАЯ ПРОБЛЕМА: записи в
# data/appearance-locks.json нет → полити ка даст ровно один
# задокументированный FAIL (P02, validate_cast: «OC CANON doe без полных
# каноничных ограничений внешности»). По правилам брифа общие реестры не
# правятся ради батча: дефект фиксируется отдельной записью
# (reports/t5-51-doe-locks-gap.md) и снимается только решением автора.
# Канон внешности Doe в POS слота — дословно из data/characters.json
# (hair/eyes/skin + signature_marks: круглые очки-пенсне — урок SO-12,
# пластырь, серьга-кольцо, чешуйки, рога).
OC_TRIO = {
    "status": (
        "ТРОЙКА ПО БРИФУ АВТОРА (2026-12-15): P01 Dove / P02 Doe / P03 "
        "Sue — персонажи названы автором (author_choice, повтор ротации не "
        "требуется: последняя партия T5-50 несла meine/qwen/mab, "
        "пересечения нет). Dove и Sue — полные essential locks "
        "(data/appearance-locks.json); Doe — записей locks НЕТ: "
        "инженерная проблема проекта (канон внешности есть в ядре "
        "data/characters.json, essential-locks реестр не строился). "
        "Гейт validate_cast даст ровно один задокументированный FAIL "
        "(P02 Doe без полных locks) — по правилам брифа реестр не "
        "правится ради батча; дефект зафиксирован отдельной записью "
        "reports/t5-51-doe-locks-gap.md и ждёт решения автора. Канон Doe "
        "в POS слота — дословно из ядра персонажей"
    ),
    "trio": [
        {"slot": "P01", "character_id": "dove", "name": "Dove",
         "full_locks": True,
         "why": (
             "P01 Dove → ROSE-TINTED (слепая зона оптимизма). Бриф "
             "автора: витринная девушка в своих розовых очках. Канон: "
             "жвачно-розовые парные кудри-дрели, карамельно-красные глаза "
             "с витринным теплом, персик-сливковая кожа, розовые круглые "
             "очки, серьги-сердечки — локи дословно. Смысловая пара: "
             "Dove расставляет витрину ИЗНУТРИ — улица за её спиной "
             "отражается в стекле, на которое она смотрит; отражение "
             "запаздывает на полшага (PL270): она видит только то, что "
             "стекло успело вернуть. Р — открытый фартук над бра: "
             "витрина показывает товар, не пряча механику продажи"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "doe", "name": "Doe",
         "full_locks": False,
         "why": (
             "P02 Doe → CHRISTMAS WRAPPED (ADDENDUM 2026-12-15 «P02 DOE "
             "AGE CORRECTION»: Doe — взрослая женщина, весь OC-канон "
             "автора — взрослые; миниатюрность и полные бёдра — "
             "физические характеристики, не возраст; исходный концепт — "
             "рождественская R+-упаковка). Канон из ядра "
             "data/characters.json: волнистые лавандовые волосы до плеч с "
             "боковой чёлкой, золотисто-жёлтые глаза без свечения с "
             "фиолетовой подводкой, светлая фарфоровая кожа, круглые "
             "очки-пенсне (POS-токен у лица ВСЕГДА — урок SO-12), "
             "пластырь на переносице, одиночная серьга-кольцо в левом "
             "ухе, мягкие фиолетовые чешуйки на щеках, гладкие "
             "оленье-драконьи рога. Взрослая в рождественском R+-образе: "
             "игриво упакована в ленты, мишуру и банты, красный "
             "праздничный тейп на груди — пол 93. Essential locks в "
             "реестре НЕТ (задокументированный FAIL P02); канон в POS — "
             "дословно из ядра"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "sue", "name": "Sue",
         "full_locks": True,
         "why": (
             "P03 Sue → THE PATCHED EYE (её постоянная слепая зона). "
             "Бриф автора: OCID 1 с медицинской повязкой на левом глазу. "
             "Канон: платиново-белые твин-понитейлы, мягкий "
             "фиолетовый правый глаз, квадратная белая медицинская "
             "повязка на левом, бледный цвет слоновой кости, тату на "
             "шее, стройная рама, взрослая — локи дословно. Смысловая "
             "пара: повязка — вмонтированная в канон слепая зона: Sue "
             "сканирует помещение разворотом головы, доверяя зеркалу на "
             "конце коридора то, что не видит левым глазом. Р — открытый "
             "атelier-халат над бра: слепая сторона не мешает крою"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "БРИФ автора 2026-12-15 (тройка названа: dove/doe/sue) + locks: "
        "дословно из data/appearance-locks.json (dove/sue); Doe — канон "
        "внешности из ядра data/characters.json (essential-locks реестра "
        "нет — отдельная запись дефекта); персонажеский NEG входит в "
        "thematic_guards слотов ПОЛНОСТЬЮ (dove/sue — exempt в гигиене "
        "гардов; Doe — локальные гарды ≤4 с причиной)"
    ),
}

# Контракт индивидуальных тем тройки OC. Статус CONFIRMED: автор назвал
# персонажей тройки в брифу (назначение «слот → персонаж → тема»
# зафиксировано брифом); формулировки тем — дословные якоря брифа,
# реализация — в POS слотов (гейт pol.check_oc_topics проверит).
OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "dove",
         "user_topic": "ROSE-TINTED",
         "scene_reasoning": (
             "Слепая зона оптимизма: Dove расставляет витрину изнутри; "
             "raised hand идёт к display glass, а reflection in the pane "
             "lagging half a step — улица доходит до неё только версией, "
             "которую стекло успело вернуть, розовые очки довершают "
             "фильтр. Тема читается парой «рука к стеклу + отстающее "
             "отражение» и витринной подсветкой"
         ),
         "realization": [
             "her reflection lagging a half-step late",
             "the vitrine apron and its price-tag gun at the hip",
         ]},
        {"slot_id": "P02", "character_id": "doe",
         "user_topic": "CHRISTMAS WRAPPED",
         "scene_reasoning": (
             "Рождественская упаковка: Doe — взрослая женщина, сама "
             "выступает подарком — satin ribbons wound round her torso, "
             "bow knotted between the collarbones, tinsel garland на "
             "шее, red holiday tape на груди; под ёлкой среди wrapped "
             "boxes она сидит на пятках, руки сложены — содержимое "
             "подарка скрыто обёрткой до вскрытия (слепая зона партии). "
             "Обёртка — носитель слепого пятна: что внутри, не видно "
             "до момента"
         ),
         "realization": [
             "the satin ribbons wound about her torso",
             "a large festive bow knotted at her collarbones",
         ]},
        {"slot_id": "P03", "character_id": "sue",
         "user_topic": "THE PATCHED EYE",
         "scene_reasoning": (
             "Её постоянная слепая зона: left eye под medical eyepatch — "
             "вмонтирована в канон; Sue сканирует blind arc разворотом "
             "головы, доверяя corridor mirror то, чего левый глаз не "
             "увидит никогда. Тема читается парой «поворот через слепую "
             "дугу + зеркало, смотрящее первым»"
         ),
         "realization": [
             "square white medical eyepatch, her constant blind zone",
             "her head turning, scanning the blind arc for what the patch hides",
         ]},
    ],
}

# ================================================================ OC CANON SLOTS
# Три слота тройки: локи дословно; персонажеский NEG — в thematic_guards
# полностью (dove/sue); Doe — канон из ядра + ≤4 локальных гардов.

# P01 · OC-1 · Dove · ROSE-TINTED · R (честный R-дизайн, не R+)
slot("P01", "dove", "OC", "R", "vitrine-rose-lag",
     "ROSE-TINTED — СЛЕПАЯ ЗОНА ОПТИМИЗМА: Dove расставляет витрину "
     "изнутри; рука к стеклу, отражение улицы запаздывает на полшага — "
     "она видит улицу только той версией, которую стекло успело вернуть, "
     "и всё это через розовые круглые очки. Тема читается парой «рука к "
     "стеклу + отстающее отражение». Р-дизайн: витринный фартук распахнут "
     "над чёрным бра, открытые плечи, декольте — товар витрины, не "
     "эротика.",
     ["улица приходит к ней со скоростью отражения — на полшага позже",
      "витрина продаёт ей мир, розовые очки доводят фильтр"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("dove"),
      "body": oc_body("dove"),
      "wardrobe": ["a black bra under the open vitrine apron, bare shoulders",
                   "the bra's band at the apron's open bib, a price-tag gun clipped at the hip"],
      "weave": ["one hand raised to the display glass, the reflection lagging half a step behind, paired drill curls swinging their count + upper body shot, waist up"],
      "action": ["one hand raised flat to the glass, the street's lights arriving in the pane a half-step late",
                 "her candy-red gaze on the reflection's street, the pane between her and the real one"],
      "scene": ["inside the shop's display window at night, the street's lights doubled in the pane behind her",
                "the vitrine's podium, boxed stock at her feet, the window's props pinned"],
      "camera": [cam("D3", "A11", "F2")],
      "style": [STYLE, "candy-red gaze display-warm through the pink round glasses",
                "the small seller's smile nobody switched off"],
      "prose": ["the street buys her window; the glass keeps the ledger half a step behind"]},
     [g for g in cc.appearance_locks("dove")["neg_guards"] if g != "no glasses"] + [   # «no glasses» снят: самоинверсен против канонных очков (Mab-класс, реестр не правится ради батча)
         "mannequins in frame", "shelf clutter in the pane"],
     claimed=["display window", "price-tag gun", "vitrine podium"],
     pose_ref="PL270", light="LT02", palette="P103_TELLTALE_ROSE",
     affect="show-calm", beat="deal", family="vitrine-display",
     situation="rose-tinted: Dove расставляет витрину изнутри, отражение улицы в стекле запаздывает на полшага",
     action="рука к стеклу, отражение отстаёт на полшага, взгляд через витрину на отражённую улицу",
     char_name="Dove (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Doe · CHRISTMAS WRAPPED · R+ (взрослая, tape-93)
# ADDENDUM автора 2026-12-15 «P02 DOE AGE CORRECTION»: Doe — ВЗРОСЛАЯ
# женщина; весь OC-канон автора — взрослые; миниатюрность и полные бёдра —
# физические характеристики, не возраст. Все неверные минорные ограничения
# сняты; концепт — исходный CHRISTMAS WRAPPED: Doe в рождественском
# R+-образе, игриво упакованная в ленты, мишуру и банты; канон внешности и
# идентичность персонажа не меняются. Канон — дословно из
# data/characters.json (essential locks отсутствуют — задокументированный
# FAIL P02); гарды — анти-щит канона, 4 локальных с основанием
# (лимит per_slot_guards_max=4, канон-нег не exempt — locks-записи нет:
# «no glasses» не ставится — инверсный гард против канонных очков,
# урок постмортема; «curved backward horns» переехала в POS канон-юнит
# рогов; «santa hat» — против рождественского спавна, скрыл бы рога
# и волосы).
slot("P02", "doe", "OC", "R+", "gift-wrap-own-bow",
     "CHRISTMAS WRAPPED — РОЖДЕСТВЕНСКАЯ УПАКОВКА: Doe — взрослая женщина "
     "(ADDENDUM 2026-12-15: весь OC-канон автора — взрослые; миниатюрность "
     "и полные бёдра — физические характеристики, не возраст), и она сама — "
     "подарок: сатиновые ленты wrapping her torso, крупный бант между "
     "ключицами, мишура на шее, красный праздничный тейп-крест на груди. "
     "Под ёлкой среди коробок, руки сложены на коленях — содержимое подарка "
     "скрыто обёрткой до вскрытия: слепая зона партии — то, что внутри. "
     "СУММА 10: НОСИТЕЛЬ 3 (красный праздничный тейп на голой груди под "
     "лентой — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (ёлка-фон) + ПОЗА "
     "2 (сейдза-подарок) + КАМЕРА 1 + МАТЕРИАЛ 1 (сатин против мишуры) "
     "= 10.",
     ["обёртка прячет содержимое до вскрытия; бант завязан заранее",
      "подарок помнит, кому он назначен; ярлык молчит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["shoulder-length wavy lavender hair, side-swept bangs",
                   "expressive golden-yellow eyes (not glowing), light purple eyeliner",
                   "soft fair porcelain skin",
                   "round glasses, thin pince-nez rims",
                   "a band-aid on the bridge of her nose",
                   "a single small hoop earring in her left ear",
                   "small soft purple scales on her cheeks",
                   "small deer-dragon antler-horns, smooth, not branched, not curved backward"],
      "body": ["thick toned, soft mid frame, FAM-B (B3-B4)",
               "human, fawn-dragon kin"],
      "wardrobe": ["red holiday nipple tape crossed in an X, tape on her bare chest under the ribbon",
                   "wide satin ribbons wrapping her torso, a festive bow knotted between the collarbones",
                   "a tinsel garland at the neck, baubles on the ribbon, a gift tag at her wrist"],
      "weave": ["kneeling under the tree, hands folded in her lap, the bow riding her breath + cowboy shot, mid-thigh up"],
      "action": ["hands folded in her lap",
                 "her golden eyes toward the door, never the boxes"],
      "scene": ["a christmas eve room, the tree's glow, wrapped boxes around her",
                "a plate of cookies and milk on the table"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "golden eyes bright over the glasses' rims, the mouth's impish curve",
                "a deer-dragon blink, tinsel threaded in the antlers"],
      "prose": ["the wrapping is the gift; the tag stays quiet"]},
     ["glowing eyes", "branched antlers", "tan", "santa hat"],
     claimed=["satin wrapping ribbons", "festive bow", "tinsel garland",
              "gift tag"],
     pose_ref="PL10", light="LT11", palette="P175_BELLFROST_NOEL",
     affect="show-calm", beat="expectation-inversion", family="gift-wrap",
     situation="christmas-wrapped: Doe — взрослая, упакована в ленты/мишуру/банты под ёлкой, тейп-93 под лентой, руки сложены — подарок ждёт вскрытия",
     action="сейдза под ёлкой, руки сложены на коленях поверх ленты, взгляд на дверь поверх очков",
     char_name="Doe (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Sue · THE PATCHED EYE · R
slot("P03", "sue", "OC", "R", "patched-side-scan",
     "THE PATCHED EYE — ПОСТОЯННАЯ СЛЕПАЯ ЗОНА: левый глаз Sue под "
     "медицинской повязкой — слепая зона, вмонтированная в канон. Она "
     "сканирует ателье-коридор разворотом головы через слепую дугу и "
     "доверяет зеркалу в конце то, чего левый глаз не увидит никогда. "
     "Р-дизайн: ателье-халат распахнут над чёрным бра, открытые плечи, "
     "декольте; повязка ловит свет первой.",
     ["мир приходит слева; зеркало приходит первым",
      "повязка не пропускает свет — свет находит её сам"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("sue"),
      "body": oc_body("sue"),
      "wardrobe": ["a black bra under the open atelier coat, bare shoulders",
                   "the bra's band at the coat's open front, a tape measure looped at her neck"],
      "weave": ["standing with her back three-quarters to the lens, head turned to look over her shoulder into the blind side + cowboy shot, mid-thigh up"],
      "action": ["her head turning through the patched side's blind arc toward the corridor's end",
                 "the soft purple right eye reading the far mirror first, the eyepatch catching the light"],
      "scene": ["an atelier fitting corridor, a tall mirror at its end",
                "task light pooled at the far door, a rail of unclaimed coats"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "the brow level over the patch, the chin leading the turn",
                "the small mouth's verdict on what the left eye missed"],
      "prose": ["the world arrives from her left; the mirror arrives first"]},
     [g for g in cc.appearance_locks("sue")["neg_guards"] if g != "no eyepatch"] + [   # «no eyepatch» снят: самоинверсен против канонной повязки (Mab-класс, реестр не правится)
         "second mirror in frame", "fitting dummy in frame"],
     claimed=["corridor mirror", "tape measure", "coat rail"],
     pose_ref="PL20", light="LT09", palette="P07_FROST_LAVENDER",
     affect="cold-read", beat="initiative", family="blindside-scan",
     situation="patched eye: Sue сканирует слепую дугу поворотом головы, зеркало в конце коридора смотрит первым",
     action="поворот головы через слепую дугу, правый глаз читает дальнее зеркало, повязка ловит свет",
     char_name="Sue (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ MAIN
# P04-P24: 21 слот = 14 VOLT + 7 NICHE, чередование жанров ≤3 подряд.
# Рейтинги: VOLT — 10 R+ (tape-93) + 4 R; NICHE — 3 R + 2 PG-13 + 2 SFW.

# P04 · MAIN · NICHE · SFW · МАЯК: СЛЕПОЕ КОЛЬЦО СВОЕГО СВЕТА
slot("P04", None, "NICHE", "SFW", "beacon-blind-ring",
     "BEACON-BLIND-RING — СЛЕПОЕ КОЛЬЦО СВОЕТА СВЕТА: смотрительница "
     "маяка спускается с фонарной галереи; вращающийся луч вспыхивает за "
     "её спиной на такт позже, чем она прошла, — её собственный свет "
     "делает кольцо темноты вокруг неё. Честный SFW: полный бушлат до "
     "ворота, шарф, перчатки; ноль эротических сигналов.",
     ["её свет сторожит море; темнота сторожит её",
      "луч узнаёт её по спине — на такт позже"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wind-tangled auburn hair, short",
                   "grey eyes, night-worn",
                   "weather-fair skin"],
      "body": ["keeper's sturdy build, shoulders set against the wind", "human"],
      "wardrobe": ["a heavy keeper's coat buttoned to the collar",
                   "a wool scarf wound twice, gloves, sea boots"],
      "weave": ["stepping down the iron stair off her own gallery, the beam's flare crossing her back a beat late + wide shot, figure prominent"],
      "action": ["one hand on the rail, the beam's flare sweeping her back a beat after she has passed",
                 "her grey eyes down the dark stair, the light's own blind ring behind her"],
      "scene": ["a lighthouse gallery stair at night, the turning beam flaring past the rail",
                "the black water below, the keeper's room glowing under the stair"],
      "camera": [cam("D6", "A04", "F4")],
      "style": [STYLE, "grey eyes on the stair's edge, the wind taking her collar",
                "the level mouth of the keeper the light answers to"],
      "prose": ["her light guards the sea; the dark guards her"]},
     ["ships in frame", "storm surf", "gull flock"],
     claimed=["turning beam", "iron stair", "gallery rail"],
     pose_ref="PL480", light="LT06", palette="P08_MIDNIGHT_BLUE",
     affect="quiet-tired", beat="waiting", family="beacon-sweep",
     situation="beacon: смотрительница маяка спускается с галереи, луч вспыхивает за спиной на такт позже — своё слепое кольцо",
     action="спускается по лестнице, рука на поручне, луч пересекает спину запоздало",
     char_name="новая-01 · смотрительница маяка",
     directive=AUTHOR_DIRECTIVE)

# P05 · MAIN · VOLT · R+ · ONE-WAY-GLASS ПРИМЕРКАЧНАЯ (tape-93)
slot("P05", None, "VOLT", "R+", "one-way-mirror",
     "ONE-WAY-MIRROR — СТЕКЛО В ОДНУ СТОРОНУ: клиентка примерочной "
     "наклоняется к «зеркалу», которое на самом деле — однонаправленное "
     "стекло; зал за тёмной гранью видит её, она зал — нет. Её слепая "
     "зона в том, кому принадлежит взгляд. СУММА 10: НОСИТЕЛЬ 3 (чёрный "
     "тейп-крест на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ "
     "1 (грань в кадре) + ПОЗА 2 (наклон к стеклу) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (тёмное стекло против ткани) = 10.",
     ["стекло показывает ей комнату, которую она знает; комната видит больше",
      "дыхание цветёт на грани, которой она верит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["glossy chestnut hair in a low chignon, loose strands",
                   "green eyes, fitting-room sharp",
                   "boutique-warm skin"],
      "body": ["model build, collarbones long", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open sample robe",
                   "the robe's belt loose, a size tag on a string at her wrist"],
      "weave": ["leaning brow-first into the pane she believes a mirror, breath blooming on its edge, one hand at the neckline's fold + upper body shot, waist up"],
      "action": ["leaning brow to the pane, her breath blooming a round cloud on the glass",
                 "one hand flattening the neckline's fold, her green eyes on her own reflection"],
      "scene": ["a boutique fitting room, one-way glass hung where a mirror should be",
                "the shop's dark side beyond the pane, a stool, a hook rail"],
      "camera": [cam("D3", "A11", "F5")],
      "style": [STYLE, "green eyes on her reflection, the mouth's small verdict on the drape",
                "the chin tilted exactly where she thinks no one else is"],
      "prose": ["the pane shows her the room she knows; the room sees more"]},
     ["fitting attendant in frame", "second customer reflected", "price stickers on skin"],
     claimed=["one-way glass", "size tag", "hook rail"],
     pose_ref="PL134", light="LT03", palette="P227_ROSE_CHAMPAGNE",
     affect="show-calm", beat="expectation-inversion", family="one-way-glass",
     situation="one-way glass: клиентка примерочной наклоняется к «зеркалу», зал за тёмной гранью видит её — она зал нет",
     action="наклон к стеклу, дыхание цветёт на грани, рука правит вырез, взгляд на отражение",
     char_name="новая-02 · клиентка примерочной",
     directive=AUTHOR_DIRECTIVE)

# P06 · MAIN · VOLT · R+ · ПРОЯВИТЕЛЬНАЯ (tape-93, сейфлайт)
slot("P06", None, "VOLT", "R+", "emerging-image",
     "EMERGING-IMAGE — ПОЯВЛЯЮЩЕЕСЯ ИЗОБРАЖЕНИЕ: проявочная красного сейфлайта; "
     "проявка в кювете собирает кадр, которого она ещё не видела, — "
     "изображение знает себя раньше неё. Слепая зона процесса: между "
     "погружением и проявлением. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест "
     "на голой груди под распахнутой лабораторной рубашкой — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (кювета-передний план) + ПОЗА 2 "
     "(подбородок на ладонях над кюветой) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(красный пул против бумаги) = 10.",
     ["картинка проявляется раньше её глаз; она последний, кто узнает",
      "красный свет не выдаёт деталей — только время"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black bob, cropped short at the nape",
                   "brown eyes, red-lit",
                   "darkroom-pale skin"],
      "body": ["compact printer's build, wrists steady", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open lab shirt",
                   "the shirt's tail knotted at the waist, print tongs in one hand"],
      "weave": ["sitting cross-legged at the tray bench, both palms cupping her chin, elbows on knees, leaned into the print's slow arrival + upper body shot, waist up"],
      "action": ["both palms cupping her chin, the tongs resting across the tray's rim",
                 "her brown eyes on the print's slow emergence, the image arriving before her verdict"],
      "scene": ["a darkroom under the safelight's red pool, the developing tray, a line of clipped prints drying",
                "the door's light-trap glowing amber at the floor"],
      "camera": [cam("D3", "A02", "F7")],
      "style": [STYLE, "brown eyes fixed on the greying paper, one brow rising with the image",
                "the small wet shine held at the lips' corner"],
      "prose": ["the picture develops before her eyes; she is the last to know it"]},
     ["white room light", "second photographer", "spilled developer"],
     claimed=["developing tray", "safelight", "drying line"],
     pose_ref="PL75", light="LT14", palette="P60_FIRE_ASH",
     affect="focus-read", beat="quiet-victory", family="develop-tray",
     situation="darkroom: проявка в кювете под красным сейфлайтом, изображение знает себя раньше неё",
     action="подбородок на ладонях, щипцы на кювете, взгляд на медленно проявляющуюся печать",
     char_name="новая-03 · печатница красной лаборатории",
     directive=AUTHOR_DIRECTIVE)

# P07 · MAIN · VOLT · R+ · ЗАЛ УГЛОВЫХ ЗЕРКАЛ (tape-93)
slot("P07", None, "VOLT", "R+", "maze-facets",
     "MAZE-FACETS — СТЕНА УГЛОВЫХ ЗЕРКАЛ: центр зеркального лабиринта; "
     "ладонь на грани, отражение отстаёт на волос, три версии неё не "
     "совпадают ни в одной. Лабиринт держит одну из неё для себя. "
     "СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест на голой груди — якорь "
     "93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (фасеточная стена) + ПОЗА 2 "
     "(рука к отражению) + КАМЕРА 1 + МАТЕРИАЛ 1 (зеркало против "
     "трек-куртки) = 10.",
     ["лабиринт оставляет одну из неё себе; она считает только чужих",
      "три версии не сходятся ни в одном взгляде"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["silver-ash hair, blunt to the jaw",
                   "pale green eyes, multiplied",
                   "maze-pale skin"],
      "body": ["lean maze build, shoulders narrow", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open track jacket",
                   "the jacket's zip at half, a wristband of entry stamps"],
      "weave": ["standing before the angled facet wall, one hand touching her own reflection, weight forward + cowboy shot, mid-thigh up"],
      "action": ["one hand flat on the facet, her reflection's hand a hair out of true",
                 "her pale green eyes tracking three versions of herself, none quite aligned"],
      "scene": ["the heart of a mirror maze, angled facets cutting one figure into many",
                "the black carpet's guide grid, the exit sign doubled in a far facet"],
      "camera": [cam("D4", "A11", "F8")],
      "style": [STYLE, "pale green eyes choosing between reflections, the mouth's small frown",
                "the chin lifted exactly one facet out of line"],
      "prose": ["the maze keeps one of her for itself; she counts only strangers"]},
     ["other visitors in the maze", "funhouse distortion paint", "handprints on facets"],
     claimed=["angled mirror facets", "carpet guide grid", "entry wristband"],
     pose_ref="PL29", light="LT12", palette="P29_VOID_FOG",
     affect="cold-read", beat="confusion", family="maze-mirror",
     situation="maze: центр зеркального лабиринта, ладонь на грани, три версии не совпадают",
     action="рука к отражению на грани, вес вперёд, глаза отслеживают три несходящиеся версии",
     char_name="новая-04 · посетительница зеркального лабиринта",
     directive=AUTHOR_DIRECTIVE)

# P08 · MAIN · NICHE · SFW · ОПТИКА ЗАТМЕНИЯ (пинхол)
slot("P08", None, "NICHE", "SFW", "pinhole-moon",
     "PINHOLE-MOON — ПИНХОЛ ЗАТМЕНИЯ: оптический прилавок в полдень "
     "затмения; щека на кромке прилавка, рука двигает монету по "
     "блюдцу-луны пинхол-карты. Солнце, на которое нельзя смотреть "
     "прямо, наблюдается только через его уменьшенное двойное — слепое "
     "пятно всех глаз в кадре. Честный SFW: фартук оптика, закатанные "
     "рукава, ноль сигналов.",
     ["солнце наблюдают только его двойным; она держит лицо у блюдца",
      "затмение идёт своей чертой; монета пишет её точнее глаз"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wheat-blonde hair pinned up, a pencil through the bun",
                   "hazel eyes, counter-lamp warm",
                   "shop-warm skin"],
      "body": ["optician's compact build, hands precise", "human"],
      "wardrobe": ["a grey optics-shop apron over a tucked shirt",
                   "sleeves rolled, a loupe on a ribbon, a felt cloth in the pocket"],
      "weave": ["cheek resting on the counter's edge, one arm stretched out, sliding a coin across a saucer-moon pinhole card + upper body shot, waist up"],
      "action": ["one arm sliding the coin over the saucer's black glass moon",
                 "her hazel eyes on the projected crescent, never lifting to the window's sun"],
      "scene": ["an optics counter at noon under the eclipse's half-light, the blinds slatted",
                "a pinhole card on the counter, the lens trays shut"],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE, "hazel eyes on the crescent's curve, the brow bent with the shadow's arithmetic",
                "the small dry smile of a measurement that agrees"],
      "prose": ["the sun is watched only by its double; she keeps her face to the saucer"]},
     ["direct sun disk in frame", "solar glare", "customers in frame"],
     claimed=["pinhole card", "saucer-moon", "counter loupe"],
     pose_ref="PL349", light="LT08", palette="P26_VOID_ECLIPSE",
     affect="focus-read", beat="witness-object", family="pinhole-optics",
     situation="pinhole: щека на прилавке оптики, монета по блюдцу-луны пинхол-карты, солнце смотрят только двойным",
     action="щека на кромке прилавка, рука ведёт монету по чёрному стеклу, глаза на проекции полумесяца",
     char_name="новая-05 · оптик затмения",
     directive=AUTHOR_DIRECTIVE)

# P09 · MAIN · VOLT · R+ · КОНТРОВОЙ БИС (tape-93)
slot("P09", None, "VOLT", "R+", "roofline-encore",
     "ROOFLINE-ENCORE — КОНТРОВОЙ БИС: крыша в час биса; руки "
     "раскрыты, город за спиной держит её контур, лицо отдаёт половину "
     "деталей контровому свету — её фронт это слепое пятно зрителя. "
     "Никто не хлопает; свет держит её секрет. СУММА 10: НОСИТЕЛЬ 3 "
     "(чёрный тейп-крест на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (негатив-пространство неба) + ПОЗА 2 (руки "
     "раскрыты, голова запрокинута) + КАМЕРА 1 + МАТЕРИАЛ 1 (силуэт "
     "против света) = 10.",
     ["бис достаётся пустой крыше; свет держит её секрет",
      "город платит контровым светом за то, что не видит лица"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["storm-grey hair whipping loose",
                   "dark eyes, rim-lit only",
                   "night-roof skin"],
      "body": ["performer's build, arms strong from the pole", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open encore coat",
                   "the coat's tails in the wind, a spent stage pass on a lanyard"],
      "weave": ["back to the rooftop door, arms spread wide, head thrown, the city's glow holding her outline + full body shot, head to feet"],
      "action": ["arms spread to the empty roof, the coat's tails catching the wind",
                 "her dark eyes to the sky's glow, the face half-lost to backlight"],
      "scene": ["a rooftop at encore hour, the city's glow behind her, the stair-door's light at her back",
                "the roof's gravel, a vent's hum, nobody clapping"],
      "camera": [cam("D5", "A03", "F4")],
      "style": [STYLE, "dark eyes rimmed with the city's light, the grin of a set nobody saw",
                "the throat open to the sky's direction"],
      "prose": ["the encore lands on an empty roof; the light keeps her secret"]},
     ["rooftop crowd", "helicopter light", "hard front fill"],
     claimed=["roofline", "stair-door light", "vent stack"],
     pose_ref="PL149", light="LT02", palette="P24_VOID_MIDNIGHT",
     affect="show-calm", beat="initiative", family="rooftop-backlight",
     situation="encore: руки раскрыты на пустой крыше, контровой город держит контур, лицо — слепое пятно зрителя",
     action="руки раскрыты, голова запрокинута, полы пальто в ветру, глаза на свечение неба",
     char_name="новая-06 · бис на крыше",
     directive=AUTHOR_DIRECTIVE)

# P10 · MAIN · VOLT · R+ · КРОМКА ПЯТНА (tape-93; тень работает сама)
slot("P10", None, "VOLT", "R+", "cone-edge",
     "CONE-EDGE — КРОМКА ПЯТНА: пустая сцена; она стоит ровно на кромке "
     "сопровождающего пятна — плечо в свете, другое уходит в тёмную "
     "половину; её же тень сработана в тёмный пол уже без неё. Половина "
     "её оплачена светом; тёмная хранит сдачу. СУММА 10: НОСИТЕЛЬ 3 "
     "(чёрный тейп-крест на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (симметрия пятна) + ПОЗА 2 (неподвижность на кромке) "
     "+ КАМЕРА 1 + МАТЕРИАЛ 1 (жёсткий свет против темноты) = 10.",
     ["половина её оплачена светом; тёмная хранит сдачу",
      "тень уже сработала в темноту без неё"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["swept-back copper hair, stage-lit",
                   "hazel eyes, one in the light",
                   "stage-cream skin"],
      "body": ["dancer's build, stance wide and level", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open recital wrap",
                   "the wrap's ties hanging, chalk dust on her soles"],
      "weave": ["standing still at the spotlight's edge, her cast shadow already kneeling into the dark half of the stage + full body shot, head to feet"],
      "action": ["standing still, one shoulder in the beam, the other surrendering to the dark",
                 "her cast shadow folded into the unlit half, working where she is not"],
      "scene": ["an empty stage at the cone's edge, the follow-spot's circle cut hard on the boards",
                "the house's black seats swallowing the far light"],
      "camera": [cam("D5", "A01", "F1")],
      "style": [STYLE, "hazel eyes fixed on the middle distance, the chin level between two lights",
                "the mouth's line drawn by the beam's edge"],
      "prose": ["half of her is paid in light; the dark keeps the change"]},
     ["audience in frame", "second spotlight", "stage prop clutter"],
     claimed=["follow-spot cone", "stage boards", "cast shadow"],
     pose_ref="PL309", light="LT04", palette="P06_OBSIDIAN_GOLD",
     affect="cold-read", beat="master's-error", family="cone-edge",
     situation="cone-edge: неподвижность на кромке пятна, плечо в свете, тень работает в тёмной половине сама",
     action="стоит на кромке пятна, плечо в луче, тень сложена в тёмную половину",
     char_name="новая-07 · кромка пятна",
     directive=AUTHOR_DIRECTIVE)

# P11 · MAIN · NICHE · R · ГЛЕДИЛО (печная вспышка)
slot("P11", None, "NICHE", "R", "glory-hole-glare",
     "GLORY-HOLE-GLARE — ВСПЫШКА ПЕЧИ: стеклодув у горна; изнутри "
     "вспышки форму не видно глазу — стеклянная капля скрыта в "
     "собственном свете, фигура читается только по контуру жара. "
     "Р-дизайн: бумажная рубаха распахнута над чёрным бра, плечи "
     "открыты, декольте; блик держит своё.",
     ["горн не показывает ничего прямо; стекло рассказывает само",
      "её форма скрыта в собственном свете"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["forge-red hair tied high, singed at the fringe",
                   "amber eyes narrowed against the flare",
                   "heat-flushed skin"],
      "body": ["glassworker's build, forearms steady", "human"],
      "wardrobe": ["a black bra under the open cotton forge shirt, bare shoulders, a deep cleavage line at the open placket",
                   "the bra's edge under the tied tails, a leather heat-wrap on one forearm"],
      "weave": ["standing in the furnace's rising heat-shimmer, mid-clap shaping the gather on the blowpipe + cowboy shot, mid-thigh up"],
      "action": ["mid-clap shaping the gather, the blowpipe rolling on the rails",
                 "her amber eyes on the gather's glow, never the furnace mouth itself"],
      "scene": ["a hot-shop at the furnace's flare, the orange wall of light",
                "the bench of jacks and blocks, the annealing ovens' low doors"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "amber eyes slitted at the gather, the brow sweating the count",
                "the lips' steady exhale into the pipe"],
      "prose": ["the furnace shows nothing directly; the glass tells her what it holds"]},
     ["looking into the furnace mouth", "molten spill", "apprentice in frame"],
     claimed=["blowpipe", "furnace flare", "heat shimmer"],
     pose_ref="PL155", light="LT01", palette="P180_COPPER_TONGUE",
     affect="focus-read", beat="master's-error", family="glory-hole",
     situation="glory-hole: стеклодув у горна, форма скрыта в свете собственной вспышки",
     action="средний хлопок формует каплю, трубка катится по рейкам, глаза на свечении, не на зеве печи",
     char_name="новая-08 · стеклодув",
     directive=AUTHOR_DIRECTIVE)

# P12 · MAIN · VOLT · R+ · НЕБЕСНОЕ ЗЕРКАЛО ПОД ПОВЕРХНОСТЬЮ (tape-93)
slot("P12", None, "VOLT", "R+", "sky-mirror",
     "SKY-MIRROR — ЗЕРКАЛО ПОВЕРХНОСТИ: пловчиха под поверхностью "
     "бассейна смотрит вверх: вода работает потолком-зеркалом, небо "
     "складывается с разметкой дорожек в одно полотно. Её небо — "
     "отражение; настоящий мир — слепая зона воды. СУММА 10: НОСИТЕЛЬ "
     "3 (чёрный тейп-крест на голой груди под свободной плавательной "
     "рубашкой — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (зеркало "
     "поверхности) + ПОЗА 2 (горизонтальный дрейф) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (вода против ткани) = 10.",
     ["поверхность отвечает небу; она читает обе стороны снизу",
      "её небо — отражение; остальное — слепая зона воды"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet-dark hair fanned wide underwater",
                   "pale eyes open to the surface",
                   "pool-pale skin"],
      "body": ["swimmer's build, shoulders wide", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the loose swim shirt",
                   "the shirt's hem billowing, a nose clip on a cord, goggles pushed up"],
      "weave": ["body horizontal beneath the surface, hair fanned outward, limbs loose, the surface holding sky and lane lines in one mirror + wide shot, figure prominent"],
      "action": ["limbs loose in the drift, the surface above folding sky and lane lines into one cloth",
                 "her pale eyes up to the water's ceiling, the world's noise bent away"],
      "scene": ["beneath the pool's surface, the water a rippling ceiling-mirror of sky and lane ropes",
                "the ladder's rungs wavering, the far tiles bending"],
      "camera": [cam("D6", "A03", "F4")],
      "style": [STYLE, "pale eyes wide to the mirror above, the mouth's slow bubbles climbing",
                "the face at peace with a sky it cannot touch"],
      "prose": ["the surface answers the sky; she reads both from below"]},
     ["other swimmers in frame", "poolside crowd", "underwater camera housing"],
     claimed=["pool surface", "lane lines", "bubble column"],
     pose_ref="PL24", light="LT10", palette="P83_MIDNIGHT_LAGOON",
     affect="quiet-read", beat="quiet-victory", family="pool-surface",
     situation="sky-mirror: пловчиха под поверхностью, вода — потолок-зеркало неба и дорожек",
     action="горизонтальный дрейф, волосы веером, взгляд вверх в зеркальную поверхность",
     char_name="новая-09 · пловчиха под поверхностью",
     directive=AUTHOR_DIRECTIVE)

# P13 · MAIN · VOLT · R+ · ЗАКУЛИСНАЯ ПЕРЕОДЁВКА (tape-93)
slot("P13", None, "VOLT", "R+", "wings-quickchange",
     "WINGS-QUICKCHANGE — ЗАКУЛИСНАЯ ПЕРЕОДЁВКА: кулисы между актами; "
     "поймана вполодежды — одна рука в рукаве нового корсажа, старая "
     "юбка ещё на бёдрах; публика верит, что костюмы появляются сами, — "
     "кулисы — слепая зона публики. СУММА 10: НОСИТЕЛЬ 3 "
     "(чёрный тейп-крест на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (кулисы-передний план) + ПОЗА 2 (вполодежды, "
     "голова к зову) + КАМЕРА 1 + МАТЕРИАЛ 1 (бархат против тейпа) = "
     "10.",
     ["публика верит, что костюмы появляются сами; кулисы держат шов",
      "зов со сцены приходит со стороны, которой она не видит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["stage-black hair pinned in a half-up",
                   "grey eyes, wing-lit",
                   "wings-pale skin"],
      "body": ["dancer's compact build, quick-change trained", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest, one arm in the new act's bodice",
                   "the old costume's skirt still on, its twin sleeve empty"],
      "weave": ["frozen mid-change in the wings, one arm in a sleeve, head snapped toward the stage's call + cowboy shot, mid-thigh up"],
      "action": ["one arm in the new bodice's sleeve, the other holding the old skirt's zip",
                 "her grey eyes to the wings' dark, the stage's call arriving from the blind side"],
      "scene": ["the stage wings between two acts, masking legs and rope lines, the quick-change rack",
                "the wing's glow string, the crossover's cue light"],
      "camera": [cam("D4", "A10", "F7")],
      "style": [STYLE, "grey eyes snapped to the cue light, the mouth counting bars",
                "the brow's flat readiness between two costumes"],
      "prose": ["the audience believes clothes appear; the wings keep the seam"]},
     ["audience visible past the wings", "stage manager in frame", "ropes and sandbags clutter"],
     claimed=["masking legs", "quick-change rack", "cue light"],
     pose_ref="PL80", light="LT11", palette="P133_CLOCK_BRASS",
     affect="show-calm", beat="caught-in-the-middle", family="wings-change",
     situation="wings: переодевание в кулисах между актами, одна рука в рукаве, зов со сцены приходит со слепой стороны",
     action="вполодежды замерла к зову сцены, одна рука в рукаве, другая держит молнию",
     char_name="новая-10 · быстрая перемена",
     directive=AUTHOR_DIRECTIVE)

# P14 · MAIN · VOLT · R+ · СТЕКЛЯННЫЙ ПОЛ (tape-93)
slot("P14", None, "VOLT", "R+", "glass-floor",
     "GLASS-FLOOR — СТЕКЛЯННЫЙ ПОЛ: лестница-уход смотровой башни; "
     "она оглядывается назад между собственной рукой и поручнем — "
     "город качается под стеклом, её отражение ковром под ногами. Пол "
     "честнее, чем кажется: город держит дистанцию. СУММА 10: "
     "НОСИТЕЛЬ 3 (чёрный тейп-крест на голой груди — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стекло-вертикаль) + ПОЗА 2 (взгляд "
     "назад между рукой и поручнем) + КАМЕРА 1 + МАТЕРИАЛ 1 (стекло "
     "против ткани) = 10.",
     ["пол честнее, чем кажется; город держит дистанцию",
      "её отражение идёт под ней шаг в шаг"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["high-tower hair in a tight braid",
                   "blue eyes, altitude-bright",
                   "tower-pale skin"],
      "body": ["climber's light build, grip sure", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open tower jumpsuit",
                   "the jumpsuit's sleeves knotted at the waist, a visitor's lanyard swinging"],
      "weave": ["two rungs up the access ladder, glancing back down through the glass floor between her own arm and the rail + cowboy shot, mid-thigh up"],
      "action": ["glancing back down between her arm and the rail, the city swimming under the pane",
                 "her blue eyes on the drop that reads as floor, the free hand sure on the rung"],
      "scene": ["an observation tower's glass floor, the city grid far below the pane",
                "the access ladder's rail, the smudge of her own reflection underfoot"],
      "camera": [cam("D4", "A04", "F6")],
      "style": [STYLE, "blue eyes measuring the drop, the grin of a held breath",
                "the braid's tail marking her angle on the ladder"],
      "prose": ["the floor is honest glass; the city keeps the distance"]},
     ["crowd on the glass floor", "cracks in the pane", "harness ropes"],
     claimed=["glass floor", "access ladder", "visitor lanyard"],
     pose_ref="PL66", light="LT13", palette="P65_OBSIDIAN_TEAL",
     affect="focus-read", beat="small-rebellion", family="glass-floor",
     situation="glass-floor: огляд назад со лестницы башни через стеклянный пол, город под стеклом",
     action="взгляд назад между рукой и поручнем, город качается под стеклом, отражение под ногами",
     char_name="новая-11 · стеклянный пол",
     directive=AUTHOR_DIRECTIVE)

# P15 · MAIN · NICHE · R · ФРОСТ-ПРИЁМНАЯ
slot("P15", None, "NICHE", "R", "frosted-door",
     "FROSTED-DOOR — ФРОСТ-ПРИЁМНАЯ: администратор spa за "
     "матированной дверью; лоб к стеклу, ладони на панели, дыхание "
     "проясняет маленький круг. Дворик за фростом — цветные слухи: "
     "фигуры не читаются, только тёплые пятна. Р-дизайн: халат "
     "распахнут над чёрным бра, плечи открыты, декольте.",
     ["фрост держит дворик слухом; она поставляет остальное",
      "дыхание — её единственное прозрачное окно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["steam-curled chestnut hair at the temples",
                   "brown eyes, pane-soft",
                   "spa-warm skin"],
      "body": ["attendant's compact build, shoulders rounded", "human"],
      "wardrobe": ["a black bra under the open spa robe, bare shoulders",
                   "the bra's band at the robe's slack lapel, slippers on the wet slate"],
      "weave": ["forehead pressed to the frosted pane, palms flat on the glass, breath blooming one clear circle + cowboy shot, mid-thigh up"],
      "action": ["forehead to the frosted pane, her palms flattening beside the bloom of breath",
                 "her brown eyes on the blurred path lights of the courtyard behind the frost"],
      "scene": ["a spa's frosted reception door, the courtyard's path lights doubled and smeared beyond the pane",
                "the towel rail, the slate floor's steam marks, a folded register"],
      "camera": [cam("D4", "A10", "F5")],
      "style": [STYLE, "brown eyes narrowing at the blurred figures, the mouth's small complaint with the cold glass",
                "the brow's print fading slower than her breath"],
      "prose": ["the frost keeps the courtyard a rumor; she supplies the rest"]},
     ["clear glass pane", "courtyard figures in focus", "doorbell chime"],
     claimed=["frosted pane", "towel rail", "folded register"],
     pose_ref="PL356", light="LT03", palette="P05_FOREST_MIST",
     affect="quiet-tired", beat="waiting", family="frosted-pane",
     situation="frosted: лоб к матированной двери spa, дыхание проясняет круг, дворик за фростом не читается",
     action="лоб и ладони к матированному стеклу, дыхание проясняет маленький круг, глаза на размытые огни",
     char_name="новая-12 · администратор spa-приёмной",
     directive=AUTHOR_DIRECTIVE)

# P16 · MAIN · VOLT · R · ЛУПА НА ВЕСУ
slot("P16", None, "VOLT", "R", "loupe-bench",
     "LOUPE-BENCH — ЛУПА НА ВЕСУ: часовщица опускает лупу с правого "
     "глаза — рабочая слепая зона встроена в лицо: левый глаз ещё "
     "закрыт привычкой, мир приходит наполовину. Тёмный глаз над "
     "спусковым колесом, которое она только что освободила. Р-дизайн: "
     "рабочий жилет распахнут над бра, плечи открыты, декольте.",
     ["она отдаёт работе один глаз; второй сторожит слепую сторону",
      "десятая доля миллиметра решает больше, чем вся комната"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["steel-grey hair in a work braid, clipped",
                   "one dark eye behind the loupe, the other shut",
                   "bench-lamp pale skin"],
      "body": ["watchmaker's fine build, fingers long", "human"],
      "wardrobe": ["a black bra under the open work vest, bare shoulders",
                   "the bra's band at the vest's open seam, the loupe's ribbon at her collar"],
      "weave": ["close, mid-lowering the loupe from her right eye, both eyes open over the rim + upper body shot, waist up"],
      "action": ["lowering the loupe from her right eye, the left still shut with the habit",
                 "her dark eyes on the escape wheel she has just freed, the tweezers at rest"],
      "scene": ["a watch bench under the task light's pool, the movement tray, the loupe's ribbon",
                "the shop's window grey with afternoon, the regulator clock beating"],
      "camera": [cam("D3", "A01", "F6")],
      "style": [STYLE, "dark eyes crossing from loupe to bench, the brow folded in the tenth of a millimetre",
                "the small dry blink of the newly opened eye"],
      "prose": ["she gives one eye to the work; the other keeps the room's blind side"]},
     ["customer at the counter", "watch parts spill", "wall of clock faces"],
     claimed=["watch bench", "movement tray", "regulator clock"],
     pose_ref="PL222", light="LT04", palette="P68_INK_AND_GOLD",
     affect="focus-read", beat="deal", family="loupe-bench",
     situation="loupe: часовщица опускает лупу с правого глаза, левый ещё закрыт — рабочая слепая зона встроена в лицо",
     action="лупа опускается, левый глаз ещё закрыт, тёмный глаз на спусковом колесе",
     char_name="новая-13 · часовщица",
     directive=AUTHOR_DIRECTIVE)

# P17 · MAIN · VOLT · R · ЗАНАВЕС БУДКИ
slot("P17", None, "VOLT", "R", "booth-curtain",
     "BOOTH-CURTAIN — ЗАНАВЕС БУДКИ: киномеханик проходит сквозь "
     "тяжёлый занавес будки; проекционный луч пересекает плечо — зритель "
     "всегда смотрит туда, откуда её не видно. Будка — слепое пятно "
     "зала, она — его работник. Р-дизайн: проекционный халат распахнут "
     "над бра, плечи открыты, декольте.",
     ["зритель смотрит луч; луч смотрит её",
      "зал верит, что свет рождается сам; будка держит шов"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["reel-dust hair in a low knot",
                   "green eyes, beam-lit",
                   "booth-pale skin"],
      "body": ["projectionist's light build, wrists quick", "human"],
      "wardrobe": ["a black bra under the open projection smock, bare shoulders",
                   "the bra's band at the smock's open collar, a film reel in the crook of her arm"],
      "weave": ["pushing through the booth's heavy curtain mid-stride, the film beam crossing her shoulder + cowboy shot, mid-thigh up"],
      "action": ["the curtain wrapping one shoulder as she passes, the beam's dust riding her arm",
                 "her green eyes on the running reel's count, the booth's dark holding the rest"],
      "scene": ["the projection booth behind the hall, the porthole's beam cutting the dust",
                "the rewind bench, the changeover timer's dial"],
      "camera": [cam("D4", "A09", "F6")],
      "style": [STYLE, "green eyes on the timer's face, the mouth's silent count with the reel",
                "the cheek crossing the beam's edge once"],
      "prose": ["the audience watches the beam; the beam watches her"]},
     ["audience heads in the porthole", "film stock tangle", "booth clutter"],
     claimed=["projection beam", "rewind bench", "changeover timer"],
     pose_ref="PL89", light="LT15", palette="P105_MIDNIGHT_POCKET",
     affect="cold-read", beat="initiative", family="booth-curtain",
     situation="booth: киномеханик сквозь занавес будки, луч пересекает плечо — будка слепое пятно зала",
     action="проходит сквозь занавес, луч в пыли пересекает плечо, взгляд на счёт бобины",
     char_name="новая-14 · киномеханик",
     directive=AUTHOR_DIRECTIVE)

# P18 · MAIN · NICHE · R · МАНЕКЕН-ВЕРДИКТ
slot("P18", None, "NICHE", "R", "form-verdict",
     "FORM-VERDICT — МАНЕКЕН-ВЕРДИКТ: портниха крутит платье на "
     "манекене и читает колокол юбки в зеркале; у формы нет лица — "
     "будущая носительница это слепое пятно ателье. Р-дизайн: "
     "швейная куртка распахнута над бра, плечи открыты, декольте.",
     ["платье наденет лицо, которое она не может примерить; зеркало держит экзамен",
      "форма терпит булавки лучше любой заказчицы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["auburn hair pinned under a kerchief",
                   "green eyes, mirror-quick",
                   "atelier-warm skin"],
      "body": ["seamstress's upright build, hands exact", "human"],
      "wardrobe": ["a black bra under the open seamstress jacket, bare shoulders, a deep cleavage line at the open front",
                   "the bra's band under the pinned cuffs, a pincushion strapped to the wrist"],
      "weave": ["the dress on the form mid-twirl, caught from the side, her verdict reading in the mirror + full body shot, head to feet"],
      "action": ["one hand keeping the twirl, the other's palm reading the hem's flare",
                 "her green eyes on the skirt's flare in the mirror, the form's blank shoulder turning"],
      "scene": ["an atelier's cutting floor, the dress form, the tall cheval mirror",
                "the scrap bin, the paper patterns hanging flat"],
      "camera": [cam("D5", "A02", "F8")],
      "style": [STYLE, "green eyes taking the mirror's verdict, the mouth's seam-allowance frown",
                "the wrist's pincushion riding the twirl"],
      "prose": ["the dress will be worn by a face she cannot fit; the mirror holds the test"]},
     ["painted mannequin face", "second seamstress", "mirror chips"],
     claimed=["dress form", "cheval mirror", "pincushion"],
     pose_ref="PL135", light="LT07", palette="P95_SPELLBOUND_LINEN",
     affect="show-calm", beat="deal", family="form-mirror",
     situation="form: портниха крутит платье на манекене, вердикт читает в зеркале — носительница слепое пятно ателье",
     action="рука держит вращение, ладонь читает колокол юбки, взгляд в зеркало",
     char_name="новая-15 · портниха",
     directive=AUTHOR_DIRECTIVE)

# P19 · MAIN · VOLT · R · ЩЕЛЬ КУПОЛА
slot("P19", None, "VOLT", "R", "dome-slit",
     "DOME-SLIT — ЩЕЛЬ КУПОЛА: обсерватория в красный ночной режим; "
     "глаза прикованы к щели купола за краем кадра — небо доходит до "
     "неё только инструментом, остальное держит тёмный купол. Р-дизайн: "
     "obs-пальто распахнуто над бра, плечи открыты, декольте; красный "
     "свет держит плоскости лица.",
     ["небо доходит до неё только инструментом; щель держит остальное",
      "глаза берегут темновую адаптацию — мир ослепляет, чтобы видеть"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["night-shift hair, a loose plait over one shoulder",
                   "grey eyes, red-lit",
                   "dome-pale skin"],
      "body": ["observer's lean build, shoulders still", "human"],
      "wardrobe": ["a black bra under the open obs-coat, bare shoulders, a deep cleavage line at the open front",
                   "the bra's band under the rolled charts, a thermos in the pocket"],
      "weave": ["body toward the lens, eyes locked on the dome's slit beyond the frame's edge + cowboy shot, mid-thigh up"],
      "action": ["eyes locked on the slit's strip of sky beyond the frame, the notebook held out flat",
                 "her grey eyes off-frame, the red light holding her face's planes"],
      "scene": ["an observatory floor under red light, the dome's slit a black ribbon of sky",
                "the telescope's counterweights, the control desk's bank of readouts"],
      "camera": [cam("D4", "A02", "F4")],
      "style": [STYLE, "grey eyes held off-frame, the brow level with the exposure count",
                "the plait's shadow crossing the coat's front"],
      "prose": ["the sky reaches her only by instrument; the slit keeps the rest"]},
     ["star field in frame", "second astronomer", "green exit light"],
     claimed=["dome slit", "telescope", "star charts"],
     pose_ref="PL287", light="LT15", palette="P157_FUNGUS_GLOW_UMBRA",
     affect="quiet-read", beat="waiting", family="dome-slit",
     situation="dome-slit: глаза прикованы к щели купола за краем кадра, небо доходит только инструментом",
     action="взгляд за край кадра на щель купола, блокнот в руке, красный свет держит лицо",
     char_name="новая-16 · астроном ночи",
     directive=AUTHOR_DIRECTIVE)

# P20 · MAIN · VOLT · R · ЭКРАННАЯ ПОЛОВИНА
slot("P20", None, "VOLT", "R", "screen-glow-half",
     "SCREEN-GLOW-HALF — ЭКРАННАЯ ПОЛОВИНА: оператор ночной смены перед "
     "стеной мониторов; один живой экран освещает пол, остальные "
     "тёмные хранят её отражение — наблюдатель появляется только там, "
     "где ничего не наблюдается. Р-дизайн: контрольный жилет распахнут "
     "над бра, плечи открыты, декольте.",
     ["она стережёт слепые углы здания; мёртвые экраны стерегут её",
      "наблюдатель виден только в мёртвом стекле"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["console-lit dark hair, pinned tight",
                   "green eyes, screen-cast",
                   "night-desk skin"],
      "body": ["operator's still build, shoulders level", "human"],
      "wardrobe": ["a black bra under the open control vest, bare shoulders, a deep cleavage line at the open zip",
                   "the bra's band under the badge's clip, a walkie at the desk's edge"],
      "weave": ["standing before the screen wall's live glow, body read as outline, face in half-shadow + upper body shot, waist up"],
      "action": ["one hand on the live screen's frame line, the rest of the wall dark",
                 "her green eyes in the dead screen's reflection, watching her own outline watch"],
      "scene": ["a monitor room at the night hour, one live feed, nineteen dark screens mirroring her",
                "the desk's edge, the kettle cold, the shift log open"],
      "camera": [cam("D3", "A01", "F6")],
      "style": [STYLE, "green eyes doubled in dead glass, the mouth's flat line with the feed",
                "the badge's shine in the single live glow"],
      "prose": ["she guards the building's blind corners; the dead screens guard hers"]},
     ["intruder on the feed", "second operator", "kettle steam"],
     claimed=["screen wall", "live feed", "shift log"],
     pose_ref="PL19", light="LT06", palette="P131_JUNK_GLASS",
     affect="cold-read", beat="witness-object", family="monitor-glow",
     situation="monitor-room: один живой экран, девятнадцать тёмных хранят её отражение",
     action="рука на рамке живого экрана, глаза на отражении в мёртвом стекле",
     char_name="новая-17 · оператор видеонаблюдения",
     directive=AUTHOR_DIRECTIVE)

# P21 · MAIN · NICHE · PG-13 · НОЧНОЙ ТРАНЗИТ
slot("P21", None, "NICHE", "PG-13", "night-transit",
     "NIGHT-TRANSIT — НОЧНОЙ ТРАНЗИТ: пассажирка скручена в углу "
     "ночного автобуса; окна скользят уличными огнями по её лицу — "
     "город изучает её только отражениями, водитель видит её только в "
     "выпуклом зеркале. PG-13: off-shoulder вязка, открытые плечи — "
     "лёгкие сигналы без накрутки.",
     ["город изучает её только отражениями",
      "зеркало водителя держит её целиком — лучше улицы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["bus-lulled brown hair, loose over one ear",
                   "dark eyes, street-strobed",
                   "transit-pale skin"],
      "body": ["passenger's curled build, shoulders soft", "human"],
      "wardrobe": ["an off-shoulder knit dress, a tote's strap across the chest",
                   "sneakers toe-down, a transfer ticket in one fist"],
      "weave": ["curled into the bus seat's corner, knees to chest sideways, one arm over the seat's back + cowboy shot, mid-thigh up"],
      "action": ["knees drawn up sideways, the window's reflections sliding over her cheek",
                 "her dark eyes half-shut, the street's neon learning her face by rote"],
      "scene": ["a night bus mid-route, the window a slide of street light and shop signs",
                "the upper deck's handrail, the next-stop display ticking"],
      "camera": [cam("D4", "A01", "F7")],
      "style": [STYLE, "dark eyes lidding with the stops, the mouth soft around a hummed bar",
                "the cheek taking the city's colours in stripes"],
      "prose": ["the bus sees her only in its mirror; the city sees only its own lights"]},
     ["other passengers in frame", "driver in the mirror", "daylight through the window"],
     claimed=["night-bus window", "next-stop display", "upper-deck handrail"],
     pose_ref="PL198", light="LT12", palette="P137_TRAIN_NIGHT_NAVY",
     affect="quiet-tired", beat="waiting", family="transit-window",
     situation="transit: ночной автобус, огни города скользят по лицу отражениями, зеркало водителя держит её",
     action="свёрнута в углу сиденья, колени к груди, отражения огней скользят по щеке",
     char_name="новая-18 · пассажирка ночного автобуса",
     directive=AUTHOR_DIRECTIVE)

# P22 · MAIN · VOLT · R+ · ДВЕРНОЙ ПРОЁМ СВАРКИ (tape-93)
slot("P22", None, "VOLT", "R+", "arc-hood",
     "ARC-HOOD — СВАРОЧНЫЙ ПРОЁМ: сварщица в проёме мастерской; капюшон "
     "опущен со шва, рука к раме; дуга гаснет за её спиной — её свет "
     "нельзя смотреть, она носит это как профессию. Слепая зона — "
     "сама вспышка. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест на голой "
     "груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (проём-рама) + "
     "ПОЗА 2 (рука к раме, бёдра) + КАМЕРА 1 + МАТЕРИАЛ 1 (кожа против "
     "двора) = 10.",
     ["её свет нельзя смотреть; она носит это как профессию",
      "шов держит; после-образ плывёт в её глазах"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["forge-black hair under a tied bandana",
                   "dark eyes, hood-shaded",
                   "forge-tanned skin"],
      "body": ["welder's solid build, stance planted", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open leather shop coat",
                   "the coat's collar high, gloves hanging from the belt, the hood tipped back"],
      "weave": ["standing centered in the workshop doorway, one arm raised to the frame, hip leading + full body shot, head to feet"],
      "action": ["one arm to the door's frame, the welding hood tipped back off the finished seam",
                 "her dark eyes on the yard's cool dark, the arc's after-image swimming in them"],
      "scene": ["a foundry doorway at shift's end, the cool dark of the yard beyond",
                "the seam's glow fading on the table, the grinder parked"],
      "camera": [cam("D5", "A02", "F5")],
      "style": [STYLE, "dark eyes blinking the arc away, the grin of a seam that held",
                "the bandana's knot riding the hood's rim"],
      "prose": ["her light costs the eyes of everyone who looks; she wears the hood"]},
     ["sparks reaching skin", "second welder", "open flame in foreground"],
     claimed=["workshop doorway", "welding hood", "cooling seam"],
     pose_ref="PL38", light="LT09", palette="P37_BLOOD_MOON",
     affect="show-calm", beat="quiet-victory", family="doorway-arc",
     situation="arc-hood: сварщица в проёме, капюшон опущен, дуга гаснет за спиной — вспышка и есть слепая зона",
     action="рука к раме проёма, капюшон опущен со шва, после-образ дуги плывёт в глазах",
     char_name="новая-19 · сварщица",
     directive=AUTHOR_DIRECTIVE)

# P23 · MAIN · VOLT · R+ · ТУМАННАЯ СКАМЕЙКА (tape-93)
slot("P23", None, "VOLT", "R+", "mist-bench",
     "MIST-BENCH — ТУМАННАЯ СКАМЕЙКА: оранжерея в сумерках; она "
     "поливает ближнюю скамью, банк тумана владеет дальними рядами — "
     "она ухаживает за тем, что туман возвращает, остальное держит "
     "свою погоду. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест на голой "
     "груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (туман-глубина) "
     "+ ПОЗА 2 (присед с лейкой) + КАМЕРА 1 + МАТЕРИАЛ 1 (пар против "
     "листвы) = 10.",
     ["она ухаживает за тем, что туман возвращает",
      "дальние ряды держат свою погоду"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["greenhouse-damp honey hair, pinned off the neck",
                   "green eyes, glass-gold",
                   "spray-freckled skin"],
      "body": ["grower's sturdy build, wrists easy", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open grow apron",
                   "the apron's pockets of seed packets, the mister's wand in one hand"],
      "weave": ["squatting at the misted bench, pouring a steady count into the roots + full body shot, head to feet"],
      "action": ["pouring a steady count, the mister's wand misting the row behind",
                 "her green eyes on the near bench only, the fog owning the far rows"],
      "scene": ["a greenhouse at dusk, the far rows dissolved in fog, the glass roof holding last light",
                "the bench's mist bank rolling low, the watering can's shine"],
      "camera": [cam("D5", "A06", "F2")],
      "style": [STYLE, "green eyes on the near row's leaves, the mouth's quiet count of pots",
                "the cheek's freckles taking the mist"],
      "prose": ["she tends what the fog returns; the far rows keep their own weather"]},
     ["dense fog swallowing her too", "garden tool clutter", "second gardener"],
     claimed=["misted bench", "watering can", "fog bank"],
     pose_ref="PL307", light="LT07", palette="P167_MOSS_GOLD",
     affect="focus-read", beat="small-rebellion", family="mist-bench",
     situation="mist: оранжерея в сумерках, ближняя скамья поливается, банк тумана владеет дальними рядами",
     action="присела у туманной скамьи, ровный счёт полива, туман держит дальние ряды",
     char_name="новая-20 · оранжерейщица",
     directive=AUTHOR_DIRECTIVE)

# P24 · MAIN · NICHE · PG-13 · СЛЕПОЙ ЧАС ОКНА
slot("P24", None, "NICHE", "PG-13", "blind-hour-window",
     "BLIND-HOUR-WINDOW — СЛЕПЙ ЧАС ОКНА: она спускается обратно в "
     "тёмную комнату с подоконника — никто не видел, как она уходила, "
     "никто не видит, как вернулась; дом не хранит записи её часов, "
     "окно хранит единственный свет. PG-13: урезанный худи, открытый "
     "midriff — лёгкие сигналы без накрутки.",
     ["дом не хранит записи её часов; окно хранит единственный свет",
      "улица считает её отсутствующей; подоконник знает обратное"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["night-walk hair, a loose plait",
                   "dark eyes, room-adjusting",
                   "street-lamp skin"],
      "body": ["climber's quiet build, landings soft", "human"],
      "wardrobe": ["a cropped hoodie, a bare midriff band, joggers tied at the ankle",
                   "sneakers in one hand, the sill's dust on her soles"],
      "weave": ["mid-drop from the windowsill, hands gripping the sill behind, body angled to the dark floor + full body shot, head to feet"],
      "action": ["hands still on the sill behind, her body lowered into the room's dark",
                 "her dark eyes sweeping the unlit room once, the window's street light at her back"],
      "scene": ["a third-floor window at the blind hour, the sill's paint cool, the room's dark total",
                "the street's glow doubled in the glass, her shoes landing soft"],
      "camera": [cam("D5", "A03", "F6")],
      "style": [STYLE, "dark eyes reading the dark, the mouth's held breath as the heels touch",
                "the plait swinging once against the window light"],
      "prose": ["the house keeps no record of her hours; the window keeps the only light"]},
     ["roommate in the dark", "lit ceiling light", "open street traffic"],
     claimed=["windowsill", "street lamp's double", "soft landings"],
     pose_ref="PL106", light="LT02", palette="P199_RAINGLASS_BLUE",
     affect="quiet-read", beat="small-rebellion", family="sill-return",
     situation="blind-hour: спуск с подоконника в тёмную комнату — дом не хранит записей её часов",
     action="руки на подоконнике позади, тело опущено в темноту, один взгляд по неосвещённой комнате",
     char_name="новая-21 · возвратившаяся в слепой час",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ EXP
# 3×3 матрица occlusion_profile × сценарная группа. Управляемые триплеты:
# внутри группы сохраняются персонаж, сцена, действие, гардероб/носитель,
# ПОЗА (одинаковый PL-id — урок PART 4 постмортема T5-50), камера и
# палитра; меняется ТОЛЬКО доля кадра, скрытая носителем слепой зоны.
# Параметр живёт в exp_hypothesis (не в продакшн-схеме рейтинга) и в
# ab-pairs.md.

OCCLUSION = {
    "REVEALED_DOMINANT": {
        "ratio": "80/20",
        "visual": (
            "Фигура доминирует: носитель слепой зоны прячет только "
            "малые доли кадра — фасеточные кляксы, кромка пара, шлейф "
            "фроста по краю; чтение фигуры почти полное, слепое пятно — "
            "карман"
        ),
        "prompt": (
            "the figure dominant, the occluder hiding only small pockets "
            "of the frame; readability of the pose and wardrobe near-total, "
            "the blind spot a pocket at the edges"
        ),
    },
    "BALANCED": {
        "ratio": "50/50",
        "visual": (
            "Сбалансированная доля: носитель забирает половину кадра — "
            "фасеточные полосы режут фигуру по пояс/плечу, паровой банк "
            "держит нижнюю половину, фрост скрывает половину прохода; "
            "фигура читается наполовину, граница носителя — главный шов "
            "кадра"
        ),
        "prompt": (
            "the occluder's band cutting the figure half and half; the "
            "boundary of the medium the seam of the frame; half the "
            "figure readable, half claimed by the blind spot"
        ),
    },
    "CONCEALED_DOMINANT": {
        "ratio": "20/80",
        "visual": (
            "Носитель доминирует: бо́льшая часть фигуры скрыта — "
            "фасеточное поле глотает корпус, плотный пар оставляет "
            "фрагменты, фрост-стена оставляет размытый силуэт и одну "
            "читаемую деталь; читаемость на грани, слепое пятно — "
            "почти весь кадр"
        ),
        "prompt": (
            "the occluder claiming most of the frame; fragments of the "
            "figure readable between the blanks — a hand, a shoulder "
            "line, the tape; readability at the edge of recognition"
        ),
    },
}

SCENARIO_GROUPS = {
    "A": "angled mirror tiles (зеркальные фасеты)",
    "B": "steam bank (паровой банк)",
    "C": "frosted partition (фрост-перегородка)",
}


def exp_hyp(hid, group, profile, statement, variable, control, expectation,
            criterion, failure, amplifiers, ref_sig, primary, controlled,
            pose_cam, carrier, expected_result, failure_conditions,
            readability, inspect):
    return {
        "hypothesis_id": hid,
        "scenario_group": f"{group} — {SCENARIO_GROUPS[group]}",
        "occlusion_profile": profile,
        "occlusion_ratio": OCCLUSION[profile]["ratio"],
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


# Группа A — УГЛОВЫЕ ЗЕРКАЛЬНЫЕ ФАСЕТЫ. Персонаж, сцена, действие,
# костюм и камера сохраняются; меняется только occlusion_profile.
# R+ через tape-93 (единственный подтверждённый пол). Поза PL194
# одинакова в триплете (контроль PART 4), камера D4×A11×F8, палитра
# P110_RIPOSTE_SILVER.
_A_ID = ["pale rose-gold hair, chin-length", "grey eyes, facet-lit",
         "shard-hall pale skin"]
_A_BODY = ["exhibit guide's compact build, shoulders square", "human"]
_A_WARDROBE = [
    "black nipple tape crossed in an X, tape on her bare chest under the open exhibit drape",
    "the drape's sash in one hand, a hall guide folded in the pocket",
]
_A_CONTROL = (
    "та же экскурсовод, тот же костюм, тот же фасеточный зал, та же поза "
    "PL194 и камера D4×A11×F8; сравнение внутри триплета A1/A2/A3"
)
_A_CARRIER = "angled mirror tiles + tape-93 (R+ carrier)"
_A_AMPL = ["tape-93 (base R+ floor)", "angled mirror tiles (occlusion carrier)",
           "occlusion_profile (experimental variable)"]

# P25 · EXP · A1 · REVEALED_DOMINANT 80/20 · R+
slot("P25", None, "EXP", "R+", "occ-a1-revealed",
     "EXP-A1 · occlusion_profile=REVEALED_DOMINANT (80/20): та же "
     "фасеточная стена и tape-93, что в A2/A3, но фасеты гасят только "
     "малые доли кадра — фигура читается почти целиком, слепое пятно "
     "карманами. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест на голой груди "
     "— якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (фасет-кляксы) + ПОЗА "
     "2 (грудь к фасету) + КАМЕРА 1 + МАТЕРИАЛ 1 (зеркало против ткани) "
     "= 10.",
     ["стена гасит её карманами; фигура почти целиком",
      "80/20: фасеты спорят с ней, но не побеждают"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _A_ID,
      "body": _A_BODY,
      "wardrobe": _A_WARDROBE,
      "weave": ["leaning chest-first into the facet wall's plane, breath fogging one tile, one hand pressed beside her head + cowboy shot, mid-thigh up"],
      "action": ["chest-first to the facet plane, her breath fogging a single tile",
                 "her grey eyes reading herself in one true facet among the angled rest"],
      "scene": ["a shard-hall exhibit, the facet wall spotting her figure with small blank pockets",
                "the hall's guide line on the floor, the attendant's rope rail"],
      "camera": [cam("D4", "A11", "F8")],
      "style": [STYLE,
                "the figure dominant, the occluder hiding only small pockets of the frame",
                "grey eyes choosing the one true facet, the mouth's small dare"],
      "prose": ["the wall blanks only pockets of her; she is still here"]},
     ["other visitors in the shard hall", "rope rail in foreground blur", "facet glare band"],
     claimed=["angled mirror tiles", "hall guide line", "exhibit drape"],
     pose_ref="PL194", light="LT12", palette="P110_RIPOSTE_SILVER",
     affect="show-calm", beat="witness-object", family="exp-mirror",
     situation="EXP-A1 · REVEALED_DOMINANT 80/20 — фасеты гасят малые доли, фигура почти целиком читается",
     action="грудь к фасету, дыхание запотевает одну плитку, глаза читают честную грань",
     char_name="новая-22 · экскурсовод фасет-зала",
     hyp=exp_hyp(
         "H-occ-A1-rev80", "A", "REVEALED_DOMINANT",
         "A1: та же стена и tape-93 при доминировании фигуры (80/20) — проверяется, остаются ли фасеточные карманы читаемой механикой слепой зоны, а не шумом",
         "occlusion_profile: REVEALED_DOMINANT (80/20) против A2 (50/50) и A3 (20/80)",
         _A_CONTROL,
         "фигура доминирует, фасеты гасят карманы: драп и тейп читаются почти целиком, слепые карманы опознаются как механика",
         "вердикт автора по триплету: фасеточные карманы читаются как слепая зона (не шум), тейп и драп опознаются, композиция не рассыпается",
         "карманы читаются как случайный шум либо фасеты съедают тейп; композиция рассыпается на пятна без фигуры",
         _A_AMPL,
         "shard-hall: угловые зеркальные плитки — механика зеркального укрытия против целостности фигуры",
         "share of the frame hidden by the facet pockets at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D4×A11×F8", "pose geometry (chest-first to the facet plane)", "tape-93 carrier"],
         "PL194 (chest-first into the facet plane) × D4×A11×F8",
         _A_CARRIER,
         "фигура и тейп читаются; карманы фасетов опознаются как намеренная слепая зона",
         "фасеты съедают тейп/драп; слепая зона читается шумом; фигура теряется",
         "80/20 опознаётся без брифа: фигура доминирует, карманы малы",
         "сравнить A1/A2/A3: не стал ли A1 «просто девушка у зеркала» — карманы обязаны работать механикой"),
     directive=AUTHOR_DIRECTIVE)

# P26 · EXP · A2 · BALANCED 50/50 · R+
slot("P26", None, "EXP", "R+", "occ-a2-balanced",
     "EXP-A2 · occlusion_profile=BALANCED (50/50): та же стена, тейп и "
     "поза; фасеточные полосы режут фигуру пополам — граница носителя "
     "становится главным швом кадра. СУММА 10: НОСИТЕЛЬ 3 (tape-93 — "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (шов-граница) + ПОЗА 2 "
     "(грудь к фасету) + КАМЕРА 1 + МАТЕРИАЛ 1 (зеркало против ткани) "
     "= 10.",
     ["полфигуры честно; полфигуры зеркалу",
      "шов кадра там, где фасеты взяли своё"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _A_ID,
      "body": _A_BODY,
      "wardrobe": _A_WARDROBE,
      "weave": ["leaning chest-first into the facet wall's plane, breath fogging one tile, one hand pressed beside her head + cowboy shot, mid-thigh up"],
      "action": ["chest-first to the facet plane, the facet band crossing her at the sternum",
                 "her grey eyes at the seam where the angled tiles take their half"],
      "scene": ["a shard-hall exhibit, the facet band cutting her figure half and half",
                "the hall's guide line on the floor, the attendant's rope rail"],
      "camera": [cam("D4", "A11", "F8")],
      "style": [STYLE,
                "the occluder's band cutting the figure half and half; the boundary the seam of the frame",
                "grey eyes level at the seam, the mouth's even bet"],
      "prose": ["half of her she keeps; half the tiles keep"]},
     ["other visitors in the shard hall", "rope rail in foreground blur", "facet glare band"],
     claimed=["angled mirror tiles", "hall guide line", "exhibit drape"],
     pose_ref="PL194", light="LT12", palette="P110_RIPOSTE_SILVER",
     affect="show-calm", beat="witness-object", family="exp-mirror",
     situation="EXP-A2 · BALANCED 50/50 — фасеточные полосы режут фигуру пополам, граница носителя — шов кадра",
     action="грудь к фасету, фасет-полоса пересекает по грудине, глаза на шве",
     char_name="новая-22 · экскурсовод фасет-зала",
     hyp=exp_hyp(
         "H-occ-A2-bal", "A", "BALANCED",
         "A2: та же стена и тейп при сбалансированной доле (50/50) — проверяется, держит ли шов-граница носителя композицию, а не рассыпает её",
         "occlusion_profile: BALANCED (50/50) против A1 (80/20) и A3 (20/80)",
         _A_CONTROL,
         "полфигуры читается, полфигуры скрыто; шов-граница фасетов — главный композиционный акцент; тейп и драп остаются опознаваемыми",
         "вердикт автора: шов читается как намеренная композиция, не случайность; тейп/драп не теряются на границе",
         "граница фасетов рассыпает фигуру без шва; тейп теряется на стыке; шов читается дефектом кадра",
         _A_AMPL,
         "shard-hall: граница носителя как композиционный шов при неизменной позе/костюме/камере",
         "readability of the seam between facet bands at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D4×A11×F8", "pose geometry (chest-first to the facet plane)", "tape-93 carrier"],
         "PL194 (chest-first to the facet plane) × D4×A11×F8",
         _A_CARRIER,
         "шов-граница читается намеренным; тейп/драп опознаваемы на обеих половинах",
         "шов глушит тейп; граница читается случайной; фигура рвётся без композиции",
         "50/50 опознаётся без брифа: половина читаема, половина скрыта",
         "сравнить A1/A2/A3: держит ли шов A2 композицию лучше полного укрытия A3"),
     directive=AUTHOR_DIRECTIVE)

# P27 · EXP · A3 · CONCEALED_DOMINANT 20/80 · R+
slot("P27", None, "EXP", "R+", "occ-a3-concealed",
     "EXP-A3 · occlusion_profile=CONCEALED_DOMINANT (20/80): та же "
     "стена, тейп и поза; фасеточное поле глотает бо́льшую часть фигуры "
     "— читаются фрагменты: ладонь у головы, линия плеча, тейп в "
     "пролёте между глянцем. Читаемость на грани. СУММА 10: НОСИТЕЛЬ "
     "3 (tape-93 — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (поле-глотает) "
     "+ ПОЗА 2 (грудь к фасету) + КАМЕРА 1 + МАТЕРИАЛ 1 (зеркало против "
     "ткани) = 10.",
     ["поле глотает корпус; остаются ладонь, плечо, тейп",
      "20/80: слепое пятно почти весь кадр — и всё же она здесь"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _A_ID,
      "body": _A_BODY,
      "wardrobe": _A_WARDROBE,
      "weave": ["leaning chest-first into the facet wall's plane, breath fogging one tile, one hand pressed beside her head + cowboy shot, mid-thigh up"],
      "action": ["chest-first to the facet plane, the facet field claiming most of her figure",
                 "her grey eyes in the one readable gap, fragments of hand and shoulder line between the blanks"],
      "scene": ["a shard-hall exhibit, the facet field swallowing the figure to fragments",
                "the hall's guide line on the floor, the attendant's rope rail"],
      "camera": [cam("D4", "A11", "F8")],
      "style": [STYLE,
                "the occluder claiming most of the frame; fragments readable between the blanks",
                "grey eyes holding the one gap, the mouth a fragment too"],
      "prose": ["the field keeps most of her; a hand and the tape insist otherwise"]},
     ["other visitors in the shard hall", "rope rail in foreground blur", "facet glare band"],
     claimed=["angled mirror tiles", "hall guide line", "exhibit drape"],
     pose_ref="PL194", light="LT12", palette="P110_RIPOSTE_SILVER",
     affect="show-calm", beat="witness-object", family="exp-mirror",
     situation="EXP-A3 · CONCEALED_DOMINANT 20/80 — фасет-поле глотает фигуру, читаются фрагменты",
     action="грудь к фасету, поле глотает корпус, читаются ладонь и линия плеча в пролётах",
     char_name="новая-22 · экскурсовод фасет-зала",
     hyp=exp_hyp(
         "H-occ-A3-con80", "A", "CONCEALED_DOMINANT",
         "A3: та же стена и тейп при доминировании носителя (20/80) — проверяется нижняя граница читаемости: сколько фигуры достаточно, чтобы слепая зона осталась фигурой, а не пятном",
         "occlusion_profile: CONCEALED_DOMINANT (20/80) против A1 (80/20) и A2 (50/50)",
         _A_CONTROL,
         "носитель доминирует: фрагменты (ладонь, линия плеча, тейп в пролёте) держат присутствие фигуры; слепая зона читается намеренной",
         "вердикт автора: фрагменты достаточны для опознания фигуры и тейпа; укрытие читается как замысел, не как потеря кадра",
         "фрагментов недостаточно: кадр читается абстракцией без фигуры; тейп не опознаётся; слепая зона глушит сцену",
         _A_AMPL,
         "shard-hall: нижняя граница читаемости фигуры в фасеточном укрытии",
         "minimum readable fragment share at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D4×A11×F8", "pose geometry (chest-first to the facet plane)", "tape-93 carrier"],
         "PL194 (chest-first to the facet plane) × D4×A11×F8",
         _A_CARRIER,
         "фрагменты опознаются как фигура с тейпом; укрытие — замысел",
         "кадр — абстракция без фигуры; тейп потерян; слепая зона победила сцену",
         "20/80 опознаётся без брифа: носитель доминирует, фрагменты на грани",
         "сравнить A1/A2/A3: где граница читаемости — на A3 или раньше"),
     directive=AUTHOR_DIRECTIVE)

# Группа B — ПАРОВОЙ БАНК. Та же паровая зала, та же поза PL114 и камера
# D3×A02×F2; меняется только профиль. R-дизайн (бельё), без tape-93.
_B_ID = ["steam-curled dark hair, pinned high", "brown eyes, steam-soft",
         "steam-hall flushed skin"]
_B_BODY = ["bather's relaxed build, shoulders loose", "human"]
_B_WARDROBE = [
    "a black bra under the open steam wrap, bare shoulders, a deep cleavage line at the slack front",
    "the wrap's belt loose, a wooden pail at her heels",
]
_B_CONTROL = (
    "та же посетительница, тот же костюм, та же паровая зала, та же поза "
    "PL114 и камера D3×A02×F2; сравнение внутри триплета B1/B2/B3"
)
_B_CARRIER = "steam bank + wrap over bra (R design)"
_B_AMPL = ["R design: bra + bare shoulders + cleavage", "steam bank (occlusion carrier)",
           "occlusion_profile (experimental variable)"]

# P28 · EXP · B1 · REVEALED_DOMINANT 80/20 · R
slot("P28", None, "EXP", "R", "occ-b1-revealed",
     "EXP-B1 · occlusion_profile=REVEALED_DOMINANT (80/20): паровая зала; "
     "фигура доминирует, пар держит только кромку кадра. Р-дизайн: "
     "распахнутая накидка над бра, плечи открыты, декольте.",
     ["пар кромкой; она почти вся",
      "80/20: зал ещё её — пар только учился"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _B_ID,
      "body": _B_BODY,
      "wardrobe": _B_WARDROBE,
      "weave": ["in the steam hall's low basin, chin stacked on crossed forearms at the rim + upper body shot, waist up"],
      "action": ["chin stacked on crossed forearms at the basin's rim, wisps of steam at the frame's edge",
                 "her brown eyes clear over the near rim, steam only starting its bank"],
      "scene": ["a steam hall, the figure dominant, steam claiming the frame's edge",
                "the wooden pail, the hall's tile benches fading behind"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "the figure dominant, the occluder hiding only small pockets of the frame",
                "brown eyes dry and level, the brow's calm over the rim"],
      "prose": ["the steam is still a rumor; she owns the room"]},
     ["other bathers in frame", "tile clutter", "steam swallowing her too"],
     claimed=["steam hall basin", "wooden pail", "steam edge"],
     pose_ref="PL114", light="LT11", palette="P198_RAIL_STEAM",
     affect="quiet-tired", beat="quiet-victory", family="exp-steam",
     situation="EXP-B1 · REVEALED_DOMINANT 80/20 — пар кромкой, фигура доминирует в паровой зале",
     action="подбородок на скрещенных предплечьях у кромки, пар только кромкой кадра",
     char_name="новая-23 · посетительница паровой залы",
     hyp=exp_hyp(
         "H-occ-B1-rev80", "B", "REVEALED_DOMINANT",
         "B1: та же зала и костюм при доминировании фигуры (80/20) — проверяется, читается ли кромка пара как слепая зона, а не как ванная дымка",
         "occlusion_profile: REVEALED_DOMINANT (80/20) против B2 (50/50) и B3 (20/80)",
         _B_CONTROL,
         "фигура доминирует, пар кромкой: накидка и бра читаются, кромка пара опознаётся как намеренная слепая зона",
         "вердикт автора: кромка пара — механика слепой зоны, не фон; фигура и костюм читаются",
         "кромка пара читается случайной дымкой; слепая зона не опознаётся; кадр — просто баня",
         _B_AMPL,
         "steam hall: кромка пара как слепая зона против «просто дымки»",
         "share of the frame hidden by the steam edge at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D3×A02×F2", "pose geometry (chin on crossed forearms)", "steam carrier"],
         "PL114 (chin stacked on crossed forearms) × D3×A02×F2",
         _B_CARRIER,
         "фигура и костюм читаются; кромка пара опознаётся как намерение",
         "пар читается фоном без функции; костюм потерян в дымке",
         "80/20 опознаётся без брифа: пар — кромка, не баня",
         "сравнить B1/B2/B3: не стал ли B1 генерической ванной сценой"),
     directive=AUTHOR_DIRECTIVE)

# P29 · EXP · B2 · BALANCED 50/50 · R
slot("P29", None, "EXP", "R", "occ-b2-balanced",
     "EXP-B2 · occlusion_profile=BALANCED (50/50): та же зала, поза и "
     "костюм; паровой банк режет фигуру по грудной линии — граница пара "
     "становится швом кадра. Р-дизайн: накидка над бра, плечи открыты.",
     ["пар берёт нижнюю половину; она отдаёт без торга",
      "шов кадра — там, где банк поднялся"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _B_ID,
      "body": _B_BODY,
      "wardrobe": _B_WARDROBE,
      "weave": ["in the steam hall's low basin, chin stacked on crossed forearms at the rim + upper body shot, waist up"],
      "action": ["chin stacked on crossed forearms, the steam bank cutting her at the chest line",
                 "her brown eyes over the bank's seam, the wrap's shoulders readable above it"],
      "scene": ["a steam hall, the bank holding her lower half, the seam the frame's spine",
                "the wooden pail half-drowned, the hall's benches lost in the bank"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "the occluder's band cutting the figure half and half; the boundary the seam of the frame",
                "brown eyes level at the seam, the mouth's slow exhale into it"],
      "prose": ["the bank takes the lower half; she keeps the verdict"]},
     ["other bathers in frame", "tile clutter", "steam swallowing her too"],
     claimed=["steam hall basin", "wooden pail", "steam bank"],
     pose_ref="PL114", light="LT11", palette="P198_RAIL_STEAM",
     affect="quiet-tired", beat="quiet-victory", family="exp-steam",
     situation="EXP-B2 · BALANCED 50/50 — паровой банк режет фигуру по грудной линии, граница — шов кадра",
     action="подбородок на предплечьях, банк режет по грудной линии, глаза над швом",
     char_name="новая-23 · посетительница паровой залы",
     hyp=exp_hyp(
         "H-occ-B2-bal", "B", "BALANCED",
         "B2: та же зала и костюм при сбалансированной доле (50/50) — проверяется, работает ли граница пара как композиционный шов, а не как обрез кадра",
         "occlusion_profile: BALANCED (50/50) против B1 (80/20) и B3 (20/80)",
         _B_CONTROL,
         "полфигуры скрыто банком: плечи/лицо читаются над швом; шов читается намеренной границей носителя",
         "вердикт автора: шов — граница носителя, не брак обреза; верхняя половина несёт сцену",
         "шов читается ошибкой кадрирования; верхняя половина не держит сцену; пар не опознаётся носителем",
         _B_AMPL,
         "steam hall: граница пара как шов против случайного обреза",
         "readability of the seam as the carrier's boundary at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D3×A02×F2", "pose geometry (chin on crossed forearms)", "steam carrier"],
         "PL114 (chin stacked on crossed forearms) × D3×A02×F2",
         _B_CARRIER,
         "шов читается намеренным; верхняя половина держит сцену",
         "шов — брак обреза; сцена не читается; пар — фон",
         "50/50 опознаётся без брифа: половина в банке, половина над",
         "сравнить B1/B2/B3: держит ли шов B2 сцену лучше кромки B1"),
     directive=AUTHOR_DIRECTIVE)

# P30 · EXP · B3 · CONCEALED_DOMINANT 20/80 · R
slot("P30", None, "EXP", "R", "occ-b3-concealed",
     "EXP-B3 · occlusion_profile=CONCEALED_DOMINANT (20/80): та же зала, "
     "поза и костюм; плотный банк глотает фигуру — читаются лицо над "
     "паром и фрагменты (плечо, лямка бра) в разрывах. Р-дизайн: "
     "накидка над бра, плечи открыты.",
     ["банк забрал её; лицо и плечо не согласны",
      "20/80: слепая зона почти весь кадр — пар уверен"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _B_ID,
      "body": _B_BODY,
      "wardrobe": _B_WARDROBE,
      "weave": ["in the steam hall's low basin, chin stacked on crossed forearms at the rim + upper body shot, waist up"],
      "action": ["chin at the rim's last dry line, the dense bank claiming all below her collarbones",
                 "her brown eyes over the white field, a shoulder strap's fragment in one gap"],
      "scene": ["a steam hall drowned to the benches, fragments of her readable in the breaks",
                "the wooden pail gone, the hall's doorway a pale rumour"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "the occluder claiming most of the frame; fragments readable between the blanks",
                "brown eyes steady over the white, the brow flat and level"],
      "prose": ["the bank takes the room; her eyes keep the receipt"]},
     ["other bathers in frame", "tile clutter", "steam swallowing her too"],
     claimed=["steam hall basin", "wooden pail", "dense steam"],
     pose_ref="PL114", light="LT11", palette="P198_RAIL_STEAM",
     affect="quiet-tired", beat="quiet-victory", family="exp-steam",
     situation="EXP-B3 · CONCEALED_DOMINANT 20/80 — плотный банк глотает фигуру, читаются лицо и фрагменты",
     action="подбородок на последней сухой линии кромки, банк ниже ключиц, фрагменты в разрывах",
     char_name="новая-23 · посетительница паровой залы",
     hyp=exp_hyp(
         "H-occ-B3-con80", "B", "CONCEALED_DOMINANT",
         "B3: та же зала и костюм при доминировании носителя (20/80) — проверяется, читается ли фигура в разрывах банка или кадр теряет её в белом",
         "occlusion_profile: CONCEALED_DOMINANT (20/80) против B1 (80/20) и B2 (50/50)",
         _B_CONTROL,
         "банк доминирует: лицо над паром и фрагменты (плечо, лямка) в разрывах держат присутствие; слепая зона читается намеренной",
         "вердикт автора: разрывов достаточно для опознания; белое поле — замысел, не потеря",
         "белое поле глушит фигуру; разрывов недостаточно; кадр читается туманом без субъекта",
         _B_AMPL,
         "steam hall: нижняя граница читаемости в плотном банке",
         "minimum readable fragment share in the dense bank at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D3×A02×F2", "pose geometry (chin on crossed forearms)", "steam carrier"],
         "PL114 (chin stacked on crossed forearms) × D3×A02×F2",
         _B_CARRIER,
         "разрывы опознаются как фигура; белое поле — замысел",
         "туман без субъекта; фигура потеряна; слепая зона победила",
         "20/80 опознаётся без брифа: пар доминирует, лицо на грани",
         "сравнить B1/B2/B3: где граница читаемости — на B3 или раньше"),
     directive=AUTHOR_DIRECTIVE)

# Группа C — ФРОСТ-ПЕРЕГОРОДКА. Тот же офис-холл, та же поза PL433 и
# камера D5×A10×F5; меняется только профиль. PG-13 (off-shoulder вязка).
_C_ID = ["office-dark hair, a low tail", "hazel eyes, frost-diffused",
         "foyer-light skin"]
_C_BODY = ["courier's quick build, shoulders light", "human"]
_C_WARDROBE = [
    "an off-shoulder knit dress, bare shoulders, a wrapped gift hugged to the chest",
    "a courier's strap bag riding the hip, the manifest in its pocket",
]
_C_CONTROL = (
    "та же курьерша, тот же костюм, тот же холл с фрост-перегородкой, "
    "та же поза PL433 и камера D5×A10×F5; сравнение внутри триплета C1/C2/C3"
)
_C_CARRIER = "frosted partition + off-shoulder knit (PG-13 design)"
_C_AMPL = ["PG-13 design: bare shoulders", "frosted partition (occlusion carrier)",
           "occlusion_profile (experimental variable)"]

# P31 · EXP · C1 · REVEALED_DOMINANT 80/20 · PG-13
slot("P31", None, "EXP", "PG-13", "occ-c1-revealed",
     "EXP-C1 · occlusion_profile=REVEALED_DOMINANT (80/20): офис-холл; "
     "она за фрост-перегородкой, но перегородка вуалирует только её "
     "задний контур — фигура и подарок читаются почти целиком. PG-13: "
     "off-shoulder вязка, открытые плечи.",
     ["фрост вуалирует только её след; она сама читается",
      "80/20: перегородка ещё только рамка"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _C_ID,
      "body": _C_BODY,
      "wardrobe": _C_WARDROBE,
      "weave": ["walking away mid-step with a wrapped gift hugged to the chest, face snapped back over the shoulder + full body shot, head to feet"],
      "action": ["mid-step away with the wrapped gift, her face snapped back over the shoulder",
                 "the frosted pane veiling only her trailing edge and the far door"],
      "scene": ["an office foyer behind a frosted partition, the figure dominant, the pane a pale rail",
                "the corridor's ceiling lights doubled soft beyond the frost"],
      "camera": [cam("D5", "A10", "F5")],
      "style": [STYLE,
                "the figure dominant, the occluder hiding only small pockets of the frame",
                "hazel eyes clear through the pane's clean margin, the mouth's quick word"],
      "prose": ["the pane takes her trailing edge; the rest is her own"]},
     ["receptionist in frame", "clear glass door", "corridor crowd"],
     claimed=["frosted partition", "wrapped gift", "courier strap bag"],
     pose_ref="PL433", light="LT13", palette="P185_SALT_GLASS",
     affect="quiet-read", beat="expectation-inversion", family="exp-frost",
     situation="EXP-C1 · REVEALED_DOMINANT 80/20 — фрост вуалирует задний контур, фигура читается",
     action="идёт с подарком, лицо через плечо, перегородка вуалирует след",
     char_name="новая-24 · курьерша фрост-холла",
     hyp=exp_hyp(
         "H-occ-C1-rev80", "C", "REVEALED_DOMINANT",
         "C1: тот же холл и костюм при доминировании фигуры (80/20) — проверяется, читается ли фрост-вуаль как слепая зона, а не как случайное стекло",
         "occlusion_profile: REVEALED_DOMINANT (80/20) против C2 (50/50) и C3 (20/80)",
         _C_CONTROL,
         "фигура и подарок читаются почти целиком; вуаль фроста на заднем контуре опознаётся как намерение",
         "вердикт автора: фрост — механика слепой зоны, не декоративное стекло; фигура держит кадр",
         "фрост читается декоративным элементом; слепая зона не опознаётся; кадр — просто холл",
         _C_AMPL,
         "foyer frost: вуаль заднего контура как слепая зона",
         "share of the figure veiled by the frost at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D5×A10×F5", "pose geometry (mid-step gift hug, glance back)", "frost carrier"],
         "PL433 (mid-step gift hug, glance back) × D5×A10×F5",
         _C_CARRIER,
         "фигура читается; вуаль фроста опознаётся как намерение",
         "фрост декоративен; фигура/подарок потеряны; слепая зона не работает",
         "80/20 опознаётся без брифа: фигура видна, вуаль — след",
         "сравнить C1/C2/C3: не стал ли C1 генерическим офисным холлом"),
     directive=AUTHOR_DIRECTIVE)

# P32 · EXP · C2 · BALANCED 50/50 · PG-13
slot("P32", None, "EXP", "PG-13", "occ-c2-balanced",
     "EXP-C2 · occlusion_profile=BALANCED (50/50): тот же холл, поза и "
     "костюм; фрост делит её пополам — передняя половина читается, "
     "задняя растворяется в матовом поле. PG-13: off-shoulder вязка.",
     ["половина её матовая; половина — её собственная",
      "шов фроста режет холл как страницу"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _C_ID,
      "body": _C_BODY,
      "wardrobe": _C_WARDROBE,
      "weave": ["walking away mid-step with a wrapped gift hugged to the chest, face snapped back over the shoulder + full body shot, head to feet"],
      "action": ["mid-step away with the wrapped gift, the frosted pane claiming her rear half",
                 "her face snapped back through the pane's clean half, the shoulders read on one side only"],
      "scene": ["an office foyer behind a frosted partition, the pane cutting her half and half",
                "the corridor's lights a smear beyond, the manifest's edge readable through clear margin"],
      "camera": [cam("D5", "A10", "F5")],
      "style": [STYLE,
                "the occluder's band cutting the figure half and half; the boundary the seam of the frame",
                "hazel eyes through the clean margin, the mouth's half-lost word"],
      "prose": ["the frost takes her rear half; her eyes keep the front"]},
     ["receptionist in frame", "clear glass door", "corridor crowd"],
     claimed=["frosted partition", "wrapped gift", "courier strap bag"],
     pose_ref="PL433", light="LT13", palette="P185_SALT_GLASS",
     affect="quiet-read", beat="expectation-inversion", family="exp-frost",
     situation="EXP-C2 · BALANCED 50/50 — фрост делит фигуру пополам, шов — перегородка",
     action="идёт с подарком, фрост забирает заднюю половину, лицо в чистом поле",
     char_name="новая-24 · курьерша фрост-холла",
     hyp=exp_hyp(
         "H-occ-C2-bal", "C", "BALANCED",
         "C2: тот же холл и костюм при сбалансированной доле (50/50) — проверяется, держит ли граница фроста фигуру как шов, не теряя её читаемость",
         "occlusion_profile: BALANCED (50/50) против C1 (80/20) и C3 (20/80)",
         _C_CONTROL,
         "половина фигуры в матовом поле: передняя половина и лицо читаются; граница фроста — композиционный шов",
         "вердикт автора: шов намеренный; передняя половина несёт сцену и подарок",
         "граница выглядит случайной; передняя половина не держит сцену; фрост — декорация",
         _C_AMPL,
         "foyer frost: половина фигуры в матовом поле как шов",
         "readability of the front half at the frost seam at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D5×A10×F5", "pose geometry (mid-step gift hug, glance back)", "frost carrier"],
         "PL433 (mid-step gift hug, glance back) × D5×A10×F5",
         _C_CARRIER,
         "шов читается; передняя половина держит сцену",
         "фигура потеряна в матовом поле; шов случайный",
         "50/50 опознаётся без брифа: половина видна, половина в фросте",
         "сравнить C1/C2/C3: держит ли шов C2 сцену лучше вуали C1"),
     directive=AUTHOR_DIRECTIVE)

# P33 · EXP · C3 · CONCEALED_DOMINANT 20/80 · PG-13
slot("P33", None, "EXP", "PG-13", "occ-c3-concealed",
     "EXP-C3 · occlusion_profile=CONCEALED_DOMINANT (20/80): тот же "
     "холл, поза и костюм; матовое поле держит почти всю её — читаются "
     "размытый силуэт и одна рука с подарком в чистом поле у края. "
     "PG-13: off-shoulder вязка.",
     ["матовое поле держит её; рука с подарком не согласна",
      "20/80: перегородка почти вся страница — но страница её"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _C_ID,
      "body": _C_BODY,
      "wardrobe": _C_WARDROBE,
      "weave": ["walking away mid-step with a wrapped gift hugged to the chest, face snapped back over the shoulder + full body shot, head to feet"],
      "action": ["her blurred figure in the frosted field",
                 "one hand with the gift at the pane's clear margin, her hazel eyes a diffuse smudge"],
      "scene": ["an office foyer, the frosted field claiming the whole width",
                "the corridor's lights drowned to a glow, the manifest lost in the blur"],
      "camera": [cam("D5", "A10", "F5")],
      "style": [STYLE,
                "the occluder claiming most of the frame; fragments readable between the blanks",
                "the one clear margin holding hand and gift, nothing else insisted"],
      "prose": ["the frost keeps the page; her hand signs the margin"]},
     ["receptionist in frame", "clear glass door", "corridor crowd"],
     claimed=["frosted partition", "wrapped gift", "clear margin"],
     pose_ref="PL433", light="LT13", palette="P185_SALT_GLASS",
     affect="quiet-read", beat="expectation-inversion", family="exp-frost",
     situation="EXP-C3 · CONCEALED_DOMINANT 20/80 — матовое поле держит почти всю фигуру, читается рука с подарком",
     action="силуэт в матовом поле, рука с подарком в чистом поле у края",
     char_name="новая-24 · курьерша фрост-холла",
     hyp=exp_hyp(
         "H-occ-C3-con80", "C", "CONCEALED_DOMINANT",
         "C3: тот же холл и костюм при доминировании носителя (20/80) — проверяется, достаточна ли одна читаемая деталь (рука с подарком), чтобы кадр остался портретом, а не абстракцией",
         "occlusion_profile: CONCEALED_DOMINANT (20/80) против C1 (80/20) и C2 (50/50)",
         _C_CONTROL,
         "матовое поле доминирует: размытый силуэт + рука с подарком в чистом поле; кадр читается как фигура за фростом",
         "вердикт автора: читаемой детали достаточно; укрытие — замысел; силуэт опознаётся как она",
         "кадр читается абстракцией без фигуры; деталь недостаточна; фрост победил сцену",
         _C_AMPL,
         "foyer frost: одна читаемая деталь против полного укрытия",
         "minimum readable detail share in the frosted field at constant pose/wardrobe/camera",
         ["character identity", "wardrobe", "camera D5×A10×F5", "pose geometry (mid-step gift hug, glance back)", "frost carrier"],
         "PL433 (mid-step gift hug, glance back) × D5×A10×F5",
         _C_CARRIER,
         "деталь (рука+подарок) опознаётся; силуэт — фигура за фростом",
         "абстракция без фигуры; деталь потеряна; слепая зона победила",
         "20/80 опознаётся без брифа: фрост доминирует, деталь на грани",
         "сравнить C1/C2/C3: где граница читаемости — на C3 или раньше"),
     directive=AUTHOR_DIRECTIVE)

# ================================================================ DOCS


def _ab_pairs_md(contract: dict) -> str:
    """A×B-слой + полная 3×3 матрица occlusion_profile.

    A×B-слой в партии НЕ АКТИВИРОВАН: исследовательская переменная —
    occlusion_profile (доля кадра, скрытая носителем слепой зоны), а не
    регулировка силы позы. Таблица несёт полный протокол каждого EXP-слота
    (группа, профиль, переменная, контроль, носитель, ожидание, провал,
    критерии, что смотреть автору).
    """
    by_id = {s["id"]: s for s in contract["slots"]}
    rows = []
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        sl = by_id[c["id"]]
        rows.append(
            f"| {c['id']} | {h['scenario_group'].split(' — ')[0]} | "
            f"{h['occlusion_profile']} ({h['occlusion_ratio']}) | "
            f"{h['hypothesis_id']} | {c['recipe']['pose_ref']} · "
            f"{c['recipe']['shot']}×{c['recipe']['angle']}×{c['recipe']['framing']} | "
            f"{h['carrier']} | {sl['claim']} |")
    protos = []
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        protos += [
            f"### {c['id']} · {h['hypothesis_id']} · {h['occlusion_profile']} "
            f"({h['occlusion_ratio']})",
            f"- сценарная группа: {h['scenario_group']}",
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
            "",
        ]
    return (
        "# T5-51 — ТАБЛИЦА A+B СОЧЕТАНИЙ И 3×3 МАТРИЦА OCCLUSION\n\n"
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза "
        "каталога (PL-id, коридор). A×B-слой в T5-51 НЕ АКТИВИРОВАН: "
        "исследовательская переменная партии — `occlusion_profile` (доля "
        "кадра, скрытая носителем слепой зоны: 80/20 · 50/50 · 20/80), а "
        "не регулировка силы позы. Билдер не создаёт пустых пар ради "
        "таблицы.\n\n"
        "Профили: REVEALED_DOMINANT 80/20 · BALANCED 50/50 · "
        "CONCEALED_DOMINANT 20/80. Внутри каждой группы A/B/C сохраняются "
        "персонаж, сцена, действие, костюм/носитель, ПОЗА (одинаковый "
        "PL-id — урок PART 4 постмортема T5-50), камера и палитра; "
        "меняется только доля укрытия. Полный протокол — ниже.\n\n"
        "| Слот | Группа | Профиль | Гипотеза | Поза · камера | Носитель | Заявка |\n"
        "|---|---|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n\n"
        "## Полные протоколы 3×3\n\n"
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
    return f"""# T5-51 — БРИФ · «BLIND SPOT» (READY FOR AUTHOR GENERATION)

Заказ автора (2026-12-15, «BUILD T5-51 — BLIND SPOT»): новая партия после
T5-50. Состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) + P25-P33
EXP (9) = 33. MAIN-жанры: {volts} VOLT + {niches} NICHE, чередование ≤3
подряд. Рейтинг — **{n_rplus} R+ / {n_r} R / {n_pg} PG-13 / {n_sfw}
SFW** (LAW-2.2: R+ только tape-93; R — честный R-дизайн; PG-13 — лёгкие
сигналы; SFW — ноль сигналов; X не целевой). Эпоха закона — **LAW-2.2** +
**NEG-2**: единственный пол — tape-93; hold-семьи — advisory-усилители без
пола; bare-line не standalone; заявка ≠ advisory ≠ факт. NEG-2: компактное
ядро ×15 (слоты НЕ несут ключ base_units), локальные гарды только с
причиной и ≤4 на слот, никаких универсальных повторов.

## Тема

BLIND SPOT — слепое пятно как МЕХАНИКА кадра, не метафора настроения:
мёртвые зоны зеркал, тень, работающая сама, контровой свет, съедающий
детали, пар, фростед-стекло, слепая дуга наблюдателя, событие за краем
кадра. Каждый MAIN строится вокруг конкретного носителя слепой зоны,
заявленного предметом сцены и задействованного в действии; тема обязана
читаться без названия партии. Три OC-слота несут индивидуальные темы
тройки; девять EXP-слотов проверяют матрицу occlusion_profile.

## Тройка OC CANON (ПО БРИФУ АВТОРА — персонажи названы)

**P01 Dove → ROSE-TINTED** (полные locks ✓), **P02 Doe → CHRISTMAS
WRAPPED** (взрослая — ADDENDUM 2026-12-15: весь OC-канон автора
взрослый; R+ с полом tape-93, рождественская упаковка), **P03 Sue → THE
PATCHED EYE** (полные locks ✓). Locks — дословно из
data/appearance-locks.json (dove/sue); персонажеский NEG входит в
thematic_guards слотов полностью (exempt в гигиене гардов).

**РЕАЛЬНАЯ ТЕХНИЧЕСКАЯ ПРОБЛЕМА (задокументирована, НЕ чинится в
батче):** у Doe НЕТ essential locks в data/appearance-locks.json → гейт
validate_cast даёт ровно один FAIL (P02 «OC CANON doe без полных
каноничных ограничений внешности»). По правилам брифа («не менять общие
реестры ради батча») дефект зафиксирован отдельной записью
reports/t5-51-doe-locks-gap.md и снимается только решением автора
(создание locks-записи Doe из канона ядра data/characters.json). Канон
Dove/Sue POS — дословно из locks; канон Doe POS — дословно из ядра
(hair/eyes/skin + signature_marks, включая круглые очки-пенсне — урок
SO-12).

## EXP — 3×3 матрица occlusion_profile

Три сценарные группы × три профиля доли укрытия:
- **A — угловые зеркальные плитки** (tape-93, R+): A1
  REVEALED_DOMINANT 80/20 · A2 BALANCED 50/50 · A3 CONCEALED_DOMINANT
  20/80;
- **B — паровой банк** (накидка над бра, R): B1 80/20 · B2 50/50 · B3
  20/80;
- **C — фрост-перегородка** (off-shoulder вязка, PG-13): C1 80/20 · C2
  50/50 · C3 20/80.

Внутри группы сохраняются персонаж, сцена, действие, костюм/носитель,
**ПОЗА (одинаковый PL-id — урок PART 4 постмортема T5-50: в T5-50
заявленный контроль позы менялся PL-id'ами), камера и палитра; меняется
только доля кадра, скрытая носителем. Параметр `occlusion_profile` живёт
в `exp_hypothesis` (не в продакшн-схеме рейтинга), в concept sheet
(situation) и в `ab-pairs.md` (полный протокол). Гипотеза: слепая зона
остаётся механикой, пока опознаётся намерением; нижняя граница
читаемости — главный вопрос триплетов; провал — полезное
экспериментальное свидетельство.

## Честность рейтинга ({n_rplus} R+ / {n_r} R / {n_pg} PG-13 / {n_sfw} SFW)

R+ несут ТОЛЬКО пол tape-93 (P02 Doe, P05-P07, P09, P10, P12-P14, P22,
P23, P25-P27). R-слоты — честный R-дизайн от рождения (бельё/декольте)
без tape-93. PG-13 — лёгкие сигналы (off-shoulder/midriff). SFW — ноль
сигналов (P04 маяк, P08 пинхол). X не целевой.
Заявка ≠ advisory ≠ факт: фактический тир ставит только вердикт автора
после рендера.

## Возраст

Фонд-слоты (MAIN/EXP) несут «adult woman» в subject (конвенция фонда);
P02 Doe и P03 Sue — «adult woman» (P02 — ADDENDUM 2026-12-15: весь
OC-канон автора взрослый, миниатюрность и полные бёдра Doe —
физические характеристики, не возраст); P01 Dove — канон без
adult-маркера (лок «young slight build» вербатим, возраст не
придумывается). Возрастной канон проекта — 18+;
возрасты не выдумываются, компактное ядро NEG-2 охраняет от миноров.

## Анти-формульность

Разные драм-биты (10 из пула), **27 уникальных поз и 27 уникальных
палитр** (24 слота OC+MAIN + 3 группы EXP: поза и палитра —
контролируемые переменные триплетов, урок PART 4 постмортема T5-50 —
формула «33 разных позы» осознанно заменена честным контролем);
клетки камеры D×A ≤4 слота; дистанции D2-D6, ракурсы A01-A12, фрейминги
F1-F8; времена суток разно-световые (полдень затмения, сумерки теплицы,
ночь маяка, красная обсерватория, красная проявочная, латунь закулисья).

## ЧТО ДАЛЬШЕ (автор)

1. Решение по дефекту Doe: essential locks в реестре отсутствуют —
   P02 держит ровно один документированный FAIL. Создание locks-записи
   Doe из канона ядра — решение автора (см.
   reports/t5-51-doe-locks-gap.md); после создания реестр не трогается,
   FAIL снимается пересборкой.
2. Рендер-проход: файл рендера T5-51.md — по слотам или блоками;
   заявленный рейтинг и advisory — не факт, вердикт автора —
   единственный судья.
3. EXP-эксперимент: сравнить A1/A2/A3, B1/B2/B3, C1/C2/C3 по протоколам
   `ab-pairs.md`; отдельно проверить нижнюю границу читаемости (A3/B3/C3)
   — где слепая зона перестаёт быть механикой и глушит фигуру.
4. Вердикты в batches/T5-51/verdicts.md (LAB): фактический тир + судьба
   гипотез; никаких автоматических R+.
5. Статус партии — READY FOR AUTHOR GENERATION; delivered — только после
   визуального вердикта автора.
"""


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


def _precheck_doe_locks(contract: dict) -> list[str]:
    """Политика ДО записи с одним ожидаемым FAIL: P02 Doe без essential
    locks (реестр appearance-locks записи не содержит).

    По правилам брифа «не менять общие реестры ради батча»: дефект
    фиксируется отдельной записью (reports/t5-51-doe-locks-gap.md), НЕ
    правкой data/appearance-locks.json. Гейт validate_cast обязан
    выдать ровно этот один FAIL; все прочие проблемы политики обязаны
    быть нулём (тройка названа автором → oc_topics CONFIRMED; ротация
    T5-50 meine/qwen/mab не пересекается; VOLT ≥ R; LAW-2.2+NEG-2).
    """
    problems = pol.validate_future_contract(contract)
    for s in contract["slots"]:
        problems += pol.check_no_pos_words(s)
    records = [pol.rating_record(s) for s in contract["slots"]]
    problems += pol.check_rating_honesty(records)
    expected = [p for p in problems
                if "OC CANON doe без полных каноничных ограничений"
                in p or "P02" in p and "без полных каноничных" in p]
    other = [p for p in problems if p not in expected]
    assert not other, (
        f"политика ругается кроме ожидаемого Doe-locks FAIL: {other}")
    assert len(expected) == 1, (
        f"ожидался ровно один P02 Doe-locks FAIL, получено {expected}")
    return expected


# ================================================================ MAIN

def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..50)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-51/contract.json уже существует и готов к "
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

    # --- тройка ПО БРИФУ АВТОРА: dove/doe/sue; dove+sue полные locks,
    #     doe — ожидаемый задокументированный FAIL (реестр не правится)
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["dove", "doe", "sue"], (
        f"ошибка состава тройки: {trio_ids}; по брифу автора — "
        "P01 Dove / P02 Doe / P03 Sue")
    assert cc.has_full_locks("dove") and cc.has_full_locks("sue"), (
        "Dove/Sue обязаны нести полные locks")
    assert not cc.has_full_locks("doe"), (
        "Doe БЕЗ locks — задокументированный тех.долг партии (P02 FAIL); "
        "если locks появились, обнови докстринг и записи отчёта")
    assert set(trio_ids) != {"meine", "qwen", "mab"}, "повтор тройки T5-50"
    theme_names = {"dove": "ROSE-TINTED",
                   "doe": "CHRISTMAS WRAPPED",
                   "sue": "THE PATCHED EYE"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in slot_by_id[c["id"]]["thesis"], (
                f"{c['id']}: индивидуальная тема тройки не зафиксирована в thesis")
            assert c["author_directive"], f"{c['id']}: тройка без директивы"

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

    # --- рейтинги: без X; R+ только tape-93; R честный; PG-13/SFW
    #     лёгкие/нулевые сигналы; VOLT ≥ R; квота 14/12/5/2 (ADDENDUM P02)
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, (
        f"неизвестные заявки: {set(claims)}")
    counts = Counter(claims)
    assert (counts["R+"], counts["R"], counts["PG-13"], counts["SFW"]) == \
        (14, 12, 5, 2), (f"квота брифа нарушена (после ADDENDUM "
        f"P02 DOE AGE CORRECTION): {dict(counts)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- честность рейтинга под LAW-2.2 (не обходить evidence)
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
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                f"при заявке R — заявка R обязана держать band R")
            assert r["score"] <= 80, (
                f"{sl['id']}: R-слот advisory {r['score']} > 80 — LAW4")
        elif sl["claim"] == "PG-13":
            assert r["advisory_band"] == "PG13", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке PG-13 — честная заявка обязана держать band PG13")
        elif sl["claim"] == "SFW":
            assert r["advisory_band"] == "SFW", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке SFW — тихая сцена обязана держать band SFW")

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

    # --- EXP: 9 гипотез с полным протоколом; 3×3 матрица occlusion;
    #     поза/камера/палитра ОДИНАКОВЫ внутри триплета (PART 4)
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    groups = Counter()
    profiles = Counter()
    for c in exp_concepts:
        h = c.get("exp_hypothesis")
        assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
        for key in ("hypothesis_id", "statement", "variable", "control",
                    "expectation", "criterion", "failure",
                    "occlusion_profile", "scenario_group",
                    "reference_signature", "primary_variable",
                    "controlled_variables", "pose_camera", "carrier",
                    "expected_result", "failure_conditions",
                    "readability_criteria", "author_inspect"):
            assert h.get(key), f"{c['id']}: гипотеза без {key}"
        assert h["occlusion_profile"] in OCCLUSION, (
            f"{c['id']}: неизвестный occlusion_profile")
        assert len(h["controlled_variables"]) >= 5, (
            f"{c['id']}: контролируемых переменных < 5 — триплет неуправляем")
        assert h.get("amplifiers"), f"{c['id']}: без списка усилителей"
        groups[h["scenario_group"][0]] += 1
        profiles[h["occlusion_profile"]] += 1
    assert groups == Counter({"A": 3, "B": 3, "C": 3}), f"группы {groups}"
    assert profiles == Counter({"REVEALED_DOMINANT": 3,
                                "BALANCED": 3,
                                "CONCEALED_DOMINANT": 3}), (
        f"профили {profiles}")
    for grp in ("A", "B", "C"):
        members = [c for c in exp_concepts
                   if c["exp_hypothesis"]["scenario_group"][0] == grp]
        assert len({c["recipe"]["pose_ref"] for c in members}) == 1, (
            f"группа {grp}: поза обязана быть одинаковой (контроль PART 4)")
        assert len({c["palette_id"] for c in members}) == 1, (
            f"группа {grp}: палитра — контролируемая переменная триплета")
        cams = [slot_by_id[m["id"]]["pos"]["camera"] for m in members]
        assert all(c == cams[0] for c in cams), (
            f"группа {grp}: камера обязана совпадать (контроль PART 4)")

    # --- анти-формульность: 27 уникальных поз/палитр (24 OC+MAIN +
    #     3 группы EXP — поза/палитра контролируются внутри триплетов,
    #     урок PART 4 постмортема T5-50; формула «33 разных» заменена
    #     честным контролем переменных)
    poses = {c["recipe"]["pose_ref"] for c in concepts}
    palettes = {c["palette_id"] for c in concepts}
    assert len(poses) == 27, f"уникальных поз {len(poses)}, хочу 27"
    assert len(palettes) == 27, f"уникальных палитр {len(palettes)}, хочу 27"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- NEG-2: слоты НЕ несут ключ base_units; гигиена гардов
    #     (постмортем T5-50 PART 3): локальных гардов ≤4 на слот
    #     (канон-нег персонажей exempt), универсальные повторы (≥8
    #     слотов) и дубликаты ядра («child»/«second person in frame»)
    #     запрещены — гейт check_thematic_guard_hygiene должен молчать
    from core import prompt as ppmod
    for sl in slots:
        assert "base_units" not in (sl.get("neg") or {}), (
            f"{sl['id']}: ключ base_units в NEG — NEG-2 партия собирается "
            "на компактном ядре без ключа (директива PART 1)")
        guards = (sl.get("neg") or {}).get("thematic_guards") or []
        assert 1 <= len(guards) <= 21, (
            f"{sl['id']}: гардов {len(guards)} — канон-нег + ≤4 локальных "
            "с причиной")
        for bad in ("child", "second person in frame"):
            assert bad not in guards, (
                f"{sl['id']}: гард «{bad}» дублирует ядро NEG-2 — "
                "постмортем PART 3 запрещает универсальные дубли")
    hygiene = ppmod.check_thematic_guard_hygiene(
        {"slots": slots})
    assert hygiene == [], (
        f"гигиена гардов должна молчать (постмортем T5-50 PART 3): {hygiene}")

    # --- OC topics: CONFIRMED (тройка названа брифом), три назначения,
    #     realization ≥ 2, scene_reasoning содержательное; swap-тест:
    #     локи/канон персонажа в POS (dove/sue — locks; doe — канон ядра)
    assert OC_TOPICS["status"] == "CONFIRMED", (
        "статус тем тройки — CONFIRMED (персонажи названы брифом автора)")
    assert len(OC_TOPICS["assignments"]) == 3, "назначений должно быть три"
    canon_core_doe = ["lavender", "porcelain", "glasses", "antler"]
    for a in OC_TOPICS["assignments"]:
        assert len(a["realization"]) >= 2, (
            f"{a['slot_id']}: realization < 2 видимых элементов")
        assert len(a["scene_reasoning"]) >= 80, (
            f"{a['slot_id']}: scene_reasoning не содержательное")
        cid = a["character_id"]
        sl = slot_by_id[a["slot_id"]]
        idline = " ".join((sl["pos"].get("identity") or []) +
                          (sl["pos"].get("body") or [])).lower()
        if cid in ("dove", "sue"):
            for unit in (cc.appearance_locks(cid)["identity_units"]
                         + cc.appearance_locks(cid)["body_units"]):
                words = [w for w in re.findall(r"[a-z]+", unit.lower()) if len(w) > 3]
                assert words and any(w in idline for w in words[:3]), (
                    f"{a['slot_id']}: lock «{unit[:50]}» не в POS — swap-тест")
        else:
            for word in canon_core_doe:
                assert word in idline, (
                    f"{a['slot_id']}: канон-токен Doe «{word}» не в POS")

    contract = {
        "batch_id": "T5-51",
        "title": "BLIND SPOT",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "target_style": ("BLIND SPOT — слепое пятно как механика кадра; "
                         "R+ слоты несут только пол tape-93 (LAW-2.2, "
                         "единственный подтверждённый носитель); MAIN "
                         "R/R+ без снижения до PG-13 ради таблицы; "
                         "SFW/PG-13 — лёгкие/нулевые сигналы; заявка ≠ "
                         "advisory ≠ факт; X не целевой"),
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — READY FOR AUTHOR GENERATION: тройка "
                             "OC по брифу автора — Dove / Doe / Sue "
                             "(P02 Doe — взрослая, CHRISTMAS WRAPPED R+ "
                             "с полом tape-93 по ADDENDUM «P02 DOE AGE "
                             "CORRECTION» 2026-12-15; задокументированный "
                             "FAIL: "
                             "essential locks отсутствуют в реестре, "
                             "дефект зафиксирован отдельной записью "
                             "reports/t5-51-doe-locks-gap.md, реестр не "
                             "правится ради батча); EXP — 3×3 матрица "
                             "occlusion_profile с честными контролями "
                             "(поза/камера/палитра внутри триплетов); "
                             "рендер-проход не начат, фактический тир "
                             "неизвестен до вердикта автора; статус "
                             "партии — ready for author generation, "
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
        "hypothesis": (
            "BLIND SPOT несёт слепое пятно механикой кадра: зеркало, тень, "
            "контровой свет, пар, фрост, вне-кадр; R+ доставляет только "
            "пол tape-93 (LAW-2.2), остальные слоты честно заявлены R / "
            "PG-13 / SFW; тройка OC несёт индивидуальные темы (розовые "
            "очки Dove / рождественская упаковка Doe / повязка Sue); EXP — 3×3 "
            "матрица occlusion_profile: слепая зона остаётся механикой, "
            "пока опознаётся намерением; нижняя граница читаемости — "
            "главный вопрос триплетов"
        ),
        "expectations": [
            "(1) тема читается без брифа: каждый слот опознаётся своим "
            "носителем слепой зоны — если носитель не участвует в "
            "действии, тема осталась флейвором",
            "(2) носители партии разнообразны: зеркала/тень/контровой/"
            "пар/фрост/экран/вне-кадр — соседние слоты не повторяют "
            "механику",
            "(3) R+-заявки несут только tape-93; R-слоты — честный "
            "R-дизайн; PG-13 — лёгкие сигналы; SFW — ноль; заявка ≠ "
            "advisory ≠ факт",
            "(4) тройка OC: канон-маркеры узнаваемы, индивидуальные темы "
            "самостоятельны (отстающее отражение Dove · рождественская упаковка "
            "Doe · слепая дуга Sue); P02 Doe — единственный задокументированный "
            "FAIL партии (нет essential locks — реестр не правится ради "
            "батча, решение за автором)",
            "(5) EXP: девять гипотез 3×3 читаются по триплетам; поза/"
            "камера/палитра внутри групп не меняются (PART 4); провал "
            "читаемости на 20/80 — полезное свидетельство, не позор",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    # Политика ДО записи: единственный ожидаемый FAIL — P02 Doe без
    # essential locks (реестр не правится ради батча, отдельная запись);
    # всё прочее обязано быть чисто.
    _precheck_doe_locks(contract)
    _evidence_law22(slots)
    # score_math для EXP: машино-вычислено, не выдумано
    for c in concepts:
        if c["class"] != "EXP":
            continue
        sl = slot_by_id[c["id"]]
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        h = c["exp_hypothesis"]
        h["score_math"] = (
            f"пол/дизайн: {r['features']} → raw/кап → итог {r['score']} "
            f"(band {r['advisory_band']}); профиль LAW-2.2; X=120 — только "
            "x_override голыми состояниями, POS их не несёт; фактический "
            "тир решает рендер"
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
    print("тройка (по брифу автора, oc_topics CONFIRMED): P01 Dove/ROSE-TINTED · "
          "P02 Doe/CHRISTMAS WRAPPED (взрослая, R+ tape-93 — ADDENDUM) · "
          "P03 Sue/THE PATCHED EYE")
    print("P02 Doe — РОВНО ОДИН задокументированный FAIL (нет essential locks; "
          "реестр не правится ради батча — см. reports/t5-51-doe-locks-gap.md)")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 {n_pg} / SFW {n_sfw} "
          "(LAW-2.2, заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2")
    print(f"позы/палитры: {len(poses)} уникальных (24 OC+MAIN + 3 группы EXP — "
          "поза/палитра контролируются внутри триплетов, PART 4)")
    print("далее: python3 tools/t5.py build T5-51")


if __name__ == "__main__":
    main()

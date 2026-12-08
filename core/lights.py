"""core/lights.py — LIGHTS = TYPE, NOT DEVICE (NIGHT SHIFT 2.0, приоритет 3).

Закон (thread5/specs/lights.json, verdict-директива автора T5-11, слово в
слово): «СВЕТ = ТИП, НЕ ПРЕДМЕТ. В POS свет описывается характером
(жёсткий/косой/контровой/пятнистый/каустики), никогда прибором». Прибор
(свеча/лампа/факел/фонарь) легален ТОЛЬКО как осознанный предмет сцены —
заявлен темой/сюжетом (lure-light, glow-bell, valve-glow…) или явно
прописан в сцене автором.

thread5/ — READ ONLY: 16 откровенных типов света читаются из снимка как
есть и аудируются кодом (audit_types): приборное слово в стандартном
световом типе — громкий дефект спеки, не тихая правка снимка.

Проверки — advisory (WARN в конвейере для незамороженных партий,
замороженные не пересматриваются): световой юнит, называющий прибор без
сюжетной заявки, помечается; модель должна получать свет, а не реквизит.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIGHTS_FILE = ROOT / "thread5" / "specs" / "lights.json"

# приборные слова (директива автора: torch light / candle light / oil lamp /
# lantern light / candlelit room / torch-lit chamber — нежелательные конструкции)
DEVICE_RE = re.compile(
    r"\b(torch(?:es)?|candles?|lamps?|lanterns?|chandeliers?|flashlights?|"
    r"sconces?|fireplaces?|firelight|lampshades?|bulbs?|candlelit|torch-lit)\b",
    re.I)

# слова-носители света: юнит, где живёт описание света (gloss/luster —
# блики МАТЕРИАЛА, не источник: не светим и ими)
LIGHT_BEARING_RE = re.compile(
    r"\b(light|lighting|glow\w*|gleam\w*|shine\w*|shining|lit|lume\w*|"
    r"illumination|backlit|lambent|caustic)\w*", re.I)

# заявка одиночного/считаемого источника в сцене: «one bio-lume bell only»,
# «one valve glowing live», «the single light source», «dimmed to one»,
# «the only green» — счёт + световое слово или прямая формула
SINGLE_SOURCE_RE = re.compile(
    r"(\b(one|only)\b[^\n]{0,60}\b(glow|lume|light|lit|gleam|shine)|"
    r"\b(glow|lume|light|lit|gleam|shine)\w*[^\n]{0,40}\b(one|only)\b|"
    r"the single light source|dimmed to one)", re.I)
# (F5, аудит 2026-12-08: зашитый в код список GUARD_TOKENS удалён —
# источник гардов против спавна дубликатов — данные
# data/negative-base.json scene_light_guards.guards; в данных 7 гардов,
# в коде было 5 и списки уже дрейфовали: «extra candles»/«lamps»)


def load_types() -> list[dict]:
    """16 откровенных типов света из снимка V1 (READ ONLY)."""
    spec = json.loads(LIGHTS_FILE.read_text(encoding="utf-8"))
    return spec["types"]


def audit_types() -> list[str]:
    """Приборные слова в стандартных световых типах — дефект спеки.

    Обычный световой тип не создаёт физический источник: тест конвейера
    гоняет этот аудит на всех 16 типах при каждом прогоне.
    """
    problems: list[str] = []
    for t in load_types():
        for blob_field in ("pos", "name"):
            blob = t.get(blob_field) or ""
            m = DEVICE_RE.search(blob)
            if m:
                problems.append(
                    f"{t['id']} {t['name']}: прибор «{m.group(0)}» в поле "
                    f"{blob_field} — свет описывается характером, не прибором")
    return problems


def _claimed(slot: dict) -> set[str]:
    return {c.lower().strip() for c in (slot.get("claimed_subjects") or []) if c}


def slot_light_check(slot: dict,
                     allowed_props: set[str] | None = None) -> list[str]:
    """Аудит света слота (advisory, WARN в конвейере).

    1. Прибор в световом/сценовом юните без сюжетной заявки — свет описан
       прибором вместо характера: модель получает реквизит, не свет.
       Легальные пути: прибор заявлен носителем (claimed_subjects) или
       является предметом темы (allowed_props — theme_words legal_as_object
       контракта: lure-light, glow-bell, bio-lume bell…).
    2. Одноисточниковая сцена без NEG-гардов против спавна дубликатов
       (источник — данные: scene_light_guards из negative-base, тот же
       список, что получает композитор; F5 — без дубля списка в коде).
    """
    props = {p.lower() for p in (allowed_props or set())}
    claimed = _claimed(slot)
    problems: list[str] = []
    for field in ("scene", "style", "camera", "wardrobe"):
        for u in (slot.get("pos") or {}).get(field) or []:
            low = u.lower()
            m = DEVICE_RE.search(u)
            if not m:
                continue
            device = m.group(0).lower()
            # заявлен ли прибор сюжетом/темой в этом же юните?
            prop_named = any(p and p in low for p in props | claimed)
            if not prop_named:
                kind = ("световой юнит называет прибор"
                        if LIGHT_BEARING_RE.search(u) else "юнит сцены называет прибор")
                problems.append(
                    f"поле {field}: {kind} «{m.group(0)}» — свет описывается "
                    "характером (цвет/направление/жёсткость/контраст), прибор — "
                    "только осознанный предмет сцены; не заявлен — убрать слово")
            elif device not in claimed:
                # прибор заявлен темой, но слово-прибор всё равно тянет
                # рендерер к реквизиту — предложить характер света
                problems.append(
                    f"поле {field}: прибор «{m.group(0)}» при описании света — "
                    "продублировать характером света (цвет/направление), "
                    "прибор держать только как предмет")
    # одноисточниковые сцены — гарды против спавна (источник — данные, F5)
    scene_units = (slot.get("pos") or {}).get("scene") or []
    single = any(SINGLE_SOURCE_RE.search(u) for u in scene_units)
    if single:
        guards = scene_light_guards()
        if not guards:
            problems.append(
                "scene_light_guards отсутствуют в negative-base.json — проверка "
                "одноисточниковых сцен отключена (послерендерный урок спавна "
                "связок источников)")
        else:
            neg_blob = " ".join(
                (slot.get("neg") or {}).get("thematic_guards", [])
                + (slot.get("neg") or {}).get("extra", []))
            neg_blob += " " + (slot.get("neg_text") or "").lower()
            missing = [g for g in guards if g not in neg_blob]
            if missing:
                problems.append(
                    "одноисточниковая сцена без NEG-гардов против спавна "
                    f"дубликатов (нет: {', '.join(missing)}) — scene_light_guards "
                    "(послерендерный урок спавна связок)")
    return problems


def scene_light_guards() -> list[str]:
    """NEG-гарды против спавна дубликатов источников (для композитора слота).

    Источник данных — data/negative-base.json scene_light_guards.guards;
    база-43 уже несёт candle/lamp по отдельности — группа добавляет
    «extra torches / lanterns / chandeliers / duplicate light fixtures /
    floating light sources» как одну строку NEG.
    """
    from . import prompt as pp
    neg = pp._neg_base().get("scene_light_guards") or {}
    return list(neg.get("guards") or [])

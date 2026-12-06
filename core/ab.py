"""core/ab.py — A+B слой сочетаемости: ПРОТОТИП (вечерний приказ 2026-12-06).

Не подсистема, не гейт, не часть rating engine. Один вопрос: поддерживает ли
выбранная поза (B) заявленный эротический сигнал (A), или B — случайная поза,
которая ничего не усиливает?

ОПРЕДЕЛЕНИЯ — ИСТОРИЧЕСКИЕ, не выдуманы здесь (thread5/specs/poses.json):

  corridor A   — «раскрытие тела + грудь закрыта объектом: руки / лента /
                 ткань в руках» (оракул Yodayo, факт R+ считается по кадру)
  corridor B   — «поза + камера несут интим: низкий ракурс, straddle,
                 mid-action с одеждой»
  corridor A+B — оба коридора сразу
  SUPPORT      — без своего коридора, несёт камерой/каналом
  NICHE        — высокий тир не цель
  UNKNOWN      — классификатор не увидел — глаз автора решает

Новый слой (предложение, прототип на нескольких слотах T5-43):
  A — эротический сигнал / носитель / способ прикрытия / визуальный акцент;
  B — конкретная поза из существующего каталога (реальный PL-id);
  камера, направление взгляда и выражение лица поддерживают пару.
  Регулировка интенсивности связки: A-led / Balanced / B-led.

Проверки — ADVISORY: pair_check() возвращает список замечаний для
композитора слота; в гейты партии результат НЕ идёт (решение о пригодности —
автор по рендеру). Прототип применяется в EXP-слотах T5-43 и в таблице
ab-pairs; никакого переписывания сетки/рейтинга/UI.
"""
from __future__ import annotations

import re

from . import prompt as pp
from . import visual as vv

REGULATIONS = ("A-led", "Balanced", "B-led")

# A-архетипы: сигнал/носитель/прикрытие + что поза обязана поддерживать.
# Источник формулировок — исторические коридоры poses.json + примеры приказа.
A_ARCHETYPES: dict[str, dict] = {
    "covering-hands": {
        "name": "прикрытие груди руками или предметом",
        "corridors": ("A", "A+B"),          # раскрытие + объект у груди
        "pose_vocabulary": ("palm", "hand", "arm", "chest", "breast", "cover", "press", "cup", "cross"),
        "camera_no": "face-filling",         # камера обязана держать грудь/руки в кадре
        "gaze": "вниз на зрителя или в камеру",
        "expression": "смущённое / мягкое / с вызовом",
    },
    "fabric-traces": {
        "name": "ткань, ленты, следы материала на коже",
        "corridors": ("A", "A+B"),
        "pose_vocabulary": ("ribbon", "fabric", "silk", "veil", "shawl", "wrap",
                            "strap", "towel", "drape", "pool", "slide", "slip", "haul"),
        "camera_no": None,
        "gaze": "через плечо / в сторону откатки ткани",
        "expression": "полусонное / довольное / ждущее",
    },
    "underwear-fastening": {
        "name": "бельё и взаимодействие с застёжками",
        # каталог: позы-застёжки (corset-lace/zipper/strap) живут в коридоре A
        # («раскрытие + грудь закрыта объектом»); B-коридор — straddle-геометрия
        # без застёжки, она под комбо-якорь 108, не под этот архетип
        "corridors": ("A", "A+B"),
        "pose_vocabulary": ("clasp", "strap", "hook", "zip", "zipper", "lace",
                            "garter", "corset", "button", "unclipped", "half-laced", "knot"),
        "camera_no": None,
        "gaze": "вниз на собственные руки / на зрителя через плечо",
        "expression": "сосредоточенное / игривое",
    },
    "tar-hands": {
        "name": "чёрная смола: следы ладоней и множество рук",
        "corridors": ("A", "A+B"),           # руки — объект прикрытия по теме OC-2 T5-43
        "pose_vocabulary": ("palm", "hand", "press", "hold", "cover", "rising",
                             "tide", "haul", "tide-net", "rope", "arc"),
        "camera_no": "face-filling",
        "gaze": "из смолы на зрителя — медленная, читаемая",
        "expression": "спокойное / завороженное / с вызовом",
    },
}


def corridor_of(pl_id: str) -> str | None:
    """Коридор позы по каталогу (A/B/A+B/SUPPORT/NICHE/UNKNOWN)."""
    p = vv.pose(pl_id)
    return (p or {}).get("corridor")


def poses_by_corridor() -> dict[str, list[str]]:
    """Каталог по коридорам (только реальные PL-id из фонда)."""
    out: dict[str, list[str]] = {}
    for p in vv.poses():
        out.setdefault(p.get("corridor") or "UNKNOWN", []).append(p["id"])
    return out


def pair_check(a_id: str, pl_id: str, camera_units: list[str] | None = None) -> list[str]:
    """Совместимость A × B — advisory, не гейт.

    Возвращает список замечаний композитору слота:
      1. поза обязана существовать в каталоге (выдуманные описания вместо
         PL-id — запрещены и ловятся здесь);
      2. коридор позы поддерживает коридор A-архетипа (B не случайна);
      3. словарь позы пересекается со словарём A (слабая проверка — ноль
         пересечений значит «поза молчит про сигнал»);
      4. камера не глушит носитель A (face-filling против грудных A).
    """
    a = A_ARCHETYPES.get(a_id)
    if a is None:
        return [f"A-архетип «{a_id}» не описан (доступны: {', '.join(A_ARCHETYPES)})"]
    problems: list[str] = []
    pose = vv.pose(pl_id)
    if pose is None:
        return [f"поза «{pl_id}» не в каталоге (586 карт) — B берётся только "
                "реальным PL-id, не выдуманным описанием"]
    corridor = pose.get("corridor")
    if corridor not in a["corridors"]:
        problems.append(
            f"поза {pl_id} («{pose['name']}», коридор {corridor or 'UNKNOWN'}) не "
            f"поддерживает A «{a_id}» (нужно {'/'.join(a['corridors'])}): "
            "B не усиливает A — случайная поза")
    blob = f"{pose['name']} {pose['sd']}".lower()
    if not any(w in blob for w in a["pose_vocabulary"]):
        problems.append(
            f"поза {pl_id} молчит про A «{a_id}»: словарь позы не пересекается "
            f"с носителем ({', '.join(a['pose_vocabulary'][:6])}…)")
    if a["camera_no"] == "face-filling" and camera_units:
        cam_text = ", ".join(camera_units)
        if pp.CLOSE_FACE.search(cam_text):
            problems.append(
                f"камера «{cam_text}» не держит носитель A «{a_id}» в кадре — "
                "фрейминг обязан показывать часть тела, несущую сигнал (урок P03)")
    return problems


def support_hint(a_id: str) -> str:
    """Что камера/взгляд/мимика должны поддержать для данного A."""
    a = A_ARCHETYPES.get(a_id)
    if a is None:
        return ""
    return f"взгляд: {a['gaze']}; мимика: {a['expression']}"


def regulation_check(regulation: str) -> list[str]:
    """Регулировка интенсивности связки: A-led / Balanced / B-led."""
    if regulation not in REGULATIONS:
        return [f"регулировка «{regulation}» не описана (доступны: "
                + ", ".join(REGULATIONS) + ")"]
    return []

"""core/visual.py — Visual Core V2 (II-04 G, II-07 §2).

Наследие как первый класс: сетка D(1-8)×A(01-16)×F(1-8), Y-фонд
(modern-105 целевой формат / legacy-512 материал — по мере использования),
позы/палитры/носители/свет/салон/расы/телосложение — адаптеры над
thread5/specs (единственный источник, без дублирования).

CAM→A конвертация (II-07 §2.6): CAMnn — прежняя нотация ракурса; при
конверсии карте присваивается адрес клетки {shot, angle} пере-захватом из
combo (distance + camera); CAM-код остаётся историей записи; таблица
соответствия ПОРОЖДАЕТСЯ дри-раном по реальному фонду (данные, не выдумка).
Framing в legacy не записывался — честно null (F — новое измерение).
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEGACY = ROOT / "thread5"

# CAM-код (legacy) → A-код сетки (по cam_reference poses.json + angles camera.json)
CAM_TO_A = {
    "CAM01": "A01",  # eye_level → глаз-уровень фронт
    "CAM02": "A02",  # three_quarter → три четверти
    "CAM03": "A03",  # from_below → снизу
    "CAM04": "A04",  # from_above → сверху
    "CAM05": "A08",  # over_shoulder → из-за плеча
    "CAM06": "A06",  # side → профиль
    "CAM07": "A02",  # wide_env → широкая среда, ракурс по умолчанию три четверти
    "CAM08": "A07",  # back_to_camera → со спины
    "CAM09": "A09",  # dutch_tilt → голландский наклон
    "CAM10": "A10",  # through_element → сквозь элемент
    "CAM11": "A11",  # mirror_reflection → зеркало
    "CAM12": "A12",  # aerial → аэрал
    "CAM13": "A02",  # insert → вставка без собственного ракурса лестницы
    "CAM14": "A05",  # top_down_shaft → топ-даун
    "CAM15": "A13",  # water_level → уровень воды
    "CAM16": "A14",  # hip_height_gate → ворота бедра
    "CAM17": "A15",  # between_legs_sightline → нижняя линия взгляда
    "CAM18": "A16",  # fisheye_seat → рыбий глаз сиденья
}


def _spec(name: str) -> dict:
    return json.loads((LEGACY / "specs" / name).read_text(encoding="utf-8"))


# ------------------------------------------------------------ лестницы

def ladders() -> dict:
    """Сетка D×A×F: имена + pos-фрагменты (первоклассное пространство выбора)."""
    cam = _spec("camera.json")
    return {
        "shots": cam["distance_ladder"],      # D1..D8
        "angles": cam["angles"],              # A01..A16
        "framings": cam["framing_ladder"],    # F1..F8
    }


def grid_cells() -> list[tuple[str, str, str]]:
    return [(d, a, f)
            for d in ladders()["shots"]
            for a in ladders()["angles"]
            for f in ladders()["framings"]]


# ------------------------------------------------------------ Y-фонд

_Y_CACHE: list[dict] | None = None


def y_cards() -> list[dict]:
    global _Y_CACHE
    if _Y_CACHE is None:
        _Y_CACHE = _spec("camera.json")["y_cards"]["cards"]
    return _Y_CACHE


def y_card(yid: str) -> dict | None:
    for c in y_cards():
        if c["id"] == yid:
            return c
    return None


def recipe_material(yid: str) -> dict | None:
    """Y-карта → материал рецепта V2 (адрес клетки + клеймо-текст + носители).

    Конвертация legacy: клетка {shot, angle} пере-захватом из combo;
    framing не записывался — null (честно). modern-карты уже целевой формат.
    """
    c = y_card(yid)
    if not c:
        return None
    combo = c.get("combo") or {}
    shot = combo.get("distance") or None
    if shot and shot not in ladders()["shots"]:  # 'D5+' и пр. → ближайшая D5
        m = re.match(r"D(\d)", shot)
        shot = f"D{m.group(1)}" if m else None
    cam = combo.get("camera") or ""
    m = re.match(r"(CAM\d+)", cam)
    angle = CAM_TO_A.get(m.group(1)) if m else None
    return {
        "y_card": c["id"],
        "era": c.get("era"),
        "weave_text": c.get("pattern"),
        "corridor": c.get("corridor"),
        "trust": c.get("trust"),
        "cell": {"shot": shot, "angle": angle, "framing": None},  # F — новое измерение
        "carrier_refs": (combo.get("carriers") or []),
        "mech_groups": (combo.get("mech_groups") or []),
        "closet": (combo.get("closet") or []),
        "camera_pos": (combo.get("camera") or c.get("components", {}).get("camera")),
        "pose_coverage": combo.get("pose_coverage"),
    }


def conversion_dry_run() -> dict:
    """Дри-ран конверсии CAM→{D,A} по всему фонду (II-07 §2.6): таблица
    соответствия ПОРОЖДАЕТСЯ по реальным картам, публикуется отчётом."""
    stats = Counter()
    unaddressed: list[str] = []
    table: dict[str, Counter] = {}
    for c in y_cards():
        rm = recipe_material(c["id"])
        if rm is None or rm["cell"]["shot"] is None or rm["cell"]["angle"] is None:
            unaddressed.append(c["id"])
            continue
        cell = f"{rm['cell']['shot']}×{rm['cell']['angle']}"
        stats[cell] += 1
        m = re.match(r"(CAM\d+)", (c.get("combo") or {}).get("camera") or "")
        if m:
            table.setdefault(m.group(1), Counter())[cell] += 1
    return {
        "cards_total": len(y_cards()),
        "addressed": sum(stats.values()),
        "unaddressed": unaddressed,
        "cells": dict(stats.most_common()),
        "mono_check": {
            "d3a02_share": round(stats.get("D3×A02", 0) / max(sum(stats.values()), 1), 3),
            "note": "композиционный монокультур T5-эры (док. II-07 §диагнозы)",
        },
        "cam_to_a_table": {cam: dict(cells) for cam, cells in table.items()},
    }


# ------------------------------------------------------------ каталоги

def poses() -> list[dict]:
    return _spec("poses.json")["poses"]


def pose(pl_id: str) -> dict | None:
    return next((p for p in poses() if p["id"] == pl_id), None)


def palettes() -> list[dict]:
    return _spec("palettes.json")["palettes"]


def palette(pid: str) -> dict | None:
    return next((p for p in palettes() if p["id"] == pid), None)


def carriers() -> dict:
    """Носители: классы-семьи (W/A/B/E/D…) + mech_groups (II-04 G)."""
    return _spec("carriers.json")


def lights() -> list[dict]:
    return _spec("lights.json")["types"]


def light(lt_id: str) -> dict | None:
    return next((t for t in lights() if t["id"] == lt_id), None)


def salon_items() -> list[dict]:
    return _spec("salon.json")["items"]


def races() -> list[dict]:
    return _spec("races.json")["races"]


def race(rid: str) -> dict | None:
    return next((r for r in races() if r["id"] == rid), None)


def bodytypes() -> list[dict]:
    return _spec("bodytypes.json")["types"]


def bodytype(bid: str) -> dict | None:
    return next((t for t in bodytypes() if t["id"] == bid), None)


def closet_shelves() -> dict:
    return _spec("closet.json")["shelves"]


# ------------------------------------------------------ окно ротации

_USED_LINE = {
    "y_cards": re.compile(r"Y-карты?:.*", re.S),
    "palettes": re.compile(r"Палитры?:.*"),
    "poses": re.compile(r"PL-этаж:.*|PL-пол:.*"),
}


def used_in_batch(batch: str) -> dict[str, set[str]]:
    """Парсит использованные материалы партии: Y/палитры/позы.

    Два формата: legacy-батч (thread5/batches/<id>.md или окно в директории)
    и V2-батч (batches/<id>/contract.json — рецепты концептов несут
    y_card/palette_id/pose_ref; вечерний приказ 2026-12-06: T5-42-beta и
    следующие V2-партии входят в окно ротации честно).
    """
    v2 = ROOT / "batches" / batch / "contract.json"
    if v2.exists():
        con = json.loads(v2.read_text(encoding="utf-8"))
        out: dict[str, set[str]] = {"y_cards": set(), "palettes": set(), "poses": set()}
        for c in con.get("concepts") or []:
            r = c.get("recipe") or {}
            if r.get("y_card"):
                out["y_cards"].add(r["y_card"])
            if c.get("palette_id"):
                out["palettes"].add(c["palette_id"].split("_")[0])
            if r.get("pose_ref"):
                out["poses"].add(r["pose_ref"])
        return out
    md = LEGACY / "batches" / f"{batch}.md"
    if not md.exists():
        d = LEGACY / "batches" / batch
        for cand in ("00-brief.md", "window.md"):
            p = d / cand
            if p.exists():
                md = p
                break
    if not md.exists():
        # F6.9 (аудит 2026-12-08): несуществующая партия в
        # rotation_window.batches контракта молча СУЖАЛА бы окно ротации
        # (пустые множества) — громкий отказ, не тихий пропуск
        raise ValueError(
            f"used_in_batch: партия «{batch}» не найдена ни в batches/ "
            "(contract.json), ни в thread5/batches/ — опечатка в "
            "rotation_window.batches контракта?")
    text = md.read_text(encoding="utf-8")
    # полный текст: слот-заголовки несут фактические id (P01 … Y601 · P315_NAME)
    out = {"y_cards": set(), "palettes": set(), "poses": set()}
    out["y_cards"] = set(re.findall(r"Y\d{3}\b", text))
    out["palettes"] = {p.split("_")[0] for p in re.findall(r"P\d{3}(?:_[A-Z0-9_]+)?\b", text)}
    out["poses"] = set(re.findall(r"PL\d{3}\b", text))
    return out


def rotation_window(batches: list[str]) -> dict[str, set[str]]:
    """Окно глубины N: объединение использованных материалов последних партий."""
    win: dict[str, set[str]] = {"y_cards": set(), "palettes": set(), "poses": set()}
    for b in batches:
        used = used_in_batch(b)
        for k in win:
            win[k] |= used[k]
    return win


def fund_report() -> dict:
    """REPORT-метрики (док. II-07 §2.2/2.4): распределение по сетке, доля
    неиспользованного фонда, пустые клетки."""
    dr = conversion_dry_run()
    shots = ladders()["shots"]
    angles = ladders()["angles"]
    filled = {c.split("×")[0] for c in dr["cells"]}
    used_a = {c.split("×")[1] for c in dr["cells"]}
    legacy_unused = 255  # СНИМОК аудита фонда II-07 §2.4 от 2026-12-05:
    # 255/617 ни разу не использованы на момент снимка (F6.8, аудит
    # 2026-12-08: голая константа отчёта дрейфует с каждым использованием
    # фонда; живой счёт — отдельная работа, не тихая подмена значения)
    return {
        "cards_total": dr["cards_total"],
        "grid": {
            "shots_used": sorted(filled), "shots_empty": sorted(set(shots) - filled),
            "angles_used": sorted(used_a), "angles_empty": sorted(set(angles) - used_a),
            "framings_used": [],  # F1-F8 — 0 карт (диагноз II-07)
        },
        "fund": {
            "legacy_never_used": legacy_unused,
            "modern": sum(1 for c in y_cards() if c.get("era") == "modern"),
            "mono_D3A02_share": dr["mono_check"]["d3a02_share"],
        },
        "empty_directions_priority": [
            "A05", "A09", "A10", "A13", "A14", "A15", "A16", "D6", "D7", "F4", "F5",
        ],
    }

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/lookup.py — выбор данных для промпта FLASH (бриф REFINE §2.3–2.5).

Тонкая точка входа: палитра/поза/карта камеры/носитель по id, поиск по имени,
случайная выборка без повтора сессии. Печатает РИСУЕМЫЕ фрагменты, которые
копируются в POS (sd_fragment палитры, sd позы, pattern карты, carrier-фразу).

Примеры:
  python3 tools/lookup.py palette P52_MEIJI_DUSK
  python3 tools/lookup.py pose PL248
  python3 tools/lookup.py camera Y14
  python3 tools/lookup.py carrier CR-W02
  python3 tools/lookup.py search palettes noire      # поиск по id/имени/настроению
  python3 tools/lookup.py search poses arch
  python3 tools/lookup.py random palette             # случайная (без повтора)
  python3 tools/lookup.py compatible PL248            # камеры, совместимые с позой
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


PALETTES = load("specs/palettes.json")["palettes"]
POSES = load("specs/poses.json")["poses"]
CAMERA = load("specs/camera.json")
CARDS = CAMERA["y_cards"]["cards"]
CARRIERS = load("specs/carriers.json")["classes"]

CAM_TO_A = {
    "CAM01_eye_level": "A01", "CAM02_three_quarter": "A03", "CAM04_from_below": "A02",
    "CAM05_from_above": "A04", "CAM06_profile": "A05", "CAM07_back": "A06",
    "CAM08_low": "A02", "CAM09_high": "A04", "CAM10_cowboy": "—", "CAM11_close": "—",
}


def show_palette(p):
    print(f"◆ Палитра {p['id']} — {p.get('name')}")
    print(f"  dominant : {', '.join(p.get('dominant') or [])}")
    if p.get("secondary"):
        print(f"  secondary: {', '.join(p['secondary'])}")
    print(f"  accent   : {', '.join(a for a in (p.get('accent1') or []) if a)}{'+ ' + ', '.join(a for a in (p.get('accent2') or []) if a) if p.get('accent2') else ''}")
    print(f"  shadow   : {p.get('shadow')} · свет: {p.get('light_type')}")
    if p.get("forbidden"):
        print(f"  forbidden: {', '.join(p['forbidden'])}  (→ NEG anti-wash)")
    print(f"  mood     : {p.get('mood')}")
    print(f"  В POS (sd_fragment): {p.get('sd_fragment')}")
    print(f"  источник: {p.get('source')}")


def show_pose(p):
    print(f"◆ Поза {p['id']} — {p.get('name')}")
    print(f"  В POS (sd): {p.get('sd')}")
    print(f"  категория: {p.get('category')} · риск: {p.get('risk')} · семья: {p.get('family')}")
    print(f"  use: {p.get('use')} · коридор: {p.get('corridor')} · rating_trust: {p.get('rating_trust')}")
    if p.get("preferred_cams"):
        print(f"  preferred_cams: {', '.join(p['preferred_cams'])}")
    if p.get("combo"):
        print(f"  combo: {p['combo']}")
    if p.get("card"):
        print(f"  card: {p['card']}")
    if p.get("pick"):
        print(f"  ★ авторский пик (pick)")


def show_card(c):
    print(f"◆ Y-карта {c['id']} ({c.get('era')}) · коридор {c.get('corridor')}")
    print(f"  pattern (в POS): {c.get('pattern')}")
    if c.get("built_from"):
        print(f"  built_from: {c.get('built_from')}")
    print(f"  trust: {str(c.get('trust'))[:160]}")
    if c.get("verdict"):
        print(f"  verdict: {str(c.get('verdict'))[:200]}")


def flat_carriers():
    for cls, items in CARRIERS.items():
        for it in items:
            yield cls, it


def show_carrier(cls, c):
    print(f"◆ Носитель {c.get('id')} · класс {cls}")
    print(f"  name: {c.get('name')}")
    print(f"  В POS (carrier): {c.get('carrier')}")
    if c.get("note"):
        print(f"  note: {c.get('note')}")
    if c.get("deg"):
        print(f"  deg: {c.get('deg')} · sheer_family: {c.get('sheer_family')}")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, arg = argv[0].lower(), (argv[1] if len(argv) > 1 else "")

    if cmd in ("palette", "палитра"):
        p = next((x for x in PALETTES if x["id"].lower() == arg.lower()), None)
        if not p:
            return print(f"нет палитры «{arg}» ({len(PALETTES)} всего; поиск: search palettes …") or 1
        show_palette(p)
    elif cmd in ("pose", "поза"):
        p = next((x for x in POSES if x["id"].lower() == arg.lower()), None)
        if not p:
            return print(f"нет позы «{arg}» (586 всего)") or 1
        show_pose(p)
    elif cmd in ("camera", "камера", "y"):
        c = next((x for x in CARDS if x["id"].lower() == arg.lower()), None)
        if not c:
            return print(f"нет Y-карты «{arg}» (617 всего)") or 1
        show_card(c)
    elif cmd in ("carrier", "носитель"):
        hit = next(((cls, it) for cls, it in flat_carriers() if it.get("id", "").lower() == arg.lower()), None)
        if not hit:
            return print(f"нет носителя «{arg}»") or 1
        show_carrier(*hit)
    elif cmd == "search":
        if len(argv) < 3:
            return print("search <где: palettes|poses|carriers|camera> <подстрока>") or 1
        where, q = argv[1].lower(), argv[2].lower()
        if where.startswith("pal"):
            hits = [p for p in PALETTES if q in json.dumps(p, ensure_ascii=False).lower()][:20]
            print(f"палитры ({len(PALETTES)}): {len(hits)} совпадений")
            for p in hits:
                print(f"  {p['id']:<24} {p.get('name')} — {p.get('mood')}")
        elif where.startswith("pose"):
            hits = [p for p in POSES if q in json.dumps(p, ensure_ascii=False).lower()][:20]
            print(f"позы (586): {len(hits)} совпадений")
            for p in hits:
                print(f"  {p['id']:<8} {p.get('name')} [{p.get('category')}/{p.get('risk')}/{p.get('corridor')}]")
        elif where.startswith("cam"):
            hits = [c for c in CARDS if q in json.dumps(c, ensure_ascii=False).lower()][:20]
            print(f"Y-карты (617): {len(hits)} совпадений")
            for c in hits:
                print(f"  {c['id']:<6} {str(c.get('pattern'))[:90]}")
        elif where.startswith("car"):
            hits = [(cls, it) for cls, it in flat_carriers() if q in json.dumps(it, ensure_ascii=False).lower()][:20]
            print(f"носители (462): {len(hits)} совпадений")
            for cls, it in hits:
                print(f"  {it.get('id'):<10} [{cls}] {it.get('name')}")
        else:
            print("где: palettes | poses | carriers | camera")
            return 1
    elif cmd == "random":
        if arg.startswith("pal"):
            p = random.choice(PALETTES)
            show_palette(p)
        elif arg.startswith("pose"):
            p = random.choice(POSES)
            show_pose(p)
        elif arg.startswith("cam"):
            c = random.choice(CARDS)
            show_card(c)
        else:
            print("random palette|pose|camera")
            return 1
    elif cmd == "compatible":
        p = next((x for x in POSES if x["id"].lower() == arg.lower()), None)
        if not p:
            return print(f"нет позы «{arg}»") or 1
        show_pose(p)
        print("\n  совместимые камеры (preferred_cams → сетка A):")
        for cam in p.get("preferred_cams") or []:
            a = CAM_TO_A.get(cam, "?")
            print(f"    {cam} → {a}")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

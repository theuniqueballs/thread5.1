#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_cast_cards.py — CAST CARDS (директива ILON §4, 2026-12-17).

Нормальная система персонажей вместо свалки текстовых шаблонов: строит
data/cast/character-cards.json — СТРУКТУРИРОВАННЫЕ карточки с визуальной
иерархией для UI «Персонажи» (Control Room).

ЕДИНЫЙ ИСТОЧНИК ИСТИНЫ И РАЗДЕЛЕНИЕ СЛОЁВ (директива §4, без дублей
в четырёх местах):
  OC CANON (неизменяемое)      → data/characters.json appearance/persona
                                  (ядро, авторское);
  CHARACTER MEMORY (рабочая)    → history/usage/verdict_refs/render_receipts
                                  того же ядра + участие в партиях
                                  (batches/*/contract.json сканируется);
  APPEARANCE LOCKS (машина)     → data/appearance-locks.json (ссылка-сводка,
                                  юниты не копируются);
  RELATIONSHIPS (структура)     → characters.json relations (только
                                  author-confirmed);
  SPECIES                        → data/species.json (id решается из
                                  kin_race канона — данные не дублируются).

Карточка — ПРОИЗВОДНЫЙ реестр (проекция для UI): перегенерация
идемпотентна; новые OC не создаются; несовершеннолетние не создаются
(закон проекта). Каждая карточка:
  id/name/aliases/kind/status/adult · species {id,name,gold} ·
  appearance {hair,eyes,skin,build,signature_marks} · persona ·
  locks {full, identity/body counts, critical_lock, neg_guards count} ·
  relations · memory {batches, so_orders, render_receipts, verdict_refs,
  usage_notes} · one_line (визитка) · tariff/element (origin).

Запуск: python3 tools/build_cast_cards.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import characters as cc      # noqa: E402
from core import species as sp          # noqa: E402

CORE = json.loads((ROOT / "data" / "characters.json").read_text(encoding="utf-8"))
OUT = ROOT / "data" / "cast" / "character-cards.json"


def batch_participation() -> dict[str, list[str]]:
    """Участие персонажей в партиях V2 (contracts сканируются, не память)."""
    part: dict[str, list[str]] = {}
    for bdir in sorted((ROOT / "batches").iterdir()):
        cfile = bdir / "contract.json"
        if not cfile.exists():
            continue
        try:
            con = json.loads(cfile.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for s in con.get("slots") or []:
            cid = s.get("character_id")
            if cid:
                part.setdefault(cid, []).append(con.get("batch_id", bdir.name))
    return {cid: sorted(set(b)) for cid, b in part.items()}


def so_orders() -> dict[str, list[str]]:
    """Заказы SO у персонажей (special-roster истории ядра)."""
    out: dict[str, list[str]] = {}
    for c in CORE["characters"]:
        for order in (c.get("history") or {}).get("orders") or []:
            out.setdefault(c["id"], []).append(str(order))
    return out


def one_line(c: dict, species_name: str | None) -> str:
    a = c.get("appearance") or {}
    if a.get("signature_marks"):
        first = a["signature_marks"][0]
        return (species_name + " · " if species_name else "") + str(first)[:140]
    if a.get("hair"):
        return (species_name + " · " if species_name else "") + str(a["hair"])[:140]
    return str(c.get("kind", "")) + " " + str(c.get("status", ""))


def build_card(c: dict, part: dict, so: dict) -> dict:
    cid = c["id"]
    cs = sp.character_species(cid)
    species = None
    if cs and cs["race"]:
        r = cs["race"]
        species = {
            "id": cs["id"], "name": r["name"],
            "gold": r["status"] == "gold",
            "pos_tags": (r.get("pos_tags") or [])[:4],
            "wardrobe_hook": r.get("wardrobe_hook"),
            "light_hook": r.get("light_hook"),
        }
    a = c.get("appearance") or {}
    lk = cc.appearance_locks(cid)
    h = c.get("history") or {}
    card = {
        # ---- OC CANON (неизменяемое ядро — источник истины characters.json)
        "id": cid,
        "name": c.get("name"),
        "aliases": c.get("aliases") or [],
        "kind": c.get("kind"),
        "status": c.get("status"),
        "adult": c.get("adult"),
        "origin": {
            "tarot": (c.get("origin") or {}).get("tarot"),
            "element": (c.get("origin") or {}).get("element"),
            "zodiac": (c.get("origin") or {}).get("zodiac"),
            "franchise": (c.get("origin") or {}).get("franchise"),
            "note": (c.get("origin") or {}).get("note"),
        },
        "species": species,   # решено из kin_race канона; None = человек/без расы
        "appearance": {
            "hair": a.get("hair"),
            "eyes": a.get("eyes"),
            "skin": a.get("skin"),
            "build": a.get("build"),
            "signature_marks": [str(m) for m in (a.get("signature_marks") or [])][:6],
            "wardrobe": a.get("wardrobe"),
            "wardrobe_policy": a.get("wardrobe_policy"),
        },
        "persona": {
            "emotional_register": (c.get("persona") or {}).get("emotional_register")
            if isinstance(c.get("persona"), dict) else None,
        },
        # ---- APPEARANCE LOCKS (машина — appearance-locks.json, сводка-ссылка)
        "locks": {
            "full": lk is not None,
            "identity_units": len(lk["identity_units"]) if lk else 0,
            "body_units": len(lk["body_units"]) if lk else 0,
            "neg_guards": len(lk["neg_guards"]) if lk else 0,
            "critical_lock": (lk or {}).get("critical_lock"),
            "source": "data/appearance-locks.json" if lk else None,
        },
        # ---- RELATIONSHIPS (структура; только author-confirmed)
        "relations": [
            {"target": r.get("target_id"), "type": r.get("type"),
             "confirmed": r.get("confirmed")}
            for r in c.get("relations") or []
        ],
        # ---- CHARACTER MEMORY (рабочая память)
        "memory": {
            "batches": part.get(cid, []),
            "so_orders": so.get(cid, []),
            "render_receipts": [str(x) for x in (h.get("render_receipts") or [])][:6],
            "verdict_refs": [str(x) for x in (h.get("verdict_refs") or [])][:6],
            "usage_notes": (c.get("usage") or {}).get("notes"),
            "origin_research": h.get("origin_research"),
            "pos_policy": (c.get("usage") or {}).get("pos_policy"),
        },
        "one_line": one_line(c, species["name"] if species else None),
    }
    return card


def main() -> int:
    part = batch_participation()
    so = so_orders()
    cards = [build_card(c, part, so) for c in CORE["characters"]]

    kinds = Counter(c["kind"] for c in cards)
    with_species = sum(1 for c in cards if c["species"])
    with_locks = sum(1 for c in cards if c["locks"]["full"])
    with_relations = sum(1 for c in cards if c["relations"])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "version": "2026-12-17",
        "born": "директива ILON §4 (CHARACTER MEMORY AND OC CANON — "
                "ПЕРЕСТРОИТЬ НОРМАЛЬНО): структурированные карточки вместо "
                "свалки текстовых шаблонов",
        "source": {
            "core": "data/characters.json (единая точка истины: OC CANON + "
                    "MEMORY + RELATIONSHIONS)",
            "locks": "data/appearance-locks.json (machine-применяемые локи)",
            "species": "data/species.json (раса решается из kin_race канона)",
            "batches": "batches/*/contract.json (участие — скан, не память)",
            "derived": "реестр ПРОИЗВОДНЫЙ: перегенерация идемпотентна; "
                       "новые OC/несовершеннолетние НЕ создаются (законы "
                       "проекта); карточка — проекция для UI, не второй "
                       "источник данных",
        },
        "counts": {
            "total": len(cards),
            "kinds": dict(kinds),
            "with_species": with_species,
            "with_full_locks": with_locks,
            "with_relations": with_relations,
        },
        "characters": cards,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"cast cards: {len(cards)} персонажей · {dict(kinds)}")
    print(f"species: {with_species} · full locks: {with_locks} · "
          f"relations: {with_relations}")
    print("записано data/cast/character-cards.json (производный реестр)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

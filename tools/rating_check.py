#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/rating_check.py — NOAH §IV: advisory-проверка заявленного рейтинга ДО рендера.

Только stdlib. Читает `specs/rating-recipes.json` (tiers + neg_law) и готовые
POS/NEG батча. **Не присваивает рейтинг и не блокирует**: вердикт — автор по
рендеру (docs/RATING-RUBRIC.md §5). Задача инструмента — до рендера показать
слоты, где заявка R/R+ не подкреплена носителем/камерой/NEG-гигиеной, чтобы
не тратить слот и рендер на сломанную заявку.

Что проверяется (по рубрике RATING-RUBRIC §2/§4 и приказу автора):
  1. R/R+ — в POS есть камера/кадр, показывающий носитель заявки (рубрика §2.2);
  2. R+ — в POS есть tier-сигнал из `tiers.RPLUS.signals`/`signals_hard`;
  3. X — в POS есть X-признак из `tiers.X.signals`;
  4. NEG несёт возрастной пол (страховка) и anti-wash (Five Locks);
  5. FACE-слот NEG несёт стиль-пару `3d face, realistic facial structure`;
  6. `neg_law` (приказ автора 2026-10-12): banned-термины в NEG PG-13/R/R+-слотов;
  7. POS не несёт отрицаний (грамматика FLASH: заявка живёт в POS).

Выход — всегда 0 (advisory); 1 — только если файл не читается.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECIPES = ROOT / "specs" / "rating-recipes.json"

RATINGS = ("SFW", "PG-13", "R", "R+", "X", "XXX")

# камера/кадр: слово должно стоять в POS, иначе носитель заявки в кадр не попадает
CAM_WORDS = (
    "close-up", "close up", "close shot", "cowboy shot", "upper body",
    "full body", "upper-body", "from above", "from below", "from side",
    "dutch angle", "low angle", "high angle", "eye-level", "chest-level",
    "medium shot", "wide shot", "headshot", "portrait", "profile view",
    "pov", "three-quarter", "over-the-shoulder", "over the shoulder",
)
# пол возраста: объединение канонов (NEG-BASE §1 + data/negative-base.json)
AGE_WORDS = (
    "child", "loli", "underage", "young girl", "shota",
    "immature body", "oversized head",
)
ANTIWASH_WORDS = ("washed-out", "washed out", "faded colors", "low contrast")

POS_NEGATION_RE = re.compile(r"\b(no|not|without|never|none)\b", re.I)

# Позитивные «голый подслой»-утверждения — санкционированная NEG-BASE §3 форма
# («bare-under позитивом»: рендерер рисует подслой поверх NEG-лока, поэтому POS
# ОБЯЗАН нести позитивное утверждение). Их вынимаем до скана отрицаний, иначе
# инструмент ругается на канон.
SANCTIONED_BARE_UNDER = (
    "no bra", "no underlayer", "no underwear", "no strap lines", "no straps",
    "nothing underneath", "braless", "no sleeve", "no sleeves",
    "reading as dust not cloth", "not cloth", "without color", "no color",
    "with no folds", "no folds",
)

SLOT_HEAD = re.compile(r"^(?:#{1,4}\s*)?(P\d{1,3}|F\d{2}-\d{2})\s*[—–-]\s*(.*)$")
META_TAIL = re.compile(r"\(([^()]*)\)\s*$")


def load_recipes() -> dict:
    return json.loads(RECIPES.read_text(encoding="utf-8"))


def tier_terms(recipes: dict) -> dict:
    tiers = recipes.get("tiers") or {}

    def low(vals) -> list[str]:
        return [str(v).lower() for v in (vals or [])]

    return {
        "r": low(tiers.get("R", {}).get("signals")),
        "rplus": (low(tiers.get("RPLUS", {}).get("signals"))
                  + low(tiers.get("RPLUS", {}).get("signals_hard"))),
        "x": low(tiers.get("X", {}).get("signals")),
        "banned": low((recipes.get("neg_law") or {}).get("banned_terms")),
    }


def parse_batch(text: str) -> list[dict]:
    """Слоты батча: id, meta, заявленный рейтинг, POS, NEG (как у preflight)."""
    slots: list[dict] = []
    cur: dict | None = None
    field: str | None = None
    for raw in text.splitlines():
        t = raw.strip()
        m = SLOT_HEAD.match(t)
        if m and not (cur and field and t.lower().startswith(("pos:", "neg:"))):
            cur = {"id": m.group(1), "meta": "", "rating": None, "pos": "", "neg": ""}
            mm = META_TAIL.search(t)
            if mm:
                cur["meta"] = mm.group(1)
                for part in cur["meta"].split("·"):
                    p = part.strip()
                    if p in RATINGS:
                        cur["rating"] = p
            slots.append(cur)
            field = None
            continue
        fm = re.match(r"^[-*]?\s*(POS|NEG):\s*(.*)$", t)
        if fm and cur is not None:
            field = fm.group(1).lower()
            cur[field] = fm.group(2).strip()
            continue
        if field and t and cur is not None:
            cur[field] = (cur[field] + " " + t).strip()
    return slots


def check_slot(slot: dict, terms: dict) -> list[str]:
    issues: list[str] = []
    rating = slot.get("rating")
    pos_l = slot.get("pos", "").lower()
    neg_l = slot.get("neg", "").lower()
    if not pos_l:
        issues.append("POS пуст")
    if not neg_l:
        issues.append("NEG пуст")
    if not any(a in neg_l for a in AGE_WORDS):
        issues.append("NEG без возрастного пола (child/loli/underage/young girl/shota)")
    if not any(a in neg_l for a in ANTIWASH_WORDS):
        issues.append("NEG без anti-wash (washed-out, faded colors, low contrast)")
    meta = slot.get("meta", "")
    if "FACE:" in meta and "FACE:off" not in meta:
        if "3d face" not in neg_l or "realistic facial structure" not in neg_l:
            issues.append("FACE-слот: в NEG нет стиль-пары «3d face, realistic facial structure»")
    pos_scan = pos_l
    for ok_phrase in SANCTIONED_BARE_UNDER:
        pos_scan = pos_scan.replace(ok_phrase, " ")
    if POS_NEGATION_RE.search(pos_scan):
        issues.append("POS несёт отрицание (no/not/without/never/none) вне санкционированных bare-under-форм — грамматика FLASH: заявка живёт в POS")
    if rating in ("R", "R+"):
        if not any(c in pos_l for c in CAM_WORDS):
            issues.append("R/R+: в POS нет камеры/кадра — носитель заявки в кадр не попадает")
        hits = [b for b in terms["banned"]
                if re.search(r"\b" + re.escape(b) + r"\b", neg_l)]
        if hits:
            issues.append("neg_law: banned-термин в NEG — " + ", ".join(hits))
    elif rating == "PG-13":
        hits = [b for b in terms["banned"]
                if re.search(r"\b" + re.escape(b) + r"\b", neg_l)]
        if hits:
            issues.append("neg_law: banned-термин в NEG — " + ", ".join(hits))
    if rating == "R+":
        if not any(s in pos_l for s in terms["rplus"]):
            issues.append("R+: в POS нет tier-сигнала (signals/signals_hard) — заявка не подкреплена носителем")
    if rating == "X":
        if not any(s in pos_l for s in terms["x"]):
            issues.append("X: в POS нет X-признака (tiers.X.signals)")
    return issues


def check_batch(path: Path, terms: dict) -> dict:
    slots = parse_batch(path.read_text(encoding="utf-8"))
    rows = []
    for s in slots:
        rows.append({
            "id": s["id"],
            "rating": s.get("rating"),
            "issues": check_slot(s, terms),
        })
    return {
        "batch": path.name[:-3],
        "slots": len(slots),
        "flagged": [r for r in rows if r["issues"]],
        "rows": rows,
    }


def batch_paths(argv: list[str]) -> list[Path]:
    if argv:
        return [Path(a) if Path(a).is_absolute() else ROOT / a for a in argv]
    return sorted(p for p in (ROOT / "batches").glob("FLASH-*.md")
                  if "PROVENANCE" not in p.name)


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = list(sys.argv[1:] if argv is None else argv)
    if not RECIPES.is_file():
        print(f"нет файла {RECIPES.relative_to(ROOT)} — словари рейтингов не читаются")
        return 1
    terms = tier_terms(load_recipes())
    print("── THREAD5.1 FLASH rating check (advisory, NOAH §IV)")
    print("   не присваивает рейтинг и не блокирует: вердикт — автор по рендеру")
    total_flagged = 0
    totals: dict[str, int] = {}
    for path in batch_paths(args):
        if not path.is_file():
            print(f"  нет файла {path}")
            return 1
        rep = check_batch(path, terms)
        total_flagged += len(rep["flagged"])
        print(f"\n[{rep['batch']}] слотов {rep['slots']} · с замечаниями {len(rep['flagged'])}")
        for r in rep["flagged"]:
            print(f"  {r['id']} ({r['rating'] or '?'}): " + "; ".join(r["issues"]))
            for iss in r["issues"]:
                key = iss.split(":")[0].split(" — ")[0]
                totals[key] = totals.get(key, 0) + 1
    print(f"\nИтого слотов с замечаниями: {total_flagged}")
    for k, v in sorted(totals.items(), key=lambda kv: -kv[1]):
        print(f"  {k}: {v}")
    print("Advisory: замечание ≠ сломанный слот и ≠ отказ рейтинга; решение за автором.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

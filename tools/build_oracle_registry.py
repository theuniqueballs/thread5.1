#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_oracle_registry.py — Oracle-реестры (директива ILON §2, 2026-12-17).

Строит машиночитаемые реестры R+ EROTIC ORACLE из исследовательских глав
research/rplus-erotic-oracle/ (README — не источник; парсятся РЕАЛЬНЫЕ
файлы глав):

  data/rplus-calibration/combos.json         — 50 сценических рецептов C01–C50
                                                (06-combinations-FULL-SPECS.md
                                                + PART2.md) — ОТДЕЛЬНЫЙ реестр
                                                рецептов, не смешивается с
                                                техниками (решение автора);
  data/rplus-calibration/fet-directions.json  — 50 FET-направлений
                                                (05-FETISH-CATALOG.md);
  data/rplus-calibration/oracle-seeds.json    — 60 сцен-сидов S01–S60
                                                (08-prompt-example-library.md).

Происхождение сохраняется (source в каждом файле). Перезапись идемпотентна
(регенерация из исходников глав). Пороги/полы/полосы закона не трогаются —
реестры суть данные advisory-уровня. Fragments (177) уже публикуюется
исследованием как completion/fragments.json — копия НЕ делается: UI читает
единый файл исследования (см. run_ui.sh симлинк).

Запуск: python3 tools/build_oracle_registry.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESEARCH = ROOT / "research" / "rplus-erotic-oracle"
OUT_DIR = ROOT / "data" / "rplus-calibration"


# ------------------------------------------------------------------ combos

COMBO_KEYS = [
    "Tier target", "Idea / context", "Techniques / carriers",
    "Erotic intent", "Readability", "Conflicts", "Typical failure",
    "Fix", "Variants", "Provenance",
    # Постмортем T5-53 (директива «R+ ASSEMBLY HARDENING» 2026-12-18, §3/
    # §7.3): атрибуция object-carrier-гвардов C12/C13/C24/C40 — главы
    # FULL-SPECS (+PART2) несут строки гвардов, реестр их наследует
    "Postmortem 2026-12-18",
]


def parse_combos() -> list[dict]:
    """C01–C50 из двух частей FULL-SPECS: заголовок + поля «**Key:** value»."""
    combos: list[dict] = []
    for fname in ("completion/06-combinations-FULL-SPECS.md",
                  "completion/06-combinations-FULL-SPECS-PART2.md"):
        text = (RESEARCH / fname).read_text(encoding="utf-8")
        blocks = re.split(r"^### ", text, flags=re.M)[1:]
        for block in blocks:
            lines = block.strip().splitlines()
            head = lines[0].strip()
            m = re.match(r"^(C\d+)\s*[—–-]\s*(.+?)\s*$", head)
            if not m:
                continue
            rec = {"id": m.group(1), "title": m.group(2).strip()}
            for line in lines[1:]:
                lm = re.match(r"^-\s+\*\*(.+?):\*\*\s*(.*)$", line.strip())
                if lm and lm.group(1) in COMBO_KEYS:
                    rec[_snake(lm.group(1))] = lm.group(2).strip()
            combos.append(rec)
    return combos


def _snake(key: str) -> str:
    special = {
        "Tier target": "tier_target",
        "Idea / context": "idea_context",
        "Techniques / carriers": "techniques_carriers",
        "Erotic intent": "erotic_intent",
        "Typical failure": "typical_failure",
    }
    return special.get(key, re.sub(r"[^a-z0-9]+", "_", key.lower()).strip("_"))


# ------------------------------------------------------------------- FET

def parse_fet() -> list[dict]:
    """FET-01..50 из таблицы 05-FETISH-CATALOG.md (первый класс IDs only)."""
    text = (RESEARCH / "completion" / "05-FETISH-CATALOG.md").read_text(encoding="utf-8")
    out: list[dict] = []
    for line in text.splitlines():
        m = re.match(r"^\|\s*(FET-\d+)\s*\|\s*(.+?)\s*\|$", line.strip())
        if m:
            out.append({"id": m.group(1), "direction": m.group(2).strip()})
    return out


# ------------------------------------------------------------------ seeds

def parse_seeds() -> list[dict]:
    """S01–S60 из 08-prompt-example-library.md: '### SNN' + поля
    **Tier/Niche/Build/Pose-gaze-cam/Note** (compact commit form)."""
    text = (RESEARCH / "08-prompt-example-library.md").read_text(encoding="utf-8")
    out: list[dict] = []
    blocks = re.split(r"^###\s+", text, flags=re.M)[1:]
    for block in blocks:
        lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
        m = re.match(r"^(S\d+)\s*$", lines[0])
        if not m:
            continue
        rec: dict = {"id": m.group(1)}
        for line in lines[1:]:
            if not line.startswith("-"):
                continue
            body = line.lstrip("- ").strip()
            for part in body.split("·"):
                pm = re.match(r"\*\*(.+?):\*\*\s*(.*)$", part.strip())
                if pm:
                    key = pm.group(1).strip()
                    val = pm.group(2).strip()
                    rec[_snake(key)] = val
        out.append(rec)
    return out


# ------------------------------------------------------------------- main

def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    combos = parse_combos()
    assert len(combos) == 50, f"combos: {len(combos)} (жду 50 C01–C50)"
    ids = [c["id"] for c in combos]
    assert ids == [f"C{i:02d}" for i in range(1, 51)], "нумерация C01–C50 нарушена"
    missing = [c["id"] for c in combos
               if not all(k in c for k in
                          ("tier_target", "idea_context", "techniques_carriers",
                           "erotic_intent", "readability", "conflicts",
                           "typical_failure", "fix", "variants"))]
    assert not missing, f"неполные рецепты: {missing}"

    fet = parse_fet()
    assert len(fet) == 50, f"FET: {len(fet)} (жду 50)"
    assert len({f["id"] for f in fet}) == 50, "дубли FET id"

    seeds = parse_seeds()
    assert len(seeds) == 60, f"seeds: {len(seeds)} (жду 60 S01–S60)"
    assert [s["id"] for s in seeds] == [f"S{i:02d}" for i in range(1, 61)], \
        "нумерация S01–S60 нарушена"

    stamp = "2026-12-17, директива ILON §2 (Oracle — полноценная интеграция)"
    src = "research/rplus-erotic-oracle/ (главы, не README)"
    provenance = (
        "источник — полный пакет Oracle: completion/06-combinations-FULL-SPECS"
        ".md (+PART2), поле Provenance каждого рецепта сохранено дословно; "
        "реестр ОТДЕЛЁН от техник R+ Lab (решение автора 2026-12-17: "
        "«combos.json — отдельный реестр рецептов, не смешивать с техниками»)"
    )

    (OUT_DIR / "combos.json").write_text(json.dumps({
        "version": "2026-12-18",
        "born": stamp,
        "source": src,
        "provenance": provenance,
        "revised": (
            "2026-12-18, директива ILON «T5-53 POSTMORTEM · R+ ASSEMBLY "
            "HARDENING» §3/§7.3: object-carrier гварды C12/C13/C24/C40 "
            "(compact · bare skin visible around · камера waist-up/3/4 · "
            "запрет щита на весь торс); P05 — референс провала"),
        "count": 50,
        "combos": combos,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    (OUT_DIR / "fet-directions.json").write_text(json.dumps({
        "version": "2026-12-17",
        "born": stamp,
        "source": src,
        "provenance": "completion/05-FETISH-CATALOG.md — first-class IDs only; "
                      "dirt-текстуры остаются модификаторами (решение автора), "
                      "не FET-направлениями",
        "count": 50,
        "directions": fet,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    (OUT_DIR / "oracle-seeds.json").write_text(json.dumps({
        "version": "2026-12-17",
        "born": stamp,
        "source": src,
        "provenance": "08-prompt-example-library.md — S01–S60 полный список "
                      "закоммичен (consistency pass 2026-12-17)",
        "count": 60,
        "seeds": seeds,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    tiers = {}
    for c in combos:
        tiers[c["tier_target"]] = tiers.get(c["tier_target"], 0) + 1
    print(f"combos.json: 50 (C01–C50) · tier targets: {tiers}")
    print(f"fet-directions.json: 50 (FET-01..FET-50)")
    print(f"oracle-seeds.json: 60 (S01–S60)")
    print("реестры Oracle записаны в data/rplus-calibration/ — "
          "advisory-данные, пороги закона не тронуты")
    return 0


if __name__ == "__main__":
    sys.exit(main())

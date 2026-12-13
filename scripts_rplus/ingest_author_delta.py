#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_rplus/ingest_author_delta.py — инжест авторской дельты калибровки R+.

Источник: данные авторской сессии 2026-12-13. Автор не прошёл кликабельный
квиз лаборатории R+ (UX-фидбек: «квиз был сложно кликабельным»), поэтому
отметил решения текстом в md-файле:
  data/rplus-calibration/source/RPLUS-author-calibration-decisions-2026-12-13.md

Скрипт парсит этот файл (ЕДИНСТВЕННАЯ точка истины, тексты автора не
дублируются) и собирает машиночитаемую дельту:
  data/rplus-calibration/author-delta-2026-12-13.json

ГРАНИЦЫ (§6 исходного файла, соблюдаются дословно):
  - дельта = author-feedback ADVICE для maintainer'а THREAD5.1;
  - НЕ обновляет LAW-2.2, NEG-2, рейтинговые пороги, продакшн-сборку
    промптов, data/calibration.json, data/signals.json,
    data/negative-base.json;
  - advisory-классификации и фактические авторские рендер-вердикты
    хранятся РАЗДЕЛЬНО.

Запуск:  python3 scripts_rplus/ingest_author_delta.py            # собрать JSON
         python3 scripts_rplus/ingest_author_delta.py --check    # без записи: сверка
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "rplus-calibration" / "source" / "RPLUS-author-calibration-decisions-2026-12-13.md"
OUT = ROOT / "data" / "rplus-calibration" / "author-delta-2026-12-13.json"

# ---------------------------------------------------------------- парсинг --


def parse_rerated(text: str) -> list[dict]:
    """§1 — таблица «Confirmed corrections to the preliminary assessment»."""
    rows = []
    block = re.search(r"## 1\..*?\n(.*?)\n## 2\.", text, re.S).group(1)
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("| RPLUS-"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        assert len(cells) == 5, f"ожидается 5 колонок: {line!r}"
        rid, name, gpt, clarification, updated = cells
        rows.append(
            {
                "id": rid,
                "technique": name,
                "gpt_advisory": gpt,
                "author_clarification": clarification,
                "updated_calibration_raw": updated,
            }
        )
    return rows


def parse_taxonomy_actions(text: str) -> list[dict]:
    """§3 — «Taxonomy actions recommended for the dataset maintainer»."""
    actions = []
    block = re.search(r"## 3\..*?\n(.*?)\n## 4\.", text, re.S).group(1)
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| ID"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        assert len(cells) == 2, f"ожидается 2 колонки: {line!r}"
        ids_raw, action = cells
        ids = [f"RPLUS-{i.strip().zfill(3)}" for i in ids_raw.replace(",", " ").split()]
        actions.append({"ids": ids, "action": action})
    return actions


def parse_not_rerated(text: str) -> list[dict]:
    """§4 — «Items not explicitly re-rated by the author in this pass»."""
    items = []
    block = re.search(r"## 4\..*?\n(.*?)\n## 5\.", text, re.S).group(1)
    for line in block.splitlines():
        line = line.strip()
        m = re.match(r"- (RPLUS-\d+) — (.+?)\.?$", line)
        if m:
            items.append({"id": m.group(1), "name": m.group(2), "keep_advisory": True})
    return items


# ----------------------------------------------------- классификация тиров --


def classify(row: dict) -> dict:
    """Нормализованный тир + статус из «Updated calibration»."""
    raw = row["updated_calibration_raw"]
    gpt = row["gpt_advisory"]
    # markdown-жирный в источнике — снимаем ** для разбора, raw сохраняем как есть
    clean = raw.replace("**", "")
    out: dict = {
        "id": row["id"],
        "technique": row["technique"],
        "gpt_advisory": gpt,
        "author_clarification": row["author_clarification"],
        "verdict_raw": raw,
        "conditional": bool(re.search(r"conditional", raw, re.I)),
        "reclassified": None,
    }

    if clean.startswith("Unresolved"):
        out.update(tier=None, status="unresolved_taxonomy_defect")
        return out
    if clean.startswith("REMOVE"):
        out.update(tier=None, status="removed_standalone", reclassified="generic_recipe")
        return out
    if clean.startswith("COMPOSITIONAL COMPOUND"):
        out.update(tier=None, status="compound_recipe", reclassified="compound_recipe")
        out["evidence"] = "T5-49 result was R+ (author wording)"
        return out

    m = re.match(r"(R\+|PG-13|[RC])", clean)
    assert m, f"не распознан тир: {raw!r}"
    tier = m.group(1)
    out["tier"] = tier

    if "R+ potential" in clean:
        out.update(status="upgrade_potential_conditional")
        return out

    # реклассификации
    if "scene preset" in clean:
        out["reclassified"] = "scene_preset"
    elif "scene recipe" in clean:
        out["reclassified"] = "scene_recipe"
    elif "wardrobe choice" in clean:
        out["reclassified"] = "wardrobe_choice"
    elif "not a new primitive mechanism" in clean or "not an independent" in clean:
        out["reclassified"] = "recipe_not_primitive"

    if tier == gpt:
        if out["reclassified"] in ("scene_recipe", "recipe_not_primitive"):
            out["status"] = "confirmed_scene_recipe"
        elif (
            out["conditional"]
            or "distinguish" in clean.lower()
            or "only when" in clean.lower()
        ):
            out["status"] = "confirmed_with_condition"
        else:
            out["status"] = "confirmed"
    else:
        out["status"] = "corrected"
    return out


def build_delta() -> dict:
    text = SRC.read_text(encoding="utf-8")

    rerated = [classify(r) for r in parse_rerated(text)]
    ids = [r["id"] for r in rerated]
    assert len(ids) == len(set(ids)), "дубликаты ID в §1"

    taxonomy_actions = parse_taxonomy_actions(text)
    not_rerated = parse_not_rerated(text)

    before: dict[str, int] = {}
    for r in rerated:
        before[r["gpt_advisory"]] = before.get(r["gpt_advisory"], 0) + 1
    after: dict[str, int] = {}
    for r in rerated:
        if r["status"] == "upgrade_potential_conditional":
            key = "R+_potential_conditional"  # не фиксированный R+ — потенциал при условии
        else:
            key = r["tier"] if r["tier"] else r["status"]
        after[key] = after.get(key, 0) + 1

    order = ("R+", "R", "C", "PG-13")
    stats = {
        "rerated_total": len(rerated),
        "tier_kept": sum(1 for r in rerated if r["tier"] == r["gpt_advisory"]),
        "downgraded": sum(
            1
            for r in rerated
            if r["status"] == "corrected"
            and r["tier"] and r["gpt_advisory"] in order and r["tier"] in order
            and order.index(r["gpt_advisory"]) < order.index(r["tier"])
        ),
        "upgrade_potential_conditional": sum(
            1 for r in rerated if r["status"] == "upgrade_potential_conditional"
        ),
        "structural_no_tier": sum(
            1 for r in rerated if r["status"] in ("unresolved_taxonomy_defect", "removed_standalone", "compound_recipe")
        ),
        "advisory_distribution_before": before,
        "advisory_distribution_after": after,
    }

    return {
        "schema": "rplus-author-delta/1",
        "id": "RPLUS-AUTHOR-DELTA-2026-12-13",
        "date": "2026-12-13",
        "kind": "advisory",
        "source_file": str(SRC.relative_to(ROOT)),
        "base_catalog": "data/rplus-calibration/techniques.json — каталог 200 техник R+ Lab (сборка tools/build_rplus_lab.py, категория A–J × 20; применённый verdict UI пишет в author_*-поля)",
        "base_advisory": "RPLUS-GPT-preassessment-200.md — GPT pre-assessment тех же 200 техник (живёт в лаборатории; в каталоге advisory-слой — rating_potential/r_plus_confidence)",
        "author_interface_note": "Кликабельный квиз лаборатории оказался неудобен — автор отметил решения текстом в md-файле. Текстовая дельта = канонический интерфейс авторской калибровки R+; кликабельный квиз не является обязательным шагом.",
        "prohibitions": [
            "LAW-2.2",
            "NEG-2",
            "rating thresholds",
            "production prompt assembly",
            "data/calibration.json",
            "data/signals.json",
            "data/negative-base.json",
        ],
        "prohibitions_note": "§6 источника: не обновлять LAW-2.2/NEG-2/пороги/продакшн-сборку по этой записке; advisory-классификации и авторские рендер-вердикты хранятся раздельно.",
        "rerated": rerated,
        "taxonomy_actions": taxonomy_actions,
        "not_rerated": not_rerated,
        "interpretation_rules": [
            {
                "rule_id": "R2.1",
                "title": "Renderer dependence must be explicit",
                "text": "Не назначать фиксированный высокий рейтинг техникам, чей эффект часто теряется/смягчается/переосмысляется моделью изображения.",
                "applies_to": ["RPLUS-024", "RPLUS-033", "RPLUS-039", "RPLUS-177"],
            },
            {
                "rule_id": "R2.2",
                "title": "Waterline needs a concrete visual definition",
                "text": "«Человек в воде» ≠ автоматически R+. R+ — только когда ватерлиния сама читается как граница покрытия в композиции; вода как фон/декор даёт PG-13/R.",
                "applies_to": ["RPLUS-191"],
            },
            {
                "rule_id": "R2.3",
                "title": "A thematic scene is not automatically a rating technique",
                "text": "Тематические сцены (дождь, morning-after, танцы, сауна, летний фестиваль, будуар, рабочий день, примерочная) — рецепты промптов, не самостоятельные R+-механизмы.",
                "applies_to": ["RPLUS-187", "RPLUS-188", "RPLUS-189", "RPLUS-194", "RPLUS-192", "RPLUS-193", "RPLUS-195", "RPLUS-199"],
            },
            {
                "rule_id": "R2.4",
                "title": "Combinations are not automatically new techniques",
                "text": "Комбинация может дать отличный R+-рендер (RPLUS-183 в T5-49), но сама по себе рейтинг не несёт. Хранить как рецепты/отношения/сценические пресеты.",
                "applies_to": ["RPLUS-181", "RPLUS-182", "RPLUS-183", "RPLUS-184", "RPLUS-185", "RPLUS-187", "RPLUS-188", "RPLUS-189", "RPLUS-190", "RPLUS-191", "RPLUS-192", "RPLUS-193", "RPLUS-195"],
            },
        ],
        "standing_principle": {
            "rule_id": "R5",
            "title": "Do not ban a theme-relevant motif merely because it is common",
            "text": "Общие узнаваемые элементы разрешены и часто необходимы для читаемости темы. Управлять повтором — вариацией и распределением, не глобальным исключением. Ограничивать мотив только при конкретной технической/композиционной/каноничной/безопасной причине, желательно локальным, а не глобальным правилом.",
            "examples": [
                "witch hats", "black cats", "brooms", "spellbooks", "knight armor",
                "swords", "shields", "heraldry", "cyberpunk implants",
            ],
            "relevance": "Тема T5-49 «WITCHES HAVE DAY JOBS»: тематическая полезность motif'ов не зависит от их рейтингового вклада.",
        },
        "stats": stats,
    }


def main() -> int:
    delta = build_delta()
    payload = json.dumps(delta, ensure_ascii=False, indent=2) + "\n"
    if "--check" in sys.argv:
        existing = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        print(f"check: {'OK — JSON совпадает' if existing == payload else 'DRIFT — JSON отличается от свежего парса'}")
        return 0 if existing == payload else 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(payload, encoding="utf-8")
    s = delta["stats"]
    print(
        f"дельта записана: {OUT.relative_to(ROOT)}\n"
        f"  перерейтинговано: {s['rerated_total']} "
        f"(тир сохранён: {s['tier_kept']}; понижено: {s['downgraded']}; "
        f"апгрейд-потенциал: {s['upgrade_potential_conditional']}; структурных: {s['structural_no_tier']})\n"
        f"  таксономических действий: {len(delta['taxonomy_actions'])}; "
        f"не перерейтинговано: {len(delta['not_rerated'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

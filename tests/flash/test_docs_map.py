#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_docs_map.py — документация карты знаний согласована с деревом (§5.3).

Все доки, заявленные как активные в whitelist/карте, существуют; REFERENCE-FORMAT
фиксирует SHA оригиналов Грега; ключевые REFINE-артефакты на месте.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = ROOT / "docs"

# из src/lib/t5/store.ts DOC_WHITELIST (поддерживается вручную синхронно с кодом)
# SPEC_DOCS-имена резолвятся в specs/<name>.json (дамп-режим Memory)
DOC_WHITELIST = [
    "README", "LAWS", "TASTE", "RENDERER_FACTS", "NICHE", "LIVING-NOTES",
    "ARS-NOVEAU", "RENDER-TROUBLES",
    "OC-CANON", "OC-BODY-ARCHIVE", "GOLDEN-CORPUS", "SPECIAL-ROSTER",
    "FLASH-PRIMER", "CREATIVE-PLAYBOOK", "NEG-BASE", "RATING-KNOWLEDGE",
    "CALIBRATION-LAB", "REFERENCE-FORMAT", "COMPOSITION-MANUAL", "JUICE-MANUAL",
    "ORACLE", "RATING-RUBRIC", "FLASH-KNOWLEDGE-MAP", "OC-AUDIT-32",
    "FLASH-NIGHTLY-CRONS", "FLASH-REFINE-REPORT",
    "PALETTES", "POSES", "CARRIERS", "RATING-TECHNIQUES",
    "SPECIES",
    "FACELOCK", "FACELOCK-CONTROL",
    # ef6766f: авторская ретроспектива B01/B02 (подключена к Memory PHASE A 2026-12-27)
    "FLASH-B01-B02-RETROSPECTIVE",
    # NOAH FLASH RECOVERY (2026-12-29): сводка аудита, постмортем B05, аудит рейтингов
    "FLASH-NOAH-AUDIT", "FLASH-B05-POSTMORTEM", "FLASH-RATING-AUDIT",
]

GREG_SHAS = {
    "T5-59": "728835279f4b1db14f12eae50253f1e15719e5ed",
    "T5-60": "28899c1540acf59ae029eefc274d49cbb746c569",
}

REFINE_DOCS = [
    "docs/RATING-RUBRIC.md",
    "docs/FLASH-KNOWLEDGE-MAP.md",
    "docs/CALIBRATION-LAB.md",
    "docs/OC-AUDIT-32.md",
    "rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md",
    "rplus-calibration/calibration-lab-crosswalk.json",
    "rplus-calibration/author-delta-2026-12-25.json",
    "data/reference-checksums.json",
    "docs/FLASH-NIGHTLY-CRONS.md",
]


class TestDocsMap(unittest.TestCase):
    def test_docs_whitelist_files_exist(self):
        """каждое имя whitelist резолвится в docs/<name>.md, specs-док или README"""
        # spec-доки (verbatim-дампы): путь относительно ROOT; SPECIES — единственный
        # из data/ (реестр видов, канон рас V1-snapshot), остальные из specs/
        spec_names = {
            "OC-CANON": "specs/oc-canon.json", "OC-BODY-ARCHIVE": "specs/oc-body-archive.json",
            "GOLDEN-CORPUS": "specs/golden-corpus.json", "SPECIAL-ROSTER": "specs/special-roster.json",
            "PALETTES": "specs/palettes.json", "POSES": "specs/poses.json",
            "CARRIERS": "specs/carriers.json", "RATING-TECHNIQUES": "specs/rating-techniques.json",
            "SPECIES": "data/species.json", "FACELOCK": "data/facelock.json",
        }
        for name in DOC_WHITELIST:
            ok = (DOCS / f"{name}.md").is_file() or (ROOT / f"{name}.md").is_file() \
                or (name in spec_names and (ROOT / spec_names[name]).is_file())
            self.assertTrue(ok, f"whitelist-док не существует: {name}")

    def test_refine_artifacts_exist(self):
        for rel in REFINE_DOCS:
            self.assertTrue((ROOT / rel).is_file(), f"REFINE-артефакт отсутствует: {rel}")

    def test_reference_format_pins_greg_shas(self):
        text = (DOCS / "REFERENCE-FORMAT.md").read_text(encoding="utf-8")
        for slug, sha in GREG_SHAS.items():
            self.assertIn(sha, text, f"REFERENCE-FORMAT не фиксирует SHA {slug}")

    def test_knowledge_map_counts_match_files(self):
        """числа карты знаний сверяются с фактическими данными (анти-дрейф)"""
        text = (DOCS / "FLASH-KNOWLEDGE-MAP.md").read_text(encoding="utf-8")
        facts = {
            "**617**": len(json.loads((ROOT / "specs/camera.json").read_text(encoding="utf-8"))["y_cards"]["cards"]),
            "**586**": len(json.loads((ROOT / "specs/poses.json").read_text(encoding="utf-8"))["poses"]),
            "**335**": len(json.loads((ROOT / "specs/palettes.json").read_text(encoding="utf-8"))["palettes"]),
            "**462**": sum(len(v) for v in json.loads((ROOT / "specs/carriers.json").read_text(encoding="utf-8"))["classes"].values()),
            "**198**": len(json.loads((ROOT / "data/calibration.json").read_text(encoding="utf-8"))["render_observations"]),
            "**229**": (lambda d: len(d if isinstance(d, list) else d.get("techniques", [])))(json.loads((ROOT / "rplus-calibration/techniques.json").read_text(encoding="utf-8"))),
            "**292**": len(json.loads((ROOT / "rplus-calibration/relationships.json").read_text(encoding="utf-8"))["pairs"]),
        }
        for marker, actual in facts.items():
            self.assertIn(marker, text, f"карта не содержит факта {marker}")
        self.assertEqual(facts["**617**"], 617)
        self.assertEqual(facts["**586**"], 586)
        self.assertEqual(facts["**335**"], 335)
        self.assertEqual(facts["**462**"], 462)

    def test_calibration_lab_journal_has_author_observation_2026_12_25(self):
        text = (DOCS / "CALIBRATION-LAB.md").read_text(encoding="utf-8")
        self.assertIn("2026-12-25", text)
        self.assertIn("FLASH-тест пяти промптов", text)
        delta = json.loads((ROOT / "rplus-calibration/author-delta-2026-12-25.json").read_text(encoding="utf-8"))
        self.assertEqual(delta["kind"], "author_observation")
        self.assertEqual(delta["stats"]["test_renders"], 5)


if __name__ == "__main__":
    unittest.main()

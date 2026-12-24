#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_rplus_lab.py — целостность R+ Lab и Calibration Lab (§5.3)."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


TECH_RAW = load("rplus-calibration/techniques.json")
TECH = TECH_RAW if isinstance(TECH_RAW, list) else TECH_RAW.get("techniques", [])
REL = load("rplus-calibration/relationships.json")
PAIRS = REL.get("pairs", REL if isinstance(REL, list) else [])
SRC = load("rplus-calibration/sources.json")
CANON = load("rplus-calibration/canon.json")
CROSSWALK = load("rplus-calibration/calibration-lab-crosswalk.json")


class TestRplusLab(unittest.TestCase):
    def test_technique_counts(self):
        self.assertEqual(len(TECH), 229)
        origins = {}
        for t in TECH:
            origins[t.get("origin", "?")] = origins.get(t.get("origin", "?"), 0) + 1
        self.assertEqual(origins.get("v2-core", 0), 200)
        self.assertEqual(origins.get("v1-restored", 0), 29)

    def test_technique_ids_unique(self):
        ids = [t["id"] for t in TECH]
        self.assertEqual(len(ids), len(set(ids)))

    def test_relationship_pairs_resolve(self):
        self.assertEqual(len(PAIRS), 292)
        tech_ids = {t["id"] for t in TECH}
        bad = []
        for p in PAIRS:
            a, b = p.get("a"), p.get("b")
            if a not in tech_ids or b not in tech_ids:
                bad.append((a, b))
        self.assertEqual(bad, [], f"пары с несуществующими id: {bad[:5]}")

    def test_sources_count(self):
        n = len(SRC) if isinstance(SRC, list) else len(SRC.get("sources", []))
        self.assertEqual(n, 24)

    def test_canon_cole(self):
        self.assertEqual(len(CANON.get("techniques", [])), 34)
        self.assertEqual(len(CANON.get("conditional", [])), 6)
        self.assertEqual(len(CANON.get("no_list", [])), 9)

    def test_author_verdicts_not_machine_promoted(self):
        """advisory и авторский вердикт хранятся раздельно; машина не
        заполняет author_rating за автора (§5.3 calibration-проверка)."""
        rated = [t for t in TECH if t.get("author_rating") is not None]
        for t in rated:
            self.assertNotEqual(t.get("author_status"), "not_reviewed",
                                f"{t['id']}: author_rating заполнен при not_reviewed — машина?")
        self.assertEqual(len(rated), 31, "31 техника с авторским rating (история дельт)")
        # 3 записи со статусом без rating — таксономические решения автора
        # (RPLUS-080/182/183: rejected-as-technique), не машинная догадка

    def test_crosswalk_full_coverage(self):
        cov = CROSSWALK["coverage"]
        self.assertEqual(cov["total_entries"], 310)
        self.assertEqual(cov["author_observations"], 8)
        self.assertEqual(cov["tag_candidates_v01"], 27)
        self.assertEqual(cov["prompt_language_experiments"], 10)
        self.assertEqual(cov["tag_candidates_v02_taxonomy"], 242)
        self.assertEqual(cov["pose_camera_pairing_notes"], 16)
        self.assertEqual(cov["rating_mechanism_family_rows"], 7)

    def test_crosswalk_ids_unique_and_destinations_exist(self):
        ids = [e["id"] for e in CROSSWALK["entries"]]
        self.assertEqual(len(ids), len(set(ids)))
        for e in CROSSWALK["entries"]:
            for dest in e["destinations"]:
                cat = dest["catalog"]
                p = ROOT / cat
                self.assertTrue(p.exists(), f"{e['id']}: назначение не существует: {cat}")

    def test_calibration_lab_source_sha_intact(self):
        """исходник Lab v0.2 не редактировался: sha256 в crosswalk == фактическому"""
        import hashlib
        src = ROOT / "rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md"
        h = hashlib.sha256(src.read_bytes()).hexdigest()
        self.assertEqual(h, CROSSWALK["source"]["sha256"])

    def test_no_machine_positive_promotion_in_crosswalk(self):
        """POSITIVE только у авторских записей (evidence=author_*); теговые
        кандидаты не повышены машиной (§3 брифа REFINE)."""
        for e in CROSSWALK["entries"]:
            if e["status"] == "POSITIVE":
                self.assertIn(e["evidence"], ("author_directive", "author_render", "author_verbal"),
                              f"{e['id']}: POSITIVE без авторской основы")
            if e["kind"] == "TAG_CANDIDATE":
                self.assertEqual(e["status"], "CANDIDATE", f"{e['id']}: теговый кандидат повышен")


if __name__ == "__main__":
    unittest.main()

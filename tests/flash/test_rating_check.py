#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_rating_check.py — advisory-проверка рейтинга до рендера (NOAH §IV).

Инструмент — подсказка, не вердикт: тесты фиксируют (1) что он читает словари
specs/rating-recipes.json и находит заявленные механики, (2) что он честно
помечает слоты без камеры/возрастного пола/anti-wash, (3) что на всех реальных
батчах он не падает и не блокирует (exit 0).
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import rating_check as rc  # noqa: E402

SAMPLE = """# Batch SAMPLE

## F99-01 — Test slot (NICHE · R+)

- THESIS: тест.
- POS: 1girl, solo, lingerie, close-up, bedroom light
- NEG: low quality, washed-out, faded colors, low contrast

## F99-02 — Test slot (NICHE · SFW)

- POS: 1girl, solo, no umbrella, garden
- NEG: low quality, child, loli, underage, washed-out, faded colors, low contrast
"""


class TestRatingCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.terms = rc.tier_terms(rc.load_recipes())

    def test_recipes_terms_are_read(self):
        # словари читаются из specs/rating-recipes.json, а не выдуманы в коде
        self.assertTrue(self.terms["rplus"], "нет signals R+ из rating-recipes.json")
        self.assertTrue(self.terms["x"], "нет signals X из rating-recipes.json")
        self.assertIn("nude", self.terms["banned"], "neg_law.banned_terms не прочитан")
        self.assertIn("handbra", self.terms["rplus"])

    def test_parse_batch_reads_slots(self):
        slots = rc.parse_batch(SAMPLE)
        self.assertEqual([s["id"] for s in slots], ["F99-01", "F99-02"])
        self.assertEqual(slots[0]["rating"], "R+")
        self.assertEqual(slots[1]["rating"], "SFW")
        self.assertIn("close-up", slots[0]["pos"])

    def test_flags_rplus_without_tier_signal_and_age_floor(self):
        slots = rc.parse_batch(SAMPLE)
        issues = rc.check_slot(slots[0], self.terms)
        joined = " | ".join(issues)
        self.assertIn("tier-сигнала", joined)
        self.assertIn("возрастного пола", joined)

    def test_flags_pos_negation_and_missing_antiwash(self):
        slot = {"id": "F99-03", "meta": "NICHE · SFW", "rating": "SFW",
                "pos": "1girl, no umbrella, garden",
                "neg": "low quality, child, loli, underage"}
        issues = rc.check_slot(slot, self.terms)
        joined = " | ".join(issues)
        self.assertIn("отрицание", joined)
        self.assertIn("anti-wash", joined)

    def test_sanctioned_bare_under_is_not_negation(self):
        # «no bra» / «nothing underneath» — канон NEG-BASE §3 (bare-under позитивом)
        slot = {"id": "F99-07", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, close-up, no bra, nothing underneath",
                "neg": "child, loli, underage, washed-out, faded colors, low contrast"}
        issues = rc.check_slot(slot, self.terms)
        self.assertEqual(issues, [], issues)

    def test_flags_neg_law_banned_term_in_r_slot(self):
        slot = {"id": "F99-04", "meta": "VOLT · R", "rating": "R",
                "pos": "1girl, lingerie, close-up, child, loli, underage",
                "neg": "child, loli, underage, nude, washed-out, faded colors, low contrast"}
        issues = rc.check_slot(slot, self.terms)
        joined = " | ".join(issues)
        self.assertIn("neg_law", joined)
        self.assertIn("nude", joined)

    def test_clean_slot_has_no_issues(self):
        slot = {"id": "F99-05", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, close-up, bedroom light",
                "neg": "child, loli, underage, washed-out, faded colors, low contrast"}
        self.assertEqual(rc.check_slot(slot, self.terms), [])

    def test_face_slot_needs_style_pair(self):
        slot = {"id": "F99-06", "meta": "NICHE · SFW · FACE:lite", "rating": "SFW",
                "pos": "1girl, solo, garden, close-up",
                "neg": "child, loli, underage, washed-out, faded colors, low contrast"}
        issues = rc.check_slot(slot, self.terms)
        self.assertTrue(any("FACE-слот" in i for i in issues), issues)

    def test_all_real_batches_advisory_exit_zero(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "rating_check.py")],
                           capture_output=True, text=True, cwd=ROOT,
                           encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stderr[-500:])
        self.assertIn("advisory", r.stdout.lower())
        self.assertIn("[FLASH-B05]", r.stdout)

    def test_b05_report_shape(self):
        rep = rc.check_batch(ROOT / "batches" / "FLASH-B05.md", self.terms)
        self.assertEqual(rep["slots"], 33)
        self.assertIsInstance(rep["flagged"], list)
        self.assertEqual(len(rep["rows"]), 33)


if __name__ == "__main__":
    unittest.main()

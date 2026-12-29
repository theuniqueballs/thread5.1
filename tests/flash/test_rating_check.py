#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_rating_check.py — advisory-проверка рейтинга до рендера
(NOAH §IV + ремонт B06, 2026-12-30).

Инструмент — подсказка, не вердикт: тесты фиксируют (1) что он читает
РЕАЛЬНЫЕ поля рецептов specs/rating-recipes.json (signal_min/hard_min/
counter_neg), (2) что он честно помечает слоты без камеры/возрастного пола/
anti-wash/минимумов сигналов, (3) что на всех реальных батчах он не падает
и не блокирует (exit 0), (4) ремонтные кейсы автора: «handbra + close-up»
больше не проходят чисто, сравнительные обороты не считаются отрицанием.
"""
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

CLEAN_RPLUS_NEG = ("child, loli, underage, bra, dual layer, washed-out, "
                   "faded colors, low contrast")


class TestRatingCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.terms = rc.tier_terms(rc.load_recipes())

    # ------------------------------------------------ словари из рецептов

    def test_recipes_terms_are_read(self):
        # контракты читаются из specs/rating-recipes.json, а не выдуманы в коде
        self.assertTrue(self.terms["rplus"]["signals"], "нет signals R+")
        self.assertTrue(self.terms["rplus"]["signals_hard"], "нет signals_hard R+")
        self.assertEqual(self.terms["rplus"]["hard_min"], 1, "hard_min R+ ≠ 1")
        self.assertEqual(self.terms["rplus"]["signal_min"], 2, "signal_min R+ ≠ 2")
        self.assertEqual(self.terms["pg13"]["signal_min"], 2, "signal_min PG-13 ≠ 2")
        self.assertEqual(self.terms["r"]["signal_min"], 2, "signal_min R ≠ 2")
        self.assertEqual(self.terms["x"]["signal_min"], 2, "signal_min X ≠ 2")
        self.assertIn("bra", self.terms["rplus"]["counter_neg"],
                      "counter_neg R+ не прочитан")
        self.assertIn("handbra", self.terms["rplus"]["signals_hard"])
        self.assertIn("lingerie", self.terms["r"]["signals"])
        self.assertIn("nude", self.terms["banned"], "neg_law.banned_terms не прочитан")

    def test_parse_batch_reads_slots(self):
        slots = rc.parse_batch(SAMPLE)
        self.assertEqual([s["id"] for s in slots], ["F99-01", "F99-02"])
        self.assertEqual(slots[0]["rating"], "R+")
        self.assertEqual(slots[1]["rating"], "SFW")
        self.assertIn("close-up", slots[0]["pos"])

    # ------------------------------------------------ ремонтные кейсы B06

    def test_handbra_closeup_is_not_clean_anymore(self):
        # автор: «handbra + close-up может получить чистый результат, хотя
        # рецепты задают минимумы сигналов» — теперь signal_min ловит
        slot = {"id": "F99-10", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, close-up, bedroom light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("signal_min", joined, res)
        self.assertIn("из 2", joined, res)

    def test_rplus_minimums_met_is_clean_of_signal_issues(self):
        # hard (handbra) + soft (arms covering chest) = signal_min выполнен
        slot = {"id": "F99-11", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, arms covering chest, close-up, bedroom light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        self.assertEqual(res["issues"], [], res)

    def test_r_signals_are_checked_not_only_loaded(self):
        # автор: «R-сигналы загружаются, но не проверяются»
        slot = {"id": "F99-12", "meta": "VOLT · R", "rating": "R",
                "pos": "1girl, lingerie, close-up, bedroom light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("R: сигналов 1 из 2", joined, res)

    def test_pg13_checks_own_minimum_set(self):
        # автор: «PG-13 не проверяет свой минимальный набор»
        slot = {"id": "F99-13", "meta": "NICHE · PG-13", "rating": "PG-13",
                "pos": "1girl, bikini, close-up, beach light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("PG-13: сигналов 1 из 2", joined, res)

    def test_x_full_contract_not_single_signal(self):
        # автор: «X проверяет наличие одного сигнала, не полный контракт»
        slot = {"id": "F99-14", "meta": "EXP · X", "rating": "X",
                "pos": "1girl, solo, nsfw, bedroom",
                "neg": "child, loli, underage, washed-out, faded colors, low contrast"}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("X: сигналов 1 из 2", joined, res)
        self.assertIn("counter_neg", joined, res)

    def test_camera_word_gives_honest_note_not_silence(self):
        # автор: «проверка камеры по наличию слова не доказывает носитель в кадре»
        slot = {"id": "F99-15", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, arms covering chest, close-up, bedroom light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined_notes = " | ".join(res["notes"])
        self.assertIn("не доказывает", joined_notes, res)

    def test_comparative_clause_is_not_negation(self):
        # B05-28: «strands reading as a woven net not a pile» — не отрицание
        slot = {"id": "F99-16", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, arms covering chest, close-up, "
                       "strands reading as a woven net not a pile",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        self.assertFalse(any("отрицание" in i for i in res["issues"]), res)

    def test_hyphen_braless_form_is_sanctioned(self):
        slot = {"id": "F99-17", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, arms covering chest, close-up, no-bra, nothing underneath",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        self.assertFalse(any("отрицание" in i for i in res["issues"]), res)

    # ------------------------------------------------ прежние гарантии

    def test_flags_rplus_without_tier_signal_and_age_floor(self):
        slots = rc.parse_batch(SAMPLE)
        res = rc.check_slot(slots[0], self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("tier-сигналов 0 из 1", joined, res)
        self.assertIn("всего tier-сигналов 0 из 2", joined, res)
        self.assertIn("возрастной пол", joined, res)

    def test_flags_pos_negation_and_missing_antiwash(self):
        slot = {"id": "F99-03", "meta": "NICHE · SFW", "rating": "SFW",
                "pos": "1girl, no umbrella, garden",
                "neg": "low quality, child, loli, underage"}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("отрицание", joined)
        self.assertIn("anti-wash", joined)

    def test_sanctioned_bare_under_is_not_negation(self):
        # «no bra» / «nothing underneath» — канон NEG-BASE §3 (bare-under позитивом)
        slot = {"id": "F99-07", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, arms covering chest, close-up, no bra, nothing underneath",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        self.assertEqual(res["issues"], [], res)

    def test_flags_neg_law_banned_term_in_r_slot(self):
        slot = {"id": "F99-04", "meta": "VOLT · R", "rating": "R",
                "pos": "1girl, lingerie, panties, close-up, bedroom light",
                "neg": "child, loli, underage, nude, washed-out, faded colors, low contrast"}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("neg_law", joined)
        self.assertIn("nude", joined)

    def test_age_lock_word_boundary_no_false_pass(self):
        # «childlike face» не считается возрастным полом (word-boundary)
        slot = {"id": "F99-08", "meta": "NICHE · SFW", "rating": "SFW",
                "pos": "1girl, garden, close-up",
                "neg": "childlike face, washed-out, faded colors, low contrast"}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("возрастной пол", joined, res)

    def test_face_slot_needs_style_pair(self):
        slot = {"id": "F99-06", "meta": "NICHE · SFW · FACE:lite", "rating": "SFW",
                "pos": "1girl, solo, garden, close-up",
                "neg": "child, loli, underage, washed-out, faded colors, low contrast"}
        res = rc.check_slot(slot, self.terms)
        self.assertTrue(any("FACE-слот" in i for i in res["issues"]), res)

    def test_all_real_batches_advisory_exit_zero(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "rating_check.py")],
                           capture_output=True, text=True, cwd=ROOT,
                           encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stderr[-500:])
        self.assertIn("advisory", r.stdout.lower())
        self.assertIn("[FLASH-B05]", r.stdout)
        self.assertIn("ЧЕСТНЫЕ ГРАНИЦЫ", r.stdout)

    def test_section_divider_stops_field_collection(self):
        # урок T5-31 для python-парсера: эпилог BATCH NOTES не вписывается
        # в NEG последнего слота (ложные neg_law/anti-wash)
        batch = """# Batch SAMPLE

F99-20 — Test slot (NICHE · R+)
THESIS: тест.
POS: 1girl, handbra, arms covering chest, close-up, bedroom light
NEG: child, loli, underage, bra, dual layer, washed-out, faded colors, low contrast

═══ BATCH NOTES (SAMPLE) ═══

- Nix отработала через clothed nipples + visible pantyline, nude и topless
  в NEG не используются; эпилог не должен попадать в NEG слота F99-20
"""
        slots = rc.parse_batch(batch)
        self.assertEqual(len(slots), 1)
        self.assertNotIn("visible pantyline", slots[0]["neg"])
        self.assertNotIn("nude", slots[0]["neg"])
        res = rc.check_slot(slots[0], self.terms)
        self.assertEqual(res["issues"], [], res)

    def test_b05_report_shape(self):
        rep = rc.check_batch(ROOT / "batches" / "FLASH-B05.md", self.terms)
        self.assertEqual(rep["slots"], 33)
        self.assertIsInstance(rep["flagged"], list)
        self.assertEqual(len(rep["rows"]), 33)


if __name__ == "__main__":
    unittest.main()

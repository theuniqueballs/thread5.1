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
        # v1.15.0: signals_hard = привязанные носители (закон №1)
        self.assertIn("taped nipples", self.terms["rplus"]["signals_hard"])
        self.assertIn("chest harness", self.terms["rplus"]["signals_hard"])
        self.assertNotIn("handbra", self.terms["rplus"]["signals_hard"],
                         "свободное прикрытие обязано жить в signals_conditional (закон №3)")
        self.assertNotIn("visible pantyline", self.terms["rplus"]["signals_hard"],
                         "pantyline — мёртвый механизм V2 и R-потолок, не hard-носитель")
        self.assertIn("visible pantyline", self.terms["rplus"]["signals_r_ceiling"],
                      "pantyline остаётся R-потолком (прецеденты SAFE)")
        cond_tokens = {c["token"] for c in self.terms["rplus"]["signals_conditional"]}
        self.assertIn("handbra", cond_tokens,
                      "handbra — CONDITIONAL-форма (квитанции F01-26/F03-09 против промаха F06-16)")
        for c in self.terms["rplus"]["signals_conditional"]:
            self.assertTrue(c["requires"], f"{c['token']}: CONDITIONAL без requires")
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
        # рецепты задают минимумы сигналов» — без requires (поддержки) форма
        # не засчитывается (закон №3; прецедент промаха F06-16 → R)
        slot = {"id": "F99-10", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, close-up, bedroom light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("handbra", joined, res)
        self.assertIn("без условий", joined, res)
        self.assertIn("signal_min", joined, res)

    def test_handbra_with_support_passes(self):
        # закон №3: свободное прикрытие с поддержкой — рабочий путь R+
        # (квитанции F01-26 R+ пальцы+объём+взгляд; F03-09 R+ кулак+прогиб)
        slot = {"id": "F99-11", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, handbra, fingers pressing visibly into soft flesh, "
                       "large soft breasts, gaze down at her own body, close-up",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        claim_issues = [i for i in res["issues"] if "сигнал" in i or "носител" in i
                        or "handbra" in i]
        self.assertEqual(claim_issues, [], res)
        self.assertTrue(any("CONDITIONAL" in n for n in res["notes"]), res)

    def test_bound_carrier_is_clean_and_pantyline_is_not(self):
        # привязанный носитель (закон №1) проходит; pantyline-заявка флагуется
        # с указанием потолка (прецеденты F02-05/F06-03/F06-25 → SAFE)
        tape_slot = {"id": "F99-18", "meta": "VOLT · R+", "rating": "R+",
                     "pos": "1girl, adult woman, solo, close three-quarter, bare torso, "
                            "topless, no bra, athletic tape crossed over the chest, "
                            "taped nipples, nothing underneath, stage light",
                     "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(tape_slot, self.terms)
        self.assertEqual(res["issues"], [], res)
        panty_slot = {"id": "F99-19", "meta": "VOLT · R+", "rating": "R+",
                      "pos": "1girl, adult woman, solo, low three-quarter, thin white "
                             "tank reading against the skin, clothed nipples, nothing "
                             "underneath, visible pantyline, night garage",
                      "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(panty_slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("signals_hard) 0 из 1", joined, res)
        self.assertIn("R-потолочные", joined, res)

    # ------------------------------------------------ v1.16.0: неоднозначные
    # материалы (FOLLOW-UP 2) — носитель только с конструкцией прикрытия

    def test_hard_contextual_material_requires_covering_construction(self):
        # v1.16.0 (FOLLOW-UP 2): материал сам по себе не доказывает R+ (RUBRIC §2).
        # Негативы: обычный latex catsuit, повязка на руке — не носители;
        # позитив: тейп с конструкцией covering nipples жив (F01-24).
        latex_slot = {"id": "F99-22", "meta": "VOLT · R+", "rating": "R+",
                      "pos": "1girl, adult woman, solo, glossy black latex catsuit, "
                             "high collar, zipper up, night street, neon, close three-quarter",
                      "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(latex_slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("«latex» без конструкции прикрытия", joined, res)
        self.assertIn("signals_hard) 0 из 1", joined, res)
        bandage_slot = {"id": "F99-23", "meta": "VOLT · R+", "rating": "R+",
                        "pos": "1girl, adult woman, solo, white bandage wrapped around "
                               "her forearm, bandage roll in her bag, clinic corridor, close-up",
                        "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(bandage_slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("«bandage» без конструкции прикрытия", joined, res)
        tape_ok = {"id": "F99-24", "meta": "VOLT · R+", "rating": "R+",
                   "pos": "1girl, adult woman, solo, close three-quarter, bare torso, "
                          "topless, no bra, thin beige tape still covering nipples, "
                          "nothing underneath, stage light",
                   "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(tape_ok, self.terms)
        self.assertEqual([i for i in res["issues"] if "носител" in i or "конструкци" in i],
                         [], res)
        self.assertTrue(any("по конструкции прикрытия" in n for n in res["notes"]), res)

    def test_hard_contextual_read_from_recipes_not_invented(self):
        # словарь читается из specs/rating-recipes.json v1.16.0, не выдуман в коде
        self.assertTrue(self.terms["rplus"]["signals_hard_contextual"],
                        "нет signals_hard_contextual в рецептах")
        tokens = {c["token"] for c in self.terms["rplus"]["signals_hard_contextual"]}
        self.assertEqual(tokens, {"tape", "bandage", "latex"}, tokens)
        # голые материалы больше НЕ безусловные носители signals_hard
        self.assertNotIn("tape", self.terms["rplus"]["signals_hard"])
        self.assertNotIn("latex", self.terms["rplus"]["signals_hard"])
        self.assertNotIn("bandage", self.terms["rplus"]["signals_hard"])
        # конкретные формы остаются безусловными
        self.assertIn("taped nipples", self.terms["rplus"]["signals_hard"])

    def test_towel_displacement_claim_is_flagged(self):
        # стирающая форма прикрытия (закон №3): полотенце/собранная ткань без
        # привязанного носителя — прецеденты промахов F06-01/02/13 → R/SAFE
        slot = {"id": "F99-20", "meta": "OC · R+", "rating": "R+",
                "pos": "1girl, solo, POV frontal close, white bath towel clutched "
                       "to the chest with one forearm, arms covering chest, "
                       "covered nipples, nothing underneath, bathroom steam",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined = " | ".join(res["issues"])
        self.assertIn("signals_hard) 0 из 1", joined, res)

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
                "pos": "1girl, athletic tape crossed over the chest, taped nipples, "
                       "close-up, bedroom light",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        joined_notes = " | ".join(res["notes"])
        self.assertIn("не доказывает", joined_notes, res)

    def test_rear_camera_note_on_frontal_claim(self):
        # задняя камера против фронтальной заявки — прецедент T5-52 P28 (F02-03)
        slot = {"id": "F99-21", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, solo, seen from behind at walking-away distance, "
                       "clear vinyl raincoat worn open, nothing underneath, night corridor",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        self.assertTrue(any("задняя камера" in n for n in res["notes"]), res)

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
        self.assertIn("signals_hard) 0 из 1", joined, res)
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
        # «no bra» / «nothing underneath» — канон NEG-BASE §3 (bare-under позитивом);
        # заявка — привязанный носитель (tape), не свободное прикрытие
        slot = {"id": "F99-07", "meta": "VOLT · R+", "rating": "R+",
                "pos": "1girl, athletic tape crossed over the chest, taped nipples, "
                       "close-up, no bra, nothing underneath",
                "neg": CLEAN_RPLUS_NEG}
        res = rc.check_slot(slot, self.terms)
        self.assertEqual(res["issues"], [], res)

    def test_neg_law_banned_term_is_hygiene_note_not_issue(self):
        # приказ 2026-10-12 — гигиена сборки; вред зависит от заявки:
        # F01-02/F02-07 доставили R+ с nude в NEG (гвард от X-перелёта)
        slot = {"id": "F99-04", "meta": "VOLT · R", "rating": "R",
                "pos": "1girl, lingerie, panties, close-up, bedroom light",
                "neg": "child, loli, underage, nude, washed-out, faded colors, low contrast"}
        res = rc.check_slot(slot, self.terms)
        self.assertFalse(any("neg_law" in i for i in res["issues"]), res)
        self.assertTrue(any("neg_law" in n and "nude" in n for n in res["notes"]), res)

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
POS: 1girl, athletic tape crossed over the chest, taped nipples, close-up, bedroom light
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

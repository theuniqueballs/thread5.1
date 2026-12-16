# -*- coding: utf-8 -*-
"""Тесты расширения A-архетипов Oracle (директива THREAD5.1 «INTEGRATE R+
EROTIC ORACLE INTO EXISTING V2», 2026-12-17, crosswalk строка 04).

Шесть новых носителей — mesh/harness/latex/wet/slime/waterline — по
вердиктам T5-52 (комментарий-коррекция Issue №1 + author-delta
2026-12-17): A = confirmed standalone без tape-93, C = гипотеза до
чистого ретеста. Слой — advisory, не рейтинг: pair_check/intent_hint
возвращают замечания/подсказки композитору, в конвейер идут гейтом
WARN только незамороженных партий (канон core/batch.py).

Границы: 4 исторических архетипа (приказ 2026-12-06) не изменены
байт-в-байт; Никакого рейтингового эффекта — только словарь и подсказки.
"""
import unittest

from core import ab
from core import visual as vv


ORACLE_ARCHETYPES = ("mesh-knots", "harness-straps", "latex-second-skin",
                     "wet-sheer", "slime-strand", "waterline")
CONFIRMED = ("mesh-knots", "harness-straps", "latex-second-skin")
CONDITIONAL = ("wet-sheer", "slime-strand", "waterline")
HISTORICAL = ("covering-hands", "fabric-traces", "underwear-fastening",
              "tar-hands")


class TestOracleArchetypes(unittest.TestCase):

    def test_six_new_carriers_present(self):
        """Crosswalk 04: A-архетипы обязаны знать mesh/harness/latex/
        wet/slime/waterline — шесть новых носителей T5-52."""
        for a_id in ORACLE_ARCHETYPES:
            self.assertIn(a_id, ab.A_ARCHETYPES, f"{a_id} не описан")
        self.assertEqual(
            set(ab.A_ARCHETYPES), set(ORACLE_ARCHETYPES) | set(HISTORICAL))

    def test_structure_full_and_advisory(self):
        """Каждый новый архетип — полная advisory-карточка: коридоры из
        исторической сетки, словарь непуст, gaze/expression описаны."""
        for a_id in ORACLE_ARCHETYPES:
            a = ab.A_ARCHETYPES[a_id]
            self.assertIn(a["corridors"], (("A",), ("A", "A+B")))
            self.assertTrue(a["pose_vocabulary"])
            self.assertTrue(a["name"])
            self.assertTrue(a["gaze"])
            self.assertTrue(a["expression"])
            self.assertIn(a["camera_no"], (None, "face-filling"))
            # доказательность — по вердиктам T5-52, не выдумана
            self.assertIn(a["evidence"], ("A", "B", "C", "D"))
            self.assertIn("T5-52", a["note"])

    def test_evidence_follows_t5_52_verdicts(self):
        """A-confirmed standalone без tape-93 — mesh (P25), harness (P26),
        latex (P29); wet/slime/waterline — гипотезы до чистого ретеста
        (правило коррекции: «не записывать в confirmed»)."""
        for a_id in CONFIRMED:
            self.assertEqual(ab.A_ARCHETYPES[a_id]["evidence"], "A",
                             f"{a_id} — подтверждённый T5-52 носитель")
        for a_id in CONDITIONAL:
            self.assertEqual(ab.A_ARCHETYPES[a_id]["evidence"], "C",
                             f"{a_id} — условный, ретест не пройден")

    def test_vocabulary_grounded_in_pose_catalog(self):
        """Словарь не выдуман: для каждого нового архетипа в каталоге
        (586 карт) есть реальные позы с пересечением словаря — advisory
        не вакуумный."""
        poses = vv.poses()
        for a_id in ORACLE_ARCHETYPES:
            vocab = ab.A_ARCHETYPES[a_id]["pose_vocabulary"]
            hits = [p["id"] for p in poses
                    if any(w in f"{p['name']} {p['sd']}".lower() for w in vocab)]
            self.assertGreater(
                len(hits), 0, f"словарь «{a_id}» не опирается на каталог")

    def test_pair_check_clean_for_reinforcing_poses(self):
        """Пары из реального каталога, где поза поддерживает носитель
        (коридор A/A+B + словарь пересекается) — замечаний нет."""
        for a_id, pl in (("mesh-knots", "PL110"), ("harness-straps", "PL227"),
                         ("latex-second-skin", "PL438"), ("wet-sheer", "PL71"),
                         ("slime-strand", "PL15"), ("waterline", "PL356")):
            self.assertEqual(ab.pair_check(a_id, pl), [],
                             f"{a_id} × {pl} обязана быть чистой")

    def test_pair_check_flags_random_niche_pose(self):
        """NICHE-поза со словарём пересечения всё равно не поддерживает
        коридор A — слой обязан сказать «случайная поза» (носитель без
        позы — урок T5-52 EXP: сценический фокус вытеснил тело)."""
        for a_id, pl in (("mesh-knots", "PL192"), ("harness-straps", "PL02"),
                         ("waterline", "PL24")):
            problems = ab.pair_check(a_id, pl)
            self.assertTrue(any("не поддерживает A" in p for p in problems),
                            f"{a_id} × {pl}: NICHE-поза не поймана")

    def test_camera_must_hold_new_carriers(self):
        """face-filling против новых носителей — замечание: сетка/лямки/
        блики/вода обязаны быть в кадре (анти-паттерн «claim не виден
        с ракурса», P28 T5-52)."""
        for a_id in ORACLE_ARCHETYPES:
            problems = ab.pair_check(
                a_id, {"mesh-knots": "PL110", "harness-straps": "PL227",
                       "latex-second-skin": "PL438", "wet-sheer": "PL71",
                       "slime-strand": "PL15", "waterline": "PL356"}[a_id],
                ["portrait, head and shoulders, face filling the frame"])
            self.assertTrue(
                any("не держит носитель" in p for p in problems),
                f"{a_id}: макро на лицо должно глохнуть")

    def test_intent_hint_dual_score_checklist(self):
        """Двойная оценка EXP (коррекция §3): intent_hint — чеклист
        gaze/contact/axis/atmosphere + носителе-специфичные подсказки;
        для всех архетипов (включая исторические) непуст."""
        for a_id in ab.A_ARCHETYPES:
            hint = ab.intent_hint(a_id)
            self.assertTrue(hint, f"intent_hint пуст для {a_id}")
            for marker in ("gaze", "contact", "axis", "atmosphere"):
                self.assertIn(marker, hint)
            self.assertIn("двойная оценка", hint)
        self.assertEqual(ab.intent_hint("no-such"), "")

    def test_historical_archetypes_unchanged(self):
        """Исторические 4 архетипа (приказ 2026-12-06) не мутировали:
        ключи и формулировки прежние — расширение строго аддитивно."""
        self.assertEqual(ab.A_ARCHETYPES["covering-hands"]["corridors"],
                         ("A", "A+B"))
        self.assertEqual(ab.A_ARCHETYPES["fabric-traces"]["corridors"],
                         ("A", "A+B"))
        self.assertEqual(ab.A_ARCHETYPES["underwear-fastening"]["corridors"],
                         ("A", "A+B"))
        self.assertEqual(ab.A_ARCHETYPES["tar-hands"]["corridors"],
                         ("A", "A+B"))
        for a_id in HISTORICAL:
            a = ab.A_ARCHETYPES[a_id]
            self.assertNotIn("evidence", a)   # исторические — без Oracle-меток
            self.assertIn("gaze", a)
        # старые контракты пар живы
        self.assertEqual(ab.pair_check("covering-hands", "PL248"), [])
        self.assertIn("взгляд", ab.support_hint("covering-hands"))


if __name__ == "__main__":
    unittest.main()

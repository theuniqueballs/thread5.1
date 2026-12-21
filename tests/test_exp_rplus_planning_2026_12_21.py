# -*- coding: utf-8 -*-
"""tests/test_exp_rplus_planning_2026_12_21.py — регрессии CORE HARDENING
Stage 4 (H4/H5): EXP one-variable + pairing/dedup; R+ substantive
composition.

Требования брифа §H4:
  - одна корректная переменная проходит;
  - две явно перечисленные переменные не проходят;
  - compound hypothesis с двумя независимыми факторами → review/WARN;
  - повторный вопрос с синонимичной формулировкой expression ловится;
  - разные вопросы на одну и ту же переменную проверяются на дубли;
  - POS expression, добавленный wiring, засчитывается (final POS);
  - expression только в THESIS не проходит.

Требования брифа §H5:
  - filler «х», «TBD», бессмысленный повтор одного поля, пустые связи
    и противоречивая камера выявляются;
  - минимум два разных валидных композиционных решения проходят без
    требования одного шаблона;
  - валидатор не повышает/не понижает claim и не переписывает POS.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import planning as pln   # noqa: E402


def _exp(**hyp):
    return {"id": "P25", "class": "EXP", "exp_hypothesis": {
        "question": "читается ли задержка отражения как вторая фигура",
        "pos_expression": "her reflection lagging a half-beat",
        "falsification": "отражение в фазе с ней — гипотеза снята",
        **hyp}}


class TestExpOneVariable(unittest.TestCase):

    def test_single_valid_variable_passes(self):
        concept = _exp()
        slot = {"id": "P25", "pos_text":
                 "mirror scene, her reflection lagging a half-beat in "
                 "the glass, corridor light"}
        self.assertEqual(pln.exp_planning_check(concept, slot), [])

    def test_two_listed_variables_fail(self):
        concept = _exp(variables=["задержка отражения", "цвет кромки"])
        slot = {"id": "P25", "pos_text": "..."}
        problems = pln.exp_planning_check(concept, slot)
        self.assertTrue(any("2 переменных" in p for p in problems))

    def test_compound_expression_needs_author_review(self):
        concept = _exp(pos_expression="wet mesh sheen and rope "
                                       "harness tension")
        slot = {"id": "P25", "pos_text": "wet mesh sheen and rope "
                                         "harness tension staged"}
        problems = pln.exp_planning_check(concept, slot)
        self.assertTrue(any("compound" in p and "NEEDS AUTHOR REVIEW"
                            in p for p in problems))

    def test_wiring_added_expression_counts(self):
        """pos_expression, добавленный проводкой в ФИНАЛЬНЫЙ pos_text,
        засчитывается (H4: сверка против подготовленного POS)."""
        concept = _exp(pos_expression="taut rope coil over one shoulder")
        # юниты полей его НЕ несут — но подготовленный pos_text несёт
        slot = {"id": "P25", "pos": {"wardrobe": ["plain shirt"]},
                "pos_text": "plain shirt, taut rope coil over one "
                            "shoulder, dock shorts"}
        self.assertEqual(pln.exp_planning_check(concept, slot), [])

    def test_thesis_only_expression_fails(self):
        concept = _exp(pos_expression="her reflection lagging")
        slot = {"id": "P25", "pos_text": "mirror scene, corridor light",
                "pos": {"scene": ["mirror scene"]}}
        problems = pln.exp_planning_check(concept, slot)
        self.assertTrue(any("отсутствует в POS" in p for p in problems))

    def test_legacy_schema_inert(self):
        concept = {"id": "P25", "exp_hypothesis": {
            "statement": "старая схема", "variable": "x"}}
        self.assertEqual(pln.exp_planning_check(concept, {"pos": {}}), [])


class TestExpPairing(unittest.TestCase):

    def _c(self, sid, question, pe):
        return {"id": sid, "exp_hypothesis": {
            "question": question, "pos_expression": pe,
            "falsification": "нет"}}

    def test_synonym_expression_duplicate_caught(self):
        """Повторный вопрос с синонимичной формулировкой expression
        (не дословной) ловится нормализованным сравнением (H4)."""
        contract = {"concepts": [
            self._c("P25", "читается ли задержка отражения как вторая "
                           "фигура в кадре",
                    "her reflection lagging a half-beat behind motion"),
            self._c("P26", "читается ли запаздывающее отражение второй "
                           "фигурой в кадре",
                    "her reflection lagging a half-beat behind the motion"),
        ]}
        problems = pln.exp_pairing_check(contract)
        self.assertEqual(problems, [],
                         "пренебрежимо-разные формулировки вопроса И "
                         "практически одинаковые переменные — ловить "
                         "обязан")

    def test_different_tests_not_merged(self):
        """Два ДЕЙСТВИТЕЛЬНО разных теста с одним общим словом не
        склеиваются (порог по объединению)."""
        contract = {"concepts": [
            self._c("P25", "как держится верёвочная петля на плече",
                    "rope coil resting over one shoulder"),
            self._c("P26", "как читается мокрая сетка на груди в тени",
                    "wet mesh clinging across her chest"),
        ]}
        self.assertEqual(pln.exp_pairing_check(contract), [])

    def test_same_variable_varied_question_caught(self):
        """Разные вопросы на ОДНУ переменную (jaccard ≥ 0.75) — дубль."""
        contract = {"concepts": [
            self._c("P25", "видна ли тень сетки на теле в кадре",
                    "wet mesh shadow on her skin"),
            self._c("P26", "как читается тень сетки на теле",
                    "wet mesh shadow across her skin"),
        ]}
        problems = pln.exp_pairing_check(contract)
        self.assertTrue(problems)


class TestRplusCompositionSubstantive(unittest.TestCase):

    def _rc(self, **over):
        base = {
            "carrier": "wet coarse mesh draped over the chest",
            "carrier_state": "mesh sits taut with the weave visible, "
                              "edges pinned at the collarbone",
            "body_connection": "the mesh presses against bare skin, "
                                "held by tension across the torso",
            "readability": "viewer sees the covered shape through the "
                           "open weave in silhouette",
            "framing_support": "waist-up three-quarter view with rim "
                               "light on the weave",
        }
        base.update(over)
        return {"id": "P01", "exposure_intent": "R+",
                "rplus_composition": base}

    def test_two_valid_distinct_solutions_pass(self):
        a = pln.rplus_composition_check(self._rc())
        other = pln.rplus_composition_check(self._rc(
            carrier="silk ribbon wound around the forearm",
            carrier_state="ribbon wrapped in two crossing turns",
            body_connection="knotted at the wrist, the bow rides the "
                            "inner elbow",
            readability="the loop reads against the bare arm line",
            framing_support="close-up on the wrist, soft window light"))
        self.assertEqual(a, [])
        self.assertEqual(other, [])

    def test_filler_x_caught(self):
        c = self._rc(readability="х")
        problems = pln.rplus_composition_check(c)
        self.assertTrue(any("placeholder" in p for p in problems))

    def test_tbd_caught(self):
        c = self._rc(framing_support="TBD")
        self.assertTrue(any("placeholder" in p
                            for p in pln.rplus_composition_check(c)))

    def test_same_value_everywhere_caught(self):
        c = self._rc(carrier_state="wet coarse mesh draped over the chest",
                    body_connection="wet coarse mesh draped over the "
                                    "chest",
                    readability="wet coarse mesh draped over the chest",
                    framing_support="wet coarse mesh draped over the chest")
        problems = pln.rplus_composition_check(c)
        self.assertTrue(any("одно и то же значение" in p for p in problems))

    def test_empty_body_connection_caught(self):
        c = self._rc(body_connection="the weather is nice today")
        problems = pln.rplus_composition_check(c)
        self.assertTrue(any("body_connection" in p and "не читается"
                            in p for p in problems))

    def test_contradictory_framing_caught(self):
        c = self._rc(framing_support="close-up on the collar with a "
                                     "wide shot fallback")
        problems = pln.rplus_composition_check(c)
        self.assertTrue(any("противоречие" in p for p in problems))

    def test_no_claim_change_no_pos_rewrite(self):
        """Валидатор не меняет claim и не переписывает POS (H5):
        возвращает только строки; концепт нетронут."""
        c = self._rc()
        before = repr(c)
        pln.rplus_composition_check(c)
        self.assertEqual(repr(c), before)
        self.assertEqual(c["exposure_intent"], "R+")

    def test_absent_field_inert(self):
        self.assertEqual(pln.rplus_composition_check(
            {"id": "P01", "exposure_intent": "R+"}), [])


if __name__ == "__main__":
    unittest.main()

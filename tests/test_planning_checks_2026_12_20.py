# -*- coding: utf-8 -*-
"""tests/test_planning_checks_2026_12_20.py — PART IV (R+ COMPOSITIONAL
DESIGN) + PART V (EXP DESIGN PRINCIPLES) директивы «CONSOLIDATION +
REAL VISUAL RECIPE WIRING» 2026-12-20.

R+: уроки T5-55 переведены в композиционные рекомендации и рабочий
инструмент (rplus_composition), НЕ в текстовый шаблон. EXP: девять
самостоятельных задач — схема планирования (question/pos_expression/
falsification), переменная обязана физически жить в POS (урок E1),
дубли задач ловятся до рендера (урок E1b/E2b).

Инертность: поля отсутствуют у истории (T5-55 и ранее) — проверки
молчат, артефакты байт-в-байт.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core import planning as pln          # noqa: E402
from core import batch as cb               # noqa: E402


_FULL_RPLUS = {
    "carrier": "узкая лямка harness",
    "carrier_state": "лямка соскользнула с плеча и держится на бицепсе",
    "body_connection": "натяжение ткани по груди, лямка режет изгиб",
    "readability": "смещение читается силуэтом против света",
    "framing_support": "боковой контровой свет + поясной кадр",
}


class TestRplusComposition(unittest.TestCase):

    def test_complete_schema_silent(self):
        c = {"id": "P01", "exposure_intent": "R+",
             "rplus_composition": dict(_FULL_RPLUS)}
        self.assertEqual(pln.rplus_composition_check(c), [])

    def test_incomplete_schema_loud(self):
        c = {"id": "P02", "exposure_intent": "R+",
             "rplus_composition": {"carrier": "х"}}
        problems = pln.rplus_composition_check(c)
        # 4 недостающих ключа + 1 placeholder-WARN «х» (H5 CORE
        # HARDENING 2026-12-21: filler больше не считается заполненным)
        self.assertEqual(len(problems), 5)
        for key in ("carrier_state", "body_connection",
                    "readability", "framing_support"):
            self.assertTrue(any(key in p for p in problems))
        self.assertTrue(any("placeholder" in p for p in problems))

    def test_field_absent_inert(self):
        self.assertEqual(pln.rplus_composition_check({"id": "P01"}), [])
        self.assertEqual(pln.rplus_composition_check(
            {"id": "P01", "rplus_composition": None}), [])

    def test_no_template_only_own_logic(self):
        """Анти-унификация: поле несёт СОБСТВЕННУЮ логику слота —
        проверка не навязывает формулу «covering her nipples»; разные
        слоты дают разные (валидные) логики."""
        a = pln.rplus_composition_check({
            "id": "P04", "exposure_intent": "R+",
            "rplus_composition": dict(_FULL_RPLUS)})
        other = {k: v + " (другое решение)" for k, v in
                 _FULL_RPLUS.items()}
        b = pln.rplus_composition_check({
            "id": "P05", "exposure_intent": "R+",
            "rplus_composition": other})
        self.assertEqual(a, [])
        self.assertEqual(b, [])


class TestExpPlanning(unittest.TestCase):

    def _hyp(self, **kw):
        h = {"hypothesis_id": "H-1", "statement": "s", "variable": "v",
             "control": "c", "expectation": "e", "criterion": "cr"}
        h.update(kw)
        return h

    def test_new_schema_complete_and_in_pos(self):
        slot = {"pos": {"wardrobe": ["black latex bodysuit with "
                                     "latex gloss highlights"]}}
        c = {"id": "P25", "exp_hypothesis": self._hyp(
            question="как латекс меняет блики на изгибе",
            pos_expression="latex gloss highlights",
            falsification="блики не читаются — гипотеза не подтверждена")}
        self.assertEqual(pln.exp_planning_check(c, slot), [])

    def test_pos_expression_missing_from_pos_loud(self):
        """Урок E1: переменная живёт только в THESIS, не в POS — слот
        потрачен; громкий WARN (рендерер переменную не читал)."""
        slot = {"pos": {"wardrobe": ["обычный матовый трикотаж"]}}
        c = {"id": "P25", "exp_hypothesis": self._hyp(
            question="как латекс меняет блики",
            pos_expression="latex gloss highlights",
            falsification="f")}
        problems = pln.exp_planning_check(c, slot)
        self.assertEqual(len(problems), 1)
        self.assertIn("только в THESIS", problems[0])

    def test_new_schema_incomplete_loud(self):
        c = {"id": "P26", "exp_hypothesis": self._hyp(question="вопрос")}
        problems = pln.exp_planning_check(c, {"pos": {}})
        self.assertEqual(len(problems), 2)   # нет pos_expression/falsification

    def test_old_schema_inert(self):
        c = {"id": "P27", "exp_hypothesis": self._hyp()}
        self.assertEqual(pln.exp_planning_check(c, {"pos": {}}), [])
        self.assertEqual(pln.exp_planning_check(
            {"id": "P28", "exp_hypothesis": None}), [])

    def test_pairing_duplicates_detected(self):
        """Урок E1b/E2b: два слота с почти одной задачей и одной
        переменной — WARN (пара вариаций тратит два слота)."""
        contract = {"concepts": [
            {"id": "P25", "exp_hypothesis": self._hyp(
                question="как латекс меняет блики на изгибе",
                pos_expression="latex gloss", falsification="f")},
            {"id": "P26", "exp_hypothesis": self._hyp(
                question="как латекс меняет блики в движении",
                pos_expression="latex gloss", falsification="f")},
            {"id": "P27", "exp_hypothesis": self._hyp(
                question="свет rim сквозь сетку",
                pos_expression="rim light through mesh",
                falsification="f")}]}
        problems = pln.exp_pairing_check(contract)
        self.assertEqual(len(problems), 1)
        self.assertIn("P25 и P26", problems[0])

    def test_distinct_tasks_silent(self):
        contract = {"concepts": [
            {"id": "P25", "exp_hypothesis": self._hyp(
                question="как латекс меняет блики на изгибе",
                pos_expression="latex gloss", falsification="f")},
            {"id": "P26", "exp_hypothesis": self._hyp(
                question="толщина mesh под rim-светом",
                pos_expression="rim light through mesh",
                falsification="f")}]}
        self.assertEqual(pln.exp_pairing_check(contract), [])


class TestPlanningPipelineIntegration(unittest.TestCase):
    """Проверки планирования в конвейере (cb.build) — WARN-гейт."""

    def _build(self, mutate):
        from tests.test_fidelity import _mini_contract
        with tempfile.TemporaryDirectory() as td:
            bdir = Path(td) / "T9-99"
            bdir.mkdir()
            contract = _mini_contract()
            mutate(contract)
            (bdir / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False),
                encoding="utf-8")
            old, cb.BATCHES = cb.BATCHES, Path(td)
            try:
                return cb.build("T9-99")
            finally:
                cb.BATCHES = old

    def test_pipeline_warns_incomplete_rplus_composition(self):
        def mutate(c):
            c["concepts"][0]["rplus_composition"] = {"carrier": "х"}
        res = self._build(mutate)
        warns = [w for w in res["gates"]["warn"]
                 if "rplus_composition" in w]
        # 4 недостающих ключа + 1 «логика R+ вне заявки» (P01 мини —
        # exposure_intent PG-13: честная планировочная диагностика)
        # + 1 placeholder-WARN «х» (H5 CORE HARDENING 2026-12-21:
        # filler больше не считается заполненным)
        self.assertEqual(len(warns), 6)
        self.assertTrue(any("без заявки" in w for w in warns))
        self.assertTrue(any("placeholder" in w for w in warns))

    def test_pipeline_warns_exp_variable_not_in_pos(self):
        def mutate(c):
            c["concepts"][24]["exp_hypothesis"].update({
                "question": "как латекс меняет блики",
                "pos_expression": "latex gloss highlights",
                "falsification": "блики не читаются"})
        res = self._build(mutate)
        warns = [w for w in res["gates"]["warn"]
                 if "только в THESIS" in w]
        self.assertEqual(len(warns), 1)

    def test_pipeline_silent_for_history_contract(self):
        """Исторический мини-контракт без новых полей — ноль новых
        WARN от planning-модуля (артефакты байт-в-байт)."""
        res = self._build(lambda c: None)
        self.assertEqual([w for w in res["gates"]["warn"]
                          if "rplus_composition" in w
                          or "exp_plan" in w], [])


if __name__ == "__main__":
    unittest.main()

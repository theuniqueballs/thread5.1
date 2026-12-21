# -*- coding: utf-8 -*-
"""tests/test_readiness_traceability_2026_12_21.py — регрессии CORE
HARDENING Stage 5 (H6–H9): финальный POS budget, traceability matrix
+ Deviation Records, readiness-отчёт, скрытые defaults beat/affect.

Проверки брифа §6.5:
  - word budget считается на полном final POS после всех wiring
    (T5-56: P03 raw 222 → prepared > 222; атрибуция автор/система);
  - нет тихого обрезания авторского текста/locks (budget — отчёт,
    не обрезка: POS байт-в-байт после расчёта);
  - traceability покрывает все ID слотов; AUTHOR_LOCKED mismatch без
    approved deviation → HOLD;
  - structural PASS и author/render readiness раздельны;
  - WARN over budget не скрывается и не превращается в ready;
  - beat/affect не заполняются молча (unresolved видны, advisory).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from core import prompt as pp           # noqa: E402
from core import traceability as trc    # noqa: E402
from core.prompt_prep import prepare_contract  # noqa: E402
from core.readiness import build_readiness_report  # noqa: E402


def _raw(batch: str) -> dict:
    return json.loads(
        (ROOT / "batches" / batch / "contract.json").read_text(
            encoding="utf-8"))


class TestPosBudget(unittest.TestCase):
    """H6: финальный POS-бюджет после всех проводок + атрибуция."""

    def test_t5_56_budget_overruns_with_attribution(self):
        """T5-56 (read-only): перерасходы считаются на ПОДГОТОВЛЕННОМ
        POS; P03 raw уже 222 — финальный больше; атрибуция различает
        авторские и системные слова."""
        raw = _raw("T5-56")
        prep = prepare_contract(raw, batch_id="T5-56", frozen=False)
        budget = prep["pos_budget"]
        self.assertEqual(len(budget), 33)
        over = [b for b in budget if b["over"]]
        self.assertGreater(len(over), 0,
                           "35 format-WARN T5-56 обязаны отражаться "
                           "бюджетом (gate-report:14-18)")
        p03 = next(b for b in budget if b["slot"] == "P03")
        self.assertGreater(p03["words"], 220)
        self.assertGreaterEqual(p03["author_words"], 222 - 1,
                                "авторская доля raw POS ≈222 слов")
        self.assertGreater(p03["system_words"], 0,
                           "проводка обязана атрибутироваться")
        self.assertEqual(p03["limit"], pp.POS_WORDS_HARD)

    def test_budget_report_does_not_mutate_pos(self):
        """Расчёт бюджета не обрезает POS: слоты подготовлены, юниты
        автора на месте (нет тихого обрезания)."""
        raw = _raw("T5-47")
        prep = prepare_contract(raw, batch_id="T5-47", frozen=False)
        for b in prep["pos_budget"]:
            self.assertIsInstance(b["words"], int)
        raw_after = _raw("T5-47")
        self.assertEqual(raw, raw_after,
                          "исходный контракт мутирован бюджетом")


class TestTraceability(unittest.TestCase):
    """H7: матрица + Deviation Records (механизм будущих партий)."""

    def _tr(self, records, deviations=None):
        return {"schema": "traceability/1", "batch": "T9-99",
                "brief_hash": "0" * 64, "records": records,
                "deviations": deviations or []}

    def _rec(self, sid, cls="MAIN", central="идея", action="акт",
             scene="сцена", mode="AUTHOR_LOCKED"):
        return {"slot_id": sid, "slot_class": cls, "fields": {
            "central_concept": {"mode": mode, "value": central},
            "action_event": {"mode": mode, "value": action},
            "scene_location": {"mode": mode, "value": scene},
        }}

    def test_full_coverage_valid(self):
        contract = {"slots": [{"id": "P01"}, {"id": "P02"}]}
        tr = self._tr([self._rec("P01"), self._rec("P02")])
        self.assertEqual(trc.validate_traceability(tr, contract), [])
        self.assertEqual(trc.deviation_holds(tr), [])

    def test_missing_slot_blocking(self):
        contract = {"slots": [{"id": "P01"}, {"id": "P02"}]}
        tr = self._tr([self._rec("P01")])
        problems = trc.validate_traceability(tr, contract)
        self.assertTrue(any("покрытие 1:1" in p and "блокирующая" in p
                            for p in problems))

    def test_empty_author_locked_blocking(self):
        contract = {"slots": [{"id": "P01"}]}
        tr = self._tr([self._rec("P01", central="")])
        problems = trc.validate_traceability(tr, contract)
        self.assertTrue(any("пустое AUTHOR_LOCKED" in p
                            for p in problems))

    def test_unresolved_mode_allowed_when_value_present(self):
        contract = {"slots": [{"id": "P01"}]}
        tr = self._tr([self._rec("P01", mode="UNRESOLVED")])
        self.assertEqual(trc.validate_traceability(tr, contract), [])

    def test_deviation_proposed_holds(self):
        tr = self._tr([self._rec("P01")],
                      deviations=[{"slot_id": "P01",
                                   "field": "central_concept",
                                   "original": "идея",
                                   "proposed": "другая",
                                   "reason": "конфликт механики",
                                   "impact": "минимальный",
                                   "status": "NEEDS_AUTHOR_APPROVAL"}])
        holds = trc.deviation_holds(tr)
        self.assertTrue(holds and "HOLD" in holds[0])

    def test_deviation_approved_no_hold(self):
        tr = self._tr([self._rec("P01")],
                      deviations=[{"slot_id": "P01",
                                   "field": "scene_location",
                                   "original": "сцена",
                                   "proposed": "иная",
                                   "reason": "локация недоступна",
                                   "impact": "только локация",
                                   "status": "APPROVED",
                                   "author_ref": "директива 2026-12-21"}])
        self.assertEqual(trc.deviation_holds(tr), [])


class TestReadiness(unittest.TestCase):
    """H8: структурный PASS отдельно от допуска к выпуску."""

    def _prep(self, contract):
        return prepare_contract(contract, batch_id="T9-99",
                                frozen=False)

    def test_clean_synthetic_ready_for_author_review(self):
        contract = {"slots": [], "concepts": [],
                    "species_pos_wiring": True}
        prep = self._prep(contract)
        rep = build_readiness_report(prep, gates={"warn": [],
                                                  "warn_budget": 60,
                                                  "law": {}})
        self.assertEqual(rep["structural_result"], "PASS")
        self.assertEqual(rep["engineering_readiness"], "PASS")
        self.assertEqual(rep["authoring_readiness"],
                         "READY_FOR_AUTHOR_REVIEW")
        self.assertEqual(rep["render_readiness"],
                         "NOT_RENDER_VERIFIED")

    def test_pos_over_budget_hold(self):
        contract = {"slots": [{"id": "P01", "pos": {"prose": [
            "word " * 250]}}], "concepts": [],
            "species_pos_wiring": True}
        prep = self._prep(contract)
        rep = build_readiness_report(prep, gates={"warn": [],
                                                  "warn_budget": 60})
        self.assertEqual(rep["engineering_readiness"], "HOLD")
        self.assertTrue(any("posBudget" in r
                            for r in rep["hold_reasons"]))

    def test_canon_inversion_hold(self):
        """Инверсия канонического признака (без гарда) — HOLD."""
        from core import species as spw
        contract = {"slots": [{"id": "P01", "character_id": "hana",
                                "pos": {f: list(u) for f, u in {
                                    "identity": ["long wavy pale "
                                                 "ash-blonde hair"],
                                    "body": []}.items()},
                                "neg": {"extra": ["without horns"]}}],
                    "concepts": [],
                    "species_pos_wiring": True}
        prep = self._prep(contract)
        rep = build_readiness_report(prep, gates={"warn": [],
                                                  "warn_budget": 60})
        self.assertEqual(rep["authoring_readiness"], "HOLD")
        self.assertTrue(any("инверсия" in r for r in rep["hold_reasons"]))

    def test_unresolved_beat_affect_visible(self):
        """H9: незаполненные beat/affect_ref — видимые review-причины
        (не молчаливый placeholder)."""
        contract = {
            "slots": [], "concepts": [
                {"id": "P01", "beat": "", "recipe": {"affect_ref": ""}}],
            "species_pos_wiring": True}
        prep = self._prep(contract)
        rep = build_readiness_report(prep, gates={"warn": [],
                                                  "warn_budget": 60})
        self.assertEqual(rep["authoring_readiness"],
                         "NEEDS_AUTHOR_REVIEW")
        self.assertTrue(any("planningDefaults" in r
                            for r in rep["review_reasons"]))

    def test_mass_beat_flagged_advisory(self):
        """Один beat > половины слотов — advisory-причина (не квота)."""
        concepts = [{"id": f"P{i:02d}", "beat": "deal",
                     "recipe": {"affect_ref": "level-calm"}}
                    for i in range(1, 34)]
        contract = {"slots": [], "concepts": concepts,
                    "species_pos_wiring": True}
        prep = self._prep(contract)
        rep = build_readiness_report(prep, gates={"warn": [],
                                                  "warn_budget": 60})
        self.assertTrue(any("planningDefaults" in r and "beat"
                            for r in rep["info_reasons"]))
        # advisory не превращается в HOLD
        self.assertEqual(rep["engineering_readiness"], "PASS")

    def test_warn_over_budget_hold_not_hidden(self):
        contract = {"slots": [], "concepts": [],
                    "species_pos_wiring": True}
        prep = self._prep(contract)
        gates = {"warn": ["w"] * 61, "warn_budget": 60, "law": {}}
        rep = build_readiness_report(prep, gates=gates)
        self.assertEqual(rep["engineering_readiness"], "HOLD")
        self.assertTrue(any("warnBudget" in r
                            for r in rep["hold_reasons"]))

    def test_structural_fail_separate(self):
        contract = {"slots": [], "concepts": [],
                    "species_pos_wiring": True}
        prep = self._prep(contract)
        rep = build_readiness_report(prep, fails=3)
        self.assertEqual(rep["structural_result"], "FAIL")
        # инженерные проверки при этом могут быть чисты — раздельность
        self.assertEqual(rep["engineering_readiness"], "PASS")

    def test_traceability_hold_integration(self):
        """HOLD из traceability (неутверждённое отклонение) попадает в
        readiness hold_reasons."""
        contract = {"slots": [{"id": "P01"}], "concepts": [],
                    "species_pos_wiring": True}
        prep = self._prep(contract)
        tr = {"schema": "traceability/1", "batch": "T9-99",
              "brief_hash": "0" * 64,
              "records": [{"slot_id": "P01", "slot_class": "MAIN",
                            "fields": {
                                 "central_concept": {
                                     "mode": "AUTHOR_LOCKED",
                                     "value": "идея"},
                                 "action_event": {
                                     "mode": "AUTHOR_LOCKED",
                                     "value": "акт"},
                                 "scene_location": {
                                     "mode": "AUTHOR_LOCKED",
                                     "value": "сцена"}}}],
              "deviations": [{"slot_id": "P01",
                              "field": "central_concept",
                              "original": "идея", "proposed": "иная",
                              "reason": "r", "impact": "i",
                              "status": "PROPOSED"}]}
        rep = build_readiness_report(prep, gates={"warn": [],
                                                  "warn_budget": 60},
                                     traceability=tr)
        self.assertEqual(rep["engineering_readiness"], "HOLD")
        self.assertTrue(any("HOLD" in r for r in rep["hold_reasons"]))


class TestBuildCarriesReadiness(unittest.TestCase):
    """build() вкладывает readiness в REPORT (интеграционно)."""

    def test_mini_build_has_readiness_report(self):
        from tests.test_fidelity import _mini_contract
        from core import batch as cb
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            batches = Path(td)
            bdir = batches / "T9-99"
            bdir.mkdir()
            contract = _mini_contract()
            contract["species_pos_wiring"] = True
            (bdir / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False),
                encoding="utf-8")
            old, cb.BATCHES = cb.BATCHES, batches
            try:
                res = cb.build("T9-99")
            finally:
                cb.BATCHES = old
        rep = res["gates"]["report"]["readiness"]
        self.assertIn(rep["schema"], ("readiness/1",))
        self.assertIn(rep["render_readiness"], ("NOT_RENDER_VERIFIED",))
        # receipt-семантика не смешана: verdict — прежний PASS/FAIL
        self.assertIn(res["receipt"]["verdict"], ("PASS", "FAIL"))


if __name__ == "__main__":
    unittest.main()

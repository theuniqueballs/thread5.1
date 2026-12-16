# -*- coding: utf-8 -*-
"""Тесты MAIN R+ advisory (директива THREAD5.1 «INTEGRATE R+ EROTIC
ORACLE INTO EXISTING V2», 2026-12-17, crosswalk строка 09).

Мягкий ориентир объёма R+ MAIN 5–6 — REPORT, не гейт, не квота:
policy.main_rplus_advisory() возвращает отчёт для композитора будущих
контрактов; в конвейере ключ gates["oracle"] печатается в gate-report
только у незамороженных партий (замороженные артефакты байт-в-байт);
FAIL/WARN-ярусы не затронуты — перевод advisory в гейт — решение автора.

Историческая сверка: T5-52 — 2 R+ MAIN (P06/P14, оба tape-93),
BELOW_TARGET; T5-49/50/51 — в ориентире (заявки контрактов).
"""
import unittest
from pathlib import Path

from core import batch as bb
from core import policy as cp

ROOT = Path(__file__).resolve().parent.parent


def _contract(path: str) -> dict:
    import json
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class TestMainRplusAdvisory(unittest.TestCase):

    def test_t5_52_below_target_with_tape_monopoly(self):
        """Живой факт коррекции Issue №1 §5.1: T5-52 недозаложил R+ MAIN —
        только P06/P14, оба tape-93. Advisory обязан это видеть."""
        rep = cp.main_rplus_advisory(_contract("batches/T5-52/contract.json"))
        self.assertEqual(rep["verdict"], "BELOW_TARGET")
        self.assertEqual(rep["rplus_main"], 2)
        self.assertEqual(rep["main_total"], 21)
        self.assertEqual(rep["tape_carriers"], 2)
        self.assertEqual(rep["soft_target"], [5, 6])
        self.assertTrue(any("дизайна контракта" in n for n in rep["notes"]))
        self.assertTrue(any("все R+ MAIN на одном носителе" in n
                            for n in rep["notes"]))
        self.assertTrue(any("mesh-knots" in n for n in rep["notes"]))

    def test_historical_batches_in_range(self):
        """T5-49/50/51 — заявки контрактов в ориентире (advisory — по
        дизайну контракта, не по вердиктам рендера)."""
        for b, expected in (("T5-49", 8), ("T5-50", 6), ("T5-51", 10)):
            rep = cp.main_rplus_advisory(_contract(f"batches/{b}/contract.json"))
            self.assertEqual(rep["verdict"], "OK", b)
            self.assertEqual(rep["rplus_main"], expected, b)
            self.assertEqual(rep["main_total"], 21, b)

    def test_synthetic_verdicts_and_tape_split(self):
        """Синтетика: 5 R+ MAIN все на tape — OK + advisory разнообразия;
        3 R+ MAIN без tape — BELOW_TARGET без tape-заметки; 0 —
        NO_RPLUS_MAIN; без MAIN-слотов — NO_MAIN."""

        def slot(sid, genre, claim, wardrobe=None):
            return {"id": sid, "genre": genre, "claim": claim,
                    "pos": {"wardrobe": wardrobe or [],
                            "weave": []}}

        five_tape = {"slots": [
            slot(f"P{i:02d}", "VOLT", "R+", ["nipple tape crossed"])
            for i in range(1, 6)]}
        rep = cp.main_rplus_advisory(five_tape)
        self.assertEqual(rep["verdict"], "OK")
        self.assertEqual(rep["rplus_main"], 5)
        self.assertEqual(rep["tape_carriers"], 5)
        self.assertTrue(any("все R+ MAIN на одном носителе" in n
                             for n in rep["notes"]))

        split = {"slots": [
            slot("P01", "VOLT", "R+", ["nipple tape crossed"]),
            slot("P02", "VOLT", "R+", ["black mesh knots over bare chest"]),
            slot("P03", "NICHE", "R+", ["latex second-skin panels"]),
            slot("P04", "VOLT", "R", []),
            slot("P05", "OC", "R+", ["tape"]),          # OC — не MAIN
            slot("P06", "EXP", "R+", ["tape"]),         # EXP — не MAIN
        ]}
        rep = cp.main_rplus_advisory(split)
        self.assertEqual(rep["verdict"], "BELOW_TARGET")
        self.assertEqual(rep["rplus_main"], 3)
        self.assertEqual(rep["tape_carriers"], 1)
        self.assertTrue(any("носители разнесены" in n for n in rep["notes"]))

        rep0 = cp.main_rplus_advisory({"slots": [slot("P01", "VOLT", "R", [])]})
        self.assertEqual(rep0["verdict"], "NO_RPLUS_MAIN")
        rep_no = cp.main_rplus_advisory({"slots": [slot("P01", "OC", "R+", [])]})
        self.assertEqual(rep_no["verdict"], "NO_MAIN")
        self.assertEqual(rep_no["rplus_main"], 0)

    def test_advisory_is_report_not_gate(self):
        """Advisory НЕ входит в validate_future_contract (гейт партии):
        контракт ниже ориентира не порождает FAIL — перевод в гейт
        разрешает только автор (crosswalk 09: REPORT, не гейт)."""
        below = {"slots": [slot for slot in _contract(
            "batches/T5-52/contract.json")["slots"]]}
        problems = cp.validate_future_contract(
            {"batch_id": "T5-TEST", "slots": below["slots"],
             "concepts": [], "standard": {"total": 33, "main": 21,
                                          "oc_canon": 3, "exp": 9}})
        self.assertFalse(any("R+ MAIN" in p or "ориентир" in p
                             for p in problems))

    def test_gate_report_renders_oracle_only_when_present(self):
        """Gate-report: секция ORACLE печатается только при наличии ключа
        (замороженные партии ключ не получают — артефакты байт-в-байт);
        отчёт советует, не гейтит: вердикт партии не меняется."""
        rep = cp.main_rplus_advisory(_contract("batches/T5-52/contract.json"))
        report_metrics = {
            "distinct_beats": 0, "beat_counts": {}, "carrier_families": 0,
            "carrier_family_counts": {}, "distances": 0, "angles": 0,
            "framings": 0, "cell_counts": {}, "affect_counts": {},
            "boundary_hits": 0,
        }
        rendered = bb.render_gate_report(
            {"batch_id": "T5-TEST"},
            {"fail": [], "warn": [], "warn_budget": 80,
             "report": report_metrics,
             "oracle": rep})
        self.assertIn("## ORACLE (R+ EROTIC — advisory, не гейт)", rendered)
        self.assertIn("BELOW_TARGET", rendered)
        self.assertIn("note:", rendered)
        # без ключа — секции нет (путь замороженных партий)
        rendered_frozen = bb.render_gate_report(
            {"batch_id": "T5-42-beta"},
            {"fail": [], "warn": [], "warn_budget": 80,
             "report": report_metrics})
        self.assertNotIn("## ORACLE", rendered_frozen)

    def test_policy_json_field_present(self):
        """data/cast-policy.json несёт advisory-поле: ориентир 5–6,
        уровень REPORT, разнообразие носителей, источник директивы."""
        mrv = cp.load()["main_rplus_volume"]
        self.assertEqual(mrv["soft_target"], [5, 6])
        self.assertIn("REPORT", mrv["level"])
        self.assertIn("не гейт", mrv["level"])
        self.assertIn("mesh-knots", mrv["carrier_diversity"])
        self.assertIn("T5-52", mrv["soft_target_meaning"])
        self.assertIn("не «режем R+»", mrv["not_a_law"])


if __name__ == "__main__":
    unittest.main()

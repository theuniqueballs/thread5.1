"""tests/test_oracle_registry_2026_12_17.py — Oracle-реестры и advisory.

Директива ILON §2 (2026-12-17): Oracle — полноценная интеграция.
Реестры построены из ГЛАВ research/rplus-erotic-oracle (не README):
combos.json (50 рецептов C01–C50, отдельный реестр — решение автора),
fet-directions.json (50 FET-направлений), oracle-seeds.json (60 сидов).
Advisory: tape share ≤30% (мягкая рекомендация автора), семьи носителей,
oracle_usage_report — реестры в реальном планировании партии.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import policy as pol                      # noqa: E402
from core import ab as abm                           # noqa: E402

RP = ROOT / "data" / "rplus-calibration"


class TestOracleRegistries(unittest.TestCase):
    """Реестры: полнота, происхождение, решения автора."""

    def test_combos_registry(self):
        d = json.loads((RP / "combos.json").read_text(encoding="utf-8"))
        self.assertEqual(d["count"], 50)
        ids = [c["id"] for c in d["combos"]]
        self.assertEqual(ids, [f"C{i:02d}" for i in range(1, 51)])
        for c in d["combos"]:
            for k in ("tier_target", "idea_context", "techniques_carriers",
                      "erotic_intent", "readability", "conflicts",
                      "typical_failure", "fix", "variants", "provenance"):
                self.assertIn(k, c, f"{c['id']} без поля {k}")
        # отдельный реестр (решение автора): не Techniques R+ Lab
        self.assertIn("отдельный реестр рецептов", d["provenance"])

    def test_fet_directions(self):
        d = json.loads((RP / "fet-directions.json").read_text(encoding="utf-8"))
        self.assertEqual(d["count"], 50)
        self.assertEqual([f["id"] for f in d["directions"]],
                         [f"FET-{i:02d}" for i in range(1, 51)])
        # dirt-текстуры — модификаторы, не FET (решение автора)
        self.assertIn("модификаторами", d["provenance"])

    def test_seeds(self):
        d = json.loads((RP / "oracle-seeds.json").read_text(encoding="utf-8"))
        self.assertEqual(d["count"], 60)
        self.assertEqual([s["id"] for s in d["seeds"]],
                         [f"S{i:02d}" for i in range(1, 61)])
        for s in d["seeds"]:
            self.assertIn("tier", s)
            self.assertIn("niche", s)

    def test_fragments_live_in_research(self):
        """177 фрагментов — единый файл исследования (копий не плодим)."""
        fr = json.loads((ROOT / "research" / "rplus-erotic-oracle" /
                         "completion" / "fragments.json").read_text(
                             encoding="utf-8"))
        self.assertEqual(fr["count"], 177)

    def test_registry_builder_is_idempotent(self):
        import subprocess
        r = subprocess.run([sys.executable, "tools/build_oracle_registry.py"],
                           cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


class TestTapeShareAdvisory(unittest.TestCase):
    """tape share ≤30% — мягкая рекомендация автора (не запрет)."""

    def _t52(self):
        return json.loads((ROOT / "batches" / "T5-52" / "contract.json")
                          .read_text(encoding="utf-8"))

    def test_t552_tape_share_reported(self):
        rep = pol.main_rplus_advisory(self._t52())
        self.assertEqual(rep["tape_share_verdict"], "TAPE_OVER_SOFT")
        self.assertEqual(rep["tape_share_pct"], 100.0)  # 2 из 2 — известный факт
        self.assertIn("tape_share_pct", rep)
        # REPORT-уровень: никаких FAIL/WARN из advisory
        self.assertNotIn("fail", rep)
        self.assertNotIn("warn", rep)

    def test_carrier_families_counted(self):
        rep = pol.main_rplus_advisory(self._t52())
        self.assertEqual(sum(rep["carrier_family_counts"].values()), 2)

    def test_notes_are_advisory_tone(self):
        rep = pol.main_rplus_advisory(self._t52())
        joined = " ".join(rep["notes"])
        self.assertIn("мягкая", joined)   # мягкая цель, не закон


class TestOracleUsageReport(unittest.TestCase):
    """Oracle-реестры в реальном планировании партии (REPORT)."""

    def test_no_refs_on_historical(self):
        con = json.loads((ROOT / "batches" / "T5-52" / "contract.json")
                         .read_text(encoding="utf-8"))
        rep = pol.oracle_usage_report(con)
        self.assertEqual(rep["total_refs"], 0)
        self.assertEqual(rep["slots_with_oracle"], 0)

    def test_refs_aggregated(self):
        con = {"concepts": [
            {"id": "P01", "oracle": {"fet": ["FET-18"],
                                      "combo": ["C02", "C02"],
                                      "fragments": ["FR-01"],
                                      "seeds": ["S01"]}},
            {"id": "P25", "oracle": {"fet": ["FET-18", "FET-20"],
                                      "combo": ["C30"]}},
        ]}
        rep = pol.oracle_usage_report(con)
        self.assertEqual(rep["slots_with_oracle"], 2)
        self.assertEqual(rep["used"]["fet"], ["FET-18", "FET-20"])
        self.assertEqual(rep["used"]["combos"], ["C02", "C30"])
        self.assertEqual(rep["used"]["fragments"], ["FR-01"])
        self.assertEqual(rep["used"]["seeds"], ["S01"])
        self.assertEqual(rep["total_refs"], 6)  # дубликаты сняты


class TestIntentChecklist8(unittest.TestCase):
    """INTENT_CHECKLIST 4 → 8 (глава 05; скоринг 0–8 остаётся у автора)."""

    def test_eight_items(self):
        self.assertEqual(len(abm.INTENT_CHECKLIST), 8)
        joined = " ".join(abm.INTENT_CHECKLIST)
        for anchor in ("gaze", "contact", "axis", "atmosphere",
                       "who-heat-for", "body-verb", "wardrobe-unstable",
                       "face-micro"):
            self.assertIn(anchor, joined)

    def test_intent_hint_still_works(self):
        hint = abm.intent_hint("mesh-knots")
        self.assertIn("двойная оценка", hint)
        self.assertIn("who-heat-for", hint)
        self.assertEqual(hint.count("\n  "), 9)  # шапка + 8 пунктов чеклиста


if __name__ == "__main__":
    unittest.main()

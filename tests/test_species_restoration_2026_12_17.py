"""tests/test_species_restoration_2026_12_17.py — Species вернулся в проект.

Директива ILON «FULL INTEGRATION» §3 (2026-12-17): Species (кины) —
восстановленная подсистема планирования V2.

Закрепляет:
  1. реестр data/species.json — байт-в-байт перенос races[] из V1-снимка
     (74 записи; законы BAN-01..04 и карантин R30 не тронуты);
  2. решение kin_race-строки канона в id реестра (Hana → R37);
  3. анатомические pos_tags расы — для сборки POS (не wardrobe, не
     аксессуары);
  4. diversity_report несёт species-метрику (REPORT, не гейт);
  5. species-секции печатаются ТОЛЬКО у партий с маркером species_epoch
     (исторические артефакты не перегенерируются; замороженные
     байт-в-байт).
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import species as sp                     # noqa: E402
from core import quality as q                      # noqa: E402
from core import concepts as cn                    # noqa: E402
from core import batch as cb                       # noqa: E402
from core import characters as cc                  # noqa: E402


class TestSpeciesFund(unittest.TestCase):
    """Реестр: инварианты и происхождение."""

    def test_fund_size_and_statuses(self):
        a = sp.audit()
        self.assertEqual(a["fund_total"], 74)
        self.assertEqual(a["statuses"],
                         {"active": 67, "gold": 2, "banned": 4, "quarantine": 1})

    def test_registry_laws_unchanged(self):
        self.assertEqual(sp.validate(), [])
        banned = sorted(r["id"] for r in sp.races() if r["status"] == "banned")
        self.assertEqual(banned, ["BAN-01", "BAN-02", "BAN-03", "BAN-04"])
        self.assertEqual(
            [r["id"] for r in sp.races() if r["status"] == "quarantine"],
            ["R30"])  # Frog-kin карантин (вердикт T5-07)

    def test_byte_transfer_from_v1_snapshot(self):
        """races[] перенесены байт-в-байт: без новых имён и правок полей."""
        v1 = json.loads((ROOT / "thread5" / "specs" / "races.json")
                         .read_text(encoding="utf-8"))
        v2 = json.loads((ROOT / "data" / "species.json").read_text(encoding="utf-8"))
        self.assertEqual(v2["races"], v1["races"])
        self.assertEqual(v2["source"]["registry"],
                         "thread5/specs/races.json (снимок V1, READ ONLY)")

    def test_plannable_excludes_banned_and_quarantine(self):
        ids = {r["id"] for r in sp.plannable()}
        self.assertNotIn("R30", ids)
        for banned in ("BAN-01", "BAN-02", "BAN-03", "BAN-04"):
            self.assertNotIn(banned, ids)
        self.assertIn("R01", ids)  # человек — плановая запись


class TestSpeciesResolution(unittest.TestCase):
    """Решение канона персонажа в реестр (единая точка истины — kin_race)."""

    def test_hana_is_succubus_kin(self):
        cs = sp.character_species("hana")
        self.assertEqual(cs["id"], "R37")
        self.assertEqual(cs["race"]["name"], "Succubus-kin")

    def test_meine_is_marionette(self):
        self.assertEqual(sp.character_species("meine")["id"], "R44")

    def test_human_and_none_resolve_to_none(self):
        self.assertIsNone(sp.resolve(None))
        self.assertIsNone(sp.resolve("—"))
        self.assertIsNone(
            sp.resolve("human (T5-22 P16: «— (human; candy решает)») — "
                       "без кин-анатомии"))
        self.assertIsNone(sp.character_species("miyu"))  # человек, штатно

    def test_unknown_character_returns_none(self):
        self.assertIsNone(sp.character_species("no-such-id"))

    def test_pos_tags_are_anatomy(self):
        tags = sp.pos_tags(["R03"])
        self.assertTrue(tags)
        self.assertTrue(any("fox" in t for t in tags))  # анатомия расы
        # banned расы не дают тегов никогда
        self.assertEqual(sp.pos_tags(["BAN-01"]), [])
        self.assertEqual(sp.pos_tags(["R30"]), [])  # карантин


class TestSpeciesInDiversityReport(unittest.TestCase):
    """Species-метрика — часть отчёта разнообразия (REPORT, не гейт)."""

    def _concept(self, cid="P25", species_id=None, character_id=None):
        return {
            "id": cid, "class": "EXP", "character_id": character_id,
            "situation": "тестовая ситуация слота с достаточной длиной",
            "carrier_family": "mesh", "beat": "deal",
            "species_id": species_id,
            "recipe": {"y_card": None, "shot": "cowboy", "angle": "front",
                       "framing": None, "pose_ref": None,
                       "carrier_refs": [], "affect_ref": "level-calm",
                       "light": "LT05", "weave_text": None},
            "palette_id": "P54_ART_DECO_PLATINUM",
        }

    def test_report_counts_planned_species(self):
        cs = [self._concept("P25", species_id="R03"),
              self._concept("P26", species_id="R03"),
              self._concept("P27", species_id="R50")]
        dr = q.diversity_report(cs)
        self.assertEqual(dr["species"]["slots_with_species"], 3)
        self.assertEqual(dr["species"]["distinct_species"], 2)
        self.assertEqual(dr["species"]["species_counts"], {"R03": 2, "R50": 1})
        self.assertEqual(dr["species"]["human_or_plain_slots"], 0)

    def test_oc_species_resolved_from_canon(self):
        cs = [self._concept("P01", character_id="hana")]
        dr = q.diversity_report(cs)
        self.assertEqual(dr["species"]["slot_species"], {"P01": "R37"})

    def test_slots_without_species_are_normal(self):
        cs = [self._concept("P25")]
        dr = q.diversity_report(cs)
        self.assertEqual(dr["species"]["slots_with_species"], 0)
        self.assertEqual(dr["species"]["human_or_plain_slots"], 1)


class TestSpeciesEpochGate(unittest.TestCase):
    """species_epoch: секция — только у новых партий; история не меняется."""

    def _render(self, contract):
        gates = q.lint_gates(contract, cc.load_core(), cc.project())
        return cb.render_gate_report(contract, gates)

    def test_historical_batch_renders_without_species_line(self):
        contract = json.loads(
            (cb.BATCHES / "T5-52" / "contract.json").read_text(encoding="utf-8"))
        text = self._render(contract)
        self.assertNotIn("Species:", text)   # нет маркера — нет секции

    def test_epoch_marker_enables_species_line(self):
        contract = json.loads(
            (cb.BATCHES / "T5-52" / "contract.json").read_text(encoding="utf-8"))
        contract["species_epoch"] = "SPECIES-1"
        for c in contract["concepts"][3:6]:
            c["species_id"] = "R03"
        text = self._render(contract)
        self.assertIn("Species:", text)
        self.assertIn("R03", text)

    def test_concepts_sheet_species_only_with_epoch(self):
        contract = json.loads(
            (cb.BATCHES / "T5-52" / "contract.json").read_text(encoding="utf-8"))
        base = cn.render_concepts_md(contract)
        self.assertNotIn("Species:", base)
        contract["species_epoch"] = "SPECIES-1"
        for c in contract["concepts"][3:5]:
            c["species_id"] = "R24"
        self.assertIn("Species:", cn.render_concepts_md(contract))


class TestFrozenBatchesUntouched(unittest.TestCase):
    """Замороженные партии байт-в-байт (прецедент verify-only)."""

    def test_frozen_verify_only_still_byte_identical(self):
        res = cb.build("T5-42-beta")
        self.assertTrue(res.get("frozen"))
        res43 = cb.build("T5-43")
        self.assertTrue(res43.get("frozen"))


if __name__ == "__main__":
    unittest.main()

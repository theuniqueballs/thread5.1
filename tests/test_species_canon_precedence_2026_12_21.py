# -*- coding: utf-8 -*-
"""tests/test_species_canon_precedence_2026_12_21.py — регрессии CORE
HARDENING Stage 3 (H3): Species precedence + финальный canon-audit.

Требования брифа §H3:
  1. character_id с canonical R19 + planned R37 → конфликт/blocked,
     R37 НЕ попадает в POS;
  2. canonical + тот же planned → штатная проводка;
  3. canonical без расы + planned nonhuman → author review (вид не
     назначается молча);
  4. anonymous + valid species_id → Species применяется;
  5. banned/quarantine → ни одного вида в POS, blocked;
  6. mandatory identity/body locks сохраняются после wiring (audit
     молчит при полных локах — WARN при потере);
  7. POS содержит обязательные horns, NEG «no horns» НЕ-гард →
     конфликт (HOLD-кандидат); «no horns»-гард персонажа — легален;
  8. системный тег против канона не проходит незамеченным (banned
     путь + lock-потеря ловятся аудитом).

Инертность истории: 0 mismatch species_id↔канон по всей истории
(101 концепт; снято Stage 3) — проверки не меняют исторические
артефакты; контракт без wiring-маркеров — аудит пуст.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import species as sp          # noqa: E402
from core import characters as cc       # noqa: E402
from core.prompt_prep import prepare_contract  # noqa: E402


def _slot(sid="P01", pos=None, neg=None):
    return {"id": sid, "claim": "R+",
            "pos": pos if pos is not None else {},
            "neg": neg if neg is not None else {}}


class TestSpeciesPrecedence(unittest.TestCase):
    """H3.1: канон персонажа — источник истины расы."""

    def test_canonical_r19_vs_planned_r37_conflict(self):
        """liebe (R19 Cecaelia) + planned R37 → blocked-конфликт,
        плановая раса НЕ в POS, канон НЕ подменён."""
        slot = _slot(pos={"body": ["calm posture"]})
        concept = {"id": "P01", "character_id": "liebe",
                   "species_id": "R37"}
        w = sp.wire_slot_species(slot, concept)
        self.assertIsNotNone(w)
        self.assertIn("blocked", w)
        self.assertIn("NEEDS AUTHOR REVIEW", w["blocked"])
        body = " ".join(slot["pos"].get("body") or [])
        self.assertNotIn("horns", body,
                         "плановая R37-анатомия протекла в POS")
        # POS не получил и канонную проводку (конфликт блокирует выпуск)
        self.assertNotIn(sp.get("R19")["pos_tags"][0],
                         (slot["pos"].get("body") or []))

    def test_canonical_same_planned_ok(self):
        """liebe + planned R19 (совпадение) — штатная проводка каноном."""
        slot = _slot()
        concept = {"id": "P01", "character_id": "liebe",
                   "species_id": "R19"}
        w = sp.wire_slot_species(slot, concept)
        self.assertNotIn("blocked", w)
        self.assertEqual(w["race"], "R19")
        self.assertIn("канон OC", w["origin"])

    def test_canonical_human_planned_nonhuman_author_review(self):
        """sue (канон, без расы) + planned R37 → author review, вид НЕ
        назначается молча (анатомия succubus НЕ в POS)."""
        slot = _slot(pos={"body": ["calm posture"]})
        concept = {"id": "P01", "character_id": "sue",
                   "species_id": "R37"}
        w = sp.wire_slot_species(slot, concept)
        self.assertIsNotNone(w)
        self.assertIn("blocked", w)
        self.assertIn("NEEDS AUTHOR REVIEW", w["blocked"])
        body = " ".join(slot["pos"].get("body") or [])
        self.assertNotIn("horns", body)
        self.assertNotIn("tail", body)

    def test_anonymous_planned_species_applied(self):
        """Анонимный (character_id=None) + species_id → раса применяется
        по действующим правилам (R37 active)."""
        slot = _slot()
        concept = {"id": "P01", "character_id": None,
                   "species_id": "R37"}
        w = sp.wire_slot_species(slot, concept)
        self.assertNotIn("blocked", w)
        self.assertEqual(w["race"], "R37")
        self.assertTrue(w["body_tags"],
                        "анатомия вида обязана вписаться в body")
        self.assertIn("succubus", (w.get("identity_clarifier") or ""))

    def test_banned_species_blocked(self):
        """BAN-01..04/quarantine — ни одного вида в POS, blocked."""
        for rid in ("BAN-01", "BAN-02", "BAN-03", "BAN-04", "R30"):
            with self.subTest(race=rid):
                slot = _slot(pos={"body": []})
                concept = {"id": "P01", "species_id": rid}
                w = sp.wire_slot_species(slot, concept)
                self.assertIsNotNone(w)
                self.assertIn("blocked", w)
                self.assertEqual(slot["pos"]["body"], [])


class TestFinalCanonAudit(unittest.TestCase):
    """H3.2: канон-аудит подготовленного prompt (после всей проводки)."""

    def _contract(self, pos, neg, markers=True):
        return {
            "concepts": [{"id": "P01", "character_id": "hana"}],
            "slots": [{"id": "P01", "claim": "R+", "character_id": "hana",
                        "pos": pos, "neg": neg,
                        "pos_text": "", "neg_text": ""}],
            **({"species_pos_wiring": True} if markers else {}),
        }

    def _fill_texts(self, contract):
        from core import prompt as pp
        for s in contract["slots"]:
            s["pos_text"] = pp.assemble_pos(s.get("pos") or {})
            s["neg_text"] = pp.assemble_neg(s.get("neg") or {})
        return contract

    def test_full_locks_audit_silent(self):
        """Полные лока+гарды hana после wiring — аудит молчит."""
        pos = {}
        for field, units in cc.locked_pos_units("hana").items():
            pos[field] = list(units)
        neg = {"extra": list(cc.character_neg_guards("hana"))}
        contract = self._fill_texts(self._contract(pos, neg))
        self.assertEqual(sp.final_canon_audit(contract), [])

    def test_lost_lock_warns(self):
        """Mandatory lock потерян проводкой — громкий WARN."""
        pos = {"identity": ["placeholder"], "body": []}
        neg = {"extra": list(cc.character_neg_guards("hana"))}
        contract = self._fill_texts(self._contract(pos, neg))
        problems = sp.final_canon_audit(contract)
        self.assertTrue(any("horns" in p for p in problems),
                        "потеря lock «horns» не поймана")
        self.assertTrue(all(p.startswith("canonAudit:") for p in problems))

    def test_lost_guard_warns(self):
        """Обязательный NEG-гард потерян — WARN."""
        pos = {f: list(u) for f, u in
               cc.locked_pos_units("hana").items()}
        neg = {"extra": []}
        contract = self._fill_texts(self._contract(pos, neg))
        problems = sp.final_canon_audit(contract)
        self.assertTrue(any("NEG-гард" in p for p in problems))

    def test_inversion_conflict_and_guard_exception(self):
        """«without horns» в NEG — НЕ гарда hana → конфликт POS↔NEG;
        «no horns» — гард (guard-исключение) → легально."""
        pos = {f: list(u) for f, u in
               cc.locked_pos_units("hana").items()}
        # 1) инверсный оборот, не входящий в гарды персонажа
        neg = {"extra": list(cc.character_neg_guards("hana")) +
               ["without horns"]}
        contract = self._fill_texts(self._contract(pos, neg))
        problems = sp.final_canon_audit(contract)
        self.assertTrue(
            any("инверсия" in p and "without horns" in p
                for p in problems),
            "«without horns» (не гард) не пойман как инверсия")
        # 2) инверсный оборот — сам гард («no horns» у hana) → легален
        neg2 = {"extra": list(cc.character_neg_guards("hana"))}
        contract2 = self._fill_texts(self._contract(pos, neg2))
        self.assertEqual(sp.final_canon_audit(contract2), [],
                         "guard-исключение нарушено: «no horns»-гард "
                         "ошибочно признан инверсией")

    def test_audit_inert_without_markers(self):
        """Контракт без wiring-маркеров — аудит пуст (история инертна)."""
        pos = {"identity": ["placeholder"]}
        contract = self._contract(pos, {"extra": []}, markers=False)
        self._fill_texts(contract)
        self.assertEqual(sp.final_canon_audit(contract), [])


class TestPrepareCarriesCanonAudit(unittest.TestCase):
    """Подготовительный слой несёт canon_audit (build/CLI единый путь)."""

    def test_prep_returns_canon_audit(self):
        import json
        raw = json.loads(
            (ROOT / "batches" / "T5-56" / "contract.json").read_text(
                encoding="utf-8"))
        prep = prepare_contract(raw, batch_id="T5-56", frozen=False)
        self.assertIn("canon_audit", prep)
        self.assertIsInstance(prep["canon_audit"], list)
        # инертность партии без маркеров
        raw47 = json.loads(
            (ROOT / "batches" / "T5-47" / "contract.json").read_text(
                encoding="utf-8"))
        prep47 = prepare_contract(raw47, batch_id="T5-47", frozen=False)
        self.assertEqual(prep47["canon_audit"], [])


if __name__ == "__main__":
    unittest.main()

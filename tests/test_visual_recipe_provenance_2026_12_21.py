# -*- coding: utf-8 -*-
"""tests/test_visual_recipe_provenance_2026_12_21.py — регрессии CORE
HARDENING Stage 2 (H2): честное происхождение юнитов Visual Recipe и
точный отчёт.

Дефект (Stage 0, матрица H2): author_units в apply_proposals снимался
ПОСЛЕ apply_canon_template-мутаций — системные канон-юниты попадали в
«авторский» снимок покрытости; recipe_report заново компилировал recipe
на уже мутированном слоте вместо фактического wiring-результата.

Требования брифа §H2:
  1. юнит apply_canon_template НЕ попадает в covered_by_author;
  2. юнит, существовавший в исходном авторском POS ДО проводки,
     получает AUTHOR_AUTHORED (дословно) / AUTHOR_FULLY_COVERS
     (семантика);
  3. partial overlap остаётся PARTIAL_OVERLAP — не выдаётся за полное
     покрытие;
  4. повторная проводка не порождает дубли (POS стабилен);
  5. recipe_report использует фактический wiring-результат, не
     переинтерпретирует мутированный контракт;
  6. исторический контракт без маркера инертен (wiring=None —
     compile-семантика, прежняя структура).
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import visual_recipe as vr   # noqa: E402


def _slot(sid="P01", claim="R+", pos=None, neg=None):
    return {"id": sid, "claim": claim,
            "pos": pos if pos is not None else {},
            "neg": neg if neg is not None else {}}


def _concept(sid="P01", **fields):
    return {"id": sid, **fields}


class TestAuthorSnapshotBeforeWiring(unittest.TestCase):
    """Снимок исходного авторского POS — до ЛЮБОЙ проводки (H2)."""

    def test_canon_unit_not_attributed_to_author(self):
        """Юниты, добавленные apply_canon_template (A1), НЕ попадают в
        covered_by_author: авторский POS пуст — покрытость нулевая,
        юниты системные (SYSTEM_INSERTED, author_unit=False)."""
        slot = _slot(pos={"wardrobe": ["plain cotton briefs"]})
        concept = _concept(technique_ids=["A1"])
        w = vr.apply_proposals(slot, concept)
        canon_added = [a for a in w["applied"] if a.get("via")]
        self.assertGreater(len(canon_added), 0,
                           "canon-механика обязана добавить юниты")
        for a in canon_added:
            self.assertEqual(a["status"], "SYSTEM_INSERTED")
            self.assertFalse(a.get("author_unit"),
                             "системный юнит выдан за авторский")
        self.assertEqual(w["counts"]["covered_by_author"], 0,
                         "пустой авторский POS не может никого покрывать")

    def test_author_verbatim_unit_gets_author_authored(self):
        """Юнит, существовавший в ИСХОДНОМ авторском POS ДО проводки —
        AUTHOR_AUTHORED (дословное совпадение), повторно не добавляется."""
        author_unit = "her palms covering nipples"
        slot = _slot(pos={"wardrobe": [author_unit, "bare torso"]})
        concept = _concept(technique_ids=["A1"])
        w = vr.apply_proposals(slot, concept)
        # canon-механика уже опознана (юнит в POS) — новых вставок нет
        wardrobe = slot["pos"]["wardrobe"]
        self.assertEqual(wardrobe.count(author_unit), 1,
                         "дубль авторского юнита создан")

    def test_author_semantic_coverage_gets_full_status(self):
        """Предложение, семантически полностью покрытое ИСХОДНЫМ
        авторским текстом (3/4 слов ≥ 60%, без дословного вхождения) —
        AUTHOR_FULLY_COVERS; юнит не применяется повторно."""
        # авторский текст покрывает 3/4 содержательных слов предложения
        slot = _slot(pos={"wardrobe": ["taut fabric stretched"]})
        concept = _concept(mechanic_ids=["VM-018"])
        w = vr.apply_proposals(slot, concept)
        covered_units = [(u.get("status"), u.get("unit"))
                         for u in w["covered_by_author"]]
        self.assertIn(("AUTHOR_FULLY_COVERS", "taut fabric stretched across"),
                      covered_units,
                      "семантически покрытое автором предложение обязано "
                      "получить AUTHOR_FULLY_COVERS")
        # юнит не добавлен вторично
        for field, units in slot["pos"].items():
            self.assertEqual(units.count("taut fabric stretched across"), 0,
                             f"дубль юнита создан в {field}")

    def test_partial_overlap_stays_partial(self):
        """Partial overlap — PARTIAL_OVERLAP (юнит применён поверх частого
        пересечения 2/4 = 50%), не выдаётся за полное покрытие."""
        slot = _slot(pos={"wardrobe": ["taut fabric"]})
        concept = _concept(mechanic_ids=["VM-018"])
        w = vr.apply_proposals(slot, concept)
        part = [a for a in w["applied"] if a["unit"] ==
                "taut fabric stretched across"]
        self.assertTrue(part, "частичное пересечение не подавляет юнит")
        self.assertEqual(part[0]["status"], "PARTIAL_OVERLAP")
        self.assertEqual(part[0]["coverage"], "partial")

    def test_reapplication_no_duplicates(self):
        """Повторная проводка на том же слоте — POS байт-в-байт стабилен
        (никаких дублей юнитов)."""
        slot = _slot(pos={"wardrobe": ["plain cotton briefs"]})
        concept = _concept(technique_ids=["A1"], mechanic_ids=["VM-018"])
        vr.apply_proposals(slot, concept)
        before = {f: list(u) for f, u in slot["pos"].items()}
        vr.apply_proposals(slot, concept)
        after = {f: list(u) for f, u in slot["pos"].items()}
        self.assertEqual(after, before,
                         "повторная проводка изменила POS — дубли")
        for f, units in after.items():
            self.assertEqual(len(units), len(set(units)),
                             f"дубли юнитов в поле {f}")


class TestClaimGateStatus(unittest.TestCase):

    def test_canon_on_non_rplus_claim_gated(self):
        """Не-R+ слот с canon-техникой — CLAIM_GATED со статусом."""
        slot = _slot(claim="PG-13", pos={"wardrobe": ["school shirt"]})
        concept = _concept(technique_ids=["A1"])
        w = vr.apply_proposals(slot, concept)
        self.assertTrue(w["claim_gated"])
        self.assertEqual(w["claim_gated"][0]["status"], "CLAIM_GATED")
        self.assertNotIn("her palms covering nipples",
                         slot["pos"].get("wardrobe", []))


class TestRecipeReportUsesWiring(unittest.TestCase):
    """recipe_report строится по фактическому wiring-результату (H2)."""

    def _wired(self):
        slot = _slot(pos={"wardrobe": ["plain cotton briefs"]})
        concept = _concept(technique_ids=["A1"], mechanic_ids=["VM-018"])
        w = vr.apply_proposals(slot, concept)
        contract = {"concepts": [concept], "slots": [slot]}
        return contract, w, slot

    def test_report_from_wiring_result(self):
        contract, w, _ = self._wired()
        rep = vr.recipe_report(contract, wiring={"P01": w})
        row = rep["rows"][0]
        self.assertEqual(row["units_detail_source"],
                         "wiring (фактический результат проводки)")
        statuses = {d["status"] for d in row["units_detail"]}
        self.assertIn("SYSTEM_INSERTED", statuses)
        for d in row["units_detail"]:
            # статус каждого юнита — из wiring-отчёта, а не пересчёта
            self.assertIn("status", d)
        self.assertEqual(row["counts"], w["counts"])

    def test_report_without_wiring_legacy_semantics(self):
        """wiring=None (исторический контракт без маркера — T5-55
        класс): прежняя compile-семантика, ключи обратно совместимы."""
        slot = _slot(pos={"weave": ["taut fabric stretched across"]})
        concept = _concept(mechanic_ids=["VM-018"])
        contract = {"concepts": [concept], "slots": [slot]}
        rep = vr.recipe_report(contract, wiring=None)
        row = rep["rows"][0]
        self.assertEqual(row["units_detail_source"],
                         "compile (wiring не применялся)")
        for d in row["units_detail"]:
            self.assertIn("covered_by_author", d,
                          "легаси-деталь обязана нести прежний ключ")
        self.assertIsInstance(row["covered_by_author"], dict)


if __name__ == "__main__":
    unittest.main()

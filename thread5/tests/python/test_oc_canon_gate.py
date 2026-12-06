"""Юнит-тесты ocCanonGate (gates.json 1.34.0) — вердикт T5-38
«JOURNEY TO THE NEVERLAND» (2026-12-01).

Инцидент: P01–P03 (Serenity / E-Girl / Purple Bitch) собраны как OC-слоты
по именам, которых НЕТ в specs/oc-canon.json — писец разработал внешность
и образы вместо использования действующего канона; имена не совпали ни с
одной активной записью, слоты молча посчитались мейнами (is_oc_slot
матчит по канонным именам). Автор: «Serenity, E-Girl и Purple Bitch не
должны автоматически становиться новыми OC… Не считать рендер
автоматическим основанием для канонизации персонажа. Если обозначение из
брифа не удаётся сопоставить с существующим OC, не придумывать нового
персонажа. Зафиксировать проблему и запросить уточнение».

Закон: OC-слоты только из ДЕЙСТВУЮЩЕГО канона (active=true); новый OC —
прямым приказом автора; рендер не канонизирует. Имя в OC-позиции скобок,
не числящееся в каноне/ростере/реестре рас — FAIL с T5-39 (класс
«запрещено», прецедент жанрового гейта SO v1.7.2); --retro — WARN,
история не переписывается (AGENTS №3).
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import gates  # noqa: E402


def _slot(paren):
    s = gates.Slot("01", "slug", paren, "")
    s.pos = "test"
    s.pos_lines = ["test"]
    s.neg = ""
    s.neg_lines = [""]
    return s


class TestOcCanonGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = gates.GATES["ocCanonGate"]
        assert cls.cfg["applyFrom"] == 39

    def run_gate(self, slots, batch_no=39, retro=False):
        warns, fails = [], []
        st = gates.check_oc_canon(slots, warns, fails, batch_no, retro)
        return st, [f for f in fails if f[1] == "oc-canon"], \
            [w for w in warns if w[1] == "oc-canon"]

    def test_unknown_name_fails_from_39(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · Serenity · R+ · Y528 · P27_VOID)")])
        self.assertEqual(st["mode"], "FAIL")
        self.assertEqual(st["unknown"], 1)
        self.assertEqual(len(fails), 1)
        self.assertIn("Serenity", fails[0][2])
        self.assertIn("запрещён", fails[0][2])

    def test_canon_name_passes(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · Sue · R+ · Y528 · P27_VOID)")])
        self.assertEqual(st["unknown"], 0)
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])
        self.assertEqual(st["name_claims"], 1)

    def test_two_word_canon_name_passes(self):
        st, fails, _ = self.run_gate(
            [_slot("(EXQUISITE · Nun Harrow · R+ · Y15 · P289)")])
        self.assertEqual(fails, [])

    def test_retro_is_warn_not_fail(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · Purple Bitch · R+ · Y565)")], batch_no=38,
            retro=True)
        self.assertEqual(st["mode"], "RETRO-WARN")
        self.assertEqual(fails, [])
        self.assertEqual(len(warns), 1)
        self.assertIn("Purple Bitch", warns[0][2])

    def test_era_before_39_silent(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · E-Girl · R+ · Y572)")], batch_no=38)
        self.assertEqual(st["mode"], "silent")
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_races_are_not_names(self):
        parens = [
            "(EXQUISITE · R13 · R+ · Y522 · P11_OCEAN)",
            "(VOLT · Merfolk-adapt R13 · R · Y83)",
            "(NICHE · elf R02 · R · Y57)",
            "(EXP · human pair · R+ · Y582)",
            "(VOLT · human · R · Y64)",
            "(EXP · Bat-kin R11 · R · Y55)",
            "(VOLT · Porcelain-doll R15 · R · Y135)",
            "(NICHE · Slime-girl R25 · R · Y94)",
            "(REGRESSION · VOLT · R · Y37)",
            "(EXP · CONTROL · human · R+ · Y521)",
            "(NICHE · VOLT · R · Y46)",
            "(EXP · ultra-NICHE · R · Y49)",
        ]
        st, fails, warns = self.run_gate([_slot(p) for p in parens])
        self.assertEqual(st["name_claims"], 0, parens)
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_y_cards_and_codes_are_not_names(self):
        parens = [
            "(EXP · Y531 KISS-THREAD · R+ · P107)",
            "(VOLT · — · R · Y30)",
        ]
        st, fails, _ = self.run_gate([_slot(p) for p in parens])
        self.assertEqual(st["name_claims"], 0)

    def test_dormant_record_warns(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · Rae · R+ · Y528 · P27_VOID)")])
        self.assertEqual(fails, [])
        self.assertEqual(len(warns), 1)
        self.assertIn("НЕ активна", warns[0][2])

    def test_special_roster_guest_passes(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · Hecate · R+ · Y531 · P230)")])
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_composite_reference_to_canon_passes(self):
        st, fails, _ = self.run_gate(
            [_slot("(VOLT · Sue × Azy · R+ · Y91)")])
        self.assertEqual(fails, [])

    def test_t5_38_real_batch_retro_shows_three(self):
        """Интеграционный: живой файл T5-38 — retro-режим находит ровно
        P01/P02/P03 (Serenity, E-Girl, Purple Bitch)."""
        path = ROOT / "batches" / "T5-38.md"
        if not path.is_file():
            self.skipTest("batches/T5-38.md не найден")
        text, header, slots = gates.parse_batch(path)
        self.assertGreaterEqual(len(slots), 34)
        st, fails, warns = self.run_gate(slots, batch_no=38, retro=True)
        self.assertEqual(st["mode"], "RETRO-WARN")
        ids = sorted({w[0] for w in warns})
        self.assertEqual(ids, ["P01", "P02", "P03"], ids)
        names = " | ".join(w[2] for w in warns)
        for name in ("Serenity", "E-Girl", "Purple Bitch"):
            self.assertIn(name, names)

    def test_t5_38_live_from_39_would_fail(self):
        path = ROOT / "batches" / "T5-38.md"
        if not path.is_file():
            self.skipTest("batches/T5-38.md не найден")
        text, header, slots = gates.parse_batch(path)
        st, fails, _ = self.run_gate(slots, batch_no=39)
        self.assertEqual(len(fails), 3)

    def test_older_batches_have_no_unknown_names(self):
        """Регресс: батчи эры канона (T5-30…T5-37) не рождают ложных
        срабатываний в живом режиме 39 — имена там канонные или расовые."""
        for bn in (30, 31, 33, 36, 37):
            path = ROOT / "batches" / f"T5-{bn}.md"
            if not path.is_file():
                continue
            text, header, slots = gates.parse_batch(path)
            if not slots:
                continue
            st, fails, warns = self.run_gate(slots, batch_no=39)
            self.assertEqual(
                fails, [], f"T5-{bn}: ложный FAIL ocCanon — {fails[:2]}")


if __name__ == "__main__":
    unittest.main()

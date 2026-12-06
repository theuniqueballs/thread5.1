"""Юнит-тесты устава SO-дорожки (gates.json 1.31.0) — тикеты #8/#9.

В62 specialCharter (анти-фриланс): SO-NN ≥ applyFromSo 22 обязан нести
жанр из словаря T5 (EXQUISITE/OC/EXP/VOLT/NICHE; ICON и прочие спец-жанры
запрещены — иконка бота = EXQUISITE · канон-ран) и вербатим заказа в
шапке (маркер SPECIAL ORDER + цитата-гильеметы ≥ minQuoteChars до
разделителя ORDER). SO-13…21 — легаси, история заперта.

Тикет #8 (SO = полная машина): batch_number() маппит special/SO-NN.md на
АКТУАЛЬНУЮ ЭРУ машины (последняя сданная партия + 1) — раньше SO получал
-1 и эра-гейты молчали; carrierTruth/nudeTruth обязаны гоняться на SO
(нулевые кейсы: мёртвый диалект и отсутствие носителей ловятся).
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import gates  # noqa: E402


def _slot(num, pos, neg="", genre="EXQUISITE", rating="R+"):
    # paren — содержимое СКОБОК (без самих скобок): parts[0] = жанр
    s = gates.Slot(f"{num:02d}", "slug",
                   f"{genre} · human · {rating} · test", "")
    s.pos = pos
    s.pos_lines = pos.splitlines() or [pos]
    s.neg = neg
    s.neg_lines = neg.splitlines() or [neg]
    assert s.rating == rating, s.rating
    assert s.genre == genre, s.genre
    return s


def _write_so(tmp_path, so_no, genre="EXQUISITE", quote=True, pos="",
              rating="R+"):
    d = tmp_path / "special"
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"SO-{so_no}.md"
    verb = ("SPECIAL ORDER — заказ автора (чат 2026-11-28, вербатим):\n\n"
            "«сделай мне картинку, пожалуйста, вот такую»\n" if quote else
            "заказ был в чате\n")
    p.write_text(
        f"# SO-{so_no} — тест\n\n{verb}\n"
        "## Жанр\n\nИз словаря T5.\n\n"
        "════════════════════════════════════════\n"
        "ORDER — один слот\n"
        "════════════════════════════════════════\n\n"
        f"P01 — test-slug ({genre} · Test/OC · {rating} · тест)\n\n"
        f"POS:\n\n{pos}\n\nNEG:\n\nnothing\n",
        encoding="utf-8")
    return p


class TestSpecialCharterGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = gates.GATES["specialCharter"]

    def run_gate(self, path, slots=(), batch_no=99, retro=False):
        warns, fails = [], []
        st = gates.check_special_charter(path, list(slots), warns, fails,
                                         batch_no, retro)
        return st, warns, fails

    def test_spec_pin(self):
        self.assertEqual(gates.GATES.get("version"), "1.38.0")  # 1.38.0 — zero-appearance гостей (guestIdentity лексикон + порог стемов ≥1; charSpec освобождает Guest; приказ 2026-12-05 «никакого описания глаз, волос и других каких-то appearance в слотах с гостями»); 1.37.0 — SYSTEM REPAIR T5-40; 1.36.0 — SYSTEM REPAIR T5-40 (роли carrierTruth + ySync/yCover/abPair/guestIdentity/styleDrift/rplusMatrix/affect); 1.32.0 — арсенал-портфель + metaWords (вердикт T5-36, В63/В64)
        self.assertEqual(self.cfg["applyFromSo"], 22)
        self.assertEqual(self.cfg["minQuoteChars"], 20)
        self.assertEqual(self.cfg["mode"], "fail")
        self.assertEqual(
            sorted(g.upper() for g in self.cfg["genres"]),
            ["EXP", "EXQUISITE", "NICHE", "OC", "VOLT"])

    def test_genre_outside_vocabulary_is_caught(self):
        """Нулевой кейс №1 (приёмка #9): жанр вне словаря T5 → FAIL."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = _write_so(Path(td), 99, genre="ICON")
            st, warns, fails = self.run_gate(p, [_slot(1, "test", genre="ICON")])
            self.assertEqual(st["mode"], "on")
            self.assertEqual(st["genre_violations"], ["P01:ICON"])
            self.assertTrue(any(f[1] == "special-charter" for f in fails))
            self.assertEqual(warns, [])

    def test_verbatim_missing_is_caught(self):
        """Нулевой кейс №2 (приёмка #9): заказ без вербатима в шапке → FAIL."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = _write_so(Path(td), 99, quote=False)
            st, warns, fails = self.run_gate(p, [_slot(1, "test")])
            self.assertEqual(st["mode"], "on")
            self.assertFalse(st["verbatim_ok"])
            self.assertTrue(any(f[1] == "special-charter" for f in fails))
            # маркер SPECIAL ORDER есть, цитаты нет — сообщение называет причину
            msg = [f for f in fails if f[1] == "special-charter"][0][2]
            self.assertIn("цитаты-вербатима", msg)

    def test_compliant_order_passes(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = _write_so(Path(td), 99)
            st, warns, fails = self.run_gate(p, [_slot(1, "test")])
            self.assertEqual(st["mode"], "on")
            self.assertTrue(st["verbatim_ok"])
            self.assertEqual(st["genre_violations"], [])
            self.assertEqual(fails, [])

    def test_legacy_so_below_threshold_silent(self):
        """SO-13…21 — легаси (история заперта, тикет #9): устав молчит."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = _write_so(Path(td), 21, genre="ICON", quote=False)
            st, warns, fails = self.run_gate(p, [_slot(1, "t", genre="ICON")])
            self.assertEqual(st["mode"], "legacy")
            self.assertEqual(fails, [])
            self.assertEqual(warns, [])

    def test_non_so_file_silent(self):
        st, warns, fails = self.run_gate(Path("batches/T5-36.md"))
        self.assertEqual(st["mode"], "silent")
        self.assertEqual((warns, fails), ([], []))


class TestSoEraMapping(unittest.TestCase):
    """Тикет #8: SO живёт в актуальной эре — batch_number больше не -1."""

    def test_so_maps_to_current_era(self):
        era = gates.current_era()
        self.assertGreaterEqual(era, 37)  # T5-36 сдана — актуальная эра 37+
        self.assertEqual(gates.batch_number(Path("special/SO-99.md")), era)
        self.assertEqual(gates.batch_number(Path("special/SO-21.md")), era)
        # T5-номера не тронуты
        self.assertEqual(gates.batch_number(Path("batches/T5-36.md")), 36)
        # чужие файлы — как раньше
        self.assertEqual(gates.batch_number(Path("batches/whatever.md")), -1)

    def test_current_era_is_last_delivered_plus_one(self):
        era = gates.current_era()
        rows = gates.t5delivery.delivered_batches(
            batch_dir=gates.ROOT / "batches")
        self.assertEqual(era, max(no for no, _ in rows) + 1)


class TestSoReceiptCarriers(unittest.TestCase):
    """Приёмка #8: «carrierTruth+nudeTruth гоняются на special/SO-*.md
    (тест на SO-квитанцию)» — на живом SO-24 (R+, danbooru-first)."""

    @classmethod
    def setUpClass(cls):
        cls.path = gates.ROOT / "special" / "SO-24.md"
        cls.text, cls.header, cls.slots = gates.parse_batch(cls.path)
        cls.batch_no = gates.batch_number(cls.path)
        assert len(cls.slots) >= 1, "SO-24 не парсится — тест-фикстура мертва"

    def test_era_gates_run_on_so(self):
        self.assertGreaterEqual(self.batch_no, 37)
        for name, fn in (("carrierTruth", gates.check_carrier_truth),
                         ("nudeTruth", gates.check_nude_truth)):
            warns, fails = [], []
            st = fn(self.slots, warns, fails, self.batch_no, False)
            self.assertEqual(st.get("mode"), "on", name)
            self.assertGreaterEqual(st.get("rplus_slots", 0), 1, name)
            self.assertGreaterEqual(st.get("passing", 0), 1, name)
            self.assertEqual(fails, [], name)

    def test_dead_dialect_so_order_is_caught(self):
        """Нулевой кейс №3 (приёмка #9): SO R+ без носителей В61 → ловится."""
        poetic = ("nothing underneath the soaked knit but the blue hour's "
                  "own patience, two soft crests printing through")
        slot = _slot(1, f"anime style, 1girl, {poetic}", genre="EXQUISITE")
        warns, fails = [], []
        st = gates.check_carrier_truth([slot], warns, fails,
                                       self.batch_no, False)
        self.assertEqual(st["rplus_slots"], 1)
        self.assertEqual(st["passing"], 0)
        self.assertEqual(st["dialect_only"], 1)
        # эра ≥ failFrom 36 — FAIL-режим, не WARN
        self.assertTrue(any(f[1] == "carrier-truth" for f in fails))
        # и В57 согласен: поэтическое отрицание не несёт ню-состояние
        warns2, fails2 = [], []
        st2 = gates.check_nude_truth([slot], warns2, fails2,
                                     self.batch_no, False)
        self.assertEqual(st2["poetic_only"], 1)


if __name__ == "__main__":
    unittest.main()

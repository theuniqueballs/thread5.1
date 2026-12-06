"""Юнит-тесты posFloors.metaWords (gates.json 1.32.0) — В64 ЛИТЕРАЛИСТИКА,
вердикт T5-36 (автор, дословно): «ты учитывай что модель - литеральная. Она
рисует расчёски ебаные от слова Brush, камеры рисует от слова Camera и всё
такое. Имей в виду!»

Закон: техника-слово, называющее физический предмет (camera, lens, brush,
film, photograph, canvas, easel, frame, vignette), в POS спавнит предмет —
WARN. Освобождения: [INTENTIONAL] (механизм приборных слов, T5-06) и
канонический носитель-фраза («camera between her knees», Закон 2 —
crotch-фрейминг). Эра: applyFrom 37 — T5-36 и старше задним числом не
бьются (AGENTS №3); SO-заказы (batch_no = последняя партия + 1) видят
проверку сразу.

Родственники класса: В17 псевдотекст, В23 frame-рамки, В24 тринкеты —
В64 обобщает их в один закон литеральности.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import gates  # noqa: E402


def _slot(num, pos, rating="R+"):
    s = gates.Slot(f"{num:02d}", "slug",
                   f"(VOLT · human · {rating} · test)", "")
    s.pos = pos
    s.pos_lines = pos.splitlines() or [pos]
    s.neg = ""
    s.neg_lines = [""]
    return s


class TestLiteralMetaWords(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = gates.GATES["posFloors"]

    def run_floors(self, slots, batch_no=37):
        warns = []
        gates.check_pos_floors(slots, "no batch header", [], warns, batch_no)
        return [w for w in warns if "модель литеральна" in w[2]]

    def test_spec_pin(self):
        self.assertEqual(gates.GATES.get("version"), "1.38.0")  # 1.38.0 — zero-appearance гостей (guestIdentity лексикон + порог стемов ≥1; charSpec освобождает Guest; приказ 2026-12-05 «никакого описания глаз, волос и других каких-то appearance в слотах с гостями»); 1.37.0 — SYSTEM REPAIR T5-40; 1.36.0 — SYSTEM REPAIR T5-40
        for w in ("camera", "brush", "lens", "film", "photograph", "frame",
                  "vignette", "canvas", "easel"):
            self.assertIn(w, self.cfg["metaWords"],
                          f"мета-слово «{w}» не в словаре (В64)")
        self.assertEqual(self.cfg["metaWordsApplyFrom"], 37)

    def test_camera_word_warns(self):
        """Вердикт T5-36 дословно: «камеры рисует от слова Camera»."""
        s = _slot(1, "1girl, solo, the camera holds still as she turns")
        hits = self.run_floors([s])
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0][0], "P01")
        self.assertIn("camera", hits[0][2])

    def test_brush_word_warns(self):
        """Вердикт T5-36 дословно: «расчёски ебаные от слова Brush»."""
        s = _slot(2, "1girl, solo, ink brush strokes across the wet sign")
        hits = self.run_floors([s])
        self.assertTrue(any("brush" in h[2] for h in hits))

    def test_viewpoint_words_clean(self):
        """Ракурс — точкой зрения (from below / over-shoulder / close on),
        не словом «camera» (В64.3): чистый POS молчит."""
        s = _slot(3, "1girl, solo, seen from below, over-shoulder, "
                     "close on her collarbone, full body profile")
        self.assertEqual(self.run_floors([s]), [])

    def test_intentional_exempts(self):
        """[INTENTIONAL] освобождает — механизм приборных слов (T5-06):
        санкционированный предмет легален (маркер — голой скобкой,
        как в приборных словах)."""
        s = _slot(4, "1girl, solo, she polishes an old camera on the bench "
                     "[INTENTIONAL]")
        self.assertEqual(self.run_floors([s]), [])

    def test_carrier_phrase_exempts(self):
        """Канонический носитель «camera between her knees» (Закон 2,
        crotch-фрейминг) — легальный спан, WARN не ставится."""
        s = _slot(5, "1girl, solo, camera between her knees, cameltoe, "
                     "covered nipples — the drift hem is the claim")
        self.assertEqual(self.run_floors([s]), [])

    def test_stray_camera_outside_carrier_span_still_warns(self):
        """Носитель-фраза освобождает только свой спан: отдельное «camera»
        в другой строке POS ловится."""
        s = _slot(6, "1girl, solo, camera between her knees, cameltoe; "
                     "scene line: the station camera blinks red at dawn")
        hits = self.run_floors([s])
        self.assertEqual(len(hits), 1)

    def test_era_silent_for_t5_36(self):
        """applyFrom 37: T5-36 сдана до закона — история не переписывается
        (AGENTS №3), партия закрыта вердиктом «батч нарисовали и забыли»;
        T5-37 видит проверку сразу."""
        s = _slot(7, "1girl, solo, the camera holds still as she turns")
        self.assertEqual(self.run_floors([s], batch_no=36), [])
        self.assertEqual(len(self.run_floors([s], batch_no=37)), 1)

    def test_frame_word_warns(self):
        """В23-класс (frame → рамки) вошёл в общий словарь В64."""
        s = _slot(8, "1girl, solo, her knees past the frame of the doorway")
        hits = self.run_floors([s])
        self.assertTrue(any("frame" in h[2] for h in hits))

    def test_word_boundary_no_false_positive(self):
        """Граница слова: «cams»/«brushed past»/«filmed» не матчатся
        слово-в-слово — WARN не ставится."""
        s = _slot(9, "1girl, solo, she brushed past the shelf, hand filmed "
                     "with flour, cams of the old mill behind her")
        self.assertEqual(self.run_floors([s]), [])


if __name__ == "__main__":
    unittest.main()

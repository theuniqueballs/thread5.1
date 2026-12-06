"""Юнит-тесты posFloors.metaphorObjects (gates.json 1.34.0 — пин обновлён с 1.33.0 — В66
«КАЖДОЕ СЛОВО РИСУЕТСЯ» / Prose PLUS v3 (срыв T5-37, 2026-11-30).

Инцидент: «fabric stretched taut across the chest map» (Y24 → P19,
вплетение 1:1) — модель нарисовала КАРТУ на груди. Автор: «Одно дело —
предложение про картинку, другое — засорять POS стихами».

Закон: метафора-объект = ложный объект в кадре. Два словаря:
- phrases — готовые метафоры и системная проза (chest map / elbow's map /
  map's every letter / no claim carried / no claim riding);
- nouns — предметные слова в переносном смысле о теле/ткани/свете
  (map/atlas/ledger/poem/verse/hymn/psalm/field).
Освобождение: [INTENTIONAL] (настоящий предмет сцены — карта на стене,
гроссбух на столе). Эра: applyFrom 38 — T5-37 сдана до закона, история
не переписывается (AGENTS №3); SO-заказы (batch_no = последняя партия + 1)
видят проверку сразу.

Родственники класса: В64 литералистика (metaWords — техника-слова),
В17 псевдотекст, В23 frame-рамки, В24 тринкеты — В66 расширяет класс
с техника-слов на ВСЕ предметные метафоры.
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


class TestMetaphorObjects(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = gates.GATES["posFloors"]

    def run_floors(self, slots, batch_no=38):
        warns = []
        gates.check_pos_floors(slots, "no batch header", [], warns, batch_no)
        return [w for w in warns if "В66" in w[2]]

    def test_spec_pin(self):
        self.assertEqual(gates.GATES.get("version"), "1.38.0")  # 1.38.0 — zero-appearance гостей (guestIdentity лексикон + порог стемов ≥1; charSpec освобождает Guest; приказ 2026-12-05 «никакого описания глаз, волос и других каких-то appearance в слотах с гостями»); 1.37.0 — SYSTEM REPAIR T5-40; 1.36.0 — SYSTEM REPAIR T5-40
        mo = self.cfg["metaphorObjects"]
        for ph in ("chest map", "elbow's map", "map's every letter",
                   "no claim carried", "no claim riding"):
            self.assertIn(ph, mo["phrases"],
                          f"фраза-метафора «{ph}» не в словаре (В66)")
        for noun in ("map", "atlas", "ledger", "poem", "verse", "hymn",
                     "psalm", "field"):
            self.assertIn(noun, mo["nouns"],
                          f"слово-предмет «{noun}» не в словаре (В66)")
        self.assertEqual(mo["applyFrom"], 38)

    def test_chest_map_phrase_warns(self):
        """Срыв T5-37 P19 дословно: карта на груди от «chest map»."""
        s = _slot(1, "1girl, solo, no bra under the hoodie, the fabric "
                     "stretched tight across the chest map, upper body")
        hits = self.run_floors([s])
        self.assertEqual(len(hits), 2)  # фраза + слово «map»
        self.assertTrue(any("chest map" in h[2] for h in hits))

    def test_poetic_period_phrase_warns(self):
        """Системная проза вместо заявки: «no claim carried — …» (×7 в
        T5-37) — WARN, подпись claim-строки не легализует период."""
        s = _slot(2, "1girl, solo, thin sundress printed close by the walk, "
                     "no claim carried — the dress is only cloth in the "
                     "moving warmth")
        hits = self.run_floors([s])
        self.assertTrue(any("no claim carried" in h[2] for h in hits))

    def test_claim_signature_clean(self):
        """Установленная подпись «— the X is the claim, Y-made» — легальна:
        служебное слово живёт в формате, не в периоде."""
        s = _slot(3, "1girl, solo, tight fabric on chest, nothing "
                     "underneath — the caught knit is the claim, walk-made")
        self.assertEqual(self.run_floors([s]), [])

    def test_replacement_formula_clean(self):
        """Формула замены автора (chest map → fabric stretched tight over
        the breasts / tight fabric on chest) — чистый POS молчит."""
        s = _slot(4, "1girl, solo, fabric stretched tight over the "
                     "breasts, no bra, the cloth clinging with each step")
        self.assertEqual(self.run_floors([s]), [])

    def test_noun_ledger_warns(self):
        """«her wet footprints keeping her ledger on the flagstones»
        (T5-37 P-класс) — ledger рисуется гроссбухом."""
        s = _slot(5, "1girl, solo, wet body, her wet footprints keeping "
                     "her ledger on the flagstones")
        hits = self.run_floors([s])
        self.assertTrue(any("ledger" in h[2] for h in hits))

    def test_real_prop_intentional_exempts(self):
        """Настоящий предмет сцены — [INTENTIONAL] (механизм приборных
        слов): гроссбух на столе и карта на стене легальны с пометкой."""
        s = _slot(6, "1girl, solo, the brass-clasped ledger open on the "
                     "desk, a map of the coast on the wall [INTENTIONAL]")
        self.assertEqual(self.run_floors([s]), [])

    def test_era_silent_for_t5_37(self):
        """applyFrom 38: T5-37 сдана до закона — история не переписывается
        (AGENTS №3); T5-38 видит проверку сразу."""
        s = _slot(7, "1girl, solo, fabric stretched taut across the "
                     "chest map, upper body")
        self.assertEqual(self.run_floors([s], batch_no=37), [])
        self.assertTrue(self.run_floors([s], batch_no=38))

    def test_word_boundary_no_false_positive(self):
        """Граница слова: «mapped»/«mapping her route»/«fielded» не
        матчатся слово-в-слово — WARN не ставится."""
        s = _slot(8, "1girl, solo, sunlight mapped across her shoulders, "
                     "she maps her way by the windows, fielding the view")
        self.assertEqual(self.run_floors([s]), [])

    def test_camera_word_still_warns_separately(self):
        """В64 не съеден В66: техника-слова живут своим словарём."""
        s = _slot(9, "1girl, solo, the camera holds still as she turns")
        warns = []
        gates.check_pos_floors([s], "no batch header", [], warns, 38)
        self.assertTrue(any("модель литеральна (В64)" in w[2]
                            for w in warns))
        self.assertFalse(any("В66" in w[2] for w in warns))


if __name__ == "__main__":
    unittest.main()

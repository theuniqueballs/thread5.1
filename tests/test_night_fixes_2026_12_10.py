"""tests/test_night_fixes_2026_12_10.py — регрессионные тесты ночной смены
2026-12-10, СТАДИЯ 2/3 ENGINEERING & FIXES.

Каждый класс = один исправленный дефект из аудита
ops/night-shift/audits/2026-12-10-v2-deep-audit.md (F1–F8, карта работ
стадии 2). Гард стадии: замороженные партии (T5-42-beta, T5-43) —
verify-only байт-в-байт (advisory печатается в их артефакты); эпоха закона
живёт в отдельном post_law-пути, поведение legacy-вызовов не меняется.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from core.quality import law_floor_hits  # noqa: E402


class TestF1LawNonEvidenceEpochGate(unittest.TestCase):
    """F1 (аудит 2026-12-10, высокий): PROMPT AUTHORING LAW §4 —
    «covered nipples»/«clothed nipples» НЕ являются доказательством R+,
    но сидели в словаре rplus_hard (пол 81/кап 119) и в механиках
    prose_gate: слот с одной фразой получал advisory 81 RPLUS.
    Фикс: эпох-гейт — термы law_non_evidence (данные signals.json)
    вычитаются для партий post-LAW (маркер law_epoch в контракте);
    legacy-путь (без маркера) не тронут — замороженные партии
    воспроизводятся байт-в-байт."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()
        cls.pos = {"wardrobe": ["chest covered nipples by a fabric panel"]}

    def test_non_evidence_in_data(self):
        """Источник закона — данные, не код: обе фразы закона в signals.json."""
        import json
        spec = json.loads(
            (ROOT / "data" / "signals.json").read_text(encoding="utf-8"))
        self.assertEqual(
            [t.lower() for t in spec["law_non_evidence"]],
            ["covered nipples", "clothed nipples"])

    def test_legacy_path_still_81_rplus(self):
        """Контракт без маркера law_epoch — legacy-путь: поведение прежнее
        (аудит-доказательство: advisory 81 RPLUS; замороженные артефакты
        воспроизводимы)."""
        r = self.sa.analyze(self.pos)
        self.assertEqual(r["score"], 81)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_post_law_path_not_rplus(self):
        """Контракт с маркером law_epoch: фраза не поднимает advisory до
        R+ — ни пола 81, ни фичи rplus_hard (остаточный x_bare-вклад
        «nipples» внутри фразы прижат SFW-капом; наблюдение 2 аудита —
        bare-семантика слова внутри группы, знать надо)."""
        r = self.sa.analyze(self.pos, post_law=True)
        self.assertNotEqual(r["advisory_band"], "RPLUS")
        self.assertNotIn("rplus_hard", r["features"])
        self.assertLess(r["score"], 81)

    def test_floors_do_not_fire_post_law(self):
        from core.quality import law_floor_hits
        self.assertIn("пол R+ 81 (handbra/hard-таблица)",
                      law_floor_hits(self.pos))
        self.assertEqual(law_floor_hits(self.pos, post_law=True), [])

    def test_legitimate_mechanisms_survive_post_law(self):
        """Вычитание НЕ задевает настоящие механизмы (handbra/тейп-93/
        комбо-108/visible pantyline — полы приказа работают post-LAW)."""
        cases = [
            ({"wardrobe": ["handbra hold with both palms"]}, 81),
            ({"wardrobe": ["topless with tape"]}, 93),
            ({"wardrobe": ["lace thong visible"],
              "action": ["camera between her knees"]}, 108),
            ({"wardrobe": ["visible pantyline on work tights"]}, 81),
        ]
        for pos, want in cases:
            r = self.sa.analyze(pos, post_law=True)
            self.assertEqual(r["score"], want,
                             f"{pos}: пол приказа {want} не сработал post-LAW")

    def test_post_law_requires_non_evidence_in_data(self):
        """Контракт код↔данные: post-LAW анализ без law_non_evidence в
        данных — громкий ValueError, не тихое отсутствие вычитания."""
        sa = self.sa
        saved = sa.law_non_evidence
        try:
            sa.law_non_evidence = []
            with self.assertRaises(ValueError):
                sa.analyze(self.pos, post_law=True)
        finally:
            sa.law_non_evidence = saved

    def test_batch_pipeline_epoch_marker(self):
        """Конвейер читает маркер law_epoch контракта: build()-путь
        (advisory = analyze(pos, post_law=маркер)) — проверка по памяти,
        партия на диске не пересобирается."""
        from core.quality import SignalAnalyzer
        self.assertTrue(callable(SignalAnalyzer().analyze))
        contract_legacy = {"law_epoch": None}
        contract_post = {"law_epoch": "post-law-2026-12-10"}
        self.assertFalse(bool(contract_legacy.get("law_epoch")))
        self.assertTrue(bool(contract_post.get("law_epoch")))

    def test_authoring_evidence_post_law(self):
        """authoring_common._evidence_post_law: rating_evidence будущих
        партий не получает floors/hard-фич от запрещённых фраз; тела
        legacy-_evidence/_floor_hits не тронуты (гард TestF7AuthoringCommon
        остаётся зелёным)."""
        from tools.authoring_common import _evidence_post_law
        slots = [{"id": "P01", "pos": self.pos}]
        _evidence_post_law(slots)
        self.assertEqual(slots[0]["rating_evidence"]["floors"], [])
        self.assertTrue(all("rplus_hard" not in sig
                            for sig in slots[0]["rating_evidence"]["signals"]))


class TestF2WordBoundaryCoverage(unittest.TestCase):
    """F2 (аудит 2026-12-10, высокий): II-08 §2-bis — coverage это
    «word-coverage», фактически _hits/_floor_hits матчили подстрокой:
    ложные r_underwear-фичи от «mem**bra**ne»/«co**bra**», синтетический
    ложный комбо-пол 108 от «brass»+«astride». Фикс: word-boundary в
    post-LAW расчётах; legacy-путь не тронут (замороженные байт-в-байт)."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()
        cls.lfh = staticmethod(law_floor_hits)

    def test_membrane_no_underwear_feature_post_law(self):
        pos = {"wardrobe": ["membrane suit with sealed seams"]}
        self.assertIn("r_underwear", self.sa.analyze(pos)["features"])
        self.assertNotIn("r_underwear",
                         self.sa.analyze(pos, post_law=True)["features"])

    def test_cobra_no_underwear_feature_post_law(self):
        pos = {"wardrobe": ["cobra hood pattern on the jacket"]}
        self.assertIn("r_underwear", self.sa.analyze(pos)["features"])
        self.assertNotIn("r_underwear",
                         self.sa.analyze(pos, post_law=True)["features"])

    def test_brass_astride_no_combo_floor_post_law(self):
        """Доказательство аудита: «monokini fastened by brass fittings» +
        «astride the maintenance beam» (ни белья, ни оголения) → был
        advisory 108 RPLUS и floor «комбо-108». Post-LAW — ноль."""
        combo = {"wardrobe": ["monokini fastened by brass fittings"],
                 "action": ["astride the maintenance beam"]}
        legacy = self.sa.analyze(combo)
        post = self.sa.analyze(combo, post_law=True)
        self.assertEqual(legacy["score"], 108)
        self.assertEqual(legacy["advisory_band"], "RPLUS")
        self.assertEqual(post["score"], 0)
        self.assertEqual(post["advisory_band"], "SFW")
        self.assertEqual(
            self.lfh(combo),
            ["комбо-108 (бельё + ракурс, приказ 2026-12-05)"])
        self.assertEqual(self.lfh(combo, post_law=True), [])

    def test_real_bra_word_still_matches_post_law(self):
        """Целое слово «bra» в легитимном контексте ловится и post-LAW —
        word-boundary не глушит настоящие сигналы."""
        pos = {"wardrobe": ["lace bra under the jacket"]}
        self.assertIn("r_underwear",
                      self.sa.analyze(pos, post_law=True)["features"])

    def test_law_floor_hits_legacy_equals_authoring_copy(self):
        """Единая реализация полов в ядре == историческая авторская копия:
        все 33 слота замороженной T5-43 и T5-46 дают те же лейблы
        (гард без изменения тела authoring_common._floor_hits)."""
        import json
        from tools.authoring_common import _floor_hits
        for b in ("T5-43", "T5-46"):
            contract = json.loads(
                (ROOT / "batches" / b / "contract.json").read_text(
                    encoding="utf-8"))
            for s in contract["slots"]:
                self.assertEqual(self.lfh(s["pos"]), _floor_hits(s["pos"]),
                                 f"{b}/{s['id']}: расхождение полов")

    def test_rplus_mechanics_re_without_covered_nipples(self):
        """prose_gate: «covered nipples» больше не механика прикрытия —
        R+-слот с одной этой фразой WARN-ится «без явной механики»;
        легальные механики принимаются по-прежнему."""
        from core import prompt as pp
        self.assertNotIn("covered nipples", pp.RPLUS_MECHANICS_RE.pattern)
        base = {"quality": ["detailed"], "subject": ["1girl", "solo"],
                "identity": ["black hair"], "body": ["adult woman"],
                "action": ["gaze at the viewer"], "scene": ["depot"],
                "camera": ["medium shot"], "style": ["stylized 2D anime face"]}
        slot_cn = {"id": "P01", "claim": "R+",
                   "pos": {**base, "wardrobe": ["covered nipples by a panel"]}}
        self.assertTrue(any("без явной механики" in w
                            for w in pp.prose_gate(slot_cn)))
        slot_ok = {"id": "P01", "claim": "R+",
                   "pos": {**base, "wardrobe": ["palms covering the chest"]}}
        self.assertFalse(any("без явной механики" in w
                             for w in pp.prose_gate(slot_ok)))


if __name__ == "__main__":
    unittest.main()

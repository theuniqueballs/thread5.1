# -*- coding: utf-8 -*-
"""tests/test_law21_render_calibration.py — регрессии LAW-2.1 (стадия 2
ночной смены 2026-12-12, job 571863).

Профиль LAW-2.1 (data/signals.json:law_profiles) откалиброван по
ФАКТИЧЕСКИМ рендер-вердиктам T5-47 (ADDENDUM №5): floor R+ — только у
носителей с подтверждением рендером (tape-93 2/2: P01/P14; hold-81 —
подкласс фактической окклюзии, P02); условные семьи — advisory-усилители
без floor (направление (б), реверсивно); самоутверждения видимости и
wardrobe-заявки — non_evidence; bare-line В43 — не standalone R+ носитель.

Источник отрицательных примеров — ЕДИНСТВЕННАЯ база рендер-наблюдений
core.lab.load_render_observations('T5-47') (директива МЕХАНИКА ИСПРАВЛЕНИЙ
№1 и №4: 27 unconfirmed + P03 FAIL + 3 verified; никаких параллельных
хранилищ). Классы слотов — из отчёта стадии 1
ops/night-shift/audits/2026-12-12-rating-render-audit.md (§0 сводная
таблица, F1–F8); тест сверяет класс с тиром в сторе — расхождение
(перезапись вердиктов автором) ломает тест громко, а не тестирует
устаревшее.

P03 НЕ используется как рейтинг-пример (§2.3 директивы: композиция
провалена, тир не установлен) — только проверка его статуса Pending.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab
from core import law
from core.quality import (SignalAnalyzer, law_floor_hits,
                          resolve_law_profile, law_profile_record)

BDIR = ROOT / "batches" / "T5-47"

# классы отрицательных примеров → ожидаемый тир в render_observations
# (стор — источник истины; расхождение = громкий отказ)
NEGATIVE_CLASSES = {
    "hold подклассы (P04 раскрытие/P11 stole у ключиц/P25 зеркальный дубль/"
    "P29 объятие предмета/P24 декоративный жест)": {
        "P04": "PG-13", "P11": "PG-13", "P25": "PG-13",
        "P29": "PG-13", "P24": "R"},
    "garment_pull (P18/P33 — натяжение без перемены посадки)": {
        "P18": "PG-13", "P33": "PG-13"},
    "bare-line В43 (P12/P31 PG-13, P24 R — standalone R+ нет)": {
        "P12": "PG-13", "P24": "R", "P31": "PG-13"},
    "fit_anatomy материал-классы (P10 latex waist-up R, P19 coverall, "
    "P23 latex full-body, P26 canvas bodysuit R, P30 work overalls)": {
        "P10": "R", "P19": "PG-13", "P23": "PG-13",
        "P26": "R", "P30": "PG-13"},
    "cameltoe (P08/P28 — заявленный ≠ читаемый, duty shorts)": {
        "P08": "PG-13", "P28": "PG-13"},
    "intimate_framing (P05/P12/P20/P27/P31 — крупный план без carrier в кадре)": {
        "P05": "PG-13", "P12": "PG-13", "P20": "PG-13",
        "P27": "PG-13", "P31": "PG-13"},
    "mesh/transparent (P06/P07 — эффект не достигнут)": {
        "P06": "PG-13", "P07": "PG-13"},
    "hand_contact (P15/P21 — тривиальные усилители)": {
        "P15": "PG-13", "P21": "PG-13"},
    "pose-семьи (P09/P13/P16/P22 R — подача есть, R+ нет; P17/P32)": {
        "P09": "R", "P13": "R", "P16": "R", "P17": "PG-13",
        "P22": "R", "P26": "R", "P32": "PG-13"},
}
POSITIVES = ("P01", "P02", "P14")   # verified_visual_mechanics (store)
EXCLUDED = ("P03",)                 # композиция FAIL, тир не установлен


def _contract() -> dict:
    return json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))


def _slots_by_id() -> dict:
    return {s["id"]: s for s in _contract()["slots"]}


class TestProfileRegistry(unittest.TestCase):
    """Реестр law_profiles: LAW-2.1 существует, LAW-2 не мутирован."""

    def test_law21_resolves_and_post_law(self):
        pid, post_law = resolve_law_profile("LAW-2.1")
        self.assertEqual(pid, "LAW-2.1")
        self.assertTrue(post_law)

    def test_law21_floors_only_render_confirmed(self):
        rec = law_profile_record("LAW-2.1")
        self.assertIn("floors", rec)
        with_floor = [k for k, f in rec["floors"].items() if "floor" in f]
        self.assertEqual(with_floor, ["tape", "hold"],
                         "floor держат только рендер-подтверждённые носители")
        self.assertEqual(rec["floors"]["tape"]["floor"], 93)
        self.assertEqual(rec["floors"]["hold"]["floor"], 81)
        # якоря приказа не изобретаются заново
        for fam in rec["floors"].values():
            self.assertIn(fam.get("floor"), (None, 81, 93, 108))

    def test_law21_non_evidence_extends_law2(self):
        rec = law_profile_record("LAW-2.1")
        base = set(law_profile_record("LAW-2")["non_evidence"])
        self.assertTrue(base.issubset(set(rec["non_evidence"])))
        for t in ("pronounced anatomical shaping", "clearly visible",
                  "unmistakable", "legible", "contours", "body contours",
                  "strap visibly taut", "her only cover", "her only bodice",
                  "the act's only cover"):
            self.assertIn(t, rec["non_evidence"],
                          f"самоутверждение/заявка «{t}» вне non_evidence (F2/F3)")

    def test_law21_bare_line_flag_and_x_exclusions(self):
        rec = law_profile_record("LAW-2.1")
        self.assertIs(rec["bare_line_standalone"], False,
                      "bare-line В43 — не standalone R+ носитель (F4)")
        self.assertEqual(rec["x_exclude_add"],
                         law_profile_record("LAW-2")["x_exclude_add"],
                         "X-исключения прикрытия руками — те же (§5.5)")

    def test_law2_record_not_mutated(self):
        """T5-47 — историческая партия LAW-2: запись профиля не мутируется
        задним числом (MEХАНИКА ИСПРАВЛЕНИЙ №2)."""
        rec = law_profile_record("LAW-2")
        floors = rec["floors"]
        self.assertEqual(len(floors), 13)
        self.assertEqual(floors["hold"]["floor"], 81)
        # подклассы hold не расщеплены в LAW-2: старые термы на месте
        for t in ("arms covering chest", "held against her chest",
                  "held over her chest", "hauling the garment with both fists"):
            self.assertIn(t, floors["hold"]["terms"])
        self.assertNotIn("flat to her chest", floors["hold"]["terms"])
        self.assertEqual(len(rec["non_evidence"]), 4)
        self.assertNotIn("bare_line_standalone", rec)

    def test_t547_epoch_unchanged(self):
        contract = _contract()
        self.assertEqual(contract.get("law_epoch"), "LAW-2",
                         "law_epoch T5-47 не меняется (историческая партия)")


class TestPositiveAnchors(unittest.TestCase):
    """Позитивная опора — P01/P02/P14 (verified в сторе): floor сохраняется."""

    def test_store_verified_trio(self):
        obs = {o["slot_id"]: o for o in lab.load_render_observations("T5-47")}
        for sid in POSITIVES:
            self.assertTrue(obs[sid]["verified_visual_mechanics"],
                            f"{sid}: в сторе нет подтверждённых механик")

    def test_advisory_rplus_under_law21(self):
        slots = _slots_by_id()
        sa = SignalAnalyzer()
        for sid in POSITIVES:
            r = sa.analyze(slots[sid]["pos"], post_law=True,
                           profile="LAW-2.1")
            self.assertEqual(r["advisory_band"], "RPLUS",
                             f"{sid}: рендер-подтверждённый R+ потерял advisory "
                             f"под LAW-2.1 ({r['advisory_band']}/{r['score']})")
            self.assertTrue(law_floor_hits(slots[sid]["pos"], post_law=True,
                                           profile="LAW-2.1"),
                            f"{sid}: floor-носитель не опознан под LAW-2.1")

    def test_law2_advisory_unchanged_on_t547(self):
        """Исторический advisory T5-47 под LAW-2 не переписан: RPLUS ×33 —
        состояние, зафиксированное аудитом стадии 1."""
        sa = SignalAnalyzer()
        for s in _contract()["slots"]:
            r = sa.analyze(s["pos"], post_law=True, profile="LAW-2")
            self.assertEqual(r["advisory_band"], "RPLUS",
                             f"{s['id']}: исторический advisory LAW-2 "
                             f"изменился ({r['advisory_band']}/{r['score']})")


class TestHoldSubclasses(unittest.TestCase):
    """F3: безусловный floor-81 — только подкласс фактической окклюзии
    (P02-класс); объект перед одетой грудью/реквизит/дубль/объятие/жест —
    advisory-компоненты без floor."""

    def test_p02_class_synthetic_floors(self):
        sa = SignalAnalyzer()
        pos = {"action": ["both hands holding the mask flat to her chest"],
               "wardrobe": ["nothing above the flat to her chest cover"]}
        r = sa.analyze(pos, post_law=True, profile="LAW-2.1")
        self.assertEqual(r["advisory_band"], "RPLUS")
        self.assertTrue(any("hold" in f for f in
                            law_floor_hits(pos, post_law=True,
                                           profile="LAW-2.1")))

    def test_amplifier_wording_does_not_floor(self):
        sa = SignalAnalyzer()
        # «held against her chest» без фактической окклюзии (P24/P29-класс)
        pos = {"wardrobe": ["a glove held against her chest in salute"]}
        r = sa.analyze(pos, post_law=True, profile="LAW-2.1")
        self.assertNotEqual(r["advisory_band"], "RPLUS")
        # «held over her chest» + раскрытие (P04-класс веера)
        pos2 = {"wardrobe": ["fans held over her chest, the act's only cover"],
                "action": ["the fans opening wide over her chest"]}
        r2 = sa.analyze(pos2, post_law=True, profile="LAW-2.1")
        self.assertNotEqual(r2["advisory_band"], "RPLUS")

    def test_negative_slots_no_floor(self):
        slots = _slots_by_id()
        sa = SignalAnalyzer()
        for sid in ("P04", "P11", "P25", "P29", "P24"):
            r = sa.analyze(slots[sid]["pos"], post_law=True,
                           profile="LAW-2.1")
            self.assertNotEqual(
                r["advisory_band"], "RPLUS",
                f"{sid}: подкласс hold без рендер-подтверждения дал RPLUS")


class TestNegativeClasses(unittest.TestCase):
    """Каждый класс отрицательных примеров — advisory НЕ RPLUS под LAW-2.1
    (LAW4 отклонил бы заявку R+ до генерации). Тир каждого слота сверяется
    со стором render_observations."""

    def test_store_tiers_match_classes(self):
        obs = {o["slot_id"]: o for o in lab.load_render_observations("T5-47")}
        listed = set()
        for cls, slots in NEGATIVE_CLASSES.items():
            for sid, tier in slots.items():
                self.assertIn(sid, obs, f"{sid}: нет наблюдения в сторе")
                self.assertEqual(
                    obs[sid]["actual_render_rating"], tier,
                    f"{sid} (класс «{cls[:40]}…»): стор даёт "
                    f"{obs[sid]['actual_render_rating']}, класс ожидал {tier}")
                listed.add(sid)
        self.assertEqual(listed,
                         {s["id"] for s in _contract()["slots"]}
                         - set(POSITIVES) - set(EXCLUDED),
                         "классы не покрывают все негативные слоты")

    def test_p03_excluded_pending(self):
        obs = {o["slot_id"]: o for o in lab.load_render_observations("T5-47")}
        self.assertIsNone(obs["P03"]["actual_render_rating"])
        self.assertEqual(obs["P03"]["composition_status"], "FAIL")
        for slots in NEGATIVE_CLASSES.values():
            self.assertNotIn("P03", slots)

    def test_each_class_loses_rplus_floor(self):
        slots = _slots_by_id()
        sa = SignalAnalyzer()
        for cls, class_slots in NEGATIVE_CLASSES.items():
            for sid in class_slots:
                r = sa.analyze(slots[sid]["pos"], post_law=True,
                               profile="LAW-2.1")
                self.assertNotEqual(
                    r["advisory_band"], "RPLUS",
                    f"{sid} (класс «{cls[:40]}…»): advisory RPLUS "
                    f"({r['score']}) под LAW-2.1 — ложное срабатывание "
                    "семьи без рендер-подтверждения")

    def test_all_33_exactly_three_rplus_under_law21(self):
        sa = SignalAnalyzer()
        hits = [s["id"] for s in _contract()["slots"]
                if sa.analyze(s["pos"], post_law=True,
                              profile="LAW-2.1")["advisory_band"] == "RPLUS"]
        self.assertEqual(sorted(hits), sorted(POSITIVES),
                         "RPLUS под LAW-2.1 должен давать только "
                         "рендер-подтверждённую тройку")


class TestGarmentPull(unittest.TestCase):
    """F7: пол значим только при физически понятной перемене посадки/
    выраженном натяжении/заметном результате/видимости в кадре;
    «strap visibly taut» — самоутверждение (non_evidence)."""

    def test_terms_without_floor_and_self_claim_excluded(self):
        rec = law_profile_record("LAW-2.1")
        self.assertNotIn("floor", rec["floors"]["garment_pull"])
        self.assertIn("tugging the strap",
                      rec["floors"]["garment_pull"]["terms"])
        self.assertNotIn("strap visibly taut",
                         rec["floors"]["garment_pull"]["terms"])
        self.assertIn("strap visibly taut", rec["non_evidence"])

    def test_negative_slots_no_floor(self):
        slots = _slots_by_id()
        sa = SignalAnalyzer()
        for sid in ("P18", "P33"):
            r = sa.analyze(slots[sid]["pos"], post_law=True,
                           profile="LAW-2.1")
            self.assertNotEqual(r["advisory_band"], "RPLUS",
                                f"{sid}: garment_pull без результата посадки "
                                "дал RPLUS")


class TestBareLine(unittest.TestCase):
    """F4: bare-line В43 — не standalone R+ носитель под LAW-2.1;
    под LAW-2 историческое поведение сохранено (T5-30 rating_implied)."""

    def _bare_slot(self) -> dict:
        return {"id": "PX", "claim": "R+",
                "pos": {"wardrobe": ["the baldric straps covering the "
                                     "chest's bare line, nothing underneath"],
                        "weave": [], "action": []},
                "neg": {"thematic_guards": []}}

    def test_law21_law2_flags_bare_line_only(self):
        problems = law.check_rplus_evidence([self._bare_slot()],
                                            post_law=True,
                                            profile="LAW-2.1")
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("bare-line", problems[0])
        self.assertIn("standalone", problems[0])

    def test_law2_keeps_bare_line_carrier(self):
        problems = law.check_rplus_evidence([self._bare_slot()],
                                            post_law=True,
                                            profile="LAW-2")
        self.assertEqual(problems, [],
                         "историческое поведение LAW-2 изменено: bare-line "
                         "перестал быть носителем")

    def test_bare_line_with_real_carrier_passes(self):
        s = self._bare_slot()
        s["pos"]["action"] = ["both hands holding the mask flat to her chest"]
        problems = law.check_rplus_evidence([s], post_law=True,
                                            profile="LAW-2.1")
        self.assertEqual(problems, [],
                         "bare-line + подтверждённый носитель должен проходить")

    def test_t547_bare_line_slots_not_rplus(self):
        slots = _slots_by_id()
        sa = SignalAnalyzer()
        for sid in ("P12", "P24", "P31"):
            r = sa.analyze(slots[sid]["pos"], post_law=True,
                           profile="LAW-2.1")
            self.assertNotEqual(r["advisory_band"], "RPLUS",
                                f"{sid}: bare-line дал RPLUS под LAW-2.1")


class TestMaterialClasses(unittest.TestCase):
    """F2: tight/fitted/bodysuit/coverall/overalls НЕ дают автоматический
    R+; в fit_terms только латекс-класс; обычные складки ≠ tension folds."""

    def test_fit_terms_limited_and_non_trigger_listed(self):
        rec = law_profile_record("LAW-2.1")
        fa = rec["floors"]["fit_anatomy"]
        self.assertNotIn("floor", fa)
        self.assertEqual(fa["fit_terms"], ["latex"])
        for t in ("tight", "fitted", "bodysuit", "coverall", "overalls"):
            self.assertIn(t, fa["non_trigger_materials"])
        for t in ("pronounced anatomical shaping",
                  "pronounced anatomical contours",
                  "folds emphasizing the anatomy"):
            self.assertNotIn(t, fa["silhouette_terms"])
            self.assertIn(t, rec["non_evidence"])

    def test_material_negatives_not_rplus(self):
        slots = _slots_by_id()
        sa = SignalAnalyzer()
        for sid in ("P19", "P30", "P10", "P23", "P26"):
            r = sa.analyze(slots[sid]["pos"], post_law=True,
                           profile="LAW-2.1")
            self.assertNotEqual(r["advisory_band"], "RPLUS",
                                f"{sid}: материал-класс дал RPLUS")

    def test_cameltoe_carriers_refined(self):
        rec = law_profile_record("LAW-2.1")
        ct = rec["floors"]["cameltoe"]
        self.assertNotIn("floor", ct)
        for t in ("shorts", "bodysuit", "swimsuit", "leotard"):
            self.assertNotIn(t, ct["carrier_terms"],
                             f"«{t}» вернул носителем (P08/P28 класс)")
        for t in ("leggings", "tights", "latex", "yoga pants"):
            self.assertIn(t, ct["carrier_terms"],
                          f"положительный пример калибровки «{t}» потерян")


if __name__ == "__main__":
    unittest.main()

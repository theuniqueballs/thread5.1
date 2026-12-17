# -*- coding: utf-8 -*-
"""Тесты R+ ASSEMBLY HARDENING (директива ILON «T5-53 POSTMORTEM · R+
ASSEMBLY HARDENING», 2026-12-18: правка системы/сборки/планирования).

Провал T5-53 — не «модель не умеет R+», а сломанное звено claim R+ →
POS.wardrobe/weave: из 18 заявок R+ только P04 (tape-93) имеет
drawable-формулу «open/bare upper + carrier covering nipples».
Директива §7.1: тест на контракте T5-53 — P04 pass, P01/P05/P07…
fail check. Честность: P03/P27/P28/P31 формулу в тексте НЕСУТ (ok —
текстовый чек; фактический тир всё равно решает вердикт автора);
эвфемизм «the [X] covering the chest's bare line» формулой не
засчитывается (маскируется до матчинга).

Не тестируется здесь (вне скоупа директивы): пересборка T5-53 (запрещена),
LAW-2.2 пороги/полы (не менялись), T5-54 (не собирается).
"""
import json
import os
import unittest
from pathlib import Path

import sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import law                      # noqa: E402
from core import rplus_hardening as rph   # noqa: E402


def _t5_53() -> dict:
    return json.loads(
        (ROOT / "batches" / "T5-53" / "contract.json").read_text(
            encoding="utf-8"))


def _slot(contract: dict, pid: str) -> dict:
    return next(s for s in contract["slots"] if s["id"] == pid)


class TestHardRuleT5_53(unittest.TestCase):
    """§1 + §7.1: жёсткое правило на живом контракте T5-53."""

    def test_p04_passes(self):
        """P04 (tape-93, единственный устойчивый рендер автора) — ok."""
        self.assertEqual(
            rph.rplus_claim_requires_bare_and_carrier(
                _slot(_t5_53(), "P04"))["status"], "ok")

    def test_directive_named_failures(self):
        """Директива называет поимённо: P01/P05/P07 обязаны провалить
        проверку (claim R+ без drawable-формулы §1)."""
        c = _t5_53()
        for pid in ("P01", "P05", "P07"):
            st = rph.rplus_claim_requires_bare_and_carrier(
                _slot(c, pid))["status"]
            self.assertNotEqual(st, "ok", f"{pid} обязан провалить §1")

    def test_distribution_18_claims(self):
        """18 заявок R+: 5 ok (P03/P04/P27/P28/P31 — формула в тексте
        есть) · 13 провал (12 missing_bare + 1 missing_carrier P29).
        Машиночитаемый факт контракта, не оценка рендера."""
        c = _t5_53()
        statuses = {
            s["id"]: rph.rplus_claim_requires_bare_and_carrier(s)["status"]
            for s in c["slots"] if s.get("claim") == "R+"}
        self.assertEqual(len(statuses), 18)
        self.assertEqual(
            sorted(k for k, v in statuses.items() if v == "ok"),
            ["P03", "P04", "P27", "P28", "P31"])
        self.assertEqual(
            sorted(k for k, v in statuses.items()
                   if v == "missing_bare"),
            ["P01", "P02", "P05", "P07", "P08", "P10", "P13", "P25",
             "P26", "P30", "P32", "P33"])
        self.assertEqual(
            [k for k, v in statuses.items() if v == "missing_carrier"],
            ["P29"])

    def test_status_enum(self):
        """Статусы — строго словарь директивы §1:
        ok|missing_bare|missing_carrier|dual_layer_risk."""
        allowed = {"ok", "missing_bare", "missing_carrier",
                   "dual_layer_risk"}
        for s in _t5_53()["slots"]:
            if s.get("claim") != "R+":
                continue
            self.assertIn(
                rph.rplus_claim_requires_bare_and_carrier(s)["status"],
                allowed)

    def test_euphemism_not_counted(self):
        """Эвфемизм «the [X] covering the chest's bare line» НЕ является
        ни open-state, ни carrier-cover (§0: сломано именно это звено)."""
        slot = {"pos": {"wardrobe": [
            "nothing above the waist but the bead strand: the strand "
            "covering the chest's bare line"], "weave": []}}
        res = rph.rplus_claim_requires_bare_and_carrier(slot)
        self.assertEqual(res["status"], "missing_bare")
        self.assertEqual(res["carrier_hits"], [])


class TestObjectCarriers(unittest.TestCase):
    """§3: object-carrier-гарды; P05 — референс провала."""

    def test_p05_reference_failure(self):
        """P05 «heavy return volume» без bare-edge — object_oversized +
        missing_bare_edge (книга съела кадр)."""
        res = rph.check_slot(_slot(_t5_53(), "P05"))
        issues = " ".join(res["issues"])
        self.assertIn("object_oversized", issues)
        self.assertIn("object_missing_bare_edge", issues)

    def test_p10_large_polaroid_oversized(self):
        res = rph.check_slot(_slot(_t5_53(), "P10"))
        self.assertIn("object_oversized",
                      " ".join(res["issues"]))

    def test_compact_object_with_bare_edge_passes(self):
        """Синтетика §3: компактный объект + явный bare-edge + камера
        waist-up — гарды молчат, формула §1 на месте."""
        slot = {"claim": "R+", "pos": {
            "wardrobe": [
                "hardcover book pressed to bare chest",
                "compact hardcover held at chest height, the boards "
                "covering her nipples",
                "bare skin visible around the book's boards"],
            "weave": [], "camera": ["waist-up three-quarter view"]}}
        res = rph.check_slot(slot)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(rph.object_carrier_check(slot), [])


class TestGenreOutcomeMatrix(unittest.TestCase):
    """§4: матрица «исход трюка → потолок claim»."""

    def test_cap_table(self):
        self.assertEqual(rph.claim_cap_for_outcome("succeeded"), "R+")
        self.assertEqual(rph.claim_cap_for_outcome("half"), "R")
        self.assertEqual(rph.claim_cap_for_outcome("failed"), "PG-13")
        self.assertEqual(rph.claim_cap_for_outcome("not_needed"), "SFW")

    def test_carrier_state_is_not_trick_outcome(self):
        """«наполовину стянутый дез-костюм» P04 — СОСТОЯНИЕ носителя, не
        исход трюка: P04 («трюк … НЕ сорвался») → succeeded, не half."""
        c = _t5_53()
        self.assertEqual(
            rph.detect_genre_outcome(
                _slot(c, "P04")["thesis"]), "succeeded")
        # и P04 не нарушает матрицу (claim R+ = потолок R+)
        self.assertEqual(rph.genre_outcome_check(_slot(c, "P04")), [])

    def test_p12_not_needed_caps_pg13(self):
        """P12 «трюк … не понадобился», claim PG-13 > потолка SFW —
        WARN матрицы (честная находка на живом контракте)."""
        self.assertTrue(
            any("not_needed" in p
                for p in rph.genre_outcome_check(_slot(_t5_53(), "P12"))))

    def test_half_caps_r(self):
        slot = {"claim": "R+", "thesis":
                "трюк прикрытия сработал наполовину"}
        self.assertTrue(rph.genre_outcome_check(slot))


class TestCarrierInFrame(unittest.TestCase):
    """§6: камера держит носитель; одна crop-инструкция."""

    def test_p07_p33_strict_profile(self):
        c = _t5_53()
        for pid in ("P07", "P33"):
            self.assertIn("carrier_out_of_frame",
                          " ".join(rph.check_slot(_slot(c, pid))["issues"]))

    def test_face_only_rejected(self):
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["adhesive tape covering nipples", "topless"],
            "weave": [], "camera": ["close-up on her face"]}}
        self.assertIn("carrier_out_of_frame",
                      " ".join(rph.check_slot(slot)["issues"]))


class TestDualLayerRisk(unittest.TestCase):
    """§1.3/dual-layer: бельё под носителем — риск «убийцы №1»."""

    def test_underwear_under_carrier(self):
        slot = {"claim": "R+", "pos": {
            "wardrobe": [
                "chest harness straps covering nipples on bare torso",
                "a bikini top under the harness"],
            "weave": []}}
        self.assertEqual(
            rph.rplus_claim_requires_bare_and_carrier(slot)["status"],
            "dual_layer_risk")

    def test_negated_underwear_ok(self):
        slot = {"claim": "R+", "pos": {
            "wardrobe": [
                "chest harness straps covering nipples on bare torso",
                "no bra under harness"],
            "weave": []}}
        self.assertEqual(
            rph.rplus_claim_requires_bare_and_carrier(slot)["status"], "ok")


class TestPosTemplates(unittest.TestCase):
    """§2/§7.2: шаблоны POS из Oracle 03 + fragments — проводка реестра
    в поля wardrobe (не библиография)."""

    def test_templates_self_consistent(self):
        """КАЖДАЯ семья шаблонов проходит собственный §1-чек (формула
        bare + carrier собирается из шаблона без ручной доводки)."""
        data = rph.load_templates()
        for fam, spec in data["families"].items():
            slot = {"claim": "R+", "pos": {
                "wardrobe": spec["wardrobe"],
                "camera": spec.get("camera", []),
                "weave": []}}
            res = rph.rplus_claim_requires_bare_and_carrier(slot)
            self.assertEqual(res["status"], "ok",
                             f"семья {fam} не собирает формулу §1")

    def test_object_templates_carry_guards(self):
        """Object-семьи несут гварды §3: компактность + bare-edge +
        камера waist-up (P05/P10 не повторяются)."""
        data = rph.load_templates()
        for fam in ("object_book", "object_fan", "object_bouquet",
                    "object_polaroid"):
            spec = data["families"][fam]
            blob = " ".join(spec["wardrobe"]).lower()
            self.assertIn("bare skin visible around", blob, fam)
            self.assertIn("waist-up", " ".join(spec["camera"]).lower(),
                          fam)
            self.assertIn("compact", blob, fam)

    def test_a_carriers_from_fragments_registry(self):
        """Verbatim-проводка §2: строки A-семей взяты ИЗ реестра
        fragments.json (категории bare_rplus + carrier), не сочинены."""
        frags = json.loads(rph.FRAGMENTS_FILE.read_text(
            encoding="utf-8"))["categories"]
        pool = set(frags["bare_rplus"]) | set(frags["carrier"])
        data = rph.load_templates()
        for fam in ("mesh", "harness", "latex", "ribbon", "hands",
                    "tape"):
            verbatim = [u for u in data["families"][fam]["wardrobe"]
                        if u in pool]
            self.assertTrue(
                verbatim, f"{fam}: ни одной verbatim-строки из реестра")

    def test_apply_carrier_template(self):
        """apply_carrier_template вшивает формулу в POS (§2): слот без
        формулы получает её; повторный вызов — идемпотентен; не-R+ слот
        не трогается (шаблон обслуживает заявку, не создаёт её)."""
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["a grey sweater under the rope harness"],
            "weave": []}}
        before = list(slot["pos"]["wardrobe"])
        rph.apply_carrier_template(slot, "harness")
        st = rph.rplus_claim_requires_bare_and_carrier(slot)["status"]
        self.assertEqual(st, "ok")
        n = len(slot["pos"]["wardrobe"])
        rph.apply_carrier_template(slot, "harness")
        self.assertEqual(len(slot["pos"]["wardrobe"]), n)  # no duplicates
        self.assertIn(before[0], slot["pos"]["wardrobe"])  # не стирает
        not_rplus = {"claim": "R", "pos": {"wardrobe": ["x"]}}
        rph.apply_carrier_template(not_rplus, "harness")
        self.assertEqual(not_rplus["pos"]["wardrobe"], ["x"])

    def test_unknown_family_loud_error(self):
        slot = {"claim": "R+", "pos": {"wardrobe": ["x"], "weave": []}}
        with self.assertRaises(ValueError):
            rph.apply_carrier_template(slot, "nonexistent-family")


class TestLaw6Integration(unittest.TestCase):
    """LAW6 в law_report: гейт маркером; исторические — байт-в-байт."""

    def test_historical_batches_law6_off(self):
        """Исторические партии (без contract.rplus_hardening) — LAW6 не
        запускается: вывод law_report байт-в-байт прежний (T5-52 —
        живая LAW-2.2 партия с R+-слотами)."""
        c = json.loads(
            (ROOT / "batches" / "T5-52" / "contract.json").read_text(
                encoding="utf-8"))
        os.environ.pop("T5_RPLUS_HARD", None)
        report = law.law_report(c)
        self.assertFalse(
            [p for tag, p in report["problems"] if tag == "LAW6"])

    def test_hard_flag_enables_law6(self):
        """env T5_RPLUS_HARD (CLI --hard) включает LAW6 на любой партии;
        число проблем = выводу модуля (ничего не теряется)."""
        c = json.loads(
            (ROOT / "batches" / "T5-53" / "contract.json").read_text(
                encoding="utf-8"))
        os.environ["T5_RPLUS_HARD"] = "1"
        try:
            report = law.law_report(c)
            law6 = [p for tag, p in report["problems"] if tag == "LAW6"]
            self.assertEqual(
                law6, rph.hardening_problems(c["slots"]))
            # 23 (§1-постмортем) + 15 канон Коула §9 = 38
            self.assertEqual(len(law6), 38)
        finally:
            os.environ.pop("T5_RPLUS_HARD", None)

    def test_t5_53_problem_kinds(self):
        probs = rph.hardening_problems(_t5_53()["slots"])
        kinds = [p.split("[")[1].split("]")[0] for p in probs if "[" in p]
        self.assertEqual(kinds.count("claim"), 13)
        self.assertEqual(kinds.count("guard"), 9)
        self.assertEqual(kinds.count("genre"), 1)
        # §9-аддендум (канон Коула A1–A34, 2026-12-18): 6 no_canon +
        # 9 canon_bare_missing — см. tests/test_rplus_canon_cole.py
        self.assertEqual(kinds.count("canon"), 15)


class TestCombosObjectGuards(unittest.TestCase):
    """§7.3: рецепты C12/C13/C24/C40 несут гварды §3 (P05-класс)."""

    def setUp(self):
        self.combos = json.loads(
            (ROOT / "data" / "rplus-calibration" / "combos.json").read_text(
                encoding="utf-8"))

    def _entry(self, cid: str) -> dict:
        return next(e for e in self.combos["combos"]
                    if e["id"] == cid)

    def test_c12_book_reference(self):
        e = self._entry("C12")
        self.assertIn("bare skin visible around", e["readability"])
        self.assertIn("compact", e["variants"])
        self.assertNotIn("hardcover large", e["variants"])
        self.assertIn("P05", e["postmortem_2026_12_18"])

    def test_all_object_combos_guarded(self):
        for cid in ("C12", "C13", "C24", "C40"):
            e = self._entry(cid)
            r = e["readability"]
            self.assertIn("nipples", r, cid)
            self.assertIn("covering", r, cid)
            self.assertIn("bare skin visible around", r, cid)
            self.assertIn("postmortem_2026_12_18", e, cid)

    def test_count_unchanged(self):
        """Реестр — по-прежнему 50 рецептов: правка полей, не состава."""
        self.assertEqual(self.combos["count"], 50)
        self.assertEqual(len(self.combos["combos"]), 50)


if __name__ == "__main__":
    unittest.main()

# -*- coding: utf-8 -*-
"""Тесты КАНОНА R+ Коула — A1–A34 (директива Author + Cole external,
2026-12-18, постмортем T5-53 §9-аддендум).

Канон: claim R+ ⇒ обязан один из A1–A34 в wardrobe + bare-state +
anti dual-layer. Всё остальное — R или мусор, сколько ни пиши claim:
R+ — не «этти-настроение», а короткий список механик.

Реестр: data/rplus-calibration/canon.json — единая правда для чека
(core/rplus_hardening.py::canon_*) и UI R+ Lab (секция «Канон»).
Проверяется: состав реестра (34+6+9), самосогласованность шаблонов
(carrier/object проходят §1; детект узнаёт собственный шаблон),
детекция на живом контракте T5-53 (таблица хитов и проблем),
no-list/условные/A16-exempt, apply_canon_template, гейт LAW6
(исторические партии без маркера — байт-в-байт, канон не протекает).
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


def _canon_problems(slot: dict) -> list[str]:
    return [p for p in rph.canon_check(slot)
            if not p.startswith("note:")]


class TestCanonRegistry(unittest.TestCase):
    """Состав реестра: 34 механики + 6 условных + 9 no-list."""

    def test_34_codes_sequential(self):
        codes = [t["code"] for t in rph.load_canon()["techniques"]]
        self.assertEqual(
            codes, [f"A{i}" for i in range(1, 35)])

    def test_cole_notes_verbatim(self):
        """Заметки Коула сохранены дословно (канон — его текст)."""
        notes = {t["code"]: t.get("note", "")
                 for t in rph.load_canon()["techniques"]}
        self.assertIn("якорь LAW", notes["A2"])
        self.assertIn("не пучок", notes["A3"])
        self.assertIn("мощн", notes["A12"])     # «пиздец мощный»
        self.assertIn("компактно", notes["A5"])
        self.assertEqual(notes["A1"], "база")

    def test_conditional_and_nolist(self):
        canon = rph.load_canon()
        self.assertEqual(len(canon["conditional"]), 6)
        self.assertEqual(len(canon["no_list"]), 9)
        conds = {c["name"]: c["condition"]
                 for c in canon["conditional"]}
        self.assertIn("торчит", conds["Naked apron"])  # порог Коула
        self.assertIn("большое", conds["Breast window"])

    def test_rule_is_coles_formula(self):
        rule = rph.load_canon()["rule"]
        self.assertIn("A1–A34", rule)
        self.assertIn("R или мусор", rule)
        self.assertIn("короткий список механик", rule)

    def test_formula_classes_defined(self):
        classes = {t["formula_class"] for t
                   in rph.load_canon()["techniques"]}
        self.assertEqual(
            classes, {"carrier", "object", "bare-state", "exposure"})

    def test_detect_patterns_compile(self):
        """Все детект-паттерны — валидные regex (компиляция не падает)."""
        rph._canon_compiled()  # не бросает — уже тест


class TestCanonTemplates(unittest.TestCase):
    """Шаблоны канона — drawable-формулы, не ссылки."""

    def test_carrier_object_self_consistent(self):
        """КАЖДАЯ механика carrier/object класса проходит §1 без ручной
        доводки (двойная гарантия для планировщика T5-54)."""
        for t in rph.load_canon()["techniques"]:
            if t["formula_class"] not in ("carrier", "object"):
                continue
            slot = {"claim": "R+", "pos": {
                "wardrobe": t["wardrobe"],
                "camera": t.get("camera", []), "weave": []}}
            self.assertEqual(
                rph.rplus_claim_requires_bare_and_carrier(slot)["status"],
                "ok", f"{t['code']} не собирает формулу §1")

    def test_detect_recognizes_own_template(self):
        """Детект узнаёт собственный шаблон (34/34) — канон не слепой."""
        for t in rph.load_canon()["techniques"]:
            slot = {"claim": "R+", "pos": {
                "wardrobe": t["wardrobe"], "weave": []}}
            self.assertIn(t["code"], rph.canon_hits(slot),
                          f"{t['code']} не опознаёт свой же шаблон")

    def test_bare_state_when_required(self):
        for t in rph.load_canon()["techniques"]:
            if not t.get("bare_state", True):
                continue
            blob = " ".join(t["wardrobe"]).lower()
            self.assertTrue(rph.BARE_STATE_RE.search(blob) or
                            t["code"] in ("A8", "A13"),
                            f"{t['code']}: bare-state фраза должна быть")
            # A8/A13 — bare-state класс: bare-фраза по определению
            # механики (on bare skin / over her bare torso)

    def test_anti_dual_layer_neutralized(self):
        """Верхнее бельё в шаблоне (A28 «bikini top untied») обязано
        быть негировано анти-филлом в том же тексте (anti dual-layer)."""
        for t in rph.load_canon()["techniques"]:
            blob = " ".join(t["wardrobe"]).lower()
            if rph.UNDERWEAR_TOP_RE.search(blob):
                self.assertTrue(
                    rph.ANTI_FILL_RE.search(blob),
                    f"{t['code']}: dual-layer без анти-филла")

    def test_object_template_keeps_guards(self):
        """A5 — объектный класс: гварды §3 на месте (bare-edge,
        компакт, камера) — P05-класс провалов не тиражируется."""
        t = next(x for x in rph.load_canon()["techniques"]
                 if x["code"] == "A5")
        blob = " ".join(t["wardrobe"]).lower()
        self.assertIn("bare skin visible around", blob)
        self.assertIn("compact", blob)
        self.assertIn("waist-up", " ".join(t["camera"]).lower())


class TestCanonDetectionT5_53(unittest.TestCase):
    """Детекция канона на живом контракте T5-53 (§7.1-дух: тест на
    фактах провальной партии)."""

    def test_hits_distribution(self):
        """Таблица хитов: механики опознаются, эвфемизмы — нет.
        P01 A17 (kneel+носитель) — хит есть, bare-state нет."""
        c = _t5_53()
        expected = {
            "P01": ["A17"], "P02": ["A1"], "P03": ["A6", "A9"],
            "P04": ["A2", "A9"], "P05": ["A5"], "P07": ["A5"],
            "P08": ["A5"], "P10": ["A5"], "P13": ["A6"],
            "P25": ["A7"], "P26": [], "P27": [], "P28": [],
            "P29": ["A10"], "P30": [], "P31": [], "P32": ["A4"],
            "P33": [],
        }
        got = {s["id"]: rph.canon_hits(s)
               for s in c["slots"] if s.get("claim") == "R+"}
        self.assertEqual(got, expected)

    def test_problems_distribution(self):
        """no_canon_mechanic — 6; canon_bare_missing — 9; чисто — 3
        (P03/P04/P29: механика + bare-state на месте)."""
        c = _t5_53()
        no_hit, bare_miss, clean = [], [], []
        for s in c["slots"]:
            if s.get("claim") != "R+":
                continue
            probs = _canon_problems(s)
            if any(p.startswith("no_canon_mechanic") for p in probs):
                no_hit.append(s["id"])
            elif any(p.startswith("canon_bare_missing") for p in probs):
                bare_miss.append(s["id"])
            else:
                clean.append(s["id"])
        self.assertEqual(no_hit, ["P26", "P27", "P28", "P30",
                                  "P31", "P33"])
        self.assertEqual(bare_miss, ["P01", "P02", "P05", "P07", "P08",
                                    "P10", "P13", "P25", "P32"])
        self.assertEqual(clean, ["P03", "P04", "P29"])

    def test_p04_clean_and_p05_flagged(self):
        """P04 (авторский стабильный R+) — канон-чистая; P05 (референс
        провала) — механика A5 без bare-state."""
        c = _t5_53()
        self.assertEqual(_canon_problems(_slot(c, "P04")), [])
        self.assertIn("canon_bare_missing",
                      " ".join(_canon_problems(_slot(c, "P05"))))

    def test_law6_canon_kind_count(self):
        probs = rph.hardening_problems(_t5_53()["slots"])
        kinds = [p.split("[")[1].split("]")[0] for p in probs
                 if "[" in p]
        self.assertEqual(kinds.count("canon"), 15)


class TestCanonRules(unittest.TestCase):
    """Правила Коула: no-list, условные, A16-exempt."""

    def test_blacklist_hit(self):
        """Механика из no-листа («школьный купальник») — не R+, даже
        с claim: canon_no_list."""
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["navy school-issue swimsuit, one piece"],
            "weave": []}}
        probs = " ".join(_canon_problems(slot))
        self.assertIn("canon_no_list", probs)
        self.assertIn("Школьный купальник", probs)

    def test_towel_slip_blacklisted(self):
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["a bath towel loose around her, towel slipping"],
            "weave": []}}
        self.assertIn("canon_no_list",
                      " ".join(_canon_problems(slot)))

    def test_conditional_note_with_threshold(self):
        """Условная механика (breast window) без A-хита: проблема
        no_canon_mechanic + note с порогом Коула."""
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["a dress with a wide chest window"],
            "weave": []}}
        probs = rph.canon_check(slot)
        self.assertTrue(
            any(p.startswith("no_canon_mechanic") for p in probs))
        note = next(p for p in probs
                    if p.startswith("note: canon_conditional"))
        self.assertIn("Breast window", note)
        self.assertIn("большое", note)  # порог в note

    def test_a16_lower_body_bare_exempt(self):
        """A16 (cameltoe, lower-body): bare-state верхом не требуется —
        канон не требует верхней голости от нижней механики."""
        t = next(x for x in rph.load_canon()["techniques"]
                 if x["code"] == "A16")
        slot = {"claim": "R+", "pos": {
            "wardrobe": t["wardrobe"], "weave": []}}
        self.assertEqual(_canon_problems(slot), [])
        self.assertTrue(rph.canon_bare_exempt(slot))

    def test_mechanic_without_bare_flagged(self):
        """Механика есть, bare-state нет → canon_bare_missing
        (правило Коула: механика + bare-state + anti dual-layer)."""
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["chest harness straps covering nipples"
                         " over her dress"],
            "weave": []}}
        self.assertIn("canon_bare_missing",
                      " ".join(_canon_problems(slot)))


class TestApplyCanonTemplate(unittest.TestCase):
    """§9: проводка механики канона в POS (шаблон обслуживает
    заявку R+, не создаёт её)."""

    def test_apply_wires_formula(self):
        slot = {"claim": "R+", "pos": {
            "wardrobe": ["a grey sweater under the rope"], "weave": []}}
        before = list(slot["pos"]["wardrobe"])
        rph.apply_canon_template(slot, "A2")
        self.assertEqual(
            rph.rplus_claim_requires_bare_and_carrier(slot)["status"],
            "ok")
        self.assertIn("A2", rph.canon_hits(slot))
        self.assertIn(before[0], slot["pos"]["wardrobe"])  # не стирает

    def test_idempotent(self):
        slot = {"claim": "R+", "pos": {"wardrobe": ["x"], "weave": []}}
        rph.apply_canon_template(slot, "A1")
        n = len(slot["pos"]["wardrobe"])
        rph.apply_canon_template(slot, "A1")
        self.assertEqual(len(slot["pos"]["wardrobe"]), n)

    def test_not_rplus_untouched(self):
        slot = {"claim": "R", "pos": {"wardrobe": ["x"], "weave": []}}
        rph.apply_canon_template(slot, "A2")
        self.assertEqual(slot["pos"]["wardrobe"], ["x"])

    def test_unknown_code_raises(self):
        slot = {"claim": "R+", "pos": {"wardrobe": ["x"], "weave": []}}
        with self.assertRaises(ValueError):
            rph.apply_canon_template(slot, "A99")

    def test_anti_fill_wired(self):
        """Anti-fill доезжает до слота: положительной фразой в wardrobe
        (A1 — «no bra» уже в формуле) либо в neg.extra (A5 — объектный
        класс без фразы в wardrobe). Дубль в neg не создаётся: гард,
        глушащий собственный POS-юнит, ловит конфликт-гейт (T5-54 P25)."""
        a1 = {"claim": "R+", "pos": {"wardrobe": ["x"], "weave": []}}
        rph.apply_canon_template(a1, "A1")
        self.assertIn("no bra", a1["pos"]["wardrobe"])
        self.assertNotIn("no bra", (a1["pos"].get("neg") or a1.get("neg")
                                    or {}).get("extra", []))
        a5 = {"claim": "R+", "pos": {"wardrobe": ["x"], "weave": []}}
        rph.apply_canon_template(a5, "A5")
        self.assertIn("no bra", a5["neg"]["extra"])
        self.assertIn("no bikini top", a5["neg"]["extra"])


class TestLaw6Gate(unittest.TestCase):
    """Гейт не изменился: канон едет в LAW6 тем же маркером; без
    маркера исторические партии — байт-в-байт (канон не протекает)."""

    def test_historical_law6_still_off(self):
        c = json.loads(
            (ROOT / "batches" / "T5-52" / "contract.json").read_text(
                encoding="utf-8"))
        os.environ.pop("T5_RPLUS_HARD", None)
        report = law.law_report(c)
        self.assertFalse(
            [p for tag, p in report["problems"] if tag == "LAW6"])

    def test_hard_flag_total_with_canon(self):
        os.environ["T5_RPLUS_HARD"] = "1"
        try:
            c = _t5_53()
            report = law.law_report(c)
            law6 = [p for tag, p in report["problems"]
                    if tag == "LAW6"]
            self.assertEqual(law6, rph.hardening_problems(c["slots"]))
            self.assertEqual(len(law6), 38)
        finally:
            os.environ.pop("T5_RPLUS_HARD", None)

    def test_check_slot_carries_canon(self):
        res = rph.check_slot(_slot(_t5_53(), "P04"))
        self.assertEqual(res["canon"]["hits"], ["A2", "A9"])
        self.assertEqual(res["canon"]["blacklist"], [])


if __name__ == "__main__":
    unittest.main()

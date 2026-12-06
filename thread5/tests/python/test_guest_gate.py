"""Юнит-тесты guestGate (gates.json 1.36.0) — заказ AFTER HOURS
(сеанс подготовки T5-40, 2026-12-03).

Заказ автора: «Я хочу внедрить систему гостевых персонажей в основные
слоты. Это НЕ существующий Guest Roster для SO. Это отдельная механика
THREAD5» + «В Guest-слоте имя персонажа указывается последней отдельной
строкой промпта» + «В случайный пул допускаются только персонажи с
однозначно подтверждённым взрослым статусом» + «Мужские Guest-персонажи
запрещены» + «OC-слоты не могут быть Guest».

Проверяем:
- гость не в specs/guest-roster.json → FAIL (сначала исследование);
- гость в ростере → PASS: имя-строка последняя, ран вплетён;
- имя НЕ последней строкой POS → FAIL (name_line);
- имя дублируется в теле POS → WARN;
- Guest в EXP-слоте → WARN-напоминание (прямой заказ автора);
- запись вне случайного пула (adult unconfirmed → WARN; живой ростер Reze подтвёрден словом автора 2026-12-03 — тест гоняет синтетический ростер с неподтверждённой гостьей);
- Guest: <имя OC> → FAIL (конфликт происхождения);
- ocCanonGate не считает «Guest: …» OC-заявкой (взаимная развязка гейтов);
- эра: T5-39 и старше гейт молчит (applyFrom 40); --retro → WARN;
- слабое вплетение Appearance-рана → WARN (weave);
- корректный слот реального формата — полный прогон без FAIL/WARN гейта.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import gates  # noqa: E402


NICOLE_RUN = (
    "shoulder-length wavy dark-brown hair with side-swept bangs, "
    "warm amber-brown eyes, fair skin, curvy slim figure"
)


def _slot(paren, pos_lines=None, neg_lines=None, mark=""):
    s = gates.Slot("05", "guest-test-slug", paren, "")
    s.mark = mark
    s.pos = "\n".join(pos_lines or [])
    s.pos_lines = pos_lines or []
    s.neg = "\n".join(neg_lines or ["neg"])
    s.neg_lines = neg_lines or ["neg"]
    return s


def _good_pos(name_line="Nicole_Demara"):
    return [
        "Extremely detailed, absurdly detailed, absurdres, intricate details, "
        "cowboy shot, 1girl, solo,",
        f"{NICOLE_RUN}, large breasts,",
        "fitted silk slip dress, deep cleavage, the slip is the claim, "
        "fabric-made,",
        "leaning against the bar counter, hip cocked, one strap sliding "
        "off her shoulder,",
        "night lounge, warm amber lamps against cold night windows, "
        "her colors: the deal that closes,",
        "stylized 2D anime face, amber eyes confident, small nose, "
        "small mouth,",
        name_line,
    ]


class TestGuestGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = gates.GATES["guestGate"]
        assert cls.cfg["applyFrom"] == 40
        roster = gates.load_guest_roster()
        cls.entries = {g["canonical_name"]: g for g in roster["guests"]}

    def run_gate(self, slots, batch_no=40, retro=False, oc_names=()):
        warns, fails = [], []
        st = gates.check_guest_gate(
            slots, warns, fails, batch_no, retro, oc_names)
        return st, [f for f in fails if f[1] == "guest"], \
            [w for w in warns if w[1] == "guest"]

    def test_era_silent_before_40(self):
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)")],
            batch_no=39)
        self.assertEqual(st["mode"], "silent")
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_so_files_silent(self):
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513)")], batch_no=-1)
        self.assertEqual(st["mode"], "silent")
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_unknown_guest_fails(self):
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Marin Kitagawa · R+ · Y513 · P40_X)")])
        self.assertEqual(st["mode"], "FAIL")
        self.assertEqual(st["unknown"], 1)
        self.assertEqual(len(fails), 1)
        self.assertIn("Marin Kitagawa", fails[0][2])
        self.assertIn("guest-roster", fails[0][2])

    def test_roster_guest_passes_clean(self):
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)",
                   _good_pos())])
        self.assertEqual(st["guest_slots"], 1)
        self.assertEqual(st["unknown"], 0)
        self.assertEqual(st["name_line"], 0)
        self.assertEqual(st["weave"], 0)
        self.assertEqual(fails, [])
        # WARN про usage партии не звучит: usage пуст (первое использование)
        self.assertEqual(warns, [])

    def test_alias_lookup_passes(self):
        st, fails, _ = self.run_gate(
            [_slot("(VOLT · Guest: Nicole ZZZ · R+ · Y513 · P40_X)",
                   _good_pos())])
        self.assertEqual(fails, [])

    def test_name_not_last_line_fails(self):
        pos = _good_pos()
        pos[-1], pos[-2] = pos[-2], pos[-1]  # имя НЕ последняя строка
        st, fails, _ = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)", pos)])
        self.assertEqual(st["name_line"], 1)
        self.assertEqual(len(fails), 1)
        self.assertIn("ПОСЛЕДНЯЯ отдельная строка", fails[0][2])

    def test_name_missing_fails(self):
        st, fails, _ = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)",
                   _good_pos(name_line="amber night, empty bar"))])
        self.assertEqual(st["name_line"], 1)
        self.assertEqual(len(fails), 1)

    def test_name_duplicated_in_body_warns(self):
        pos = _good_pos()
        pos[3] = pos[3] + ", Nicole_Demara"
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)", pos)])
        self.assertEqual(fails, [])
        self.assertTrue(any("дублируется" in w[2] for w in warns))

    def test_weave_weak_warns(self):
        # v1.37.0 (SYSTEM REPAIR T5-40, PHASE 4 — ИНВЕРСИЯ): Appearance-ран
        # гостя больше НЕ требуется в POS (Nicole-тест автора: с полным
        # Appearance персонаж менее узнаваем). Позиция «ран гостя не
        # вплетён» — теперь ДОРОГА ПО УМОЛЧАНИЮ: ни weave-WARN, ни FAIL;
        # инъекцию ловит guestIdentity (era 41), не guestGate.
        pos = _good_pos()
        pos[1] = "black hair, red eyes,"  # ран гостя не вплетён — легально
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)", pos)])
        self.assertEqual(fails, [])
        self.assertEqual(st["weave"], 0)
        self.assertFalse(any("вплетён слабо" in w[2] for w in warns))

    def test_unconfirmed_adult_warns_random_pool(self):
        # Живой ростер больше не несёт unconfirmed-гостей (Reze подтверждена
        # прямым словом автора 2026-12-03: «я ручаюсь за взрослость Резе...
        # я разрешаю сейчас и навсегда» — ростер 1.1.0), поэтому WARN-ветка
        # «вне случайного пула» проверяется на синтетическом ростере.
        import copy
        from unittest import mock
        synthetic = copy.deepcopy(gates.load_guest_roster())
        for g in synthetic["guests"]:
            if g["canonical_name"] == "Reze":
                g["adult"] = {"status": "unconfirmed",
                              "basis": "синтетика теста: канонный возраст не заявлен"}
                g["random_pool"] = False
        with mock.patch.object(gates, "load_guest_roster",
                               lambda: synthetic):
            st, fails, warns = self.run_gate(
                [_slot("(VOLT · Guest: Reze · R+ · Y513 · P40_X)",
                       _good_pos(name_line="Reze"))])
        self.assertEqual(fails, [])
        self.assertEqual(st["random_pool_denied"], 1)
        self.assertTrue(any("вне случайного пула" in w[2] for w in warns))

    def test_exp_guest_warns(self):
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)",
                   _good_pos(), mark="⚗")])
        self.assertEqual(fails, [])
        self.assertTrue(any("EXP-слоте" in w[2] for w in warns))

    def test_guest_cannot_be_oc(self):
        st, fails, warns = self.run_gate(
            [_slot("(EXQUISITE · Guest: Luvv · R+ · Y574 · P39_VOID)",
                   _good_pos(name_line="Luvv"))],
            oc_names=["Luvv", "Sue", "Ana"])
        self.assertEqual(len(fails), 1)
        self.assertIn("не может быть OC", fails[0][2])

    def test_retro_mode_is_warn(self):
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Marin Kitagawa · R+ · Y513)")],
            batch_no=39, retro=True)
        self.assertEqual(st["mode"], "RETRO-WARN")
        self.assertEqual(fails, [])
        self.assertEqual(len(warns), 1)

    def test_oc_canon_ignores_guest_declaration(self):
        """Взаимная развязка: ocCanonGate не считает «Guest: X» OC-заявкой
        (иначе любой Guest-слот падал бы в unknown OC с v1.34.0)."""
        warns, fails = [], []
        st = gates.check_oc_canon(
            [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)")],
            warns, fails, 40, False, ["Luvv", "Sue", "Ana"])
        self.assertEqual(st["name_claims"], 0)
        self.assertEqual(st["unknown"], 0)
        self.assertEqual(fails, [])
        oc_fails = [f for f in fails if f[1] == "oc-canon"]
        self.assertEqual(oc_fails, [])

    def test_pos_name_with_parens_is_legal(self):
        """pos_name с дизамбигом (Lisa_(Genshin_Impact)) — легальная
        последняя строка: скобки в теле POS не ломают парсинг слота."""
        pos = _good_pos(name_line="Lisa_(Genshin_Impact)")
        pos[1] = (
            "long light-brown hair in a loose side braid draped over one "
            "shoulder, emerald green eyes, fair skin, full voluptuous "
            "mature figure, large breasts,")
        st, fails, warns = self.run_gate(
            [_slot("(VOLT · Guest: Lisa · R+ · Y513 · P40_X)", pos)])
        self.assertEqual(fails, [])
        self.assertEqual(st["name_line"], 0)

    def test_usage_sync_warn(self):
        rost = gates.load_guest_roster()
        nicole = next(g for g in rost["guests"]
                      if g["canonical_name"] == "Nicole Demara")
        nicole["usage"] = [{"batch": "T5-41", "slot": "P07",
                            "date": "2026-12-05", "mode": "requested"}]
        orig = gates.load_guest_roster
        try:
            gates.load_guest_roster = lambda: rost  # патч: живая запись
            st, fails, warns = self.run_gate(
                [_slot("(VOLT · Guest: Nicole Demara · R+ · Y513 · P40_X)",
                       _good_pos())])
            self.assertEqual(fails, [])
            self.assertTrue(any("usage партии T5-40" in w[2] for w in warns))
        finally:
            nicole["usage"] = []
            gates.load_guest_roster = orig


class TestGuestRosterSpec(unittest.TestCase):
    """Схема ростера — зеркалит валидатор №18 (для локального покрытия)."""

    def test_all_seeded_entries_female_confirmed_basis(self):
        rost = gates.load_guest_roster()
        for g in rost["guests"]:
            self.assertEqual(g["gender"], "female")
            self.assertIn(g["adult"]["status"], ("confirmed", "unconfirmed"))
            self.assertTrue(g["adult"]["basis"].strip())
            self.assertFalse(" " in g["pos_name"])
            self.assertTrue(g["appearance_run"].strip())
            self.assertTrue(g["franchise"].strip())

    def test_random_pool_only_confirmed(self):
        rost = gates.load_guest_roster()
        for g in rost["guests"]:
            if g.get("random_pool"):
                self.assertEqual(g["adult"]["status"], "confirmed")

    def test_roster_disjoint_from_oc_and_so(self):
        import json
        rost = gates.load_guest_roster()

        def gn(x):
            import re
            return re.sub(r"[\s_]+", " ", str(x).strip().lower()).strip()
        oc = json.loads(
            (ROOT / "specs" / "oc-canon.json").read_text(encoding="utf-8"))
        oc_names = {gn(k) for k, v in oc.get("ocs", {}).items()
                    if v.get("active", True)}
        so = json.loads(
            (ROOT / "specs" / "special-roster.json").read_text(encoding="utf-8"))
        so_names = {gn(g["name"]) for g in so.get("guests", []) if g.get("name")}
        for g in rost["guests"]:
            self.assertNotIn(gn(g["canonical_name"]), oc_names)
            self.assertNotIn(gn(g["canonical_name"]), so_names)


if __name__ == "__main__":
    unittest.main()

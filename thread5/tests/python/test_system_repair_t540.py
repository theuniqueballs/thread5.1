"""Юнит-тесты SYSTEM REPAIR AFTER T5-40 (gates.json 1.37.0) — заказ автора
2026-12-03, PHASE 1–7.

Авторский вердикт T5-40: R+ не доставлен практически нигде при машинной
квитанции PASS 0F/53W; carrierTruth/nudeTruth/ratingTruth 17/17;
claimFact ловил 12 объективных проблем и не блокировал; rplus_matrix —
текст без кода; прегардероб ≠ POS; Guest Appearance портил узнаваемость
(Nicole); EXP A/B грязный (NEG подавлял переменную).

Регрессионные фикстуры (заказ PHASE 2.6/7):
- ложный R+ из двух слабых токенов (no bra + deep cleavage без фронта);
- covered nipples без физической конструкции прикрытия;
- legit covered-nipple R+ с конструкцией — НЕ ломаем (T5-40 P03-класс);
- unrelated hand interaction (рука на гроссбухе ≠ эротический Interaction);
- hand interaction с носителем — считается (P03-класс: палец ловит бретель);
- физически невозможный cover object (Y585-класс: пояс на талии);
- Dresser/POS mismatch (Y584-класс: стак ≠ POS);
- POS/NEG variable mismatch в EXP A/B (H-23/H-25/H-29-класс);
- Guest Appearance Injection → guestIdentity FAIL;
- IP/франшизные названия в POS Guest — РАЗРЕШЕНЫ (бан отменён);
- rplusMatrix: декларативная матрица (Interaction 2 за пересчёт денег);
- affect: новая modern Y-карта без эмоционального слоя.
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import gates  # noqa: E402


def _slot(sid="05", paren="(VOLT · human · R+ · Y513 · P40_X)",
          pos_lines=None, neg_lines=None, thesis="", body_lines=None):
    s = gates.Slot(sid, "repair-test-slug", paren, "")
    s.pos = "\n".join(pos_lines or [])
    s.pos_lines = pos_lines or []
    s.neg = "\n".join(neg_lines or ["neg"])
    s.neg_lines = neg_lines or ["neg"]
    s.thesis = thesis
    s.body_lines = body_lines or ([paren] + (pos_lines or []))
    s.rating = "R+"
    s.genre = "VOLT"
    return s


BASE_NEG = [
    "young girl, immature body, oversized head, loli, shota, signature, "
    "watermark, artist name, logo, 1boy, photorealistic, bad anatomy, "
    "extra fingers, bad hands,",
    "washed-out, faded colors, low contrast, flat colors, desaturated,",
]


class TestCarrierRoles(unittest.TestCase):
    """PHASE 1/2.1: no bra — substrate; deep cleavage — требует фронт;
    covered nipples — требует конструкцию прикрытия."""

    @classmethod
    def setUpClass(cls):
        cls.ct = gates.GATES["carrierTruth"]
        cls.rt_cfg = gates.GATES["ratingTruth"]

    def test_roles_config(self):
        self.assertEqual(self.ct["minPrimary"], 1)
        roles = {c["token"]: c.get("role") for c in self.ct["carriers"]}
        self.assertEqual(roles["no bra"], "substrate")
        self.assertEqual(roles["deep cleavage"], "primary")
        self.assertEqual(roles["deep cleavage"], "primary")
        self.assertEqual(roles["covered nipples"], "primary")
        self.assertEqual(roles["taped nipples"], "primary")
        self.assertEqual(roles["pasties"], "primary")
        self.assertEqual(roles["handbra"], "primary")
        self.assertEqual(roles["underboob"], "primary")
        self.assertEqual(roles["see-through"], "primary")
        self.assertEqual(roles["wet clothes"], "secondary")
        self.assertEqual(roles["lingerie"], "secondary")
        self.assertEqual(roles["bare shoulder"], "edge")
        self.assertEqual(roles["bare back"], "edge")
        self.assertEqual(roles["wet body"], "substrate")
        self.assertEqual(roles["topless"], "substrate")
        # requires-группы
        req = {c["token"]: c.get("requires") for c in self.ct["carriers"]}
        self.assertEqual(req["covered nipples"], "coverConstruction")
        self.assertEqual(req["clothed nipples"], "coverConstruction")
        self.assertEqual(req["deep cleavage"], "openFront")
        self.assertTrue(self.ct.get("requiresGroups", {}).get("coverConstruction"))
        self.assertTrue(self.ct.get("requiresGroups", {}).get("openFront"))

    def test_no_bra_deep_cleavage_weak_combo_is_not_rplus(self):
        # T5-40-дефект: «no bra + deep cleavage» без открытого фронта
        # автоматически собирали R+ (17/17). Теперь — нет.
        pos = ("viewed from the front, upper body, 1girl, solo, "
               "long hair, fair skin, "
               "fitted evening dress, no bra, deep cleavage, "
               "standing in the lounge, warm light, stylized 2D anime face")
        implied = gates.rating_implied(pos, self.rt_cfg, strict=True)
        self.assertNotEqual(implied, "R+", "слабая пара токенов не R+")

    def test_no_bra_deep_cleavage_with_open_front_still_rplus(self):
        # авторский арсенал A: «открытая рубашка с выраженной подачей груди»
        pos = ("viewed from the front, upper body, 1girl, solo, "
               "long hair, fair skin, "
               "open shirt with nothing underneath, no bra, deep cleavage, "
               "covered nipples by the shirt's open fronts, "
               "the open fronts are the claim, "
               "stylized 2D anime face")
        implied = gates.rating_implied(pos, self.rt_cfg, strict=True)
        self.assertEqual(implied, "R+",
                         "легитимный открытый фронт с прикрытием = R+")

    def test_covered_nipples_without_construction_not_counted(self):
        # «covered nipples» словом, без объекта прикрытия — токен мёртв
        pos = ("1girl, solo, cocktail dress, covered nipples, "
               "standing at the bar, stylized face")
        scan = gates._carrier_scan(pos.lower())
        self.assertNotIn("covered nipples", scan["counted"])
        self.assertIn("covered nipples", scan["unsatisfied"])

    def test_covered_nipples_with_construction_counted(self):
        # T5-40 P03-класс: «covered nipples by the slip's own drape»
        pos = ("1girl, solo, satin slip, covered nipples by the slip's "
               "drape, the drape is the claim, midnight-made")
        scan = gates._carrier_scan(pos.lower())
        self.assertIn("covered nipples", scan["counted"])
        self.assertGreaterEqual(scan["primary"], 1)

    def test_carrier_truth_no_primary_fails_era41(self):
        # эра 41: слот только на субстрате → FAIL
        s = _slot(paren="(VOLT · human · R+ · Y513 · P40_X)",
                  pos_lines=["1girl, solo, dress, no bra, deep cleavage, "
                             "standing at the bar, stylized face"],
                  neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_carrier_truth([s], warns, fails, batch_no=41)
        self.assertEqual(st["no_primary"], ["P05"])
        self.assertTrue(any(f[1] == "carrier-truth" for f in fails))

    def test_carrier_truth_t540_legacy_reproduces_receipt(self):
        # CI-контракт P0-06: T5-40 normal-режим держит легаси-подсчёт
        s = _slot(paren="(VOLT · human · R+ · Y513 · P40_X)",
                  pos_lines=["1girl, solo, dress, no bra, deep cleavage, "
                             "standing at the bar, stylized face"],
                  neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_carrier_truth([s], warns, fails, batch_no=40)
        self.assertEqual(st["rplus_slots"], 1)
        # легаси: 2 токена (no bra + deep cleavage), оба body-класс → pass
        self.assertEqual(st["passing"], 1)
        self.assertEqual(fails, [])


class TestNudeTruthChannels(unittest.TestCase):
    """PHASE 2.2: covered nipples — канал только с конструкцией."""

    def test_covered_word_alone_is_not_nude_state(self):
        s = _slot(pos_lines=[
            "1girl, solo, cocktail dress, covered nipples, "
            "standing at the bar, stylized 2D anime face"],
            neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_nude_truth([s], warns, fails, batch_no=41)
        self.assertEqual(st["no_nude_state"], ["P05"])
        self.assertIn("P05", st["covered_word_only"])
        self.assertTrue(any(f[1] == "nude-truth" for f in fails))

    def test_covered_with_construction_passes(self):
        s = _slot(pos_lines=[
            "1girl, solo, satin slip, covered nipples by the slip's drape, "
            "the drape is the claim, stylized 2D anime face"],
            neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_nude_truth([s], warns, fails, batch_no=41)
        self.assertEqual(st["passing"], 1)
        self.assertEqual(st["channels"].get("covered", 0), 1)


class TestVoltRunHands(unittest.TestCase):
    """PHASE 2.4: рука на гроссбухе ≠ эротический Interaction."""

    def test_hands_group_cleaned(self):
        rt = gates._load_rating_techniques()
        hands = rt["volt_run"]["groups"]["hands"]
        for gone in ("palms", "wrist", "wrists", "holding", "wrapped",
                     "planted", "braced", "spreading", "lifting"):
            self.assertNotIn(gone, hands,
                             f"бытовой стем {gone} исключён из Interaction")
        for keep in ("gripping", "pulling", "tugging", "cupping"):
            self.assertIn(keep, hands)

    def test_ledger_hand_not_counted(self):
        # T5-40 P04: «one hand flat on the ledger, counting the drawer
        # with the other» — Interaction 2 за пересчёт денег
        s = _slot(pos_lines=[
            "1girl, solo, blazer, no bra, deep cleavage, "
            "one hand flat on the ledger, counting the drawer with "
            "the other, the lapels framing the centerline, "
            "viewed from behind the bar counter, upper body, "
            "bar after closing, register drawer open, "
            "breasts swaying, hips, thighs, skin, shoulders, spine"],
            neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_volt_run([s], warns, fails, batch_no=41)
        # руки на гроссбухе не считаются Interaction (контекста заявки нет)
        self.assertEqual(st["groups"].get("hands", 0), 0)

    def test_strap_interaction_counted(self):
        # T5-40 P03: «her thumb catching one fallen slip strap»
        s = _slot(pos_lines=[
            "1girl, solo, satin slip, no bra, deep cleavage, "
            "her thumb catching one fallen slip strap, the other slipped "
            "off her shoulder, the slipped straps are the claim, "
            "viewed from the front, cowboy shot, "
            "breasts swaying, hips, thighs, skin, shoulders, spine"],
            neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_volt_run([s], warns, fails, batch_no=41)
        self.assertGreaterEqual(st["groups"].get("hands", 0), 1)


class TestClaimFactFailEra(unittest.TestCase):
    """PHASE 2.3/2.6: объективные противоречия блокируют R+ (T5-41+)."""

    def test_claimfact_failfrom_41(self):
        self.assertEqual(gates.GATES["claimFact"]["failFrom"], 41)
        self.assertEqual(gates.GATES["claimFact"]["applyFrom"], 35)

    def test_shoulder_claim_fails_era41(self):
        # P05-класс T5-34/40: заявка запаркована на плече
        cfg = gates.GATES["claimFact"]
        s = _slot(pos_lines=[
            "1girl, solo, robe, bare shoulders, "
            "the robe slipping at her shoulder line, "
            "viewed from the side, upper body, stylized face"],
            neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_claim_fact([s], warns, fails, batch_no=41)
        self.assertEqual(st["caught"], ["P05"])
        self.assertTrue(any(f[1] == "claim-fact" for f in fails),
                        "эра 41: объективное противоречие = FAIL")

    def test_shoulder_claim_warns_retro(self):
        s = _slot(pos_lines=[
            "1girl, solo, robe, bare shoulders, "
            "the robe slipping at her shoulder line, "
            "viewed from the side, upper body, stylized face"],
            neg_lines=BASE_NEG)
        s.rating = "R+"
        warns, fails = [], []
        st = gates.check_claim_fact([s], warns, fails, batch_no=40,
                                    retro=True)
        self.assertEqual(st["caught"], ["P05"])
        self.assertEqual(fails, [], "ретро: WARN, история не переписывается")
        self.assertTrue(any(w[1] == "claim-fact" for w in warns))


class TestYSync(unittest.TestCase):
    """PHASE 3: выбранный прегардероб-стак доезжает до POS."""

    def test_ysync_catches_desync(self):
        # Y584-класс: стак катал veil dress, POS — oversized blazer
        stack = {"Y584": {
            "y_card": "Y584", "class": "COVER", "corridor": "A",
            "codes": [
                {"code": "CL-DR-10", "name": "Ceremonial Veil Dress",
                 "pos": "ceremonial dress of sheer veils, three layers "
                        "of decreasing opacity"},
                {"code": "CL-AC-04", "name": "Lace Elbow Gloves",
                 "pos": "lace elbow gloves, skin patterned through "
                        "the lace"},
            ],
        }}
        s = _slot(paren="(VOLT · human · R+ · Y584 · P40_X)",
                  pos_lines=[
                      "1girl, solo, oversized blazer with nothing "
                      "underneath, no bra, deep cleavage, "
                      "covered nipples by the lapel's inner fold, "
                      "the lapels are the claim, close-made"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y584"
        warns, fails = [], []
        with mock.patch.object(gates, "_load_pregarment",
                               lambda bn: stack):
            st = gates.check_ysync([s], warns, fails, batch_no=41)
        self.assertEqual(st["desync"], ["P05"])
        self.assertTrue(any(f[1] == "y-sync" for f in fails))

    def test_ysync_match_passes(self):
        stack = {"Y584": {
            "y_card": "Y584", "class": "COVER", "corridor": "A",
            "codes": [
                {"code": "CL-OU-08", "name": "Oversized Blazer Bare",
                 "pos": "oversized blazer with nothing underneath, "
                        "lapels framing the centerline"},
            ],
        }}
        s = _slot(paren="(VOLT · human · R+ · Y584 · P40_X)",
                  pos_lines=[
                      "1girl, solo, oversized blazer with nothing "
                      "underneath, lapels framing the centerline, "
                      "the lapels are the claim, close-made"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y584"
        warns, fails = [], []
        with mock.patch.object(gates, "_load_pregarment",
                               lambda bn: stack):
            st = gates.check_ysync([s], warns, fails, batch_no=41)
        self.assertEqual(st["desync"], [])
        self.assertEqual(fails, [])

    def test_ysync_override_does_not_fail(self):
        stack = {"Y584": {
            "y_card": "Y584",
            "codes": [{"code": "CL-DR-10", "name": "Veil",
                       "pos": "ceremonial dress of sheer veils"}],
        }}
        s = _slot(paren="(VOLT · human · R+ · Y584 · P40_X)",
                  pos_lines=[
                      "1girl, solo, oversized blazer with nothing "
                      "underneath, the lapels are the claim"],
                  neg_lines=BASE_NEG,
                  thesis="GAR-OVERRIDE: авторская замена — вейл не в сцене "
                         "закрытого бара (заказ автора, причина в брифе)")
        s.y_card = "Y584"
        warns, fails = [], []
        with mock.patch.object(gates, "_load_pregarment",
                               lambda bn: stack):
            st = gates.check_ysync([s], warns, fails, batch_no=41)
        self.assertEqual(st["desync"], [])
        self.assertEqual(fails, [])
        self.assertEqual(st["overrides"], 1)


class TestYCover(unittest.TestCase):
    """PHASE 3.2: cover_object достигает зоны (Y585-класс)."""

    def _card(self, cover_obj):
        return {"Y585": {
            "id": "Y585", "era": "modern",
            "components": {
                "exposure": {
                    "class": "PROCESS",
                    "cover_object": cover_obj,
                },
                "pose": "seated sideways",
                "pov": "booth side",
                "camera": "CAM06_side",
                "profiling": "VOLT",
            },
            "pattern": "sash feed",
        }}

    def test_waist_sash_cannot_cover_nipples(self):
        # Y585 T5-40: пояс на талии, заявка — прикрытие сосков
        ycards = self._card(
            "последний виток пояса поверх груди; фронт кимоно открыт")
        s = _slot(paren="(VOLT · human · R+ · Y585 · P40_X)",
                  pos_lines=[
                      "1girl, solo, silk kimono worn open, the sash "
                      "feeding through her fists, the sash's tail pooling "
                      "on the cushion, waist belt, "
                      "viewed from the booth side, upper body"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y585"
        warns, fails = [], []
        with mock.patch.object(gates, "load_y_cards",
                               lambda: ycards):
            st = gates.check_ycover([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["geometry_miss"])
        self.assertTrue(any(f[1] == "y-cover" for f in fails))

    def test_raised_sash_cover_passes(self):
        ycards = self._card(
            "последний виток пояса поверх груди; фронт кимоно открыт")
        s = _slot(paren="(VOLT · human · R+ · Y585 · P40_X)",
                  pos_lines=[
                      "1girl, solo, silk kimono worn open, the sash's "
                      "last wrap high on her chest over her breasts, "
                      "held taut across her chest, "
                      "viewed from the booth side, upper body"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y585"
        warns, fails = [], []
        with mock.patch.object(gates, "load_y_cards",
                               lambda: ycards):
            st = gates.check_ycover([s], warns, fails, batch_no=41)
        self.assertEqual(st["geometry_miss"], [])
        self.assertEqual(fails, [])


class TestABPair(unittest.TestCase):
    """PHASE 5: машинный дифф A/B (H-23/H-25/H-29-класс T5-40)."""

    def _ab_slots(self, pos_a, pos_b, neg_a, neg_b, sid_a="25",
                  sid_b="26"):
        sa = _slot(sid=sid_a, paren="(EXP · human · R · PL568 · P280_X)",
                   pos_lines=pos_a, neg_lines=neg_a)
        sb = _slot(sid=sid_b, paren="(EXP · human · R · PL568 · P280_X)",
                   pos_lines=pos_b, neg_lines=neg_b)
        sa.body_lines = [sa.paren, "ТЕСТ: пара (P" + sid_a + ", P" + sid_b
                         + ") H-23 depth of field"] + pos_a
        sb.body_lines = [sb.paren, "ТЕСТ: пара (P" + sid_a + ", P" + sid_b
                         + ") H-23 depth of field"] + pos_b
        return [sa, sb]

    def test_neg_pollution_dof(self):
        # H-23 T5-40: контроль P26 нёс depth of field в NEG
        pos_a = ["depth of field, 1girl, solo, corset, atelier, face"]
        pos_b = ["1girl, solo, corset, atelier, face"]
        neg_a = list(BASE_NEG)
        neg_b = list(BASE_NEG) + ["depth of field, blur tags"]
        slots = self._ab_slots(pos_a, pos_b, neg_a, neg_b)
        warns, fails = [], []
        st = gates.check_abpair(slots, warns, fails, batch_no=41)
        self.assertEqual(st["neg_polluted"], ["P25+P26"])
        self.assertTrue(any(f[1] == "ab-pair" for f in fails))

    def test_neg_mismatch(self):
        # H-29 T5-40: NEG веток различался
        pos_a = ["8k, ultra-detailed, highres, 1girl, vending machine"]
        pos_b = ["1girl, vending machine"]
        neg_a = list(BASE_NEG) + ["masterpiece, jacket zipped"]
        neg_b = list(BASE_NEG) + ["jacket zipped"]
        slots = self._ab_slots(pos_a, pos_b, neg_a, neg_b, "29", "30")
        warns, fails = [], []
        st = gates.check_abpair(slots, warns, fails, batch_no=41)
        self.assertEqual(st["neg_mismatch"], ["P29+P30"])
        self.assertTrue(any(f[1] == "ab-pair" for f in fails))

    def test_clean_pair_passes(self):
        pos_a = ["depth of field, 1girl, solo, corset, atelier, face, "
                 "light, skin"]
        pos_b = ["1girl, solo, corset, atelier, face, light, skin"]
        slots = self._ab_slots(pos_a, pos_b, list(BASE_NEG),
                               list(BASE_NEG))
        warns, fails = [], []
        st = gates.check_abpair(slots, warns, fails, batch_no=41)
        self.assertEqual(st["neg_polluted"], [])
        self.assertEqual(st["neg_mismatch"], [])
        self.assertEqual(fails, [])

    def test_retro_t540_warns_not_fails(self):
        pos_a = ["depth of field, 1girl, solo, corset, atelier, face"]
        pos_b = ["1girl, solo, corset, atelier, face"]
        neg_b = list(BASE_NEG) + ["depth of field, blur tags"]
        slots = self._ab_slots(pos_a, pos_b, list(BASE_NEG), neg_b)
        warns, fails = [], []
        st = gates.check_abpair(slots, warns, fails, batch_no=40,
                                retro=True)
        self.assertEqual(fails, [], "ретро: история не переписывается")
        self.assertTrue(any(w[1] == "ab-pair" for w in warns))


class TestGuestIdentity(unittest.TestCase):
    """PHASE 4: Guest без Appearance Injection; IP разрешён."""

    def _guest_slot(self, pos_lines, sid="04"):
        s = _slot(sid=sid, paren="(VOLT · Guest: Nicole Demara · R+ · "
                                 "Y584 · P102_X)",
                  pos_lines=pos_lines, neg_lines=BASE_NEG)
        return s

    def test_appearance_injection_flagged(self):
        # T5-40 P04: полный Appearance-ран Nicole вплетён в POS
        s = self._guest_slot([
            "1girl, solo, shoulder-length wavy dark-brown hair with "
            "side-swept bangs, warm amber-brown eyes, fair skin, "
            "curvy slim figure with a generous bust, "
            "oversized blazer, the lapels are the claim,",
            "stylized 2D anime face,",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertIn("P04", st["injected"])
        self.assertTrue(any(f[1] == "guest-identity" for f in fails))

    def test_name_only_clean(self):
        # новая доктрина: имя + сцена/одежда/поза, БЕЗ Appearance-рана
        s = self._guest_slot([
            "1girl, solo, oversized blazer with nothing underneath, "
            "the lapels are the claim, close-made,",
            "viewed from behind the bar counter, upper body, "
            "stylized 2D anime face,",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertEqual(st["injected"], [])
        self.assertEqual(st["identity_clean"], 1)
        self.assertEqual(fails, [])

    def test_franchise_trigger_allowed_in_pos(self):
        # IP-бан отменён: франшиза-триггер в POS Guest легален
        # (раньше «Zenless Zone Zero» числился «никогда» в ТЕМА-СЛОВАХ)
        s = self._guest_slot([
            "1girl, solo, Zenless Zone Zero, oversized blazer, "
            "the lapels are the claim,",
            "stylized 2D anime face,",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertEqual(fails, [])
        self.assertIn("P04", st["franchise_triggers"])
        # франшиза не считается инъекцией Appearance
        self.assertEqual(st["injected"], [])


class TestStyleDrift(unittest.TestCase):
    """PHASE 6: десятилетние триггеры."""

    def test_80s_bounce_caught(self):
        s = _slot(pos_lines=[
            "1girl, solo, wine-red hair in a volumetric blowout with "
            "80s bounce, corset, atelier, stylized 2D anime face"],
            neg_lines=BASE_NEG)
        warns, fails = [], []
        st = gates.check_style_drift([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["hits"])
        self.assertTrue(any(f[1] == "style-drift" for f in fails))

    def test_gold_anime_not_false_positive(self):
        # P19 T5-40: «gold anime eyes» ≠ «old anime» (границы слов)
        s = _slot(pos_lines=[
            "1girl, solo, stylized 2D anime face, gold anime eyes "
            "dry-smiling, small nose, small mouth"],
            neg_lines=BASE_NEG)
        warns, fails = [], []
        st = gates.check_style_drift([s], warns, fails, batch_no=41)
        self.assertEqual(st["hits"], [])
        self.assertEqual(fails, [])

    def test_intentional_retro_exempt(self):
        s = _slot(pos_lines=[
            "1girl, solo, retro anime style, [INTENTIONAL RETRO], "
            "80s city, stylized face"],
            neg_lines=BASE_NEG)
        warns, fails = [], []
        st = gates.check_style_drift([s], warns, fails, batch_no=41)
        self.assertEqual(st["hits"], [])


class TestRplusMatrix(unittest.TestCase):
    """PHASE 1.5/2.6: THESIS-суммы машинно проверяемы."""

    def test_missing_matrix_flagged(self):
        s = _slot(thesis="«СДЕЛКА ЗАКРЫТА: БЛЕЙЗЕР, ЛАПКИ, ЛЕДЖЕР»")
        warns, fails = [], []
        st = gates.check_rplus_matrix([s], warns, fails, batch_no=41)
        self.assertTrue(any(f[1] == "rplus-matrix" for f in fails),
                        "R+ THESIS без матрицы — декларация не проверяема")

    def test_declared_interaction_without_delivery(self):
        # T5-40 P04: INTERACTION 2 за пересчёт денег
        s = _slot(
            thesis=("«КАССА ДОСЧИТАНА» R+ МАТРИЦА: CARRIER 2 + "
                    "EXPOSURE 2 + INTERACTION 2 (ладонь+купюры) + "
                    "COMPOSITION 2 (кассовая лампа) + POSE 1 + "
                    "CAMERA 1 + MATERIAL 1 = СУММА 9"),
            pos_lines=[
                "1girl, solo, blazer, no bra, deep cleavage, "
                "one hand flat on the ledger, counting the drawer, "
                "viewed from behind the bar counter, upper body, "
                "register light, stylized face"],
            neg_lines=BASE_NEG)
        warns, fails = [], []
        st = gates.check_rplus_matrix([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["broken"])
        self.assertIn("P05", st["declared_not_delivered"])
        self.assertTrue(any(f[1] == "rplus-matrix" for f in fails))

    def test_valid_matrix_passes(self):
        s = _slot(
            thesis=("«СЛИП И БРЕТЕЛЬКИ» R+ МАТРИЦА: CARRIER 2 + "
                    "EXPOSURE 2 + INTERACTION 2 (палец ловит бретельку) + "
                    "COMPOSITION 2 (кадр на зоне) + POSE 1 + CAMERA 1 + "
                    "MATERIAL 2 = СУММА 10"),
            pos_lines=[
                "viewed from the front, cowboy shot, 1girl, solo, "
                "satin slip, no bra, deep cleavage, covered nipples by "
                "the slip's drape, one strap hooked back on by a thumb, "
                "the slipped straps are the claim, midnight-made"],
            neg_lines=BASE_NEG)
        warns, fails = [], []
        st = gates.check_rplus_matrix([s], warns, fails, batch_no=41)
        self.assertEqual(st["valid"], 1)
        self.assertEqual(st["broken"], [])
        self.assertEqual(fails, [])


class TestAffectGate(unittest.TestCase):
    """Y RECOVERY: affect-слой новых modern-карт + доставка в POS."""

    def _card(self, affect):
        return {"Y599": {
            "id": "Y599", "era": "modern",
            "components": {
                "exposure": {"class": "LINGERIE",
                             "cover_object": "бретельки сошли"},
                "pose": "thumb catches strap",
                "pov": "front",
                "camera": "CAM01_front",
                "affect": affect,
                "profiling": "EXQ/B",
            },
            "pattern": "slip strap pattern",
        }}

    def test_new_modern_card_without_affect_fails(self):
        ycards = self._card(None)
        s = _slot(paren="(EXQUISITE · Miyu · R+ · Y599 · P96_X)",
                  pos_lines=["1girl, slip, strap, thumb"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y599"
        warns, fails = [], []
        with mock.patch.object(gates, "load_y_cards",
                               lambda: ycards):
            st = gates.check_affect([s], warns, fails, batch_no=41)
        self.assertEqual(st["no_affect"], ["P05"])
        self.assertTrue(any(f[1] == "affect" for f in fails))

    def test_affect_not_delivered_fails(self):
        ycards = self._card({
            "emotion": "caught reading at midnight",
            "facial_action": "blush on her cheeks, small fang at rest",
            "gaze_target": "down at the viewer",
            "head_orientation": "head tilted slightly down",
            "body_signal": "thumb catching the strap",
            "intensity": "noticeable",
        })
        # POS без румянца/взгляда — доставка потеряна
        s = _slot(paren="(EXQUISITE · Miyu · R+ · Y599 · P96_X)",
                  pos_lines=["1girl, satin slip, straps, cowboy shot, "
                             "stylized 2D anime face"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y599"
        warns, fails = [], []
        with mock.patch.object(gates, "load_y_cards",
                               lambda: ycards):
            st = gates.check_affect([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["not_delivered"])
        self.assertTrue(any(f[1] == "affect" for f in fails))

    def test_affect_delivered_passes(self):
        ycards = self._card({
            "emotion": "caught reading at midnight",
            "facial_action": "blush on her cheeks, small fang at rest",
            "gaze_target": "down at the viewer",
            "head_orientation": "head tilted slightly down",
            "body_signal": "thumb catching the strap",
            "intensity": "noticeable",
        })
        s = _slot(paren="(EXQUISITE · Miyu · R+ · Y599 · P96_X)",
                  pos_lines=[
                      "1girl, satin slip, straps fallen, "
                      "blush on her cheeks, looking down at the viewer, "
                      "head tilted slightly down, "
                      "thumb catching the strap, cowboy shot, "
                      "stylized 2D anime face"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y599"
        warns, fails = [], []
        with mock.patch.object(gates, "load_y_cards",
                               lambda: ycards):
            st = gates.check_affect([s], warns, fails, batch_no=41)
        self.assertEqual(st["not_delivered"], [])
        self.assertEqual(st["with_affect"], 1)

    def test_legacy_cards_not_flagged(self):
        # старые Y (до волны AFTER HOURS) без affect — НЕ ошибка
        ycards = {"Y569": {"id": "Y569", "era": "modern",
                           "components": {"exposure": {}},
                           "pattern": "old card"}}
        s = _slot(paren="(VOLT · human · R+ · Y569 · P40_X)",
                  pos_lines=["1girl, top, shelf"],
                  neg_lines=BASE_NEG)
        s.y_card = "Y569"
        warns, fails = [], []
        with mock.patch.object(gates, "load_y_cards",
                               lambda: ycards):
            st = gates.check_affect([s], warns, fails, batch_no=41)
        self.assertEqual(st["modern_new"], 0)
        self.assertEqual(fails, [])


class TestT540RetroFixture(unittest.TestCase):
    """T5-40 — regression fixture: новые гейты видят дефекты сданного
    батча WARN-ами (история не переписывается, квитанция не трогается)."""

    BATCH = ROOT / "batches" / "T5-40.md"

    @classmethod
    def setUpClass(cls):
        cls.text, cls.header, cls.slots = gates.parse_batch(cls.BATCH)

    def test_t540_batch_untouched(self):
        # SHA-замок: файл сданной партии не менялся
        import hashlib
        sha = hashlib.sha256(
            self.BATCH.read_bytes().replace(b"\r\n", b"\n")
        ).hexdigest()
        self.assertEqual(
            sha, "18b679a1be787ab52573008438e769a7c0bd3afb34ecd75924"
                 "dfde120c5aa919",
            "T5-40 исторически неизменен (read-only)")

    def test_retro_ysync_catches_pregarment_desync(self):
        warns, fails = [], []
        st = gates.check_ysync(self.slots, warns, fails, batch_no=40,
                               retro=True)
        # авторская таблица: Y584 blazer≠veil, Y587 sheet≠towel, Y589
        # wet silk≠fishnet, Y594 towel≠shirt/robe, Y595 corset+pasties≠
        # latex, Y599 slip≠stockings — 15 рассинхронов
        self.assertGreaterEqual(len(st["desync"]), 10)
        self.assertEqual(fails, [], "ретро — WARN")

    def test_retro_abpair_catches_neg_pollution(self):
        warns, fails = [], []
        st = gates.check_abpair(self.slots, warns, fails, batch_no=40,
                                retro=True)
        # H-23 (P25/P26), H-25 (P31/P32) — переменная в NEG контроля
        self.assertGreaterEqual(len(st["neg_polluted"]), 3)
        self.assertEqual(fails, [])

    def test_retro_guest_identity_catches_injection(self):
        warns, fails = [], []
        st = gates.check_guest_identity(self.slots, warns, fails,
                                        batch_no=40, retro=True)
        self.assertEqual(len(st["injected"]), 6,
                         "все 6 гостей T5-40 несли Appearance-ран")

    def test_retro_style_drift_catches_80s_bounce(self):
        warns, fails = [], []
        st = gates.check_style_drift(self.slots, warns, fails,
                                     batch_no=40, retro=True)
        self.assertEqual(sorted(st["hits"]), ["P25", "P26"])

    def test_retro_rplus_matrix_flags_broken(self):
        warns, fails = [], []
        st = gates.check_rplus_matrix(self.slots, warns, fails,
                                      batch_no=40, retro=True)
        # реальные дефекты T5-40: P02 (композиция=свет), P05/P11/P12/P17/P19/P20
        # (Interaction за бытовой реквизит, P11 — сумма 12 вне окна)
        self.assertGreaterEqual(len(st["broken"]), 7)
        self.assertIn("P05", st["broken"])
        self.assertGreaterEqual(len(st["declared_not_delivered"]), 5)

    def test_retro_affect_flags_missing_layer(self):
        # v1.30.0 camera.json: affect-профили добавлены картам Y584–Y600
        # как метаданные будущей сборки (pattern не менялся); T5-40
        # read-only — его POS аффект не доставляет, retro это и показывает
        warns, fails = [], []
        st = gates.check_affect(self.slots, warns, fails, batch_no=40,
                                retro=True)
        self.assertEqual(st["modern_new"], 17)
        self.assertEqual(st["with_affect"], 17,
                         "карты несут affect (camera.json 1.30.0)")
        self.assertGreaterEqual(
            len(st["not_delivered"]), 10,
            "POS T5-40 affect не доставляет — фикстура подтверждает разрыв")

    def test_normal_mode_receipt_reproduced(self):
        # CI-контракт: normal-режим T5-40 = PASS 0 FAIL (квитанция сдачи)
        import subprocess
        r = subprocess.run(
            [sys.executable, "tools/gates.py", "batches/T5-40.md"],
            cwd=ROOT, capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])
        self.assertIn("ВЕРДИКТ: PASS", r.stdout)


class TestGateRegistry(unittest.TestCase):
    """Реестр цепочки: новые секции gates.json имеют impl+receiptField+test
    (проверка №14 валидатора — молчание гейтов исключено)."""

    def test_new_sections_registered(self):
        reg = __import__("json").loads(
            (ROOT / "specs/gate-registry.json").read_text("utf-8"))
        sections = {row["section"] for row in reg.get("gates", [])}
        for sec in ("ySync", "yCover", "abPair", "guestIdentity",
                    "styleDrift", "rplusMatrix", "affect"):
            self.assertIn(sec, sections,
                          f"секция {sec} обязана быть в gate-registry")


if __name__ == "__main__":
    unittest.main()


class TestLabFixtures(unittest.TestCase):
    """Y RECOVERY §4: обязательный сценарий взаимодействия со зрителем —
    текстовый fixture (без генерации). Проверяет: (1) POV ≠ gaze (камера
    между колен ≠ взгляд вниз — обе строки заявлены отдельно); (2) физика
    позы сходится; (3) румянец/мимика доставлены в expected POS-строки;
    (4) Nicole LAB: три ветки различаются ТОЛЬКО идентификационным блоком;
    (5) Y-LAB кейсы несут носитель-механику, не слова."""

    FX = ROOT / "tests" / "fixtures"

    def _load(self, name):
        return json.loads((self.FX / name).read_text(encoding="utf-8"))

    def test_between_knees_fixture_complete(self):
        fx = self._load("lab-affect-between-knees.json")
        st = fx["structured"]
        # POV камеры и взгляд разведены
        self.assertIn("camera between her knees", st["camera"])
        self.assertIn("down directly at the viewer",
                      st["affect"]["gaze_target"])
        self.assertNotIn("knees", st["affect"]["gaze_target"])
        # голова и глаза согласованы (не противоречат)
        self.assertIn("down", st["affect"]["head_orientation"])
        # румянец доставлен в POS-строки
        joined = " ".join(st["expected_pos_lines"]).lower()
        self.assertIn("blush", joined)
        self.assertIn("smile", joined)
        self.assertIn("looking down directly at the viewer", joined)
        # одежда на месте — сцена не требует обнажения
        self.assertIn("in place", joined)
        # все 7 вопросов протокола отвечены
        self.assertEqual(len(fx["consistency_answers"]), 7)

    def test_nicole_lab_branches_differ_only_in_id_block(self):
        fx = self._load("lab-guest-identity-nicole.json")
        branches = fx["branches"]
        # полный Appearance НЕ добавляется ни в одной ветке
        for b in ("A", "B", "C"):
            self.assertNotIn("appearance", branches[b]["id_block"].lower())
        # франшиза-триггер — в B и C
        self.assertIn("Zenless", branches["B"]["id_block"])
        self.assertIn("Zenless", branches["C"]["id_block"])
        # фиксированная сцена одна на все ветки
        self.assertIn("scene", fx["fixed_scene"])

    def test_y_lab_calibration_cases(self):
        fx = self._load("lab-y-cards.json")
        cases = {c["id"]: c for c in fx["cases"]}
        # 4 кейса: P18, P20, P03 (эталоны) + Y585 (дефект-починка)
        self.assertIn("YLAB-3", cases)
        self.assertIn("YLAB-4", cases)
        # эталон P03 несёт coverConstruction-носитель
        self.assertIn("drape", cases["YLAB-3"]["carrier_recipe"])
        # дефект Y585 несёт транспортную фразу починки
        self.assertTrue(
            any("across her chest" in v for v in cases["YLAB-4"]["repair_variants"]))
        # affect у эталонов — рисуемые признаки, не названия кадров
        for cid in ("YLAB-1", "YLAB-2"):
            fa = cases[cid]["affect"]["facial_action"]
            self.assertGreaterEqual(len(fa.split()), 4)

    def test_affect_layer_on_wave_584_600(self):
        cam = json.loads(
            (ROOT / "specs" / "camera.json").read_text(encoding="utf-8"))
        cards = {c["id"]: c for c in cam["y_cards"]["cards"]}
        req = gates.GATES["affect"]["requiredFields"]
        emotions, gazes = [], []
        for n in range(584, 601):
            cid = f"Y{n}"
            affect = (cards[cid]["components"] or {}).get("affect") or {}
            for f in req:
                self.assertTrue(
                    affect.get(f), f"{cid}: affect.{f} отсутствует")
            emotions.append(affect["emotion"])
            gazes.append(affect["gaze_target"])
        # разнообразие волны: ≥6 состояний, ≤3 одного архетипа (фактически 1)
        self.assertGreaterEqual(len(set(emotions)), 6,
                                "«румянец и улыбка ×17» запрещена")
        self.assertGreaterEqual(len(set(gazes)), 4)
        top = max(Counter(emotions).values())
        self.assertLessEqual(top, 3)
        # pattern не менялся — T5-40 sha-замок выше уже проверен


import json  # noqa: E402  (для фикстур выше)
from collections import Counter  # noqa: E402


class TestYCoverCalibration(unittest.TestCase):
    """v1.37.0 калибровка yCover: Y585 (P07 T5-40) — единственный
    геометрический промах ретро-фикстуры; границы слов («lap» ⊄ «lapel»);
    полные вещи (hem на бёдрах) промахом не являются."""

    def test_retro_y585_caught_p11_not(self):
        text, header, slots = gates.parse_batch(
            ROOT / "batches" / "T5-40.md")
        warns, fails = [], []
        st = gates.check_ycover(slots, warns, fails, batch_no=40, retro=True)
        # Y585 P07 — авторский случай: пояс сквозь кулаки не прикрывает грудь
        self.assertEqual(st["geometry_miss"], ["P07"])
        self.assertTrue(any(w[1] == "y-cover" and w[0] == "P07"
                            for w in warns))
        # P04 (лацканы на зоне) и P11 (wet dress: hem на бёдрах легален
        # для полных вещей) — НЕ промахи
        self.assertNotIn("P04", st["geometry_miss"])
        self.assertNotIn("P11", st["geometry_miss"])


class TestGuestIdentityZeroAppearance(unittest.TestCase):
    """v1.38.0 (приказ 2026-12-05, вербатим: «ну я же говорил, никакого
    описания глаз, волос и других каких-то appearance в слотах с гостями
    давай-ка убирай, потом выясним какого лешего они там появились»):
    НОЛЬ appearance в слоте гостя — парафраз ловится, не только дословный
    ран; T5-41 пронёс полные appearance-строки под порогом ≥2 стемов."""

    def _guest_slot(self, pos_lines, sid="05"):
        return _slot(sid=sid,
                     paren="(VOLT · Guest: Nicole Demara · R+ · Y605 · "
                           "P102_X)",
                     pos_lines=pos_lines, neg_lines=list(BASE_NEG))

    def test_paraphrased_appearance_flagged(self):
        # живой случай T5-41 P05: 1 дословный стем, полный appearance
        # парафразом — v1.37.0 молчал (порог ≥2), v1.38.0 валит лексиконом
        s = self._guest_slot([
            "Extremely detailed, absurdres, 1girl, solo,",
            "  zenless zone zero,",
            "  dark-brown hair in waves with a side part, amber eyes, "
            "fair skin, curvy slim build, full bust,",
            "open white work shirt as the only layer, the placket is the "
            "claim, take-made,",
            "stylized 2D anime face, gaze deal-level, small nose, "
            "small mouth",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["injected"])
        self.assertTrue(any(f[1] == "guest-identity" for f in fails))
        self.assertIn("hair", fails[0][2])  # лексикон назван в сообщении

    def test_single_verbatim_stem_flagged(self):
        # порог ≥2 → ≥1: единственный дословный стем ростера тоже валит
        s = self._guest_slot([
            "1girl, solo, oversized blazer with nothing underneath, "
            "generous bust, the lapels are the claim,",
            "stylized 2D anime face,",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["injected"])
        self.assertTrue(any(f[1] == "guest-identity" for f in fails))

    def test_appearance_in_meta_flagged(self):
        # лексикон сканит ВСЁ тело слота: Body:/HS:/IE — не только POS
        s = self._guest_slot([
            "1girl, solo, oversized blazer, the lapels are the claim,",
            "stylized 2D anime face,",
            "Nicole_Demara"])
        s.body_lines = [
            "(VOLT · Guest: Nicole Demara · R+ · Y605 · P102_X)",
            "Body: канон ростера — curvy slim build, generous bust",
            "· HS: канон ростера — dark-brown waves with a side part",
            "IE: \"amber eyes on the count\"",
        ] + s.pos_lines
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertIn("P05", st["injected"])

    def test_gaze_and_mimicry_not_flagged(self):
        # gaze/мимика — выражение, не внешность: не флагаются
        s = self._guest_slot([
            "1girl, solo,",
            "  zenless zone zero,",
            "oversized blazer with nothing underneath, the lapels are "
            "the claim, close-made,",
            "stylized 2D anime face, gaze deal-level, small nose, "
            "small mouth, a small confident smile at the count",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertEqual(st["injected"], [])
        self.assertEqual(st["identity_clean"], 1)
        self.assertEqual(fails, [])
        # франшиза-триггер — легален и посчитан
        self.assertEqual(st["franchise_triggers"], ["P05"])

    def test_one_eye_closed_is_action_not_appearance(self):
        # «one eye closed» — прищур-действие (единственное число), не
        # описание глаз — лексикон флагает только «eyes» (мн.)
        s = self._guest_slot([
            "1girl, solo, chainsaw man, cafe shirt, the knot is the claim,",
            "one eye closed to the spark",
            "Reze"])
        s.paren = "(VOLT · Guest: Reze · R+ · Y606 · P102_X)"
        s.body_lines = [s.paren] + s.pos_lines
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=41)
        self.assertEqual(st["injected"], [])
        self.assertEqual(fails, [])

    def test_retro_is_warn(self):
        s = self._guest_slot([
            "1girl, solo, dark-brown hair in waves, amber eyes, "
            "fair skin, curvy slim build,",
            "Nicole_Demara"])
        warns, fails = [], []
        st = gates.check_guest_identity([s], warns, fails, batch_no=40,
                                         retro=True)
        self.assertIn("P05", st["injected"])
        self.assertTrue(any(w[1] == "guest-identity" for w in warns))
        self.assertEqual(fails, [], "ретро: история не переписывается")


class TestCharSpecGuestExempt(unittest.TestCase):
    """v1.38.0: charSpec «ВЕЗДЕ ВСЁ» (директива 2026-11-01) освобождает
    Guest-слоты — идентичность гостя несут имя-тег + франшиза-триггер;
    требование hair/eye/skin/body вернуло бы appearance-инъекцию."""

    def test_guest_without_identity_passes(self):
        s = _slot(paren="(VOLT · Guest: Nicole Demara · R+ · Y605 · P102_X)",
                  pos_lines=[
                      "1girl, solo,",
                      "  zenless zone zero,",
                      "oversized blazer with nothing underneath, "
                      "the lapels are the claim, close-made,",
                      "stylized 2D anime face, gaze deal-level, "
                      "small nose, small mouth",
                      "Nicole_Demara"],
                  neg_lines=list(BASE_NEG))
        warns, fails = [], []
        gates.check_char_spec([s], fails, warns, batch_no=41)
        self.assertEqual(fails, [])
        self.assertEqual(warns, [])

    def test_human_without_identity_still_flagged(self):
        # обычные слоты закон не отпускает: «ВЕЗДЕ ВСЁ» живёт для
        # OC/human/kin — Guest исключение, не отмена закона
        s = _slot(paren="(VOLT · human · R+ · Y605 · P102_X)",
                  pos_lines=[
                      "1girl, solo, blazer, the lapels are the claim,",
                      "stylized 2D anime face"],
                  neg_lines=list(BASE_NEG))
        warns, fails = [], []
        gates.check_char_spec([s], fails, warns, batch_no=41)
        self.assertEqual(len(fails), 1)
        self.assertEqual(fails[0][1], "char-spec")

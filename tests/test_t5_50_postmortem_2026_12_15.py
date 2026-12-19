# -*- coding: utf-8 -*-
"""POST-MORTEM T5-50 (директива 2026-12-15) — регрессии новых классов.

Директива «POST-MORTEM T5-50 + NEG-2 / EXP QUALITY REPAIR», PART 11:
классы, найденные рендер-проходом автора, обязаны ловиться ДО выдачи
батча автору. Проверки — WARN-уровень (ядро core/prompt.py), исторические
партии не пересматриваются; фикстуры здесь синтетические, кроме данных
канона (Mab-локи) и стора вердиктов (T5-50 инжест).
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0, str(ROOT))

from core import lab                    # noqa: E402
from core import prompt as pp           # noqa: E402
from core import characters as cc       # noqa: E402

BDIR = ROOT / "batches" / "T5-50"


# --------------------------------------------------------------- фиксстуры

def _slot(sid="P01", guards=(), pos=None, **extra):
    return {
        "id": sid, "character_id": None, **extra,
        "pos": pos or {},
        "neg": {"thematic_guards": list(guards)},
    }


# ================================================= PART 3 — инверсные гарды

class TestNegationConflicts(unittest.TestCase):
    """«no X» против явного X в POS (урок P03 T5-50)."""

    def test_p03_class_fires(self):
        slot = _slot(pos={"body": ["ball joints at elbows and knees",
                                    "faint bisque seams at elbows and knees"],
                          "weave": ["standing en-garde + full body shot"]},
                     guards=["no ball joints", "no seams"])
        fires = pp.check_negation_conflicts(slot)
        self.assertTrue(any("ball joints" in f for f in fires), fires)
        self.assertTrue(any("seams" in f for f in fires), fires)

    def test_clean_guard_silent(self):
        slot = _slot(pos={"scene": ["a hangar at night"]},
                     guards=["no gore", "no blood", "second person in frame"])
        self.assertEqual(pp.check_negation_conflicts(slot), [])

    def test_single_token_object_only_long(self):
        # «no pendant» — одиночный токен: ловится при вхождении в POS;
        # без вхождения предмета — тишина
        s1 = _slot(pos={"body": ["a key pendant at the throat"]},
                   guards=["no pendant"])
        self.assertEqual(len(pp.check_negation_conflicts(s1)), 1)
        s2 = _slot(pos={"scene": ["a battlefield at dusk"]},
                   guards=["no gore"])
        self.assertEqual(pp.check_negation_conflicts(s2), [])
        # «tan skin» — фраза: не деградирует до «skin», «pale skin» не матчится
        s3 = _slot(pos={"body": ["pale skin, matte finish"]},
                   guards=["tan skin"])
        self.assertEqual(pp.check_negation_conflicts(s3), [])

    def test_gore_not_promoted_to_global(self):
        # PART 3: gore не становится универсальным запретом проекта —
        # проверка НЕ навязывает гард, а лишь ловит конфликт с POS
        slot = _slot(pos={"scene": ["the chrome clinic"]}, guards=["gore"])
        self.assertEqual(pp.check_negation_conflicts(slot), [])


# =========================================== PART 3 — вторичные сущности

class TestEntityGuardSuppression(unittest.TestCase):
    """«second person in frame» против ключа сцены (урок P05)."""

    def test_hologram_companion_fires(self):
        slot = _slot(
            pos={"action": ["one hand reaching toward the hologram's hand"],
                 "scene": ["a projector on the floor"]},
            guards=["second person in frame", "gore", "child"])
        fires = pp.check_entity_guard_suppression(slot)
        self.assertEqual(len(fires), 1)
        self.assertIn("hologram", fires[0])

    def test_scene_attributive_silent(self):
        # «mecha hangar» — атрибутив сцены, не актор: шум не поднимается
        slot = _slot(pos={"scene": ["a mecha hangar at night"]},
                     guards=["second person in frame"])
        self.assertEqual(pp.check_entity_guard_suppression(slot), [])

    def test_idiom_ghost_silent(self):
        slot = _slot(pos={"style": ["a ghost of a smile"]},
                     guards=["second person in frame"])
        self.assertEqual(pp.check_entity_guard_suppression(slot), [])

    def test_no_second_person_guard_silent(self):
        slot = _slot(pos={"action": ["one hand reaching toward the hologram"]},
                     guards=["gore", "child"])
        self.assertEqual(pp.check_entity_guard_suppression(slot), [])


# ============================================ PART 6 — кадр weave × camera

class TestWeaveCameraCrop(unittest.TestCase):
    """Клеймо-суффикс против кропа камеры (уроки P02…P30 T5-50)."""

    def test_weave_upper_vs_camera_cowboy(self):
        slot = _slot(pos={
            "weave": ["seated + upper body shot, waist up, face fully visible"],
            "camera": ["rule of thirds composition, cowboy shot, mid-thigh up"]})
        fires = pp.check_weave_camera_crop(slot)
        self.assertEqual(len(fires), 1)
        self.assertIn("разные кропы", fires[0])

    def test_consistent_crop_silent(self):
        slot = _slot(pos={
            "weave": ["seated + full body shot, head to toe, face fully visible"],
            "camera": ["lead room, full body shot, head to feet"]})
        self.assertEqual(pp.check_weave_camera_crop(slot), [])

    def test_internal_crop_conflict_fires(self):
        # P28–P30: «frame cuts at the hips / at the forehead» + cowboy в
        # ОДНОЙ камере
        slot = _slot(pos={
            "weave": ["seated + upper body shot, waist up"],
            "camera": ["cropped composition, frame cuts at the hips / at "
                       "the forehead, cowboy shot, mid-thigh up"]})
        fires = pp.check_weave_camera_crop(slot)
        self.assertTrue(any("противоречивые crop-инструкции" in f
                            for f in fires), fires)
        self.assertTrue(any("разные кропы" in f for f in fires), fires)


# ================================================ PART 3 — гигиена гардов

class TestThematicGuardHygiene(unittest.TestCase):
    """per_slot_guards_max / универсальные гарды / дубликаты ядра."""

    def _contract(self, slots):
        return {"slots": slots}

    def test_boilerplate_universality_fires(self):
        # T5-50-класс: gore/child/second person in frame ×33 без основания
        slots = [_slot(sid=f"P{i:02d}",
                       guards=["gore", "child", "second person in frame"])
                 for i in range(1, 34)]
        fires = pp.check_thematic_guard_hygiene(self._contract(slots))
        joined = " | ".join(fires)
        self.assertIn("gore", joined)
        self.assertIn("child", joined)
        self.assertIn("second person in frame", joined)
        # дубликат ядра — отдельный класс (child → возрастной кластер,
        # second person → solo-минимум 1boy)
        self.assertTrue(any("дублирует" in f for f in fires), fires)

    def test_four_local_guards_pass(self):
        # 4 локальных гарда со слот-основанием — в пределах лимита
        slots = [_slot(sid="P01", guards=["crowd", "train in frame",
                                          "neon flood", "clean kitchen"])]
        fires = pp.check_thematic_guard_hygiene(self._contract(slots))
        self.assertEqual(fires, [])

    def test_overrun_fires(self):
        slots = [_slot(sid="P01", guards=["a", "b", "c", "d", "e"])]
        fires = pp.check_thematic_guard_hygiene(self._contract(slots))
        self.assertEqual(len(fires), 1)
        self.assertIn("> 4", fires[0])

    def test_canon_guards_exempt(self):
        # канонические neg_guards персонажа не считаются локальным мусором
        meine = cc.appearance_locks("meine")
        slots = [_slot(sid="P01", character_id="meine",
                       guards=list(meine["neg_guards"]))]
        fires = pp.check_thematic_guard_hygiene(self._contract(slots))
        # 7 канонических гардов — exempt; перебора нет, универсальности нет
        self.assertEqual(fires, [])

    def test_real_data_per_slot_max_is_4(self):
        # справочник честно держит лимит (данные не ампутированы)
        self.assertEqual(pp._neg_base().get("per_slot_guards_max"), 4)


# ================================================== PART 4 — контроли EXP

class TestExpControlledVariables(unittest.TestCase):
    """Заявленные контроли против фактических промптов (урок T5-50)."""

    def _con(self, poses, actions):
        slots, concepts = [], []
        for i, (pl, act) in enumerate(zip(poses, actions), start=25):
            sid = f"P{i}"
            slots.append({"id": sid, "pos": {
                "action": [act], "camera": ["upper body shot, waist up"],
                "scene": ["a fitting room with a mirror"]}})
            concepts.append({
                "id": sid, "class": "EXP",
                "recipe": {"pose_ref": pl},
                "exp_hypothesis": {
                    "hypothesis_id": f"H-{sid}",
                    "scenario_group": "A — wardrobe / material carrier",
                    "controlled_variables": [
                        "character identity", "core scene", "main action",
                        "camera D3×A02×F2",
                        "pose geometry (standing strap-catch)"]}})
        return {"slots": slots, "concepts": concepts}

    def test_pose_mismatch_fires(self):
        con = self._con(["PL23", "PL296", "PL526"],
                        ["strap slipping down"] * 3)
        fires = pp.check_exp_controlled_variables(con)
        self.assertTrue(any("pose_ref" in f and "PL23" in f for f in fires),
                       fires)

    def test_action_mismatch_fires(self):
        con = self._con(["PL23", "PL23", "PL23"],
                        ["one strap slipping down",
                         "hand halfway up to catch it",
                         "catching a slipping strap"])
        fires = pp.check_exp_controlled_variables(con)
        self.assertTrue(any("«action»" in f for f in fires), fires)

    def test_same_pose_and_action_silent(self):
        con = self._con(["PL23", "PL23", "PL23"],
                        ["one shoulder strap slipping down"] * 3)
        self.assertEqual(pp.check_exp_controlled_variables(con), [])

    def test_t549_cards_not_touched(self):
        # карточки T5-48/49 без controlled_variables — не проверяются
        con = {"slots": [{"id": "P25", "pos": {"action": ["x"],
                                                "camera": ["a"]}}],
               "concepts": [{"id": "P25", "class": "EXP",
                             "recipe": {"pose_ref": "PL1"},
                             "exp_hypothesis": {
                                 "hypothesis_id": "H-x",
                                 "scenario_group": "g"}}]}
        self.assertEqual(pp.check_exp_controlled_variables(con), [])

    def test_real_t5_50_contract_fires(self):
        # живой контракт T5-50: три группы, позы меняются — проверки видят
        con = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))
        fires = pp.check_exp_controlled_variables(con)
        self.assertEqual(len([f for f in fires if "«pose»" in f]), 3,
                         "все три триплета обязаны поймать смену позы")


# ============================================ PART 3 — канон Mab исправлен

class TestMabCanonSelfConsistency(unittest.TestCase):
    """Самоконфликт Mab-локов («no seams/no ball joints») снят."""

    def setUp(self):
        self.lk = cc.appearance_locks("mab")

    def test_no_self_contradiction(self):
        # signature-признаки не под запретом собственных neg_guards
        pos_blob = " ".join(self.lk["body_units"] +
                            self.lk["identity_units"]).lower()
        for g in self.lk["neg_guards"]:
            tokens = pp._guard_object_phrase(g)
            if not tokens:
                continue
            phrase = re_join = " ".join(tokens)
            import re as _re
            rx = _re.compile(r"\b" + r"\W+".join(map(_re.escape, tokens)))
            self.assertIsNone(
                rx.search(pos_blob),
                f"канон Mab всё ещё противоречив: гард «{g}» гасит "
                f"POS-фразу «{phrase}»")

    def test_removed_guards_gone(self):
        self.assertNotIn("no seams", self.lk["neg_guards"])
        self.assertNotIn("no ball joints", self.lk["neg_guards"])
        # остальной анти-человеческий кластер цел (не вычищен наугад)
        for g in ("human skin", "skin pores", "glossy living skin",
                  "subsurface glow", "warm breath visible"):
            self.assertIn(g, self.lk["neg_guards"])

    def test_projection_mirror_synced(self):
        proj = json.loads(
            (ROOT / "data" / "characters.projections.json")
            .read_text(encoding="utf-8"))["projections"]
        self.assertEqual(proj["mab"]["essential_locks"]["neg_guards"],
                         self.lk["neg_guards"])

    def test_ball_joints_still_canonical_pos(self):
        # канон-ПРИЗНАКИ не тронуты: шарниры и швы остаются signature
        self.assertIn("ball joints at elbows and knees", self.lk["body_units"])
        self.assertIn("faint bisque seams at elbows and knees",
                      self.lk["body_units"])


# ===================================== PART 2 — инжест вердиктов T5-50

class TestT5_50VerdictIngest(unittest.TestCase):
    """Вердикты автора в сторе и verdicts.md (директива PART 2)."""

    @classmethod
    def setUpClass(cls):
        cls.obs = {o["slot_id"]: o
                   for o in lab.load_render_observations("T5-50")}
        cls.md = (BDIR / "verdicts.md").read_text(encoding="utf-8")

    def test_33_observations_schema(self):
        self.assertEqual(len(self.obs), 33)
        for o in self.obs.values():
            self.assertEqual(o["schema"], "render-observation/1")
            self.assertEqual(o["law_epoch"], "LAW-2.2")
            self.assertEqual(o["proof_type"], "author_render_verdict")

    def test_confirmed_tiers(self):
        tiers = {s: o["actual_render_rating"] for s, o in self.obs.items()}
        self.assertEqual(
            sorted(s for s, t in tiers.items() if t == "R+"),
            ["P07", "P08", "P09", "P12", "P13", "P25", "P26", "P27"])
        self.assertEqual(
            sorted(s for s, t in tiers.items() if t == "R"),
            ["P16", "P17", "P24", "P28", "P29", "P30", "P31", "P32", "P33"])
        self.assertEqual(
            sorted(s for s, t in tiers.items() if t == "PG-13"),
            ["P04", "P06", "P10", "P14", "P18", "P19", "P20", "P21"])

    def test_preliminary_not_confirmed(self):
        # P05/P15/P22 — предварительные: НЕ числовой факт (тир None)
        for sid in ("P05", "P15", "P22"):
            self.assertIsNone(self.obs[sid]["actual_render_rating"], sid)
            self.assertIn("ПРЕДВАРИТЕЛЬН", self.obs[sid]["author_note"], sid)

    def test_no_invented_tiers(self):
        # P01/P02/P03/P11 — качественные вердикты без тира; P23 — нет
        # вердикта: тир не выдумывается
        for sid in ("P01", "P02", "P03", "P11", "P23"):
            self.assertIsNone(self.obs[sid]["actual_render_rating"], sid)

    def test_favorite_and_pending_flags(self):
        self.assertTrue(self.obs["P11"]["author_favorite"])
        self.assertTrue(self.obs["P23"].get("tier_review_pending") is None
                        or self.obs["P23"]["actual_render_rating"] is None)

    def test_existing_batches_preserved(self):
        # 2026-12-17: +33 T5-52 (директива INTEGRATE R+ EROTIC ORACLE) → 165
        # 2026-12-20: +33 T5-55 (директива T5-55 POST-RENDER FORENSIC AUDIT) → 198
        total = lab.load_render_observations()
        self.assertEqual(len(total), 198)
        for b in ("T5-47", "T5-48", "T5-49", "T5-50", "T5-52", "T5-55"):
            self.assertEqual(
                len([o for o in total if o["batch_id"] == b]), 33, b)

    def test_verdicts_md_documents_lifecycle(self):
        # PART 9: рассинхрон статусов описан, receipt не переписан
        self.assertIn("DELIVERED", self.md)
        self.assertIn("НЕ переписывается", self.md)
        self.assertIn("предварительные", self.md.lower()
                      if "предварительные" not in self.md else self.md)
        # квитанция истории не тронута
        receipt = json.loads((BDIR / "receipt.json").read_text(encoding="utf-8"))
        self.assertEqual(receipt["fail"], 1)
        self.assertEqual(receipt["warn"], 62)
        self.assertIn("НЕ delivered", receipt["authoring_status"])


# ====================================== PART 5 — механики R+ (tape эпохи)

class TestRplusMechanicsTape(unittest.TestCase):
    """Tape-носитель LAW-2.2 — явная механика прикрытия (не «covered»)."""

    def test_tape_over_nipples_recognized(self):
        pos = {"wardrobe": ["black tape over her nipples in a single strip"],
               "weave": [], "style": ["dark eyes on the mirror"]}
        slot = {"claim": "R+", "pos": pos}
        blob = " ".join(pos["wardrobe"])
        self.assertIsNotNone(pp.RPLUS_MECHANICS_RE.search(blob))

    def test_tape_on_chest_recognized(self):
        self.assertIsNotNone(pp.RPLUS_MECHANICS_RE.search(
            "tape on her bare chest under the open chest panel"))

    def test_covered_nipples_still_not_mechanics(self):
        # LAW §4 не меняется: «covered nipples» — НЕ доказательство
        self.assertIsNone(pp.RPLUS_MECHANICS_RE.search(
            "her covered nipples hidden from view"))

    def test_prose_gate_tape_slot_no_mechanics_warn(self):
        # P11-класс слота не должен WARN-иться «без механики прикрытия»
        slot = {"claim": "R+", "pos": {
            "identity": ["violet buzz-cut hair"],
            "body": ["lean model build, human"],
            "wardrobe": ["violet tape over her nipples in a geometric line"],
            "action": ["checking the tape lines in the hand mirror"],
            "scene": ["a night-market body-tape stall"],
            "camera": ["upper body shot, waist up"],
            "style": ["dark eyes on the mirror"],
            "weave": ["standing + upper body shot, waist up"]}}
        fires = pp.prose_gate(slot)
        self.assertFalse(any("механики прикрытия" in f for f in fires), fires)


# ============================== СТАДИЯ 2 ночи 2026-12-15 — F1 (аудит §3)

class TestRplusMechanicsPastiesF1(unittest.TestCase):
    """F1: завершение фикса постмортема — «pasties» и реверс «over the tape».

    Живой кейс: T5-50 P09 steam-shift (заявка R+, факт R+ по вердикту
    автора) — wardrobe «black pasties on her nipples above the waterline,
    pasties on bare chest», action «steam curling over the tape»; blob
    prose_gate = wardrobe+weave — регекс постмортема не матчил, класс 3
    WARN-ил подтверждённый R+ слот (signals-семья пол 93 носитель знает).
    """

    def test_pasties_recognized(self):
        # живая формулировка P09 T5-50 (wardrobe)
        self.assertIsNotNone(pp.RPLUS_MECHANICS_RE.search(
            "black pasties on her nipples above the waterline, "
            "pasties on bare chest"))

    def test_reversed_tape_order_recognized(self):
        # реверсивный порядок: tape ПОСЛЕ предлога («over the tape»)
        self.assertIsNotNone(pp.RPLUS_MECHANICS_RE.search(
            "a thin gauze draped over the tape"))
        self.assertIsNotNone(pp.RPLUS_MECHANICS_RE.search(
            "steam curling across the tape"))

    def test_covered_nipples_still_not_mechanics_f1(self):
        # LAW §4 не меняется расширением: «covered nipples» — НЕ механика
        self.assertIsNone(pp.RPLUS_MECHANICS_RE.search(
            "her covered nipples hidden from view"))

    def test_prose_gate_live_t5_50_P09_no_mechanics_warn(self):
        # живой контракт T5-50: P09 больше не даёт класс-3 «без механики»
        con = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))
        p09 = next(s for s in con["slots"] if s["id"] == "P09")
        self.assertEqual(p09["claim"], "R+")
        fires = pp.prose_gate(p09)
        self.assertFalse(
            any("механики прикрытия" in f for f in fires), fires)

    def test_prose_gate_pasties_slot_no_mechanics_warn(self):
        # синтетический P09-класс: пейсти в wardrobe снимает WARN
        slot = {"claim": "R+", "pos": {
            "identity": ["wet black hair slicked back"],
            "body": ["soft bathhouse build, human"],
            "wardrobe": ["black pasties on her nipples above the waterline"],
            "action": ["both arms draped over the rim, chin on her wrists"],
            "scene": ["a Night City bathhouse"],
            "camera": ["upper body shot, waist up"],
            "style": ["warm brown eyes, lashes damp"],
            "weave": ["in the bath, chin stacked on crossed wrists"]}}
        fires = pp.prose_gate(slot)
        self.assertFalse(
            any("механики прикрытия" in f for f in fires), fires)


if __name__ == "__main__":
    unittest.main()

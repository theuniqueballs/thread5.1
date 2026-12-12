# -*- coding: utf-8 -*-
"""tests/test_t547_composition_lessons.py — композиционные WARN-чеки T5-47
(стадия 2 ночной смены 2026-12-12, job 571863; F6а–г карты §10 аудита
2026-12-12-rating-render-audit.md; чек-лист PART 4 директивы ADDENDUM №5:
POSE → ACTION → CARRIER → CAMERA → FRAME → VISUAL FOCAL POINT).

Классы диагностики, невидимые прежними чеками (доказано прогоном в
аудите F6: P03/P08/P20 все чисто):
  (а) chest-зона × CLOSE_FACE — P03 (strap-tug × portrait), P20
      (bodysuit-носитель × head-and-shoulders), P27 (corset × close-up);
  (б) lean-into-lens × eye-level фронтальный портрет — P03
      (неестественно задранная шея, кандидат-диагноз автора);
  (в) ≥2 малых предмета в шейно-плечевой зоне при действии в верхней
      зоне — артефакт P08 (неожиданный предмет у шеи; данные —
      negative-base.json neck_shoulder_prop_guards, канон условных гардов);
  (г) PL-id позы против фактического действия — P03 (PL426 «both palms
      flat on the wood» выброшено, действие заменено strap-tug — гибрид
      «lean без опоры»; уникальность PL-id не гарантирует пригодность).

Уровень — WARN для композитора БУДУЩИХ партий (validate_future_slots /
validate_future_contract); T5-47 не ретрофитится и не пересобирается —
тесты ниже читают POS контракта read-only как документированный прогон.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import prompt as pp
from core import policy as pol

BDIR = ROOT / "batches" / "T5-47"


def _t547_slots() -> dict:
    contract = json.loads((BDIR / "contract.json").read_text("utf-8"))
    return {s["id"]: s for s in contract["slots"]}


def _slot(**pos) -> dict:
    return {"id": "PXX", "pos": pos}


class TestTorsoCloseFace(unittest.TestCase):
    """F6а: CLOSE_FACE-фрейминг не держит chest-зону действия/носителя."""

    def test_p03_action_strap_portrait_fires(self):
        s = _t547_slots()["P03"]
        problems = pp.check_camera_action_conflict(s)
        self.assertTrue(any("chest-зону" in p for p in problems),
                         "класс P03 (strap-tug × portrait) не увиден")

    def test_p20_wardrobe_carrier_out_of_frame_fires(self):
        s = _t547_slots()["P20"]
        problems = pp.check_camera_action_conflict(s)
        self.assertTrue(any("chest-носитель" in p for p in problems),
                         "класс P20 (bodysuit × head-and-shoulders) не увиден")

    def test_full_body_torso_ok(self):
        """Полный кадр держит грудную зону — конфликта нет."""
        s = _slot(wardrobe=["a corset of black satin"],
                  action=["hands on lacing"],
                  camera=["full body shot, head to feet"])
        self.assertEqual(pp.check_camera_action_conflict(s), [])

    def test_leg_lesson_unchanged(self):
        """Урок P03 T5-42 (leg-зона) работает как прежде."""
        s = _slot(action=["drawing the stocking up the raised calf"],
                  camera=["portrait, head and shoulders, face filling the frame"])
        problems = pp.check_camera_action_conflict(s)
        self.assertTrue(any("leg-действие" in p for p in problems))

    def test_scene_not_scanned_for_torso(self):
        """«chest» в scene читается и как сундук — scene для torso не
        сканируется (ложный позитив «prize chest»)."""
        s = _slot(action=["a hand resting on the counter"],
                  camera=["portrait, head and shoulders"],
                  scene=["the prize chest behind the counter"])
        problems = pp.check_camera_action_conflict(s)
        self.assertFalse(any("chest" in p for p in problems))


class TestLeanNeck(unittest.TestCase):
    """F6б: lean-into-lens × eye-level фронтальный портрет."""

    def test_p03_fires(self):
        s = _t547_slots()["P03"]
        problems = pp.check_lean_neck_conflict(s)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("вывернутой шеи", problems[0])

    def test_full_body_lean_legal(self):
        """Наклон к объективу в полном кадре физически легален."""
        s = _slot(weave=["leaning across the table into the lens zone"],
                  camera=["full body shot, head to feet, viewed from the "
                          "front at eye level"])
        self.assertEqual(pp.check_lean_neck_conflict(s), [])

    def test_portrait_without_eye_level_legal(self):
        s = _slot(weave=["leaning across the table into the lens zone"],
                  camera=["portrait, head and shoulders, viewed from above"])
        self.assertEqual(pp.check_lean_neck_conflict(s), [])


class TestNeckShoulderProps(unittest.TestCase):
    """F6в: ≥2 малых предмета у шеи/плеч × действие в верхней зоне."""

    def test_data_section_exists(self):
        guards = json.loads(
            (ROOT / "data" / "negative-base.json").read_text("utf-8")
        )["neck_shoulder_prop_guards"]
        self.assertTrue(guards.get("pos_patterns"))
        self.assertTrue(guards.get("neg_guards"))
        self.assertTrue(guards.get("upper_zone_action"))

    def test_p08_artifact_class_fires(self):
        s = _t547_slots()["P08"]
        problems = pp.check_neck_shoulder_props(s)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("P08", problems[0])

    def test_single_deliberate_item_legal(self):
        """Один намеренный предмет у шеи легален (класс P20: «steel ring
        at her throat», composition OK)."""
        s = _slot(wardrobe=["a steel ring at her throat, act's only ornament"],
                  action=["the blade's tip touching her lower lip"])
        self.assertEqual(pp.check_neck_shoulder_props(s), [])

    def test_two_items_without_upper_action_legal(self):
        s = _slot(wardrobe=["ear-protectors hung at the neck strap",
                            "collar pinned with a tin duck"],
                  action=["her hands sorting the shells on the bench"])
        self.assertEqual(pp.check_neck_shoulder_props(s), [])

    def test_missing_data_loud(self):
        """Урок F1 (аудит 2026-12-08): ампутированные данные — громкий
        WARN, не молчаливое отключение."""
        import unittest.mock as mock
        with mock.patch.object(pp, "_neg_base",
                               return_value={"neck_shoulder_prop_guards": {}}):
            problems = pp.check_neck_shoulder_props(_slot(action=["x"]))
            self.assertEqual(len(problems), 1)
            self.assertIn("отсутствуют", problems[0])


class TestPoseActionDrift(unittest.TestCase):
    """F6г: PL-id против фактического действия; уникальность PL-id не
    гарантирует пригодность позы."""

    def test_p03_hybrid_fires(self):
        contract = json.loads((BDIR / "contract.json").read_text("utf-8"))
        problems = pp.check_pose_action_drift(contract)
        p03 = [p for p in problems if p.startswith("P03:")]
        self.assertEqual(len(p03), 1, p03)
        self.assertIn("PL426", p03[0])
        self.assertIn("опора", p03[0])

    def test_support_kept_clean(self):
        contract = {"concepts": [{"id": "PX",
                                  "recipe": {"pose_ref": "PL426"}}],
                    "slots": [{"id": "PX",
                               "pos": {"action": ["both palms flat on the wood"],
                                       "weave": ["leaning across the corner"]}}]}
        self.assertEqual(pp.check_pose_action_drift(contract), [])

    def test_pose_without_support_segments_clean(self):
        """Поза без опорных сегментов SD — сверять нечего, WARN-а нет."""
        import unittest.mock as mock
        from core import visual as vv
        fake = {"id": "PL000", "name": "Free Float",
                "sd": "standing tall, arms relaxed at her sides",
                "corridor": "A"}
        contract = {"concepts": [{"id": "PY",
                                  "recipe": {"pose_ref": "PL000"}}],
                    "slots": [{"id": "PY", "pos": {"action": []}}]}
        with mock.patch.object(vv, "pose", return_value=fake):
            self.assertEqual(pp.check_pose_action_drift(contract), [])

    def test_pose_missing_from_catalog_loud(self):
        """Карта удалена после сборки — громкий WARN сверки pose_ref."""
        import unittest.mock as mock
        from core import visual as vv
        contract = {"concepts": [{"id": "PZ",
                                  "recipe": {"pose_ref": "PL999"}}],
                    "slots": [{"id": "PZ", "pos": {}}]}
        with mock.patch.object(vv, "pose", return_value=None):
            problems = pp.check_pose_action_drift(contract)
            self.assertEqual(len(problems), 1)
            self.assertIn("PL999", problems[0])

    def test_no_pose_ref_clean(self):
        contract = {"concepts": [{"id": "PZ", "recipe": {"pose_ref": None}}],
                    "slots": [{"id": "PZ", "pos": {}}]}
        self.assertEqual(pp.check_pose_action_drift(contract), [])


class TestWiring(unittest.TestCase):
    """Новые чеки подключены к гейту будущих партий; T5-47 не ретрофитится."""

    def test_validate_future_slots_sees_new_lessons(self):
        slot = _t547_slots()["P03"]
        problems = pol.validate_future_slots([slot])
        self.assertTrue(any("chest-зону" in p for p in problems))
        self.assertTrue(any("вывернутой шеи" in p for p in problems))

    def test_validate_future_contract_includes_drift(self):
        contract = json.loads((BDIR / "contract.json").read_text("utf-8"))
        problems = pol.validate_future_contract(contract)
        self.assertTrue(any(p.startswith("P03:") and "PL426" in p
                            for p in problems),
                        "check_pose_action_drift не в гейте будущих партий")

    def test_t547_not_retrofitted(self):
        """T5-47 — историческая партия: гейт читает её read-only, артефакты
        партии не переписываются (пересборка запрещена гардом
        T5_REBUILD_CONFIRMED) — здесь фиксируем только факт read-only
        прогона и что P03/P08-классы документированы."""
        # повторный прогон не меняет файлы (чистые функции)
        before = (BDIR / "contract.json").read_bytes()
        contract = json.loads((BDIR / "contract.json").read_text("utf-8"))
        pol.validate_future_contract(contract)
        self.assertEqual((BDIR / "contract.json").read_bytes(), before)


if __name__ == "__main__":
    unittest.main()

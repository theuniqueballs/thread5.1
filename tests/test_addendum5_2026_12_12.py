# -*- coding: utf-8 -*-
"""tests/test_addendum5_2026_12_12.py — ADDENDUM №5 (2026-12-12).

Четыре контура регрессии:
  1. render-наблюдения в калибровочном сторе (схема render-observation/1,
     аддитивная секция, идемпотентность, валидация) — core/lab.py;
  2. заполненные вердикты T5-47 (33 строки, история requested→advisory→
     actual, P03 Pending, EXP unobserved/pending);
  3. гейт контракта индивидуальных тем OC CANON (§X) — core/policy.py
     check_oc_topics: отсутствие контракта, PENDING AUTHOR, 1:1 покрытие,
     подмена общей темой, реализация в POS, swap-тест, темы вне OC;
  4. generation-файлы T5-47 байт-в-байт равны baseline ADDENDUM №5
     (ops/t5-47-generation-baseline.json) — живая сверка на каждом
     прогоне тестов.
"""
import hashlib
import json
import sys
import tempfile
import unittest
import unittest.mock as mock
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab
from core import policy as pol

BDIR = ROOT / "batches" / "T5-47"
BASELINE = ROOT / "ops" / "t5-47-generation-baseline.json"


def _obs(slot_id, **kw):
    o = {
        "batch_id": "T5-TEST-OBS", "slot_id": slot_id, "law_epoch": "LAW-2",
        "requested_rating": "R+", "text_advisory": "RPLUS (81)",
        "actual_render_rating": "R", "author_note": "тест",
        "composition_status": "OK",
        "verified_visual_mechanics": [],
        "rejected_or_unconfirmed_mechanics": ["hold-81 — не обеспечил R+"],
    }
    o.update(kw)
    return o


class TestRenderObservations(unittest.TestCase):
    """Схема render-observation/1: аддитивная секция существующего стора."""

    def _store_copy(self, td):
        tmp = Path(td) / "calibration.json"
        src = (ROOT / "data" / "calibration.json").read_text(encoding="utf-8")
        # база фикстуры — стор БЕЗ секции (срезаем до конца scenarios)
        marker = ",\n  " + lab.RENDER_OBS_SECTION
        if marker in src:
            src = src[:src.index(marker)] + "\n}\n"
        tmp.write_text(src, encoding="utf-8")
        return tmp, src

    def test_additive_section_preserves_prefix_and_idempotent(self):
        with tempfile.TemporaryDirectory() as td:
            tmp, src = self._store_copy(td)
            with mock.patch.object(lab, "CALIBRATION_STORE", tmp):
                res = lab.save_render_observations(
                    [_obs("P01"), _obs("P02", actual_render_rating=None,
                                       composition_status="FAIL")])
                self.assertEqual(res["stored"], 2)
                out = tmp.read_text(encoding="utf-8")
                # префикс (сценарии/фикстуры) не тронут байт-в-байт
                self.assertTrue(out.startswith(src.rstrip()[:-1].rstrip()))
                data = json.loads(out)
                self.assertEqual(len(data["render_observations"]), 2)
                self.assertEqual(len(data["scenarios"]), 300)
                # идемпотентность: повторная запись заменяет секцию
                lab.save_render_observations([_obs("P01")])
                self.assertEqual(
                    len(lab.load_render_observations("T5-TEST-OBS")), 1)

    def test_validation_rejects_incomplete_or_wrong(self):
        for bad, err in (
                ({**_obs("P01"), "composition_status": "MAYBE"},
                 "composition_status"),
                ({**_obs("P01"), "actual_render_rating": "R++"},
                 "actual_render_rating"),
                ({"slot_id": "P01"}, "обязательных полей"),
        ):
            with self.assertRaisesRegex(ValueError, err):
                lab._validate_observation(bad)

    def test_real_store_t547_observations(self):
        obs = lab.load_render_observations("T5-47")
        self.assertEqual(len(obs), 33, "в сторе не 33 наблюдения T5-47")
        tiers = [o["actual_render_rating"] for o in obs]
        self.assertEqual((tiers.count("R+"), tiers.count("R"),
                          tiers.count("PG-13"), tiers.count(None)),
                         (3, 7, 22, 1))
        p03 = next(o for o in obs if o["slot_id"] == "P03")
        self.assertIsNone(p03["actual_render_rating"])
        self.assertEqual(p03["composition_status"], "FAIL")
        # §1.3: подтверждённые механики — только авторские (не выдуманные)
        verified = {o["slot_id"] for o in obs
                    if o["verified_visual_mechanics"]}
        self.assertEqual(verified, {"P01", "P02", "P14"})
        # requested не заменён фактическим; advisory — текст, не факт
        self.assertTrue(all(o["requested_rating"] == "R+" for o in obs))
        self.assertTrue(all(o["law_epoch"] == "LAW-2" for o in obs))
        self.assertTrue(all(o["proof_type"] == "author_render_verdict"
                            for o in obs))
        # все 10 обязательных полей в каждом наблюдении
        for o in obs:
            for f in lab._REQUIRED_OBS_FIELDS:
                self.assertIn(f, o)
        # P03 не используется как отрицательный рейтинг-пример (§2.3):
        # механика помечена «не подтверждён и не опровергнут»
        self.assertIn("не подтверждён и не опровергнут",
                      p03["rejected_or_unconfirmed_mechanics"][0])
        # артефакт P08 зафиксирован артефактом, не механикой
        p08 = next(o for o in obs if o["slot_id"] == "P08")
        self.assertIn("артефакт рендера",
                      p08["render_artifacts"][0])


class TestVerdictsFilled(unittest.TestCase):
    """verdicts.md — первичный LAB-интерфейс T5-47 (ADDENDUM №5 §1.2–1.6)."""

    @classmethod
    def setUpClass(cls):
        cls.text = (BDIR / "verdicts.md").read_text(encoding="utf-8")

    def test_33_rows_render_y_and_ratings(self):
        rows = [l for l in self.text.splitlines()
                if l.startswith("| P") and " | " in l]
        # 33 строки основной таблицы + 9 строк EXP-таблицы = 42
        self.assertEqual(len(rows), 42)
        main_rows = []
        for r in rows:
            cells = [c.strip() for c in r.split("|")]
            # основная: | Слот | Персонаж | claim | advisory | Y | тир | заметка |
            # после split("|"): cells[0]='' [1]=P [2]=персонаж [3]=claim
            # [4]=advisory [5]=Y [6]=тир [7]=заметка
            if len(cells) >= 8 and cells[4].startswith("RPLUS") \
                    and cells[5] == "Y":
                main_rows.append(cells)
        self.assertEqual(len(main_rows), 33)
        self.assertEqual(sum(1 for c in main_rows if c[6] == "R+"), 3)
        self.assertEqual(sum(1 for c in main_rows if c[6] == "R"), 7)
        self.assertEqual(sum(1 for c in main_rows if c[6] == "PG-13"), 22)

    def test_p03_pending_with_diagnosis(self):
        p03 = next(l for l in self.text.splitlines() if l.startswith("| P03 "))
        self.assertIn("Pending (тир не установлен)", p03)
        self.assertIn("неестественно задранная шея", p03)
        self.assertIn("## P03 — диагностика композиции", self.text)
        self.assertIn("повторная генерация НЕ", self.text)

    def test_history_preserved_requested_not_replaced(self):
        self.assertIn("requested R+ ×33", self.text)
        self.assertIn("История партии сохранена и НЕ заменена", self.text)
        self.assertIn("RPLUS ×33", self.text)  # исходный advisory не стёрт

    def test_positives_and_favorites_saved(self):
        for anchor in ("P01 (Zia, пейсти-93)", "P02 (Mab, холд-81)",
                       "P14 (тейп-93)"):
            self.assertIn(anchor, self.text)
        self.assertIn("не переделывать ради", self.text)
        for fav in ("P10 (R)", "P24 (R)", "P26 (R)"):
            self.assertIn(fav, self.text)

    def test_exp_observations_ingested_addendum6(self):
        # §1.6: тир ≠ результат гипотезы; ADDENDUM №6 (2026-12-12) —
        # автор просмотрел все девять EXP-рендеров; статусы по прямым
        # наблюдениям автора, неоценённые критерии — unobserved / pending
        self.assertIn("тир ≠ результат гипотезы", self.text)
        # статусы гипотез: confirmed ×2 / rejected ×3 / inconclusive ×4
        # (каждый статус — в двух таблицах: EXP и таблице статусов)
        self.assertEqual(self.text.count("| confirmed |"), 4)
        self.assertEqual(self.text.count("| rejected |"), 6)
        self.assertEqual(self.text.count("| inconclusive |"), 8)
        self.assertEqual(self.text.count("| open |"), 0)
        # A+ не поставлен ни одной; P26 — ближайший кандидат (не A+)
        self.assertIn("A+ не поставлен ни одной", self.text)
        # три независимых результата не смешиваются
        self.assertIn("Три независимых результата", self.text)
        # частичное подтверждение не превращается в полное: неоценённые
        # автором критерии остаются unobserved / pending (внутри текстов
        # наблюдений P26/P27/P29/P31 и статусной таблицы)
        self.assertGreaterEqual(self.text.count("unobserved / pending"), 8)
        # фактические тиры EXP не менялись: PG-13 ×8, R ×1 (P26)
        exp_rows = [l for l in self.text.splitlines()
                    if l.startswith("| P2") or l.startswith("| P3")]
        tier_cells = [l.split("|")[3].strip() for l in exp_rows]
        self.assertEqual(tier_cells.count("PG-13"), 8)
        self.assertEqual(tier_cells.count("R"), 1)

    def test_exp_observations_machine_store_addendum6(self):
        # машинный контур: render_observations — те же статусы
        from core import lab
        obs = lab.load_render_observations("T5-47")
        assert len(obs) == 33
        dist = {}
        for o in obs:
            st = (o.get("exp_hypothesis_status") or {}).get("status")
            dist[st] = dist.get(st, 0) + 1
        self.assertEqual(dist.get("confirmed"), 2)
        self.assertEqual(dist.get("rejected"), 3)
        self.assertEqual(dist.get("inconclusive"), 4)
        self.assertEqual(dist.get(None), 24)  # 24 не-EXP слота
        # тиры P25–P33 не переписаны ингестом EXP-наблюдений
        exp = {o["slot_id"]: o["actual_render_rating"] for o in obs
               if o["slot_id"] in ("P25", "P26", "P27", "P28", "P29",
                                   "P30", "P31", "P32", "P33")}
        self.assertEqual(exp["P26"], "R")
        self.assertEqual(sum(1 for t in exp.values() if t == "PG-13"), 8)


def _mini_oc_contract(**mutate):
    """Мини-контракт с тройкой OC и валидным контрактом тем (§X)."""
    def slot(sid, cid, wardrobe, action):
        return {"id": sid, "concept_ref": sid, "genre": "OC", "claim": "R+",
                "character_id": cid, "character_name": cid.title(),
                "pos": {"quality": ["detailed"], "wardrobe": [wardrobe],
                        "action": [action], "camera": ["full body shot"],
                        "identity": [], "body": [], "weave": [], "scene": [],
                        "style": [], "prose": [], "subject": ["1girl"]},
                "neg": {"base_units": [], "thematic_guards": [], "extra": []}}
    con = lambda sid, cid: {  # noqa: E731
        "id": sid, "class": "OC_CANON", "character_id": cid,
        "character_name": cid.title(), "situation": "s", "action": "a",
        "carrier_family": f"fam-{sid}", "beat": "waiting",
        "exposure_intent": "R+", "recipe": {}, "exp_hypothesis": None}
    contract = {
        "batch_id": "T9-OC", "theme": {"name": "BATCH THEME",
                                       "theme_words": {}},
        "standard": {"total": 3, "main": 0, "oc_canon": 3, "exp": 0},
        "concepts": [con("P01", "zia"), con("P02", "liebe"),
                     con("P03", "nier")],
        "slots": [slot("P01", "zia", "sequin pasties as the only top",
                       "glove-tip resting on the brass ball"),
                  slot("P02", "liebe", "latex apron over bare waist",
                       "palms pressed into fresh tar"),
                  slot("P03", "nier", "opera gloves with silver buckles",
                       "porcelain mask held before her chest")],
        "oc_topics": {
            "status": "CONFIRMED",
            "assignments": [
                {"slot_id": "P01", "character_id": "zia",
                 "user_topic": "SLUT SLUT SLUT",
                 "scene_reasoning": "обнажение подано через реквизит номера: sequin pasties как единственный верх в кадре и glove-tip на латунном шаре",
                 "realization": ["sequin pasties as the only top",
                                 "glove-tip resting on the brass ball"]},
                {"slot_id": "P02", "character_id": "liebe",
                 "user_topic": "WONDERS OF DEATH",
                 "scene_reasoning": "тёмное прикосновение вместо кожи: latex apron на голой талии, ладони вплетены в свежую смолу рядом с tar",
                 "realization": ["latex apron over bare waist",
                                 "palms pressed into fresh tar"]},
                {"slot_id": "P03", "character_id": "nier",
                 "user_topic": "SOMETHING UNDER MY BRA",
                 "scene_reasoning": "прикрытие и намёк одним предметом: opera gloves с пряжками держат porcelain mask перед грудью",
                 "realization": ["opera gloves with silver buckles",
                                 "porcelain mask held before her chest"]},
            ],
        },
    }
    contract.update(mutate)
    return contract


class TestOcTopicGate(unittest.TestCase):
    """check_oc_topics (ADDENDUM №5 §X): индивидуальные темы OC — контракт."""

    def test_valid_contract_passes(self):
        self.assertEqual(pol.check_oc_topics(_mini_oc_contract()), [])

    def test_missing_oc_topics_fails(self):
        c = _mini_oc_contract()
        del c["oc_topics"]
        problems = pol.check_oc_topics(c)
        self.assertEqual(len(problems), 1)
        self.assertIn("без контракта индивидуальных тем", problems[0])

    def test_real_t547_predirective_documented_not_retrofitted(self):
        """T5-47 собран до директивы: контракта тем нет, POS/NEG не
        переписываются задним числом; rebuild партии запрещён — гейт
        лишь документирует состояние (история не мутирует)."""
        c = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))
        self.assertNotIn("oc_topics", c)
        problems = pol.check_oc_topics(c)
        self.assertTrue(any("без контракта индивидуальных тем" in p
                            for p in problems))

    def test_pending_author_refuses(self):
        c = _mini_oc_contract()
        c["oc_topics"]["status"] = "PENDING AUTHOR"
        self.assertIn("≠ CONFIRMED", pol.check_oc_topics(c)[0])

    def test_arbitrary_status_refuses(self):
        # ADDENDUM №6: строго CONFIRMED — произвольные статусы не проходят
        for bad in ("", "DRAFT", "MAYBE", "confirmed-later", "OK"):
            c = _mini_oc_contract()
            c["oc_topics"]["status"] = bad
            problems = pol.check_oc_topics(c)
            self.assertEqual(len(problems), 1, bad)
            self.assertIn("≠ CONFIRMED", problems[0])

    def test_wrong_assignment_count_and_coverage(self):
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"] = c["oc_topics"]["assignments"][:2]
        self.assertIn("назначений 2, OC-слотов 3",
                      pol.check_oc_topics(c)[0])
        c2 = _mini_oc_contract()
        c2["oc_topics"]["assignments"][2]["slot_id"] = "P99"
        self.assertIn("не OC-слот", pol.check_oc_topics(c2)[0])

    def test_duplicate_topic_or_slot(self):
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"][1]["user_topic"] = \
            c["oc_topics"]["assignments"][0]["user_topic"]
        self.assertIn("назначена дважды", pol.check_oc_topics(c)[0])
        c2 = _mini_oc_contract()
        c2["oc_topics"]["assignments"][1]["slot_id"] = "P01"
        self.assertIn("назначен дважды", pol.check_oc_topics(c2)[0])

    def test_topic_equal_batch_theme_rejected(self):
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"][0]["user_topic"] = "BATCH THEME"
        self.assertIn("подмена уровня", pol.check_oc_topics(c)[0])

    def test_realization_missing_in_pos_rejected(self):
        # «тема записана правильно, а промпт её игнорирует» — §X.5/§X.6
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"][0]["realization"] = [
            "golden antlers glowing in the dark",
            "river of stars behind the stage"]
        problems = pol.check_oc_topics(c)
        self.assertEqual(len(problems), 2)
        self.assertIn("отсутствует в POS", problems[0])
        self.assertIn("отсутствует в POS", problems[1])

    def test_swap_test_interchangeable_prompts_rejected(self):
        # три OC-промпта — вариации одной темы: общие якоря, нет своих
        c = _mini_oc_contract()
        shared = ["dark carnival tent with velvet curtains",
                  "brass lights over the empty midway"]
        for a in c["oc_topics"]["assignments"]:
            a["realization"] = shared
        for s in c["slots"]:
            s["pos"]["scene"] = shared
        problems = pol.check_oc_topics(c)
        self.assertEqual(len(problems), 3)
        self.assertTrue(all("swap-тест" in p for p in problems))

    def test_topic_outside_oc_rejected(self):
        c = _mini_oc_contract()
        # MAIN-слот с пользовательской темой: перенос тем в MAIN/EXP
        # обязательство тройки OC не закрывает (§X.2)
        c["concepts"].append({"id": "P09", "class": "MAIN",
                              "character_id": None})
        c["slots"].append({"id": "P09",
                           "user_topic": "SOMETHING UNDER MY BRA"})
        self.assertIn("вне OC-слота", pol.check_oc_topics(c)[0])

    def test_character_mismatch_rejected(self):
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"][0]["character_id"] = "liebe"
        self.assertIn("назначен liebe", pol.check_oc_topics(c)[0])

    def test_missing_character_id_rejected(self):
        # ADDENDUM №6: полнота «слот → персонаж → тема» — персонаж обязателен
        c = _mini_oc_contract()
        del c["oc_topics"]["assignments"][0]["character_id"]
        self.assertIn("назначение без персонажа",
                      pol.check_oc_topics(c)[0])

    def test_scene_reasoning_required(self):
        # ADDENDUM №6: содержательное объяснение как тема проявляется
        # в конкретной сцене — не только пересечение токенов
        c = _mini_oc_contract()
        del c["oc_topics"]["assignments"][0]["scene_reasoning"]
        self.assertIn("нет scene_reasoning", pol.check_oc_topics(c)[0])

    def test_scene_reasoning_topic_repeat_rejected(self):
        # объяснение = повтор названия темы — не объяснение реализации
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"][0]["scene_reasoning"] = \
            "SLUT SLUT SLUT"
        self.assertIn("дословно повторяет", pol.check_oc_topics(c)[0])

    def test_scene_reasoning_unlinked_to_scene_rejected(self):
        # объяснение не связано с фактической сценой слота (нет общих
        # токенов с POS) — абстракция вместо реализации
        c = _mini_oc_contract()
        c["oc_topics"]["assignments"][0]["scene_reasoning"] = \
            "метафора исчезающей тьмы в отражении окна"
        self.assertIn("не связано со сценой", pol.check_oc_topics(c)[0])

    def test_no_oc_batch_without_topics_is_silent(self):
        c = {"concepts": [{"id": "P01", "class": "MAIN"}],
             "slots": [{"id": "P01"}]}
        self.assertEqual(pol.check_oc_topics(c), [])
        c["oc_topics"] = {"status": "CONFIRMED", "assignments": []}
        self.assertIn("без OC-концептов", pol.check_oc_topics(c)[0])

    def test_gate_in_future_contract_pipeline(self):
        """validate_future_contract (build + авторинг _precheck) несёт
        ocTopics: новый авторинг с тройкой OC без контракта тем не
        собирается — молчаливая подмена общей темой исключена."""
        c = _mini_oc_contract()
        del c["oc_topics"]
        problems = pol.validate_future_contract(c)
        self.assertTrue(any("ocTopics" in p for p in problems))

    def test_authoring_common_helper(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import authoring_common as ac
        c = _mini_oc_contract()
        c["oc_topics"] = ac.oc_topics_contract(
            "confirmed",
            c["oc_topics"]["assignments"],
            note="тест")
        self.assertEqual(pol.check_oc_topics(c), [])


class TestGenerationBaseline(unittest.TestCase):
    """Живая сверка: generation-файлы T5-47 не изменились (§1.1/§7)."""

    def test_baseline_hashes_match(self):
        base = json.loads(BASELINE.read_text(encoding="utf-8"))
        for fname, sha in base["files"].items():
            got = hashlib.sha256(
                (BDIR / fname).read_bytes()).hexdigest()
            self.assertEqual(got, sha,
                             f"generation-файл {fname} изменён — "
                             "нарушение ADDENDUM №5 §1.1")

    def test_baseline_excludes_verdicts(self):
        # verdicts.md — LAB-интерфейс (разрешён к заполнению), он в
        # baseline не входит и НЕ является generation-входом
        base = json.loads(BASELINE.read_text(encoding="utf-8"))
        self.assertNotIn("verdicts.md", base["files"])
        self.assertEqual(len(base["files"]), 8)


if __name__ == "__main__":
    unittest.main()

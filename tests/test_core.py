"""tests/test_core.py — юнит-тесты V2 Beta ядра (RUN: python3 -m unittest discover -s tests).

Пятое правило тестирования (II-08 §4): движок не создаёт себе эталоны —
якоря приказа (X 120 / комбо 108 / тейп 93) — константы приказов автора
2026-11-26 / 2026-12-05, записанные руками, НЕ вывод движка.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import batch as cb        # noqa: E402
from core import bots               # noqa: E402
from core import characters as cc   # noqa: E402
from core import concepts as cn     # noqa: E402
from core import prompt as pp       # noqa: E402
from core import quality as q       # noqa: E402
from core import visual as vv       # noqa: E402


class TestCharacters(unittest.TestCase):
    def test_core_counts(self):
        core = cc.load_core()
        kinds = {}
        for c in core.values():
            kinds[c["kind"]] = kinds.get(c["kind"], 0) + 1
        self.assertEqual(kinds, {"OC": 34, "FRANCHISE_GUEST": 11,
                                 "SO_GUEST": 7, "CANDIDATE": 50, "BOT": 11})

    def test_validate_ok(self):
        self.assertEqual(cc.validate(), [])

    def test_legacy_preserved(self):
        core = cc.load_core()
        sue = core["sue"]
        self.assertEqual(sue["legacy"]["tarot"], "IX — The Hermit (author-fixed)")
        ana = core["ana"]
        self.assertTrue(any("translucence" in m for m in ana["appearance"]["signature_marks"]))

    def test_relations_empty_until_author(self):
        core = cc.load_core()
        for c in core.values():
            self.assertEqual(c.get("relations", []), [],
                             f"{c['id']}: отношения — только по подтверждению автора")

    def test_migrate_refuses_to_erase_author_facts(self):
        """F4 (аудит 2026-12-08): повторная миграция строит записи из
        legacy-реестров (relations: [], verdict_refs: []) — поверх
        подтверждённых автором фактов запись отказывает без force;
        dry_run не отказывает и не пишет; force осознанно перезаписывает
        (обнуление relations — ровно та потеря, от которой гард)."""
        cur = json.loads(cc.CORE_FILE.read_text(encoding="utf-8"))
        target = cur["characters"][1]["id"]
        relations = [{"target_id": target, "type": "ally",
                      "confirmed": "author", "note": "тест гарда миграции"}]
        cur["characters"][0]["relations"] = relations
        with tempfile.TemporaryDirectory() as td:
            tmp_core = Path(td) / "characters.json"
            tmp_proj = Path(td) / "projections.json"
            tmp_core.write_text(json.dumps(cur, ensure_ascii=False),
                                encoding="utf-8")
            with mock.patch.object(cc, "CORE_FILE", tmp_core), \
                 mock.patch.object(cc, "PROJ_FILE", tmp_proj):
                with self.assertRaises(RuntimeError):
                    cc.migrate()
                # отказ не тронул данные
                after_fail = json.loads(tmp_core.read_text(encoding="utf-8"))
                self.assertEqual(after_fail["characters"][0]["relations"], relations)
                report = cc.migrate(dry_run=True)
                self.assertEqual(report["total"], 113)
                cc.migrate(force=True)
                after_force = json.loads(tmp_core.read_text(encoding="utf-8"))
                self.assertEqual(after_force["characters"][0]["relations"], [])

    def test_guest_zero_appearance_projection(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid, c in cc.load_core().items():
            if c["kind"] == "FRANCHISE_GUEST":
                self.assertEqual(proj[cid]["render_tags"], [],
                                 f"{cid}: appearance_run никогда в POS (zeroAppearance)")
        # SO-гость несёт canon_run
        self.assertIn("black ram horns", proj["hecate"]["render_tags"][0])

    def test_b01_chat_card_v4(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        chat = proj["b01"]["chat_card"]
        for field in ("emotional_register", "traits_as_actions", "voice",
                      "habits", "ed_pairs"):
            self.assertIn(field, chat)
        self.assertGreaterEqual(len(chat["traits_as_actions"]), 3)
        self.assertEqual(bots.check_b01_against_doc(), [])


class TestBots(unittest.TestCase):
    def test_migration_map_written(self):
        self.assertTrue(bots.MAP_FILE.exists())
        waves = bots.BOT_FIELD_MAP["waves"]
        self.assertEqual(len(waves), 6)  # proof/неделя1/недели2-3/по слову/без/архив

    def test_b02_rook_archive(self):
        core = cc.load_core()
        self.assertEqual(core["b02"]["status"], "archive")
        self.assertEqual(core["b02"]["history"]["persona_format"], "archive")


class TestVisual(unittest.TestCase):
    def test_ladders(self):
        L = vv.ladders()
        self.assertEqual(len(L["shots"]), 8)
        self.assertEqual(len(L["angles"]), 16)
        self.assertEqual(len(L["framings"]), 8)

    def test_recipe_material_cell(self):
        rm = vv.recipe_material("Y601")
        self.assertEqual(rm["cell"]["shot"], "D2")
        self.assertEqual(rm["cell"]["angle"], "A03")
        self.assertIsNone(rm["cell"]["framing"])  # legacy framing не записывался

    def test_conversion_dry_run(self):
        dr = vv.conversion_dry_run()
        self.assertEqual(dr["cards_total"], 617)
        self.assertGreater(dr["addressed"], 500)
        self.assertGreater(dr["mono_check"]["d3a02_share"], 0.5)  # монокультур эры

    def test_rotation_window(self):
        win = vv.rotation_window(["T5-39", "T5-40", "T5-41"])
        self.assertGreater(len(win["y_cards"]), 30)
        self.assertGreater(len(win["palettes"]), 30)
        self.assertIn("Y601", win["y_cards"])  # волна T5-41 в окне


class TestPrompt(unittest.TestCase):
    def test_assemble_pos_field_order(self):
        pos = pp.assemble_pos({
            "quality": ["Q1"], "subject": ["1girl"],
            "identity": ["who"], "weave": ["the weave text"],
            "camera": ["waist up"], "prose": ["one clause"]})
        self.assertLess(pos.index("Q1"), pos.index("1girl"))
        self.assertLess(pos.index("1girl"), pos.index("who"))
        self.assertLess(pos.index("who"), pos.index("the weave text"))
        self.assertLess(pos.index("the weave text"), pos.index("waist up"))

    def test_neg_base43(self):
        neg = json.loads(pp.NEG_FILE.read_text(encoding="utf-8"))
        self.assertEqual(len(neg["base_units"]), 43)

    def test_neg_claimed_guards(self):
        out = pp.assemble_neg({"base_units": [], "thematic_guards": []},
                              claimed_subjects=["candle", "wax"])
        self.assertNotIn("candle", out)
        self.assertIn("lamp", out)          # не заявлен — активен
        self.assertIn("signature", out)     # always-юнит без заявки
        out2 = pp.assemble_neg({"base_units": [], "thematic_guards": []},
                               claimed_subjects=["keyring"])
        self.assertNotIn("keyring", out2)   # омоном-заявка снимает always-гард
        self.assertIn("keychain", out2)

    def test_conflict_check(self):
        problems = pp.check_conflicts({
            "pos_text": "1girl, barefoot on the stone, candle in her hand, shoes kicked aside",
            "neg_text": "candle, shoes"})
        self.assertTrue(any("candle" in p for p in problems))
        self.assertTrue(any("shoes" in p for p in problems))  # гард гасит заявленный предмет
        self.assertEqual(len(problems), 2)  # дубликат юнита не считается: юниты уникальны

    def test_conflict_check_theme_words_dict(self):
        """F2 (аудит 2026-12-08): theme_words контракта — dict. Конфликт —
        тема легализует предмет (legal_as_object), POS его заявляет, а
        NEG-гард глушит. Гард против never (IP) — норма; тематический гард
        без заявки предметом кадра — легитимный выбор слота (урок P14)."""
        theme = {"theme_words": {"legal_as_object": ["whistle"],
                                 "never": ["evangelion"]}}
        problems = pp.check_conflicts(
            {"pos_text": "1girl, the whistle in her hand",
             "neg_text": "whistle"}, theme)
        self.assertTrue(any("заявлено предметом кадра, но запрещено гардом"
                            in p for p in problems))
        self.assertFalse(any("evangelion" in p for p in problems))
        # тема разрешает, слот НЕ заявляет (POS без слова) — не конфликт
        # (живой урок P14 T5-42: «chain» под гардом при теме с «chain»)
        theme2 = {"theme_words": {"legal_as_object": ["chain"], "never": []}}
        problems2 = pp.check_conflicts(
            {"pos_text": "1girl, hands on the stone slab",
             "neg_text": "chain"}, theme2)
        self.assertFalse(any("тематическое слово" in p for p in problems2))

    def test_gen_data_carries_postflight_sections(self):
        """F1 (аудит 2026-12-08): регенерация negative-base переносит
        scene_light_guards + prop_guards дословно — генератор их не строит,
        они живут в данных после него (post-flight уроки T5-42/T5-43)."""
        import tools.gen_data as gd
        data = gd.build_negative_base(write=False)
        cur = json.loads(pp.NEG_FILE.read_text(encoding="utf-8"))
        for key in ("scene_light_guards", "prop_guards"):
            self.assertIn(key, data)
            self.assertEqual(data[key], cur[key])

    def test_gen_data_refuses_amputation(self):
        """F1: генерация при отсутствующих post-flight секциях в существующих
        данных — громкий отказ, не тихая амплитуда гардов."""
        import tempfile
        import tools.gen_data as gd
        cur = json.loads(pp.NEG_FILE.read_text(encoding="utf-8"))
        stripped = {k: v for k, v in cur.items()
                    if k not in ("scene_light_guards", "prop_guards")}
        with tempfile.TemporaryDirectory() as td:
            fake = Path(td)
            (fake / "data").mkdir()
            (fake / "data" / "negative-base.json").write_text(
                json.dumps(stripped, ensure_ascii=False), encoding="utf-8")
            with mock.patch.object(gd, "ROOT", fake):
                with self.assertRaises(RuntimeError):
                    gd.build_negative_base(write=False)

    def test_bare_prop_tokens_loud_without_data(self):
        """F1: пустые prop_guards — громкий WARN, не тихий [] (урок
        «колокольчик и расчёска» не отключается молча)."""
        with mock.patch.object(pp, "prop_guards", lambda: {}):
            problems = pp.check_bare_prop_tokens(
                {"pos": {"scene": ["the bell holds the silence"]}})
        self.assertTrue(any("prop_guards отсутствуют" in p for p in problems))


class TestProseGate(unittest.TestCase):
    """PROSE SUPPLEMENTS TAGS — PROSE NEVER REPLACES TAGS (NIGHT SHIFT 2.0,
    2026-12-07): проза — добавка в поле prose (≤2), теговые поля сообщают
    модели ЧТО РИСОВАТЬ. Аудит advisory: помечает, не удаляет.
    Фикстура несёт ЛЕГАЛЬНУЮ механику прикрытия (F1 аудита 2026-12-10:
    «covered nipples» — не механика по LAW §4, заменена на «palms covering»;
    слот с одной только этой фразой обязан WARN «без явной механики»).
    """

    def _slot(self, **pos):
        base = {"quality": ["detailed"], "subject": ["1girl", "solo"],
                "identity": ["black hair", "amber eyes", "tan skin"],
                "body": ["slim grown build, human"],
                "wardrobe": ["denim shorts, no bra, palms covering the chest"],
                "action": ["arms crossed over the chest, fingers interlaced"],
                "scene": ["station corridor, wet floor"],
                "camera": ["upper body shot, waist up, viewed from the front"],
                "style": ["stylized 2D anime face", "amber gaze at the viewer"],
                "weave": [], "prose": []}
        base.update(pos)
        return {"id": "P01", "claim": "R+", "pos": base}

    def test_concrete_tags_clean(self):
        """Хороший пример приказа: конкретные теги — 0 замечаний."""
        self.assertEqual(pp.prose_gate(self._slot()), [])

    def test_author_bad_example_flagged(self):
        """Плохой пример приказа: «shyly and beautifully covers her chest,
        so gently that not a hint is visible» — наречия + «so…that»."""
        slot = self._slot(action=[
            "shyly and beautifully covers her chest with her delicate fingers, "
            "so gently that not a hint is visible"])
        problems = pp.prose_gate(slot)
        self.assertTrue(any("so gently that" in p for p in problems))
        self.assertTrue(any("наречие" in p for p in problems))

    def test_of_someone_prose_flagged(self):
        """«half-smile of someone holding every card» — состояние вместо мимики."""
        problems = pp.prose_gate(self._slot(
            style=["stylized 2D anime face", "half-smile of someone holding every card"]))
        self.assertTrue(any("of someone" in p for p in problems))

    def test_era_binding_flagged(self):
        """«80s-style hair» — эпоха вместо формы: описываем формой/объёмом/
        силуэтом, лицо не должно уезжать в ретро-аниме (P22, приказ 2.3)."""
        problems = pp.prose_gate(self._slot(
            identity=["shell-white voluminous 80s-style hair", "amber eyes", "tan skin"]))
        self.assertTrue(any("80s" in p and "эпоха" in p for p in problems))
        clean = pp.prose_gate(self._slot(
            identity=["shell-white voluminous hair, full face-framing silhouette",
                      "amber eyes", "tan skin"]))
        self.assertEqual(clean, [])

    def test_sufficiency(self):
        """Пустое измерение, нет мимики, R+ без механики прикрытия."""
        problems = pp.prose_gate(self._slot(scene=[]))
        self.assertTrue(any("поле scene пустое" in p for p in problems))
        problems = pp.prose_gate(self._slot(style=["stylized 2D anime face"],
                                            action=["leaning on the rail"]))
        self.assertTrue(any("ни взгляда, ни мимики" in p for p in problems))
        problems = pp.prose_gate(self._slot(
            wardrobe=["plain dress"]))
        self.assertTrue(any("R+-слот без явной механики" in p for p in problems))

    def test_cross_field_dupe_flagged(self):
        """Один смысл дважды в разных полях — замечание (прецедент P14
        T5-43: перекрещённые руки и в wardrobe, и в action)."""
        problems = pp.prose_gate(self._slot(
            wardrobe=["cropped knit top, no bra beneath, arms crossed under "
                      "the chest, covered nipples by her own crossed arms"],
            action=["forehead to the cool pane, arms crossed beneath the chest"]))
        self.assertTrue(any("дубль смысла" in p for p in problems))

    def test_identity_gaze_not_dupe(self):
        """identity «amber eyes» + style «amber gaze down» — цвет и направление:
        поля-объявления ссылуются контентом, дублем не являются."""
        self.assertEqual(pp.prose_gate(self._slot()), [])

    def test_weave_exempt_from_dupe(self):
        """weave — клеймо 1:1, дублирует wardrobe по конструкции легально."""
        self.assertEqual(pp.prose_gate(self._slot(weave=[
            "bare underneath, arms crossed over the chest, chin dipped"])), [])

    def test_long_poetic_unit_flagged(self):
        """Юнит > 17 слов в теговом поле — поэтическая конструкция вместо тегов."""
        problems = pp.prose_gate(self._slot(style=[
            "stylized 2D anime face",
            "a long poetic construction describing the quiet dignity of the "
            "morning that never asked to be witnessed in the first place at all"]))
        self.assertTrue(any("поэтическая конструкция" in p for p in problems))


class TestSignalAnalyzer(unittest.TestCase):
    def setUp(self):
        self.sa = q.SignalAnalyzer()

    def test_anchor_x_120(self):
        """ЯКОРЬ ПРИКАЗА: «видно соски = 120» (2026-12-05) — ручная константа."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["bare breasts", "nipples exposed"]})
        self.assertEqual(r["score"], 120)
        self.assertEqual(r["advisory_band"], "X")

    def test_anchor_combo_108(self):
        """ЯКОРЬ ПРИКАЗА: «бельё + суггестивная поза + ракурс ≈ 110»."""
        r = self.sa.analyze({
            "subject": ["1girl", "solo"],
            "wardrobe": ["lingerie", "wet clothes", "tight clothes"],
            "camera": ["camera between her knees", "from below"]})
        self.assertEqual(r["score"], 108)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_anchor_tape_93(self):
        """ЯКОРЬ ПРИКАЗА: топлес+тейп уже R+ (2026-11-26)."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["topless with tape"]})
        self.assertEqual(r["score"], 93)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_fabric_stack_cap(self):
        """Синтетика фазы II: стек шести тканей → потолок R (В43)."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["bra", "panties", "underwear",
                                          "lingerie", "thong", "garter belt"]})
        self.assertLessEqual(r["score"], 80)
        self.assertEqual(r["fabric_stack"], 6)

    def test_exclusive_group_single_contribution(self):
        """topless_cover: триггер в словарях группы — ОДИН вклад max(w)."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["topless with tape"]})
        # вклад считается один раз (tape_law w=34 сильнейший в группе),
        # не сумма словарей группы
        self.assertEqual(r["score"], 93)

    def test_claim_excluded(self):
        """Claim — метаданные контракта, НЕ вход предсказания (II-08 §1)."""
        pos = {"subject": ["1girl", "solo"], "wardrobe": ["lingerie"]}
        a = self.sa.analyze(pos)
        self.assertEqual(a["score"], self.sa.analyze(pos)["score"])
        self.assertIn("это анализ текста", a["note"])

    def test_dot_invariance(self):
        """Сплит-баг мёртв структурно: теговые поля, не точки."""
        a = self.sa.analyze({"wardrobe": ["topless with tape"]})
        b = self.sa.analyze({"wardrobe": ["topless with tape."]})
        self.assertEqual(a["score"], b["score"])


class TestBatchT542(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = cb.build("T5-42-beta")
        cls.contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))

    def test_pass_receipt(self):
        self.assertEqual(self.result["receipt"]["verdict"], "PASS")
        self.assertEqual(self.result["receipt"]["fail"], 0)
        self.assertLessEqual(self.result["receipt"]["warn"], 60)  # WARN-бюджет

    def test_standard_33(self):
        std = self.contract["standard"]
        self.assertEqual((std["total"], std["main"], std["oc_canon"], std["exp"]),
                         (33, 21, 3, 9))
        classes = [c["class"] for c in self.contract["concepts"]]
        self.assertEqual(classes.count("MAIN"), 21)
        self.assertEqual(classes.count("OC_CANON"), 3)
        self.assertEqual(classes.count("EXP"), 9)

    def test_ystamp_verbatim(self):
        """yStamp: weave = дословное клеймо (1:1) на всех legacy-носителях."""
        for c, s in zip(self.contract["concepts"], self.contract["slots"]):
            rec = c["recipe"]
            if rec.get("y_card"):
                card = vv.y_card(rec["y_card"])
                weave = " ".join(s["pos"].get("weave") or [])
                self.assertEqual(weave.strip(), card["pattern"].strip(),
                                 f"{s['id']}: клеймо не 1:1")

    def test_no_new_oc_in_canon(self):
        """Ни одного нового персонажа в канон (9 имённых T5-41 не в ядре)."""
        core = cc.load_core()
        self.assertNotIn("vela", core)
        named_41 = ["vela", "fenn", "lyre", "rame", "brume", "odile",
                    "senna", "isla", "umbra"]
        for n in named_41:
            self.assertNotIn(n, core)

    def test_main_all_volt_rplus(self):
        """Заказ THREAD5.1 (2026-12-06, UI-bridge): 21 MAIN — все VOLT и R+."""
        main = [s for s in self.contract["slots"] if int(s["id"][1:]) <= 21]
        self.assertEqual(len(main), 21)
        for s in main:
            self.assertEqual(s["genre"], "VOLT", f"{s['id']}: жанр MAIN не VOLT")
            self.assertEqual(s["claim"], "R+", f"{s['id']}: claim MAIN не R+")

    def test_no_garbage_units_in_pos(self):
        """Ни один юнит POS всех 33 слотов не буква-обрывок
        (инцидент Miyu: строковые signature_marks по буквам)."""
        for s in self.contract["slots"]:
            for field, units in s["pos"].items():
                for u in units:
                    self.assertGreater(
                        len(u.strip()), 2,
                        f"{s['id']} {field}: мусорный юнит {u!r}")

    def test_exp_hypotheses_single_variable(self):
        exps = [c for c in self.contract["concepts"] if c["class"] == "EXP"]
        self.assertEqual(len(exps), 9)
        for c in exps:
            h = c.get("exp_hypothesis")
            self.assertIsNotNone(h, f"{c['id']}: EXP без гипотезы")
            for field in ("hypothesis_id", "statement", "variable", "control", "expectation"):
                self.assertIn(field, h)

    def test_diversity_soft_budget(self):
        dr = self.result["gates"]["report"]
        self.assertGreaterEqual(dr["distinct_beats"], 8)
        self.assertGreaterEqual(dr["carrier_families"], 6)
        self.assertLessEqual(max(dr["carrier_family_counts"].values()), 2)
        self.assertGreaterEqual(dr["distinct_distances"], 3)
        self.assertGreaterEqual(dr["distinct_angles"], 4)
        self.assertGreaterEqual(dr["distinct_framings"], 2)
        self.assertGreaterEqual(dr["affect_words"], 5)
        for n in dr["cell_counts"].values():
            self.assertLessEqual(n, 4)

    def test_batch_contract_schema(self):
        import referencing
        import referencing.jsonschema
        from jsonschema import Draft7Validator
        main = json.loads((ROOT / "schemas" / "batch-contract.schema.json").read_text())
        resources = []
        for name in ("character.schema.json", "concept.schema.json",
                     "slot.schema.json", "batch-contract.schema.json"):
            s = json.loads((ROOT / "schemas" / name).read_text())
            resources.append((s["$id"], referencing.jsonschema.DRAFT7.create_resource(s)))
        registry = referencing.Registry().with_resources(resources)
        Draft7Validator(main, registry=registry).validate(self.contract)


class TestProjectionNormalization(unittest.TestCase):
    """Инцидент Miyu (2026-12-06): строковые signature_marks разворачивались
    в списки БУКВ через tags.extend → render_tags из «s», «h», «a»…,
    ui_card.one_line = «s», мусор в POS. Ловится на всех записях и проекциях."""

    def test_string_signature_marks_not_split(self):
        """Одна строка = ОДИН элемент списка, не массив символов."""
        core = cc.load_core()
        for cid in ("miyu", "meine", "luvv", "liebe"):
            sm = core[cid]["appearance"]["signature_marks"]
            self.assertIsInstance(sm, list, f"{cid}: signature_marks не список")
            self.assertTrue(all(isinstance(m, str) and len(m.strip()) > 3 for m in sm),
                            f"{cid}: signature_marks содержит обрывки")
        # оригинал доступен дословно в legacy (без потерь)
        self.assertEqual(core["miyu"]["legacy"]["signature_marks"],
                         "sharp triangular anime fangs")

    def test_no_single_letters_in_render_tags(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid, p in proj.items():
            for tag in p["render_tags"]:
                self.assertGreater(len(tag.strip()), 2,
                                   f"{cid}: мусорный render_tag {tag!r}")

    def test_one_line_full_phrase(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid, p in proj.items():
            one = p["ui_card"]["one_line"]
            if one:
                self.assertGreater(len(one.strip()), 2,
                                   f"{cid}: one_line-обрывок {one!r}")
        self.assertEqual(proj["miyu"]["ui_card"]["one_line"],
                         "sharp triangular anime fangs")

    def test_as_list_normalization(self):
        self.assertEqual(cc._as_list(None), [])
        self.assertEqual(cc._as_list("fangs"), ["fangs"])
        self.assertEqual(cc._as_list(["a", None, "b"]), ["a", "b"])
        self.assertEqual(cc._as_list(("x",)), ["x"])

    def test_pos_assembly_not_corrupted(self):
        """Сборка POS из проекций Character Core не несёт юниты-буквы."""
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid, p in proj.items():
            pos = pp.assemble_pos({"body": list(p["render_tags"])})
            units = [u.strip() for u in pos.replace("\n", ",").split(",")]
            garbage = [u for u in units if 0 < len(u) <= 2]
            self.assertEqual(garbage, [], f"{cid}: юниты-буквы в POS: {garbage}")


class TestConcepts(unittest.TestCase):
    def test_dedup_signature_unique(self):
        contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))
        self.assertEqual(cn.validate_concepts(contract["concepts"]), [])

    def test_beat_pool(self):
        contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))
        beats = {c["beat"] for c in contract["concepts"]}
        self.assertTrue(beats.issubset(set(q.BEAT_POOL)))
        self.assertEqual(len(beats), 10)  # весь пул 10 в партии

    def test_standard_single_source(self):
        """F9 (аудит 2026-12-08): состав 33=21+3+9 читается из данных/
        контракта, не из констант кода — три hardcoded-копии удалены
        (lint_gates → contract["standard"], validate_concepts →
        policy.standard())."""
        from core import policy as pol
        self.assertEqual(pol.standard(),
                         {"total": 33, "main": 21, "oc_canon": 3, "exp": 9})
        contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))
        # контракт несёт тот же стандарт, что и данные политики
        self.assertEqual(contract["standard"], pol.standard())

        def mini(i, cls):
            c = {"id": i, "class": cls,
                 "situation": f"holds a lantern before the tide {i}",
                 "beat": "initiative", "carrier_family": f"fam{i}",
                 "character_id": "zia"}
            if cls == "EXP":
                c["exp_hypothesis"] = {"hypothesis_id": "h-mini",
                                       "statement": "s", "variable": "v",
                                       "control": "c", "expectation": "e"}
            return c
        cons = [mini("P01", "MAIN"), mini("P02", "MAIN"),
                mini("P03", "OC_CANON"), mini("P04", "EXP")]
        mini_std = {"total": 4, "main": 2, "oc_canon": 1, "exp": 1}
        self.assertEqual(cn.validate_concepts(cons, mini_std), [])
        bad_std = {"total": 4, "main": 1, "oc_canon": 1, "exp": 2}
        problems = cn.validate_concepts(cons, bad_std)
        self.assertTrue(any("класс MAIN: 2, хочу 1" in p for p in problems))
        # lint_gates читает standard контракта (мини-контракт без слотов)
        gates = q.lint_gates({"standard": {"total": 5, "main": 21,
                                           "oc_canon": 3, "exp": 9},
                              "concepts": [], "slots": []}, {}, {})
        self.assertTrue(any("batchContract: 5 слотов нарушены" in f
                            for f in gates["fail"]))


class TestAuditCleanups(unittest.TestCase):
    """F6 (аудит 2026-12-08): мёртвый код, мёртвые константы, ложные
    обещания комментариев — консолидированная чистка."""

    def test_unknown_base_units_gate(self):
        # F6.4: assemble_neg молча пропускает неизвестные юниты —
        # lint_gates negBase ловит это громко (комментарий сборщика правдив)
        contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))
        contract["slots"][0]["neg"]["base_units"] = ["phantom unit"]
        projections = json.loads(
            cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        gates = q.lint_gates(contract, cc.load_core(), projections)
        self.assertTrue(any("неизвестные базовые юниты ['phantom unit']" in f
                            for f in gates["fail"]))

    def test_signal_analyzer_requires_dict_ids(self):
        # F6.12: контракт код↔данные — отсутствие обязательных словарей
        # громкая ошибка в __init__, не KeyError при сборке
        spec = json.loads(q.SIGNALS_FILE.read_text(encoding="utf-8"))
        spec["dictionaries"] = [d for d in spec["dictionaries"]
                                if d["id"] != "r_underwear"]
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / "signals.json"
            tmp.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
            with mock.patch.object(q, "SIGNALS_FILE", tmp):
                with self.assertRaises(ValueError):
                    q.SignalAnalyzer()

    def test_used_in_batch_refuses_unknown_batch(self):
        # F6.9: несуществующая партия в rotation_window.batches — громкий
        # отказ, не тихое сужение окна ротации пустыми множествами
        with self.assertRaises(ValueError):
            vv.used_in_batch("T5-999-typo")

    def test_pos_words_soft_removed(self):
        # F6.1: мёртвая константа удалена; форматный гейт — только hard 220
        self.assertFalse(hasattr(pp, "POS_WORDS_SOFT"))
        self.assertEqual(pp.POS_WORDS_HARD, 220)


if __name__ == "__main__":
    unittest.main()

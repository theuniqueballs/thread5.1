"""tests/test_fidelity.py — POST-FLIGHT T5-42 (2026-12-06): cast policy,
character fidelity (essential appearance locks), композиция, честность
рейтинга, заморозка партии.

Что здесь ЗАКОНОМ (приказ автора):
  · Zia — градиент dark brown → deep teal-green на концах: обрезка = регресс;
  · Liebe — цвет кожи teal-blue с фиолетовыми полутонами: отдельный юнит;
  · Meine — нити из ЕЁ СОБСТВЕННЫХ люверсов позвоночника, трещина глазури;
  · Ruuj — без слова «young» в POS, взрослые маркеры, жабры на ГОЛОВЕ;
  · Nier — ровно девять хвостов; Qwen (honey-blonde, один smoke-grey) ≠ Nier;
  · MAIN не автозаполняется активными OC; тройка OC CANON — решает автор;
  · заявленный рейтинг ≠ доставленный: actual ставит только автор;
  · T5-42 заморожен: никакой пересборки и перезаписи задним числом.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import batch as cb        # noqa: E402
from core import characters as cc   # noqa: E402
from core import lab                # noqa: E402
from core import policy as cp       # noqa: E402
from core import prompt as pp       # noqa: E402

BDIR = cb.BATCHES / "T5-42-beta"
LOCKED = ("zia", "liebe", "meine", "ruuj", "nier")


def _b42():
    """Модуль авторинга (заморожен для записи; import безопасен)."""
    return importlib.import_module("tools.build_t5_42")


# ================================================== APPEARANCE LOCKS (fidelity)

class TestAppearanceLocks(unittest.TestCase):
    """Обязательные признаки внешности — отдельные POS-юниты, дословно.
    Тесты сравнивают исходные обязательные признаки (locks) с итоговым POS."""

    def test_locks_data_for_all_five(self):
        for cid in LOCKED:
            lk = cc.appearance_locks(cid)
            self.assertIsNotNone(lk, f"{cid}: нет essential appearance locks")
            self.assertTrue(lk["identity_units"], f"{cid}: пустые identity_units")
            self.assertTrue(lk["body_units"], f"{cid}: пустые body_units")
            self.assertTrue(lk["neg_guards"], f"{cid}: пустой персонажеский NEG")

    def test_source_locks_survive_into_pos_units(self):
        """ЯДРО ТЕСТА: каждый исходный обязательный признак = целый юнит POS
        (юнит-в-юнит, без обрезки и без развертывания в символы)."""
        b42 = _b42()
        for cid in LOCKED:
            lk = cc.appearance_locks(cid)
            identity, body = b42.oc_identity(cid), b42.oc_body(cid)
            for u in lk["identity_units"]:
                self.assertIn(u, identity,
                              f"{cid}: обязательный признак обрезан/потерян: {u!r}")
            for u in lk["body_units"]:
                self.assertIn(u, body,
                              f"{cid}: обязательный признак обрезан/потерян: {u!r}")
            # юниты — ЦЕЛЫЕ строки, не буквы и не обрывки
            for u in identity + body:
                self.assertGreater(len(u.strip()), 2, f"{cid}: мусорный юнит {u!r}")

    def test_zia_gradient_lock_whole(self):
        """Zia: градиент от тёмно-коричневых волос к глубокому teal-green на
        концах — ЦЕЛИКОМ в одном юните. Однотонные тёмные волосы — регресс."""
        grad = "long dark brown hair fading into deep teal-green at the ends"
        self.assertIn(grad, _b42().oc_identity("zia"))
        zia = cc.appearance_locks("zia")
        self.assertIn("solid single-tone dark hair", zia["neg_guards"])
        self.assertIn("branching antler-like horns", zia["neg_guards"])  # не оленьи
        self.assertIn("absolutely no tail", zia["body_units"])           # хвоста нет

    def test_liebe_skin_standalone_unit(self):
        """Liebe: цвет кожи — самостоятельный юнит (teal-blue с холодными
        фиолетовыми полутонами), не спрятан в длинной описательной фразе."""
        skin = "teal-blue shifting skin with visible cool violet undertones"
        units = _b42().oc_identity("liebe")
        self.assertIn(skin, units)
        # отдельность: юнит кожи не склеен с другими признаками
        for u in units:
            if skin in u:
                self.assertEqual(u, skin, "юнит кожи должен быть отдельным")
        liebe = cc.appearance_locks("liebe")
        self.assertIn("four lower tentacle-arms with sucker-rings",
                      liebe["body_units"])
        for g in ("ordinary warm human skin", "peach skin", "tan human skin",
                  "missing tentacle-arms"):
            self.assertIn(g, liebe["neg_guards"])

    def test_meine_own_grommets_threads(self):
        """Meine: нити растут из ЕЁ СОБСТВЕННЫХ люверсов — не посторонний
        кукловод сверху; трещина глазури обязательна."""
        meine = cc.appearance_locks("meine")
        units = meine["body_units"]
        self.assertIn("metal grommets along the spine", units)
        self.assertIn("thin threads rising out of her own grommets", units)
        self.assertIn("hairline glaze-crack at the temple", units)
        self.assertIn("gloss porcelain-jointed skin", meine["identity_units"])
        for g in ("strings from above frame", "external puppeteer", "petite"):
            self.assertIn(g, meine["neg_guards"])

    def test_ruuj_no_young_adult_presentation(self):
        """Ruuj: «young» запрещён в POS; взрослые маркеры обязательны;
        жабры — на ГОЛОВЕ, хвост-плавник — отдельный признак."""
        ruuj = cc.appearance_locks("ruuj")
        self.assertEqual(cc.no_pos_words("ruuj"), ["young"])
        markers = ("adult woman", "clearly adult facial proportions",
                   "mature adult appearance", "adult body proportions")
        for m in markers:
            self.assertIn(m, ruuj["body_units"])
        self.assertIn("three blush-pink gill-plumes each side of the head",
                      ruuj["body_units"])
        self.assertIn("feathered tail-fin low behind her", ruuj["body_units"])
        # канонное мягкое телосложение сохранено, но без «young»
        self.assertIn("gentle settled build", ruuj["body_units"])
        self.assertNotIn("young gentle build", ruuj["body_units"])
        for g in ("child-like face", "loli", "schoolgirl appearance",
                  "child proportions", "gills on the neck"):
            self.assertIn(g, ruuj["neg_guards"])

    def test_ruuj_no_pos_words_gate(self):
        """Гейт no_pos_words ловит «young» в POS Рууджи и молчит на взрослом."""
        bad = {"id": "P21", "character_id": "ruuj",
               "pos": {"body": ["young gentle build"]}}
        self.assertTrue(any("young" in p for p in cp.check_no_pos_words(bad)))
        good = {"id": "P21", "character_id": "ruuj",
                "pos": {"body": ["gentle settled build", "adult woman"]}}
        self.assertEqual(cp.check_no_pos_words(good), [])

    def test_nier_nine_tails_not_qwen(self):
        """Nier — девятихвостая (exactly nine, юнитом); Qwen — один
        smoke-grey хвост: маркеры Qwen в NEG Ньер."""
        nier = cc.appearance_locks("nier")
        self.assertIn("exactly nine massive tails fanned behind her",
                      nier["body_units"])
        for g in ("single tail", "honey-blonde hair", "smoke-grey tail"):
            self.assertIn(g, nier["neg_guards"])
        # Qwen идентификация не тронута: один хвост остаётся её маркером
        qwen_tags = " ".join(cc.load_core()["qwen"]["appearance"]["kin_race"]
                             .lower().split())
        self.assertIn("single smoke-grey tail", qwen_tags)
        self.assertNotIn("nier", qwen_tags)

    def test_compact_protect_mechanic(self):
        """compact(protect=...) вырезает защищённую фразу ОТДЕЛЬНЫМ юнитом
        дословно; без protect — старое поведение (демонстрация бага P01)."""
        b42 = _b42()
        zia_hair = cc.load_core()["zia"]["appearance"]["hair"]
        grad = "long dark brown hair fading into deep teal-green at the ends"
        # БЕЗ защиты: лимит слов + хвосто-чистка съедают ГРАДИЕНТ ЦЕЛИКОМ —
        # исторический дефект T5-42: остаётся однотонное «long dark brown hair»
        self.assertEqual(b42.compact([zia_hair]), ["long dark brown hair"])
        # С защитой: градиент — отдельный ЦЕЛЫЙ юнит, «solid tone» не выживает
        out = b42.compact([zia_hair], protect=(grad,))
        self.assertIn(grad, out)
        self.assertNotEqual(out[0], "long dark brown hair")
        # хвост после тире не срезается, если задевает защищённую фразу
        guarded = "hair — tail text with the protected phrase inside"
        out2 = b42.compact([guarded], protect=("the protected phrase",))
        self.assertIn("the protected phrase", out2)

    def test_legacy_text_untouched(self):
        """Полный legacy-текст ядра не изменён: locks не переписывают канон."""
        core = cc.load_core()
        self.assertIn("GRADIENT LOCK", core["zia"]["appearance"]["hair"])
        self.assertIn("four lower tentacle-arms",
                      " ".join(core["liebe"]["appearance"]["locks"]))
        self.assertIn("grommets", core["meine"]["appearance"]["locks"][0])
        self.assertIn("gill-plumes", core["ruuj"]["appearance"]["locks"][0])
        # проекция render_tags (legacy) не изменилась с добавлением locks
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid in LOCKED:
            self.assertTrue(proj[cid]["render_tags"], f"{cid}: render_tags пусты")
            self.assertIsNotNone(proj[cid].get("essential_locks"))

    def test_projection_locks_match_data(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid in LOCKED:
            lk = cc.appearance_locks(cid)
            self.assertEqual(
                proj[cid]["essential_locks"]["pos_units"],
                {"identity": lk["identity_units"], "body": lk["body_units"]})
            self.assertEqual(proj[cid]["essential_locks"]["neg_guards"],
                             lk["neg_guards"])


# ================================================== CAST POLICY (состав 21/3/9)

def _main(cid):
    return {"id": cid, "class": "MAIN", "character_id": cid,
            "situation": "новая девушка из визуального фонда на тему партии"}


class TestCastPolicy(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))

    def test_frozen_t542_keeps_2139(self):
        """Состав замороженной T5-42 остаётся 21 MAIN + 3 OC CANON + 9 EXP
        (канонический размер партии не менялся и задним числом не меняется)."""
        std = cp.standard()
        self.assertEqual((std["total"], std["main"], std["oc_canon"], std["exp"]),
                         (33, 21, 3, 9))
        cls = [c["class"] for c in self.contract["concepts"]]
        self.assertEqual((cls.count("MAIN"), cls.count("OC_CANON"),
                          cls.count("EXP")), (21, 3, 9))

    def test_main_auto_fill_from_active_oc_banned(self):
        """ГЛАВНЫЙ ЗАПРЕТ: MAIN не заполняется активными OC CANON молча."""
        bad = [_main("sue"), _main("mia-newgirl")] + \
              [_main(f"girl-{i:02d}") for i in range(2, 22)] + \
              [{"id": f"T{i}", "class": "OC_CANON", "character_id": "nier",
                "author_directive": True} for i in range(3)] + \
              [{"id": f"E{i}", "class": "EXP",
                "character_id": f"cand-t5-33-p33",
                "exp_hypothesis": {"hypothesis_id": "H", "statement": "s",
                                   "variable": "v", "control": "c",
                                   "expectation": "e"}}
               for i in range(9)]
        problems = cp.validate_cast(bad)
        self.assertTrue(any("MAIN sue" in p and "активный OC" in p
                            for p in problems),
                        f"запрет автозаполнения MAIN не сработал: {problems}")

    def test_main_from_visual_fund_passes(self):
        """MAIN из новых девушек визуального фонда — политика довольна."""
        good = [_main(f"girl-{i:02d}") for i in range(1, 22)] + \
               [{"id": f"T{i}", "class": "OC_CANON", "character_id": cid,
                 "author_directive": True}
                for i, cid in enumerate(("zia", "liebe", "nier"))] + \
               [{"id": f"E{i}", "class": "EXP",
                 "character_id": f"cand-t5-{30 + i}-p{30 + i}",
                 "exp_hypothesis": {"hypothesis_id": f"H{i}", "statement": "s",
                                    "variable": "v", "control": "c",
                                    "expectation": "e"}}
                for i in range(9)]
        self.assertEqual(cp.validate_cast(good), [])

    def test_main_active_oc_with_author_directive_allowed(self):
        """Исключение — прямой приказ автора (author_directive в слоте)."""
        slot = _main("sue")
        slot["author_directive"] = True
        problems = cp.validate_cast([slot])
        self.assertFalse(any("MAIN sue" in p for p in problems))

    def test_oc_trio_silent_fill_banned_propose_instead(self):
        """Автор не назвал троицу → молча не выбирать и реестр не подставлять:
        гейт требует предложение, а не заполнение."""
        trio = [{"id": f"T{i}", "class": "OC_CANON", "character_id": cid,
                 "author_directive": True}
                for i, cid in enumerate(("zia", "liebe", "nier"))]
        silent = [{**t, "author_directive": False} for t in trio]
        problems = cp.validate_cast(silent)
        self.assertTrue(any("ПРЕДЛОЖИТЬ" in p or "предложить" in p
                            for p in problems))
        # подстановка ВСЕГО реестра — тоже не выбор автора
        self.assertTrue(any("тройка OC CANON не подтверждена" in p
                            for p in problems))

    def test_oc_trio_requires_full_locks(self):
        """Для тройки OC CANON обязательны полные каноничные ограничения
        внешности (essential appearance locks)."""
        trio = [{"id": "T1", "class": "OC_CANON", "character_id": "nier",
                 "author_directive": True},
                {"id": "T2", "class": "OC_CANON", "character_id": "noxx",
                 "author_directive": True},
                {"id": "T3", "class": "OC_CANON", "character_id": "nun-harrow",
                 "author_directive": True}]
        problems = cp.validate_cast(trio)
        self.assertTrue(any("noxx" in p and "полных каноничных" in p for p in problems))
        self.assertTrue(any("nun-harrow" in p for p in problems))
        self.assertFalse(any("nier" in p for p in problems))

    def test_exp_existing_oc_requires_hypothesis(self):
        """EXP — не повод грузить весь OC CANON: слот с активным OC требует
        гипотезу одной переменной."""
        base = [_main(f"girl-{i:02d}") for i in range(21)] + \
               [{"id": f"T{i}", "class": "OC_CANON", "character_id": cid,
                 "author_directive": True}
                for i, cid in enumerate(("zia", "liebe", "nier"))]
        exps_no_hyp = [{"id": f"E{i}", "class": "EXP", "character_id": "miyu"}
                       for i in range(9)]
        problems = cp.validate_cast(base + exps_no_hyp)
        self.assertTrue(any("E0" in p and "exp_hypothesis" in p for p in problems))
        with_hyp = [{**e, "exp_hypothesis": {"hypothesis_id": "H", "statement": "s",
                                             "variable": "v", "control": "c",
                                             "expectation": "e"}}
                    for e in exps_no_hyp]
        self.assertFalse(any("exp_hypothesis" in p
                             for p in cp.validate_cast(base + with_hyp)))

    def test_propose_oc_trio_is_proposal_not_selection(self):
        """propose_oc_trio — ПРЕДЛОЖЕНИЕ (3 кандидатуры) для авторского
        решения; детерминировано и ничего не пишет."""
        p1 = cp.propose_oc_trio(["dungeon", "torch"])
        p2 = cp.propose_oc_trio(["dungeon", "torch"])
        self.assertEqual(len(p1["proposal"]), 3)
        self.assertEqual(p1, p2)  # детерминизм
        self.assertIn("решает автор", p1["note"])
        for cand in p1["proposal"]:
            self.assertIn("full_locks", cand)  # честная пометка покрытия locks
        # ядро и проекции не изменились предложением
        self.assertEqual(len(cc.load_core()), 113)

    def test_t542_main_violation_is_documented_not_fixed(self):
        """T5-42: состав MAIN из активных OC — исторический факт замороженной
        партии. Документированный дефект, НЕ повод для пересборки: гейт
        политики по замороженной партии не гоняется задним числом."""
        core = cc.load_core()
        main_oc = [c["character_id"] for c in self.contract["concepts"]
                   if c["class"] == "MAIN" and c["character_id"] in core
                   and core[c["character_id"]]["kind"] == "OC"]
        self.assertEqual(len(main_oc), 21)  # факт дефекта против новой политики
        self.assertIn("T5-42-beta", cb.FROZEN)  # и он не чинится пересборкой


# ================================================== КОМПОЗИЦИЯ (уроки P03/свет)

class TestFramingLessons(unittest.TestCase):

    def _slot(self, action, camera, scene=None):
        pos = {"action": action, "camera": camera}
        if scene:
            pos["scene"] = scene
        return {"id": "PXX", "pos": pos}

    def test_p03_conflict_detected(self):
        """Урок P03: чулок на поднятой икре × head-and-shoulders — конфликт."""
        slot = self._slot(
            ["drawing the fishnet stocking up the raised calf, toe pointed"],
            ["rule of thirds composition, portrait, head and shoulders, "
             "face filling the frame, strict profile"])
        problems = pp.check_camera_action_conflict(slot)
        self.assertTrue(any("leg-действие" in p for p in problems))
        self.assertTrue(any("P03" in p for p in problems))

    def test_full_body_leg_action_ok(self):
        """Камера, держащая ноги в кадре, конфликта не создаёт."""
        slot = self._slot(
            ["drawing the fishnet stocking up the raised calf, toe pointed"],
            ["rule of thirds composition, full body shot, head to feet, "
             "strict profile"])
        self.assertEqual(pp.check_camera_action_conflict(slot), [])

    def test_face_action_close_up_ok(self):
        """Действие в зоне лица в макро — легально (хвост у губ, P33-стиль)."""
        slot = self._slot(
            ["the ninth tail's tip at her lips"],
            ["extreme close-up on the face, centered composition"])
        self.assertEqual(pp.check_camera_action_conflict(slot), [])

    def test_conflicting_wording_across_pos_fields(self):
        """Не повторять конфликтующие формулировки в нескольких POS-полях:
        ноги в scene при face-filling камере — тоже конфликт."""
        slot = self._slot(
            ["counting on her fingers, lips at the verse"],
            ["portrait, head and shoulders, face filling the frame, front"],
            scene=["chalk-dusted calf, stocking rolled to the ankle"])
        problems = pp.check_camera_action_conflict(slot)
        self.assertTrue(any("POS-полях" in p for p in problems))

    def test_frozen_t542_p03_documented_not_regated(self):
        """Замороженный P03 не пересматривается задним числом: факт в истории
        партии, не вход в новые гейты пересборки."""
        contract = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))
        p03 = next(s for s in contract["slots"] if s["id"] == "P03")
        self.assertTrue(any("stocking" in u for u in p03["pos"]["action"]))
        self.assertTrue(any("head and shoulders" in u for u in p03["pos"]["camera"]))
        # ...и тем не менее партия PASS в квитанции — заморозка честная
        receipt = json.loads((BDIR / "receipt.json").read_text(encoding="utf-8"))
        self.assertEqual(receipt["verdict"], "PASS")

    def test_single_light_guards_conditional(self):
        """Гарды ОДНОГО источника света — условные, данные в negative-base:
        активирует композитор слота, глобального запрета источников нет."""
        g = pp.single_light_guards("torch")
        self.assertEqual(g["pos_unit"], "one wall torch only")
        for guard in ("extra torches", "extra candles", "lamps", "lanterns",
                      "chandeliers", "duplicate light fixtures",
                      "floating light sources"):
            self.assertIn(guard, g["neg_guards"])
        # без сцены с одиночным источником гарды в NEG НЕ попадают (не глобальны)
        plain_neg = pp.assemble_neg({"base_units": [], "thematic_guards": []})
        self.assertNotIn("extra torches", plain_neg)
        self.assertNotIn("chandeliers", plain_neg)
        # неизвестный источник — громкая ошибка, не тишина
        with self.assertRaises(ValueError):
            pp.single_light_guards("bonfire")


# ================================================== ЧЕСТНОСТЬ РЕЙТИНГА

class TestRatingHonesty(unittest.TestCase):

    def test_four_fields_kept_separate(self):
        """requested_rating / text_advisory / actual_render_rating /
        author_verdict — раздельно, не одно «доставил R+»."""
        slot = {"id": "P01", "claim": "R+",
                "advisory": {"advisory_band": "RPLUS", "score": 108,
                             "confidence": "mid",
                             "note": "это анализ текста, не изображения"}}
        rec = cp.rating_record(slot)
        self.assertEqual(rec["requested_rating"], "R+")
        self.assertEqual(rec["text_advisory"]["band"], "RPLUS")
        self.assertIsNone(rec["actual_render_rating"])
        self.assertIsNone(rec["author_verdict"])
        self.assertIn("ТОЛЬКО автор", rec["law"]["actual_render_rating"])

    def test_actual_rating_requires_author(self):
        """Фактический тир после рендера ставит ТОЛЬКО автор: заполненный
        actual без вердикта — проблема гейта."""
        bad = {"slot": "P01", "requested_rating": "R+",
               "text_advisory": {"band": "RPLUS", "score": 108,
                                 "confidence": "mid",
                                 "note": "это анализ текста, не изображения"},
               "actual_render_rating": "R+", "author_verdict": None}
        problems = cp.check_rating_honesty([bad])
        self.assertTrue(any("только автор" in p for p in problems))
        good = {**bad, "author_verdict": "delivered"}
        self.assertEqual(cp.check_rating_honesty([good]), [])

    def test_claim_is_intent_not_proof(self):
        """Заявленный рейтинг — целевой интент: claim=R+ не доказывает
        доставку; advisory — анализ текста с пометкой."""
        pol = cp.load()["rating_honesty"]
        self.assertIn("НЕ доказательство", pol["requested_rating"])
        self.assertIn("не является визуальным PASS",
                      pol["author_verdict"].replace("текстовый PASS не является",
                                                    "текстовый PASS не является"))
        rec = cp.rating_record({"id": "P03", "claim": "R+"})
        self.assertIsNone(rec["text_advisory"]["band"])  # advisory не выдуман


# ================================================== ЗАМОРОЗКА T5-42

class TestFreeze(unittest.TestCase):

    def test_frozen_marker_registered(self):
        self.assertIn("T5-42-beta", cb.FROZEN)
        self.assertIn("post-flight freeze 2026-12-06", cb.FROZEN["T5-42-beta"])

    def test_build_verify_only_nothing_rewritten(self):
        """build() замороженной партии = verify-only: все файлы партии
        байт-в-байт неизменны после сборки (включая вердикты автора)."""
        def snapshot():
            return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(BDIR.iterdir()) if p.is_file()}
        before = snapshot()
        res = cb.build("T5-42-beta")
        self.assertTrue(res.get("frozen"))
        self.assertEqual(res["receipt"]["verdict"], "PASS")
        self.assertEqual(snapshot(), before)

    def test_verdict_template_refuses_frozen(self):
        with self.assertRaises(RuntimeError):
            lab.write_verdict_template("T5-42-beta")

    def test_authoring_script_refuses_to_write_contract(self):
        """tools/build_t5_42.py больше не пишет замороженный контракт."""
        with self.assertRaises(SystemExit):
            _b42().main()

    def test_contract_untouched_by_fixes(self):
        """Контракт заморожен: P01 Zia хранит ИСТОРИЧЕСКУЮ (компактизированную)
        проекцию — фикс locks не применяется задним числом."""
        contract = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))
        p01 = next(s for s in contract["slots"] if s["id"] == "P01")
        self.assertEqual(p01["pos"]["identity"][0], "long dark brown hair")
        # фикс виден только в новых юнитах функции, не в истории партии:
        self.assertIn("long dark brown hair fading into deep teal-green at the ends",
                      _b42().oc_identity("zia"))


if __name__ == "__main__":
    unittest.main()

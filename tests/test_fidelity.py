"""tests/test_fidelity.py — POST-FLIGHT T5-42 (2026-12-06) + ВЕЧЕРНИЙ
ПРИКАЗ 2026-12-06: cast policy, character fidelity (essential appearance
locks), композиция, честность рейтинга, заморозка партии, ПОЛИТИКА В
КОНВЕЙЕРЕ (build() не обходится), слой A+B (прототип).

Что здесь ЗАКОНОМ (приказ автора):
  · Zia — градиент dark brown → deep teal-green на концах: обрезка = регресс;
  · Liebe — цвет кожи teal-blue с фиолетовыми полутонами: отдельный юнит;
  · Meine — нити из ЕЁ СОБСТВЕННЫХ люверсов позвоночника, трещина глазури;
  · Ruuj — без слова «young» в POS, взрослые маркеры, жабры на ГОЛОВЕ;
  · Nier — ровно девять хвостов; Qwen (honey-blonde, один smoke-grey) ≠ Nier;
  · MAIN не автозаполняется активными OC; тройка OC CANON — решает автор;
  · заявленный рейтинг ≠ доставленный: actual ставит только автор;
  · T5-42 заморожен: никакой пересборки и перезаписи задним числом;
  · политика — В КОНВЕЙЕРЕ: новая партия не может обойти проверки —
    build() без флага отключения прогоняет validate_cast / слоты /
    no_pos_words / честность рейтинга ДО записи артефактов.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import ab                  # noqa: E402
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
        внешности (essential appearance locks).

        2026-12-08: Sue/Qwen/Nun Harrow получили locks по приказу-оверрайду
        автора (тройка T5-44 IMAGINATION) — фикстура "без locks" переведена
        на персонажей, у которых их действительно нет (noxx/ama)."""
        trio = [{"id": "T1", "class": "OC_CANON", "character_id": "nier",
                 "author_directive": True},
                {"id": "T2", "class": "OC_CANON", "character_id": "noxx",
                 "author_directive": True},
                {"id": "T3", "class": "OC_CANON", "character_id": "ama",
                 "author_directive": True}]
        problems = cp.validate_cast(trio)
        self.assertTrue(any("noxx" in p and "полных каноничных" in p for p in problems))
        self.assertTrue(any("ama" in p for p in problems))
        self.assertFalse(any("nier" in p for p in problems))
        # тройка T5-44 подтверждена автором и несёт полные locks — проходит целиком
        for cid in ("sue", "qwen", "nun-harrow"):
            self.assertIsNotNone(cc.appearance_locks(cid),
                                 f"{cid}: locks тройки T5-44 потеряны")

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


# ================================================== ЗАМОРОЗКА T5-43 (REFERENCE)

class TestFreezeT543(unittest.TestCase):
    """Author post-flight freeze 2026-12-07 (enforce поверх док-заморозки
    ad1a9bd): T5-43 — успешный visual reference; политика партии не
    пересматривается, вердикты автора (8×R+, фавориты P20/P23) не
    перезаписываются. Консолидация статуса — sha 3f01a2ae8912379f."""

    VDIR = cb.BATCHES / "T5-43"

    def test_frozen_marker_registered(self):
        self.assertIn("T5-43", cb.FROZEN)
        self.assertIn("visual reference", cb.FROZEN["T5-43"])

    def test_verdict_template_refuses_frozen(self):
        with self.assertRaises(RuntimeError):
            lab.write_verdict_template("T5-43")

    def test_build_verify_only_nothing_rewritten(self):
        """build() замороженной T5-43 = verify-only: файлы партии байт-в-байт
        неизменны после сборки (включая вердикты автора и квитанцию)."""
        def snapshot():
            return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(self.VDIR.iterdir()) if p.is_file()}
        before = snapshot()
        res = cb.build("T5-43")
        self.assertTrue(res.get("frozen"))
        self.assertEqual(res["receipt"]["verdict"], "PASS")
        self.assertEqual(res["receipt"]["fail"], 0)
        self.assertEqual(res["receipt"]["warn"], 0)
        self.assertEqual(snapshot(), before)

    def test_policy_does_not_revise_frozen_t543(self):
        """Уроки dc15c12 (P14/P02/P15/P16) светятся на слотах T5-43 при
        прямом прогоне политики, но замороженная партия ими НЕ пересматривается
        — build не поднимает эти FAIL в квитанцию партии."""
        contract = json.loads(
            (self.VDIR / "contract.json").read_text(encoding="utf-8"))
        direct = cp.validate_future_slots(contract["slots"])
        self.assertTrue(direct, "уроки P14/prop должны видеть слоты T5-43")
        res = cb.build("T5-43")
        self.assertEqual(res["receipt"]["fail"], 0)

    def test_author_verdicts_recorded(self):
        """Авторские R+ — ровно 8 названных слотов (закон: остальным R+ не
        присваивается автоматически); P20/P23 — фавориты-эталоны; P14 —
        дефект задокументирован."""
        text = (self.VDIR / "verdicts.md").read_text(encoding="utf-8")
        rows = [ln.split("|") for ln in text.splitlines()
                if ln.startswith("| P") and "Слот" not in ln]
        self.assertEqual(len(rows), 33)  # стандарт 33 не тронут
        rplus = {r[1].strip() for r in rows if r[6].strip() == "**R+**"}
        self.assertEqual(
            rplus, {"P05", "P19", "P20", "P21", "P23", "P25", "P29", "P30"})
        for fav in ("P20", "P23"):
            row = next(r for r in rows if r[1].strip() == fav)
            self.assertIn("фаворит", row[7])
        rendered = {r[1].strip() for r in rows if r[5].strip() == "Y"}
        self.assertEqual(rendered, rplus)  # Y стоит только у подтверждённых
        p14 = next(r for r in rows if r[1].strip() == "P14")
        self.assertIn("дефект анатомии рук", p14[7])


# ================================================== ПОЛИТИКА В КОНВЕЙЕРЕ
# Вечерний приказ 2026-12-06: новая партия НЕ МОЖЕТ обойти проверки —
# build() прогоняет их в общем конвейере до записи артефактов. Тесты ниже
# гоняют МИНИ-КОНТРАКТ (33 слота, 21 MAIN фонд-сборка + 3 OC + 9 EXP)
# через НАСТОЯЩИЙ cb.build() во временной директории и ломают его по
# одной политике за раз: каждая поломка обязана всплыть в FAIL.

def _mini_slot(sid, cid=None, name=None, pos_extra=None, **extra):
    pos = {"quality": ["detailed"], "subject": ["1girl", "solo"],
           "identity": [], "body": [], "wardrobe": [], "weave": [],
           "action": [], "scene": [], "camera": ["full body shot, viewed from the front"],
           "style": [], "prose": []}
    if pos_extra:
        for k, v in pos_extra.items():
            pos[k] = list(v)
    sl = {"id": sid, "concept_ref": sid, "genre": "VOLT", "channel": "oc-rplus",
          # директива 2026-12-12 §2: VOLT не может иметь requested rating
          # ниже R — корректный мини-контракт несёт VOLT с заявкой R+
          # (жанр VOLT в мини-фикстуре остаётся: категория жива, минимум R)
          "claim": "R+", "code_name": f"mini-{sid.lower()}",
          "character_id": cid, "character_name": name,
          "thesis": None, "gag_stack": [], "pos": pos,
          "neg": {"base_units": [], "thematic_guards": [], "extra": []},
          "claimed_subjects": []}
    sl.update(extra)
    return sl


def _mini_concept(sid, cls, cid=None, name=None, i=0, **extra):
    beat = ["waiting", "deal", "initiative", "confusion", "quiet-victory",
            "small-rebellion", "witness-object", "master's-error",
            "caught-in-the-middle", "expectation-inversion"][i % 10]
    c = {"id": sid, "code_name": f"mini-{sid.lower()}", "class": cls,
         "character_id": cid, "character_name": name,
         "situation": f"ведёт слот {sid} по своей линии без спешки",
         "action": "держит линию слота",
         "carrier_family": f"fam-{sid.lower()}", "beat": beat,
         "exposure_intent": "PG-13", "gag_mechanics": "",
         "recipe": {"y_card": None, "shot": f"D{i % 8 + 1}",
                    "angle": f"A{(i % 8) + 1:02d}", "framing": f"F{i % 8 + 1}",
                    "pose_ref": None, "carrier_refs": [], "affect_ref": "level-calm",
                    "light": "LT04", "weave_text": None},
         "palette_id": "P01_NOIR_VELVET", "exp_hypothesis": None}
    if cls == "EXP":
        c["exp_hypothesis"] = {"hypothesis_id": f"H-{sid}", "statement": "s",
                               "variable": "v", "control": "c", "expectation": "e"}
    c.update(extra)
    return c


# ADDENDUM №5 (2026-12-12, §X): индивидуальные POS-якоря тем тройки OC
# мини-контракта — каждый слот несёт ≥2 видимых элемента СВОЕЙ темы,
# которых нет у двух других OC-слотов (swap-тест гейта ocTopics)
_OC_MINI_POS = {
    "zia": {
        "wardrobe": ["sequin pasties as the only top"],
        "action": ["glove-tip resting on the brass ball"],
    },
    "liebe": {
        "scene": ["black tar handprints on the ticket counter"],
        "action": ["palms pressed into fresh tar"],
    },
    "nier": {
        "scene": ["porcelain mask on the velvet display stand"],
        "wardrobe": ["opera gloves with silver buckles"],
    },
}


def _mini_contract():
    """33 концепта/слота: 21 MAIN (фонд-сборка, character_id=None) +
    3 OC CANON (zia/liebe/nier, author_directive) + 9 EXP (фонд+гипотеза)."""
    concepts, slots = [], []
    for i in range(21):
        sid = f"P{i + 1:02d}"
        name = f"фонд-девушка {i + 1:02d}"
        concepts.append(_mini_concept(sid, "MAIN", None, name, i))
        slots.append(_mini_slot(sid, None, name))
    for i, cid in enumerate(("zia", "liebe", "nier")):
        sid = f"P{22 + i:02d}"
        concepts.append(_mini_concept(sid, "OC_CANON", cid, cid.title(), i + 21,
                                      author_directive=True))
        slots.append(_mini_slot(sid, cid, cid.title(),
                                pos_extra=_OC_MINI_POS[cid]))
    for i in range(9):
        sid = f"P{25 + i:02d}"
        name = f"фонд-эксперимент {i + 1:02d}"
        concepts.append(_mini_concept(sid, "EXP", None, name, i + 24))
        slots.append(_mini_slot(sid, None, name))
    return {
        "batch_id": "T9-99", "title": "MINI", "mode": "CLOCK",
        "target_style": "R+ VOLT", "core_version": "2.0.0-beta",
        "theme": {"name": "MINI", "axioms": [], "anti": [], "promise": "",
                  "echo_vocabulary": [],
                  "theme_words": {"legal_as_object": [], "never": []}},
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {"batches": []},
        "hypothesis": "", "expectations": [],
        "concepts": concepts, "slots": slots,
        # ADDENDUM №5 (2026-12-12, §X): тройка OC несёт контракт
        # индивидуальных тем (общая тема батча их НЕ заменяет) — с этой
        # директивы «корректный контракт» без oc_topics не существует
        "oc_topics": {
            "status": "CONFIRMED",
            "assignments": [
                {"slot_id": "P22", "character_id": "zia",
                 "user_topic": "ТЕНЬ ГЛАВНОЙ СЦЕНЫ",
                 # ADDENDUM №6: scene_reasoning — как тема проявляется
                 # в конкретной сцене слота (упоминает её элементы)
                 "scene_reasoning": "номер живёт в тени сцены: sequin "
                                   "pasties как единственный верх, glove-tip "
                                   "ведёт взгляд по латунному шару",
                 "realization": _OC_MINI_POS["zia"]["wardrobe"]
                 + _OC_MINI_POS["zia"]["action"]},
                {"slot_id": "P23", "character_id": "liebe",
                 "user_topic": "ЧЁРНЫЕ ОТПЕЧАТКИ",
                 "scene_reasoning": "свежий tar принимает ладони: black tar "
                                     "handprints на билетной стойке и palms "
                                     "pressed в смоле — след вместо кожи",
                 "realization": _OC_MINI_POS["liebe"]["scene"]
                 + _OC_MINI_POS["liebe"]["action"]},
                {"slot_id": "P24", "character_id": "nier",
                 "user_topic": "ФАРФОРОВАЯ МАСКА",
                 "scene_reasoning": "opera gloves с пряжками держат "
                                     "porcelain mask на velvet display "
                                     "stand — витрина вместо лица",
                 "realization": _OC_MINI_POS["nier"]["scene"]
                 + _OC_MINI_POS["nier"]["wardrobe"]},
            ],
        },
    }


class TestPolicyPipeline(unittest.TestCase):
    """Интеграционные: настоящая сборка (cb.build) не пропускает нарушения
    политики. Обход невозможен: проверка вшита в конвейер, флага отключения
    нет, артефакты пишутся уже с FAIL-строками политики."""

    def _build(self, mutate):
        with tempfile.TemporaryDirectory() as td:
            batches = Path(td)
            bdir = batches / "T9-99"
            bdir.mkdir()
            contract = _mini_contract()
            mutate(contract)
            (bdir / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False), encoding="utf-8")
            old_batches, cb.BATCHES = cb.BATCHES, batches
            try:
                res = cb.build("T9-99")
                report = (bdir / "gate-report.md").read_text(encoding="utf-8")
                batch_md_path = bdir / "T9-99.md"
                written = batch_md_path.exists()
                written_text = batch_md_path.read_text(encoding="utf-8") if written else ""
            finally:
                cb.BATCHES = old_batches
        return res, report, written_text

    def test_good_minicontract_no_policy_fails(self):
        """Корректный мини-контракт: политика молчит — фонд-сборка MAIN
        (character_id=None + имя) легальна, тройка подтверждена, EXP с
        гипотезами. Артефакты реально записаны."""
        res, report, written = self._build(lambda c: None)
        policy_fails = [f for f in res["gates"]["fail"] if f.startswith("policy:")]
        self.assertEqual(policy_fails, [], f"политика ругается на корректный контракт: {policy_fails}")
        self.assertTrue(written, "артефакты мини-партии не записаны")

    def test_prose_warn_in_pipeline(self):
        """PROSE SUPPLEMENTS TAGS — в конвейере: проза вместо тегов в
        незамороженной партии даёт WARN «prose:» (замороженные партии
        аудитом не пересматриваются — байт-в-байт verify неприкосновенен)."""
        def mutate(c):
            c["slots"][0]["pos"]["style"] = [
                "half-smile of someone holding every card"]
        res, report, _ = self._build(mutate)
        prose_warns = [w for w in res["gates"]["warn"] if "prose:" in w]
        self.assertTrue(any("of someone" in w for w in prose_warns),
                        f"проза-нарушение не помечено: {res['gates']['warn'][:5]}")
        self.assertIn("P01 prose:", report)

    def test_rebuild_same_state_keeps_receipt_date(self):
        """Статусный прогон не грязнит дерево: повторная сборка с теми же
        смысловыми полями квитка (batch/fail/warn/sha256/verdict/
        authoring_status) сохраняет прежнюю дату — дата квитка это штамп
        состояния, не прогона. При изменении состояния дата обновляется."""
        with tempfile.TemporaryDirectory() as td:
            batches = Path(td)
            bdir = batches / "T9-99"
            bdir.mkdir()
            (bdir / "contract.json").write_text(
                json.dumps(_mini_contract(), ensure_ascii=False), encoding="utf-8")
            old_batches, cb.BATCHES = cb.BATCHES, batches
            try:
                cb.build("T9-99")                    # прогон 1: квиток с датой сегодня
                rp = bdir / "receipt.json"
                first = json.loads(rp.read_text(encoding="utf-8"))
                first["date"] = "2026-01-01"         # эмуляция: состояние авторено раньше
                rp.write_text(json.dumps(first, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
                cb.build("T9-99")                    # прогон 2: то же состояние
                kept = json.loads(rp.read_text(encoding="utf-8"))
                # прогон 3: состояние ломается — дата обязана обновиться
                broken = json.loads((bdir / "contract.json").read_text(encoding="utf-8"))
                broken["slots"][0]["character_id"] = "sue"
                broken["concepts"][0]["character_id"] = "sue"
                (bdir / "contract.json").write_text(
                    json.dumps(broken, ensure_ascii=False), encoding="utf-8")
                res3 = cb.build("T9-99")
            finally:
                cb.BATCHES = old_batches
        self.assertEqual(kept["date"], "2026-01-01",
                         "повторная сборка без изменения состояния перезаписала дату квитка")
        self.assertEqual(kept["sha256"], first["sha256"])
        self.assertNotEqual(res3["receipt"]["date"], "2026-01-01",
                            "при изменении состояния дата квитка не обновилась")
        self.assertTrue(res3["gates"]["fail"], "сломанный контракт не дал FAIL в прогоне 3")

    def test_main_active_oc_cannot_bypass(self):
        """MAIN с активным OC без приказа автора — FAIL в реальной сборке."""
        def mutate(c):
            c["concepts"][0]["character_id"] = "sue"
            c["slots"][0]["character_id"] = "sue"
        res, report, _ = self._build(mutate)
        self.assertTrue(any(f.startswith("policy:") and "MAIN sue" in f
                            and "активный OC" in f for f in res["gates"]["fail"]),
                        res["gates"]["fail"])
        self.assertIn("policy:", report)  # и в записанный gate-report тоже

    def test_unconfirmed_oc_trio_cannot_bypass(self):
        """Тройка OC CANON без author_directive — FAIL (DRAFT честно виден)."""
        def mutate(c):
            for k in (21, 22, 23):
                c["concepts"][k]["author_directive"] = False
        res, _, _ = self._build(mutate)
        self.assertTrue(any("тройка OC CANON не подтверждена" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_oc_trio_without_full_locks_cannot_bypass(self):
        """Кандидат в тройке без полных locks — FAIL даже с author_directive.

        2026-12-08: Sue получила locks приказом-оверрайдом (T5-44) —
        фикстура переведена на ama (locks нет)."""
        def mutate(c):
            c["concepts"][21]["character_id"] = "ama"
            c["concepts"][21]["character_name"] = "Ama"
            c["slots"][21]["character_id"] = "ama"
            c["slots"][21]["character_name"] = "Ama"
        res, _, _ = self._build(mutate)
        self.assertTrue(any("ama" in f and "полных каноничных" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_camera_action_conflict_cannot_bypass(self):
        """Урок P03: leg-действие × head-and-shoulders — FAIL в реальной сборке."""
        def mutate(c):
            c["slots"][0]["pos"]["action"] = ["drawing the fishnet stocking up the raised calf"]
            c["slots"][0]["pos"]["camera"] = ["portrait, head and shoulders, face filling the frame"]
        res, _, _ = self._build(mutate)
        self.assertTrue(any("leg-действие" in f and "P03" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_no_pos_words_cannot_bypass(self):
        """Запрещённое слово POS (Ruuj: young) — FAIL в реальной сборке."""
        def mutate(c):
            for i in range(33):
                c["concepts"][i]["character_id"] = c["concepts"][i].get("character_id")
            c["concepts"][0]["character_id"] = "ruuj"
            c["slots"][0]["character_id"] = "ruuj"
            c["slots"][0]["pos"]["body"] = ["young gentle build"]
        res, _, _ = self._build(mutate)
        self.assertTrue(any("«young» запрещено" in f for f in res["gates"]["fail"]),
                        res["gates"]["fail"])

    def test_rating_honesty_cannot_bypass(self):
        """actual_render_rating без author_verdict — FAIL: движок не
        назначает фактический тир сам себе."""
        def mutate(c):
            c["slots"][2]["actual_render_rating"] = "R+"
        res, _, _ = self._build(mutate)
        self.assertTrue(any("фактический тир заполнен без вердикта" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_oc_canon_fund_assembly_banned(self):
        """OC CANON нельзя собрать из фонда (character_id=None) — тройка
        только из каноничных OC с locks."""
        def mutate(c):
            c["concepts"][21]["character_id"] = None
            c["concepts"][21]["character_name"] = "фонд-девушка X"
            c["slots"][21]["character_id"] = None
            c["slots"][21]["character_name"] = "фонд-девушка X"
        res, _, _ = self._build(mutate)
        self.assertTrue(any("OC CANON без персонажа ядра" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_fund_main_without_name_fails(self):
        """Фонд-сборка MAIN обязана нести имя (character_name)."""
        def mutate(c):
            c["concepts"][0]["character_name"] = ""
            c["slots"][0]["character_name"] = ""
        res, _, _ = self._build(mutate)
        self.assertTrue(any("фонд-сборка без имени" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_exp_with_active_oc_requires_hypothesis_in_build(self):
        """EXP с активным OC без гипотезы — FAIL в реальной сборке."""
        def mutate(c):
            c["concepts"][24]["character_id"] = "miyu"
            c["concepts"][24]["character_name"] = "Miyu"
            c["concepts"][24]["exp_hypothesis"] = None
            c["slots"][24]["character_id"] = "miyu"
            c["slots"][24]["character_name"] = "Miyu"
        res, _, _ = self._build(mutate)
        self.assertTrue(any("miyu" in f and "exp_hypothesis" in f
                            for f in res["gates"]["fail"]), res["gates"]["fail"])

    def test_frozen_batch_policy_not_applied(self):
        """Замороженная T5-42 (21 MAIN из активных OC — исторический дефект)
        политикой НЕ пересматривается: verify-only PASS, policy-строк нет."""
        res = cb.build("T5-42-beta")
        self.assertTrue(res.get("frozen"))
        self.assertEqual(res["gates"]["fail"], [])  # политика не ругается задним числом
        self.assertEqual(res["receipt"]["verdict"], "PASS")


# ================================================== A+B СЛОЙ (прототип)

class TestLights(unittest.TestCase):
    """LIGHTS = TYPE, NOT DEVICE (NIGHT SHIFT 2.0, приоритет 3): свет
    описывается характером, прибор — только осознанный предмет сцены;
    16 стандартных типов света не создают физический источник."""

    def test_all_16_types_device_free(self):
        """Обычный световой тип НЕ создаёт физический источник: 16 типов
        из thread5/specs/lights.json чисты от приборных слов."""
        from core import lights as lt
        self.assertEqual(len(lt.load_types()), 16)
        self.assertEqual(lt.audit_types(), [])

    def test_lamp_in_light_description_flagged(self):
        """«the slow glow of one lamp climbing her collarbone» — прибор
        вместо характера света: модель получает реквизит, не свет."""
        from core import lights as lt
        slot = {"pos": {"scene": [
            "whale-fall cathedral, arch of huge bones, glow-bloom flowers in the silt",
            "the slow glow of one lamp climbing her collarbone"]},
            "claimed_subjects": []}
        problems = lt.slot_light_check(slot, set())
        self.assertTrue(any("lamp" in p for p in problems))

    def test_intended_theme_prop_passes(self):
        """lure-light/glow-bell/bio-lume bell — предметы темы: не приборы,
        свет не запрещен и не флагуется (одноисточниковость — с гарда́ми)."""
        from core import lights as lt
        slot = {"pos": {"scene": [
            "trench overlook, one lure-light glowing on her palms"]},
            "neg": {"thematic_guards": [], "extra": [
                ", ".join(lt.scene_light_guards())]},
            "claimed_subjects": []}
        self.assertEqual(lt.slot_light_check(slot, {"lure-light", "glow-bell"}), [])

    def test_oil_lamp_flowers_flagged(self):
        """«oil-lamp flowers» — слово-прибор тянет рендерер к настоящим
        лампам: переименовать в неканон-приборную форму (glow-bloom)."""
        from core import lights as lt
        slot = {"pos": {"scene": [
            "whale-fall cathedral, oil-lamp flowers in the silt"]},
            "claimed_subjects": []}
        problems = lt.slot_light_check(slot, set())
        self.assertTrue(any("lamp" in p for p in problems))

    def test_single_source_requires_guards(self):
        """Одноисточниковая сцена без NEG-гардов против спавна дубликатов —
        WARN; с гардами — чисто."""
        from core import lights as lt
        slot = {"pos": {"scene": [
            "abyss floor dance pocket, one bio-lume bell only, the single light source"]},
            "claimed_subjects": []}
        problems = lt.slot_light_check(slot, set())
        self.assertTrue(any("одноисточниковая сцена без NEG-гардов" in p
                             for p in problems))
        slot["neg"] = {"thematic_guards": ["clothed torso"],
                       "extra": [", ".join(lt.scene_light_guards())]}
        self.assertEqual(lt.slot_light_check(slot, set()), [])

    def test_guard_list_lives_in_data(self):
        """F5 (аудит 2026-12-08): список гардов света — из данных, не из
        зашитой константы кода. Слот с гардов старого код-списка (5 токенов)
        всё ещё помечается: в данных 7 (extra candles/lamps — дрейф, который
        код-список пропускал)."""
        from core import lights as lt
        old_code_list = ["extra torches", "lanterns", "chandeliers",
                         "duplicate light fixtures", "floating light sources"]
        guards = lt.scene_light_guards()
        self.assertTrue(set(old_code_list) <= set(guards))
        self.assertGreater(len(guards), len(old_code_list))
        slot = {"pos": {"scene": ["abyss pocket, one wall torch only, the single light source"]},
                "neg": {"thematic_guards": [],
                        "extra": [", ".join(old_code_list)]},
                "claimed_subjects": []}
        problems = lt.slot_light_check(slot, set())
        self.assertTrue(any("одноисточниковая сцена без NEG-гардов" in p
                             for p in problems))

    def test_missing_scene_light_guards_loud(self):
        """F5/F1: пустые scene_light_guards в данных — громкий WARN, не
        тихий пропуск (проверка одноисточниковых сцен не отключается
        молча)."""
        from core import lights as lt
        with mock.patch.object(lt, "scene_light_guards", lambda: []):
            slot = {"pos": {"scene": ["abyss pocket, one wall torch only, the single light source"]},
                    "claimed_subjects": []}
            problems = lt.slot_light_check(slot, set())
        self.assertTrue(any("scene_light_guards отсутствуют" in p
                             for p in problems))

    def test_author_character_examples_clean(self):
        """Формулировки приказа — характер света без прибора: чисто."""
        from core import lights as lt
        for unit in ("warm amber side lighting", "cold cyan rim light",
                     "deep violet ambient illumination", "hard directional side light",
                     "cool moonlit wash", "underwater caustic reflections",
                     "high-contrast chiaroscuro", "colored atmospheric glow"):
            slot = {"pos": {"scene": [unit]}, "claimed_subjects": []}
            self.assertEqual(lt.slot_light_check(slot, set()), [],
                             f"пример приказа «{unit}» ложно помечен")


class TestABLayer(unittest.TestCase):
    """Слой сочетаемости A (сигнал/прикрытие) × B (поза из каталога) —
    advisory-прототип. Определения коридоров — исторические (poses.json)."""

    def test_historical_corridors_present(self):
        """Реальные коридоры каталога: A/B/A+B/SUPPORT/NICHE — не выдумка."""
        by = ab.poses_by_corridor()
        self.assertGreater(len(by.get("A", [])), 50)   # ~92
        self.assertGreater(len(by.get("B", [])), 50)   # ~97
        self.assertGreater(len(by.get("A+B", [])), 0)  # ~10
        self.assertGreater(len(by.get("SUPPORT", [])), 100)

    def test_pair_ok_when_pose_reinforces_signal(self):
        """Классика: A=прикрытие груди руками × B=Classic Handbra — пара
        держится, замечаний нет. Застёжки — корсет-шнуровка (коридор A)."""
        self.assertEqual(ab.pair_check("covering-hands", "PL248"), [])
        self.assertEqual(ab.pair_check("fabric-traces", "PL291"), [])
        self.assertEqual(ab.pair_check("underwear-fastening", "PL568"), [])

    def test_pair_problems_when_pose_is_random(self):
        """B — случайная поза (Neutral Stand, коридор NICHE) не усиливает
        A: слой обязан это сказать."""
        problems = ab.pair_check("covering-hands", "PL01")
        self.assertTrue(any("не поддерживает A" in p for p in problems))
        self.assertTrue(any("случайная поза" in p for p in problems))

    def test_invented_pose_id_rejected(self):
        """Выдуманный PL-id вместо реальной позы каталога — отказ."""
        problems = ab.pair_check("covering-hands", "PL999")
        self.assertTrue(any("не в каталоге" in p for p in problems))

    def test_camera_must_hold_the_carrier(self):
        """Камера обязана держать носитель A в кадре: face-filling против
        грудного A — замечание (урок P03 в слое A+B)."""
        problems = ab.pair_check(
            "covering-hands", "PL248",
            ["portrait, head and shoulders, face filling the frame"])
        self.assertTrue(any("не держит носитель" in p for p in problems))
        self.assertEqual(ab.pair_check("covering-hands", "PL248",
                                       ["rule of thirds, upper body shot"]), [])

    def test_regulation_levels(self):
        """Канон NIGHT SHIFT 2.0: B-subtle / B-balanced / B-dominant — сила
        B относительно A; старые имена (A-led/Balanced/B-led) — алиасы."""
        for reg in ab.REGULATIONS:
            self.assertEqual(ab.regulation_check(reg), [])
        for alias, canonical in ab.REGULATION_ALIASES.items():
            self.assertEqual(ab.regulation_check(alias), [])
            self.assertEqual(ab.normalize_regulation(alias), canonical)
        self.assertTrue(ab.regulation_check("C-led"))
        self.assertIsNone(ab.normalize_regulation("C-led"))

    def test_regulation_specs_concrete(self):
        """Уровни — понятная семантика композиции, не три случайных набора
        тегов: у каждого уровня конкретные обязательства action/camera."""
        for reg in ab.REGULATIONS:
            spec = ab.REGULATION_SPECS[reg]
            self.assertIn("name", spec)
            self.assertIn("meaning", spec)
            self.assertIn("action", spec)
            self.assertIn("camera", spec)
            self.assertIn("share", spec)
        self.assertIn("треть", ab.REGULATION_SPECS["B-subtle"]["share"])
        self.assertIn("половина", ab.REGULATION_SPECS["B-balanced"]["share"])
        self.assertIn("две трети", ab.REGULATION_SPECS["B-dominant"]["share"])

    def test_regulation_consistency(self):
        """Уровень — договор: B-subtle против крупной геометрии и
        B-dominant против макро-камеры — замечание композитору."""
        problems = ab.regulation_consistency(
            "B-subtle",
            ["straddle settle over the bench, spine arched"],
            ["upper body shot, waist up"])
        self.assertTrue(any("B-subtle" in p and "крупную геометрию" in p
                             for p in problems))
        problems = ab.regulation_consistency(
            "B-dominant", ["stride vault off the rail"],
            ["portrait, head and shoulders, face filling the frame"])
        self.assertTrue(any("B-dominant" in p and "макро" in p for p in problems))
        # согласованные пары — чисто; старое имя — тоже понимается
        self.assertEqual(ab.regulation_consistency(
            "B-balanced", ["one arm holding the wrap at the chest"],
            ["upper body shot"]), [])
        self.assertEqual(ab.regulation_consistency(
            "A-led", ["arms crossed, holding the sash"],
            ["upper body shot"]), [])

    def test_support_hint_advisory_only(self):
        """Слой — advisory: поддержка камеры/взгляка/мимики — подсказка
        композитору, не гейт партии."""
        hint = ab.support_hint("covering-hands")
        self.assertIn("взгляд", hint)
        self.assertIn("мимика", hint)
        self.assertEqual(ab.support_hint("no-such"), "")


# ================================================== EXPORT V2 → UI (NIGHT SHIFT 2.0)
class TestExportV2UI(unittest.TestCase):
    """Мост V2 → legacy-прилавок: метки таксономии не теряются при экспорте
    (жанры VOLT/NICHE/EXQUISITE/OC/EXP, рейтинги, поза/палитра/⚗)."""

    @staticmethod
    def _bridge(batch: str):
        import tools.export_v2_ui as ex
        return ex, *ex.build_bridge(batch)

    def test_t5_43_taxonomy_preserved(self):
        """Все 5 категорий жанров и точный спред рейтингов (28 R+ / 5 PG-13)
        доезжают из контракта в мост без потерь и смешения с целевым стилем."""
        _ex, text, expected = self._bridge("T5-43")
        from collections import Counter
        genres = Counter(e["genre"] for e in expected["slots"])
        ratings = Counter(e["rating"] for e in expected["slots"])
        self.assertEqual(dict(genres),
                         {"VOLT": 15, "NICHE": 4, "EXQUISITE": 2, "OC": 3, "EXP": 9})
        self.assertEqual(dict(ratings), {"R+": 28, "PG-13": 5})
        self.assertEqual(_ex.self_check(text), [])

    def test_t5_43_pose_palette_markers(self):
        """Поза PL-id и палитра каждого слота — в метe от концептов (источник
        истины), EXP-слоты несут ⚗; парсер прилавка это читает (мета V1)."""
        ex, text, expected = self._bridge("T5-43")
        con = json.loads((cb.BATCHES / "T5-43" / "contract.json")
                         .read_text(encoding="utf-8"))
        by_concept = {c["id"]: c for c in con["concepts"]}
        for e in expected["slots"]:
            rec = (by_concept[e["id"]].get("recipe") or {})
            self.assertEqual(e["pose"], rec.get("pose_ref"),
                             f"{e['id']}: поза моста ≠ рецепту концепта")
            self.assertEqual(e["palette"], by_concept[e["id"]].get("palette_id"),
                             f"{e['id']}: палитра моста ≠ концепту")
            self.assertEqual(e["experimental"], e["genre"] == "EXP",
                             f"{e['id']}: ⚗ только у EXP")
        exp_headers = ex.SLOT_HEADER_RE.findall(text)
        marked = sum(1 for h in exp_headers if h[3].strip())
        self.assertEqual(marked, 9, "⚗-метка не у всех 9 EXP")

    def test_display_name_normalized(self):
        """Вложенные скобки и «·» из character_name не ломают мету
        (мета делится по «·»: «Nier (OC CANON)» → «Nier», «новая-01 · …»
        → одна часть с «—»)."""
        from tools.export_v2_ui import _display_name
        self.assertEqual(_display_name("Nier (OC CANON)"), "Nier")
        self.assertEqual(_display_name("новая-01 · пилот батисферы"),
                         "новая-01 — пилот батисферы")

    def test_t5_42_beta_bridge_still_builds(self):
        """Замороженная партия (T5-42-beta) экспортируется расширенным
        мостом без правки контракта: мета дополнена, формат валиден."""
        ex, text, expected = self._bridge("T5-42-beta")
        self.assertEqual(ex.self_check(text), [])
        self.assertTrue(all(e["pose"] is None or e["pose"].startswith("PL")
                            for e in expected["slots"]))


# ================================================== T5-43 RELEASE (NIGHT SHIFT 2.0)
class TestT543Release(unittest.TestCase):
    """Подтверждение OC-тройки автором (2026-12-07): гейт снят, статус
    FINAL рендерится как выпущенная партия, генератор DRAFT под гарда."""

    def test_confirmed_trio_passes_policy(self):
        """author_directive на P22–P24 → validate_cast чист (гейт трио снят)."""
        contract = json.loads(
            (cb.BATCHES / "T5-43" / "contract.json").read_text(encoding="utf-8"))
        self.assertEqual(cp.validate_cast(contract["concepts"]), [])

    def test_builder_guard_refuses_confirmed_contract(self):
        """Генератор DRAFT отказывается пересобирать подтверждённый
        контракт — иначе он молча стёр бы author_directive и правки релиза."""
        mod = importlib.import_module("tools.build_t5_43")
        with self.assertRaises(SystemExit) as cm:
            mod.main()
        self.assertIn("ОТКАЗ", str(cm.exception))

    @staticmethod
    def _render_contract(status: str | None) -> tuple[dict, dict]:
        con = {
            "batch_id": "T-TEST", "title": "Тест", "mode": "CLOCK",
            "core_version": "test", "target_style": "R+ VOLT",
            "theme": {"name": "T", "axioms": ["a"], "anti": ["n"],
                      "echo_vocabulary": ["v"],
                      "theme_words": {"legal_as_object": ["x"], "never": ["y"]}},
            "hypothesis": "h", "expectations": ["e"],
            "slots": [{"id": "P01", "code_name": "test", "genre": "VOLT",
                       "character_name": "A", "claim": "PG-13",
                       "pos_text": "a,\nb,\nc,\nd", "neg_text": "x",
                       "advisory": {"advisory_band": "SFW", "score": 1}}],
        }
        if status:
            con["authoring_status"] = status
        gates = {"fail": [], "warn": [], "warn_budget": 60, "report": {
            "distinct_beats": 0, "beat_counts": {}, "carrier_families": 0,
            "carrier_family_counts": {}, "distinct_distances": 0,
            "distances": [], "distinct_angles": 0, "angles": [],
            "distinct_framings": 0, "framings": [], "affect_words": 0,
            "affect_counts": {},
            "boundary_hits": {"cell_at_max": 0, "family_at_max": 0}}}
        return con, gates

    def test_final_status_renders_released_tail(self):
        con, gates = self._render_contract(
            "FINAL — OC TRIO CONFIRMED (Nier/Liebe/Zia), 2026-12-07")
        md = cb.render_batch_md(con, gates)
        self.assertIn("партия выпущена", md)
        self.assertNotIn("ждёт решения автора", md)

    def test_draft_status_renders_awaiting_tail(self):
        con, gates = self._render_contract("DRAFT — AWAITING OC APPROVAL")
        md = cb.render_batch_md(con, gates)
        self.assertIn("ждёт решения автора", md)


# ================================================== T5-43 POST-FLIGHT (2026-12-07)
class TestT543PostFlightLimbConflict(unittest.TestCase):
    """Урок P14: конфликт архитектуры рук (скрещенные руки × ладони на
    поверхности) = лишние руки на рендере. Проверки — для БУДУЩИХ партий;
    замороженный T5-43 не пересматривается задним числом (приказ §4–§5)."""

    @staticmethod
    def _slot(*units_pairs: tuple[str, str]) -> dict:
        pos: dict[str, list[str]] = {}
        for field, u in units_pairs:
            pos.setdefault(field, []).append(u)
        return {"id": "PXX", "pos": pos}

    def test_p14_case_detected(self):
        """Дословная пара P14 (wardrobe crossed arms + weave/action palms
        flat) ловится линтом."""
        slot = self._slot(
            ("wardrobe", "cropped knit top, no bra beneath, covered nipples "
                         "by her own crossed arms"),
            ("weave", "forehead resting to the cool glass, eyes closed, both "
                      "palms flat on the pane, the map over the crossed arms"),
            ("action", "forehead to the cool pane, arms crossed beneath the "
                       "chest; palms flat to the glass"),
        )
        problems = pp.check_limb_pose_conflict(slot)
        self.assertTrue(any("P14" in p for p in problems))
        self.assertTrue(any("скрещенные руки" in p for p in problems))

    def test_coherent_palms_slot_ok(self):
        """Одно состояние рук (только ладони) — конфликта нет."""
        slot = self._slot(
            ("weave", "both palms flat on the glass, forehead to the pane"),
            ("wardrobe", "cropped top holding its own line above the waist"),
        )
        self.assertEqual(pp.check_limb_pose_conflict(slot), [])

    def test_p23_counted_limbs_exempt(self):
        """Считаемая архитектура конечностей (P23: six tar hands + distinct
        classes) — легальна, линт молчит."""
        slot = self._slot(
            ("weave", "rising out of the tar, both palms pressing the "
                      "surface's hold flat against the chest, six tar hands "
                      "arranged: two at the shoulders, two across the chest"),
            ("action", "the six hands holding the composition true; her four "
                       "lower tentacle-arms set wide, distinct from the hands"),
        )
        self.assertEqual(pp.check_limb_pose_conflict(slot), [])

    def test_frozen_t543_p14_stays_documented(self):
        """Замороженный P14 остаётся в партии как задокументированный урок:
        факт в prop-trace, не вход в пересборку."""
        contract = json.loads(
            (cb.BATCHES / "T5-43" / "contract.json").read_text(encoding="utf-8"))
        p14 = next(s for s in contract["slots"] if s["id"] == "P14")
        problems = pp.check_limb_pose_conflict(p14)
        self.assertEqual(len(problems), 1)  # ловится ровно один конфликт


class TestT543PostFlightPropTokens(unittest.TestCase):
    """Урок «колокольчик и расчёска»: голый токен семьи без составной формы
    в том же юните читается бытовым предметом."""

    def test_bare_bell_flagged(self):
        slot = {"id": "PXX", "pos": {
            "weave": ["the bell's light carrying the room's palette"]}}
        problems = pp.check_bare_prop_tokens(slot)
        self.assertTrue(any("bell" in p and "составной" in p for p in problems))

    def test_bare_comb_flagged(self):
        slot = {"id": "PXX", "pos": {
            "action": ["palm riding the comb's spine through the kelp rows"]}}
        problems = pp.check_bare_prop_tokens(slot)
        self.assertTrue(any("comb" in p for p in problems))

    def test_compound_forms_ok(self):
        """Составные носители (diving bell, bio-lume bell, shell-comb) в том
        же юните — легальны."""
        slot = {"id": "PXX", "pos": {
            "scene": ["diving bell interior, one warm amber glow"],
            "weave": ["behind the diving bell's porthole glass, palm on the pane"],
            "action": ["drawing the shell-comb through the drifting kelp rows"]}}
        self.assertEqual(pp.check_bare_prop_tokens(slot), [])

    def test_prop_guards_data_integrity(self):
        """Семьи prop_guards: у каждой есть compounds, mundane-чтение и
        NEG-гарды; bio-lume bell — легальная формула одиночного источника
        (single-light canon, P02/P22/P25/P32/P33)."""
        g = pp.prop_guards()
        self.assertIn("bell", g["families"])
        self.assertIn("comb", g["families"])
        for fam, spec in g["families"].items():
            self.assertTrue(spec["compounds"], fam)
            self.assertTrue(spec["neg_guards"], fam)
            self.assertTrue(spec["mundane"], fam)
        self.assertIn("bio-lume bell", g["families"]["bell"]["compounds"])

    def test_prop_guards_not_global(self):
        """Гарды условные, НЕ глобальные: без заявки они не попадают в NEG
        замороженных партий (base_units не тронуты)."""
        plain_neg = pp.assemble_neg({"base_units": [], "thematic_guards": []})
        for guard in ("handheld bell", "hairbrush", "handheld comb"):
            self.assertNotIn(guard, plain_neg)

    def test_frozen_t543_bare_token_map(self):
        """Доказанная карта T5-43 (prop-trace §1.2): ровно P02/P15 (bell) и
        P16 (comb) несут голые токены — фиксация расследования."""
        contract = json.loads(
            (cb.BATCHES / "T5-43" / "contract.json").read_text(encoding="utf-8"))
        flagged: dict[str, set[str]] = {}
        for s in contract["slots"]:
            for p in pp.check_bare_prop_tokens(s):
                fam = "bell" if "«bell»" in p else "comb"
                flagged.setdefault(fam, set()).add(s["id"])
        self.assertEqual(flagged.get("bell"), {"P02", "P15"})
        self.assertEqual(flagged.get("comb"), {"P16"})


if __name__ == "__main__":
    unittest.main()

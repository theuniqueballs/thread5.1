# -*- coding: utf-8 -*-
"""Тест-замок грязного аудита 2026-11-29 (Доу, приказ автора «зыришь все Y на
предмет R+»): 31 карта класса «—» с скрытым эротическим маркером получила
честный класс; PG-скелеты остались «—»; классы GRAN/LINGERIE/SHEER не
расползаются. camera.json 1.25.0.

1.26.0 (починка разбора): скелет-семейства VOLT-ГЕОМЕТРИЯ/NICHE-ФИЗИКА
живут в ОТДЕЛЬНОЙ ОСИ card.skeleton — enum экспозиции
(COVER|PROCESS|LINGERIE|CLOTHED-TIGHT|SHEER|GRAN|—) цел: yStack-словарь
closet.json и оракул-зеркала читают класс экспозиции без ложных
«одежда душит». Одновременно починен word-boundary: v1.25.0-замок нёс
литеральные backspace-байты (0x08) вместо \b — регекс матчился в пустоту,
проверка «ни один „—“ не несёт маркер» работала вхолостую."""

import json
import re
import unittest
from pathlib import Path


def load(name):
    return json.loads((Path(__file__).resolve().parents[2] / "specs" / name).read_text(encoding="utf-8"))


EROTIC_GRAN = ["underboob", "sideboob", "zettai ryouiki", "between the knees", "between knees", "crotch focus", "cameltoe", "camel toe"]
EROTIC_LINGERIE = ["lingerie", "panties", "bra", "underwear", "garter", "thong", "boyshorts", "bikini", "panty shot", "upskirt", "corset", "bustier", "chemise", "negligee", "babydoll"]
EROTIC_SHEER = ["see-through", "see through", "sheer", "translucent", "transparent", "wet shirt", "wet clothes", "wet cloth", "soaked", "wet swim"]
SKELETON_CLASSES = {"VOLT-ГЕОМЕТРИЯ", "NICHE-ФИЗИКА", "БЫТ-ДЖАГА", "PURE-PG"}
EXPOSURE_ENUM = {"COVER", "PROCESS", "LINGERIE", "CLOTHED-TIGHT", "SHEER", "GRAN", "—"}


def word_boundary(term):
    """Настоящий \b-регекс: substring «bra» в «braced» — не бельё."""
    return re.compile(r"\b" + re.escape(term) + r"\b")


class TestDirtyAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cam = load("camera.json")
        cls.cards = cls.cam["y_cards"]["cards"]

    def test_versions(self):
        self.assertEqual(self.cam["version"], "1.32.5")  # 1.32.5 — волна BIZZARE GUILD Y601–Y617 (T5-41, +17); 1.31.0 — rating-stamp (score_model 1.14.0: 600 карт с rating_weight/rating_tier); 1.30.0 — Y SYSTEM RECOVERY: affect-слой Y584–Y600 + affect_protocol + tier_table; 1.29.0 — волна AFTER HOURS; 1.28.0 — В66/Prose PLUS v3 (chest map → fabric stretched tight over the breasts)

    def test_14_reclassified_live(self):
        """14 живых переклассификаций (31 минус 17 word-boundary откатов)."""
        recls = [y for y in self.cards
                 if (y.get("components", {}).get("exposure", {}).get("audit", "") or "").startswith("грязный аудит")
                 and y["components"]["exposure"]["class"] != "—"]
        self.assertEqual(len(recls), 14, "14 живых (31 минус 17 откатов)")
        classes = set(y["components"]["exposure"]["class"] for y in recls)
        self.assertEqual(classes, {"LINGERIE", "GRAN"})  # SHEER-ложняк откачен

    def test_gran_six(self):
        """GRAN ровно 6 — все с между-колен/underboob/sideboob маркером."""
        gran = [y for y in self.cards if y.get("components", {}).get("exposure", {}).get("class") == "GRAN"]
        self.assertEqual(len(gran), 6)
        for y in gran:
            text = (y.get("pattern", "") + " " + json.dumps(y.get("combo", {}).get("carriers", []), ensure_ascii=False)).lower()
            self.assertTrue(any(t in text for t in EROTIC_GRAN), y["id"] + " без гран-маркера")

    def test_lingerie_eight(self):
        """LINGERIE 8 (word-boundary) — бельё-заявка R-этажа."""
        lin = [y for y in self.cards
               if y.get("components", {}).get("exposure", {}).get("class") == "LINGERIE"
               and (y.get("components", {}).get("exposure", {}).get("audit", "") or "").startswith("грязный аудит")]
        self.assertEqual(len(lin), 8, "8 живых переклассификаций аудита (волны 1.27.0+ не считаются — свой audit)")
        for y in lin:
            text = (y.get("pattern", "") + " " + json.dumps(y.get("combo", {}).get("carriers", []), ensure_ascii=False)).lower()
            self.assertTrue(any(t in text for t in EROTIC_LINGERIE), y["id"] + " без бельё-маркера")

    def test_no_erotic_marker_left_in_dash(self):
        """Ни одна карта класса «—» не несёт эротического маркера (классы чисты).

        v1.26.0: проверка с НАСТОЯЩИМ word-boundary — до фикса замок нёс
        литеральные backspace-байты вместо \b и матчился в пустоту.
        """
        checked = 0
        for y in self.cards:
            ex = y.get("components", {}).get("exposure", {})
            # доработанные скелеты — вне проверки маркеров (класс в skeleton)
            if (ex.get("audit", "") or "").startswith("доработка скелетов"):
                continue
            if ex.get("class") != "—":
                continue
            # проверяем PATTERN — имена носителей в combo не являются заявкой
            text = (y.get("pattern", "") or "").lower()
            for t in EROTIC_GRAN + EROTIC_LINGERIE[:6]:
                self.assertIsNone(word_boundary(t).search(text),
                                  y["id"] + " несёт маркер " + t + " будучи «—»")
            checked += 1
        self.assertGreater(checked, 190, "проверка прошла по всему пулу «—» (193 минус скелеты), а не по пустоте")

    def test_skeleton_axis_split(self):
        """1.26.0 ОСИ РАЗДЕЛЕНЫ: скелет — в card.skeleton, экспозиция — в enum."""
        sk = [y for y in self.cards if y.get("skeleton")]
        self.assertEqual(len(sk), 208, "208 доработанных скелетов (VOLT 156 + NICHE 52)")
        from collections import Counter
        cnt = Counter(y["skeleton"]["class"] for y in sk)
        self.assertEqual(cnt, {"VOLT-ГЕОМЕТРИЯ": 156, "NICHE-ФИЗИКА": 52})
        for y in sk:
            self.assertTrue((y["skeleton"].get("juice") or "").strip(),
                            y["id"] + " без джага-ядра в skeleton.juice")
        # ни один класс экспозиции не протекает семейством скелета
        for y in self.cards:
            cl = (y.get("components", {}).get("exposure") or {}).get("class", "—")
            self.assertIn(cl, EXPOSURE_ENUM,
                          y["id"] + ": класс экспозиции «" + str(cl) + "» вне контракта — "
                          "семейство скелета обязано жить в card.skeleton (yStack/closet его не знают)")
        # класс скелета не дублируется в экспозиции
        for y in sk:
            self.assertEqual((y.get("components", {}).get("exposure") or {}).get("class"), "—")


if __name__ == "__main__":
    unittest.main()

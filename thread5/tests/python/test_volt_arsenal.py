# -*- coding: utf-8 -*-
"""Тест-замок волны «VOLT-АРСЕНАЛ» Y560–Y583 (camera.json 1.27.0).

Приказ автора 2026-11-29 (дословно): «Продолжай осваивать арсенал наглых
lewd тегов, развивай VOLT, позы, камеры, комбо, сочленение с дрессером,
юри и прочее - что может понадобиться потом в сборке. Сделай так чтобы
всё сука работало как будто ты дышишь - настолько просто».

Проверяется:
1. Волна: 24 modern-карты Y560–Y583, LAB-траст, коридоры A/B.
2. ДАНБООРУ-FIRST (В61): каждый паттерн соло-карты несёт ≥2 литеральных
   носителя из словаря carrierTruth; юри — ≥1 pair-токен + ≥1 носитель.
3. В64 литералистика: в паттернах нет техника-слов-предметов
   (camera/lens/brush/...) — кроме канонического носителя
   «camera between her knees» (Закон 2).
4. Комбо-блок (сочленение с дрессером): поля полные, теги ⊆ словарь-48
   (≤6), полки closet реальные и держат класс экспозиции карты,
   камерный кластер валиден, носители CR- из библиотеки и вплетены в
   паттерн вербатимом, сок ≤200, протокол непустой.
5. Каналы В63 разведены: волна покрывает ≥8 разных каналов шпаргалки
   arsenal.danbooru_lewd (rating-techniques 1.11.0).
6. Юри-пары Y580–Y583: garment_pair на каждой, 2girls в паттерне,
   pair-геометрия (В46.1); квота партии — В49 (закон, не реестр).
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SPEC = ROOT / "specs"


def load(name):
    return json.loads((SPEC / name).read_text(encoding="utf-8"))


WAVE_SOLO = [f"Y{i}" for i in range(560, 580)]
WAVE_YURI = [f"Y{i}" for i in range(580, 584)]
WAVE = WAVE_SOLO + WAVE_YURI

META_WORDS = ["camera", "lens", "brush", "film", "photograph", "canvas",
              "easel", "vignette", "frame"]
CANONICAL_CAMERA = "camera between her knees"


def distinctive(text):
    stop = {"the", "a", "an", "of", "and", "to", "in", "at", "on", "her", "his",
            "with", "its", "is", "are", "she", "one", "both", "up", "out", "off"}
    words = re.findall(r"[a-z']+", (text or "").lower())
    return [w for w in words if len(w) >= 4 and w not in stop]


class TestVoltArsenalSpec(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cam = load("camera.json")
        cls.cards = {c["id"]: c for c in cls.cam["y_cards"]["cards"]}
        cls.gates = load("gates.json")
        cls.carriers = load("carriers.json")
        cls.closet = load("closet.json")
        cls.dresser = load("dresser.json")
        cls.rt = load("rating-techniques.json")
        cls.carrier_tokens = {c["token"] for c in cls.gates["carrierTruth"]["carriers"]}
        cls.lib = {c["id"]: c for lst in cls.carriers["classes"].values() for c in lst}
        cls.vocab = set(cls.dresser["y_stack"]["combo_book"]["tag_vocab"])

    def test_versions(self):
        self.assertEqual(self.cam["version"], "1.32.5")  # 1.32.5 — волна BIZZARE GUILD Y601–Y617 (T5-41, +17) + правки гейтов; 1.31.0 — rating-stamp (score_model 1.14.0: 600 карт с rating_weight/rating_tier); 1.30.0 — Y SYSTEM RECOVERY: affect-слой Y584–Y600 + affect_protocol + tier_table; 1.29.0 — волна AFTER HOURS
        self.assertIn("1.28.0", self.cam["y_cards"]["law"])  # 1.28.0 — В66 паттерн-закон
        self.assertIn("1.32.5", json.dumps(self.cam["changelog"][0]))  # 1.29.0 — волна AFTER HOURS (голова changelog = текущая версия; 1.28.0 — В66 строкой ниже)
        self.assertEqual(len(self.cam["y_cards"]["cards"]), 617)  # 559 + волна VOLT-АРСЕНАЛ 24 (Y560–Y583) + волна AFTER HOURS 17 (Y584–Y600, 1.29.0)

    def test_wave_exists_and_lab(self):
        for yid in WAVE:
            self.assertIn(yid, self.cards, yid)
            c = self.cards[yid]
            self.assertEqual(c.get("era"), "modern")
            self.assertIn(c.get("corridor"), ("A", "B"), yid)
            self.assertIn("LAB", c["trust"], yid + " — волна входит LAB до рендера")
            self.assertIn("VOLT-АРСЕНАЛ", c["trust"] + c["verdict"] + json.dumps(c.get("combo", {}), ensure_ascii=False))
            self.assertTrue(c.get("built_from"), yid + " без built_from")
            self.assertIn("CARRIER_LIBRARY", c["built_from"], yid)

    def test_danbooru_first_solo(self):
        """В61: ≥2 литеральных носителя в паттерне каждой соло-карты."""
        for yid in WAVE_SOLO:
            pat = (self.cards[yid]["pattern"] or "").lower()
            hits = [t for t in self.carrier_tokens if t in pat]
            self.assertGreaterEqual(len(hits), 2,
                                    f"{yid}: литеральных носителей {len(hits)} < 2 — {hits}")

    def test_danbooru_first_yuri(self):
        """Юри: 2girls + ≥1 носитель (pairContact живёт контакт-геометрией)."""
        for yid in WAVE_YURI:
            pat = (self.cards[yid]["pattern"] or "").lower()
            self.assertIn("2girls", pat, yid)
            hits = [t for t in self.carrier_tokens if t in pat]
            self.assertGreaterEqual(len(hits), 1,
                                    f"{yid}: ни одного литерального носителя — {hits}")

    def test_no_meta_words_v64(self):
        """В64: техника-слова-предметы вне закона, кроме Закона 2-якоря."""
        for yid in WAVE:
            pat = self.cards[yid]["pattern"]
            low = pat.lower()
            if CANONICAL_CAMERA in low:
                low = low.replace(CANONICAL_CAMERA, "")
            for w in META_WORDS:
                self.assertIsNone(re.search(r"\b" + w + r"\b", low),
                                  f"{yid}: техника-слово «{w}» в паттерне (В64)")

    def test_combo_blocks_full(self):
        """Сочленение с дрессером: полный комбо-блок в словаре волны."""
        for yid in WAVE:
            combo = self.cards[yid].get("combo")
            self.assertIsNotNone(combo, yid + " без combo-блока")
            for field in ("born", "carriers", "mech_groups", "camera", "distance",
                          "pose_coverage", "tags", "repeats", "closet", "juice", "protocol"):
                self.assertIn(field, combo, f"{yid}.{field}")
            self.assertIn(combo["pose_coverage"], ("easy", "strained", "hard"))
            self.assertIn(combo["repeats"], ("core", "rare"))
            dd = combo["distance"].lstrip("D").rstrip("+")
            self.assertTrue(dd.isdigit() and 1 <= int(dd) <= 8, f"{yid} дистанция")
            self.assertLessEqual(len(combo["juice"]), 200, yid + " сок > 200")
            self.assertTrue(combo["protocol"], yid + " пустой протокол")
            self.assertLessEqual(len(combo["tags"]), 6, yid + " тегов > 6")
            for t in combo["tags"]:
                self.assertIn(t, self.vocab, f"{yid}: тег «{t}» вне словаря-48")
            valid = {"CAM01_front", "CAM02_three_quarter", "CAM03_from_below",
                     "CAM04_from_above", "CAM05_close", "CAM06_side",
                     "CAM07_wide_env", "CAM08_back_to_camera", "CAM10_macro",
                     "CAM11_mirror_reflection", "CAM12_aerial", "CAM13_insert"}
            self.assertIn(combo["camera"], valid, yid + " кластер?")

    def test_closet_stacks_class(self):
        """Полки держат класс экспозиции карты (закон yStack)."""
        exposure_of = {}
        for sh in self.closet["shelves"].values():
            for it in sh["items"]:
                exposure_of[it["code"]] = set(it.get("exposure", []))
        for yid in WAVE:
            combo = self.cards[yid]["combo"]
            ex = (self.cards[yid].get("components", {}).get("exposure") or {}).get("class", "—")
            holding = [code for code in combo["closet"]
                       if code in exposure_of and ex in exposure_of[code]]
            for code in combo["closet"]:
                self.assertIn(code, exposure_of, f"{yid}: полки {code} нет в closet")
            self.assertTrue(not combo["closet"] or holding,
                            f"{yid}: ни одна полка не держит класс {ex} (yStack: ≥1 носитель, партнёр-слои легальны)")

    def test_carriers_woven_verbatim(self):
        """CR-носители реальны и вплетены в паттерн (≥2 значимых слова)."""
        for yid in WAVE:
            pat = (self.cards[yid]["pattern"] + " " + self.cards[yid]["verdict"]).lower()
            cr_ids = re.findall(r"CR-[A-Z]+\d+", self.cards[yid]["built_from"])
            self.assertGreaterEqual(len(cr_ids), 2, f"{yid}: ≥2 носителя на карту")
            for cid in cr_ids:
                self.assertIn(cid, self.lib, f"{yid}: {cid} нет в carriers.json")
                words = distinctive(self.lib[cid]["carrier"])
                hits = sum(1 for w in words if w in pat)
                self.assertGreaterEqual(hits, min(2, len(words)),
                                        f"{yid}: носитель {cid} вплетён слабо ({hits}/{len(words)})")

    def test_channels_breadth(self):
        """В63: волна покрывает ≥8 каналов шпаргалки danbooru_lewd."""
        sheet = self.rt["arsenal_law"].get("danbooru_lewd")
        self.assertIsNotNone(sheet, "rating-techniques без arsenal.danbooru_lewd")
        self.assertEqual(self.rt["version"], "1.12.0")
        covered = set()
        blob = " ".join((self.cards[y]["pattern"] or "") for y in WAVE).lower()
        for key, ch in sheet["channels"].items():
            if any(t.lower() in blob for t in ch["tokens"]):
                covered.add(key)
        self.assertGreaterEqual(len(covered), 8,
                                f"каналов покрыто {len(covered)} < 8: {sorted(covered)}")
        # каждая карта шпаргалки существует
        for ch in sheet["channels"].values():
            for yid in ch.get("wave", []):
                self.assertIn(yid, self.cards, f"шпаргалка ссылается на несуществующую {yid}")

    def test_yuri_pairs(self):
        """Юри-пары: garment_pair, pair-геометрия, квота — законом В49."""
        self.assertEqual(len(WAVE_YURI), 4)
        for yid in WAVE_YURI:
            c = self.cards[yid]
            self.assertIn("garment_pair", c, yid + " без garment_pair (В46)")
            self.assertIn("2girls", c["pattern"].lower(), yid)
        # 2girls не протёк в соло-карты
        for yid in WAVE_SOLO:
            self.assertNotIn("2girls", (self.cards[yid]["pattern"] or "").lower(),
                             yid + ": соло-карта несёт 2girls")

    def test_skeleton_axis_untouched(self):
        """Волна не тащит skeleton-ось (это ось legacy-скелетов 1.26.0)."""
        for yid in WAVE:
            self.assertNotIn("skeleton", self.cards[yid],
                             yid + ": modern-карта без skeleton-поля")


if __name__ == "__main__":
    unittest.main()

"""tests/test_cast_cards_2026_12_17.py — Character Memory / OC Canon.

Директива ILON §4 (2026-12-17): нормальная система персонажей со
структурированными карточками. Разделение слоёв без дублирования:
OC CANON (ядро) / CHARACTER MEMORY (рабочая) / APPEARANCE LOCKS (машина)
/ RELATIONSHIPS (структура) / SPECIES (реестр).

Закрепляет:
  1. locks тройки T5-53 (ash/hana/lua) — дословно из канона, полные;
  2. карточки data/cast/character-cards.json — производный реестр:
     источник истины один (characters.json + locks + species);
  3. карточка Hana несёт species R37 и локи; новых OC не создаётся;
  4. rebuild идемпотентен.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import characters as cc                  # noqa: E402
from core import species as sp                     # noqa: E402

CARDS = ROOT / "data" / "cast" / "character-cards.json"


class TestTrioLocks(unittest.TestCase):
    """Тройка T5-53 (Pray Ash / Tar Hands Hana / Dirty Whore Lua)."""

    def test_trio_has_full_locks(self):
        for cid in ("ash", "hana", "lua"):
            self.assertTrue(cc.has_full_locks(cid),
                            f"{cid}: тройка T5-53 без полных locks")

    def test_hana_locks_match_canon(self):
        lk = cc.appearance_locks("hana")
        ids = lk["identity_units"]
        self.assertIn("wine-red eyes with heart-shaped pupils", ids)
        self.assertIn("small curved satin-black horns", ids)
        self.assertIn("slim spade-tail with one chipped tip, the spade-tip "
                      "wine-red", ids)
        self.assertIn("tiny bat-wing frags at the small of the back",
                      lk["body_units"])
        self.assertIn("tall curvy build, heavy soft breasts",
                      lk["body_units"])

    def test_ash_veil_law(self):
        lk = cc.appearance_locks("ash")
        self.assertIn("thin white veil covering the whole face except the "
                      "mouth", lk["identity_units"])
        self.assertIn("very long ivory-white hair, not platinum, not "
                      "silver, ivory", lk["identity_units"])
        # вейл-гарды: глаза не видны/не описываются без приказа автора
        guards = " ".join(lk["neg_guards"])
        self.assertIn("eyes visible through veil", guards)
        self.assertIn("transparent veil", guards)

    def test_lua_marks(self):
        lk = cc.appearance_locks("lua")
        self.assertIn("curved ram-like horns", lk["identity_units"])
        self.assertIn("thin serpentine tail", lk["identity_units"])
        self.assertIn("small beauty mark on the right cheek",
                      lk["identity_units"])

    def test_hana_species_from_canon(self):
        self.assertEqual(sp.character_species("hana")["id"], "R37")


class TestCastCards(unittest.TestCase):
    """Карточки — производный реестр с одним источником истины."""

    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(CARDS.read_text(encoding="utf-8"))
        cls.by_id = {c["id"]: c for c in cls.d["characters"]}

    def test_counts(self):
        self.assertEqual(cls_counts := self.d["counts"]["total"], 113)
        self.assertEqual(self.d["counts"]["kinds"]["OC"], 34)
        self.assertEqual(self.d["counts"]["with_species"], 60)
        # 20 с 2026-12-22: +локи тройки T5-58 Luvv/Doe/Rue — пакет
        # SUBLIMINAL §3 автора (прецедент: локи Sol 2026-12-18, тройка
        # T5-54 — «17 с 2026-12-18: локи Sol добавлены директивой ILON»);
        # регистрация локов тройки по директиве брифа — штатный механизм
        self.assertEqual(self.d["counts"]["with_full_locks"], 20)
        # новые OC не создаются (директива §4: «существующие каноны
        # сохранить. Не создавать новых OC без прямого указания автора»)
        self.assertEqual(self.d["source"]["core"],
                         "data/characters.json (единая точка истины: OC "
                         "CANON + MEMORY + RELATIONSHIONS)")

    def test_hana_card_layers(self):
        h = self.by_id["hana"]
        self.assertEqual(h["species"]["id"], "R37")
        self.assertEqual(h["species"]["name"], "Succubus-kin")
        self.assertTrue(h["locks"]["full"])
        self.assertGreater(h["locks"]["identity_units"], 3)
        self.assertIn("T5-42", h["memory"]["batches"])
        self.assertIn("heart-shaped pupils",
                      " ".join(h["appearance"]["signature_marks"]))

    def test_ash_card_species_none_is_honest(self):
        a = self.by_id["ash"]
        self.assertIsNone(a["species"])  # канон без расы — человек: честно

    def test_all_cards_have_required_fields(self):
        for c in self.d["characters"]:
            for field in ("id", "name", "kind", "status", "species",
                           "appearance", "locks", "relations", "memory",
                           "one_line"):
                self.assertIn(field, c, f"{c['id']} без поля {field}")

    def test_rebuild_idempotent(self):
        """Rebuild идемпотентен и БЕЗ сайд-эффектов на репо (гигиена D3,
        аудит 2026-12-21 §6): прежняя версия запускала builder НА
        производственном файле — на устаревшем реестре первый прогон
        сьюта давал FAIL и мутировал data/cast/character-cards.json прямо
        в тесте (детектор D3 с побочным эффектом, «git status чист» после
        прогонов обманывался). Теперь builder пишет во временный путь
        (OUT сборщика подменяется в процессе, сам tools/build_cast_cards.py
        не меняется — дефолтное поведение байт-в-байт), а закоммиченный
        реестр обязан байт-в-байт равняться его выводу: сравнение контента
        сохранено и усилено (весь файл, не только characters) — детектор
        отставания реестра стал детерминированным (ловит на КАЖДОМ
        прогоне, не только на первом после checkout)."""
        import io
        import tempfile
        from contextlib import redirect_stdout

        import tools.build_cast_cards as bcc

        committed = CARDS.read_bytes()
        with tempfile.TemporaryDirectory() as td:
            tmp_out = Path(td) / "character-cards.json"
            orig_out = bcc.OUT
            bcc.OUT = tmp_out
            try:
                with redirect_stdout(io.StringIO()):
                    rc = bcc.main()
            finally:
                bcc.OUT = orig_out
            self.assertEqual(rc, 0)
            self.assertEqual(
                tmp_out.read_bytes(), committed,
                "закоммиченный cast-cards-реестр отстал от вывода "
                "builder'а — перегенерировать: python3 "
                "tools/build_cast_cards.py (реестр ПРОИЗВОДНЫЙ)")
        # тест не оставляет следов в репо: производственный файл
        # байт-в-байт после прогона
        self.assertEqual(CARDS.read_bytes(), committed)


if __name__ == "__main__":
    unittest.main()

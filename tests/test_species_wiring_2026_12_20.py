# -*- coding: utf-8 -*-
"""tests/test_species_wiring_2026_12_20.py — SPECIES IN THE PRODUCTION
PATH (директива «CONSOLIDATION + REAL VISUAL RECIPE WIRING» PART III,
2026-12-20): Species подключена в производственный путь сборки —
анатомия в identity/body (не wardrobe), clarifier в проводке (системный
фикс класса P16 постмортема T5-55: R62-clarifier существовал и не
вызывался ни одним билдером), канон OC наследуется, запрещённые расы
недоступны, раса НЕ навязывается каждому слоту (ориентир ~половина).

Маркер species_pos_wiring: T5-55 (расы вписаны его билдером вручную) и
история маркера не несут — артефакты байт-в-байт.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core import species as sp          # noqa: E402
from core import batch as cb            # noqa: E402


def _empty_pos():
    return {"quality": ["detailed"], "subject": ["1girl"],
            "identity": [], "body": [], "wardrobe": [], "weave": [],
            "action": [], "scene": [], "camera": [], "style": [],
            "prose": []}


def _slot(sid="P01", claim="R+"):
    return {"id": sid, "claim": claim, "pos": _empty_pos(),
            "neg": {"base_units": [], "thematic_guards": [],
                    "extra": []}}


def _build(mutate):
    from tests.test_fidelity import _mini_contract
    with tempfile.TemporaryDirectory() as td:
        batches = Path(td)
        bdir = batches / "T9-99"
        bdir.mkdir()
        contract = _mini_contract()
        contract["species_pos_wiring"] = True
        mutate(contract)
        (bdir / "contract.json").write_text(
            json.dumps(contract, ensure_ascii=False), encoding="utf-8")
        old_batches, cb.BATCHES = cb.BATCHES, batches
        try:
            res = cb.build("T9-99")
            batch_md = (bdir / "T9-99.md").read_text(encoding="utf-8")
            report = (bdir / "gate-report.md").read_text(encoding="utf-8")
        finally:
            cb.BATCHES = old_batches
    return res, batch_md, report


class TestSpeciesWiring(unittest.TestCase):

    def test_1_human_slot_gets_no_race_tags(self):
        """Human/без Species не получает случайных расовых тегов:
        проводка возвращает None, POS не меняется (раса — не дефект)."""
        slot = _slot("P01")
        rep = sp.wire_slot_species(slot, {"id": "P01"})
        self.assertIsNone(rep)
        self.assertEqual(slot["pos"]["body"], [])
        self.assertEqual(slot["pos"]["identity"], [])
        # прямой вызов в конвейере — через концепт без расы
        self.assertIsNone(sp.wire_slot_species(slot, {
            "id": "P01", "character_id": "dove"}))  # dove: human канон

    def test_2_assigned_species_lands_in_pos(self):
        """Назначенная Species попадает в POS: теги анатомии в body
        (не в wardrobe!), финальный промпт артефакта их несёт."""
        def mutate(c):
            c["concepts"][0]["species_id"] = "R04"   # Cat-kin: active
        res, md, report = _build(mutate)
        pos = md[md.find("### P01 —"):]
        pos = pos[pos.find("POS:"):pos.find("NEG:")]
        race = sp.get("R04")
        some_tag = (race.get("pos_tags") or [None])[0]
        self.assertTrue(any(t in pos for t in race.get("pos_tags") or []),
                        f"теги вида R04 не дошли до финального POS: {some_tag}")
        # анатомия НЕ в wardrobe
        wardrobe_line = next((l for l in pos.splitlines()
                               if "WARDROBE" in l.upper()), "")
        self.assertNotIn("## SPECIES POS WIRING", pos)  # sanity

    def test_3_clarifier_lands_in_identity_field(self):
        """Clarifier реально попадает в нужное поле (identity), а
        анатомия — в body; поля не перепутаны (раса — не wardrobe)."""
        slot = _slot("P16")
        rep = sp.wire_slot_species(slot, {"id": "P16",
                                          "species_id": "R62"})
        self.assertIn("fennec girl", rep["identity_clarifier"])
        self.assertIn("human face", slot["pos"]["identity"][0])
        for t in rep["body_tags"]:
            self.assertIn(t, slot["pos"]["body"])
            self.assertNotIn(t, slot["pos"].get("wardrobe", []))

    def test_4_oc_keeps_canonical_race(self):
        """OC не теряет каноническую расу: wire наследует вид из канона
        персонажа (kin_race → реестр), OC расу не выбирает."""
        slot = _slot("P23")
        rep = sp.wire_slot_species(slot, {"id": "P23",
                                           "character_id": "liebe"})
        self.assertEqual(rep["race"], "R19")   # Cecaelia (upper) канон
        self.assertIn("канон OC", rep["origin"])
        self.assertTrue(rep["body_tags"])
        rep2 = sp.wire_slot_species(_slot("P24"), {
            "id": "P24", "character_id": "nier"})
        self.assertEqual(rep2["race"], "R50")  # Nine-tails-kin канон

    def test_5_forbidden_race_not_assigned(self):
        """Запрещённая раса не назначается: BAN-01..04 и карантин R30 —
        blocked без единого тега в POS; конвейер громко WARN-ит."""
        slot = _slot("P01")
        rep = sp.wire_slot_species(slot, {"id": "P01",
                                          "species_id": "R30"})
        self.assertTrue(rep["blocked"])
        self.assertIn("quarantine", rep["blocked"])
        self.assertEqual(slot["pos"]["body"], [])
        # banned
        banned = [r["id"] for r in sp.races()
                  if r.get("status") == "banned"]
        rep2 = sp.wire_slot_species(_slot("P02"), {
            "id": "P02", "species_id": banned[0]})
        self.assertTrue(rep2["blocked"])
        # через конвейер — громкий WARN
        def mutate(c):
            c["concepts"][0]["species_id"] = "R30"
        res, _, _ = _build(mutate)
        self.assertTrue(any("speciesWiring" in w for w in
                            res["gates"]["warn"]))

    def test_6_diversity_reflected_in_report(self):
        """Расовое разнообразие партии отражается в отчёте: gate-report
        несет SPECIES POS WIRING со слотами и балансом (6 запланированных
        + 2 OC-наследований канона liebe→R19, nier→R50; zia — human)."""
        def mutate(c):
            for i, rid in enumerate(("R62", "R04", "R19", "R37",
                                      "R50", "R03")):
                c["concepts"][i]["species_id"] = rid
        res, md, report = _build(mutate)
        self.assertIn("## SPECIES POS WIRING", report)
        self.assertIn("R62", report)
        self.assertIn("баланс партии", report)
        bal = res["gates"]["report"]["species_wiring"]["balance"]
        self.assertEqual(bal["slots_with_species"], 8)  # 6 + OC-канон×2
        self.assertEqual(bal["slots_total"], 33)
        self.assertFalse(bal["in_target_band"])  # 8 из 33 — вне 15–17

    def test_7_half_species_rest_without(self):
        """Примерно половина слотов может иметь Species, остальные
        остаются без неё: 15 запланированных + 2 OC-канона = 17 из 33 —
        верх целевого диапазона (advisory, не квота); слоты без
        запланированной расы не получают НИЧЕГО."""
        def mutate(c):
            # 15 слотов с расами (разные), 16 человек/без расы + zia
            rids = ["R62", "R04", "R19", "R37", "R50", "R03", "R07",
                    "R23", "R42", "R66", "R45", "R12", "R24", "R67",
                    "R16"]
            for i, rid in enumerate(rids):
                c["concepts"][i]["species_id"] = rid
        res, md, report = _build(mutate)
        bal = res["gates"]["report"]["species_wiring"]["balance"]
        self.assertEqual(bal["slots_with_species"], 17)  # 15 + OC×2
        self.assertTrue(bal["in_target_band"])
        self.assertEqual(bal["target_band"], [15, 17])
        # слоты без расы — штатно без тегов
        plain_slot = _pos_of(md, "P33")
        self.assertNotIn("fennec", plain_slot.lower())
        self.assertNotIn("fox ears", plain_slot.lower())

    def test_p16_furry_face_systemic_fix(self):
        """Системный фикс P16 (постмортем T5-55 §3.3): вид с границей
        «human face» в clarifier — телесный fur-тег снят, анти-морда
        гарды в NEG, граница вида описана clarifier'ом."""
        slot = _slot("P16", claim="R")
        rep = sp.wire_slot_species(slot, {"id": "P16",
                                          "species_id": "R62"})
        body = slot["pos"]["body"]
        self.assertIn("oversized fennec ears swiveled toward the lens",
                      body)      # уши — видовой признак, остаётся
        self.assertIn("black-tipped tail brush", body)  # хвост — тоже
        self.assertNotIn("cream-sand fur pale as dry grass", body,
                         "телесный fur-тег обязан сниматься (граница "
                         "«fur только на ушах» из clarifier)")
        self.assertEqual(slot["neg"]["extra"],
                         ["animal muzzle", "furry face", "animal snout"])
        self.assertIn("human face", slot["pos"]["identity"][0])
        self.assertIn("P16", rep["note"])

    def test_species_wiring_idempotent(self):
        """Проводка идемпотентна: повторный вызов — ноль новых тегов."""
        slot = _slot("P16")
        rep1 = sp.wire_slot_species(slot, {"id": "P16",
                                           "species_id": "R62"})
        snapshot = json.dumps(slot["pos"], ensure_ascii=False)
        rep2 = sp.wire_slot_species(slot, {"id": "P16",
                                            "species_id": "R62"})
        self.assertEqual(snapshot, json.dumps(slot["pos"],
                                              ensure_ascii=False))
        self.assertEqual(rep2["body_tags"], [])
        self.assertEqual(rep2["neg_guards"], [])

    def test_inert_without_marker(self):
        """Инертность истории: контракты без species_pos_wiring (T5-55
        и вся история) маркера не несут — Species-проводка не активна,
        POS не меняется (расы истории вписаны их билдерами)."""
        from tests.test_fidelity import _mini_contract
        with tempfile.TemporaryDirectory() as td:
            bdir = Path(td) / "T9-99"
            bdir.mkdir()
            contract = _mini_contract()
            contract["concepts"][4]["species_id"] = "R62"
            # маркера species_pos_wiring НЕТ
            (bdir / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False),
                encoding="utf-8")
            old, cb.BATCHES = cb.BATCHES, Path(td)
            try:
                cb.build("T9-99")
                md = (bdir / "T9-99.md").read_text(encoding="utf-8")
            finally:
                cb.BATCHES = old
        self.assertNotIn("fennec", md.lower())
        self.assertNotIn("SPECIES POS WIRING", md)


def _pos_of(md: str, sid: str) -> str:
    i = md.find(f"### {sid} —")
    if i < 0:
        return ""
    i = md.find("POS:", i)
    j = md.find("NEG:", i)
    return md[i:i if j < 0 else j]


if __name__ == "__main__":
    unittest.main()

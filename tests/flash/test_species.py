#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_species.py — Species (кины) в планировании FLASH.

Чек-лист директивы Species RESTORATION:
  - целостность всех 74 записей и законы фонда (BAN-квота, карантин R30);
  - доступность active/gold и исключение banned/quarantine из планирования;
  - корректное наследование kin_race у OC (канон — единая точка истины);
  - обнаружение конфликта плановой расы с OC-каноном (canon-first, H3.1);
  - видовая анатомия — identity/body-пакет ≤4 тегов, clarifier, NEG-гарды
    границы «human face» из данных clarifier;
  - отсутствие обязательного Species у human/plain-слотов (штатный случай);
  - отсутствие регрессий существующего FLASH (батчи полки без токенов).
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import species as sp  # noqa: E402

BATCHES = ROOT / "batches"
REAL_BATCHES = [p for p in sorted(BATCHES.glob("FLASH-*.md")) if "PROVENANCE" not in p.name]


class TestRegistryIntegrity(unittest.TestCase):
    """§6: целостность всех 74 записей."""

    def test_fund_74_unique_ids(self):
        races = sp.races()
        self.assertEqual(len(races), 74)
        ids = [r["id"] for r in races]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(re.match(r"^(R\d{2}|BAN-\d{2})$", i) for i in ids))

    def test_statuses_inventory(self):
        a = sp.audit()
        self.assertEqual(a["statuses"], {"active": 67, "gold": 2, "banned": 4, "quarantine": 1})
        self.assertEqual(a["fund_total"], 74)

    def test_laws_ban_quota_and_quarantine(self):
        """BAN-01..04 не назначаются никогда; R30 Frog-kin — карантин."""
        self.assertEqual(sp.validate(), [])
        for ban in ("BAN-01", "BAN-02", "BAN-03", "BAN-04"):
            self.assertEqual(sp.status(ban), "banned")
        self.assertEqual(sp.status("R30"), "quarantine")

    def test_source_metadata_points_to_v1_snapshot(self):
        import json
        d = json.loads((ROOT / "data" / "species.json").read_text(encoding="utf-8"))
        self.assertEqual(d["source"]["source_version"], "2.7.0")
        # source_note чинился только метаданными: история R53–R70 должна
        # быть упомянута (v2.5.0/v2.6.0), историческое «51» — сохранено как история
        note = d["source"]["source_note"]
        self.assertIn("v2.5.0", note)
        self.assertIn("v2.6.0", note)
        self.assertIn("74", note)
        self.assertIn("51", note)  # историческая строка не переписана


class TestPlannable(unittest.TestCase):
    """§6: доступность active/gold; исключение banned/quarantine."""

    def test_plannable_69_includes_gold(self):
        pool = sp.plannable()
        self.assertEqual(len(pool), 69)
        ids = {r["id"] for r in pool}
        self.assertIn("R17", ids)   # jellyfish — gold
        self.assertIn("R20", ids)   # harpy — gold
        self.assertIn("R03", ids)   # kitsune — active
        self.assertNotIn("R30", ids)
        for ban in ("BAN-01", "BAN-02", "BAN-03", "BAN-04"):
            self.assertNotIn(ban, ids)

    def test_banned_and_quarantine_never_produce_bundle(self):
        for rid in ("BAN-01", "BAN-02", "BAN-03", "BAN-04", "R30"):
            self.assertIsNone(sp.slot_species_bundle(rid))
            self.assertEqual(sp.plan_race(species_id=rid)["decision"], "blocked")

    def test_unknown_race_blocked(self):
        d = sp.plan_race(species_id="R99")
        self.assertEqual(d["decision"], "blocked")
        self.assertIn("отсутствует в реестре", d["reason"])


class TestOcCanonInheritance(unittest.TestCase):
    """§6: корректное наследование kin_race у OC; канон не подменяется."""

    def test_oc_with_kin_resolves(self):
        cs = sp.character_species("noxx")
        self.assertIsNotNone(cs)
        self.assertEqual(cs["id"], "R45")
        self.assertEqual(cs["race"]["name"], "Shadow-kin")
        self.assertTrue(sp.character_species("hana")["id"] == "R37")
        self.assertEqual(sp.character_species("ruuj")["id"], "R67")
        self.assertEqual(sp.character_species("qwen")["id"], "R03")

    def test_oc_human_is_none_not_error(self):
        """dove: kin_race — human-нотация без R-кода → None (штатно)."""
        self.assertIsNone(sp.character_species("dove"))
        self.assertIsNone(sp.character_species("sue"))

    def test_characters_62_strings_60_species(self):
        """Аудит расхождений 62/60: две human-нотации без вида."""
        a = sp.audit()
        self.assertEqual(a["characters_total"], 113)
        self.assertEqual(a["with_kin_string"], 62)
        self.assertEqual(a["characters_with_species"], 60)

    def test_conflict_planned_vs_canon_blocked(self):
        """§3: конфликт плановой расы с каноном OC — канон сохраняется."""
        d = sp.plan_race(character_id="noxx", species_id="R17")
        self.assertEqual(d["decision"], "blocked")
        self.assertEqual(d["race"], "R45")
        self.assertIn("НЕ применяется", d["reason"])
        self.assertIn("NEEDS AUTHOR REVIEW" if False else "решение за автором", d["reason"])

    def test_human_canon_protected_from_auto_species(self):
        """§3: OC human/no race — нечеловеческая раса не назначается сама."""
        d = sp.plan_race(character_id="dove", species_id="R17")
        self.assertEqual(d["decision"], "blocked")
        self.assertIn("без расы", d["reason"])

    def test_canon_race_ok_and_origin_reported(self):
        d = sp.plan_race(character_id="noxx")
        self.assertEqual(d["decision"], "ok")
        self.assertEqual(d["race"], "R45")
        self.assertIn("канон OC", d["origin"])
        self.assertIsNotNone(d["bundle"])

    def test_plain_slot_ok_without_species(self):
        """Species не обязателен: без персонажа и без плановой — human/plain."""
        d = sp.plan_race()
        self.assertEqual(d["decision"], "ok")
        self.assertIsNone(d["race"])
        self.assertIsNone(d["bundle"])


class TestSlotBundle(unittest.TestCase):
    """§6: видовая анатомия в правильных POS-полях; ориентир ≤4 тегов."""

    def test_bundle_budget_max_four(self):
        for r in sp.plannable():
            b = sp.slot_species_bundle(r["id"])
            if b is None:
                continue
            self.assertLessEqual(len(b["tags"]), 4, f"{r['id']}: больше 4 анатомических тегов")

    def test_wardrobe_drift_filtered_from_anatomy(self):
        """Анатомия — не одежда: kimono/dress/cuffs/колокольчики в пакет не идут."""
        for rid, banned_word in (("R24", "kimono"), ("R37", "dress"),
                                 ("R27", "gold bell"), ("R13", "knitwear")):
            b = sp.slot_species_bundle(rid)
            self.assertTrue(all(banned_word not in t.lower() for t in b["tags"]),
                            f"{rid}: wardrobe-дрейф прошёл в анатомию")

    def test_human_face_boundary_keeps_ears_tails_strips_body_fur(self):
        """Граница «human face» из clarifier: уши/хвост остаются, телесный
        fur снимается; NEG получает анти-морда гарды (P16-фикс)."""
        b = sp.slot_species_bundle("R03")  # kitsune — clarifier «…human face»
        self.assertTrue(any("ear" in t.lower() or "tail" in t.lower() for t in b["tags"]))
        self.assertTrue(all("fur" not in t.lower() or "ear" in t.lower() or "tail" in t.lower()
                            for t in b["tags"]))
        self.assertEqual(b["neg_guards"], ["animal muzzle", "furry face", "animal snout"])
        self.assertIn("human face", b["clarifier"].lower())

    def test_body_fur_stripped_under_boundary(self):
        """R70 mole-kin: velvet fur — телесный тег, снимается границей clarifier."""
        b = sp.slot_species_bundle("R70")
        self.assertTrue(all("fur" not in t.lower() for t in b["tags"]))
        self.assertTrue(b["tags"], "пакет не должен опустеть: нос/глаза/ладони остаются")

    def test_no_plannable_race_yields_empty_bundle_except_human(self):
        for r in sp.plannable():
            if r["id"] == "R01":  # human: видовой анатомии нет по определению
                continue
            b = sp.slot_species_bundle(r["id"])
            self.assertTrue(b["tags"] or b["clarifier"], f"{r['id']}: пустой пакет")

    def test_hooks_present_for_composition(self):
        """wardrobe_hook/light_hook — подсказки композиции, доступны планированию."""
        b = sp.slot_species_bundle("R17")
        self.assertTrue(b["wardrobe_hook"])
        self.assertTrue(b["light_hook"])


class TestBatchScan(unittest.TestCase):
    """§2.7: сводка по батчу — информационная статистика, не гейт."""

    FIXTURE = """# THREAD 5.1 FLASH — Batch TEST: «DEMO» — БАТЧ (данбуру-формат)

P01 — kin-slot (VOLT · R · R17 Jellyfish-kin)
THESIS: штатный вид
POS: 1girl, solo, anime style
NEG: low quality

P02 — second-kin (NICHE · R · R43 Dullahan-kin)
THESIS: другой вид
POS: 1girl, solo, anime style
NEG: low quality

P03 — repeat-kin (VOLT · R · R17 Jellyfish-kin)
THESIS: повтор вида
POS: 1girl, solo, anime style
NEG: low quality

P04 — plain-slot (VOLT · PG-13)
THESIS: human/plain — штатный случай
POS: 1girl, solo, anime style
NEG: low quality

P05 — plain-slot-2 (NICHE · R)
THESIS: human/plain — штатный случай
POS: 1girl, solo, anime style
NEG: low quality
"""

    def test_summary_counts(self):
        s = sp.batch_scan(self.FIXTURE)
        self.assertEqual(s["total_slots"], 5)
        self.assertEqual(s["slots_with_species"], 3)
        self.assertEqual(s["distinct_species"], 2)
        self.assertEqual(s["species_counts"], {"R17": 2, "R43": 1})
        self.assertEqual(s["human_or_plain_slots"], 2)
        self.assertEqual(s["issues"], [])

    def test_no_species_required_anywhere(self):
        """Ни один слот не обязан нести вид: чистый батч — 0 issues."""
        text = "\n".join(
            f"P{i:02d} — s{i} (VOLT · R)\nTHESIS: t\nPOS: 1girl, solo\nNEG: low quality"
            for i in range(1, 6)
        )
        s = sp.batch_scan(text)
        self.assertEqual(s["slots_with_species"], 0)
        self.assertEqual(s["human_or_plain_slots"], 5)
        self.assertEqual(s["issues"], [])

    def test_unknown_code_and_name_mismatch_flagged(self):
        text = self.FIXTURE.replace("R43 Dullahan-kin", "R99 Ghost-new") \
                           .replace("P03 — repeat-kin (VOLT · R · R17 Jellyfish-kin)",
                                    "P03 — repeat-kin (VOLT · R · R17 Slime-girl)")
        s = sp.batch_scan(text)
        joined = "\n".join(s["issues"])
        self.assertIn("R99 Ghost-new", joined)
        self.assertIn("Slime-girl", joined)

    def test_banned_token_caught_not_silent(self):
        text = self.FIXTURE.replace("R43 Dullahan-kin", "BAN-01 Dwarves")
        s = sp.batch_scan(text)
        joined = "\n".join(s["issues"])
        self.assertIn("BAN-01", joined)
        self.assertIn("banned", joined)

    def test_token_race_id(self):
        self.assertEqual(sp.token_race_id("R17 Jellyfish-kin"), "R17")
        self.assertEqual(sp.token_race_id("R17"), "R17")
        self.assertEqual(sp.token_race_id("BAN-01 Dwarves"), "BAN-01")
        self.assertIsNone(sp.token_race_id("R99 Ghost-new"))

    def test_extract_species_token(self):
        self.assertEqual(sp.extract_species_token("VOLT · R · R17 Jellyfish-kin"),
                         "R17 Jellyfish-kin")
        self.assertIsNone(sp.extract_species_token("OC · Rue · R"))
        self.assertIsNone(sp.extract_species_token("VOLT · R+ · PL163 · P52_MEIJI_DUSK"))


class TestNoRegressions(unittest.TestCase):
    """§6: отсутствие регрессий существующего FLASH."""

    def test_real_batches_species_expectations_and_zero_issues(self):
        """Полка FLASH: B01/B02 — канон-слоты без видовых токенов (0);
        B03 (WETWARE, задача автора 2026-12-27) — 3 слота с видом
        (R17/R43/R67); B04 (ENDLESS VOID, задача автора 2026-12-28) —
        3 слота с видом (R46/R15/R44). Реестр молчит (issues 0) на всей
        полке."""
        EXPECTED_SPECIES_SLOTS = {
            "FLASH-B01.md": 0,
            "FLASH-B02.md": 0,
            "FLASH-B03.md": 3,
            "FLASH-B04.md": 3,
            # ремонтный пакет автора 2026-12-29: пара фарфоровых кинцуги
            # распущена — осталась одна видовая карта F05-04 (R15)
            "FLASH-B05.md": 1,
            # B06 DEUS EX MACHINA (2026-12-30): R57 Incense-wisp-kin (F06-07)
            # + R17 Jellyfish-kin (F06-10), оба human face — lite совместимы
            "FLASH-B06.md": 2,
            # B07 GOBLIN'S FEAST (2026-12-31): R17 Jellyfish-kin (F07-25) и
            # R57 Incense-wisp-kin (F07-26) с ремонтными якорями 2026-12-31;
            # sidecar FLASH-B07-TSUBAKI35-22.md — вне реестра (0 видов)
            "FLASH-B07.md": 2,
            # B08 ROOT ACCESS (2027-01-02): видовых токенов нет (human/plain
            # штатно); канон расы Meine (R44 Marionette-kin, active) живёт в
            # VERBATIM-локе OC-слота без видового токена; пересобранный
            # sidecar — вне реестра (0 видов)
            "FLASH-B08.md": 0,
        }
        for path in REAL_BATCHES:
            s = sp.batch_scan(path.read_text(encoding="utf-8"))
            expected = EXPECTED_SPECIES_SLOTS.get(path.name, 0)
            self.assertEqual(
                s["slots_with_species"], expected,
                f"{path.name}: видовых слотов {s['slots_with_species']}, ожидалось {expected}")
            self.assertEqual(s["issues"], [], f"{path.name}: вопросы реестра")

    def test_preflight_green_with_species_checks(self):
        """Префлайт с species-проверками зелёный на всей полке."""
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "preflight.py")],
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-500:])
        self.assertIn("species.json: 74 записей", r.stdout)
        self.assertIn("Species —", r.stdout)  # информационные сводки по батчам
        self.assertIn("0 fail", r.stdout)


if __name__ == "__main__":
    unittest.main()

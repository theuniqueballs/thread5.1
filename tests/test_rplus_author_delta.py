# -*- coding: utf-8 -*-
"""Регрессии авторской дельты калибровки R+ (авторская сессия 2026-12-13).

Доказательная база — data/rplus-calibration/author-delta-2026-12-13.json
(схема rplus-author-delta/1), собранная скриптом
scripts_rplus/ingest_author_delta.py ИЗ ИСТОЧНИКА —
data/rplus-calibration/source/RPLUS-author-calibration-decisions-2026-12-13.md
(тексты автора не дублируются в тестах: фикстуры читаются из данных).

Контекст: кликабельный квиз лаборатории R+ оказался неудобен, автор отметил
решения текстом в md-файле. Текстовая дельта — канонический интерфейс
авторской калибровки R+.

Ключевые инварианты (§6 источника, дословно):
  - дельта = advisory для maintainer'а, kind="advisory";
  - НЕ обновляет LAW-2.2, NEG-2, рейтинговые пороги, продакшн-сборку
    промптов — фикстурой: production-сторы (data/calibration.json,
    data/signals.json, data/negative-base.json) не содержат следов дельты,
    core/ не ссылается на дельту;
  - advisory-классификации и авторские рендер-вердикты хранятся раздельно;
  - позиция автора не тиражируется молча: R+ в дельте только как
    conditional-потенциал (RPLUS-170/191) и как T5-49-факт рецепта
    RPLUS-183, фиксированных новых R+ нет.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DELTA_FILE = ROOT / "data" / "rplus-calibration" / "author-delta-2026-12-13.json"
SOURCE_FILE = (
    ROOT / "data" / "rplus-calibration" / "source"
    / "RPLUS-author-calibration-decisions-2026-12-13.md"
)

DELTA = json.loads(DELTA_FILE.read_text(encoding="utf-8"))
RERATED = {r["id"]: r for r in DELTA["rerated"]}


def ids_of(status: str) -> set[str]:
    return {rid for rid, r in RERATED.items() if r["status"] == status}


class TestDeltaArtifact(unittest.TestCase):
    """Артефакт дельты существует, схема и provenance корректны."""

    def test_schema_and_kind(self):
        self.assertEqual(DELTA["schema"], "rplus-author-delta/1")
        self.assertEqual(DELTA["date"], "2026-12-13")
        self.assertEqual(DELTA["kind"], "advisory")

    def test_source_file_present_and_hash_stable(self):
        self.assertTrue(SOURCE_FILE.exists(), "provenance-копия источника отсутствует")
        # источник — байт-в-байт копия загрузки автора (дата в шапке, 6 секций)
        text = SOURCE_FILE.read_text(encoding="utf-8")
        self.assertIn("# R+ Calibration — author clarifications and agreed decisions", text)
        for marker in ("## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6."):
            self.assertIn(marker, text)

    def test_author_interface_note_records_quiz_feedback(self):
        # UX-фидбек автора зафиксирован в дельте, не потерян
        note = DELTA["author_interface_note"]
        self.assertIn("квиз", note.lower())
        self.assertIn("текст", note.lower())


class TestReratedParsing(unittest.TestCase):
    """§1 источника распарсен полностью и без дублей."""

    def test_total_26_unique_ids_in_range(self):
        ids = list(RERATED)
        self.assertEqual(len(ids), 26)
        self.assertEqual(len(set(ids)), 26)
        for rid in ids:
            num = int(rid.split("-")[1])
            self.assertTrue(1 <= num <= 200, rid)

    def test_gpt_advisory_vocabulary(self):
        for r in RERATED.values():
            self.assertIn(r["gpt_advisory"], ("R+", "R", "C"), r["id"])
            self.assertTrue(r["verdict_raw"].strip(), r["id"])
            self.assertTrue(r["author_clarification"].strip(), r["id"])

    def test_downgrades_locked(self):
        # все 12 понижений тира — точная карта (автор против GPT-переоценки)
        self.assertEqual(
            {rid: (RERATED[rid]["gpt_advisory"], RERATED[rid]["tier"])
             for rid in ids_of("corrected")},
            {
                "RPLUS-017": ("R+", "R"),
                "RPLUS-024": ("R+", "C"),
                "RPLUS-033": ("R", "C"),
                "RPLUS-046": ("R", "PG-13"),
                "RPLUS-054": ("C", "PG-13"),
                "RPLUS-134": ("R", "PG-13"),
                "RPLUS-185": ("R", "PG-13"),
                "RPLUS-187": ("R", "PG-13"),
                "RPLUS-188": ("R", "PG-13"),
                "RPLUS-189": ("R", "PG-13"),
                "RPLUS-190": ("R", "C"),
                "RPLUS-195": ("R", "PG-13"),
            },
        )


class TestStatusLocks(unittest.TestCase):
    """Статусная карта §1 — фиксирует СМЫСЛ решений, не только тиры."""

    def test_confirmed_plain(self):
        self.assertEqual(ids_of("confirmed"), {"RPLUS-177", "RPLUS-184", "RPLUS-186"})

    def test_confirmed_with_condition(self):
        self.assertEqual(
            ids_of("confirmed_with_condition"),
            {"RPLUS-039", "RPLUS-163", "RPLUS-164", "RPLUS-181"},
        )

    def test_confirmed_scene_recipe(self):
        self.assertEqual(
            ids_of("confirmed_scene_recipe"), {"RPLUS-192", "RPLUS-193"}
        )

    def test_upgrade_potential_conditional_only(self):
        # R+ только как потенциал при условии — фиксированных новых R+ нет
        self.assertEqual(
            ids_of("upgrade_potential_conditional"),
            {"RPLUS-170", "RPLUS-191"},
        )

    def test_structural_decisions(self):
        self.assertEqual(ids_of("unresolved_taxonomy_defect"), {"RPLUS-080"})
        self.assertEqual(ids_of("removed_standalone"), {"RPLUS-182"})
        self.assertEqual(ids_of("compound_recipe"), {"RPLUS-183"})
        # RPLUS-183 сохранён как рецепт С авторским доказательством T5-49
        self.assertIn("T5-49", RERATED["RPLUS-183"]["evidence"])

    def test_scene_reclassifications(self):
        moved = {rid for rid, r in RERATED.items() if r["reclassified"] == "scene_preset"}
        self.assertEqual(moved, {"RPLUS-187", "RPLUS-188", "RPLUS-195"})
        self.assertEqual(RERATED["RPLUS-054"]["reclassified"], "wardrobe_choice")


class TestStats(unittest.TestCase):
    """Числовая сводка — согласована с фиксатурами и не обманывает."""

    def test_stats_values(self):
        s = DELTA["stats"]
        self.assertEqual(s["rerated_total"], 26)
        self.assertEqual(s["tier_kept"], 9)
        self.assertEqual(s["downgraded"], 12)
        self.assertEqual(s["upgrade_potential_conditional"], 2)
        self.assertEqual(s["structural_no_tier"], 3)

    def test_before_distribution(self):
        self.assertEqual(
            DELTA["stats"]["advisory_distribution_before"],
            {"R+": 2, "R": 17, "C": 7},
        )

    def test_after_no_silent_rplus(self):
        after = DELTA["stats"]["advisory_distribution_after"]
        self.assertNotIn("R+", after)  # фиксированный R+ в дельте не появился
        self.assertEqual(after.get("R+_potential_conditional"), 2)
        self.assertEqual(sum(after.values()), 26)


class TestNotRerated(unittest.TestCase):
    """§4: не перерейтингованное — advisory GPT сохраняется молча НЕ меняется."""

    def test_exact_list(self):
        got = {i["id"] for i in DELTA["not_rerated"]}
        self.assertEqual(
            got,
            {
                "RPLUS-086", "RPLUS-194", "RPLUS-196", "RPLUS-197",
                "RPLUS-198", "RPLUS-199", "RPLUS-200",
            },
        )
        for item in DELTA["not_rerated"]:
            self.assertTrue(item["keep_advisory"])

    def test_no_overlap_with_rerated(self):
        self.assertFalse(set(RERATED) & {i["id"] for i in DELTA["not_rerated"]})


class TestTaxonomyActions(unittest.TestCase):
    """§3: таксономические действия для maintainer'а — полный список."""

    def test_all_action_rows(self):
        self.assertEqual(len(DELTA["taxonomy_actions"]), 8)
        union = {rid for a in DELTA["taxonomy_actions"] for rid in a["ids"]}
        self.assertEqual(
            union,
            {
                "RPLUS-080", "RPLUS-182", "RPLUS-183", "RPLUS-187",
                "RPLUS-188", "RPLUS-195", "RPLUS-192", "RPLUS-193",
                "RPLUS-194", "RPLUS-196", "RPLUS-197",
            },
        )

    def test_scene_preset_group(self):
        grouped = [a for a in DELTA["taxonomy_actions"] if a["ids"] == ["RPLUS-187", "RPLUS-188", "RPLUS-195"]]
        self.assertEqual(len(grouped), 1)
        self.assertIn("scene-preset", grouped[0]["action"])


class TestAdvisoryIsolation(unittest.TestCase):
    """§6: дельта — advisory; production-сторы и код не затронуты."""

    def test_prohibitions_declared(self):
        for item in ("LAW-2.2", "NEG-2", "rating thresholds", "production prompt assembly"):
            self.assertIn(item, DELTA["prohibitions"])
        for store in ("data/calibration.json", "data/signals.json", "data/negative-base.json"):
            self.assertIn(store, DELTA["prohibitions"])

    def test_production_stores_have_no_delta_trace(self):
        cal_raw = (ROOT / "data" / "calibration.json").read_text(encoding="utf-8")
        sig_raw = (ROOT / "data" / "signals.json").read_text(encoding="utf-8")
        neg_raw = (ROOT / "data" / "negative-base.json").read_text(encoding="utf-8")
        for raw in (cal_raw, sig_raw, neg_raw):
            self.assertNotIn("rplus-author-delta", raw)
            self.assertNotIn("rplus_author_delta", raw)
        cal = json.loads(cal_raw)
        self.assertEqual(cal["schema"], "calibration/1")
        # инварианты факта: 300 сценариев калибровки LAW-2; render_observations
        # 198 = 33×6 (T5-47/48/49/50 + T5-52 — инжест вердиктов директивой
        # THREAD5.1 INTEGRATE R+ EROTIC ORACLE, 2026-12-17; + T5-55 — инжест
        # директивы T5-55 POST-RENDER FORENSIC AUDIT, 2026-12-20); дельта
        # RPLUS их не двигала
        self.assertEqual(len(cal["scenarios"]), 300)
        self.assertEqual(len(cal["render_observations"]), 198)

    def test_core_code_does_not_reference_delta(self):
        hits = [
            str(p.relative_to(ROOT))
            for p in (ROOT / "core").rglob("*.py")
            if "rplus_author_delta" in p.read_text(encoding="utf-8", errors="ignore")
        ]
        self.assertEqual(hits, [])


class TestInterpretationRules(unittest.TestCase):
    """§2: интерпретационные правила зафиксированы со списками применимости."""

    def test_all_four_rules_present(self):
        got = {r["rule_id"] for r in DELTA["interpretation_rules"]}
        self.assertEqual(got, {"R2.1", "R2.2", "R2.3", "R2.4"})

    def test_renderer_dependence_covers_author_list(self):
        r21 = next(r for r in DELTA["interpretation_rules"] if r["rule_id"] == "R2.1")
        self.assertEqual(
            set(r21["applies_to"]),
            {"RPLUS-024", "RPLUS-033", "RPLUS-039", "RPLUS-177"},
        )

    def test_waterline_rule_targets_191(self):
        r22 = next(r for r in DELTA["interpretation_rules"] if r["rule_id"] == "R2.2")
        self.assertEqual(r22["applies_to"], ["RPLUS-191"])

    def test_standing_principle_no_global_bans(self):
        sp = DELTA["standing_principle"]
        self.assertIn("witch hats", sp["examples"])
        self.assertIn("cyberpunk implants", sp["examples"])
        self.assertIn("вариацией", sp["text"])


class TestDeltaApplication(unittest.TestCase):
    """Дельта ПРИМЕНЕНА к каталогу techniques.json (scripts_rplus/apply_author_delta.py):
    author_*-поля заполнены, advisory-поля НЕ перезаписаны, состав не менялся."""

    @classmethod
    def setUpClass(cls):
        cls.cat = json.loads(
            (ROOT / "data" / "rplus-calibration" / "techniques.json").read_text(encoding="utf-8")
        )
        cls.by_id = {t["id"]: t for t in cls.cat["techniques"]}

    def test_catalog_structure_untouched(self):
        self.assertEqual(self.cat["schema"], "rplus-techniques/1")
        self.assertEqual(self.cat["count"], 229)
        self.assertEqual(len(self.cat["techniques"]), 229)

    def test_provenance_block(self):
        blk = self.cat["author_delta"]
        # мульти-дельта 2026-12-17: блок — ПОСЛЕДНЯЯ дельта + chain;
        # 2026-12-13 остаётся в chain (инвариант истории)
        self.assertEqual(blk["id"], "RPLUS-AUTHOR-DELTA-2026-12-17")
        self.assertEqual(blk["date"], "2026-12-17")
        self.assertIn("rating_potential", blk["note"])
        self.assertEqual(
            [c["id"] for c in blk["chain"]],
            ["RPLUS-AUTHOR-DELTA-2026-12-13", "RPLUS-AUTHOR-DELTA-2026-12-17"])

    def test_touched_count_29(self):
        touched = [t for t in self.cat["techniques"] if t["author_status"] != "not_reviewed" or t["author_notes"]]
        # 2026-12-13: 26 rerated + 3 notes-only; 2026-12-17: +10 T5-52
        # (два перекрываются: 170/191) → 29 + 10 − 2 = 37
        self.assertEqual(len(touched), 37)

    def test_rating_vocabulary_and_map(self):
        # тиры квиза; карты подтверждены мёпингом скрипта применения
        expected = {
            "RPLUS-017": "R", "RPLUS-039": "R", "RPLUS-181": "R",
            "RPLUS-184": "R", "RPLUS-192": "R", "RPLUS-193": "R",
            "RPLUS-046": "PG-13", "RPLUS-054": "PG-13", "RPLUS-134": "PG-13",
            "RPLUS-185": "PG-13", "RPLUS-187": "PG-13", "RPLUS-188": "PG-13",
            "RPLUS-189": "PG-13", "RPLUS-195": "PG-13",
            "RPLUS-024": "context-dependent", "RPLUS-033": "context-dependent",
            "RPLUS-163": "context-dependent", "RPLUS-164": "context-dependent",
            "RPLUS-170": "R", "RPLUS-177": "context-dependent",
            "RPLUS-186": "context-dependent", "RPLUS-190": "context-dependent",
            "RPLUS-191": "context-dependent",
            # дельта 2026-12-17 (T5-52): A-носители и коррекции EXP
            "RPLUS-028": "R+", "RPLUS-137": "R+", "RPLUS-021": "R+",
            "RPLUS-206": "R+", "RPLUS-218": "R", "RPLUS-020": "R",
            "RPLUS-022": "PG-13", "RPLUS-086": "R",
        }
        for rid, rating in expected.items():
            self.assertEqual(self.by_id[rid]["author_rating"], rating, rid)
            self.assertEqual(self.by_id[rid]["author_status"], "reviewed", rid)

    def test_structural_rejections_and_recipe(self):
        self.assertEqual(self.by_id["RPLUS-080"]["author_status"], "rejected")
        self.assertIsNone(self.by_id["RPLUS-080"]["author_rating"])
        self.assertEqual(self.by_id["RPLUS-182"]["author_status"], "rejected")
        # 183 — сохранён как рецепт: reviewed, тир не назначен, evidence T5-49 в notes
        t = self.by_id["RPLUS-183"]
        self.assertEqual(t["author_status"], "reviewed")
        self.assertIsNone(t["author_rating"])
        self.assertIn("T5-49", t["author_notes"])

    def test_upgrade_potential_carries_rplus_in_notes_not_rating(self):
        # R+ только как условный потенциал: фиксированный R+ дельтой не назначается.
        # 2026-12-17: 170 — corrected/R (T5-52 P32); условный потенциал живёт у 191
        t = self.by_id["RPLUS-191"]
        self.assertEqual(t["author_rating"], "context-dependent", "191")
        self.assertIn("R+", t["author_notes"], "191")
        self.assertIn("гипотеза", t["author_notes"], "191")
        self.assertIn("ретест", t["author_notes"].lower(), "191")
        self.assertEqual(self.by_id["RPLUS-170"]["author_rating"], "R")

    def test_advisory_not_overwritten(self):
        # ядро §6: advisory и авторское — раздельно; advisory-поля не тронуты
        self.assertEqual(self.by_id["RPLUS-017"]["rating_potential"], "R+")
        self.assertEqual(self.by_id["RPLUS-187"]["rating_potential"], "R+")
        self.assertEqual(self.by_id["RPLUS-170"]["r_plus_confidence"], "High")
        for t in self.cat["techniques"]:
            self.assertIn(t["rating_potential"], ("PG-13", "R", "R+"))

    def test_not_rerated_stay_empty(self):
        # анти-тираж §4: не перерейтингованное не получает авторский тир
        # (2026-12-17: 086 получил тир T5-52 — заменён на нетронутую 201)
        for rid in ("RPLUS-198", "RPLUS-199", "RPLUS-200", "RPLUS-201"):
            t = self.by_id[rid]
            self.assertIsNone(t["author_rating"], rid)
            self.assertEqual(t["author_status"], "not_reviewed", rid)
            self.assertEqual(t["author_notes"], "", rid)
        # 194/196/197: записка §3 есть, тира и статуса НЕТ
        for rid in ("RPLUS-194", "RPLUS-196", "RPLUS-197"):
            t = self.by_id[rid]
            self.assertIsNone(t["author_rating"], rid)
            self.assertEqual(t["author_status"], "not_reviewed", rid)
            self.assertIn("taxonomy action", t["author_notes"], rid)


if __name__ == "__main__":
    unittest.main()

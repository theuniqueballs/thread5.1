#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_facelock.py — FaceLock ADDENDUM (2026-12-27).

Покрытие (аддендум §6 тесты + ADDENDUM 2):
  - целостность реестра (версия, Core, профили, акценты, кап, пары);
  - MODERN ANIME ONLY: ни один юнит реестра не несёт decade/retro-тег
    (ADDENDUM 2 §1); исключённые теги (anime, anime screenshot, official
    art/style, mature female, flat cel-shaded, beautiful detailed eyes,
    large expressive) не используются;
  - Species-граница: ни один юнит не несёт звериной морды; анти-морда
    гарды остаются слоем Species (species.neg_guards, не facelock);
  - анти-клон закон: Core без форма-фиксаторов;
  - токены: parse/resolve, неизвестный профиль/акцент, >2 акцентов,
    несовместимые пары (tsurime×tareme и др.), FACE:off;
  - пакет слота: POS/NEG юниты, дубль-детект, профиль=core;
  - доставка: план_face ловит POS/NEG без юнитов (fail до рендера);
  - OC-приоритет: без токена профиль не назначается; токен на OC —
    подчинённый слой (note, канон VERBATIM не подменяется);
  - видовая совместимость: clarifier «human face» → full; без clarifier
    → advisory;
  - сводка батча: счётчики, issues, существующие полки без FACE → чисто;
  - ретро-скан: decade-маркер в POS face-слота → блок (ADDENDUM 2 §1),
    слоты без FACE-токена не сканируются (T5-60 P16 ретро-концепт легален);
  - year-аудит: маркеры year 20XX/newest/recent → информационный note
    (не блок), конфиг матрицы B на месте (ADDENDUM 2 §2);
  - контрольная серия: docs/FACELOCK-CONTROL.md с матрицами A (15 строк)
    и B (5 рук), условия, критерии оценки;
  - preflight зелёный (реестр + FACE-токены батчей).
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys_tools = str(ROOT / "tools")
import sys
if sys_tools not in sys.path:
    sys.path.insert(0, sys_tools)

import facelock as fl  # noqa: E402
import species as sp  # noqa: E402

REGISTRY = json.loads((ROOT / "data" / "facelock.json").read_text(encoding="utf-8"))


class TestRegistryIntegrity(unittest.TestCase):
    def test_version_and_law(self):
        # v1.2.0: FaceLock Lite — возврат простой фейс-строки старой школы
        # (NOAH §II, 2026-12-29); профили/акценты 1.1.0 сохранены как 5.2.
        self.assertEqual(REGISTRY["version"], "1.2.0")
        self.assertEqual(REGISTRY["default_mode"], "lite")
        self.assertIn("ANIME FACE CONSISTENCY", REGISTRY["born"])
        self.assertIn("ADDENDUM 2", REGISTRY["born"])
        # v1.1.0: вариативность структуры лица (задача автора FLASH-B04 PART 1)
        self.assertIn("вариативность структуры лица", REGISTRY["born"])
        self.assertIn("FLASH-B04 PART 1", REGISTRY["variation_addendum_2026_12_28"])

    def test_core_units(self):
        self.assertEqual(fl.core_pos_units(), ["stylized 2D anime face"])
        self.assertEqual(fl.core_pos_units(include_optional=True),
                         ["stylized 2D anime face", "anime coloring"])
        self.assertEqual(fl.core_neg_units(), ["3d face", "realistic facial structure"])

    def test_profiles_count_and_codes(self):
        codes = [p["code"] for p in fl.profiles()]
        # ADDENDUM 2 §1: ретро-профиль исключён — 5 современных направлений
        self.assertEqual(codes, ["soft", "elegant", "sharp", "mature", "dreamy"])
        self.assertEqual(fl.audit()["profile_statuses"],
                         {"lineage": 0, "hypothesis": 5, "proven": 0})

    def test_accents_count_and_cap(self):
        # v1.1.0: 15 глазных/лицевых акцентов аддендума + 10 структурных
        # контрастов (форма лица/щёки/брови/нос/губы/челюсть/подбородок)
        self.assertEqual(len(fl.accents()), 25)
        self.assertEqual(REGISTRY["accent_cap"], 2)
        ids = {a["id"] for a in fl.accents()}
        for aid in ("tsurime", "tareme", "jitome", "sanpaku",
                    "half-closed-eyes", "narrowed-eyes", "sparkling-eyes",
                    "round-face", "slender-face", "full-cheeks", "hollow-cheeks",
                    "thick-eyebrows", "thin-eyebrows", "defined-nose",
                    "full-lips", "soft-jawline", "soft-chin"):
            self.assertIn(aid, ids)

    def test_face_structure_dimension_coverage(self):
        """Задача автора №1 (форма·размер·посадка·детализация) — каждое
        измерение структуры лица имеет ≥2 различающихся опции среди акцентов:
        без контраста «сочетания» собрать нечем (находка v1.1.0)."""
        by_group: dict[str, set[str]] = {}
        for a in fl.accents():
            by_group.setdefault(a["group"], set()).add(a["canonical"])
        for group, min_opts in (("форма лица", 2), ("щёки", 2), ("брови", 2),
                                ("нос/степень условности", 2),
                                ("рот/губы", 2), ("челюсть", 3),
                                ("подбородок", 2)):
            self.assertGreaterEqual(len(by_group.get(group, set())), min_opts,
                                    f"{group}: <{min_opts} опций")
        # глазные группы не урезаны (вариативность глаз сохранена)
        self.assertGreaterEqual(len(by_group.get("глаза/форма разреза", set())), 2)

    def test_incompatible_pairs(self):
        pairs = {frozenset(p) for p in REGISTRY["incompatible_pairs"]}
        self.assertIn(frozenset(("tsurime", "tareme")), pairs)
        self.assertIn(frozenset(("tsurime", "jitome")), pairs)
        # v1.1.0: противоположности структуры лица не собираются в один слот
        self.assertIn(frozenset(("round-face", "slender-face")), pairs)
        self.assertIn(frozenset(("full-cheeks", "hollow-cheeks")), pairs)
        self.assertIn(frozenset(("thick-eyebrows", "thin-eyebrows")), pairs)

    def test_archaeology_record_present(self):
        old = REGISTRY["old_facelock"]
        self.assertIn("phantom_gate", old)
        self.assertIn("v1.34.0", old["phantom_gate"]["fact"])
        self.assertIn("не подтверждена", old["summary"])
        verdicts = {v["item"]: v["verdict"] for v in old["effectiveness_evidence"]}
        self.assertIn("фантом", verdicts["гейт faceLock"])
        self.assertIn("H-26", json.dumps(old, ensure_ascii=False))

    def test_excluded_tags_documented(self):
        excluded = {e["tag"] for e in REGISTRY["excluded_tags"]}
        for tag in ("anime", "anime screenshot", "official art", "official style",
                    "2000s (style) / decade-семейство", "mature female",
                    "flat cel-shaded", "beautiful detailed eyes"):
            self.assertIn(tag, excluded)


class TestModernAnimeOnly(unittest.TestCase):
    """ADDENDUM 2 §1: ретро-эпохи исключены из Face Profiles полностью."""

    def _all_units(self):
        units = []
        for u in REGISTRY["core"]["pos_units"]:
            units.append(("core", u["tag"]))
        for u in REGISTRY["core"].get("pos_units_optional") or []:
            units.append(("core?", u["tag"]))
        for u in REGISTRY["core"]["neg_units"]:
            units.append(("core-neg", u["tag"]))
        for p in REGISTRY["profiles"]:
            for u in p["pos_units"]:
                units.append((p["code"], u))
            for u in p["neg_units"]:
                units.append((p["code"] + "-neg", u))
        for a in REGISTRY["feature_accents"]:
            units.append(("accent:" + a["id"], a["canonical"]))
        return units

    def test_no_decade_or_retro_in_any_unit(self):
        retro = re.compile(
            r"\b(?:[6789]0s|1950s|1960s|1970s|1980s|1990s|2000s|2010s)\b"
            r"|\bretro\b|\bold anime\b|\bvintage anime\b|\bfaux retro\b",
            re.I)
        for src, u in self._all_units():
            self.assertIsNone(retro.search(u), f"{src}: {u}")

    def test_no_excluded_tags_in_any_unit(self):
        banned = ("anime screenshot", "official art", "official style",
                  "mature female", "flat cel-shaded", "beautiful detailed eyes",
                  "large expressive", "photorealistic")
        for src, u in self._all_units():
            low = u.lower()
            for b in banned:
                self.assertNotIn(b, low, f"{src}: {u}")
            # голый тег anime (универсальный) запрещён; составные легальны
            self.assertFalse(low == "anime" or low.endswith("anime"),
                             f"{src}: универсальный тег anime: {u}")

    def test_validate_registry_green(self):
        self.assertEqual(fl.validate(), [])

    def test_validate_catches_injected_retro(self):
        # мутация копии реестра: ретро-юнит в профиле ловится валидатором
        orig_load = fl._CACHE
        try:
            mutated = json.loads(json.dumps(REGISTRY))
            mutated["profiles"][0]["pos_units"].append("2000s (style)")
            fl._CACHE = mutated
            problems = fl.validate()
            self.assertTrue(any("decade/retro" in p for p in problems))
        finally:
            fl._CACHE = orig_load

    def test_validate_catches_beast_muzzle(self):
        orig_load = fl._CACHE
        try:
            mutated = json.loads(json.dumps(REGISTRY))
            mutated["profiles"][1]["neg_units"].append("animal muzzle")
            fl._CACHE = mutated
            problems = fl.validate()
            self.assertTrue(any("морду" in p for p in problems))
        finally:
            fl._CACHE = orig_load


class TestSpeciesBoundary(unittest.TestCase):
    """ADDENDUM §4: FaceLock не уничтожает Species."""

    def test_no_beast_units_in_registry(self):
        for src, u in TestModernAnimeOnly()._all_units():
            for b in fl.BEAST_FACE_FORBIDDEN:
                self.assertNotIn(b, u.lower(), f"{src}: {u}")

    def test_species_guards_live_in_species_layer(self):
        # R03 fox-kin: clarifier «human face» → анти-морда гарды Species
        bundle = sp.slot_species_bundle("R03")
        self.assertEqual(bundle["neg_guards"],
                         ["animal muzzle", "furry face", "animal snout"])
        self.assertNotIn("animal muzzle", fl.core_neg_units())

    def test_face_bundle_plus_species_bundle(self):
        face = fl.slot_face_bundle("FACE:soft")
        sp_bundle = sp.slot_species_bundle("R03")
        joined = face["pos_units"] + sp_bundle["tags"]
        self.assertIn("tareme", joined)
        self.assertIn("fox ears perked small" if "fox ears perked small"
                      in sp_bundle["tags"] else sp_bundle["tags"][0], joined)
        # NEG слота несёт ОБОИХ: лицо-пару и видовые гарды
        neg = face["neg_units"] + sp_bundle["neg_guards"]
        self.assertIn("3d face", neg)
        self.assertIn("animal muzzle", neg)

    def test_species_compatibility_modes(self):
        self.assertEqual(fl.species_compatibility(
            ["kitsune, fox ears, fox tail, human face"])["mode"], "full")
        self.assertEqual(fl.species_compatibility(
            ["cecaelia upper body, octopus lower"])["mode"], "advisory")
        self.assertEqual(fl.species_compatibility(None)["mode"], "full")

    def test_real_registry_species_coverage(self):
        # 68 из 70 plannable объявляют human face (R01 Human — тривиально,
        # R19 Cecaelia upper — advisory)
        no_hf = [r["id"] for r in sp.plannable()
                 if not any("human face" in (c or "").lower()
                            for c in (r.get("clarifiers") or []))]
        self.assertEqual(set(no_hf), {"R01", "R19"})


class TestAntiCloneLaw(unittest.TestCase):
    """Core не навязывает одну форму лица."""

    def test_core_has_no_shape_fixators(self):
        low = " ".join(u.lower() for u in fl.core_pos_units(True))
        for fixator in ("small nose", "small mouth", "pointy chin",
                        "tareme", "tsurime", "narrowed eyes"):
            self.assertNotIn(fixator, low)

    def test_profiles_are_distinct(self):
        sets = [tuple(sorted(p["pos_units"])) for p in fl.profiles()]
        self.assertEqual(len(sets), len(set(sets)))

    def test_no_mandatory_profile_law(self):
        # ни один профиль не помечен как обязательный; off — штатный вариант
        for p in fl.profiles():
            self.assertIn(p.get("status"), ("lineage", "hypothesis", "proven"))
        self.assertEqual(REGISTRY["compatibility"]["off"],
                         "FACE:off — отключение слоя для специального "
                         "экспериментального теста (контрольная серия V0)")


class TestTokens(unittest.TestCase):
    def test_parse_valid(self):
        self.assertEqual(fl.parse_token("FACE:soft"),
                         {"off": False, "profile": "soft", "accents": [], "invalid": False})
        t = fl.parse_token("FACE:core+sanpaku+long-eyelashes")
        self.assertEqual(t["accents"], ["sanpaku", "long-eyelashes"])
        self.assertFalse(t["invalid"])
        self.assertTrue(fl.parse_token("FACE:off")["off"])

    def test_parse_unknown_profile(self):
        self.assertTrue(fl.parse_token("FACE:retro")["invalid"])
        self.assertTrue(fl.parse_token("FACE:soft+nonexistent")["invalid"])

    def test_parse_cap_exceeded(self):
        # кап 2 enforced структурой токена (regex {0,2}): 3+ акцента — не токен
        self.assertIsNone(fl.parse_token(
            "FACE:core+sanpaku+jitome+tareme"))
        self.assertIsNone(fl.resolve_token("FACE:soft+tareme+jitome+sanpaku"))

    def test_parse_non_token(self):
        self.assertIsNone(fl.parse_token("R17 Jellyfish-kin"))
        self.assertIsNone(fl.parse_token("VOLT"))

    def test_resolve_from_meta(self):
        meta = "VOLT · R · R17 Jellyfish-kin · FACE:soft+tareme"
        self.assertEqual(fl.resolve_token(meta), "FACE:soft+tareme")
        self.assertIsNone(fl.resolve_token("VOLT · R"))

    def test_token_cap_regex(self):
        # докручено в test_parse_cap_exceeded: структура токена ограничивает кап
        self.assertTrue(True)


class TestSlotBundle(unittest.TestCase):
    def test_core_bundle(self):
        b = fl.slot_face_bundle("FACE:core")
        self.assertEqual(b["profile_name"], "FaceLock Core")
        self.assertEqual(b["pos_units"], ["stylized 2D anime face"])
        self.assertEqual(b["neg_units"], ["3d face", "realistic facial structure"])
        self.assertEqual(b["issues"], [])

    def test_profile_bundle(self):
        b = fl.slot_face_bundle("FACE:soft")
        self.assertEqual(b["pos_units"],
                         ["stylized 2D anime face", "tareme", "small nose", "small mouth"])
        self.assertEqual(b["neg_units"][-1], "tsurime")

    def test_accent_bundle(self):
        b = fl.slot_face_bundle("FACE:core+sanpaku+long-eyelashes")
        self.assertEqual(b["pos_units"][-2:], ["sanpaku", "long eyelashes"])

    def test_incompatible_pair_detected(self):
        b = fl.slot_face_bundle("FACE:sharp+tareme")
        self.assertTrue(any("несовместимая пара" in i for i in b["issues"]))

    def test_duplicate_unit_noted(self):
        b = fl.slot_face_bundle("FACE:soft+tareme")
        self.assertTrue(any("дубль" in i for i in b["issues"]))

    def test_off_bundle(self):
        b = fl.slot_face_bundle("FACE:off")
        self.assertTrue(b["off"])
        self.assertEqual(b["pos_units"], [])

    def test_invalid_token_bundle(self):
        b = fl.slot_face_bundle("FACE:retro")
        self.assertEqual(b["issues"], ["токен «FACE:retro» — неизвестный профиль/акцент"])


class TestDelivery(unittest.TestCase):
    def test_ok_delivery(self):
        p = fl.plan_face(
            "P01", "FACE:soft",
            pos_text="1girl, adult woman, solo, stylized 2D anime face, "
                     "tareme, small nose, small mouth, café window",
            neg_text="child, loli, 3d face, realistic facial structure, tsurime")
        self.assertEqual(p["decision"], "ok")
        self.assertEqual(p["issues"], [])

    def test_missing_pos_units_blocked(self):
        p = fl.plan_face("P01", "FACE:soft",
                         pos_text="1girl, solo, café window",
                         neg_text="child, 3d face, tsurime")
        self.assertEqual(p["decision"], "blocked")
        self.assertTrue(any("POS не несёт" in i for i in p["issues"]))

    def test_missing_neg_guards_blocked(self):
        p = fl.plan_face("P01", "FACE:core",
                         pos_text="stylized 2D anime face, rooftop",
                         neg_text="child, loli")
        self.assertEqual(p["decision"], "blocked")
        self.assertTrue(any("NEG не несёт" in i for i in p["issues"]))

    def test_redundant_accent_note_not_block(self):
        """PHASE A 2026-12-27: акцент, уже несущийся профилем (soft+tareme),
        — сигнал выбора (note/warn), а не структурный блок. Легальный токен
        при полной доставке не должен блокироваться внутренним дублем."""
        p = fl.plan_face(
            "P01", "FACE:soft+tareme",
            pos_text="1girl, adult woman, solo, stylized 2D anime face, "
                     "tareme, small nose, small mouth, café window",
            neg_text="child, loli, 3d face, realistic facial structure, tsurime")
        self.assertEqual(p["decision"], "ok")
        self.assertEqual(p["issues"], [])
        self.assertTrue(any("дубль юнита" in n for n in p["notes"]))

    def test_incompatible_pair_still_blocked(self):
        p = fl.plan_face(
            "P01", "FACE:sharp+tareme",
            pos_text="stylized 2D anime face, tsurime, narrowed eyes, "
                     "sharp jawline, tareme, rooftop",
            neg_text="child, loli, 3d face, realistic facial structure")
        self.assertEqual(p["decision"], "blocked")
        self.assertTrue(any("несовместимая пара" in i for i in p["issues"]))


class TestOcPriority(unittest.TestCase):
    def test_oc_without_token_no_profile(self):
        p = fl.plan_face("P01", None, is_oc_slot=True)
        self.assertEqual(p["decision"], "ok")
        self.assertIsNone(p["bundle"])
        self.assertTrue(any("канон лица VERBATIM" in n for n in p["notes"]))

    def test_oc_with_token_subordinate(self):
        p = fl.plan_face(
            "P01", "FACE:elegant", is_oc_slot=True,
            pos_text="stylized 2D anime face, long eyelashes, pointy chin, small nose",
            neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "ok")
        self.assertTrue(any("подчинён канону" in n for n in p["notes"]))

    def test_registry_records_oc_priority(self):
        self.assertIn("канон лица OC приоритетен", REGISTRY["compatibility"]["oc"])
        self.assertIn("не переписываются", REGISTRY["compatibility"]["oc"])


class TestRetroScan(unittest.TestCase):
    def test_retro_marker_in_face_slot_blocked(self):
        p = fl.plan_face(
            "P01", "FACE:core",
            pos_text="stylized 2D anime face, 1980s jacket, rooftop",
            neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "blocked")
        self.assertTrue(any("retro-маркер" in i for i in p["issues"]))

    def test_intentional_retro_escape(self):
        p = fl.plan_face(
            "P01", "FACE:core",
            pos_text="stylized 2D anime face, 1980s jacket [INTENTIONAL RETRO], rooftop",
            neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "ok")

    def test_slot_without_face_token_not_scanned(self):
        # T5-60 P16 «wrong-timeline-selfie-80s-outfit»: ретро-концепт без FACE
        text = (ROOT / "batches" / "T5-60.md").read_text(encoding="utf-8")
        s = fl.batch_scan(text)
        self.assertEqual(s["issues"], [])
        self.assertEqual(s["slots_with_face"], 0)


class TestYearAudit(unittest.TestCase):
    def test_year_marker_note_not_block(self):
        p = fl.plan_face(
            "P01", "FACE:core",
            pos_text="stylized 2D anime face, rooftop, year 2025",
            neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "ok")
        self.assertTrue(any("year-маркер" in n for n in p["notes"]))

    def test_year_scan_variants(self):
        for marker in ("year 2025", "year 2026", "recent", "newest"):
            self.assertIsNotNone(fl.YEAR_POS_RE.search(marker), marker)
        self.assertIsNone(fl.YEAR_POS_RE.search("new year party"))

    def test_year_audit_config(self):
        ya = REGISTRY["year_audit"]
        self.assertIn("может откатывать", ya["author_observation"])
        self.assertEqual(len(ya["matrix_b_arms"]), 5)
        self.assertIn("не включать", ya["rule"])
        self.assertIn("не переносить", ya["semantics_warning"])

    def test_repo_has_no_year_tags_in_batches(self):
        year = re.compile(r"\byear 20\d{2}\b|\bnewest\b|\brecent\b", re.I)
        for f in (ROOT / "batches").glob("*.md"):
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.startswith("POS:"):
                    self.assertIsNone(year.search(line),
                                      f"{f.name}: годовой маркер в POS")


class TestBatchScan(unittest.TestCase):
    FIXTURE = """# THREAD 5.1 FLASH — Batch FLASH-TEST: «FACE DEMO» — БАТЧ (данбуру-формат · Flash UI pack · FLASH)

P01 — soft-tea (VOLT · R · FACE:soft)
THESIS: мягкое лицо
POS: 1girl, solo, stylized 2D anime face, tareme, small nose, small mouth, café
NEG: low quality, 3d face, realistic facial structure, tsurime

P02 — sharp-alley (NICHE · R · FACE:sharp)
THESIS: острое лицо
POS: 1girl, solo, stylized 2D anime face, tsurime, narrowed eyes, sharp jawline, alley
NEG: low quality, 3d face, realistic facial structure, tareme

P03 — off-test (EXP · R · FACE:off)
THESIS: off-тест
POS: 1girl, solo, studio
NEG: low quality

P04 — plain (VOLT · PG-13)
THESIS: без face-слоя
POS: 1girl, solo, rooftop
NEG: low quality
"""

    def test_scan_counts(self):
        s = fl.batch_scan(self.FIXTURE)
        self.assertEqual(s["total_slots"], 4)
        self.assertEqual(s["slots_with_face"], 2)
        self.assertEqual(s["slots_face_off"], 1)
        self.assertEqual(s["slots_no_face"], 1)
        self.assertEqual(s["profile_counts"], {"soft": 1, "sharp": 1})
        self.assertEqual(s["issues"], [])

    def test_scan_unknown_token_issue(self):
        s = fl.batch_scan(self.FIXTURE.replace("FACE:sharp", "FACE:retro"))
        self.assertTrue(any("FACE:retro" in i for i in s["issues"]))

    def test_summary_line(self):
        line = fl.batch_summary_line(self.FIXTURE)
        self.assertIn("2 слот(ов) с FACE", line)
        self.assertIn("информационно, не гейт", line)

    def test_existing_shelves_face_expectations(self):
        """Полка FLASH: B01/B02 и T5-59/60 — без FACE-токенов; B03 (WETWARE,
        задача автора 2026-12-27) — 20 слотов с FACE (core×12, soft×3,
        elegant×2, dreamy×1, mature×1, sharp×1) + 1 FACE:off. Issues 0 везде."""
        EXPECTED_FACE_SLOTS = {
            "FLASH-B01.md": 0,
            "FLASH-B02.md": 0,
            "FLASH-B03.md": 20,
            "FLASH-B04.md": 22,
            # ремонтный пакет автора 2026-12-29: off-пара F05-18/19 распущена
            # (F05-19 → elegant+sanpaku), F05-18 остался единственным off
            "FLASH-B05.md": 23,
            # B06 DEUS EX MACHINA (2026-12-30): явный FACE:lite во всех 30
            # MAIN/EXP слотах (акценты: jitome F06-16, sanpaku F06-27),
            # OC-тройка без токена — канон VERBATIM
            "FLASH-B06.md": 30,
            # B07 GOBLIN'S FEAST (2026-12-31): FACE:lite во всех 30 MAIN/EXP
            # слотах (акценты: jitome F07-10, sanpaku F07-23, long-eyelashes
            # F07-31 — кап 1), OC-тройка без токена — канон VERBATIM;
            # sidecar FLASH-B07-TSUBAKI35-22.md — вне реестра (0 FACE)
            "FLASH-B07.md": 30,
            # B08 ROOT ACCESS (2027-01-02): FACE:lite во всех 30 MAIN/EXP
            # слотах (акценты: narrowed-eyes F08-05, sparkling-eyes F08-15,
            # half-closed-eyes F08-24 — кап 1), OC-тройка без токена — канон
            # VERBATIM; пересобранный sidecar — вне реестра (0 FACE)
            "FLASH-B08.md": 30,
        }
        for f in list((ROOT / "batches").glob("T5-*.md")) + \
                 [p for p in (ROOT / "batches").glob("FLASH-*.md")
                  if "PROVENANCE" not in p.name]:
            s = fl.batch_scan(f.read_text(encoding="utf-8"))
            expected = EXPECTED_FACE_SLOTS.get(f.name, 0)
            self.assertEqual(s["slots_with_face"], expected,
                             f"{f.name}: FACE-слотов {s['slots_with_face']}, ожидалось {expected}")
            self.assertEqual(s["issues"], [], f.name)


class TestFaceStructureVariability(unittest.TestCase):
    """v1.1.0 (FLASH-B04 PART 1): структурная вариативность лица.

    - Матрица C в docs/FACELOCK-CONTROL.md: arms D0–D6, условия одинаковые,
      меняется только face-слой; доставка каждого arm зелёная до рендера;
    - противоположности структуры лица блокируются несовместимой парой;
    - производственная проводка: B04 несёт структурные акценты в слотах.
    """

    DOC = (ROOT / "docs" / "FACELOCK-CONTROL.md").read_text(encoding="utf-8")

    def _matrix_c_arms(self) -> dict[str, tuple[str, str, str]]:
        sec = self.DOC.split("## Матрица C", 1)[1].split("## Оценка", 1)[0]
        arms: dict[str, tuple[str, str, str]] = {}
        for block in re.split(r"^### ", sec, flags=re.M)[1:]:
            head = block.splitlines()[0]
            token_m = re.search(r"FACE:[a-z+-]+", head)
            texts = re.findall(r"```text\n(.*?)```", block, flags=re.S)
            self.assertTrue(token_m, f"в arm нет токена: {head}")
            self.assertEqual(len(texts), 2, f"arm без POS/NEG-пар: {head}")
            arms[head.split(" —")[0].strip()] = (token_m.group(0), texts[0], texts[1])
        return arms

    def test_matrix_c_doc_arms(self):
        self.assertIn("Матрица C", self.DOC)
        arms = self._matrix_c_arms()
        self.assertEqual(set(arms), {"D0", "D1", "D2", "D3", "D4", "D5", "D6"})
        # каждый arm: доставка зелёная (юниты токена в POS, гарды в NEG)
        for name, (token, pos, neg) in arms.items():
            p = fl.plan_face(f"Матрица C {name}", token,
                             pos_text=pos, neg_text=neg)
            self.assertEqual(p["decision"], "ok",
                             f"{name}: {p['issues']}")

    def test_opposite_structure_pair_blocked(self):
        b = fl.slot_face_bundle("FACE:core+round-face+slender-face")
        self.assertTrue(any("несовместимая пара" in i for i in b["issues"]))
        p = fl.plan_face("P01", "FACE:core+round-face+slender-face",
                         pos_text="stylized 2D anime face, round face, slender face",
                         neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "blocked")

    def test_new_structure_units_valid(self):
        # новые юниты: без ретро/морды/исключённых тегов — validate() уже
        # проверяет весь реестр; здесь проверяем статусы и группы
        new_ids = {"round-face", "slender-face", "full-cheeks", "hollow-cheeks",
                   "thick-eyebrows", "thin-eyebrows", "defined-nose",
                   "full-lips", "soft-jawline", "soft-chin"}
        by_id = {a["id"]: a for a in fl.accents()}
        for aid in new_ids:
            self.assertEqual(by_id[aid]["status"], "hypothesis", aid)
        self.assertEqual(fl.validate(), [])

    def test_b04_wires_structure_accents(self):
        text = (ROOT / "batches" / "FLASH-B04.md").read_text(encoding="utf-8")
        s = fl.batch_scan(text)
        self.assertEqual(s["issues"], [])
        used_accents = [a for _, a in s["accent_counts"].items() if _]
        self.assertGreaterEqual(sum(s["accent_counts"].values()), 12,
                                "B04 должен нести структурные акценты в слотах")
        structure_used = {"round-face", "slender-face", "full-cheeks",
                          "hollow-cheeks", "thick-eyebrows", "thin-eyebrows",
                          "defined-nose", "full-lips", "soft-jawline"} & \
                         set(s["accent_counts"])
        self.assertGreaterEqual(len(structure_used), 6,
                                f"структурные акценты в проводке B04: {structure_used}")


class TestControlSeries(unittest.TestCase):
    """ADDENDUM §6: контрольная серия подготовлена до выбора базового Core."""

    DOC = (ROOT / "docs" / "FACELOCK-CONTROL.md").read_text(encoding="utf-8")

    def test_doc_exists_with_matrices(self):
        self.assertIn("Матрица A", self.DOC)
        self.assertIn("Матрица B", self.DOC)

    def test_matrix_a_rows(self):
        for c in ("C1", "C2", "C3"):
            for v in ("V0", "V1", "V2", "V3", "V4"):
                self.assertIn(f"### {c}-{v}", self.DOC, f"{c}-{v}")
        self.assertIn("обычное человеческое лицо", self.DOC)
        self.assertIn("R03 fox-kin", self.DOC)
        self.assertIn("Jellyfish-kin", self.DOC)

    def test_matrix_b_year_arms(self):
        for y in ("Y0", "Y1", "Y2", "Y3", "Y4"):
            self.assertIn(f"### {y}", self.DOC)
        for arm in ("year 2025", "year 2026", "recent", "newest"):
            self.assertIn(arm, self.DOC)

    def test_old_core_represented(self):
        # V1 несёт старую анатомию: FACE-ран хвостом + NEG-тройка с photorealistic
        self.assertIn("green anime eyes calm, small nose, small mouth", self.DOC)
        self.assertIn("photorealistic, 3d face, realistic facial structure", self.DOC)

    def test_species_guard_in_variants(self):
        # C2/C3 NEG несут видовые гарды во всех вариантах (Species-слой):
        # 5 вариантов × 2 персонажа (V1-тройка и V2-пара несут их как префикс базы)
        self.assertGreaterEqual(
            self.DOC.count("animal muzzle, furry face, animal snout"), 10)

    def test_evaluation_sheet(self):
        for crit in ("анимешность", "профиль", "не-фотореал", "не-клон",
                     "Species/OC целы"):
            self.assertIn(crit, self.DOC)
        self.assertIn("Журнал результатов", self.DOC)
        self.assertIn("seed", self.DOC)

    def test_not_proven_disclaimer(self):
        flat = re.sub(r"\s+", " ", self.DOC)
        self.assertIn("НЕ считается доказанно эффективным", flat)
        self.assertIn("вердикт автора", flat)


class TestPreflightGreen(unittest.TestCase):
    def test_preflight_exit_zero(self):
        import subprocess
        import sys
        r = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "preflight.py")],
            capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-500:])
        self.assertIn("facelock.json: Core POS", r.stdout)
        self.assertIn("FaceLock — 0 слот(ов)", r.stdout)
        self.assertIn("0 fail", r.stdout)


class TestRegistryWeight(unittest.TestCase):
    def test_registry_compact(self):
        size = (ROOT / "data" / "facelock.json").stat().st_size
        self.assertLess(size, 64 * 1024, f"реестр разросся: {size} B")


class TestFaceLockLite(unittest.TestCase):
    """v1.2.0 (NOAH §II, 2026-12-29): возврат к простой фейс-строке старой школы.

    Lite — дефолтный режим: одна строка POS в identity-зоне по шаблону T5-38/39,
    стиль-пара NEG без photorealistic, кап простых акцентов 1. Профили и
    Feature Accents 1.1.0 сохранены в реестре (материал 5.2) и в lite-слотах
    автоматически НЕ подключаются — только явным FACE-токеном.
    """

    def test_lite_mode_is_default(self):
        self.assertEqual(REGISTRY["default_mode"], "lite")
        self.assertEqual(fl.default_mode(), "lite")

    def test_lite_block_shape(self):
        lt = REGISTRY["lite"]
        self.assertEqual(lt["template"],
                         "stylized 2D anime face, <цвет> anime eyes <выражение>, "
                         "small nose, small mouth, <необязательный простой акцент>")
        self.assertEqual(lt["pos_skeleton"],
                         ["stylized 2D anime face", "anime eyes",
                          "small nose", "small mouth"])
        self.assertEqual(lt["neg_units"], ["3d face", "realistic facial structure"])
        self.assertEqual(lt["accent_cap"], 1)
        # в NEG-юнитах lite нет photorealistic (убран приказом 2026-12-12)
        self.assertNotIn("photorealistic", " ".join(lt["neg_units"]).lower())

    def test_lite_token_parse(self):
        t = fl.parse_token("FACE:lite")
        self.assertEqual(t, {"off": False, "profile": "lite",
                             "accents": [], "invalid": False})
        t2 = fl.parse_token("FACE:lite+jitome")
        self.assertFalse(t2["invalid"])
        self.assertEqual(t2["accents"], ["jitome"])
        # кап lite — 1: два акцента уже невалидны (даже если regex их пропускает)
        self.assertTrue(fl.parse_token("FACE:lite+jitome+sanpaku")["invalid"])

    def test_lite_bundle_no_profiles_or_accents_attached(self):
        b = fl.slot_face_bundle("FACE:lite")
        self.assertEqual(b["mode"], "lite")
        self.assertEqual(b["pos_units"],
                         ["stylized 2D anime face", "anime eyes",
                          "small nose", "small mouth"])
        self.assertEqual(b["neg_units"], ["3d face", "realistic facial structure"])
        self.assertEqual(b["issues"], [])
        # ни один профиль/структурный акцент в пакет не просочился
        for leak in ("tareme", "tsurime", "sparkling eyes", "sharp jawline",
                     "round face", "anime coloring"):
            self.assertNotIn(leak, " ".join(b["pos_units"]).lower(), leak)

    def test_lite_plus_single_accent(self):
        b = fl.slot_face_bundle("FACE:lite+jitome")
        self.assertEqual(b["pos_units"][-1], "jitome")
        self.assertEqual(b["issues"], [])

    def test_lite_delivery_ok(self):
        p = fl.plan_face(
            "P01", "FACE:lite",
            pos_text="1girl, adult woman, solo, stylized 2D anime face, "
                     "amber anime eyes calm, small nose, small mouth, rooftop",
            neg_text="child, loli, 3d face, realistic facial structure")
        self.assertEqual(p["decision"], "ok", p["issues"])
        self.assertTrue(any("FaceLock Lite" in n for n in p["notes"]))

    def test_lite_delivery_requires_colored_eyes(self):
        p = fl.plan_face(
            "P01", "FACE:lite",
            pos_text="1girl, solo, stylized 2D anime face, anime eyes calm, "
                     "small nose, small mouth, rooftop",
            neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "blocked")
        self.assertTrue(any("anime eyes" in i for i in p["issues"]))

    def test_lite_delivery_requires_expression(self):
        p = fl.plan_face(
            "P01", "FACE:lite",
            pos_text="1girl, solo, stylized 2D anime face, amber anime eyes, "
                     "small nose, small mouth, rooftop",
            neg_text="3d face, realistic facial structure")
        self.assertEqual(p["decision"], "blocked")
        self.assertTrue(any("выражения" in i for i in p["issues"]))

    def test_lite_validate_catches_photorealistic_neg(self):
        orig = fl._CACHE
        try:
            mutated = json.loads(json.dumps(REGISTRY))
            mutated["lite"]["neg_units"].append("photorealistic")
            fl._CACHE = mutated
            problems = fl.validate()
            self.assertTrue(any("photorealistic" in p for p in problems))
        finally:
            fl._CACHE = orig

    def test_lite_leak_note_when_profile_unit_in_pos(self):
        # NOAH §II: профиль 1.1.0 не должен прилипать к стандартному промпту
        p = fl.plan_face(
            "P01", "FACE:lite",
            pos_text="1girl, adult woman, solo, stylized 2D anime face, "
                     "tsurime, amber anime eyes calm, small nose, small mouth, rooftop",
            neg_text="child, loli, 3d face, realistic facial structure")
        self.assertEqual(p["decision"], "ok", p["issues"])
        leaks = [n for n in p["notes"] if "advisory" in n and "lite-слот" in n]
        self.assertTrue(leaks, p["notes"])
        self.assertIn("tsurime", leaks[0])
        self.assertIn("sharp", leaks[0])

    def test_lite_no_leak_note_for_clean_slot(self):
        p = fl.plan_face(
            "P01", "FACE:lite",
            pos_text="1girl, adult woman, solo, stylized 2D anime face, "
                     "amber anime eyes calm, small nose, small mouth, rooftop",
            neg_text="child, loli, 3d face, realistic facial structure")
        self.assertFalse(any("lite-слот" in n for n in p["notes"]), p["notes"])

    def test_lite_declared_accent_is_not_a_leak(self):
        # акцент, объявленный токеном, — легальная часть lite-строки, не лик
        p = fl.plan_face(
            "P01", "FACE:lite+jitome",
            pos_text="1girl, adult woman, solo, stylized 2D anime face, "
                     "jitome, amber anime eyes calm, small nose, small mouth, rooftop",
            neg_text="child, loli, 3d face, realistic facial structure")
        self.assertEqual(p["decision"], "ok", p["issues"])
        self.assertFalse(any("lite-слот" in n for n in p["notes"]), p["notes"])

    def test_audit_reports_lite(self):
        a = fl.audit()
        self.assertEqual(a["default_mode"], "lite")
        self.assertEqual(a["lite"]["pos_skeleton"],
                         ["stylized 2D anime face", "anime eyes",
                          "small nose", "small mouth"])
        self.assertEqual(a["lite"]["accent_cap"], 1)

    def test_full_mode_registry_intact(self):
        # материал 5.2: 5 профилей и 25 акцентов не удалены
        self.assertEqual(len(fl.profiles()), 5)
        self.assertEqual(len(fl.accents()), 25)


if __name__ == "__main__":
    unittest.main()

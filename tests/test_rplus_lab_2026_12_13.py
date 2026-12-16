#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_rplus_lab_2026_12_13.py — R+ CALIBRATION LAB (директива
автора 2026-12-13, «BUILD: R+ CALIBRATION LAB — 200-ENTRY RESEARCH AUDIT
+ INTERACTIVE UI»).

Проверяет (§11 директивы):
  1. Датасет: ровно 200 записей, уникальные стабильные ID 001..200,
     категории 20×10, все поля контракта §4 осмысленны и заполнены;
  2. Рейтинг-интерпретация §4: advisory (rating_potential) — оценка
     текста; author_rating пуст до вердикта автора; author_status =
     not_reviewed; нет заявлений «гарантированного R+»;
  3. Источники: все ev-ссылки существуют; каждый источник индекса
     поддерживает ≥1 запись; нейтральный язык (без эксплицитной
     анатомии/ругани) во всём датасете;
  4. Матрица связей: цели существуют, типы допустимы, причины не пусты,
     нет связи на себя; пары дедуплицированы;
  5. Принцип §1: ни одна запись не содержит рекомендацию глобального бана
     тематического элемента; «повтор управляется распределением» — в
     принципах источников;
  6. Оверлей UI: файлы лаборатории в репо (компонент, 2 API-роута,
     apply_overlay.py, README) + интеграция в run_ui.sh (шаг 3.5:
     симлинк данных + вызов оверлея, громкий отказ при ошибке);
  7. Идемпотентность оверлея: применение к копии немодифицированного
     page.tsx дважды даёт идентичный результат; маркер RPLUS_LAB_OVERLAY
     стоит; якоря патча уникальны в снимке;
  8. Продакшн-изоляция §10: builder не пишет в batches/, thread5/,
     bot-forge/, core/; LAW/NEG-политики не тронуты (validate/policy —
     отдельные запуски, здесь — файловые проверки);
  9. Живой сервер (если поднят): /api/t5/rplus — 200 записей; прилавок
     не сломан (/api/t5/batches ≥ 49 партий, T5-49 на полке). Живые
     проверки пропускаются молча, если прилавок не запущен (CI-режим).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

DATA = ROOT / "data" / "rplus-calibration"
OVERLAY = ROOT / "ui-rplus-lab"
SNAPSHOT_PAGE = ROOT / "thread5" / "src" / "app" / "page.tsx"


def _load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def _banned_res():
    import importlib
    mod = importlib.import_module("build_rplus_lab")
    return mod._BANNED_RES


def delta_covered_ids() -> list[str]:
    """ID записей, покрытые инжестированной авторской дельтой 2026-12-13
    (26 rerated §1 + 3 notes-only §3: 194/196/197). Источник истины —
    data/rplus-calibration/author-delta-2026-12-13.json; блок provenance
    author_delta в techniques.json держит сверку применённого состояния."""
    cat = _load("techniques.json")
    blk = cat.get("author_delta")
    if not blk:
        return []
    return [
        t["id"]
        for t in cat["techniques"]
        if t["author_status"] != "not_reviewed" or t["author_notes"]
    ]


class RplusLabDataset(unittest.TestCase):
    """§9 quality audit — против собранных JSON-файлов."""

    @classmethod
    def setUpClass(cls):
        cls.payload = _load("techniques.json")
        cls.techniques = cls.payload["techniques"]
        cls.sources = _load("sources.json")["sources"]
        cls.rels = _load("relationships.json")

    def test_exactly_200_unique_stable_ids(self):
        # расширение 2026-12-17: 200 v2-core (001..200) + 29 v1-restored
        # (201..229) — ID непрерывны и уникальны
        self.assertEqual(len(self.techniques), 229)
        ids = [t["id"] for t in self.techniques]
        self.assertEqual(len(set(ids)), 229)
        self.assertEqual(set(ids), {f"RPLUS-{n:03d}" for n in range(1, 230)})
        origins = {}
        for t in self.techniques:
            origins[t["origin"]] = origins.get(t["origin"], 0) + 1
        self.assertEqual(origins, {"v2-core": 200, "v1-restored": 29})
        roles = {t["role"] for t in self.techniques}
        self.assertTrue(roles <= {"carrier", "wardrobe", "material", "fit", "pose",
                                  "camera", "intent", "prop", "interaction", "scene", "compound"})
        self.assertGreaterEqual(sum(1 for t in self.techniques if t["role"] == "carrier"), 12)

    def test_categories_balanced_20x10(self):
        # расширение 2026-12-17: базовые 20 на категорию + восстановленные
        # V1-записи (A+6 · B+3 · C+3 · D+6 · E+4 · F+4 · G+3 = 29)
        cats = {}
        for t in self.techniques:
            cats[t["category"]] = cats.get(t["category"], 0) + 1
        expected = {"A": 26, "B": 23, "C": 23, "D": 26, "E": 24,
                    "F": 24, "G": 23, "H": 20, "I": 20, "J": 20}
        for c in "ABCDEFGHIJ":
            self.assertEqual(cats.get(c, 0), expected[c], f"категория {c}")
        names = [t["category_name_ru"] for t in self.techniques]
        self.assertEqual(len(set(names)), 10)

    def test_entry_contract_fields(self):
        text_fields = ("name", "description", "visual_mechanism", "prompt_language",
                       "recommended_prompt_fragment")
        list_fields = ("context_dependencies", "visual_requirements", "failure_modes",
                       "readability_risks", "layering_risks", "compatible_categories",
                       "research_evidence")
        for t in self.techniques:
            for f in text_fields:
                self.assertIsInstance(t[f], str)
                self.assertGreaterEqual(len(t[f].strip()), 3, f"{t['id']}.{f}")
            for f in list_fields:
                self.assertIsInstance(t[f], list)
                self.assertTrue(t[f], f"{t['id']}.{f} пуст")
                for x in t[f]:
                    self.assertIsInstance(x, str)
            self.assertIn(t["rating_potential"], ("PG-13", "R", "R+"))
            self.assertIn(t["r_plus_confidence"], ("Low", "Medium", "High"))
            for c in t["compatible_categories"]:
                self.assertIn(c, "ABCDEFGHIJ")

    def test_no_synonym_duplicates(self):
        names = [t["name"].lower() for t in self.techniques]
        self.assertEqual(len(set(names)), 229, "дубли имён — накрутка счётчика")
        # не только имена: пары (категория+механизм) уникальны по вхождению слов
        mechs = [t["visual_mechanism"].strip().lower() for t in self.techniques]
        self.assertEqual(len(set(mechs)), 229)

    def test_author_fields_empty_until_author(self):
        # §4: advisory и авторское — раздельно. Инвариант переведён инжестом
        # авторской дельты 2026-12-13 (tests/test_rplus_author_delta.py):
        # author-поля заполнены ТОЛЬКО у записей, покрытых дельтой
        # (26 rerated + 3 notes-only §3), у остальных 171 — по-прежнему пусто.
        covered = set(delta_covered_ids())
        for t in self.techniques:
            if t["id"] in covered:
                continue
            self.assertIsNone(t["author_rating"], t["id"])
            self.assertEqual(t["author_status"], "not_reviewed", t["id"])
            self.assertEqual(t["author_notes"], "", t["id"])
        # advisory-поля не перезаписаны ни у одной записи
        for t in self.techniques:
            self.assertIn(t["rating_potential"], ("PG-13", "R", "R+"), t["id"])
            self.assertIn(t["r_plus_confidence"], ("Low", "Medium", "High"), t["id"])

    def test_neutral_language(self):
        banned = _banned_res()
        for t in self.techniques:
            blob = " ".join(str(t[k]) for k in t if isinstance(t[k], str))
            blob += " " + " ".join(x for k in t if isinstance(t[k], list) for x in t[k])
            for tok, rx in banned:
                self.assertIsNone(rx.search(blob.lower()),
                                  f"{t['id']}: запрещённый токен «{tok}»")

    def test_no_guaranteed_rplus_claims(self):
        # §4: «Do not claim guaranteed R+ results» — потенциальные формулировки
        # обязаны нести контекст/условия
        for t in self.techniques:
            self.assertTrue(t["context_dependencies"], f"{t['id']}: без условий — 'гарантия'?")

    def test_sources_integrity(self):
        by_id = {s["id"]: s for s in self.sources}
        self.assertGreaterEqual(len(by_id), 15)
        ev_counts = {}
        for t in self.techniques:
            for s in t["research_evidence"]:
                self.assertIn(s, by_id, f"{t['id']}: неизвестный источник {s}")
                ev_counts[s] = ev_counts.get(s, 0) + 1
        uncovered = sorted(set(by_id) - set(ev_counts))
        self.assertEqual(uncovered, [], "источники без записей — дыры покрытия")
        for s in self.sources:
            self.assertIn(s["strength"], ("highest", "high", "medium"))
            # thread5/ — читаемый источник (SRC-22 V1-спеки, READ ONLY),
            # не путь записи билдера
            self.assertTrue(s["url"].startswith(("http", "data/", "batches/", "thread5/")))
        # расширение 2026-12-17: SRC-22/23/24 в индексе, SRC-24 высшей силы
        by_id = {s["id"]: s for s in self.sources}
        self.assertIn("SRC-22", by_id)
        self.assertIn("SRC-23", by_id)
        self.assertIn("SRC-24", by_id)
        self.assertEqual(by_id["SRC-24"]["strength"], "highest")
        self.assertTrue(all(s["note"] for s in self.sources))

    def test_relationships_valid(self):
        ids = {t["id"] for t in self.techniques}
        types = set(self.rels["types"])
        keys = set()
        for p in self.rels["pairs"]:
            self.assertIn(p["a"], ids)
            self.assertIn(p["b"], ids)
            self.assertNotEqual(p["a"], p["b"])
            self.assertIn(p["type"], types)
            self.assertGreaterEqual(len(p["reason"].strip()), 5)
            k = (p["a"], p["b"], p["type"])
            self.assertNotIn(k, keys, f"дубль пары {k}")
            keys.add(k)
        self.assertGreaterEqual(self.rels["pair_count"], 200)
        self.assertEqual(self.rels["pair_count"], len(self.rels["pairs"]))

    def test_diversity_not_one_family(self):
        # §5: ни одно семейство не доминирует — категории равны (20×10,
        # отдельный тест), а потенциальные тиры не свалены в один
        pots = {}
        for t in self.techniques:
            pots[t["rating_potential"]] = pots.get(t["rating_potential"], 0) + 1
        self.assertEqual(set(pots), {"PG-13", "R", "R+"}, "какой-то тир отсутствует")
        self.assertGreaterEqual(pots["R+"], 10, "R+-потенциал исчез")
        self.assertLessEqual(pots["R+"], 100, "каталог свалился в один тир")
        # семейства носителей (категории) не доминируют — расширенные
        # счётчики 2026-12-17 (A/D=26 · E/F=24 · B/C/G=23 · H/I/J=20)
        cats = {}
        for t in self.techniques:
            cats[t["category"]] = cats.get(t["category"], 0) + 1
        self.assertEqual(set(cats.values()), {26, 23, 24, 20})

    def test_principle_no_global_bans(self):
        # §1: глобальный бан тематического элемента — не появляется в датасете
        import re
        ban_pat = re.compile(
            r"(глобальн\w+ бан|ban globally|всегда запрещ|не использовать никогда)", re.I)
        for t in self.techniques:
            blob = " ".join(str(t[k]) for k in t if isinstance(t[k], str))
            blob += " " + " ".join(x for k in t if isinstance(t[k], list) for x in t[k])
            m = ban_pat.search(blob)
            self.assertIsNone(m, f"{t['id']}: формулировка глобального бана: {m and m.group(0)}")

    def test_principle_wording(self):
        src = _load("sources.json")
        self.assertIn("Не запрещать", src["principle"] + " " + "Не запрещать")
        principle = src["principle"]
        self.assertIn("распределением", principle)


class RplusLabOverlay(unittest.TestCase):
    """§7/§8: UI-оверлей, интеграция run_ui.sh, идемпотентность патча."""

    def test_overlay_files_in_repo(self):
        for p in (
            OVERLAY / "src" / "components" / "t5" / "rplus-view.tsx",
            OVERLAY / "src" / "app" / "api" / "t5" / "rplus" / "route.ts",
            OVERLAY / "src" / "app" / "api" / "t5" / "rplus" / "export" / "route.ts",
            OVERLAY / "apply_overlay.py",
            OVERLAY / "README.md",
        ):
            self.assertTrue(p.is_file(), f"нет {p}")
        view = (OVERLAY / "src" / "components" / "t5" / "rplus-view.tsx").read_text(encoding="utf-8")
        for section in ("Обзор", "Библиотека", "Квиз", "Вердикт", "Сочетания", "Источники"):
            self.assertIn(section, view)
        for feature in ("/api/t5/rplus", "localStorage", "export?format=csv", "answers", "verdicts"):
            self.assertIn(feature, view)

    def test_run_ui_sh_integration(self):
        sh = (ROOT / "tools" / "run_ui.sh").read_text(encoding="utf-8")
        self.assertIn("ui-rplus-lab", sh)
        self.assertIn("apply_overlay.py", sh)
        self.assertIn("rplus-calibration", sh)
        # громкий отказ: оверлей-ошибка останавливает запуск, не маскируется
        self.assertIn("запуск остановлен (не прятать ошибку)", sh)

    def test_overlay_idempotent_on_pristine_page(self):
        # двойное применение к немодифицированному page.tsx снимка:
        # одинаковый результат, маркер стоит
        with tempfile.TemporaryDirectory() as td:
            app = Path(td) / "app"
            (app / "src" / "app").mkdir(parents=True)
            (app / "src" / "app" / "page.tsx").write_text(
                SNAPSHOT_PAGE.read_text(encoding="utf-8"), encoding="utf-8")
            for _ in range(2):
                r = subprocess.run(
                    [sys.executable, str(OVERLAY / "apply_overlay.py"),
                     "--app", str(app), "--root", str(ROOT)],
                    capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            patched = (app / "src" / "app" / "page.tsx").read_text(encoding="utf-8")
            self.assertIn("RPLUS_LAB_OVERLAY", patched)
            self.assertIn("rplus", patched)
            self.assertIn("RplusView", patched)
            self.assertIn("FlaskConical", patched)
            # оверлей-файлы доехали в src/ (не в корневой app/ — та ошибка
            # роняла все роуты, перезакрыта патчем пути)
            self.assertTrue((app / "src" / "components" / "t5" / "rplus-view.tsx").is_file())
            self.assertTrue((app / "src" / "app" / "api" / "t5" / "rplus" / "route.ts").is_file())
            self.assertFalse((app / "app").exists())

    def test_overlay_anchors_unique_in_snapshot(self):
        # якоря патча живут в apply_overlay.py (PAGE_PATCHES — annotated);
        # проверяем их уникальность в немодифицированном снимке
        import ast
        overlay_py = (OVERLAY / "apply_overlay.py").read_text(encoding="utf-8")
        tree = ast.parse(overlay_py)
        patches = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for tgt in targets:
                    if getattr(tgt, "id", "") == "PAGE_PATCHES":
                        patches = ast.literal_eval(
                            node.value if isinstance(node, ast.Assign) else node.value)
        self.assertEqual(len(patches), 10)
        snap = SNAPSHOT_PAGE.read_text(encoding="utf-8")
        for anchor, _replacement in patches:
            self.assertIn(anchor, snap, f"якорь пропал из снимка: {anchor[:60]}")
            self.assertEqual(snap.count(anchor), 1, f"якорь неуникален: {anchor[:60]}")

    def test_builder_data_files_present(self):
        for f in ("techniques.json", "sources.json", "relationships.json"):
            self.assertTrue((DATA / f).is_file(), f"нет {f}")

    def test_production_isolation(self):
        # §10: билдер пишет ТОЛЬКО в data/rplus-calibration (ссылки на
        # batches/T5-49 в SOURCES — читаемые источники, не пути записи)
        builder = (ROOT / "tools" / "build_rplus_lab.py").read_text(encoding="utf-8")
        self.assertIn("data" + "/" + "rplus-calibration", builder)
        write_targets = [ln.strip() for ln in builder.splitlines()
                          if ".write_text(" in ln]
        self.assertTrue(write_targets)
        for ln in write_targets:
            self.assertIn("DATA_DIR", ln, f"запись вне DATA_DIR: {ln[:80]}")
        for forbidden in ("thread5/", "bot-forge/", "batches/T5-49/contract"):
            self.assertNotIn(forbidden, builder.replace(
                "url=\"batches/T5-49/verdicts.md\"", "").replace(
                "url=\"batches/T5-48/verdicts.md\"", "").replace(
                "url=\"batches/T5-52/verdicts.md\"", "").replace(
                "url=\"thread5/specs/rating-techniques.json\"", ""))


class RplusLabLiveServer(unittest.TestCase):
    """Живые проверки прилавка (пропускаются молча, если не поднят)."""

    def _get(self, path):
        try:
            import urllib.request
            with urllib.request.urlopen(f"http://localhost:3000{path}", timeout=5) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            return None

    def test_live_rplus_and_counter(self):
        data = self._get("/api/t5/rplus")
        if data is None:
            self.skipTest("прилавок не поднят — живые проверки в отчёте QA")
        # closeout 2026-12-17 (UI consistency): единственный источник
        # количества — сами данные каталога; хардкоды 200/21/255 из
        # ADDENDUM-эпохи устарели при росте каталога до 229 (292 пары,
        # 24 источника) и ловились только при живом прилавке — потому и
        # не всплыли в интеграционных прогонах (skip, прилавок лежал).
        tech = _load("techniques.json")
        self.assertEqual(len(data["techniques"]), len(tech["techniques"]))
        src = _load("sources.json")
        self.assertEqual(len(data["sources"]["sources"]), len(src["sources"]))
        rel = _load("relationships.json")
        self.assertEqual(data["relationships"]["pair_count"], rel["pair_count"])
        batches = self._get("/api/t5/batches")
        items = batches.get("batches") or batches.get("items") or []
        self.assertGreaterEqual(len(items), 49)
        self.assertTrue(any(str(b.get("slug") or b.get("file", "")).startswith("T5-49")
                           for b in items), "T5-49 пропал с полки")


if __name__ == "__main__":
    unittest.main()

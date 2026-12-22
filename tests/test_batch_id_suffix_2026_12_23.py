#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_batch_id_suffix_2026_12_23.py — Stage A импорта T5-58-VOLT-2
(бриф автора §7.1.3: минимальное расширение паттерна batch_id для
безопасного суффиксного ID при НЕТРОНУТОЙ сортировке/истории).

Контракт под теста:
- паттерн `^T5-[0-9]+(?:-[A-Z0-9-]+)?$` пускает T5-58-VOLT-2 (первый
  schema-валидный суффиксный ID; исторический каталог T5-42-beta несёт
  в contract.json базовый «T5-42» — суффикс beta жил только в slug, поэтому
  регрессий истории нет), не пускает мусор (lowercase, пустой суффикс);
- jsonschema-валидация синтетического ПОЛНОГО контракта с batch_id
  T5-58-VOLT-2 проходит на расширенной схеме (33 concepts/slots);
- сортировка _batch_sort_key: T5-57 < T5-58 < T5-58-VOLT-2 < T5-59 и
  T5-42-beta < T5-43 (суффикс — вариация того же номера);
- НЕПРИКОСНОВЕННАЯ ГРАНИЦА пакета (§0 брифа): все 10 файлов старого
  batches/T5-58/ фиксируются SHA-256 манифестом — любое изменение старой
  партии (contract/POS/NEG/concepts/receipts/verdicts/промпты) ловится
  этим тестом с момента Stage A."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PATTERN = json.loads(
    (ROOT / "schemas" / "batch-contract.schema.json").read_text(encoding="utf-8")
)["properties"]["batch_id"]["pattern"]

# Манифест-граница старого T5-58 (Stage A, 2026-12-23; бриф §0:
# «существующий batches/T5-58/ остаётся ровно таким, каким он был»).
OLD_T5_58_SHA256 = {
    "T5-58.md": "bfb6f2ad28f2fc9345a98a5ba52c7c5776a667828be04fed01e7ef581cb430ee",
    "brief.md": "d1bc0460debcc3cce2bc8d111d8ee116917afe42f87f967b8854fbba870f30f0",
    "concepts.md": "76479e3d809ab945edf9323fdfdd820444f050eb07955c26a67dde4f639e0160",
    "contract.json": "3bc5ec2e9c5e7f0aab18d12535746f7c19f9f6fa01602857ac902c056483ca5e",
    "exp-protocols.md": "adfa0605aea2a52ff94132d8bd9522effbf047eef319444102a0d57e84bdb10f",
    "gate-report.md": "b27a32eb9511e3dff1d0e143fd1cdc3b9a52a3fba27cd26996132e74b7240a27",
    "rating-table.md": "707805217a5333b8beb3aff7b1f5dbcc04191cd777c95ab3395033b59879c500",
    "receipt.json": "4d22a7d6d4d029a555e0a64772fde6bbcaa17b0d0e1088b1b062851cf79b6564",
    "traceability.json": "b0da4f2033b8e0b2360699da1b5ffeaa56c4e2f8366bfcde9e503d08cca3d858",
    "verdicts.md": "0d177cf1d7b604895d895cb4c25f7fcf43b6c91b6ef60d57b00eea0a1e33f280",
}


class TestBatchIdPattern(unittest.TestCase):
    """§7.1.3: суффиксный ID проходит, мусор — нет."""

    def test_accepts(self):
        for bid in ("T5-58", "T5-42", "T5-58-VOLT-2", "T5-58-A-2"):
            self.assertRegex(bid, PATTERN, bid)

    def test_rejects(self):
        for bid in ("T5-58-volt-2", "T5-42-beta", "T5-58-", "T5--58",
                    "T5-58x", "T5-", "t5-58", "T5-58 VOLT-2", "VOLT-2"):
            self.assertNotRegex(bid, PATTERN, bid)

    def test_superset_of_old_pattern(self):
        """Расширение — надмножество старого `^T5-[0-9]+$`: исторические
        валидные ID не теряются."""
        old = "^T5-[0-9]+$"
        for bid in ("T5-01", "T5-42", "T5-58", "T5-999"):
            self.assertRegex(bid, old)
            self.assertRegex(bid, PATTERN, bid)

    def test_jsonschema_synthetic_suffix_contract(self):
        """Синтетический полный контракт с batch_id T5-58-VOLT-2 валиден
        на расширенной схеме (33 concepts + 33 slots, минимальные поля)."""
        import referencing
        import referencing.jsonschema
        from jsonschema import Draft7Validator
        main = json.loads(
            (ROOT / "schemas" / "batch-contract.schema.json").read_text(encoding="utf-8"))
        resources = []
        for name in ("character.schema.json", "concept.schema.json",
                     "slot.schema.json", "batch-contract.schema.json"):
            s = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
            resources.append((s["$id"],
                              referencing.jsonschema.DRAFT7.create_resource(s)))
        registry = referencing.Registry().with_resources(resources)
        contract = {
            "batch_id": "T5-58-VOLT-2",
            "title": "SUBLIMINAL — VOLT 2",
            "mode": "CLOCK",
            "theme": {"name": "SUBLIMINAL"},
            "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
            "rotation_window": {"batches": [], "palettes": [], "poses": [],
                                "y_cards": []},
            "concepts": [{
                "id": f"P{i:02d}", "class": "MAIN", "character_id": None,
                "situation": "situation verb with a distinct object here",
                "action": "action sentence with object and motion here",
                "carrier_family": "family", "beat": "deal",
                "exposure_intent": "R+",
                "recipe": {"y_card": None, "shot": "D3", "angle": "A05",
                           "framing": "F2"},
                "palette_id": "",
            } for i in range(1, 34)],
            "slots": [{
                "id": f"P{i:02d}", "concept_ref": f"P{i:02d}",
                "pos": {},
            } for i in range(1, 34)],
        }
        Draft7Validator(main, registry=registry).validate(contract)


class TestOldT5_58Boundary(unittest.TestCase):
    """Граница пакета: старый T5-58 байт-в-байт (10 файлов)."""

    def test_manifest_sha256(self):
        for fname, sha in OLD_T5_58_SHA256.items():
            p = ROOT / "batches" / "T5-58" / fname
            self.assertTrue(p.is_file(), f"файл границы пропал: {fname}")
            actual = hashlib.sha256(p.read_bytes()).hexdigest()
            self.assertEqual(
                actual, sha,
                f"СТАРАЯ ПАРТИЯ T5-58 ИЗМЕНЕНА: {fname} "
                f"(было {sha[:16]}…, стало {actual[:16]}…) — запрет §0 брифа")

    def test_no_extra_files_in_old_batch(self):
        actual = sorted(
            p.name for p in (ROOT / "batches" / "T5-58").iterdir()
            if p.is_file())
        self.assertEqual(
            actual, sorted(OLD_T5_58_SHA256),
            f"в старом T5-58 появился новый файл: {set(actual) - set(OLD_T5_58_SHA256)}")


class TestBatchSortKeySuffix(unittest.TestCase):
    """Сортировка не меняется: суффикс идёт после базового номера."""

    def test_order(self):
        from core.policy import _batch_sort_key as k
        seq = ["T5-57", "T5-58", "T5-58-VOLT-2", "T5-59"]
        keys = [k(s) for s in seq]
        self.assertEqual(keys, sorted(keys))
        self.assertLess(k("T5-42-beta"), k("T5-43"))
        self.assertLess(k("T5-58"), k("T5-58-VOLT-2"))
        self.assertLess(k("T5-58-VOLT-2"), k("T5-59"))


class TestExportSlugInvariant(unittest.TestCase):
    """Slug прилавка == batch_id (прецедент T5-42-beta на полке)."""

    def test_bridge_slug_is_batch_id(self):
        import inspect
        from tools.export_v2_ui import build_bridge
        src = inspect.getsource(build_bridge)
        self.assertIn('"slug": batch_id', src)


if __name__ == "__main__":
    unittest.main()

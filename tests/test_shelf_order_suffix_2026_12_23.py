# -*- coding: utf-8 -*-
"""Регрессионные тесты ночи 3.0, стадия 2/3 (2026-12-23): суффиксные
batch_id на полке прилавка (JS-сторона).

Класс дефекта (находка №2 аудита стадии 1,
ops/night-shift/audits/2026-12-23-post-integration-audit.md §3):
SHELF_NUM_RE/shelfOrder runtime-копии (снимок thread5/src/lib/t5/store.ts,
эпоха V1) не терпят суффиксные хвосты «-SUFFIX»: «T5-58-VOLT-2.md» не
матчится → fallback a.localeCompare(b), где «-» < «.» → T5-58-VOLT-2
встаёт на полке ПЕРЕД T5-58 против канона python _batch_sort_key
(core/policy.py). Регресс создан schema-расширением batch_id Stage A
T5-58-VOLT-2 (28d569b) — python-сторона получила 8 регресс-тестов
(tests/test_batch_id_suffix_2026_12_23.py), JS-компаратор полки — нет.

Фикс — аддитивный оверлей runtime-копии tools/overlay_shelf_order.py
(прецедент overlay_sfw_rating.py; снимок READ ONLY не редактируется),
подключён лаунчером tools/run_ui.sh этапом 2.65.

Не тестируется здесь (вне скоупа): полная развёртка .runtime-ui-app
(лаунчер) и питание страниц (node_modules) — оверлей патчит только
src/lib/t5/store.ts, для проверки достаточно минимальной копии файла.
"""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERLAY = ROOT / "tools" / "overlay_shelf_order.py"
SNAPSHOT_STORE = ROOT / "thread5" / "src" / "lib" / "t5" / "store.ts"

REGEX_NEW = r"const SHELF_NUM_RE = /^(T5|SO)-(\d+)(R)?(?:-([A-Za-z0-9-]+))?(?=\.|$)/iu;"

# ожидаемый порядок полки (канон _batch_sort_key + сохранённые инварианты)
EXPECTED_CASES = (
    # (вход, ожидаемый порядок) — вход специально не отсортирован
    (["T5-58-VOLT-2.md", "T5-57.md", "T5-59.md", "T5-58.md"],
     ["T5-57.md", "T5-58.md", "T5-58-VOLT-2.md", "T5-59.md"]),
    (["T5-43.md", "T5-42-beta.md"],
     ["T5-42-beta.md", "T5-43.md"]),
    (["T5-100.md", "T5-9.md", "T5-10.md"],
     ["T5-9.md", "T5-10.md", "T5-100.md"]),
    (["T5-05R.md", "T5-05.md"],
     ["T5-05.md", "T5-05R.md"]),
    (["T5-05R.md", "T5-05-VOLT.md"],
     ["T5-05-VOLT.md", "T5-05R.md"]),
    (["T5-58-VOLT-3.md", "T5-58-VOLT-2.md"],
     ["T5-58-VOLT-2.md", "T5-58-VOLT-3.md"]),
)


def _run_overlay(app: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["python3", str(OVERLAY), "--app", str(app)],
        capture_output=True, text=True, timeout=60)


def _apply_overlay_to_minimal_copy(tmp: Path) -> Path:
    """Минимальная runtime-копия: оверлей патчит только store.ts."""
    store_dir = tmp / "src" / "lib" / "t5"
    store_dir.mkdir(parents=True)
    shutil.copy(SNAPSHOT_STORE, store_dir / "store.ts")
    return tmp


def _patched_comparator_js(store_text: str) -> str:
    """Экстракция патченного компаратора для node-прогона (TS-аннотации
    сигнатуры снимаются; тело — чистый JS)."""
    start = store_text.index("const SHELF_NUM_RE")
    end = store_text.index("/** числовой ключ батча")
    block = store_text[start:end]
    block = block.replace(
        "export function shelfOrder(a: string, b: string): number {",
        "function shelfOrder(a, b) {")
    block = block.replace("export const", "const")
    assert "function shelfOrder(a, b) {" in block, \
        "экстракция компаратора сломалась — store.ts задрейфовал"
    return block


class TestShelfOrderOverlay(unittest.TestCase):
    """Оверлей полки: применение, идемпотентность, громкий FAIL."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.app = _apply_overlay_to_minimal_copy(Path(self._tmp.name))
        self.snapshot_sha_before = self._sha()
        self.addCleanup(self._tmp.cleanup)

    @staticmethod
    def _sha() -> str:
        import hashlib
        return hashlib.sha256(SNAPSHOT_STORE.read_bytes()).hexdigest()

    def test_snapshot_read_only(self):
        """Снимок thread5/ не изменился после применения оверлея."""
        self.addCleanup(self._assert_snapshot_untouched)
        proc = _run_overlay(self.app)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("SHELF-ORDER-оверлей: OK", proc.stdout)

    def _assert_snapshot_untouched(self):
        self.assertEqual(self._sha(), self.snapshot_sha_before,
                         "снимок thread5/src/lib/t5/store.ts был изменён")

    def test_overlay_patches_store(self):
        """Патч применён: суффикс-группа в regex + правило канона."""
        proc = _run_overlay(self.app)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        patched = (self.app / "src" / "lib" / "t5" / "store.ts").read_text(
            encoding="utf-8")
        self.assertIn(REGEX_NEW, patched,
                      "SHELF_NUM_RE не получил суффикс-группу")
        self.assertIn("const ta = (ma[3] ?? '')", patched,
                      "правило канона не вставлено в shelfOrder")
        # правило R-суффикса сохранено (инвариант «T5-05R после T5-05»)
        self.assertIn("T5-05R после T5-05", patched)

    def test_overlay_idempotent(self):
        """Повторный запуск ничего не меняет (прецедент overlay_sfw_rating)."""
        self.addCleanup(self._assert_snapshot_untouched)
        self.assertEqual(_run_overlay(self.app).returncode, 0)
        first = (self.app / "src" / "lib" / "t5" / "store.ts").read_bytes()
        second_run = _run_overlay(self.app)
        self.assertEqual(second_run.returncode, 0,
                         second_run.stdout + second_run.stderr)
        self.assertIn("пропускаю", second_run.stdout,
                      "второй прогон должен пропустить по маркерам")
        self.assertEqual(
            (self.app / "src" / "lib" / "t5" / "store.ts").read_bytes(), first,
            "повторный прогон оверлея изменил файл")

    def test_overlay_fails_loud_on_drift(self):
        """Дрейф якоря — громкий FAIL, не тихий пропуск."""
        self.addCleanup(self._assert_snapshot_untouched)
        store = self.app / "src" / "lib" / "t5" / "store.ts"
        text = store.read_text(encoding="utf-8")
        drifted = text.replace(
            "const SHELF_NUM_RE = /^(T5|SO)-(\\d+)(R)?(?=\\.|$)/iu;",
            "const SHELF_NUM_RE = /^(T5|SO)-(\\d+)(R)?(?=\\.|$)/u;  // drift")
        store.write_text(drifted, encoding="utf-8")
        proc = _run_overlay(self.app)
        self.assertEqual(proc.returncode, 1,
                         "дрейф якоря должен давать exit 1")
        self.assertIn("FAIL", proc.stdout + proc.stderr)

    def test_overlay_fail_without_runtime_copy(self):
        """Нет runtime-копии — громкая ошибка, не тихий успех."""
        proc = _run_overlay(Path(self._tmp.name) / "нет-такого")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("FAIL", proc.stdout + proc.stderr)


class TestPatchedComparatorMatchesPythonCanon(unittest.TestCase):
    """Патченный JS-компаратор сортирует полку как python-канон.

    Проверка через node (реальный JS, не реимплементация): экстракция
    блока shelfOrder из патченного store.ts + прогон сортировок.
    """

    @classmethod
    def setUpClass(cls):
        if shutil.which("node") is None:
            raise unittest.SkipTest(
                "node недоступен — JS-компаратор проверять нечем "
                "(честный пропуск среды, канон skip-учёта сьютов)")
        cls._tmp = tempfile.TemporaryDirectory()
        cls.app = _apply_overlay_to_minimal_copy(Path(cls._tmp.name))
        proc = _run_overlay(cls.app)
        if proc.returncode != 0:
            cls._tmp.cleanup()
            raise RuntimeError(f"оверлей не применился: {proc.stdout}")
        store = (cls.app / "src" / "lib" / "t5" / "store.ts").read_text(
            encoding="utf-8")

        harness = """
const cases = __CASES__;
let fail = 0;
for (const [input, expected] of cases) {
  const got = [...input].sort(shelfOrder);
  if (JSON.stringify(got) !== JSON.stringify(expected)) {
    fail++;
    console.log("FAIL:", JSON.stringify(input), "->", JSON.stringify(got),
                "ожидалось", JSON.stringify(expected));
  }
}
const live = __LIVE__.map(s => s + ".md").sort(shelfOrder)
  .map(s => s.replace(/\\.md$/, ""));
console.log(JSON.stringify({fail, live}));
process.exit(fail === 0 ? 0 : 1);
"""
        state = json.loads((ROOT / "V2-STATE.json").read_text(
            encoding="utf-8"))
        payload = harness.replace("__CASES__", json.dumps(
            [[list(i), list(e)] for i, e in EXPECTED_CASES]))
        payload = payload.replace("__LIVE__",
                                  json.dumps(state["counter_batches"]))
        cls.js = Path(cls._tmp.name) / "cmp.js"
        cls.js.write_text(_patched_comparator_js(store) + payload,
                          encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_case_matrix(self):
        """Матрица порядков: канон + сохранённые инварианты V1."""
        proc = subprocess.run(["node", str(self.js)], capture_output=True,
                              text=True, timeout=60)
        self.assertEqual(proc.returncode, 0,
                         f"компаратор отсортировал не по канону:\n"
                         f"{proc.stdout}\n{proc.stderr}")

    def test_live_counter_batches_order(self):
        """Живой список counter_batches: JS-полка == python-канон."""
        from core.policy import _batch_sort_key
        state = json.loads((ROOT / "V2-STATE.json").read_text(
            encoding="utf-8"))
        live = state["counter_batches"]
        py_sorted = sorted(live, key=_batch_sort_key)
        proc = subprocess.run(["node", str(self.js)], capture_output=True,
                              text=True, timeout=60)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        js_live = json.loads(proc.stdout.strip().splitlines()[-1])["live"]
        self.assertEqual(js_live, py_sorted,
                         "порядок полки прилавка расходится с каноном "
                         "_batch_sort_key")
        # целевой факт дефекта: T5-58-VOLT-2 ПОСЛЕ T5-58, а не перед
        self.assertGreater(js_live.index("T5-58-VOLT-2"),
                           js_live.index("T5-58"),
                           "T5-58-VOLT-2 стоит на полке раньше T5-58")

    def test_regex_matches_suffixed_ids(self):
        """Новый SHELF_NUM_RE матчит суффиксные ID и не сдвигает группы."""
        state = json.loads((ROOT / "V2-STATE.json").read_text(
            encoding="utf-8"))
        store = (self.app / "src" / "lib" / "t5" / "store.ts").read_text(
            encoding="utf-8")
        m = re.search(r"const SHELF_NUM_RE = /(.+)/iu;", store)
        self.assertIsNotNone(m, "SHELF_NUM_RE не найден в патченном файле")
        py_re = re.compile(m.group(1), re.I)
        # суффиксные ID живого прилавка матчатся, номер не искажён
        for bid in state["counter_batches"]:
            mm = py_re.match(bid)
            self.assertIsNotNone(mm, f"{bid}: новый regex не матчит ID")
            num = re.match(r"^(T5|SO)-(\d+)", bid, re.I).group(2)
            self.assertEqual(mm.group(2), num,
                             f"{bid}: номер группы сдвинулся")
        # инварианты V1 не потеряны: голый ID без суффикса — группа 4 None
        for bid in ("T5-58", "T5-05R", "SO-12"):
            mm = py_re.match(bid)
            self.assertIsNone(mm.group(4), f"{bid}: ложный суффикс")
        self.assertEqual(py_re.match("T5-42-beta").group(4), "beta")


if __name__ == "__main__":
    unittest.main()

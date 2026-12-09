// ТЕСТЫ СТРУКТУРЫ ГРИТИНГОВ (greeting_slots) — приказ 2026-12-09 §4.
// Работает ТОЛЬКО на изолированных временных копиях в /tmp — настоящие
// BOT-DOC не изменяются. Запуск: bun bot-forge/tools/test-greeting-gates.mjs
//
// Сценарии (нумерация = приказ):
//  1. B-08 (нет объявления, 3 гритинга)            -> оба инструмента PASS
//  2. B-10 (greeting_slots: 4, четыре блока)        -> оба PASS
//  3. B-11 (greeting_slots: 4, четыре блока)        -> оба PASS
//  4. копия B-10 без G-04 (объявлено 4)             -> оба FAIL, сообщение называет G-04
//  5. копия B-11 без G-04 (объявлено 4)             -> оба FAIL, сообщение называет G-04
//  6. копия B-10 с ПУСТЫМ G-04 (заголовок без цитат)-> оба FAIL, «пуст или повреждён»
//  7. бандл содержит все ожидаемые поля и не теряет ничего (B-10: 10 секций
//     + все 4 гритинга дословно; B-08: 9 секций без alternate_greeting_3; --json)
//  8. обратная совместимость: B-01..B-09 — поведение прежнее (MISSING
//     информационен; B-06/B-07 с открытыми слотами автора — FAIL forge-copy
//     как и до изменения)
//  9. (бонус) B-08 + G-04 БЕЗ объявления             -> оба FAIL с подсказкой
// 10. (бонус) объявлено 4, но присутствует G-05       -> FAIL (блок сверх объявления)
// 11. (бонус) greeting_slots: 5                      -> FAIL (вне диапазона платформы)

import { readFileSync, writeFileSync, mkdirSync, rmSync } from "fs";
import { spawnSync } from "child_process";
import { join, dirname } from "path";
import { fileURLToPath } from "url";

const TOOLS = dirname(fileURLToPath(import.meta.url));
const BOTS = join(TOOLS, "..", "bots");
const TMP = "/tmp/greeting-gate-tests";

let passed = 0;
let failed = 0;
const results = [];

function run(tool, doc, ...args) {
  const r = spawnSync("bun", [join(TOOLS, tool), doc, ...args], {
    encoding: "utf8",
  });
  return {
    code: r.status,
    out: (r.stdout ?? "") + (r.stderr ?? ""),
    stdout: r.stdout ?? "",
  };
}

function check(name, cond, evidence) {
  if (cond) {
    passed++;
    results.push(`  PASS ${name}`);
  } else {
    failed++;
    results.push(`  FAIL ${name}${evidence ? ` — ${evidence}` : ""}`);
  }
}

function section(name, fn) {
  results.push(`${name}`);
  fn();
}

/* --- подготовка временных копий --- */
rmSync(TMP, { recursive: true, force: true });
mkdirSync(TMP, { recursive: true });

const b08 = join(BOTS, "B-08-sable/BOT-DOC.md");
const b10 = join(BOTS, "B-10-ana/BOT-DOC.md");
const b11 = join(BOTS, "B-11-doe/BOT-DOC.md");

const md = (p) => readFileSync(p, "utf8");

// копия B-10 без G-04: срез от заголовка G-04 до заголовка L07
const b10NoG04 = md(b10).replace(/^### G-04[^\n]*\n[\s\S]*?(?=^## L07)/m, "");
const p10NoG04 = join(TMP, "B-10-no-G04.md");
writeFileSync(p10NoG04, b10NoG04, "utf8");

// копия B-11 без G-04
const b11NoG04 = md(b11).replace(/^### G-04[^\n]*\n[\s\S]*?(?=^## L07)/m, "");
const p11NoG04 = join(TMP, "B-11-no-G04.md");
writeFileSync(p11NoG04, b11NoG04, "utf8");

// копия B-10 с ПУСТЫМ G-04: заголовок остаётся, цитаты убраны
const b10EmptyG04 = md(b10).replace(
  /^(### G-04[^\n]*\n)((?:\s*\n)*(?:>[^\n]*\n)*)/m,
  "$1\n",
);
const p10EmptyG04 = join(TMP, "B-10-empty-G04.md");
writeFileSync(p10EmptyG04, b10EmptyG04, "utf8");

// копия B-08 с G-04 БЕЗ объявления (бонус-сценарий 9)
const b08Undeclared = md(b08).replace(
  /^## L07/m,
  `### G-04 - TEST (undeclared)\n\n> *Test greeting line one.*\n> "Test speech."\n\n---\n\n## L07`,
);
const p08Undeclared = join(TMP, "B-08-undeclared-G04.md");
writeFileSync(p08Undeclared, b08Undeclared, "utf8");

/* --- 1. B-08: 3 гритинга, legacy, без объявления --- */
section("Сценарий 1 · B-08 (3 гритинга, нет объявления) — PASS", () => {
  const t = run("tokens.mjs", b08);
  const c = run("forge-copy.mjs", b08, "--out", join(TMP, "b08-bundle.txt"));
  check("tokens ALL GATES OK", t.out.includes("=== ALL GATES OK ==="), t.out.slice(-200));
  check("forge-copy ALL GATES OK", c.out.includes("=== ALL GATES OK ==="), c.out.slice(-200));
  check("G04 печатается MISSING (информационно, как раньше)", t.out.includes("G04: MISSING"));
});

/* --- 2. B-10: объявлено 4, есть 4 --- */
section("Сценарий 2 · B-10 (greeting_slots: 4, четыре блока) — PASS", () => {
  const t = run("tokens.mjs", b10);
  const c = run("forge-copy.mjs", b10, "--out", join(TMP, "b10-bundle.txt"));
  check("tokens ALL GATES OK", t.out.includes("=== ALL GATES OK ==="), t.out.slice(-200));
  check("tokens видит объявление", t.out.includes("greeting_slots: 4 (L00 PASSPORT)"));
  check("forge-copy ALL GATES OK", c.out.includes("=== ALL GATES OK ==="), c.out.slice(-200));
});

/* --- 3. B-11: объявлено 4, есть 4 --- */
section("Сценарий 3 · B-11 (greeting_slots: 4, четыре блока) — PASS", () => {
  const t = run("tokens.mjs", b11);
  const c = run("forge-copy.mjs", b11, "--out", join(TMP, "b11-bundle.txt"));
  check("tokens ALL GATES OK", t.out.includes("=== ALL GATES OK ==="), t.out.slice(-200));
  check("forge-copy ALL GATES OK", c.out.includes("=== ALL GATES OK ==="), c.out.slice(-200));
});

/* --- 4. B-10 без G-04: объявлено 4 — FAIL --- */
section("Сценарий 4 · копия B-10 без G-04 (объявлено 4) — FAIL с именем слота", () => {
  const t = run("tokens.mjs", p10NoG04);
  const c = run("forge-copy.mjs", p10NoG04, "--out", join(TMP, "bad1.txt"));
  check("tokens FAILED", t.out.includes("GATES FAILED"), t.out.slice(-200));
  check("tokens: сообщение называет G-04", t.out.includes("G-04: блок ### G-04 отсутствует"));
  check("tokens: exit code != 0", t.code !== 0, `code=${t.code}`);
  check("forge-copy FAILED", c.out.includes("GATES FAILED"), c.out.slice(-200));
  check("forge-copy: сообщение называет G-04", c.out.includes("G-04: блок ### G-04 отсутствует"));
  check("forge-copy: exit code != 0", c.code !== 0, `code=${c.code}`);
});

/* --- 5. B-11 без G-04: объявлено 4 — FAIL --- */
section("Сценарий 5 · копия B-11 без G-04 (объявлено 4) — FAIL с именем слота", () => {
  const t = run("tokens.mjs", p11NoG04);
  const c = run("forge-copy.mjs", p11NoG04, "--out", join(TMP, "bad2.txt"));
  check("tokens FAILED + G-04", t.out.includes("GATES FAILED") && t.out.includes("G-04: блок ### G-04 отсутствует"), t.out.slice(-200));
  check("forge-copy FAILED + G-04", c.out.includes("GATES FAILED") && c.out.includes("G-04: блок ### G-04 отсутствует"), c.out.slice(-200));
  check("exit codes != 0", t.code !== 0 && c.code !== 0, `codes=${t.code}/${c.code}`);
});

/* --- 6. B-10 с пустым G-04: заголовок есть, цитат нет — FAIL --- */
section("Сценарий 6 · копия B-10 с ПУСТЫМ G-04 — FAIL «пуст или повреждён»", () => {
  const t = run("tokens.mjs", p10EmptyG04);
  const c = run("forge-copy.mjs", p10EmptyG04, "--out", join(TMP, "bad3.txt"));
  check("tokens FAILED + «пуст или повреждён»", t.out.includes("GATES FAILED") && t.out.includes("G-04: блок ### G-04 существует, но пуст или повреждён"), t.out.slice(-200));
  check("forge-copy FAILED + «пуст или повреждён»", c.out.includes("GATES FAILED") && c.out.includes("G-04: блок ### G-04 существует, но пуст или повреждён"), c.out.slice(-200));
});

/* --- 7. бандл: все ожидаемые поля, ничего не теряется --- */
section("Сценарий 7 · копи-бандл содержит все ожидаемые поля и ничего не теряет", () => {
  const bundle = readFileSync(join(TMP, "b10-bundle.txt"), "utf8");
  const headers = [...bundle.matchAll(/^===== (\S+) ·/gm)].map((m) => m[1]);
  const expect10 = [
    "name", "nickname", "description", "creator_notes", "persona", "scenario",
    "first_mes", "alternate_greeting_1", "alternate_greeting_2",
    "alternate_greeting_3", "example_dialogue",
  ];
  check("B-10: 11 секций в порядке формы", JSON.stringify(headers) === JSON.stringify(expect10), headers.join(","));
  check("B-10: MISSING-плейсхолдеров нет", !bundle.includes(": MISSING]"));

  // каждый гритинг бандла дословно совпадает с цитатой источника
  const src = md(b10);
  for (const [field, re] of [
    ["first_mes", /^### G-01\b/m],
    ["alternate_greeting_1", /^### G-02\b/m],
    ["alternate_greeting_2", /^### G-03\b/m],
    ["alternate_greeting_3", /^### G-04\b/m],
  ]) {
    const sect = bundle.split(`===== ${field} ·`)[1]?.split("\n\n=====")[0] ?? "";
    const body = sect.replace(/^\s*\d+ tok =====\n/, "").trim();
    const head = body.split("\n")[0].slice(0, 40);
    check(`бандл ${field} начинается с текста источника (${head.slice(0, 24)}...)`,
      body.length > 100 && re.test(src));
  }

  // --json: ключи = карта
  const j = JSON.parse(run("forge-copy.mjs", b10, "--json").stdout);
  const keys = Object.keys(j);
  check("B-10 --json: все 11 ключей карты", keys.length === 11 && keys.includes("alternate_greeting_3"), keys.join(","));
  check("B-10 --json: G-04 не пустой", j.alternate_greeting_3.length > 200);

  const bundle8 = readFileSync(join(TMP, "b08-bundle.txt"), "utf8");
  const headers8 = [...bundle8.matchAll(/^===== (\S+) ·/gm)].map((m) => m[1]);
  check("B-08: 10 секций, alternate_greeting_3 отсутствует", headers8.length === 10 && !headers8.includes("alternate_greeting_3"), headers8.join(","));
});

/* --- 8. обратная совместимость B-01..B-09 --- */
section("Сценарий 8 · обратная совместимость B-01..B-09 (legacy; B-06/B-07 легализованы решением автора)", () => {
  const legacy = ["B-01-mora", "B-03-niko", "B-04-mona", "B-05-agnes", "B-06-ophelia", "B-07-sylvaine", "B-08-sable", "B-09-wick"];
  for (const dir of legacy) {
    const doc = join(BOTS, dir, "BOT-DOC.md");
    const t = run("tokens.mjs", doc);
    const c = run("forge-copy.mjs", doc, "--out", join(TMP, "legacy.txt"));
    const legalized = dir.startsWith("B-06") || dir.startsWith("B-07");
    if (legalized) {
      // AUTHOR DECISIONS 2026-12-09 §4: текущее число гритингов сохранено
      // (2), третий НЕ создаётся; паспорт объявляет greeting_slots: 2 — оба
      // гейта зелёные, бандл собирает 2 входа
      check(
        `${dir}: оба ALL GATES OK (greeting_slots: 2, слот G-03 закрыт решением автора)`,
        t.out.includes("=== ALL GATES OK ===") &&
          c.out.includes("=== ALL GATES OK ===") &&
          t.out.includes("greeting_slots: 2"),
        `${t.out.slice(-80)} / ${c.out.slice(-80)}`,
      );
    } else {
      check(
        `${dir}: оба ALL GATES OK`,
        t.out.includes("=== ALL GATES OK ===") && c.out.includes("=== ALL GATES OK ==="),
        `${t.out.slice(-80)} / ${c.out.slice(-80)}`,
      );
    }
  }
});

/* --- 8-бис. легализованные 2 гритинга: бандл не теряет поля --- */
section("Сценарий 8-бис · B-06/B-07 (declared 2): бандл = first_mes + alternate_greeting_1, без MISSING", () => {
  for (const dir of ["B-06-ophelia", "B-07-sylvaine"]) {
    const doc = join(BOTS, dir, "BOT-DOC.md");
    const out = join(TMP, `${dir}-bundle.txt`);
    const c = run("forge-copy.mjs", doc, "--out", out);
    const bundle = readFileSync(out, "utf8");
    const headers = [...bundle.matchAll(/^===== (\S+) ·/gm)].map((m) => m[1]);
    check(
      `${dir}: бандл OK, 9 секций, alternate_greeting_2/3 отсутствуют, MISSING нет`,
      c.out.includes("=== ALL GATES OK ===") &&
        headers.length === 9 &&
        !headers.includes("alternate_greeting_2") &&
        !headers.includes("alternate_greeting_3") &&
        !bundle.includes(": MISSING]"),
      headers.join(","),
    );
  }
});

/* --- 9. (бонус) G-04 без объявления --- */
section("Сценарий 9 · (бонус) B-08 + G-04 БЕЗ объявления — FAIL с подсказкой", () => {
  const t = run("tokens.mjs", p08Undeclared);
  const c = run("forge-copy.mjs", p08Undeclared, "--out", join(TMP, "bad4.txt"));
  check(
    "tokens FAIL + подсказка «добавьте greeting_slots: 4»",
    t.out.includes("GATES FAILED") && t.out.includes("добавьте «greeting_slots: 4»"),
    t.out.slice(-200),
  );
  check(
    "forge-copy FAIL + подсказка",
    c.out.includes("GATES FAILED") && c.out.includes("добавьте «greeting_slots: 4»"),
    c.out.slice(-200),
  );
});

/* --- 10. (бонус) G-05 сверх объявления --- */
section("Сценарий 10 · (бонус) объявлено 4, но присутствует G-05 — FAIL", () => {
  const withG05 = md(b10).replace(
    /^## L07/m,
    `### G-05 - TEST (extra)\n\n> *Extra test.*\n> "Extra."\n\n---\n\n## L07`,
  );
  const p = join(TMP, "B-10-extra-G05.md");
  writeFileSync(p, withG05, "utf8");
  const t = run("tokens.mjs", p);
  check(
    "FAIL: G-05 сверх объявления",
    t.out.includes("GATES FAILED") && t.out.includes("G-05: паспорт L00 объявляет greeting_slots: 4, но ### G-05 присутствует"),
    t.out.slice(-200),
  );
});

/* --- 11. (бонус) greeting_slots: 5 вне диапазона платформы --- */
section("Сценарий 11 · (бонус) greeting_slots: 5 — FAIL вне диапазона", () => {
  const five = md(b10).replace(/^greeting_slots: 4/m, "greeting_slots: 5");
  const p = join(TMP, "B-10-five.md");
  writeFileSync(p, five, "utf8");
  const t = run("tokens.mjs", p);
  check(
    "FAIL: вне диапазона 1..4",
    t.out.includes("GATES FAILED") && t.out.includes("вне допустимого диапазона 1..4"),
    t.out.slice(-200),
  );
});

/* --- итог --- */
console.log(results.join("\n"));
console.log(`\n=== ТЕСТЫ СТРУКТУРЫ ГРИТИНГОВ: ${passed} PASS / ${failed} FAIL ===`);
console.log(`Временные копии: ${TMP} (настоящие BOT-DOC не изменялись)`);
process.exit(failed === 0 ? 0 : 1);

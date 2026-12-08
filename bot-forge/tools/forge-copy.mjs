// FORGE-КОПИРОВАЛКА — вся карточка бота одним движением (тикет-заказ автора
// 2026-11-28: «копировалку сделать для всей хуйни которая нужна для бота»).
//
// Использование:
//   bun bot-forge/tools/forge-copy.mjs <bot-doc.md>            — все поля, разделя =====
//   bun bot-forge/tools/forge-copy.mjs <bot-doc.md> --field persona — одно поле, raw для вставки
//   bun bot-forge/tools/forge-copy.mjs <bot-doc.md> --out card.txt  — бандл в файл
//   bun bot-forge/tools/forge-copy.mjs <bot-doc.md> --json          — JSON-бандл {поле: текст}
//
// Порядок полей = порядок формы создания бота на Yodayo. Каждый блок —
// copy-ready: выделяй, вставляй, ничего больше не собирай руками.
// Законы языка/формата/бюджетов — те же, что у tokens.mjs (кириллица в EN,
// em/en dash, порванные звёздочки, бюджеты persona/scenario/description).

import { readFileSync, writeFileSync } from "fs";
import { encodingForModel } from "js-tiktoken";

const enc = encodingForModel("gpt-4"); // cl100k_base

/* ---------------- выжималки (как в tokens.mjs — одна правда формата) ---------------- */

function fenceAfter(md, headingRe) {
  const idx = md.search(headingRe);
  if (idx < 0) return null;
  const rest = md.slice(idx);
  const start = rest.indexOf("```");
  if (start < 0) return null;
  const end = rest.indexOf("```", start + 3);
  if (end < 0) return null;
  return rest.slice(start + 3, end).replace(/^[a-z]*\n/, "").trim() || null;
}

function fenceFlat(md, headingRe) {
  const raw = fenceAfter(md, headingRe);
  if (raw === null) return null;
  return raw
    .split(/\n\s*\n/)
    .map((p) => p.replace(/\s*\n\s*/g, " ").trim())
    .join("\n\n")
    .trim();
}

function quoteAfter(md, headingRe) {
  const lines = md.split("\n");
  for (let i = 0; i < lines.length; i++) {
    if (!headingRe.test(lines[i])) continue;
    let j = i + 1;
    while (j < lines.length && lines[j].trim() === "") j++;
    const out = [];
    while (j < lines.length) {
      const line = lines[j];
      if (line.trimStart().startsWith(">")) out.push(line.replace(/^\s*>\s?/, ""));
      else if (line.trim() === "") out.push("");
      else break;
      j++;
    }
    while (out.length && out[out.length - 1].trim() === "") out.pop();
    const text = out.join("\n").trim();
    return text || null;
  }
  return null;
}

function brokenEmphasis(s) {
  const stars = (s.match(/\*/g) ?? []).length;
  if (stars % 2 !== 0) return true;
  for (const m of s.matchAll(/\*([^*]+)\*/g)) if (m[1].includes('"')) return true;
  return false;
}

const CYR = /[\u0400-\u04FF]/;
const DASH = /[—–]/;

/* ---------------- карта полей карточки Yodayo (порядок = форма) ---------------- */

const md = readFileSync(process.argv[2], "utf8");

const card = {
  name: (md.match(/^name:\s*(.+)$/m) ?? [])[1]?.trim() ?? null,
  nickname: (md.match(/^nickname:\s*([^#\n]+)/m) ?? [])[1]?.trim() ?? null,
  description: quoteAfter(md, /^### DESCRIPTION/m),
  creator_notes: fenceFlat(md, /^### CREATOR NOTES/m),
  persona: fenceFlat(md, /^### persona\b/m),
  scenario: fenceFlat(md, /^### world_scenario/m),
  first_mes: quoteAfter(md, /^### G-01\b/m),
  alternate_greeting_1: quoteAfter(md, /^### G-02\b/m),
  alternate_greeting_2: quoteAfter(md, /^### G-03\b/m),
  // G-04 — опциональный второй альтернативный вход (B-10/B-11 v2+:
  // четыре гритинга). У ботов с тремя гритингами поля нет — карточка
  // полная и без него; Missing-гейт на него не распространяется.
  ...(quoteAfter(md, /^### G-04\b/m)
    ? { alternate_greeting_3: quoteAfter(md, /^### G-04\b/m) }
    : {}),
  example_dialogue: fenceAfter(md, /^## L07 DIALOGUE/m),
  // L03 ENGINE НЕ в карте: внутренний проектный документ (закон R1-R7 -
  // engine не публикуется, моделью не читается; system note бот-формы
  // собирается вручную из plain-блока по закону «простой рот»).
};

const ORDER = [
  "name",
  "nickname",
  "description",
  "creator_notes",
  "persona",
  "scenario",
  "first_mes",
  "alternate_greeting_1",
  "alternate_greeting_2",
  ...(card.alternate_greeting_3 ? ["alternate_greeting_3"] : []),
  "example_dialogue",
];

/* ---------------- режимы ---------------- */

const args = process.argv.slice(3);
const fieldOnly = args.includes("--field") ? args[args.indexOf("--field") + 1] : null;
const outFile = args.includes("--out") ? args[args.indexOf("--out") + 1] : null;
const asJson = args.includes("--json");

if (fieldOnly) {
  const v = card[fieldOnly];
  if (v == null) {
    console.log(`field ${fieldOnly}: MISSING в ${process.argv[2]}`);
    process.exit(1);
  }
  console.log(v);
  process.exit(0);
}

/* ---------------- вывод бандла + гейты ---------------- */

let fail = 0;
const failMsg = (k, msg) => {
  fail++;
  console.error(`  FAIL ${k}: ${msg}`);
};

const bundle = [];
for (const k of ORDER) {
  const v = card[k];
  if (v == null) {
    bundle.push(`[${k}: MISSING]`);
    continue;
  }
  const tok = enc.encode(v).length;
  bundle.push(`===== ${k} · ${tok} tok =====\n${v}`);
  console.error(`${k}: ${tok} tok / ${v.length} chars`);
}

if (asJson) {
  console.log(JSON.stringify(card, null, 2));
} else if (outFile) {
  writeFileSync(outFile, bundle.join("\n\n"), "utf8");
  console.error(`бандл записан: ${outFile}`);
} else {
  console.log("");
  console.log(bundle.join("\n\n"));
}

/* законы (в stderr — бандл/stdout остаётся чистым для копирования) */
const REQUIRED = ORDER.filter((k) => k !== "alternate_greeting_3"); // G-04 опционален
for (const k of ORDER) {
  const v = card[k];
  if (v == null && REQUIRED.includes(k))
    failMsg(k, "MISSING — поле не собрано, карточка неполная");
  if (CYR.test(v ?? "")) failMsg(k, "кириллица в EN-поле (закон языка v1.3)");
  if (DASH.test(v ?? "")) failMsg(k, "em/en dash в тексте (закон типографики)");
  if (k !== "name" && k !== "nickname" && brokenEmphasis(v ?? ""))
    failMsg(k, "реплика внутри звёздочек или порванные звёздочки (закон формата v1.4.2)");
}
const p = card.persona ? enc.encode(card.persona).length : 0;
if (p && (p < 500 || p > 700)) failMsg("persona", `${p} tok вне 500-700`);
const s = card.scenario ? enc.encode(card.scenario).length : 0;
if (s && s > 100) failMsg("scenario", `${s} tok > 100`);
const dch = card.description?.length ?? 0;
if (dch && dch > 700) failMsg("description", `${dch} chars > 700`);
if (DASH.test(md)) failMsg("document", "em/en dash где-то в документе");

console.error(fail === 0 ? "=== ALL GATES OK ===" : `=== GATES FAILED: ${fail} ===`);
if (fail > 0) process.exitCode = 1;

/**
 * THREAD 5 — FORGE CARD: парсер публикуемых полей карточки Yodayo из BOT-DOC.
 * Зеркало bot-forge/tools/forge-copy.mjs (одна правда формата); прилавок
 * отдаёт поля с кнопками копи (тикет: «копировалку для всей хуйни которая
 * нужна для бота» — в UI, не только в CLI).
 *
 * L03 ENGINE в карту НЕ входит: внутренний проектный документ (закон
 * R1–R7 — engine не публикуется, моделью не читается); system note
 * бот-формы собирается вручную из plain-блока.
 */
import { encodingForModel } from 'js-tiktoken';

const enc = encodingForModel('gpt-4'); // cl100k_base, как счётчик карточки Yodayo

export interface ForgeCardField {
  key: string;
  label: string;
  text: string;
  tok: number;
  chars: number;
  warns: string[];
}

export interface ForgeCard {
  fields: ForgeCardField[];
  fails: number;
}

function fenceAfter(md: string, headingRe: RegExp): string | null {
  const idx = md.search(headingRe);
  if (idx < 0) return null;
  const rest = md.slice(idx);
  const start = rest.indexOf('```');
  if (start < 0) return null;
  const end = rest.indexOf('```', start + 3);
  if (end < 0) return null;
  return rest.slice(start + 3, end).replace(/^[a-z]*\n/, '').trim() || null;
}

function fenceFlat(md: string, headingRe: RegExp): string | null {
  const raw = fenceAfter(md, headingRe);
  if (raw === null) return null;
  return raw
    .split(/\n\s*\n/)
    .map((p) => p.replace(/\s*\n\s*/g, ' ').trim())
    .join('\n\n')
    .trim();
}

function quoteAfter(md: string, headingRe: RegExp): string | null {
  const lines = md.split('\n');
  for (let i = 0; i < lines.length; i++) {
    if (!headingRe.test(lines[i])) continue;
    let j = i + 1;
    while (j < lines.length && lines[j].trim() === '') j++;
    const out: string[] = [];
    while (j < lines.length) {
      const line = lines[j];
      if (line.trimStart().startsWith('>')) out.push(line.replace(/^\s*>\s?/, ''));
      else if (line.trim() === '') out.push('');
      else break;
      j++;
    }
    while (out.length && out[out.length - 1].trim() === '') out.pop();
    return out.join('\n').trim() || null;
  }
  return null;
}

function brokenEmphasis(s: string): boolean {
  const stars = (s.match(/\*/g) ?? []).length;
  if (stars % 2 !== 0) return true;
  for (const m of s.matchAll(/\*([^*]+)\*/g)) if (m[1].includes('"')) return true;
  return false;
}

const CYR = /[\u0400-\u04FF]/;
const DASH = /[—–]/;

export function parseForgeCard(doc: string): ForgeCard {
  const raw: Record<string, string | null> = {
    name: doc.match(/^name:\s*(.+)$/m)?.[1]?.trim() ?? null,
    nickname: doc.match(/^nickname:\s*([^#\n]+)/m)?.[1]?.trim() ?? null,
    description: quoteAfter(doc, /^### DESCRIPTION/m),
    creator_notes: fenceFlat(doc, /^### CREATOR NOTES/m),
    persona: fenceFlat(doc, /^### persona\b/m),
    scenario: fenceFlat(doc, /^### world_scenario/m),
    first_mes: quoteAfter(doc, /^### G-01\b/m),
    alternate_greeting_1: quoteAfter(doc, /^### G-02\b/m),
    alternate_greeting_2: quoteAfter(doc, /^### G-03\b/m),
    example_dialogue: fenceAfter(doc, /^## L07 DIALOGUE/m),
  };

  const labels: Record<string, string> = {
    name: 'Имя карточки',
    nickname: 'Ник',
    description: 'Description (обложка)',
    creator_notes: 'Creator notes',
    persona: 'Persona',
    scenario: 'Scenario',
    first_mes: 'Первое сообщение (G-01)',
    alternate_greeting_1: 'Альтернативное приветствие 1 (G-02)',
    alternate_greeting_2: 'Альтернативное приветствие 2 (G-03)',
    example_dialogue: 'Example dialogue (ED)',
  };

  const fields: ForgeCardField[] = [];
  let fails = 0;
  for (const key of Object.keys(raw)) {
    const text = raw[key];
    const label = labels[key] ?? key;
    if (!text) {
      fields.push({ key, label, text: '', tok: 0, chars: 0, warns: ['поле не собрано — карточка неполная'] });
      fails += 1;
      continue;
    }
    const tok = enc.encode(text).length;
    const warns: string[] = [];
    if (CYR.test(text)) warns.push('кириллица в EN-поле (закон языка v1.3)');
    if (DASH.test(text)) warns.push('em/en dash в тексте (закон типографики)');
    if (key !== 'name' && key !== 'nickname' && brokenEmphasis(text))
      warns.push('реплика внутри звёздочек или порванные звёздочки (закон формата v1.4.2)');
    if (key === 'persona' && (tok < 500 || tok > 700)) warns.push(`persona ${tok} tok вне 500–700`);
    if (key === 'scenario' && tok > 100) warns.push(`scenario ${tok} tok > 100`);
    if (key === 'description' && text.length > 700) warns.push(`description ${text.length} chars > 700`);
    fails += warns.filter((x) => !x.startsWith('поле')).length;
    fields.push({ key, label, text, tok, chars: text.length, warns });
  }
  if (DASH.test(doc)) fails += 1;
  return { fields, fails };
}

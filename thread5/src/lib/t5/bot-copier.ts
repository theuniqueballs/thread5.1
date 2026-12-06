/**
 * THREAD 5 — BOT COPIER: групповой парсер карточки бота для Копировалки
 * (пересборка по скринам чужого FORGE-UI, приказ автора 2026-11-28).
 *
 * Группы = порядок формы Yodayo: ТИТУЛ И ИМЕНА · ОБЛОЖКА КАРТОЧКИ ·
 * ДВИЖОК — EN В ФОРМУ · ПРИВЕТСТВИЯ И ДИАЛОГ · КАНОН-РАН (verbatim).
 * Плюс парсер MOTION-пресетов (переходы двухкадровок + готовые лупы).
 */
import { encodingForModel } from 'js-tiktoken';

const enc = encodingForModel('gpt-4');

const CYR = /[\u0400-\u04FF]/;
const DASH = /[—–]/;

export interface CopierField {
  key: string;
  label: string;
  desc: string;
  text: string;
  tok: number;
  warns: string[];
}

export interface CopierGroup {
  title: string;
  fields: CopierField[];
}

export interface BotCopyGroups {
  groups: CopierGroup[];
  total: number;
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

/** Секция от заголовка до следующего ###/## (для списков без fence). */
function sectionBetween(md: string, headingRe: RegExp): string | null {
  const idx = md.search(headingRe);
  if (idx < 0) return null;
  const rest = md.slice(idx);
  const next = rest.slice(1).search(/\n^#{2,3} /m);
  return next < 0 ? rest : rest.slice(0, next + 1);
}

function mkField(key: string, label: string, desc: string, text: string | null): CopierField {
  const t = text ?? '';
  const warns: string[] = [];
  if (CYR.test(t)) warns.push('кириллица в EN-поле');
  if (DASH.test(t)) warns.push('em/en dash');
  if (key !== 'name' && key !== 'nickname' && brokenEmphasis(t))
    warns.push('реплика внутри звёздочек');
  return { key, label, desc, text: t, tok: t ? enc.encode(t).length : 0, warns };
}

function brokenEmphasis(s: string): boolean {
  const stars = (s.match(/\*/g) ?? []).length;
  if (stars % 2 !== 0) return true;
  for (const m of s.matchAll(/\*([^*]+)\*/g)) if (m[1].includes('"')) return true;
  return false;
}

export function parseBotGroups(doc: string): BotCopyGroups {
  const namesSection = sectionBetween(doc, /^### Названия \(A\/B\/C\)/m) ?? '';
  const nameLines = namesSection
    .split('\n')
    .filter((l) => /^- \*\*/.test(l));
  const nameHints = ['эмодзи-стопкер', 'прямая речь — голос в сетке', 'вопрос-ловушка'];
  const nameKeys = ['name_a', 'name_b', 'name_c'];
  const names: CopierField[] = nameLines.slice(0, 3).map((l, i) => {
    const text = (l.replace(/^- \*\*.+?\*\*[:\s]*/, '').trim());
    return mkField(nameKeys[i], `Название ${'ABC'[i]}`, nameHints[i], text);
  });

  const categoriesRaw = doc.match(/^categories:\s*\[(.*)\]$/m)?.[1] ?? null;
  const hashtagsRaw = doc.match(/^hashtags:\s*\[(.*)\]$/m)?.[1] ?? null;

  const groups: CopierGroup[] = [
    {
      title: 'ТИТУЛ И ИМЕНА',
      fields: [
        mkField('name', 'Титульник', 'name — заголовок карточки', doc.match(/^name:\s*(.+)$/m)?.[1]?.trim() ?? null),
        mkField('nickname', 'Имя в чате', 'nickname', doc.match(/^nickname:\s*([^#\n]+)/m)?.[1]?.trim() ?? null),
        ...names,
      ],
    },
    {
      title: 'ОБЛОЖКА КАРТОЧКИ',
      fields: [
        mkField('categories', 'Категории', 'категории карточки', categoriesRaw),
        mkField('hashtags', 'Теги', 'одно слово — один тег', hashtagsRaw),
        mkField('description', 'Description', 'обложка карточки', quoteAfter(doc, /^### DESCRIPTION/m)),
      ],
    },
    {
      title: 'ДВИЖОК — EN В ФОРМУ',
      fields: [
        mkField('persona', 'Persona', 'persona — EN only', fenceAfter(doc, /^### persona\b/m)),
        mkField('scenario', 'Сценарий', 'world_scenario — EN only', fenceAfter(doc, /^### world_scenario/m)),
        mkField('creator_notes', 'Creator notes', 'EN only', fenceAfter(doc, /^### CREATOR NOTES/m)),
      ],
    },
    {
      title: 'ПРИВЕТСТВИЯ И ДИАЛОГ',
      fields: [
        mkField('first_mes', 'Приветствие (G-01)', 'char_greeting', quoteAfter(doc, /^### G-01\b/m)),
        mkField('alt_greeting_1', 'Альт-гритинг (G-02)', 'alternate greeting', quoteAfter(doc, /^### G-02\b/m)),
        mkField('alt_greeting_2', 'Альт-гритинг (G-03)', 'alternate greeting', quoteAfter(doc, /^### G-03\b/m)),
        mkField('example_dialogue', 'Пример диалога', 'example_dialogue', fenceAfter(doc, /^## L07 DIALOGUE/m)),
      ],
    },
    {
      title: 'КАНОН-РАН — VERBATIM ДЛЯ SO/IE',
      fields: [mkField('appearance', 'Appearance (канон-ран)', 'канон-ран', fenceAfter(doc, /^### canon\.appearance/m))],
    },
  ];

  let total = 0;
  for (const g of groups) {
    for (const f of g.fields) {
      if (!f.warns.some((x) => x.startsWith('поле')) || f.text) {
        /* слоты без текста считаются незаполненными и не копируются */
      }
      if (f.text !== '') total += 1;
    }
  }
  return { groups, total };
}

/* ---------------- MOTION-пресеты ---------------- */

export interface MotionPreset {
  title: string;
  kind: 'transition' | 'loop';
  prompt: string;
}

export function parseMotionPresets(md: string): MotionPreset[] {
  const out: MotionPreset[] = [];
  // формат FORGE: ## PRESET · <title> (уровень ##, не ###); фолбэк — ###
  const chunks = md
    .split(/^## /m)
    .filter((c) => /^PRESET/.test(c))
    .map((c) => c.replace(/^PRESET[·\s]*/, ''));
  const source = chunks.length > 0 ? chunks : md.split(/^### /m).slice(1);
  for (const chunk of source) {
    const nl = chunk.indexOf('\n');
    const title = chunk.slice(0, nl).trim();
    if (!title) continue;
    const fence = /```[a-z]*\n([\s\S]*?)```/.exec(chunk);
    if (!fence) continue;
    out.push({
      title,
      kind: /переход/i.test(title) ? 'transition' : 'loop',
      prompt: fence[1].trim(),
    });
  }
  return out;
}

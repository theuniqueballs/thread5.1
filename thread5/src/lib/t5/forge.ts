/**
 * THREAD 5 — FORGE: ростер ботов Yodayo Tavern (дорожка картинок).
 *
 * FORGE почти не зависит от треда: в thread5 для ботов делаются только
 * картинки (промпты) — SPECIAL ORDERS. Этот модуль читает живое дерево
 * bot-forge/ (файлы — память): паспорта L00 из BOT-DOC.md каждого бота,
 * дорожки картинок (special/editor/motion/renders) и машинный мост
 * specs/forge-bridge.json («заказ FORGE ↔ слот thread5 ↔ бот»).
 *
 * Тексты ботов (персоны, гритинги, IE-пачки, MOTION) остаются в FORGE —
 * здесь их никто не парсит, прилавок показывает BOT-DOC целиком как документ.
 * Никакой второй правды: если в BOT-DOC нет паспорта — бот показывается
 * с пустыми полями, а не выдумывается.
 */
import { readFile, readdir, stat } from 'node:fs/promises';
import path from 'node:path';
import { T5_ROOT, readSpecJson } from './store';
import type { ForgeBot, ForgeOrder } from './types';
import { FORGE_BOT_SLUG_RE } from './types';

export const BOTS_DIR = path.join(T5_ROOT, 'bot-forge', 'bots');
const DOC_NAME = 'BOT-DOC.md';
const TRACK_DIRS = ['special', 'editor', 'motion', 'renders'] as const;

export function isForgeBotSlug(slug: string): boolean {
  return FORGE_BOT_SLUG_RE.test(slug);
}

/* ── парсер паспорта L00 (чистая функция — тестируется без диска) ────── */

export interface ForgePassport {
  forge: string | null;
  name: string | null;
  nickname: string | null;
  status: string | null;
  version: string | null;
  rating: string | null;
  pov: string | null;
  categories: string[];
  hashtags: string[];
}

/** «nickname: Sable    # комментарий» → «Sable»; списки [A, B] → [A, B] */
function passportValue(raw: string): string {
  let v = raw.trim();
  const hash = v.indexOf(' #');
  if (hash >= 0) v = v.slice(0, hash).trim();
  const m = /^\[(.*)\]$/u.exec(v);
  if (m) v = m[1];
  return v.replace(/^['«]|['»]$/gu, '').trim();
}

/**
 * Паспорт L00 из текста BOT-DOC. Ищет первый ```yaml-блок после заголовка
 * «## L00 PASSPORT». Толерантен к битым строкам (поля просто остаются
 * пустыми): паспорта пишутся руками, прилавок не должен падать из-за
 * опечатки в карточке.
 */
export function parsePassport(text: string): ForgePassport {
  const out: ForgePassport = {
    forge: null, name: null, nickname: null, status: null,
    version: null, rating: null, pov: null, categories: [], hashtags: [],
  };
  const head = text.indexOf('## L00 PASSPORT');
  if (head < 0) return out;
  const rest = text.slice(head);
  const block = /```yaml([\s\S]*?)```/u.exec(rest);
  if (!block) return out;
  for (const line of block[1].split('\n')) {
    const m = /^([a-z_]+):\s*(.*)$/u.exec(line);
    if (!m) continue;
    const [, key, raw] = m;
    const value = passportValue(raw);
    if (!value) continue;
    switch (key) {
      case 'forge': out.forge = value; break;
      case 'name': out.name = value; break;
      case 'nickname': out.nickname = value; break;
      case 'status': out.status = value.toLowerCase(); break;
      case 'version': out.version = value; break;
      case 'content_rating': out.rating = value; break;
      case 'pov': out.pov = value; break;
      case 'categories':
        out.categories = value.split(',').map((s) => s.trim()).filter(Boolean);
        break;
      case 'hashtags':
        // поле иногда писалось битым («hashtags: orror, …]») — чистим скобки
        out.hashtags = value.replace(/[[\]]/gu, '').split(',').map((s) => s.trim()).filter(Boolean);
        break;
    }
  }
  return out;
}

/* ── мост specs/forge-bridge.json ───────────────────────────────────── */

interface BridgeRow {
  t5: string;
  forge: string;
  bot: string;
  order: string;
  note?: string;
}

async function bridgeRows(): Promise<BridgeRow[]> {
  const bridge = await readSpecJson<{ sync?: BridgeRow[] }>('specs/forge-bridge.json');
  return Array.isArray(bridge?.sync) ? bridge!.sync! : [];
}

/* ── обход bot-forge/bots с сигнатурой (как полки батчей) ───────────── */

interface BotDirSnapshot {
  name: string;
  mtime: string;
  size: number;
  special: string[];
  editor: string[];
  motion: string[];
  renders: string[];
}

async function readdirSafe(p: string): Promise<string[]> {
  try {
    return await readdir(p);
  } catch {
    return []; // дорожки может не быть — это нормальное состояние бота
  }
}

async function snapshot(): Promise<{ bots: BotDirSnapshot[]; sig: string }> {
  const names = (await readdirSafe(BOTS_DIR)).filter((n) => FORGE_BOT_SLUG_RE.test(n)).sort();
  const bots: BotDirSnapshot[] = [];
  const sigParts: string[] = [];
  for (const name of names) {
    const dir = path.join(BOTS_DIR, name);
    let mtime = '';
    let size = 0;
    try {
      const s = await stat(path.join(dir, DOC_NAME));
      mtime = new Date(s.mtimeMs).toISOString();
      size = s.size;
    } catch {
      // паспорта нет — бот всё равно попадает в ростер (пустой), но в сигнатуру — с меткой
    }
    const [special, editor, motion, renders] = await Promise.all(
      TRACK_DIRS.map((t) => readdirSafe(path.join(dir, t))),
    );
    const snap: BotDirSnapshot = {
      name, mtime, size,
      special: special.filter((f) => /^SO-.*\.md$/u.test(f)).sort(),
      editor: editor.filter((f) => /^IE-.*\.md$/u.test(f)).sort(),
      motion: motion.filter((f) => /^MOTION-.*\.md$/u.test(f)).sort(),
      renders: renders.filter((f) => /\.(png|webp|jpg|jpeg)$/iu.test(f)).sort(),
    };
    bots.push(snap);
    sigParts.push(`${name}:${mtime}:${size}:${snap.special.join(',')}|${snap.editor.join(',')}|${snap.motion.join(',')}|${snap.renders.join(',')}`);
  }
  return { bots, sig: sigParts.join('||') };
}

let rosterCache: { key: string; value: ForgeBot[] } | null = null;
let bridgeSigCache: { key: string; value: string } | null = null;

/** mtime моста — часть сигнатуры ростера: новая строка синка видна сразу */
async function bridgeSig(): Promise<string> {
  const s = await stat(path.join(T5_ROOT, 'specs', 'forge-bridge.json')).catch(() => null);
  const key = s ? `${s.mtimeMs}:${s.size}` : 'none';
  if (bridgeSigCache?.key !== key) bridgeSigCache = { key, value: key };
  return bridgeSigCache.value;
}

/** Ростер ботов FORGE: паспорта + дорожки + заказы на полке thread5. */
export async function listForgeBots(): Promise<ForgeBot[]> {
  const { bots, sig } = await snapshot();
  const fullKey = `${sig}::${await bridgeSig()}`;
  if (rosterCache && rosterCache.key === fullKey) return rosterCache.value;

  const rows = await bridgeRows();
  const byBot = new Map<string, BridgeRow[]>();
  for (const r of rows) {
    const list = byBot.get(r.bot) ?? [];
    list.push(r);
    byBot.set(r.bot, list);
  }

  const value: ForgeBot[] = [];
  for (const b of bots) {
    let passport: ForgePassport = {
      forge: null, name: null, nickname: null, status: null,
      version: null, rating: null, pov: null, categories: [], hashtags: [],
    };
    try {
      passport = parsePassport(await readFile(path.join(BOTS_DIR, b.name, DOC_NAME), 'utf8'));
    } catch {
      // док не читается — ростер не падает, бот показывается пустым
    }
    const orders: ForgeOrder[] = (byBot.get(b.name) ?? []).map((r) => ({
      t5: r.t5,
      forge: r.forge,
      order: r.order,
      note: r.note ?? null,
    }));
    value.push({
      code: passport.forge ?? b.name.split('-').slice(0, 2).join('-'),
      slug: b.name,
      nickname: passport.nickname,
      name: passport.name,
      status: passport.status,
      version: passport.version,
      rating: passport.rating,
      pov: passport.pov,
      categories: passport.categories,
      mtime: b.mtime || new Date(0).toISOString(),
      tracks: {
        forgeSo: b.special.length,
        ie: b.editor.length > 0,
        motion: b.motion.length > 0,
        renders: b.renders.length,
      },
      orders,
    });
  }
  rosterCache = { key: fullKey, value };
  return value;
}

/** Один бот ростера (для вью) — null, если слага нет на полке. */
export async function findForgeBot(slug: string): Promise<ForgeBot | null> {
  if (!isForgeBotSlug(slug)) return null;
  const bots = await listForgeBots();
  return bots.find((b) => b.slug === slug) ?? null;
}

/** Заказы архивных ботов (бота уже нет в bots/, заказ остался на полке T5). */
export async function listArchivedForgeOrders(): Promise<(ForgeOrder & { bot: string })[]> {
  const [{ bots }, rows] = await Promise.all([snapshot(), bridgeRows()]);
  const live = new Set(bots.map((b) => b.name));
  return rows
    .filter((r) => !live.has(r.bot))
    .map((r) => ({ t5: r.t5, forge: r.forge, order: r.order, note: r.note ?? null, bot: r.bot }));
}

/** Полный текст BOT-DOC (вью рендерит его как документ памяти). */
export async function readBotDoc(slug: string): Promise<string | null> {
  if (!isForgeBotSlug(slug)) return null;
  try {
    return await readFile(path.join(BOTS_DIR, slug, DOC_NAME), 'utf8');
  } catch {
    return null;
  }
}

/** Первый IE-* док в editor/ (пачка промптов для Image Editor). */
export async function readBotEditorDoc(slug: string): Promise<string | null> {
  if (!isForgeBotSlug(slug)) return null;
  try {
    const dir = path.join(BOTS_DIR, slug, 'editor');
    const files = (await readdir(dir)).filter((f) => /^IE-.*\.md$/i.test(f)).sort();
    if (files.length === 0) return null;
    return await readFile(path.join(dir, files[0]), 'utf8');
  } catch {
    return null;
  }
}

/** Первый MOTION-* док в motion/ (переходы + лупы для img2video). */
export async function readBotMotionDoc(slug: string): Promise<string | null> {
  if (!isForgeBotSlug(slug)) return null;
  try {
    const dir = path.join(BOTS_DIR, slug, 'motion');
    const files = (await readdir(dir)).filter((f) => /^MOTION-.*\.md$/i.test(f)).sort();
    if (files.length === 0) return null;
    return await readFile(path.join(dir, files[0]), 'utf8');
  } catch {
    return null;
  }
}

/** Превью-рендеры бота: имена .png из renders/ (кадр А двухкадровок). */
export async function listBotRenders(slug: string): Promise<string[]> {
  if (!isForgeBotSlug(slug)) return [];
  try {
    const dir = path.join(BOTS_DIR, slug, 'renders');
    return (await readdir(dir)).filter((f) => /\.png$/i.test(f)).sort();
  } catch {
    return [];
  }
}

/** Байты превью-рендера (имя валидируется - без траверса). */
export async function readBotRender(slug: string, file: string): Promise<Buffer | null> {
  if (!isForgeBotSlug(slug) || !/^[\w.-]+\.png$/i.test(file)) return null;
  try {
    return await readFile(path.join(BOTS_DIR, slug, 'renders', file));
  } catch {
    return null;
  }
}

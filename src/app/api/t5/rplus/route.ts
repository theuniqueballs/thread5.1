import { NextResponse } from 'next/server';
import { promises as fs } from 'node:fs';
import path from 'node:path';
import { randomBytes } from 'node:crypto';
import { T5_ROOT } from '@/lib/t5/store';
import { writeAllowed, writeDenied } from '@/lib/t5/guard';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
export const maxDuration = 30;

/**
 * R+ CALIBRATION LAB — данные + сессия автора (ADDENDUM 2026-12-13).
 *
 * «Файлы = память», как у квиза и инбокса:
 *   T5_ROOT/rplus-calibration/techniques.json   — каталог техник (read-only
 *     справочник, симлинк на data/rplus-calibration V2; 229 записей =
 *     исходная база V2 200 + V1-арсенал 29 — размер следует за данными);
 *   T5_ROOT/rplus-calibration/sources.json      — индекс источников;
 *   T5_ROOT/rplus-calibration/relationships.json — матрица связей;
 *   T5_ROOT/rplus-calibration-session.json     — СЕССИЯ АВТОРА (записываемая):
 *     ответы квиза, вердикты, статусы ревью, заметки.
 *
 * GET  → { techniques, sources, relationships, canon, session }
 * POST → merge сессии: { answers?, verdicts?, review?, notes? } по id
 *        (атомарно tmp → rename; пустой payload по id = очистка поля).
 * Advisory системы и вердикты автора хранятся раздельно и не
 * перезаписывают друг друга.
 */

const DATA_DIR = path.join(T5_ROOT, 'rplus-calibration');
const SESSION_PATH = path.join(T5_ROOT, 'rplus-calibration-session.json');

interface AnswerEntry {
  answer: 'PG-13' | 'R' | 'R+' | 'context-dependent';
  confidence: 'low' | 'medium' | 'high';
  at: string;
}
interface VerdictEntry {
  actual_rating: 'SFW' | 'PG-13' | 'R' | 'R+' | 'X' | null;
  confidence: 'low' | 'medium' | 'high';
  notes: string;
  batch_ref: string;
  slot_ref: string;
  worked_as_intended: boolean;
  readable_composition: boolean;
  redundant_or_poorly_combined: boolean;
  at: string;
  /* Oracle 2026-12-17 (crosswalk 05/06): отдельное измерение от рейтинга —
   * заполняет автор, НЕ триггер тира (двойная оценка EXP). */
  erotic_expressiveness?: 'present' | 'partial' | 'absent' | null;
}
interface ReviewEntry {
  status: 'not_reviewed' | 'reviewed' | 'accepted' | 'rejected';
  notes: string;
  at: string;
}
interface SessionFile {
  labId: string;
  answers: Record<string, AnswerEntry>;
  verdicts: Record<string, VerdictEntry>;
  review: Record<string, ReviewEntry>;
  notes: Record<string, string>;
  updatedAt: string | null;
}

const emptySession = (): SessionFile => ({
  labId: 'rplus-calibration-lab-1',
  answers: {},
  verdicts: {},
  review: {},
  notes: {},
  updatedAt: null,
});

async function readJsonSafe<T>(p: string, fallback: T): Promise<T> {
  try {
    return JSON.parse(await fs.readFile(p, 'utf8')) as T;
  } catch {
    return fallback;
  }
}

async function readSession(): Promise<SessionFile> {
  const raw = await readJsonSafe<SessionFile | null>(SESSION_PATH, null);
  if (!raw || typeof raw !== 'object') return emptySession();
  return { ...emptySession(), ...raw };
}

/** атомарная запись: tmp → rename (как у ответов квиза) */
async function writeSession(data: SessionFile): Promise<void> {
  const dir = path.dirname(SESSION_PATH);
  await fs.mkdir(dir, { recursive: true });
  const tmp = `${SESSION_PATH}.${randomBytes(6).toString('hex')}.tmp`;
  await fs.writeFile(tmp, JSON.stringify(data, null, 2), 'utf8');
  await fs.rename(tmp, SESSION_PATH);
}

async function readStaticData() {
  const techniques = await readJsonSafe<{ count: number; techniques: unknown[] } | null>(
    path.join(DATA_DIR, 'techniques.json'), null);
  const sources = await readJsonSafe<Record<string, unknown> | null>(
    path.join(DATA_DIR, 'sources.json'), null);
  const relationships = await readJsonSafe<Record<string, unknown> | null>(
    path.join(DATA_DIR, 'relationships.json'), null);
  /* канон Коула A1–A34 (§9 постмортема T5-53, 2026-12-18) — read-only
   * реестр того же каталога; в старых снимках может отсутствовать */
  const canon = await readJsonSafe<Record<string, unknown> | null>(
    path.join(DATA_DIR, 'canon.json'), null);
  /* Evidence-индекс (WP-7 THREAD5.2a Phase 2, 2026-12-19): read-only
   * производный вид поверх render_observations (165) + визуальный
   * фундамент; собирает tools/outcome_index.py lab-export; в старых
   * снимках может отсутствовать — тогда раздел честно скажет об этом */
  const evidence = await readJsonSafe<Record<string, unknown> | null>(
    path.join(DATA_DIR, 'evidence-index.json'), null);
  return {
    techniques: techniques?.techniques ?? [],
    techniquesCount: techniques?.count ?? 0,
    sources,
    relationships,
    canon,
    evidence,
  };
}

export async function GET() {
  const [data, session] = await Promise.all([readStaticData(), readSession()]);
  return NextResponse.json({ ...data, session });
}

function mergeRecord<T extends { at?: string }>(into: Record<string, T>, patch: Record<string, Partial<T> | null> | undefined, now: string): void {
  if (!patch) return;
  for (const [id, value] of Object.entries(patch)) {
    if (value === null || value === undefined) {
      delete into[id];
      continue;
    }
    into[id] = { ...into[id], ...value, at: now } as T;
  }
}

export async function POST(req: Request) {
  if (!writeAllowed(req)) return writeDenied();
  let body: { answers?: unknown; verdicts?: unknown; review?: unknown; notes?: unknown };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: 'невалидный JSON' }, { status: 400 });
  }
  const session = await readSession();
  const now = new Date().toISOString();
  mergeRecord(session.answers, body.answers as never, now);
  mergeRecord(session.verdicts, body.verdicts as never, now);
  mergeRecord(session.review, body.review as never, now);
  if (body.notes && typeof body.notes === 'object') {
    for (const [id, value] of Object.entries(body.notes as Record<string, string | null>)) {
      if (value === null || value === '') delete session.notes[id];
      else session.notes[id] = String(value);
    }
  }
  session.updatedAt = now;
  await writeSession(session);
  const answered = Object.keys(session.answers).length;
  const verdicts = Object.keys(session.verdicts).length;
  return NextResponse.json({ ok: true, answered, verdicts, updatedAt: now });
}

import { NextResponse } from 'next/server';
import { T5_ROOT } from '@/lib/t5/store';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
export const maxDuration = 30;

/**
 * R+ CALIBRATION LAB — экспорт собранных данных автора (ADDENDUM 2026-12-13).
 *
 * GET /api/t5/rplus/export?format=json|csv[&kind=session|full]
 *   json/session → сессия целиком (ответы квиза, вердикты, ревью, заметки);
 *   json/full    → сессия + справочные поля записей одним документом;
 *   csv          → плоские строки: id, name, category, answer, verdict,
 *                  review, notes (+ advisory для сравнения).
 *
 * Экспорт не меняет данные; читает те же файлы, что и лаборатория.
 */
import { promises as fs } from 'node:fs';
import path from 'node:path';

const DATA_DIR = path.join(T5_ROOT, 'rplus-calibration');
const SESSION_PATH = path.join(T5_ROOT, 'rplus-calibration-session.json');

async function readJsonSafe<T>(p: string, fallback: T): Promise<T> {
  try {
    return JSON.parse(await fs.readFile(p, 'utf8')) as T;
  } catch {
    return fallback;
  }
}

const esc = (v: unknown): string => {
  const s = String(v ?? '');
  return `"${s.replace(/"/g, '""').replace(/\r?\n/g, ' ')}"`;
};

export async function GET(req: Request) {
  const url = new URL(req.url);
  const format = (url.searchParams.get('format') ?? 'json').toLowerCase();
  const kind = (url.searchParams.get('kind') ?? 'session').toLowerCase();

  const session = await readJsonSafe<Record<string, unknown>>(SESSION_PATH, {
    labId: 'rplus-calibration-lab-1', answers: {}, verdicts: {}, review: {}, notes: {}, updatedAt: null,
  });
  const stamp = new Date().toISOString().slice(0, 10);

  if (format === 'csv') {
    const tech = await readJsonSafe<{ techniques: Record<string, Record<string, unknown>>[] } | null>(
      path.join(DATA_DIR, 'techniques.json'), null);
    const byId = new Map((tech?.techniques ?? []).map((t) => [String(t.id), t]));
    const answers = session.answers as Record<string, Record<string, unknown>>;
    const verdicts = session.verdicts as Record<string, Record<string, unknown>>;
    const review = session.review as Record<string, Record<string, unknown>>;
    const notes = session.notes as Record<string, string>;
    const ids = new Set([...Object.keys(answers), ...Object.keys(verdicts), ...Object.keys(review), ...Object.keys(notes)]);
    const header = [
      'id', 'name', 'category', 'rating_potential', 'r_plus_confidence',
      'quiz_answer', 'quiz_confidence',
      'verdict_actual_rating', 'verdict_confidence', 'verdict_notes',
      'verdict_batch_ref', 'verdict_slot_ref', 'worked_as_intended',
      'readable_composition', 'redundant_or_poorly_combined',
      'erotic_expressiveness',
      'review_status', 'review_notes', 'personal_notes',
    ];
    const rows = [...ids].sort().map((id) => {
      const t = byId.get(id) ?? {};
      const a = answers[id] ?? {};
      const v = verdicts[id] ?? {};
      const r = review[id] ?? {};
      return [
        id, t.name ?? '', t.category ?? '', t.rating_potential ?? '', t.r_plus_confidence ?? '',
        a.answer ?? '', a.confidence ?? '',
        v.actual_rating ?? '', v.confidence ?? '', v.notes ?? '',
        v.batch_ref ?? '', v.slot_ref ?? '',
        v.worked_as_intended ?? '', v.readable_composition ?? '', v.redundant_or_poorly_combined ?? '',
        v.erotic_expressiveness ?? '',
        r.status ?? '', r.notes ?? '', notes[id] ?? '',
      ].map(esc).join(',');
    });
    return new NextResponse('\uFEFF' + header.join(',') + '\n' + rows.join('\n') + '\n', {
      headers: {
        'content-type': 'text/csv; charset=utf-8',
        'content-disposition': `attachment; filename="rplus-calibration-${stamp}.csv"`,
      },
    });
  }

  if (kind === 'full') {
    const [techniques, sources, relationships] = await Promise.all([
      readJsonSafe(path.join(DATA_DIR, 'techniques.json'), null),
      readJsonSafe(path.join(DATA_DIR, 'sources.json'), null),
      readJsonSafe(path.join(DATA_DIR, 'relationships.json'), null),
    ]);
    return NextResponse.json(
      { exportedAt: new Date().toISOString(), session, techniques, sources, relationships },
      { headers: { 'content-disposition': `attachment; filename="rplus-calibration-full-${stamp}.json"` } },
    );
  }

  return NextResponse.json(session, {
    headers: { 'content-disposition': `attachment; filename="rplus-calibration-session-${stamp}.json"` },
  });
}

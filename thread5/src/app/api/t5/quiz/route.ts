import { NextResponse } from 'next/server';
import { promises as fs } from 'node:fs';
import path from 'node:path';
import { randomBytes } from 'node:crypto';
import { T5_ROOT } from '@/lib/t5/store';
import { writeAllowed, writeDenied } from '@/lib/t5/guard';
import type { AnswersFile, QuizFile } from '@/lib/t5/quiz-types';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
export const maxDuration = 30;

/**
 * QUIZ·100 — вопросы писца автору (заказ 2026-12-02).
 *
 * Хранение — тот же механизм «файлы = память», что у инбокса и спек:
 *   quiz/author-quiz.json         — неизменяемые вопросы (100, 12 секций);
 *   quiz/author-quiz-answers.json — ответы автора (мержатся по номеру).
 *
 * POST принимает { answers: { "12": "текст", ... } }: пустая строка = очистить
 * ответ. Запись атомарная (tmp → rename), как у меты инбокса. Никакой новой
 * базы/инфраструктуры — только файлы и этот маршрут.
 */

const QUIZ_DIR = path.join(T5_ROOT, 'quiz');
const QUIZ_PATH = path.join(QUIZ_DIR, 'author-quiz.json');
const ANSWERS_PATH = path.join(QUIZ_DIR, 'author-quiz-answers.json');

const emptyAnswers = (): AnswersFile => ({ quizId: 'author-quiz-100', answers: {}, updatedAt: null });

async function readQuiz(): Promise<QuizFile | null> {
  try {
    return JSON.parse(await fs.readFile(QUIZ_PATH, 'utf8')) as QuizFile;
  } catch {
    return null;
  }
}

async function readAnswers(): Promise<AnswersFile> {
  try {
    const raw = JSON.parse(await fs.readFile(ANSWERS_PATH, 'utf8')) as AnswersFile;
    if (!raw || typeof raw !== 'object' || !raw.answers) return emptyAnswers();
    return raw;
  } catch {
    return emptyAnswers();
  }
}

/** атомарная запись: tmp → rename (живой журнал не рвётся на середине) */
async function writeAnswers(data: AnswersFile): Promise<void> {
  await fs.mkdir(QUIZ_DIR, { recursive: true });
  const tmp = `${ANSWERS_PATH}.${randomBytes(6).toString('hex')}.tmp`;
  await fs.writeFile(tmp, JSON.stringify(data, null, 2), 'utf8');
  await fs.rename(tmp, ANSWERS_PATH);
}

function progressOf(quiz: QuizFile, answers: AnswersFile): { answered: number; total: number } {
  const total = quiz.sections.reduce((acc, s) => acc + s.questions.length, 0);
  const answered = quiz.sections
    .flatMap((s) => s.questions)
    .filter((q) => (answers.answers[String(q.n)]?.text ?? '').trim().length > 0).length;
  return { answered, total };
}

export async function GET() {
  try {
    const quiz = await readQuiz();
    if (!quiz) {
      return NextResponse.json({ error: 'quiz/author-quiz.json не найден' }, { status: 500 });
    }
    const answers = await readAnswers();
    return NextResponse.json({ quiz, answers, progress: progressOf(quiz, answers) });
  } catch (err) {
    return NextResponse.json({ error: String(err instanceof Error ? err.message : err) }, { status: 500 });
  }
}

interface PostBody {
  answers?: Record<string, string>;
}

export async function POST(req: Request) {
  if (!writeAllowed(req)) return writeDenied();
  let body: PostBody;
  try {
    body = (await req.json()) as PostBody;
  } catch {
    return NextResponse.json({ error: 'ожидаю JSON' }, { status: 400 });
  }
  const incoming = body.answers;
  if (!incoming || typeof incoming !== 'object' || Array.isArray(incoming)) {
    return NextResponse.json({ error: 'answers: объект { "номер": "текст" }' }, { status: 400 });
  }

  try {
    const quiz = await readQuiz();
    if (!quiz) return NextResponse.json({ error: 'quiz не найден' }, { status: 500 });
    const valid = new Set(quiz.sections.flatMap((s) => s.questions.map((q) => String(q.n))));
    const now = new Date().toISOString();
    const answers = await readAnswers();
    let saved = 0;
    for (const [n, text] of Object.entries(incoming)) {
      if (!valid.has(n) || typeof text !== 'string') continue;
      const trimmed = text.trim();
      if (trimmed.length === 0) {
        if (answers.answers[n]) {
          delete answers.answers[n];
          saved += 1;
        }
        continue;
      }
      answers.answers[n] = { text: trimmed, at: now };
      saved += 1;
    }
    answers.updatedAt = now;
    await writeAnswers(answers);
    return NextResponse.json({ saved, progress: progressOf(quiz, answers), answers });
  } catch (err) {
    return NextResponse.json({ error: String(err instanceof Error ? err.message : err) }, { status: 500 });
  }
}

'use client';

/**
 * QUIZ·100 — квиз писца автору (заказ 2026-12-02).
 *
 * Тот же визуальный язык, что у батчей: карточки t5-card, чипы, монотипные
 * метки, спокойный тёмный фон. 100 вопросов в 12 секциях, фильтр
 * «все / без ответа / отвеченные», автосохранение при расфокусе поля,
 * прогресс общий и по секциям, выгрузка JSON/Markdown.
 *
 * Ответы живут на сервере (quiz/author-quiz-answers.json через
 * /api/t5/quiz) — квиз можно продолжить позже в любой сессии.
 */

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Check, ChevronDown, ClipboardList, Download, Loader2, RefreshCw } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useToast } from '@/hooks/use-toast';
import { Textarea } from '@/components/ui/textarea';
import type { QuizQuestion, QuizSection } from '@/lib/t5/quiz-types';

interface QuizFile {
  id: string;
  title: string;
  subtitle?: string;
  sections: QuizSection[];
}
interface AnswerEntry {
  text: string;
  at: string;
}
type Answers = Record<string, AnswerEntry>;
/** Обёртка файла ответов (как в ответах API): { quizId, answers, updatedAt } */
interface AnswersFileDto {
  quizId?: string;
  answers?: Answers;
  updatedAt?: string | null;
}
type Filter = 'all' | 'todo' | 'done';

const FILTERS: { id: Filter; label: string }[] = [
  { id: 'all', label: 'все' },
  { id: 'todo', label: 'без ответа' },
  { id: 'done', label: 'отвеченные' },
];

/* мягкий JSON: шлюз на ошибке отдаёт HTML — не роняет квиз целиком */
async function readJson<T>(res: Response): Promise<T | null> {
  try {
    return (await res.json()) as T;
  } catch {
    return null;
  }
}

export function QuizView() {
  const [quiz, setQuiz] = useState<QuizFile | null>(null);
  const [answers, setAnswers] = useState<Answers>({});
  const [drafts, setDrafts] = useState<Record<string, string>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState<Filter>('all');
  const [open, setOpen] = useState<Set<string>>(new Set());
  const [savingId, setSavingId] = useState<string | null>(null);
  const [savedTick, setSavedTick] = useState<string | null>(null);
  const { toast } = useToast();
  const dirty = useRef<Set<string>>(new Set());

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch('/api/t5/quiz');
      const data = (await readJson<{ quiz?: QuizFile; answers?: AnswersFileDto; error?: string }>(res)) ?? {};
      if (!res.ok) throw new Error(data.error ?? 'Ошибка чтения квиза');
      setQuiz(data.quiz ?? null);
      const file: Answers = data.answers?.answers ?? {};
      setAnswers(file);
      const d: Record<string, string> = {};
      for (const [n, a] of Object.entries(file)) d[n] = a.text;
      setDrafts(d);
    } catch (err) {
      setError(String(err instanceof Error ? err.message : err));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  /* по загрузке: раскрыть первую секцию с неотвеченными — продолжение с места */
  useEffect(() => {
    if (!quiz) return;
    const firstUnanswered = quiz.sections.find((s) => s.questions.some((q) => !(answers[String(q.n)]?.text ?? '').trim()));
    const target = firstUnanswered ?? quiz.sections[0];
    if (target) setOpen(new Set([target.id]));
  }, [loading]);

  const isAnswered = useCallback(
    (n: number) => (answers[String(n)]?.text ?? '').trim().length > 0,
    [answers],
  );

  const counts = useMemo(() => {
    const total = quiz?.sections.reduce((acc, s) => acc + s.questions.length, 0) ?? 0;
    const done = quiz?.sections.flatMap((s) => s.questions).filter((q) => isAnswered(q.n)).length ?? 0;
    return { total, done, todo: total - done };
  }, [quiz, isAnswered]);

  const saveAnswer = useCallback(
    async (n: string) => {
      const text = (drafts[n] ?? '').trim();
      const had = isAnswered(Number(n));
      if (!had && text.length === 0) return; // пусто и было пусто — звать сервер незачем
      if (had && answers[n]?.text === text) return; // не изменилось
      setSavingId(n);
      try {
        const res = await fetch('/api/t5/quiz', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ answers: { [n]: text } }),
        });
        const data = (await readJson<{ saved?: number; answers?: AnswersFileDto; error?: string }>(res)) ?? {};
        if (!res.ok) throw new Error(data.error ?? 'Не сохранилось');
        if (data.answers) {
          setAnswers(data.answers.answers ?? {});
          setSavedTick(n);
          window.setTimeout(() => setSavedTick((cur) => (cur === n ? null : cur)), 2200);
        }
        dirty.current.delete(n);
      } catch (err) {
        toast({ title: 'Ответ не сохранён', description: String(err instanceof Error ? err.message : err) });
        dirty.current.add(n);
      } finally {
        setSavingId(null);
      }
    },
    [drafts, answers, isAnswered, toast],
  );

  /* уход со страницы с черновиком — попытка тихо сохранить */
  useEffect(() => {
    const onBefore = () => {
      if (dirty.current.size > 0) {
        void fetch('/api/t5/quiz', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ answers: Object.fromEntries([...dirty.current].map((n) => [n, drafts[n] ?? ''])) }),
          keepalive: true,
        });
      }
    };
    window.addEventListener('pagehide', onBefore);
    return () => window.removeEventListener('pagehide', onBefore);
  }, [drafts]);

  const exportAnswers = useCallback(
    (kind: 'json' | 'md') => {
      if (!quiz) return;
      const stamp = new Date().toISOString().slice(0, 16).replace('T', '_');
      let blob: Blob;
      if (kind === 'json') {
        blob = new Blob(
          [JSON.stringify({ quizId: quiz.id, exportedAt: new Date().toISOString(), progress: counts, answers }, null, 2)],
          { type: 'application/json' },
        );
      } else {
        const lines: string[] = [`# ${quiz.title} — ответы`, '', `Прогресс: ${counts.done}/${counts.total}`, ''];
        for (const s of quiz.sections) {
          const done = s.questions.filter((q) => isAnswered(q.n)).length;
          lines.push(`## ${s.title} (${done}/${s.questions.length})`, '');
          for (const q of s.questions) {
            lines.push(`### Q${q.n}. ${q.q}`, '', `_Зачем: ${q.why}_`, '');
            const a = answers[String(q.n)]?.text?.trim();
            lines.push(a ? `**Ответ:** ${a}` : '**Ответ:** —', '');
          }
        }
        blob = new Blob([lines.join('\n')], { type: 'text/markdown' });
      }
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `quiz-100-answers-${stamp}.${kind === 'json' ? 'json' : 'md'}`;
      a.click();
      URL.revokeObjectURL(url);
    },
    [quiz, answers, counts, isAnswered],
  );

  const toggleSection = (id: string) => {
    setOpen((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  if (loading) {
    return (
      <div className="t5-panel flex items-center justify-center gap-3 p-12 text-sm text-zinc-500">
        <Loader2 className="size-4 animate-spin text-t5-quiz" />
        читаю вопросы…
      </div>
    );
  }

  if (error) {
    return (
      <div className="t5-panel p-10 text-center text-sm text-red-400">
        {error}
        <div className="mt-4">
          <button type="button" onClick={() => void load()} className="t5-btn inline-flex items-center gap-2 font-mono text-xs">
            <RefreshCw className="size-3.5" /> ещё раз
          </button>
        </div>
      </div>
    );
  }

  if (!quiz) return <div className="t5-panel p-10 text-center text-sm text-zinc-500">квиз не найден</div>;

  const pct = counts.total > 0 ? Math.round((counts.done / counts.total) * 100) : 0;

  return (
    <div className="space-y-6">
      {/* шапка квиза */}
      <section className="t5-card p-5 sm:p-6">
        <div className="flex flex-wrap items-start justify-between gap-x-6 gap-y-3">
          <div className="min-w-0">
            <p className="t5-label flex items-center gap-2 text-t5-quiz">
              <ClipboardList className="size-3.5" /> Прилавок · опрос автора
            </p>
            <h1 className="mt-2 font-display text-2xl font-bold tracking-wide text-white sm:text-3xl">{quiz.title}</h1>
            <p className="mt-2 max-w-2xl text-sm leading-relaxed text-zinc-400">{quiz.subtitle}</p>
          </div>
          <div className="flex flex-col items-end gap-2">
            <div className="font-mono text-2xl font-bold tabular-nums text-white">
              {counts.done}
              <span className="text-base text-zinc-500">/{counts.total}</span>
            </div>
            <div className="flex gap-2">
              <button type="button" onClick={() => exportAnswers('json')} className="t5-btn inline-flex items-center gap-1.5 font-mono text-[11px]">
                <Download className="size-3" /> JSON
              </button>
              <button type="button" onClick={() => exportAnswers('md')} className="t5-btn inline-flex items-center gap-1.5 font-mono text-[11px]">
                <Download className="size-3" /> Markdown
              </button>
            </div>
          </div>
        </div>

        {/* прогресс */}
        <div className="mt-5 h-1.5 w-full overflow-hidden rounded-full bg-white/[0.06]">
          <div
            className="h-full rounded-full transition-all duration-500"
            style={{ width: `${pct}%`, background: 'linear-gradient(90deg, var(--t5-quiz), var(--t5-quiz-bright))' }}
          />
        </div>

        {/* фильтр */}
        <div className="mt-4 flex flex-wrap items-center gap-2">
          {FILTERS.map((f) => {
            const active = filter === f.id;
            const n = f.id === 'all' ? counts.total : f.id === 'todo' ? counts.todo : counts.done;
            return (
              <button
                key={f.id}
                type="button"
                onClick={() => setFilter(f.id)}
                className={cn(
                  't5-badge font-mono text-[11px] transition-colors',
                  active ? 'bg-t5-quiz/15 text-t5-quiz' : 'text-zinc-500 hover:text-zinc-300',
                )}
              >
                {f.label} · {n}
              </button>
            );
          })}
          <span className="ml-auto font-mono text-[10px] tracking-wide text-zinc-600">
            автосохранение при расфокусе поля · ответы переживают сессии
          </span>
        </div>
      </section>

      {/* секции */}
      {quiz.sections.map((section) => {
        const secDone = section.questions.filter((q) => isAnswered(q.n)).length;
        const visible = section.questions.filter((q) =>
          filter === 'all' ? true : filter === 'todo' ? !isAnswered(q.n) : isAnswered(q.n),
        );
        const isOpen = open.has(section.id);
        if (visible.length === 0 && filter !== 'all') return null;
        return (
          <section key={section.id} className="t5-card overflow-hidden">
            <button
              type="button"
              onClick={() => toggleSection(section.id)}
              aria-expanded={isOpen}
              className="flex w-full items-center gap-3 px-5 py-4 text-left focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-t5-quiz"
            >
              <span className="font-mono text-sm font-bold tracking-wide text-white">{section.title}</span>
              <span className="font-mono text-[11px] tabular-nums text-zinc-500">
                {secDone}/{section.questions.length}
              </span>
              <ChevronDown
                className={cn('ml-auto size-4 text-zinc-500 transition-transform', isOpen && 'rotate-180 text-t5-quiz')}
              />
            </button>
            {section.note && isOpen && (
              <p className="border-t border-white/[0.05] px-5 py-2.5 font-mono text-[11px] tracking-wide text-zinc-500">{section.note}</p>
            )}
            {isOpen && (
              <div className="divide-y divide-white/[0.05] border-t border-white/[0.05]">
                {visible.map((q) => (
                  <QuestionRow
                    key={q.n}
                    q={q}
                    answered={isAnswered(q.n)}
                    value={drafts[String(q.n)] ?? ''}
                    saving={savingId === String(q.n)}
                    saved={savedTick === String(q.n)}
                    onChange={(v) => {
                      const n = String(q.n);
                      setDrafts((prev) => ({ ...prev, [n]: v }));
                      dirty.current.add(n);
                    }}
                    onBlur={() => void saveAnswer(String(q.n))}
                  />
                ))}
              </div>
            )}
          </section>
        );
      })}

      <p className="pb-2 text-center font-mono text-[10px] tracking-wide text-zinc-600">
        {counts.todo > 0
          ? `осталось ${counts.todo} — заполняй в своём темпе, ответы уже сохранены`
          : 'все 100 отвечены — выгрузи JSON/Markdown и скажи писцу'}
      </p>
    </div>
  );
}

function QuestionRow({
  q,
  answered,
  value,
  saving,
  saved,
  onChange,
  onBlur,
}: {
  q: QuizQuestion;
  answered: boolean;
  value: string;
  saving: boolean;
  saved: boolean;
  onChange: (v: string) => void;
  onBlur: () => void;
}) {
  return (
    <div className="grid gap-3 px-5 py-4 sm:grid-cols-[3.5rem_1fr] sm:gap-4">
      <div className="flex items-start justify-start sm:justify-end">
        <span
          className={cn(
            'mt-0.5 inline-flex size-7 shrink-0 items-center justify-center rounded-md font-mono text-[11px] font-bold tabular-nums',
            answered ? 'bg-t5-quiz/15 text-t5-quiz' : 'bg-white/[0.05] text-zinc-500',
          )}
          aria-label={answered ? `вопрос ${q.n} отвечен` : `вопрос ${q.n} без ответа`}
        >
          {q.n}
        </span>
      </div>
      <div className="min-w-0">
        <p className="text-sm leading-relaxed text-zinc-200">{q.q}</p>
        <p className="mt-1 text-[11px] leading-relaxed text-zinc-500">Зачем спрашиваю: {q.why}</p>
        <div className="relative mt-3">
          <Textarea
            value={value}
            onChange={(e) => onChange(e.target.value)}
            onBlur={onBlur}
            rows={3}
            placeholder="твой ответ…"
            aria-label={`ответ на вопрос ${q.n}`}
            className="resize-y text-sm leading-relaxed"
          />
          <span className="pointer-events-none absolute right-2.5 top-2.5 flex items-center gap-1.5 font-mono text-[10px]">
            {saving && <Loader2 className="size-3 animate-spin text-t5-quiz" />}
            {!saving && saved && <Check className="size-3 text-t5-mint" />}
          </span>
        </div>
      </div>
    </div>
  );
}

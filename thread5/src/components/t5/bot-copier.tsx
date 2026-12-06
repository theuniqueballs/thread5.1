'use client';

/**
 * THREAD 5 — КОПИРОВАЛКА бота (пересборка по скринам чужого FORGE-UI):
 * группы полей в порядке формы Yodayo, счётчик «скопировано/всего»,
 * «Всё сразу» на группу, пометка ✓ зелёным после копирования,
 * бейдж «EN · чисто», сворачиваемые группы.
 */

import { useMemo, useState } from 'react';
import { Check, ChevronDown, Copy } from 'lucide-react';

import { cn } from '@/lib/utils';
import { copyText } from '@/components/t5/bits';

interface CopierField {
  key: string;
  label: string;
  desc: string;
  text: string;
  tok: number;
  warns: string[];
}

interface CopierGroup {
  title: string;
  fields: CopierField[];
}

interface BotCopierProps {
  groups: CopierGroup[];
}

export function BotCopier({ groups }: BotCopierProps) {
  /* занятые поля (с текстом) — считаются слотами копирования */
  const filled = useMemo(
    () =>
      groups.flatMap((g) => g.fields.filter((f) => f.text !== '').map((f) => ({ ...f, group: g.title }))),
    [groups],
  );
  const [copied, setCopied] = useState<Set<string>>(new Set());
  const [collapsed, setCollapsed] = useState<Set<string>>(new Set());

  const markCopied = (keys: string[]): void => {
    setCopied((prev) => {
      const next = new Set(prev);
      for (const k of keys) next.add(k);
      return next;
    });
  };

  const copyOne = async (key: string, text: string): Promise<void> => {
    if (await copyText(text)) markCopied([key]);
  };

  const copyGroup = async (title: string): Promise<void> => {
    const fields = filled.filter((f) => f.group === title);
    const text = fields.map((f) => f.text).join('\n\n');
    if (await copyText(text)) markCopied(fields.map((f) => f.key));
  };

  const copiedCount = filled.filter((f) => copied.has(f.key)).length;
  const cyrLeak = filled.some((f) => f.warns.some((wn) => wn.includes('кириллица')));

  return (
    <div className="t5-panel rounded-xl p-6 sm:p-8">
      <div className="space-y-1.5 text-xs leading-relaxed text-zinc-400">
        <p>
          Кнопка <span className="font-semibold text-emerald-300">зеленеет</span> после копирования и
          остаётся пометкой «уже взял». Нажми снова — скопирует ещё раз.
        </p>
        <p>
          Закон языка v1.3: в EN-полях нет кириллицы и em dash. Закон формата v1.4.2: реплики — в
          кавычках, всё прочее — в звёздочках, ритм «речь» *действие* «речь». SO-документы не
          проверяются — их читает thread5.
        </p>
      </div>

      <div className="mt-4 flex flex-wrap items-center gap-2">
        <span className="rounded-md border border-emerald-500/40 bg-emerald-500/10 px-2.5 py-1 font-mono text-xs text-emerald-300">
          {copiedCount}/{filled.length}
        </span>
        <span
          className={cn(
            'rounded-md border px-2.5 py-1 font-mono text-xs',
            cyrLeak
              ? 'border-rose-500/40 bg-rose-500/10 text-rose-300'
              : 'border-emerald-500/40 bg-emerald-500/10 text-emerald-300',
          )}
        >
          EN · {cyrLeak ? 'утечка кириллицы' : 'чисто'}
        </span>
        <button
          type="button"
          onClick={() => setCopied(new Set())}
          className="ml-auto rounded-md border border-white/10 px-2.5 py-1 text-[11px] text-zinc-400 transition-colors hover:border-white/25 hover:text-zinc-200"
        >
          сброс пометок
        </button>
      </div>

      <div className="mt-4 space-y-3">
        {groups.map((g) => {
          const groupFields = g.fields.filter((f) => f.text !== '');
          const gCopied = groupFields.filter((f) => copied.has(f.key)).length;
          const isCollapsed = collapsed.has(g.title);
          const allCopied = groupFields.length > 0 && gCopied === groupFields.length;
          return (
            <div key={g.title} className="rounded-lg border border-white/[0.07] bg-white/[0.02]">
              <div className="flex flex-wrap items-center gap-2 border-b border-white/[0.05] px-3 py-2">
                <button
                  type="button"
                  onClick={() =>
                    setCollapsed((prev) => {
                      const next = new Set(prev);
                      if (next.has(g.title)) next.delete(g.title);
                      else next.add(g.title);
                      return next;
                    })
                  }
                  className="flex min-w-0 flex-1 items-center gap-2 text-left"
                  aria-expanded={!isCollapsed}
                >
                  <ChevronDown className={cn('size-3.5 text-zinc-500 transition-transform', !isCollapsed && 'rotate-180')} />
                  <span className="truncate text-xs font-bold tracking-wide text-zinc-200">{g.title}</span>
                </button>
                <span className="rounded border border-white/10 px-1.5 py-0.5 font-mono text-[10px] text-zinc-400">
                  {gCopied}/{groupFields.length}
                </span>
                <button
                  type="button"
                  onClick={() => void copyGroup(g.title)}
                  className="flex items-center gap-1.5 rounded-md border border-white/10 px-2.5 py-1 text-[11px] text-zinc-300 transition-colors hover:border-white/25 hover:text-zinc-100"
                >
                  <Copy className="size-3" /> Всё сразу
                </button>
              </div>
              {!isCollapsed && (
                <div className="divide-y divide-white/[0.04]">
                  {g.fields.map((f) => {
                    const taken = copied.has(f.key);
                    return (
                      <div
                        key={f.key}
                        className={cn('flex items-center gap-3 px-3 py-2', taken && 'bg-emerald-500/[0.05]')}
                      >
                        <div className="w-44 shrink-0">
                          <p className={cn('text-xs font-medium', taken ? 'text-emerald-300' : 'text-zinc-200')}>
                            {f.label}
                          </p>
                          <p className="text-[10px] leading-tight text-zinc-600">{f.desc}</p>
                        </div>
                        <p className="t5-scroll min-w-0 flex-1 max-h-12 overflow-y-auto font-mono text-[11px] leading-relaxed text-zinc-400">
                          {f.text || <span className="text-zinc-700">— пусто —</span>}
                        </p>
                        {f.text ? (
                          <button
                            type="button"
                            onClick={() => void copyOne(f.key, f.text)}
                            aria-label={`копи ${f.label}`}
                            className={cn(
                              'flex size-7 shrink-0 items-center justify-center rounded-md border transition-colors',
                              taken
                                ? 'border-emerald-500/50 bg-emerald-500/15 text-emerald-300'
                                : 'border-white/10 text-zinc-400 hover:border-white/30 hover:text-zinc-100',
                            )}
                          >
                            {taken ? <Check className="size-3.5" /> : <Copy className="size-3.5" />}
                          </button>
                        ) : (
                          <span className="size-7 shrink-0" />
                        )}
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}

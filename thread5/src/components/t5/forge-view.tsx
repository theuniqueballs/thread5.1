'use client';

/**
 * FORGE — вкладка кузницы: ростер ботов Yodayo Tavern и дорожка картинок
 * в пределах thread5. FORGE почти не зависит от треда — здесь для ботов
 * делаются только картинки (промпты): Special Orders с канон-раном VERBATIM.
 * Ростер и мост читаются из живого дерева bot-forge/ + specs/forge-bridge.json.
 */

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { ArrowLeft, ArrowUpRight } from 'lucide-react';
import { format } from 'date-fns';
import { cn } from '@/lib/utils';
import { CopyButton, T5Markdown } from '@/components/t5/bits';
import { BotCopier } from '@/components/t5/bot-copier';
import type { ForgeBot, ForgeOrder } from '@/lib/t5/types';

type ArchivedOrder = ForgeOrder & { bot: string };

interface ForgeViewProps {
  bots: ForgeBot[];
  archived: ArchivedOrder[];
  loading: boolean;
  /** слаг открытого бота (view kind: 'bot') или null — ростер */
  activeSlug: string | null;
  onOpenBot: (slug: string) => void;
  onOpenSpecial: (slug: string) => void;
  onBack: () => void;
}

/* ── чипы ───────────────────────────────────────────────────────────── */

const STATUS_TONE: Record<string, string> = {
  live: 'border-t5-mint/40 bg-t5-mint/10 text-t5-mint-bright',
  draft: 'border-t5-violet/40 bg-t5-violet/10 text-t5-violet-bright',
  prototype: 'border-white/12 bg-white/[0.05] text-zinc-300',
};

function StatusChip({ status }: { status: string | null }) {
  if (!status) return null;
  return (
    <span className={cn('rounded-md border px-2 py-0.5 font-mono text-[10px] uppercase tracking-wider', STATUS_TONE[status] ?? STATUS_TONE.prototype)}>
      {status}
    </span>
  );
}

function RatingChip({ rating }: { rating: string | null }) {
  if (!rating) return null;
  const hot = /r/i.test(rating);
  return (
    <span className={cn('rounded-md border px-2 py-0.5 font-mono text-[10px] tracking-wider', hot ? 'border-t5-rose/40 bg-t5-rose/10 text-t5-rose-bright' : 'border-white/12 bg-white/[0.05] text-zinc-400')}>
      {rating}
    </span>
  );
}

/** дорожки картинок: SO (в FORGE) · IE · MOTION · рендеры */
function TrackRow({ b }: { b: ForgeBot }) {
  const cells: { label: string; value: string | boolean; tone?: string }[] = [
    { label: 'SO', value: b.tracks.forgeSo > 0 ? String(b.tracks.forgeSo) : false, tone: 'text-t5-forge-bright' },
    { label: 'IE', value: b.tracks.ie, tone: 'text-t5-forge-bright' },
    { label: 'MOTION', value: b.tracks.motion, tone: 'text-t5-forge-bright' },
    { label: 'рендеры', value: b.tracks.renders > 0 ? String(b.tracks.renders) : false, tone: 'text-t5-forge-bright' },
  ];
  return (
    <div className="relative z-10 flex flex-wrap items-center gap-x-2 gap-y-1 border-t border-white/[0.06] pl-2 pt-3 font-mono text-[11px] tabular-nums">
      <span className="text-zinc-500">дорожка:</span>
      {cells.map((c) => (
        <span key={c.label} className={c.value ? c.tone : 'text-zinc-700 line-through decoration-zinc-800'}>
          {c.label}
          {typeof c.value === 'string' ? `×${c.value}` : ''}
        </span>
      ))}
    </div>
  );
}

/* ── карточка бота ──────────────────────────────────────────────────── */

function BotCard({ b, onOpen, onOpenSpecial }: { b: ForgeBot; onOpen: () => void; onOpenSpecial: (slug: string) => void }) {
  const d = new Date(b.mtime);
  return (
    <div className="t5-frame group relative flex flex-col overflow-hidden p-5 transition-transform duration-200 ease-out hover:-translate-y-0.5">
      <span className="t5-card absolute inset-0" aria-hidden />
      <span
        aria-hidden
        className="absolute inset-y-0 left-0 z-10 w-[3px] opacity-80 transition-opacity group-hover:opacity-100"
        style={{ background: 'linear-gradient(180deg, var(--t5-forge), color-mix(in srgb, var(--t5-forge) 8%, transparent))' }}
      />
      <button
        type="button"
        onClick={onOpen}
        aria-label={`Открыть документ ${b.code}`}
        className="relative z-10 flex flex-col gap-2 p-0 text-left focus-visible:outline-none"
      >
        <span className="flex flex-wrap items-baseline gap-2.5 pl-2">
          <span className="font-mono text-[17px] font-bold tracking-tight text-zinc-100 transition-colors group-hover:text-t5-forge-bright">
            {b.code}
          </span>
          <span className="text-sm font-semibold text-zinc-200">{b.nickname ?? b.slug}</span>
          {b.version && <span className="font-mono text-[10px] text-zinc-500">{b.version}</span>}
          <StatusChip status={b.status} />
          <RatingChip rating={b.rating} />
          {!Number.isNaN(d.getTime()) && d.getFullYear() > 1970 && (
            <span className="ml-auto shrink-0 font-mono text-[11px] tabular-nums text-zinc-500">{format(d, 'dd.MM HH:mm')}</span>
          )}
        </span>
        <span className="pl-2 text-[13px] leading-snug text-zinc-400 line-clamp-2">{b.name ?? b.slug}</span>
      </button>

      {b.orders.length > 0 && (
        <div className="relative z-10 mt-3 flex flex-wrap items-center gap-1.5 pl-2">
          <span className="font-mono text-[10px] uppercase tracking-wider text-zinc-500">полка T5:</span>
          {b.orders.map((o) => (
            <button
              key={o.t5}
              type="button"
              onClick={() => onOpenSpecial(o.t5)}
              title={`${o.order}${o.note ? ` — ${o.note}` : ''}`}
              className="rounded-md border border-t5-rose/30 bg-t5-rose/[0.08] px-2 py-0.5 font-mono text-[11px] text-t5-rose-bright transition-colors hover:border-t5-rose/60 hover:bg-t5-rose/15"
            >
              {o.t5}
              <span className="ml-1 text-zinc-500">↤{o.forge}</span>
            </button>
          ))}
        </div>
      )}

      <TrackRow b={b} />
    </div>
  );
}

/* ── скелетоны ──────────────────────────────────────────────────────── */

function RosterSkeleton() {
  return (
    <section aria-label="Кузница FORGE" aria-busy="true" className="space-y-4">
      <div className="flex items-center justify-between">
        <div className="t5-skel h-3 w-40" />
        <div className="t5-skel h-9 w-28 rounded-lg" />
      </div>
      <div className="t5-skel h-32 w-full rounded-2xl" />
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
        {Array.from({ length: 6 }, (_, i) => (
          <div key={i} className="t5-skel h-44 rounded-xl" />
        ))}
      </div>
    </section>
  );
}

function DocSkeleton() {
  return (
    <div className="space-y-3 py-6" aria-busy="true" aria-hidden>
      <div className="t5-skel mb-6 h-5 w-52" />
      {Array.from({ length: 9 }, (_, i) => (
        <div key={i} className="t5-skel h-3.5" style={{ width: `${58 + ((i * 13) % 38)}%` }} />
      ))}
    </div>
  );
}

/* ── вью бота: паспорт + BOT-DOC ────────────────────────────────────── */

/* кэш доков ботов на уровне модуля — переживает уход со вкладки (как доки памяти) */
const botDocs = new Map<string, string>();

/* карточка Yodayo: публикуемые поля из BOT-DOC (парсер — /api/t5/forge/[slug]) */
interface CardField {
  key: string;
  label: string;
  text: string;
  tok: number;
  chars: number;
  warns: string[];
}
interface ForgeCardView {
  fields: CardField[];
  fails: number;
}
const botIeDocs = new Map<string, string>();
const botMotionDocs = new Map<string, string>();
const botRenders = new Map<string, string[]>();
const botGroups = new Map<string, { title: string; fields: { key: string; label: string; desc: string; text: string; tok: number; warns: string[] }[] }[]>();
const botMotionPresets = new Map<string, { title: string; kind: string; prompt: string }[]>();
const botCards = new Map<string, ForgeCardView>();

type BotTab = 'overview' | 'copier' | 'ie' | 'motion' | 'renders' | 'doc';

const BOT_TABS: { key: BotTab; label: string }[] = [
  { key: 'overview', label: 'ОБЗОР' },
  { key: 'copier', label: 'КОПИРОВАЛКА' },
  { key: 'ie', label: 'IE-ПРОМПТЫ' },
  { key: 'motion', label: 'ЗАСТАВКА · MOTION' },
  { key: 'renders', label: 'РЕНДЕРЫ' },
  { key: 'doc', label: 'ДОКУМЕНТ' },
];

interface IeSection {
  title: string;
  prompt: string;
}

/** Секции IE-пачки: ### заголовок + первый fenced-блок = промпт. */
function parseIeSections(md: string): IeSection[] {
  const out: IeSection[] = [];
  for (const chunk of md.split(/^### /m)) {
    if (!chunk.trim()) continue;
    const nl = chunk.indexOf('\n');
    const title = chunk.slice(0, nl).trim();
    if (!/^(ST|BG|PP)-/.test(title)) continue;
    const fence = /```[a-z]*\n([\s\S]*?)```/.exec(chunk);
    if (!fence) continue;
    out.push({ title, prompt: fence[1].trim() });
  }
  return out;
}

function BotView({ slug, bots, onOpenSpecial, onBack }: { slug: string; bots: ForgeBot[]; onOpenSpecial: (s: string) => void; onBack: () => void }) {
  const [tab, setTab] = useState<BotTab>('overview');
  const [doc, setDoc] = useState<string | null>(() => botDocs.get(slug) ?? null);
  const [card, setCard] = useState<ForgeCardView | null>(() => botCards.get(slug) ?? null);
  const [ie, setIe] = useState<string | null>(() => botIeDocs.get(slug) ?? null);
  const [motion, setMotion] = useState<string | null>(() => botMotionDocs.get(slug) ?? null);
  const [renders, setRenders] = useState<string[]>(() => botRenders.get(slug) ?? []);
  const [groups, setGroups] = useState<{ title: string; fields: { key: string; label: string; desc: string; text: string; tok: number; warns: string[] }[] }[]>(() => botGroups.get(slug) ?? []);
  const [motionPresets, setMotionPresets] = useState<{ title: string; kind: string; prompt: string }[]>(() => botMotionPresets.get(slug) ?? []);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(!botDocs.has(slug));
  const inFlight = useRef(false);

  const load = useCallback(async () => {
    if (inFlight.current) return;
    inFlight.current = true;
    setPending(true);
    setError(null);
    try {
      const res = await fetch(`/api/t5/forge/${encodeURIComponent(slug)}`, { cache: 'no-store' });
      const data = (await res.json()) as {
        doc?: string;
        card?: ForgeCardView;
        groups?: { title: string; fields: { key: string; label: string; desc: string; text: string; tok: number; warns: string[] }[] }[];
        motionPresets?: { title: string; kind: string; prompt: string }[];
        ie?: string;
        motion?: string;
        renders?: string[];
        error?: string;
      };
      if (!res.ok || typeof data.doc !== 'string') throw new Error(data.error ?? 'BOT-DOC не найден');
      botDocs.set(slug, data.doc);
      setDoc(data.doc);
      if (data.card) {
        botCards.set(slug, data.card);
        setCard(data.card);
      }
      if (typeof data.ie === 'string') {
        botIeDocs.set(slug, data.ie);
        setIe(data.ie);
      }
      if (data.groups) {
        botGroups.set(slug, data.groups);
        setGroups(data.groups);
      }
      if (data.motionPresets) {
        botMotionPresets.set(slug, data.motionPresets);
        setMotionPresets(data.motionPresets);
      }
      if (typeof data.motion === 'string') {
        botMotionDocs.set(slug, data.motion);
        setMotion(data.motion);
      }
      if (Array.isArray(data.renders)) {
        botRenders.set(slug, data.renders);
        setRenders(data.renders);
      }
    } catch (err) {
      setError(String(err instanceof Error ? err.message : err));
    } finally {
      inFlight.current = false;
      setPending(false);
    }
  }, [slug]);

  useEffect(() => {
    void load();
  }, [load]);

  const b = bots.find((x) => x.slug === slug) ?? null;
  const ieSections = useMemo(() => (ie ? parseIeSections(ie) : []), [ie]);
  const motionTransitions = useMemo(
    () => motionPresets.filter((p) => p.kind === 'transition'),
    [motionPresets],
  );
  const motionLoops = useMemo(
    () => motionPresets.filter((p) => p.kind !== 'transition'),
    [motionPresets],
  );

  return (
    <section aria-label={`FORGE · ${b?.code ?? slug}`} className="space-y-4">
      <div className="flex flex-wrap items-center gap-2">
        <button type="button" onClick={onBack} className="t5-btn !px-2.5 font-mono text-[11px] tracking-wider">
          <ArrowLeft className="size-3.5" /> РОСТЕР
        </button>
        <div className="flex flex-wrap gap-1.5">
          {BOT_TABS.map((t) => (
            <button
              key={t.key}
              type="button"
              onClick={() => setTab(t.key)}
              className={cn(
                'rounded-md border px-3 py-1.5 font-mono text-[11px] tracking-wider transition-colors',
                tab === t.key
                  ? 'border-t5-forge/60 bg-t5-forge/10 text-t5-forge-bright'
                  : 'border-white/10 text-zinc-400 hover:border-white/25 hover:text-zinc-200',
              )}
            >
              {t.label}
              {t.key === 'ie' && ieSections.length > 0 ? <span className="ml-1.5 text-zinc-500">{ieSections.length}</span> : null}
              {t.key === 'motion' && motion ? <span className="ml-1.5 text-zinc-500">✓</span> : null}
            </button>
          ))}
        </div>
      </div>

      {tab === 'overview' && (
        <>
          <div className="t5-panel relative overflow-hidden rounded-2xl p-6 sm:p-8">
            <span
              aria-hidden
              className="pointer-events-none absolute -right-20 -top-24 h-64 w-64 rounded-full opacity-30 blur-3xl"
              style={{ background: 'radial-gradient(circle, color-mix(in srgb, var(--t5-forge) 22%, transparent), transparent 70%)' }}
            />
            <div className="relative flex flex-wrap items-center gap-2.5">
              <span className="font-mono text-2xl font-bold tracking-tight text-t5-forge-bright">{b?.code ?? slug}</span>
              <span className="font-display text-lg font-bold text-white">{b?.nickname ?? ''}</span>
              <StatusChip status={b?.status ?? null} />
              <RatingChip rating={b?.rating ?? null} />
              {b?.version && <span className="font-mono text-[11px] text-zinc-500">{b.version}</span>}
            </div>
            {b?.name && <p className="relative mt-2 max-w-2xl text-sm leading-snug text-zinc-300">{b.name}</p>}
            <div className="relative mt-3 flex flex-wrap items-center gap-1.5">
              {b?.categories.map((c) => (
                <span key={c} className="rounded-md border border-white/10 bg-white/[0.04] px-2 py-0.5 text-[11px] text-zinc-400">{c}</span>
              ))}
            </div>

            {renders.length > 0 ? (
              <figure className="relative mt-5 flex flex-wrap items-start gap-4 border-t border-white/[0.07] pt-4">
                <img
                  src={`/api/t5/forge/${encodeURIComponent(slug)}/render?file=${encodeURIComponent(renders[0])}`}
                  alt={`превью-рендер: ${renders[0]}`}
                  className="max-h-[420px] w-auto rounded-lg border border-white/10"
                />
                <figcaption className="max-w-xs space-y-1.5">
                  <p className="t5-label">Кадр А · превью-рендер</p>
                  <p className="font-mono text-[10px] leading-relaxed text-zinc-500">{renders[0]}</p>
                  {renders.length > 1 ? (
                    <p className="text-[11px] text-zinc-500">в renders/ ещё {renders.length - 1} файл(ов)</p>
                  ) : null}
                </figcaption>
              </figure>
            ) : null}

            {b && b.orders.length > 0 && (
              <div className="relative mt-5 border-t border-white/[0.07] pt-4">
                <p className="t5-label mb-2">Заказы на полке thread5</p>
                <div className="flex flex-wrap gap-1.5">
                  {b.orders.map((o) => (
                    <button
                      key={o.t5}
                      type="button"
                      onClick={() => onOpenSpecial(o.t5)}
                      className="group/order inline-flex items-center gap-1.5 rounded-md border border-t5-rose/30 bg-t5-rose/[0.08] px-2.5 py-1 font-mono text-[11px] text-t5-rose-bright transition-colors hover:border-t5-rose/60 hover:bg-t5-rose/15"
                    >
                      {o.t5}
                      <span className="text-zinc-500">↤{o.forge}</span>
                      <span className="text-zinc-300">«{o.order}»</span>
                      <ArrowUpRight className="size-3 opacity-0 transition-opacity group-hover/order:opacity-100" />
                    </button>
                  ))}
                </div>
                {b.orders.some((o) => o.note) && (
                  <ul className="mt-2.5 space-y-1 text-[11px] leading-relaxed text-zinc-500">
                    {b.orders.filter((o) => o.note).map((o) => (
                      <li key={o.t5}>
                        <span className="font-mono text-t5-rose/70">{o.t5}</span> — {o.note}
                      </li>
                    ))}
                  </ul>
                )}
              </div>
            )}
            {b && <div className="relative mt-4"><TrackRow b={b} /></div>}
          </div>
        </>
      )}

      {tab === 'copier' && (
        groups.length > 0 ? (
          <div className="t5-panel rounded-xl p-6 sm:p-8">
            <div className="mb-3 flex flex-wrap items-center gap-2.5">
              <p className="t5-label" style={{ color: 'var(--t5-forge)' }}>
                Карточка Yodayo — копи по полям
              </p>
              <span className="font-mono text-[11px] text-zinc-500">
                порядок формы создания бота · engine (L03) — внутренний, не публикуется
              </span>
              <span className="rounded-md border border-white/10 bg-white/[0.03] px-2 py-0.5 font-mono text-[10px] text-zinc-400">
                заполни форму → собери бота
              </span>
              <span
                className={cn(
                  'ml-auto rounded-md border px-2 py-0.5 font-mono text-[10px]',
                  (card?.fails ?? 0) === 0
                    ? 'border-emerald-500/40 bg-emerald-500/10 text-emerald-300'
                    : 'border-amber-500/40 bg-amber-500/10 text-amber-300',
                )}
              >
                {(card?.fails ?? 0) === 0 ? 'ALL GATES OK' : `законов нарушено: ${card?.fails ?? 0}`}
              </span>
              <span className="w-full">
                <CopyButton
                  text={(card?.fields ?? [])
                    .filter((f) => f.text)
                    .map((f) => `===== ${f.label} · ${f.tok} tok =====\n${f.text}`)
                    .join('\n\n')}
                  label="копи ВСЮ карточку"
                  className="!w-full !justify-center !py-2 !text-xs font-semibold !border-t5-forge/50 !bg-t5-forge/10 !text-t5-forge-bright hover:!bg-t5-forge/20"
                />
              </span>
            </div>
            <BotCopier groups={groups} />
          </div>
        ) : (
          <div className="t5-panel rounded-xl p-6 text-sm text-zinc-500">группы не распарсились — полная форма в BOT-DOC</div>
        )
      )}

      {tab === 'ie' && (
        <div className="t5-panel rounded-xl p-6 sm:p-8">
          <div className="mb-3 flex flex-wrap items-center gap-2.5">
            <p className="t5-label" style={{ color: 'var(--t5-forge)' }}>
              IE-пачка — копи промпт → Image Editor
            </p>
            <span className="ml-auto font-mono text-[11px] text-zinc-500">
              {ieSections.length > 0 ? `${ieSections.length} промпт(ов)` : 'секций не найдено'}
            </span>
          </div>
          {ieSections.length > 0 ? (
            <div className="grid gap-2 lg:grid-cols-2">
              {ieSections.map((sec, i) => (
                <div key={i} className="rounded-lg border border-white/[0.07] bg-white/[0.02]">
                  <div className="flex items-center gap-2 border-b border-white/[0.05] px-2.5 py-1.5">
                    <span className="min-w-0 flex-1 truncate font-mono text-[11px] font-semibold text-zinc-200">{sec.title}</span>
                    <CopyButton text={sec.prompt} label="копи" className="!px-2 !py-0.5 text-[10px]" />
                  </div>
                  <p className="t5-scroll max-h-32 overflow-y-auto px-2.5 py-2 font-mono text-[11px] leading-relaxed text-zinc-400">
                    {sec.prompt}
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-sm text-zinc-500">IE-пачка не распарсилась — полные секции в BOT-DOC</p>
          )}
        </div>
      )}

      {tab === 'motion' && (
        <div className="t5-panel rounded-xl p-6 sm:p-8">
          <div className="mb-3 flex flex-wrap items-center gap-2.5">
            <p className="t5-label" style={{ color: 'var(--t5-forge)' }}>
              Пресеты · готовые лупы и переходы
            </p>
            <span className="ml-auto font-mono text-[11px] text-zinc-500">рендер кадра А + промпт</span>
          </div>
          {motionTransitions.length + motionLoops.length > 0 ? (
            <div className="space-y-2">
              {[...motionTransitions, ...motionLoops].map((preset, i) => (
                <div key={i} className="rounded-lg border border-white/[0.07] bg-white/[0.02]">
                  <div className="flex flex-wrap items-center gap-2 border-b border-white/[0.05] px-2.5 py-1.5">
                    <span
                      className={cn(
                        'rounded px-1.5 py-0.5 text-[10px] font-semibold',
                        preset.kind === 'transition'
                          ? 'border border-emerald-500/40 bg-emerald-500/10 text-emerald-300'
                          : 'border border-white/10 bg-white/[0.04] text-zinc-300',
                      )}
                    >
                      {preset.kind === 'transition' ? 'переход двухкадровки' : 'луп'}
                    </span>
                    <span className="min-w-0 flex-1 truncate text-xs font-semibold text-zinc-200">{preset.title}</span>
                    <CopyButton text={preset.prompt} label="копи" className="!px-2 !py-0.5 text-[10px]" />
                  </div>
                  <p className="t5-scroll max-h-24 overflow-y-auto px-2.5 py-2 font-mono text-[11px] leading-relaxed text-zinc-400">
                    {preset.prompt}
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-sm text-zinc-500">MOTION-дока нет — переходы собираются после первого рендера</p>
          )}
        </div>
      )}

      {tab === 'renders' && (
        <div className="t5-panel rounded-xl p-6 sm:p-8">
          <p className="t5-label mb-3" style={{ color: 'var(--t5-forge)' }}>
            Рендеры · превью
          </p>
          {renders.length > 0 ? (
            <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {renders.map((f) => (
                <figure key={f} className="overflow-hidden rounded-lg border border-white/[0.07]">
                  <img
                    src={`/api/t5/forge/${encodeURIComponent(slug)}/render?file=${encodeURIComponent(f)}`}
                    alt={f}
                    className="w-full"
                  />
                  <figcaption className="border-t border-white/[0.05] px-2.5 py-1.5 font-mono text-[10px] text-zinc-500">{f}</figcaption>
                </figure>
              ))}
            </div>
          ) : (
            <p className="text-sm text-zinc-500">рендеров пока нет — кадр А после первого превью</p>
          )}
        </div>
      )}

      {tab === 'doc' && (
        <div className="t5-panel t5-scroll max-h-none overflow-y-auto rounded-xl p-6 sm:p-8">
          {pending && <DocSkeleton />}
          {error && !pending && <p className="text-sm text-red-400">{error}</p>}
          {!pending && !error && doc && <T5Markdown content={doc} />}
        </div>
      )}
    </section>
  );
}



/* ── корневое вью ───────────────────────────────────────────────────── */

export function ForgeView({ bots, archived, loading, activeSlug, onOpenBot, onOpenSpecial, onBack }: ForgeViewProps) {
  if (activeSlug) {
    return <BotView slug={activeSlug} bots={bots} onOpenSpecial={onOpenSpecial} onBack={onBack} />;
  }
  if (loading) return <RosterSkeleton />;

  const live = bots.filter((b) => b.status === 'live').length;
  const ordersOnShelf = bots.reduce((acc, b) => acc + b.orders.length, 0) + archived.length;
  const stats = [
    { value: String(bots.length), label: 'ботов' },
    { value: String(live), label: 'live' },
    { value: String(bots.filter((b) => b.status === 'prototype').length), label: 'прототипов' },
    { value: String(ordersOnShelf), label: 'заказов на полке' },
  ];

  return (
    <section aria-label="Кузница FORGE" className="space-y-9">
      <div className="t5-frame relative overflow-hidden rounded-2xl border border-white/[0.08] p-6 sm:p-9">
        <span
          aria-hidden
          className="pointer-events-none absolute -right-24 -top-32 h-80 w-80 rounded-full opacity-40 blur-3xl"
          style={{ background: 'radial-gradient(circle, color-mix(in srgb, var(--t5-forge) 20%, transparent), transparent 70%)' }}
        />
        <div className="relative max-w-2xl">
          <p className="t5-label mb-4 flex items-center gap-3" style={{ color: 'var(--t5-forge)' }}>
            <span className="inline-block h-px w-10" style={{ background: 'linear-gradient(90deg, var(--t5-forge), transparent)' }} aria-hidden />
            Прилавок · кузница
          </p>
          <h1 className="font-display text-[26px] font-bold uppercase leading-[1.08] tracking-tight sm:text-3xl">
            <span className="t5-gradient-text">FORGE</span>
          </h1>
          <p className="mt-4 max-w-xl text-sm leading-relaxed text-zinc-400 sm:text-[15px]">
            Конвейер ботов Yodayo Tavern. FORGE почти не зависит от треда — здесь для ботов делаются
            только <span className="text-t5-rose-bright/90">картинки</span>: Special Orders с канон-раном VERBATIM
            из BOT-DOC §L02. Мост машинный — <span className="font-mono text-[12px] text-zinc-300">specs/forge-bridge.json</span>.
          </p>
          <dl className="mt-7 flex flex-wrap items-stretch gap-2.5">
            {stats.map((s) => (
              <div
                key={s.label}
                className="rounded-xl border border-white/[0.08] bg-white/[0.025] px-4 py-2.5 shadow-[inset_0_1px_0_rgb(255_255_255/0.05)] backdrop-blur-md transition-colors duration-200 hover:border-white/[0.16]"
              >
                <dt className="t5-label mb-1">{s.label}</dt>
                <dd className="font-mono text-lg font-bold leading-none tabular-nums text-white sm:text-xl">{s.value}</dd>
              </div>
            ))}
          </dl>
        </div>
        <div className="t5-shimmer mt-8 h-px w-full bg-gradient-to-r from-transparent via-t5-forge/40 to-transparent" aria-hidden />
      </div>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
        {bots.map((b) => (
          <BotCard key={b.slug} b={b} onOpen={() => onOpenBot(b.slug)} onOpenSpecial={onOpenSpecial} />
        ))}
      </div>

      {archived.length > 0 && (
        <p className="text-xs leading-relaxed text-zinc-500">
          {archived.map((o) => (
            <span key={o.t5} className="mr-4 font-mono">
              {o.t5} — архивный бот {o.bot}
            </span>
          ))}
          (бот уже не в ростере, заказ остался на полке)
        </p>
      )}

      <p className="text-xs leading-relaxed text-zinc-500">
        Новые боты — только с брифом автора (правило INDEX.md №6). Язык карточки — EN only; канон-ран вшивается
        в POS verbatim, имя бота в POS не входит. B-02 не существует — номер пропущен при синке, не занимать.
      </p>
    </section>
  );
}

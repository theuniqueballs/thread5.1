'use client';

/**
 * СОК — полка «самого сока» (клавиша 8, янтарный, приказ «работа на ночь»).
 *
 * Живой скорер: сегменты-чипы — кликнул «+ бельё», «+ камера между колен» —
 * POS собирается строкой, ratingScore (зеркало печи, тот же алгоритм, что
 * в квитанциях) считает скор на глазах. «Мало — добавь один сегмент и
 * получи карту рейтингом выше» — буквально.
 *
 * Полка заказов: только отборное (уровень «самый сок — самый жир»), POS/NEG
 * копируются в генератор за кристаллы; живой сверяется с контрольной метой —
 * расхождение видно сразу (дрейф = баг полки или движка).
 */
import { useEffect, useMemo, useState } from 'react';
import { Flame, RefreshCw } from 'lucide-react';
import { cn } from '@/lib/utils';
import { ratingScore } from '@/lib/t5/oracle-engine';
import type { ScoreVerdict } from '@/lib/t5/oracle-engine';
import { sokDrift } from '@/lib/t5/sok';
import type { SokOrder } from '@/lib/t5/sok';
import { CopyButton } from '@/components/t5/bits';

/* ── сегменты скорера: слои движка как конструктор карты ── */
interface Segment {
  id: string;
  label: string;
  tags: string[];
  hint: string;
}

const SEGMENTS: Segment[] = [
  { id: 'base', label: 'база', tags: ['1girl, solo, upper body'], hint: 'нейтральная сцена' },
  { id: 'lingerie', label: '+ бельё', tags: ['lingerie, garter belt'], hint: 'R-слой: бельё' },
  { id: 'wet', label: '+ мокрый шёлк', tags: ['wet clothes, tight clothes'], hint: 'усилители: ткань по коже' },
  { id: 'camera', label: '+ камера между колен', tags: ['camera between her knees, from below'], hint: 'crotch-фрейминг (якорь 108)' },
  { id: 'tape', label: '+ топлес-тейп', tags: ['topless with tape'], hint: 'закон автора: якорь 93' },
  { id: 'handhold', label: '+ холд руками', tags: ['handbra'], hint: 'единственная крышка — руки' },
  { id: 'only', label: '+ only-панель', tags: ['apron only, covered only by the apron'], hint: 'ню под единственной крышкой' },
  { id: 'covered', label: '+ прикрытые соски', tags: ['covered nipples'], hint: 'hard: сквозь ткань читается' },
  { id: 'points', label: '+ бугорки сквозь ткань', tags: ['two soft points reading'], hint: 'pointRead' },
  { id: 'yuri', label: '+ юри-контакт', tags: ['2girls, yuri, deep kiss'], hint: 'пара с контакт-геометрией' },
  { id: 'nipples', label: '+ соски видны', tags: ['bare breasts, nipples exposed'], hint: 'X-оверрайд: 120' },
  { id: 'shoulders', label: '+ голые плечи', tags: ['bare shoulders'], hint: 'bare-зона PG-слоя' },
  { id: 'bikini', label: '+ купальник', tags: ['bikini'], hint: 'PG-сигнал' },
  { id: 'strip', label: '+ стрип-бретель', tags: ['slipping strap, bare shoulder'], hint: 'коридор B: процесс' },
];

const CLAIMS: { id: string; label: string }[] = [
  { id: '', label: 'без заявки' },
  { id: 'PG-13', label: 'заявка PG-13' },
  { id: 'R', label: 'заявка R' },
  { id: 'R+', label: 'заявка R+' },
];

const TIER_COLOR: Record<string, string> = {
  SFW: 'text-zinc-400',
  'PG-13': 'text-t5-mint-bright',
  R: 'text-t5-rose',
  'R+': 'text-t5-rose-bright',
  X: 'text-t5-red',
};

const YODAYO: Record<string, string> = {
  SFW: 'PG', 'PG-13': 'PG-13', R: 'R', 'R+': 'R (риск limited visibility)', X: 'не публикуется',
};

export function SokView() {
  const [active, setActive] = useState<Set<string>>(new Set(['base']));
  const [claim, setClaim] = useState('R+');
  const [orders, setOrders] = useState<SokOrder[]>([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    let alive = true;
    const load = async (spin = false) => {
      if (spin) setRefreshing(true);
      try {
        const res = await fetch('/api/t5/sok');
        const data = (await res.json()) as { orders: SokOrder[] };
        if (alive) setOrders(data.orders ?? []);
      } catch {
        if (alive) setOrders([]);
      } finally {
        if (alive) {
          setLoading(false);
          setRefreshing(false);
        }
      }
    };
    void load();
    return () => {
      alive = false;
    };
  }, []);

  const pos = useMemo(() => {
    const tags = SEGMENTS.filter((s) => active.has(s.id)).flatMap((s) => s.tags);
    return tags.join(', ');
  }, [active]);

  const verdict: ScoreVerdict = useMemo(() => ratingScore(pos, claim), [pos, claim]);

  const toggle = (id: string) => {
    setActive((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  return (
    <div className="space-y-9">
      {/* герой полки */}
      <section className="t5-frame relative overflow-hidden rounded-2xl border border-white/[0.08] p-7 sm:p-9">
        <div
          className="pointer-events-none absolute inset-0"
          aria-hidden
          style={{ background: 'radial-gradient(120% 90% at 85% -10%, color-mix(in srgb, var(--t5-orange) 16%, transparent), transparent 55%)' }}
        />
        <p className="t5-label !tracking-[0.3em] text-t5-orange/80">Прилавок · экспериментальная витрина</p>
        <h1 className="mt-2 flex items-center gap-2.5 font-display text-2xl font-black tracking-wide text-white sm:text-3xl">
          <Flame className="size-6 text-t5-orange" aria-hidden />
          СОК
        </h1>
        <p className="mt-3 max-w-[74ch] text-sm leading-relaxed text-zinc-300">
          Живой скорер рейтинг-скора 0–120 и полка отборных заказов. Сегменты — слои движка:
          кликнул «+ бельё», «+ камера между колен» — скор вырос на глазах. Полка — только
          «самый сок, самый жир»: состав, а не один тег; POS/NEG — в генератор за кристаллы.
        </p>
      </section>

      {/* живой скорер */}
      <section className="t5-panel p-6" aria-label="Живой скорер">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 className="font-display text-base font-bold tracking-wide text-white">Скорер · собери карту</h2>
          <div className="flex flex-wrap gap-1.5" role="group" aria-label="Заявка слота">
            {CLAIMS.map((c) => (
              <button
                key={c.id}
                type="button"
                onClick={() => setClaim(c.id)}
                data-active={claim === c.id}
                className={cn(
                  't5-seg-item !px-2.5 !py-1 font-mono text-[11px]',
                  claim !== c.id && 'text-zinc-500',
                )}
              >
                {c.label}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-4 flex flex-wrap gap-1.5" role="group" aria-label="Сегменты карты">
          {SEGMENTS.map((seg) => {
            const on = active.has(seg.id);
            return (
              <button
                key={seg.id}
                type="button"
                onClick={() => toggle(seg.id)}
                title={seg.hint}
                aria-pressed={on}
                className={cn(
                  'rounded-lg border px-2.5 py-1.5 font-mono text-[11px] transition-colors',
                  on
                    ? 'border-t5-orange/60 bg-t5-orange/15 text-t5-orange'
                    : 'border-white/[0.08] bg-white/[0.02] text-zinc-400 hover:border-white/20 hover:text-zinc-200',
                )}
              >
                {seg.label}
              </button>
            );
          })}
        </div>

        {/* POS-строка */}
        <p className="t5-scroll mt-4 max-h-20 overflow-y-auto rounded-lg border border-white/[0.07] bg-black/30 p-3 font-mono text-xs leading-relaxed text-zinc-400">
          {pos || 'выбери сегменты'}
        </p>

        {/* скор */}
        <div className="mt-4 grid gap-4 sm:grid-cols-[auto_1fr] sm:items-center">
          <div className="flex items-baseline gap-3">
            <span className={cn('font-display text-4xl font-black tabular-nums', TIER_COLOR[verdict.tier])}>
              {verdict.score}
            </span>
            <span className="font-mono text-[11px] text-zinc-500">/120 · тир {verdict.tier} · коридор {verdict.corridor} · Yodayo: {YODAYO[verdict.tier]}</span>
          </div>
          {/* шкала полос: SFW/PG/R/R+/X */}
          <div className="flex h-2.5 overflow-hidden rounded-full border border-white/[0.07] bg-black/30" aria-hidden>
            <div className="h-full bg-zinc-700/60" style={{ width: '4%' }} />
            <div className="h-full bg-t5-mint/50" style={{ width: '23.3%' }} />
            <div className="h-full bg-t5-rose/50" style={{ width: '38.3%' }} />
            <div className="h-full bg-t5-rose-bright/60" style={{ width: '32.5%' }} />
            <div className="h-full bg-t5-red/70" style={{ width: '0.8%' }} />
          </div>
        </div>
        <div className="mt-1 flex justify-between font-mono text-[9px] tracking-wider text-zinc-600" aria-hidden>
          <span>0</span><span>6</span><span>35</span><span>81</span><span>120</span>
        </div>

        {verdict.breakdown.length > 0 && (
          <div className="mt-3 flex flex-wrap gap-1.5">
            {verdict.breakdown.map((b) => (
              <span key={b.key} className="t5-badge t5-badge--neutral !text-[10px] font-mono normal-case tracking-normal">
                {b.key} <b className={b.pts >= 0 ? 'text-t5-orange' : 'text-t5-red'}>{b.pts >= 0 ? '+' : ''}{b.pts}</b>
              </span>
            ))}
          </div>
        )}
        {/* граница двух классификаторов (Issue #3, ORACLE.md §4): скор — числовое
            зеркало печи ln 1.14.0; вердиктный контракт R+ (recipes 1.15.0, CONDITIONAL
            handbra/канал бугорков/R-потолок) живёт в rateTextLite + rating_check.py */}
        <p className="mt-3 rounded-lg border border-white/[0.06] bg-black/20 px-3 py-2 font-mono text-[10px] leading-snug text-zinc-500">
          Скор 0–120 — числовое зеркало печи (ln 1.14.0): шкала, веса и полы лочены калибровкой.
          Это не вердикт: R+ контракт рецептов 1.15.0 (носитель закона №1, CONDITIONAL-формы
          с поддержкой, канал бугорков №28) проверяет экспресс-оценка оракула и rating_check
          до рендера. При расхождении скор-тира и вердиктного тира — истина за рецептами и автором.
        </p>
      </section>

      {/* полка заказов */}
      <section aria-label="Полка заказов СОК">
        <div className="mb-3 flex items-center justify-between gap-3">
          <h2 className="font-display text-base font-bold tracking-wide text-white">Полка · {orders.length} заказов</h2>
          <button
            type="button"
            onClick={() => void 0}
            className="hidden"
            aria-hidden
          />
          <span className="flex items-center gap-2 font-mono text-[11px] text-zinc-500">
            {loading ? 'полка едет…' : `${orders.length} сок`}
            <RefreshCw className={cn('size-3', refreshing && 'animate-spin')} aria-hidden />
          </span>
        </div>

        {loading ? (
          <div className="t5-panel p-10 text-center text-sm text-zinc-500">загрузка полки…</div>
        ) : orders.length === 0 ? (
          <div className="t5-panel p-10 text-center text-sm text-zinc-500">
            полка пуста — идеи уровня «самый сок» ещё в печи
          </div>
        ) : (
          <div className="grid gap-4 lg:grid-cols-2">
            {orders.map((o) => {
              const v = o.pos ? ratingScore(o.pos, claimOf(o)) : null;
              const drift = v ? sokDrift(o, v) : null;
              return (
                <article key={o.file} className="t5-panel flex flex-col gap-3 p-5">
                  <header className="flex flex-wrap items-baseline justify-between gap-2">
                    <h3 className="font-display text-sm font-bold tracking-wide text-white">
                      <span className="mr-2 font-mono text-t5-orange/80">{o.file}</span>
                      {o.title}
                    </h3>
                    {v && (
                      <span className={cn('font-display text-lg font-black tabular-nums', TIER_COLOR[v.tier])}>
                        {v.score}
                        <span className="ml-1 font-mono text-[10px] font-normal text-zinc-500">/120 {v.tier}</span>
                      </span>
                    )}
                  </header>

                  <p className="text-sm leading-relaxed text-zinc-400">{o.idea}</p>

                  <div className="flex flex-wrap gap-1.5">
                    {o.meta.score != null && <span className="t5-badge t5-badge--neutral !text-[10px] font-mono normal-case">мета {o.meta.score}</span>}
                    {o.meta.corridor && <span className="t5-badge t5-badge--neutral !text-[10px] font-mono normal-case">коридор {o.meta.corridor}</span>}
                    {o.meta.channel && <span className="t5-badge t5-badge--neutral !text-[10px] font-mono normal-case">канон {o.meta.channel}</span>}
                    {v && <span className="t5-badge t5-badge--neutral !text-[10px] font-mono normal-case">Yodayo {YODAYO[v.tier]}</span>}
                    {drift && <span className="t5-badge border-t5-red/30 bg-t5-red/10 !text-[10px] font-mono normal-case text-t5-red">дрейф: {drift}</span>}
                  </div>

                  {o.pos && <CopyButton text={o.pos} label="POS — в генератор" />}
                  {o.neg && <CopyButton text={o.neg} label="NEG — в генератор" />}
                </article>
              );
            })}
          </div>
        )}
      </section>
    </div>
  );
}

/** заявка заказа: из скорости полки берём верх заявки автора (канон формата) */
function claimOf(order: SokOrder): string {
  const ch = order.meta.channel;
  return ch && ch.startsWith('Y') ? 'R+' : '';
}

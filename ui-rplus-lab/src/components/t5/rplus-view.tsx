'use client';

/**
 * R+ CALIBRATION LAB — исследовательская лаборатория калибровки R+
 * (ADDENDUM автора 2026-12-13: 200-entry research audit + interactive UI).
 *
 * Разделы: Обзор · Библиотека (динамический каталог техник, поиск/фильтры/сортировка) ·
 * Квиз-калибровка · Вердикт автора · Исследователь сочетаний · Источники.
 *
 * Тот же визуальный язык, что у квиза и батчей: t5-card/t5-panel, чипы,
 * монотипные метки, спокойный тёмный фон. Данные — /api/t5/rplus
 * (файлы = память: справочник каталога + записываемая сессия автора).
 * Advisory системы и вердикты автора живут раздельно и не подменяют
 * друг друга: квиз калибрует глаз, вердикт фиксирует факт изображения.
 *
 * CLOSEOUT 2026-12-17 (UI consistency): устаревшие знаменатели «200» сняты —
 * размеры и проценты всегда считаются от фактического techniques.length
 * (исходная база V2 — 200 карточек, каталог вырос до 229 после V1-арсенала;
 * историческое «200» остаётся только как факт исходной базы, не размер).
 */

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  AlertTriangle, ArrowLeft, ArrowRight, BookOpen, Check, ChevronLeft, ChevronRight,
  Download, Eye, FlaskConical, Layers, Link2, Loader2, RefreshCw, Search,
  Shuffle, Table, X,
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { useToast } from '@/hooks/use-toast';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { CopyButton } from '@/components/t5/bits';

/* ---------------------------------------------------------------- типы */
type Section = 'overview' | 'library' | 'quiz' | 'verdict' | 'explorer' | 'sources' | 'canon' | 'evidence';
type Confidence = 'Low' | 'Medium' | 'High';
type Potential = 'PG-13' | 'R' | 'R+';
type ReviewStatus = 'not_reviewed' | 'reviewed' | 'accepted' | 'rejected';
type QuizAnswer = 'PG-13' | 'R' | 'R+' | 'context-dependent';

interface Technique {
  id: string; name: string; category: string; category_name: string;
  category_name_ru: string; description: string; visual_mechanism: string;
  prompt_language: string; rating_potential: Potential; r_plus_confidence: Confidence;
  context_dependencies: string[]; visual_requirements: string[];
  failure_modes: string[]; readability_risks: string[]; layering_risks: string[];
  compatible_categories: string[]; redundant_combinations: string[];
  recommended_prompt_fragment: string; research_evidence: string[];
  author_status: ReviewStatus; author_rating: string | null; author_notes: string;
  role?: string; origin?: string;
}
interface SourceRec {
  id: string; name: string; url: string; type: string; strength: string;
  note: string; entries_supported: number;
}
interface Relationship {
  a: string; b: string; type: string; reason: string; evidence: string[]; directions: string[];
}
interface AnswerEntry { answer: QuizAnswer; confidence: 'low' | 'medium' | 'high'; at: string }
interface VerdictEntry {
  actual_rating: string | null; confidence: 'low' | 'medium' | 'high'; notes: string;
  batch_ref: string; slot_ref: string; worked_as_intended: boolean;
  readable_composition: boolean; redundant_or_poorly_combined: boolean; at: string;
  /* Oracle 2026-12-17 (коррекция Issue №1 §3, crosswalk 05): отдельное
   * измерение от рейтинга — заполняет автор, НЕ триггер тира. */
  erotic_expressiveness?: 'present' | 'partial' | 'absent' | null;
}
interface ReviewEntry { status: ReviewStatus; notes: string; at: string }
interface Session {
  labId: string; answers: Record<string, AnswerEntry>; verdicts: Record<string, VerdictEntry>;
  review: Record<string, ReviewEntry>; notes: Record<string, string>; updatedAt: string | null;
}
/* КАНОН R+ Коула (A1–A34, 2026-12-18): механика + bare-state + anti
 * dual-layer; реестр data/rplus-calibration/canon.json — единая правда
 * с core/rplus_hardening.py (canon-чек §9, LAW6 тем же гейтом). */
interface CanonTech {
  code: string; name: string; note: string;
  formula_class: 'carrier' | 'object' | 'bare-state' | 'exposure'; bare_state: boolean;
  detect: string[]; wardrobe: string[]; camera?: string[]; anti_fill?: string[];
}
interface CanonEntry { name: string; cap?: string; condition?: string; detect: string[] }
interface CanonData {
  version: string; title: string; source: string; rule: string;
  techniques: CanonTech[]; conditional: CanonEntry[]; no_list: CanonEntry[];
  planner_rule?: string;
}
interface Payload {
  techniques: Technique[]; sources: { sources?: SourceRec[] };
  relationships: { pairs?: Relationship[]; pair_count?: number };
  session: Session; canon?: CanonData | null; evidence?: EvidenceData | null;
}
/* WP-7 (THREAD5.2a Phase 2, 2026-12-19): Evidence-индекс — read-only
 * производный вид поверх 165 render_observations + фундамент-дайджест;
 * собирает tools/outcome_index.py lab-export. */
interface EvMechanicRow {
  claimed: number; verified: number; rejected_unconfirmed: number;
  actual_rplus: number; slots: string[];
  mapping: { canon: string | null; vm: string[]; resolved: boolean };
}
interface EvHypothesis { slot: string; hypothesis_id: string | null; status: string | null; actual_rating: string | null; observation: string; }
interface FoundationMechanic {
  id: string; name: string; dimensions: string[]; principle: string;
  visual_effect: string; mech_group: string | null;
  prompt_language: string[]; status: string; confidence: string;
}
interface FoundationRoute {
  id: string; name: string; intended_outcome: string;
  required_mechanics: string[]; known_failures: string[];
  evidence_status: string;
}
interface EvidenceData {
  schema: string; born: string; source: string; principles: string[];
  summary: {
    observations: number; resolved: number; unresolved_ratings: number;
    verified_obs: number; rejected_obs: number; exp_with_status: number;
    composition_status: Record<string, number>;
    author_favorites: string[];
  };
  mechanics: Record<string, EvMechanicRow>;
  unresolved: string[];
  exp: { exp: EvHypothesis[]; counts: Record<string, number> };
  canon_accuracy: {
    per_batch: Record<string, { resolved: number; adv_rplus: number; tp: number; precision: number | null; recall: number | null }>;
    overall_recall_stored_advisory: number | null; note: string;
  };
  foundation: {
    dimensions: string[];
    mechanics: FoundationMechanic[];
    routes: FoundationRoute[];
    hypotheses: { id: string; title: string; status: string }[];
  } | { note: string };
}

const CATS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'] as const;
/* Oracle 2026-12-17 (crosswalk 06): фильтры роли/доказанности/историчности.
 * role — роль техники в кадре (11 ролей каталога), origin — происхождение
 * записи (v2-core база / v1-restored арсенал V1). */
const ROLES = ['carrier', 'wardrobe', 'material', 'fit', 'pose', 'camera', 'intent', 'prop', 'interaction', 'scene', 'compound'] as const;
const ROLE_RU: Record<string, string> = {
  carrier: 'носитель', wardrobe: 'гардероб', material: 'материал', fit: 'посадка',
  pose: 'поза', camera: 'камера', intent: 'намерение', prop: 'реквизит',
  interaction: 'взаимодействие', scene: 'сцена', compound: 'компаунд',
};
const ORIGIN_RU: Record<string, string> = {
  'v2-core': 'база V2', 'v1-restored': 'V1-арсенал',
};
const EVIDENCE_RU: Record<string, string> = {
  all: 'доказанность: все', decided: 'решение автора есть', 'R+': 'автор: R+',
  R: 'автор: R', 'PG-13': 'автор: PG-13', 'context-dependent': 'автор: контекст', none: 'без авторского решения',
};
const CAT_RU: Record<string, string> = {
  A: 'Одежда и прикрытие', B: 'Материалы и ткань', C: 'Силуэт и посадка',
  D: 'Позы и язык тела', E: 'Камера и композиция', F: 'Взгляд и подача',
  G: 'Аксессуары и роли', H: 'Взаимодействие', I: 'Фэнтези/Sci-Fi', J: 'Компаунды',
};
const REL_TYPE_RU: Record<string, string> = {
  complementary: 'взаимоусиливающие', compatible: 'совместимые',
  'context-dependent': 'зависит от контекста', redundant: 'избыточные',
  conflicting: 'конфликтующие', 'high-risk': 'риск неоднозначности',
};
const SECTION_LABELS: Record<Section, string> = {
  overview: 'Обзор', library: 'Библиотека', quiz: 'Квиз', verdict: 'Вердикт',
  explorer: 'Сочетания', sources: 'Источники', canon: 'Канон Коула',
  evidence: 'Доказательства',
};

/* мягкий JSON: шлюз на ошибке отдаёт HTML — не роняет лабораторию */
async function readJson<T>(res: Response): Promise<T | null> {
  try { return (await res.json()) as T; } catch { return null; }
}

const LS_KEY = 'rplus-lab-ui-v1';
interface UiState { section: Section; search: string; cat: string; conf: string; pot: string; review: string; sort: string; role: string; origin: string; evidence: string }
const DEFAULT_UI: UiState = { section: 'overview', search: '', cat: 'all', conf: 'all', pot: 'all', review: 'all', sort: 'id', role: 'all', origin: 'all', evidence: 'all' };
const loadUi = (): UiState => {
  try {
    const raw = localStorage.getItem(LS_KEY);
    if (raw) return { ...DEFAULT_UI, ...JSON.parse(raw) };
  } catch { /* ignore */ }
  return DEFAULT_UI;
};

/* ------------------------------------------------------------- компонент */
export function RplusView() {
  const { toast } = useToast();
  const [data, setData] = useState<Payload | null>(null);
  const [session, setSession] = useState<Session | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [ui, setUi] = useState<UiState>(loadUi);

  const patchUi = useCallback((p: Partial<UiState>) => {
    setUi((prev) => { const next = { ...prev, ...p }; try { localStorage.setItem(LS_KEY, JSON.stringify(next)); } catch { /* ignore */ } return next; });
  }, []);

  const load = useCallback(async () => {
    setLoading(true); setError(null);
    try {
      const res = await fetch('/api/t5/rplus');
      const payload = await readJson<Payload>(res);
      if (!res.ok || !payload || !Array.isArray(payload.techniques)) throw new Error(String(res.status));
      setData(payload); setSession(payload.session);
    } catch { setError('лаборатория не отвечает — данные не подгрузились'); }
    setLoading(false);
  }, []);

  useEffect(() => { void load(); }, [load]);
  useEffect(() => {
    const h = () => { if (location.hash === '#rplus') void load(); };
    window.addEventListener('hashchange', h);
    return () => window.removeEventListener('hashchange', h);
  }, [load]);

  const techniques = data?.techniques ?? [];
  const sources = data?.sources?.sources ?? [];
  const pairs = data?.relationships?.pairs ?? [];
  const byId = useMemo(() => new Map(techniques.map((t) => [t.id, t])), [techniques]);

  /* -------------------------------------------------- сессия: сохранения */
  const post = useCallback(async (body: Record<string, unknown>, okTitle: string) => {
    const res = await fetch('/api/t5/rplus', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
    const out = await readJson<{ ok: boolean }>(res);
    if (!res.ok || !out?.ok) { toast({ title: 'не сохранилось', description: 'сессия не записана' }); return false; }
    toast({ title: okTitle });
    const fresh = await fetch('/api/t5/rplus').then((r) => readJson<Payload>(r)).catch(() => null);
    if (fresh) { setData(fresh); setSession(fresh.session); }
    return true;
  }, [toast]);

  const saveAnswer = useCallback((id: string, answer: QuizAnswer, confidence: 'low' | 'medium' | 'high') =>
    post({ answers: { [id]: { answer, confidence } } }, 'ответ записан'), [post]);
  const saveVerdict = useCallback((id: string, v: Partial<VerdictEntry>) =>
    post({ verdicts: { [id]: v } }, 'вердикт записан'), [post]);
  const saveReview = useCallback((id: string, status: ReviewStatus, notes: string) =>
    post({ review: { [id]: { status, notes } } }, 'статус обновлён'), [post]);
  const saveNote = useCallback((id: string, notes: string) =>
    post({ notes: { [id]: notes } }, 'заметка записана'), [post]);

  /* --------------------------------------------------------- производные */
  const reviewState = useCallback((id: string): ReviewStatus => {
    const r = session?.review?.[id];
    if (r?.status && r.status !== 'not_reviewed') return r.status;
    return 'not_reviewed';
  }, [session]);

  const stats = useMemo(() => {
    const answered = Object.keys(session?.answers ?? {}).length;
    const verdicts = Object.keys(session?.verdicts ?? {}).length;
    const accepted = techniques.filter((t) => reviewState(t.id) === 'accepted').length;
    const rejected = techniques.filter((t) => reviewState(t.id) === 'rejected').length;
    const reviewed = techniques.filter((t) => reviewState(t.id) !== 'not_reviewed').length;
    const disputed = techniques.filter((t) => {
      const a = session?.answers?.[t.id];
      return a && a.answer !== 'context-dependent' && a.answer !== t.rating_potential;
    }).length;
    const byCat = CATS.map((c) => techniques.filter((t) => t.category === c).length);
    const byPot = { 'PG-13': techniques.filter((t) => t.rating_potential === 'PG-13').length, R: techniques.filter((t) => t.rating_potential === 'R').length, 'R+': techniques.filter((t) => t.rating_potential === 'R+').length };
    const byConf = { Low: techniques.filter((t) => t.r_plus_confidence === 'Low').length, Medium: techniques.filter((t) => t.r_plus_confidence === 'Medium').length, High: techniques.filter((t) => t.r_plus_confidence === 'High').length };
    return { answered, verdicts, accepted, rejected, reviewed, disputed, byCat, byPot, byConf };
  }, [techniques, session, reviewState]);

  if (loading) {
    return (
      <div className="t5-panel flex items-center justify-center gap-3 p-12 text-sm text-zinc-500">
        <Loader2 className="size-4 animate-spin text-t5-accent" /> читаю каталог техник…
      </div>
    );
  }
  if (error || !data) {
    return (
      <div className="t5-panel p-10 text-center text-sm text-red-400">
        {error ?? 'лаборатория не подгрузилась'}
        <div className="mt-4"><button type="button" onClick={() => void load()} className="t5-btn inline-flex items-center gap-2 font-mono text-xs"><RefreshCw className="size-3.5" /> ещё раз</button></div>
      </div>
    );
  }

  const sections: { id: Section; label: string; icon: React.ReactNode }[] = [
    { id: 'overview', label: SECTION_LABELS.overview, icon: <FlaskConical className="size-3.5" /> },
    { id: 'library', label: SECTION_LABELS.library, icon: <Layers className="size-3.5" /> },
    { id: 'quiz', label: SECTION_LABELS.quiz, icon: <Eye className="size-3.5" /> },
    { id: 'verdict', label: SECTION_LABELS.verdict, icon: <Check className="size-3.5" /> },
    { id: 'explorer', label: SECTION_LABELS.explorer, icon: <Link2 className="size-3.5" /> },
    { id: 'sources', label: SECTION_LABELS.sources, icon: <BookOpen className="size-3.5" /> },
    { id: 'canon', label: SECTION_LABELS.canon, icon: <Table className="size-3.5" /> },
    { id: 'evidence', label: SECTION_LABELS.evidence, icon: <FlaskConical className="size-3.5" /> },
  ];

  return (
    <div className="space-y-6">
      {/* шапка лаборатории */}
      <section className="t5-card p-5 sm:p-6">
        <div className="flex flex-wrap items-start justify-between gap-x-6 gap-y-3">
          <div className="min-w-0">
            <p className="t5-label flex items-center gap-2 text-t5-accent">
              <FlaskConical className="size-3.5" /> Прилавок · исследовательская лаборатория
            </p>
            <h1 className="mt-2 font-display text-2xl font-bold tracking-wide text-white sm:text-3xl">R+ Calibration Lab</h1>
            <p className="mt-2 max-w-2xl text-sm leading-relaxed text-zinc-400">
              {techniques.length} исследованных визуальных техник в {CATS.length} категориях (исходная
              база V2 — 200 карточек — плюс восстановленный V1-арсенал): словарь для будущих партий.
              Заявленный потенциал ≠ доказанный тир — калибрует глаз автора, вердикт фиксирует факт
              изображения. Партии не меняются; продакшн-интеграция — только по решению автора.
            </p>
          </div>
          <div className="flex flex-col items-end gap-2">
            <div className="font-mono text-2xl font-bold tabular-nums text-white">{techniques.length}<span className="text-sm text-zinc-500"> записей</span></div>
            <div className="flex gap-2">
              <a href="/api/t5/rplus/export?format=json&kind=session" download className="t5-btn inline-flex items-center gap-2 font-mono text-xs" title="сессия: ответы, вердикты, заметки"><Download className="size-3.5" /> JSON</a>
              <a href="/api/t5/rplus/export?format=csv" download className="t5-btn inline-flex items-center gap-2 font-mono text-xs"><Download className="size-3.5" /> CSV</a>
              <button type="button" onClick={() => void load()} className="t5-btn inline-flex items-center gap-2 font-mono text-xs"><RefreshCw className="size-3.5" /></button>
            </div>
          </div>
        </div>
        {/* переключатель разделов лаборатории */}
        <nav aria-label="Разделы лаборатории" className="t5-seg mt-5 flex flex-wrap gap-1.5">
          {sections.map((s) => (
            <button key={s.id} type="button" onClick={() => patchUi({ section: s.id })}
              className={cn('inline-flex items-center gap-2 rounded-lg px-3 py-1.5 text-xs font-medium transition', ui.section === s.id ? 'bg-t5-accent/15 text-t5-accent' : 'text-zinc-500 hover:text-zinc-300')}>
              {s.icon}{s.label}
            </button>
          ))}
        </nav>
      </section>

      {ui.section === 'overview' && <OverviewSection techniques={techniques} sources={sources} pairs={pairs} stats={stats} session={session} onGo={(s) => patchUi({ section: s })} />}
      {ui.section === 'library' && <LibrarySection techniques={techniques} ui={ui} patchUi={patchUi} session={session} reviewState={reviewState} saveReview={saveReview} saveNote={saveNote} byId={byId} />}
      {ui.section === 'quiz' && <QuizSection techniques={techniques} session={session} saveAnswer={saveAnswer} />}
      {ui.section === 'verdict' && <VerdictSection techniques={techniques} session={session} saveVerdict={saveVerdict} />}
      {ui.section === 'explorer' && <ExplorerSection techniques={techniques} pairs={pairs} />}
      {ui.section === 'sources' && <SourcesSection sources={sources} />}
      {ui.section === 'canon' && <CanonSection canon={data?.canon ?? null} />}
      {ui.section === 'evidence' && <EvidenceSection evidence={data?.evidence ?? null} />}

      {/* принцип сохранения словаря — виден из любого раздела */}
      <section className="t5-panel p-4 text-xs leading-relaxed text-zinc-400">
        <p className="flex items-center gap-2 font-mono text-t5-accent"><AlertTriangle className="size-3.5" /> принцип лаборатории</p>
        <p className="mt-1.5">
          Распространённый/узнаваемый элемент ≠ плохой элемент (вердикт T5-49, 2026-12-13). Тематические
          идентификаторы не баним глобально; повтор управляется распределением, ротацией и вариацией.
          Негативное ограничение обосновывается конкретной продемонстрированной проблемой и по
          возможности локально. Библиотека расширяет словарь, а не сокращает его.
        </p>
      </section>
    </div>
  );
}

/* ============================================================ ОБЗОР */
function OverviewSection({ techniques, sources, pairs, stats, session, onGo }: {
  techniques: Technique[]; sources: SourceRec[]; pairs: Relationship[];
  stats: { answered: number; verdicts: number; accepted: number; rejected: number; reviewed: number; disputed: number; byCat: number[]; byPot: Record<string, number>; byConf: Record<string, number> };
  session: Session | null; onGo: (s: Section) => void;
}) {
  const maxCat = Math.max(...stats.byCat, 1);
  const relTypes = useMemo(() => {
    const m = new Map<string, number>();
    for (const p of pairs) m.set(p.type, (m.get(p.type) ?? 0) + 1);
    return [...m.entries()].sort((x, y) => y[1] - x[1]);
  }, [pairs]);
  return (
    <div className="space-y-5">
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
        {[
          { v: techniques.length, l: 'записей' },
          { v: stats.reviewed, l: 'на ревью' },
          { v: stats.accepted, l: 'принято' },
          { v: stats.rejected, l: 'отклонено' },
          { v: stats.answered, l: 'ответов квиза' },
          { v: stats.verdicts, l: 'вердиктов' },
        ].map((c) => (
          <div key={c.l} className="t5-card p-4 text-center"><div className="font-mono text-2xl font-bold tabular-nums text-white">{c.v}</div><div className="t5-label mt-1">{c.l}</div></div>
        ))}
      </div>
      <div className="grid gap-5 lg:grid-cols-2">
        <section className="t5-card p-5">
          <p className="t5-label">категории · {CATS.length} групп · {techniques.length} записей</p>
          <div className="mt-3 space-y-2">
            {CATS.map((c, i) => (
              <button key={c} type="button" onClick={() => onGo('library')} className="flex w-full items-center gap-3 text-left">
                <span className="w-4 font-mono text-xs text-t5-accent">{c}</span>
                <span className="w-40 truncate text-xs text-zinc-400">{CAT_RU[c]}</span>
                <span className="h-2 flex-1 overflow-hidden rounded bg-white/5"><span className="block h-full rounded bg-t5-accent/70" style={{ width: `${(stats.byCat[i] / maxCat) * 100}%` }} /></span>
                <span className="w-6 text-right font-mono text-xs tabular-nums text-zinc-500">{stats.byCat[i]}</span>
              </button>
            ))}
          </div>
        </section>
        <section className="t5-card space-y-4 p-5">
          <div>
            <p className="t5-label">заявленный потенциал (advisory, не факт · доли от {techniques.length})</p>
            <div className="mt-2 flex h-6 overflow-hidden rounded font-mono text-[10px] leading-6">
              <span className="flex items-center justify-center bg-t5-mint/25 text-t5-mint" style={{ width: `${(stats.byPot['PG-13'] / Math.max(techniques.length, 1)) * 100}%` }}>PG-13 {stats.byPot['PG-13']}</span>
              <span className="flex items-center justify-center bg-t5-accent/20 text-t5-accent" style={{ width: `${(stats.byPot.R / Math.max(techniques.length, 1)) * 100}%` }}>R {stats.byPot.R}</span>
              <span className="flex items-center justify-center bg-t5-rose/25 text-t5-rose" style={{ width: `${(stats.byPot['R+'] / Math.max(techniques.length, 1)) * 100}%` }}>R+ {stats.byPot['R+']}</span>
            </div>
            <p className="mt-2 text-xs text-zinc-500">уверенность в R+-вкладе: High {stats.byConf.High} · Medium {stats.byConf.Medium} · Low {stats.byConf.Low}</p>
          </div>
          <div>
            <p className="t5-label">матрица сочетаний · {pairs.length} пар</p>
            <div className="mt-2 flex flex-wrap gap-1.5">
              {relTypes.map(([t, n]) => <span key={t} className="rounded bg-white/5 px-2 py-1 font-mono text-[10px] text-zinc-400">{REL_TYPE_RU[t] ?? t}: {n}</span>)}
            </div>
          </div>
          <div>
            <p className="t5-label">источники · {sources.length}</p>
            <div className="mt-2 flex flex-wrap gap-1.5">
              {['highest', 'high', 'medium'].map((s) => (
                <span key={s} className="rounded bg-white/5 px-2 py-1 font-mono text-[10px] text-zinc-400">{s}: {sources.filter((x) => x.strength === s).length}</span>
              ))}
            </div>
            <p className="mt-1.5 text-xs text-zinc-500">спорные ответы (≠ advisory): {stats.disputed}</p>
          </div>
        </section>
      </div>
      <section className="t5-card p-5">
        <p className="t5-label">прогресс калибровки</p>
        <div className="mt-3 grid gap-3 sm:grid-cols-3">
          <button type="button" onClick={() => onGo('quiz')} className="t5-card p-4 text-left transition hover:border-t5-accent/40">
            <p className="font-display text-sm font-bold text-white">Квиз-калибровка</p>
            <p className="mt-1 text-xs text-zinc-500">{stats.answered}/{techniques.length} отвечено · {stats.disputed} спорных</p>
          </button>
          <button type="button" onClick={() => onGo('verdict')} className="t5-card p-4 text-left transition hover:border-t5-accent/40">
            <p className="font-display text-sm font-bold text-white">Вердикты по рендерам</p>
            <p className="mt-1 text-xs text-zinc-500">{stats.verdicts}/{techniques.length} с фактом изображения</p>
          </button>
          <button type="button" onClick={() => onGo('explorer')} className="t5-card p-4 text-left transition hover:border-t5-accent/40">
            <p className="font-display text-sm font-bold text-white">Исследователь сочетаний</p>
            <p className="mt-1 text-xs text-zinc-500">{pairs.length} документированных связей</p>
          </button>
        </div>
        {session?.updatedAt && <p className="mt-3 font-mono text-[10px] text-zinc-600">сессия обновлена: {new Date(session.updatedAt).toLocaleString('ru-RU')}</p>}
      </section>
    </div>
  );
}

/* ========================================================= БИБЛИОТЕКА */
function LibrarySection({ techniques, ui, patchUi, session, reviewState, saveReview, saveNote, byId }: {
  techniques: Technique[]; ui: UiState; patchUi: (p: Partial<UiState>) => void;
  session: Session | null; reviewState: (id: string) => ReviewStatus;
  saveReview: (id: string, s: ReviewStatus, notes: string) => Promise<boolean>;
  saveNote: (id: string, notes: string) => Promise<boolean>;
  byId: Map<string, Technique>;
}) {
  const [selected, setSelected] = useState<string | null>(null);
  const [noteDraft, setNoteDraft] = useState<Record<string, string>>({});

  /* closeout 2026-12-17: счётчики происхождения считаются от каталога, а не
   * хардкодом «база V2 (200)» — растут вместе с данными, единственный
   * источник количества — сам techniques */
  const originCounts = useMemo(() => {
    const c: Record<string, number> = {};
    for (const t of techniques) { const o = t.origin ?? 'v2-core'; c[o] = (c[o] ?? 0) + 1; }
    return c;
  }, [techniques]);

  const filtered = useMemo(() => {
    let list = techniques;
    const q = ui.search.trim().toLowerCase();
    if (q) list = list.filter((t) => t.name.toLowerCase().includes(q) || t.description.toLowerCase().includes(q) || t.id.toLowerCase().includes(q));
    if (ui.cat !== 'all') list = list.filter((t) => t.category === ui.cat);
    if (ui.conf !== 'all') list = list.filter((t) => t.r_plus_confidence === ui.conf);
    if (ui.pot !== 'all') list = list.filter((t) => t.rating_potential === ui.pot);
    if (ui.review !== 'all') list = list.filter((t) => reviewState(t.id) === ui.review);
    /* Oracle 2026-12-17 (crosswalk 06): роль в кадре · происхождение ·
     * авторская доказанность решения (author_rating из дельт автора) */
    if (ui.role !== 'all') list = list.filter((t) => (t.role ?? '') === ui.role);
    if (ui.origin !== 'all') list = list.filter((t) => (t.origin ?? 'v2-core') === ui.origin);
    if (ui.evidence === 'decided') list = list.filter((t) => t.author_rating != null);
    else if (ui.evidence === 'none') list = list.filter((t) => t.author_rating == null);
    else if (ui.evidence !== 'all') list = list.filter((t) => t.author_rating === ui.evidence);
    const sorted = [...list];
    sorted.sort((a, b) => {
      switch (ui.sort) {
        case 'name': return a.name.localeCompare(b.name);
        case 'category': return a.category.localeCompare(b.category) || a.id.localeCompare(b.id);
        case 'confidence': return CONF_ORDER.indexOf(a.r_plus_confidence) - CONF_ORDER.indexOf(b.r_plus_confidence) || a.id.localeCompare(b.id);
        case 'review': return REVIEW_ORDER.indexOf(reviewState(a.id)) - REVIEW_ORDER.indexOf(reviewState(b.id)) || a.id.localeCompare(b.id);
        default: return a.id.localeCompare(b.id);
      }
    });
    return sorted;
  }, [techniques, ui, reviewState]);

  const sel = selected ? byId.get(selected) : null;
  const selIdx = sel ? filtered.findIndex((t) => t.id === sel.id) : -1;
  const goto = (d: number) => {
    if (selIdx < 0) return;
    const t = filtered[selIdx + d];
    if (t) setSelected(t.id);
  };

  if (sel) return <EntryDetail t={sel} session={session} reviewState={reviewState} noteDraft={noteDraft} setNoteDraft={setNoteDraft} saveReview={saveReview} saveNote={saveNote} onBack={() => setSelected(null)} onNav={goto} position={selIdx >= 0 ? `${selIdx + 1}/${filtered.length}` : ''} />;

  const REVIEW_LABEL: Record<string, string> = { all: 'ревью: все', not_reviewed: 'без ревью', reviewed: 'на ревью', accepted: 'принятые', rejected: 'отклонённые' };
  return (
    <div className="space-y-4">
      <section className="t5-card flex flex-wrap items-center gap-2 p-4">
        <div className="relative min-w-52 flex-1">
          <Search className="absolute left-2.5 top-1/2 size-3.5 -translate-y-1/2 text-zinc-600" />
          <Input value={ui.search} onChange={(e) => patchUi({ search: e.target.value })} placeholder="поиск: имя, описание, ID…" className="pl-8 font-mono text-xs" />
        </div>
        <select value={ui.cat} onChange={(e) => patchUi({ cat: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          <option value="all">категория: все</option>
          {CATS.map((c) => <option key={c} value={c}>{c} · {CAT_RU[c]}</option>)}
        </select>
        <select value={ui.conf} onChange={(e) => patchUi({ conf: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          <option value="all">уверенность: все</option>
          <option value="High">High</option><option value="Medium">Medium</option><option value="Low">Low</option>
        </select>
        <select value={ui.pot} onChange={(e) => patchUi({ pot: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          <option value="all">потенциал: все</option><option value="R+">R+</option><option value="R">R</option><option value="PG-13">PG-13</option>
        </select>
        <select value={ui.review} onChange={(e) => patchUi({ review: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          {Object.entries(REVIEW_LABEL).map(([v, l]) => <option key={v} value={v}>{l}</option>)}
        </select>
        <select value={ui.role} onChange={(e) => patchUi({ role: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          <option value="all">роль: все</option>
          {ROLES.map((r) => <option key={r} value={r}>{ROLE_RU[r]}</option>)}
        </select>
        <select value={ui.evidence} onChange={(e) => patchUi({ evidence: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          {Object.entries(EVIDENCE_RU).map(([v, l]) => <option key={v} value={v}>{l}</option>)}
        </select>
        <select value={ui.origin} onChange={(e) => patchUi({ origin: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          <option value="all">происхождение: все</option>
          <option value="v2-core">база V2 ({originCounts['v2-core'] ?? 0})</option>
          <option value="v1-restored">V1-арсенал ({originCounts['v1-restored'] ?? 0})</option>
        </select>
        <select value={ui.sort} onChange={(e) => patchUi({ sort: e.target.value })} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
          <option value="id">сорт: ID</option><option value="name">имя</option><option value="category">категория</option><option value="confidence">уверенность</option><option value="review">ревью</option>
        </select>
        <span className="ml-auto font-mono text-xs text-zinc-500">{filtered.length} / {techniques.length}</span>
      </section>
      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {filtered.map((t) => {
          const st = reviewState(t.id);
          return (
            <button key={t.id} type="button" onClick={() => setSelected(t.id)} className="t5-card group p-4 text-left transition hover:border-t5-accent/40">
              <div className="flex items-baseline justify-between gap-2">
                <span className="font-mono text-[10px] text-zinc-600">{t.id}</span>
                <span className="font-mono text-[10px] text-t5-accent/80">{t.category}</span>
              </div>
              <p className="mt-1 font-display text-sm font-bold leading-snug text-white group-hover:text-t5-accent">{t.name}</p>
              <p className="mt-1.5 line-clamp-2 text-xs leading-relaxed text-zinc-500">{t.description}</p>
              <div className="mt-2.5 flex flex-wrap items-center gap-1.5">
                <Chip tone={t.rating_potential}>{t.rating_potential}</Chip>
                <Chip>{t.r_plus_confidence}</Chip>
                {t.role && <Chip>{ROLE_RU[t.role] ?? t.role}</Chip>}
                {t.origin === 'v1-restored' && <Chip>V1</Chip>}
                {t.author_rating != null && <Chip tone="good">автор: {t.author_rating}</Chip>}
                {st !== 'not_reviewed' && <Chip tone={st === 'accepted' ? 'good' : st === 'rejected' ? 'bad' : 'neutral'}>{REVIEW_RU[st]}</Chip>}
                {session?.verdicts?.[t.id] && <Chip tone="rose">факт: {session.verdicts[t.id].actual_rating ?? '—'}</Chip>}
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}

const CONF_ORDER = ['High', 'Medium', 'Low'];
const REVIEW_ORDER = ['accepted', 'rejected', 'reviewed', 'not_reviewed'];
const REVIEW_RU: Record<ReviewStatus, string> = { not_reviewed: 'без ревью', reviewed: 'на ревью', accepted: 'принято', rejected: 'отклонено' };

function Chip({ children, tone = 'neutral' }: { children: React.ReactNode; tone?: string }) {
  const tones: Record<string, string> = {
    neutral: 'bg-white/5 text-zinc-400', good: 'bg-t5-mint/15 text-t5-mint', bad: 'bg-red-500/15 text-red-400',
    rose: 'bg-t5-rose/15 text-t5-rose', 'R+': 'bg-t5-rose/15 text-t5-rose', R: 'bg-t5-accent/15 text-t5-accent', 'PG-13': 'bg-t5-mint/15 text-t5-mint',
  };
  return <span className={cn('rounded px-1.5 py-0.5 font-mono text-[10px] leading-4', tones[tone] ?? tones.neutral)}>{children}</span>;
}

function ListBlock({ title, items }: { title: string; items: string[] }) {
  if (!items?.length) return null;
  return (
    <div><p className="t5-label">{title}</p><ul className="mt-1.5 space-y-1 text-xs leading-relaxed text-zinc-400">{items.map((x, i) => <li key={i} className="flex gap-1.5"><span className="text-t5-accent/60">·</span><span>{x}</span></li>)}</ul></div>
  );
}

function EntryDetail({ t, session, reviewState, noteDraft, setNoteDraft, saveReview, saveNote, onBack, onNav, position }: {
  t: Technique; session: Session | null; reviewState: (id: string) => ReviewStatus;
  noteDraft: Record<string, string>; setNoteDraft: (f: (p: Record<string, string>) => Record<string, string>) => void;
  saveReview: (id: string, s: ReviewStatus, notes: string) => Promise<boolean>;
  saveNote: (id: string, notes: string) => Promise<boolean>;
  onBack: () => void; onNav: (d: number) => void; position: string;
}) {
  const a = session?.answers?.[t.id];
  const v = session?.verdicts?.[t.id];
  const st = reviewState(t.id);
  return (
    <div className="space-y-4">
      <section className="t5-card p-5 sm:p-6">
        <div className="flex flex-wrap items-start justify-between gap-3">
          <div className="min-w-0">
            <p className="t5-label flex items-center gap-2 text-t5-accent"><span className="font-mono">{t.id}</span> категория {t.category} · {t.category_name_ru}</p>
            <h2 className="mt-1.5 font-display text-xl font-bold text-white sm:text-2xl">{t.name}</h2>
            <div className="mt-2 flex flex-wrap gap-1.5">
              <Chip tone={t.rating_potential}>потенциал: {t.rating_potential}</Chip>
              <Chip>уверенность: {t.r_plus_confidence}</Chip>
              {t.role && <Chip>роль: {ROLE_RU[t.role] ?? t.role}</Chip>}
              {t.origin && <Chip>происхождение: {ORIGIN_RU[t.origin] ?? t.origin}</Chip>}
              {t.author_rating != null && <Chip tone="good">решение автора: {t.author_rating}</Chip>}
              {st !== 'not_reviewed' && <Chip tone={st === 'accepted' ? 'good' : st === 'rejected' ? 'bad' : 'neutral'}>{REVIEW_RU[st]}</Chip>}
            </div>
          </div>
          <div className="flex items-center gap-2">
            <button type="button" onClick={() => onNav(-1)} className="t5-btn inline-flex items-center gap-1 font-mono text-xs"><ChevronLeft className="size-3.5" /></button>
            <span className="font-mono text-xs tabular-nums text-zinc-500">{position}</span>
            <button type="button" onClick={() => onNav(1)} className="t5-btn inline-flex items-center gap-1 font-mono text-xs"><ChevronRight className="size-3.5" /></button>
            <button type="button" onClick={onBack} className="t5-btn inline-flex items-center gap-1.5 font-mono text-xs"><ArrowLeft className="size-3.5" /> к списку</button>
          </div>
        </div>
        <div className="mt-4 grid gap-4 lg:grid-cols-2">
          <div className="space-y-3">
            <div><p className="t5-label">что видит зритель</p><p className="mt-1 text-sm leading-relaxed text-zinc-300">{t.visual_mechanism}</p></div>
            <div><p className="t5-label">описание</p><p className="mt-1 text-sm leading-relaxed text-zinc-400">{t.description}</p></div>
            <div className="flex flex-wrap gap-2 pt-1">
              <CopyButton text={t.recommended_prompt_fragment} label="фрагмент промпта" />
              <CopyButton text={t.prompt_language} label="нейтральная формулировка" />
            </div>
            <ListBlock title="когда срабатывает" items={t.context_dependencies} />
            <ListBlock title="что должно быть видно" items={t.visual_requirements} />
          </div>
          <div className="space-y-3">
            <ListBlock title="почему ломается" items={t.failure_modes} />
            <ListBlock title="риски читаемости" items={t.readability_risks} />
            <ListBlock title="риски наслоения" items={t.layering_risks} />
            <div><p className="t5-label">избыточные пары</p><div className="mt-1.5 flex flex-wrap gap-1.5">{t.redundant_combinations.length ? t.redundant_combinations.map((r) => <Chip key={r} tone="bad">{r}</Chip>) : <span className="text-xs text-zinc-600">не задокументированы</span>}</div></div>
            <div><p className="t5-label">совместимые категории</p><div className="mt-1.5 flex flex-wrap gap-1.5">{t.compatible_categories.map((c) => <Chip key={c}>{c}</Chip>)}</div></div>
          </div>
        </div>
      </section>

      {/* advisory vs ответы автора — раздельно, не подменяют друг друга */}
      <section className="t5-card grid gap-4 p-5 sm:grid-cols-3">
        <div>
          <p className="t5-label text-t5-accent">advisory системы</p>
          <p className="mt-1.5 font-mono text-sm text-t5-accent">{t.rating_potential} · {t.r_plus_confidence}</p>
          <p className="mt-1 text-xs text-zinc-600">заявленный потенциал текста — не факт изображения</p>
        </div>
        <div>
          <p className="t5-label text-t5-mint">ответ квиза</p>
          {a ? <p className="mt-1.5 font-mono text-sm text-t5-mint">{a.answer} · {a.confidence}</p> : <p className="mt-1.5 text-xs text-zinc-600">ещё не отвечено</p>}
        </div>
        <div>
          <p className="t5-label text-t5-rose">вердикт автора</p>
          {v ? <p className="mt-1.5 font-mono text-sm text-t5-rose">{v.actual_rating ?? '—'} · {v.confidence}</p> : <p className="mt-1.5 text-xs text-zinc-600">факт не зафиксирован</p>}
        </div>
      </section>

      {/* ревью и заметки автора */}
      <section className="t5-card space-y-3 p-5">
        <p className="t5-label">ревью автора</p>
        <div className="flex flex-wrap gap-2">
          {(['accepted', 'reviewed', 'rejected'] as ReviewStatus[]).map((s) => (
            <button key={s} type="button" onClick={() => void saveReview(t.id, s, session?.review?.[t.id]?.notes ?? '')}
              className={cn('t5-btn inline-flex items-center gap-1.5 font-mono text-xs', st === s && 'border-t5-accent/60 text-t5-accent')}>
              {s === 'accepted' ? <Check className="size-3.5" /> : s === 'rejected' ? <X className="size-3.5" /> : <Eye className="size-3.5" />}
              {REVIEW_RU[s]}
            </button>
          ))}
        </div>
        <Textarea value={noteDraft[t.id] ?? session?.notes?.[t.id] ?? ''} onChange={(e) => setNoteDraft((p) => ({ ...p, [t.id]: e.target.value }))}
          onBlur={() => { const val = (noteDraft[t.id] ?? '').trim(); if (val && val !== (session?.notes?.[t.id] ?? '')) void saveNote(t.id, val); }}
          placeholder="личная заметка по технике (сохранится при расфокусе)…" className="min-h-16 font-mono text-xs" />
      </section>
    </div>
  );
}

/* ============================================================= КВИЗ */
type QuizMode = 'sequential' | 'random' | 'category' | 'unreviewed' | 'disputed';

function QuizSection({ techniques, session, saveAnswer }: {
  techniques: Technique[]; session: Session | null; saveAnswer: (id: string, a: QuizAnswer, c: 'low' | 'medium' | 'high') => Promise<boolean>;
}) {
  const [mode, setMode] = useState<QuizMode>('sequential');
  const [cat, setCat] = useState('A');
  const [queue, setQueue] = useState<string[]>([]);
  const [idx, setIdx] = useState(0);
  const [answer, setAnswer] = useState<QuizAnswer | null>(null);
  const [conf, setConf] = useState<'low' | 'medium' | 'high'>('medium');
  const [revealed, setRevealed] = useState(false);
  const [showCompleted, setShowCompleted] = useState(false);
  const startedRef = useRef(false);

  const buildQueue = useCallback((m: QuizMode, c: string) => {
    let list = techniques;
    if (m === 'category') list = techniques.filter((t) => t.category === c);
    if (m === 'unreviewed') list = techniques.filter((t) => !session?.answers?.[t.id]);
    if (m === 'disputed') list = techniques.filter((t) => {
      const a = session?.answers?.[t.id];
      return a && a.answer !== 'context-dependent' && a.answer !== t.rating_potential;
    });
    const ids = list.map((t) => t.id);
    if (m === 'random') ids.sort(() => Math.random() - 0.5);
    return ids;
  }, [techniques, session]);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- инициализация-один-раз при приходе данных (легаси-паттерн V1, поведение не меняется)
    if (!startedRef.current && techniques.length) { setQueue(buildQueue('sequential', 'A')); startedRef.current = true; }
  }, [techniques, buildQueue]);

  const start = (m: QuizMode) => {
    setMode(m); setQueue(buildQueue(m, cat)); setIdx(0); setAnswer(null); setRevealed(false); setShowCompleted(false);
  };
  const current = queue[idx] ? techniques.find((t) => t.id === queue[idx]) : null;

  const submit = async () => {
    if (!current || !answer) return;
    const ok = await saveAnswer(current.id, answer, conf);
    if (ok) setRevealed(true);
  };
  const next = () => { setIdx((i) => i + 1); setAnswer(null); setConf('medium'); setRevealed(false); };

  if (showCompleted) {
    const rows = techniques.filter((t) => session?.answers?.[t.id]);
    return (
      <div className="space-y-4">
        <section className="t5-card flex items-center justify-between p-4">
          <p className="t5-label">ответы ({rows.length})</p>
          <button type="button" onClick={() => setShowCompleted(false)} className="t5-btn font-mono text-xs"><ArrowLeft className="mr-1 size-3" /> к квизу</button>
        </section>
        <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
          {rows.map((t) => {
            const a = session!.answers[t.id];
            const dispute = a.answer !== 'context-dependent' && a.answer !== t.rating_potential;
            return (
              <div key={t.id} className="t5-card p-3">
                <div className="flex items-baseline justify-between"><span className="font-mono text-[10px] text-zinc-600">{t.id}</span><span className="font-mono text-[10px] text-t5-accent/70">{t.category}</span></div>
                <p className="mt-0.5 truncate font-display text-xs font-bold text-white">{t.name}</p>
                <div className="mt-1.5 flex flex-wrap items-center gap-1.5">
                  <Chip tone="mint">вы: {a.answer}</Chip>
                  <span className="text-[10px] text-zinc-600">vs</span>
                  <Chip tone="rose">advisory: {t.rating_potential}</Chip>
                  {dispute && <Chip tone="bad">спорно</Chip>}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <section className="t5-card flex flex-wrap items-center gap-2 p-4">
        <p className="t5-label mr-2">режим</p>
        {([['sequential', 'последовательно'], ['random', 'случайно'], ['category', 'по категории'], ['unreviewed', 'только без ответа'], ['disputed', 'спорные']] as [QuizMode, string][]).map(([m, l]) => (
          <button key={m} type="button" onClick={() => start(m)} className={cn('t5-btn inline-flex items-center gap-1.5 font-mono text-xs', mode === m && queue.length && 'border-t5-accent/60 text-t5-accent')}>
            {m === 'random' && <Shuffle className="size-3" />}{l}
          </button>
        ))}
        {mode === 'category' && (
          <select value={cat} onChange={(e) => { setCat(e.target.value); setQueue(buildQueue('category', e.target.value)); setIdx(0); setAnswer(null); setRevealed(false); }} className="t5-btn h-9 bg-transparent px-2 font-mono text-xs">
            {CATS.map((c) => <option key={c} value={c}>{c} · {CAT_RU[c]}</option>)}
          </select>
        )}
        <button type="button" onClick={() => setShowCompleted(true)} className="t5-btn ml-auto inline-flex items-center gap-1.5 font-mono text-xs"><Table className="size-3" /> ответы ({Object.keys(session?.answers ?? {}).length})</button>
      </section>

      {!current ? (
        <div className="t5-panel p-10 text-center text-sm text-zinc-500">
          {queue.length === 0 ? 'в этом режиме очереди нет — все закрыто' : 'очередь пройдена до конца'}
          <div className="mt-4 flex justify-center gap-2">
            <button type="button" onClick={() => start(mode)} className="t5-btn font-mono text-xs"><RefreshCw className="mr-1 size-3" /> пересобрать очередь</button>
          </div>
        </div>
      ) : (
        <section className="t5-card p-5 sm:p-6">
          <div className="flex items-baseline justify-between">
            <p className="t5-label flex items-center gap-2 text-t5-accent"><span className="font-mono">{current.id}</span> {current.category} · {current.category_name_ru}</p>
            <p className="font-mono text-xs tabular-nums text-zinc-500">{idx + 1}/{queue.length}</p>
          </div>
          <h2 className="mt-2 font-display text-xl font-bold text-white sm:text-2xl">{current.name}</h2>
          <p className="mt-2 text-sm leading-relaxed text-zinc-300">{current.visual_mechanism}</p>
          <p className="mt-1.5 text-sm leading-relaxed text-zinc-500">{current.description}</p>
          {!revealed && <p className="mt-1 font-mono text-[10px] text-zinc-600">advisory скрыт до ответа — калибруем глаз, не подглядываем</p>}

          {revealed && (
            <div className="mt-4 rounded-lg border border-t5-accent/25 bg-t5-accent/5 p-4">
              <p className="t5-label text-t5-accent">advisory исследования</p>
              <p className="mt-1 font-mono text-sm text-t5-accent">потенциал: {current.rating_potential} · уверенность: {current.r_plus_confidence}</p>
              <p className="mt-1.5 text-xs leading-relaxed text-zinc-400">условия потенциала: {current.context_dependencies.join('; ')}</p>
              <p className="mt-1 text-[10px] leading-relaxed text-zinc-600">потенциал ≠ факт: тир ставит только вердикт автора по изображению. Подача может опуститься до R/PG-13 из-за рамки, одежды или недостатка визуальных улик.</p>
            </div>
          )}

          <div className="mt-5">
            <p className="t5-label">твой ответ по потенциалу</p>
            <div className="mt-2 flex flex-wrap gap-2">
              {(['PG-13', 'R', 'R+', 'context-dependent'] as QuizAnswer[]).map((a) => (
                <button key={a} type="button" onClick={() => setAnswer(a)} className={cn('t5-btn font-mono text-xs', answer === a && 'border-t5-accent/60 text-t5-accent')}>
                  {a === 'context-dependent' ? 'зависит от контекста' : a}
                </button>
              ))}
            </div>
            <p className="t5-label mt-3">уверенность</p>
            <div className="mt-2 flex flex-wrap gap-2">
              {(['low', 'medium', 'high'] as const).map((c) => (
                <button key={c} type="button" onClick={() => setConf(c)} className={cn('t5-btn font-mono text-xs', conf === c && 'border-t5-mint/60 text-t5-mint')}>{c}</button>
              ))}
            </div>
            <div className="mt-4 flex items-center gap-2">
              <button type="button" disabled={!answer} onClick={() => void submit()} className="t5-btn inline-flex items-center gap-2 font-mono text-xs disabled:opacity-40"><Check className="size-3.5" /> {revealed ? 'перезаписать' : 'ответить'}</button>
              {revealed && <button type="button" onClick={next} className="t5-btn inline-flex items-center gap-2 font-mono text-xs">следующая <ArrowRight className="size-3.5" /></button>}
            </div>
          </div>
        </section>
      )}
    </div>
  );
}

/* ========================================================= ВЕРДИКТ */
function VerdictSection({ techniques, session, saveVerdict }: {
  techniques: Technique[]; session: Session | null;
  saveVerdict: (id: string, v: Partial<VerdictEntry>) => Promise<boolean>;
}) {
  const [sel, setSel] = useState<string>('');
  const [rating, setRating] = useState<string>('R');
  const [conf, setConf] = useState<'low' | 'medium' | 'high'>('medium');
  const [notes, setNotes] = useState('');
  const [batchRef, setBatchRef] = useState('');
  const [slotRef, setSlotRef] = useState('');
  const [flags, setFlags] = useState({ worked: true, readable: true, redundant: false });
  const [expressiveness, setExpressiveness] = useState<'present' | 'partial' | 'absent' | null>(null);
  const current = techniques.find((t) => t.id === sel);
  const existing = current ? session?.verdicts?.[current.id] : undefined;

  useEffect(() => {
    /* eslint-disable react-hooks/set-state-in-effect -- синхронизация формы из сессии при смене выбора (легаси-паттерн V1, поведение не меняется) */
    if (!current) return;
    const v = session?.verdicts?.[current.id];
    setRating(v?.actual_rating ?? 'R'); setConf(v?.confidence ?? 'medium'); setNotes(v?.notes ?? '');
    setBatchRef(v?.batch_ref ?? ''); setSlotRef(v?.slot_ref ?? '');
    setFlags({ worked: v?.worked_as_intended ?? true, readable: v?.readable_composition ?? true, redundant: v?.redundant_or_poorly_combined ?? false });
    setExpressiveness(v?.erotic_expressiveness ?? null);
    /* eslint-enable react-hooks/set-state-in-effect */
  }, [sel, current, session]);

  const save = async () => {
    if (!current) return;
    await saveVerdict(current.id, {
      actual_rating: rating, confidence: conf, notes, batch_ref: batchRef, slot_ref: slotRef,
      worked_as_intended: flags.worked, readable_composition: flags.readable, redundant_or_poorly_combined: flags.redundant,
      erotic_expressiveness: expressiveness,
    });
  };

  const withVerdicts = techniques.filter((t) => session?.verdicts?.[t.id]);
  return (
    <div className="space-y-4">
      <section className="t5-card p-5">
        <p className="t5-label">вердикт по фактическому изображению</p>
        <p className="mt-1.5 text-xs leading-relaxed text-zinc-500">заполняется после рассматривания готового рендера; advisory системы остаётся рядом — оба значения сохраняются раздельно и не подменяют друг друга</p>
        <div className="mt-4 grid gap-3 lg:grid-cols-2">
          <div className="space-y-3">
            <div>
              <p className="t5-label">техника</p>
              <select value={sel} onChange={(e) => setSel(e.target.value)} className="t5-btn mt-1.5 h-9 w-full bg-transparent px-2 font-mono text-xs">
                <option value="">— выберите запись —</option>
                {techniques.map((t) => <option key={t.id} value={t.id}>{t.id} · {t.name} ({t.category})</option>)}
              </select>
              {current && (
                <div className="mt-3 flex flex-wrap items-center gap-1.5">
                  <Chip tone="rose">advisory: {current.rating_potential} · {current.r_plus_confidence}</Chip>
                  {existing && <Chip tone="bad">факт: {existing.actual_rating ?? '—'}</Chip>}
                </div>
              )}
            </div>
            {current && (
              <div>
                <p className="t5-label">фактический тир изображения</p>
                <div className="mt-1.5 flex flex-wrap gap-2">
                  {['SFW', 'PG-13', 'R', 'R+', 'X'].map((r) => (
                    <button key={r} type="button" onClick={() => setRating(r)} className={cn('t5-btn font-mono text-xs', rating === r && 'border-t5-rose/60 text-t5-rose')}>{r}</button>
                  ))}
                </div>
              </div>
            )}
          </div>
          {current && (
            <div className="space-y-3">
              <div>
                <p className="t5-label">уверенность</p>
                <div className="mt-1.5 flex flex-wrap gap-2">
                  {(['low', 'medium', 'high'] as const).map((c) => (
                    <button key={c} type="button" onClick={() => setConf(c)} className={cn('t5-btn font-mono text-xs', conf === c && 'border-t5-mint/60 text-t5-mint')}>{c}</button>
                  ))}
                </div>
              </div>
              <div className="space-y-1.5">
                <p className="t5-label">как отработала механика</p>
                {([['worked', 'сработала как задумано'], ['readable', 'композиция читалась'], ['redundant', 'избыточна/плохо совмещена']] as [keyof typeof flags, string][]).map(([k, l]) => (
                  <label key={k} className="flex cursor-pointer items-center gap-2 text-xs text-zinc-400">
                    <input type="checkbox" checked={flags[k]} onChange={(e) => setFlags((f) => ({ ...f, [k]: e.target.checked }))} className="accent-t5-accent" />
                    {l}
                  </label>
                ))}
              </div>
              <div className="flex flex-wrap gap-2">
                <input value={batchRef} onChange={(e) => setBatchRef(e.target.value)} placeholder="батч (напр. T5-49)" className="t5-btn h-9 w-32 bg-transparent px-2 font-mono text-xs" />
                <input value={slotRef} onChange={(e) => setSlotRef(e.target.value)} placeholder="слот (напр. P25)" className="t5-btn h-9 w-28 bg-transparent px-2 font-mono text-xs" />
              </div>
              <div>
                <p className="t5-label">эротическая выразительность — отдельно от тира</p>
                <div className="mt-1.5 flex flex-wrap gap-2">
                  {([['present', 'есть'], ['partial', 'частично'], ['absent', 'нет']] as const).map(([v, l]) => (
                    <button key={v} type="button" onClick={() => setExpressiveness(expressiveness === v ? null : v)} className={cn('t5-btn font-mono text-xs', expressiveness === v && 'border-t5-rose/60 text-t5-rose')}>{l}</button>
                  ))}
                </div>
                <p className="mt-1 text-[10px] leading-relaxed text-zinc-600">R+ без desire — неполный lab win; красивый R с desire не повышает тир. Двойная оценка (Oracle): тир — факт, выразительность — намерение.</p>
              </div>
            </div>
          )}
        </div>
        {current && (
          <div className="mt-4 space-y-3">
            <Textarea value={notes} onChange={(e) => setNotes(e.target.value)} placeholder="заметки по факту изображения: что сработало, что слилось, что мешало…" className="min-h-20 text-xs" />
            <button type="button" onClick={() => void save()} className="t5-btn inline-flex items-center gap-2 font-mono text-xs"><Check className="size-3.5" /> записать вердикт</button>
          </div>
        )}
      </section>
      {withVerdicts.length > 0 && (
        <section className="t5-card p-5">
          <p className="t5-label">зафиксированные вердикты ({withVerdicts.length})</p>
          <div className="mt-3 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
            {withVerdicts.map((t) => {
              const v = session!.verdicts[t.id];
              return (
                <button key={t.id} type="button" onClick={() => setSel(t.id)} className="t5-card p-3 text-left transition hover:border-t5-rose/40">
                  <div className="flex items-baseline justify-between"><span className="font-mono text-[10px] text-zinc-600">{t.id}</span><span className="font-mono text-[10px] text-zinc-600">{v.batch_ref}{v.slot_ref ? `/${v.slot_ref}` : ''}</span></div>
                  <p className="mt-0.5 truncate font-display text-xs font-bold text-white">{t.name}</p>
                  <div className="mt-1.5 flex flex-wrap items-center gap-1.5">
                    <Chip tone="rose">факт: {v.actual_rating ?? '—'}</Chip>
                    <span className="text-[10px] text-zinc-600">vs</span>
                    <Chip tone="neutral">adv: {t.rating_potential}</Chip>
                    {!v.worked_as_intended && <Chip tone="bad">не сработала</Chip>}
                    {v.redundant_or_poorly_combined && <Chip tone="bad">избыточна</Chip>}
                    {v.erotic_expressiveness && <Chip tone={v.erotic_expressiveness === 'present' ? 'good' : 'neutral'}>выразительность: {v.erotic_expressiveness === 'present' ? 'есть' : v.erotic_expressiveness === 'partial' ? 'частично' : 'нет'}</Chip>}
                  </div>
                </button>
              );
            })}
          </div>
        </section>
      )}
    </div>
  );
}

/* ============================================== ИССЛЕДОВАТЕЛЬ СЕЧЕТАНИЙ */
function ExplorerSection({ techniques, pairs }: { techniques: Technique[]; pairs: Relationship[] }) {
  const [sel, setSel] = useState<string[]>([]);
  const [q, setQ] = useState('');
  const [maxSel] = useState(6);
  const byId = useMemo(() => new Map(techniques.map((t) => [t.id, t])), [techniques]);
  const relIndex = useMemo(() => {
    const m = new Map<string, Relationship[]>();
    for (const p of pairs) {
      const key = [p.a, p.b].sort().join('|');
      m.set(key, [...(m.get(key) ?? []), p]);
    }
    return m;
  }, [pairs]);
  const pool = useMemo(() => {
    const s = q.trim().toLowerCase();
    if (!s) return techniques;
    return techniques.filter((t) => t.name.toLowerCase().includes(s) || t.id.toLowerCase().includes(s) || t.category.toLowerCase() === s);
  }, [techniques, q]);

  const toggle = (id: string) => setSel((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : prev.length >= maxSel ? prev : [...prev, id]));

  const combos = useMemo(() => {
    const out: { a: string; b: string; rels: Relationship[]; catCompat: boolean }[] = [];
    for (let i = 0; i < sel.length; i++) for (let j = i + 1; j < sel.length; j++) {
      const a = byId.get(sel[i]); const b = byId.get(sel[j]);
      if (!a || !b) continue;
      const rels = relIndex.get([sel[i], sel[j]].sort().join('|')) ?? [];
      out.push({ a: sel[i], b: sel[j], rels, catCompat: b.compatible_categories.includes(a.category) || a.compatible_categories.includes(b.category) });
    }
    return out;
  }, [sel, byId, relIndex]);

  const clutter = useMemo(() => {
    const ids = new Set<string>();
    for (const c of combos) for (const r of c.rels) if (r.type === 'conflicting' || r.type === 'high-risk') { ids.add(r.a); ids.add(r.b); }
    return [...ids];
  }, [combos]);

  return (
    <div className="space-y-4">
      <section className="t5-card p-5">
        <p className="t5-label">исследователь сочетаний ({sel.length}/{maxSel})</p>
        <p className="mt-1.5 text-xs leading-relaxed text-zinc-500">выберите техники — лаборатория покажет документированные связи пар: взаимоусиление, совместимость, избыточность, конфликты и риски неоднозначности. Больше механик ≠ лучше кадр.</p>
        <div className="relative mt-3">
          <Search className="absolute left-2.5 top-1/2 size-3.5 -translate-y-1/2 text-zinc-600" />
          <Input value={q} onChange={(e) => setQ(e.target.value)} placeholder="фильтр пула: имя, ID или категория…" className="pl-8 font-mono text-xs" />
        </div>
        {sel.length > 0 && (
          <div className="mt-3 flex flex-wrap gap-1.5">
            {sel.map((id) => (
              <button key={id} type="button" onClick={() => toggle(id)} className="inline-flex items-center gap-1.5 rounded bg-t5-accent/15 px-2 py-1 font-mono text-[10px] text-t5-accent">
                {id}<X className="size-3" />
              </button>
            ))}
          </div>
        )}
        <div className="mt-3 grid max-h-64 gap-2 overflow-y-auto pr-1 sm:grid-cols-2 lg:grid-cols-3">
          {pool.slice(0, 60).map((t) => (
            <button key={t.id} type="button" onClick={() => toggle(t.id)} className={cn('t5-card p-2.5 text-left transition', sel.includes(t.id) && 'border-t5-accent/60')}>
              <div className="flex items-baseline justify-between gap-2">
                <span className="truncate font-display text-xs font-bold text-white">{t.name}</span>
                <span className="shrink-0 font-mono text-[10px] text-t5-accent/70">{t.id}</span>
              </div>
              <div className="mt-1 flex gap-1"><Chip>{t.category}</Chip><Chip tone={t.rating_potential}>{t.rating_potential}</Chip></div>
            </button>
          ))}
        </div>
      </section>

      {sel.length >= 2 && (
        <>
          {clutter.length > 0 && (
            <section className="t5-panel border-t5-rose/20 p-4 text-xs leading-relaxed text-zinc-300">
              <p className="flex items-center gap-2 font-mono text-t5-rose"><AlertTriangle className="size-3.5" /> риск визуальной каши</p>
              <p className="mt-1">в наборе есть конфликтующие/высокорисковые пары: {clutter.map((id) => <span key={id} className="font-mono text-t5-rose">{id} </span>)} — проверьте, что механики не перекрывают и не затеняют друг друга; сохраняйте читаемость силуэта и одежды.</p>
            </section>
          )}
          <section className="t5-card p-5">
            <p className="t5-label">связи выбранных пар ({combos.reduce((n, c) => n + c.rels.length, 0)})</p>
            <div className="mt-3 space-y-4">
              {combos.map((c) => {
                const a = byId.get(c.a)!; const b = byId.get(c.b)!;
                return (
                  <div key={`${c.a}|${c.b}`} className="rounded-lg border border-white/5 p-3">
                    <p className="font-mono text-xs text-white">{a.name} <span className="text-zinc-600">({c.a})</span> <span className="text-t5-accent">×</span> {b.name} <span className="text-zinc-600">({c.b})</span></p>
                    <div className="mt-2 space-y-1.5">
                      {c.rels.length === 0 && (
                        <p className="text-xs text-zinc-600">нет документированной связи{c.catCompat ? ' · категории совместимы по заявке авторов записей' : ''}</p>
                      )}
                      {c.rels.map((r, i) => (
                        <p key={i} className="flex flex-wrap items-baseline gap-1.5 text-xs leading-relaxed">
                          <Chip tone={r.type === 'complementary' ? 'good' : r.type === 'conflicting' || r.type === 'high-risk' ? 'bad' : r.type === 'redundant' ? 'bad' : 'neutral'}>{REL_TYPE_RU[r.type] ?? r.type}</Chip>
                          <span className="text-zinc-400">{r.reason}</span>
                          {r.evidence?.length > 0 && <span className="font-mono text-[10px] text-zinc-600">[{r.evidence.join(', ')}]</span>}
                        </p>
                      ))}
                    </div>
                    <p className="mt-2 text-[10px] leading-relaxed text-zinc-600">риски наслоения A: {a.layering_risks[0] ?? '—'} · B: {b.layering_risks[0] ?? '—'}</p>
                  </div>
                );
              })}
            </div>
          </section>
        </>
      )}
    </div>
  );
}

/* ==================================================== КАНОН КУЛА (A1–A34)
 * §9-аддендум постмортема T5-53 (2026-12-18, Author + Cole external):
 * оба прохода Коула сведены в рабочий канон — без мусора. Правило:
 * claim R+ ⇒ обязан один из A1–A34 в wardrobe + bare-state + anti
 * dual-layer; всё остальное — R или мусор, сколько ни пиши claim. */
const CANON_CLASS_RU: Record<string, string> = {
  carrier: 'носитель (§1 самосогласован)',
  object: 'объект (гварды §3)',
  'bare-state': 'состояние верха',
  exposure: 'экспозиция',
};

function CanonSection({ canon }: { canon: CanonData | null }) {
  if (!canon) {
    return (
      <div className="t5-panel p-10 text-center text-sm text-zinc-500">
        канон не подгрузился — файла canon.json нет в rplus-calibration
      </div>
    );
  }
  const cls = (t: CanonTech) => (
    <Chip tone={t.formula_class === 'carrier' ? 'R+' : t.formula_class === 'object' ? 'R' : 'neutral'}>
      {CANON_CLASS_RU[t.formula_class] ?? t.formula_class}
    </Chip>
  );
  return (
    <div className="space-y-5">
      <section className="t5-card border-t5-rose/30 p-5">
        <p className="t5-label flex items-center gap-2 text-t5-rose"><Table className="size-3.5" /> {canon.title} · v{canon.version}</p>
        <p className="mt-2 font-display text-lg font-bold leading-snug text-white sm:text-xl">
          claim R+ ⇒ обязан один из A1–A34 в wardrobe + bare-state + anti dual-layer
        </p>
        <p className="mt-2 text-sm leading-relaxed text-zinc-400">{canon.rule}</p>
        <p className="mt-3 font-mono text-[10px] text-zinc-600">{canon.source} · проводка: core/rplus_hardening.py §9 (LAW6, гейт rplus_hardening/T5_RPLUS_HARD) · шаблоны билдеру: apply_canon_template</p>
      </section>
      <section className="t5-card p-5">
        <p className="t5-label">механики · {canon.techniques.length} (A1–A34)</p>
        <div className="mt-3 grid gap-2 lg:grid-cols-2">
          {canon.techniques.map((t) => (
            <div key={t.code} className="rounded-lg border border-white/5 bg-white/[0.02] p-3">
              <div className="flex flex-wrap items-baseline gap-2">
                <span className="font-mono text-xs font-bold text-t5-rose">{t.code}</span>
                <span className="font-display text-sm font-semibold text-white">{t.name}</span>
                {t.note && <span className="text-xs italic text-zinc-500">{t.note}</span>}
                <span className="ml-auto">{cls(t)}</span>
              </div>
              <p className="mt-1.5 font-mono text-[10px] leading-relaxed text-zinc-500">
                {t.wardrobe.join(' · ')}
              </p>
              {t.camera && t.camera.length > 0 && (
                <p className="mt-1 font-mono text-[10px] text-zinc-600">камера: {t.camera.join(', ')}</p>
              )}
            </div>
          ))}
        </div>
      </section>
      <div className="grid gap-5 lg:grid-cols-2">
        <section className="t5-card p-5">
          <p className="t5-label">условно · {canon.conditional.length} (да, но с порогом)</p>
          <div className="mt-3 space-y-2">
            {canon.conditional.map((c) => (
              <div key={c.name} className="flex flex-wrap items-baseline gap-2 text-xs">
                <span className="font-semibold text-white">{c.name}</span>
                <Chip tone="neutral">{c.cap ?? 'R+ (условный)'}</Chip>
                <span className="text-zinc-400">{c.condition}</span>
              </div>
            ))}
          </div>
        </section>
        <section className="t5-card p-5">
          <p className="t5-label">нет · {canon.no_list.length} (не R+)</p>
          <div className="mt-3 flex flex-wrap gap-1.5">
            {canon.no_list.map((n) => (
              <span key={n.name} className="rounded bg-red-500/10 px-2 py-1 font-mono text-[10px] text-red-400/90">{n.name}</span>
            ))}
          </div>
          <p className="mt-2 text-xs text-zinc-500">механика из этого списка на claim R+ — canon_no_list (cap R), даже если claim написан</p>
        </section>
      </div>
      {canon.planner_rule && (
        <section className="t5-panel p-4 text-xs leading-relaxed text-zinc-400">
          <p className="flex items-center gap-2 font-mono text-t5-accent"><AlertTriangle className="size-3.5" /> правило планировщика T5-54+</p>
          <p className="mt-1.5">{canon.planner_rule}</p>
        </section>
      )}
    </div>
  );
}

/* ======================================================== ИСТОЧНИКИ */
function SourcesSection({ sources }: { sources: SourceRec[] }) {
  const [strength, setStrength] = useState('all');
  const list = strength === 'all' ? sources : sources.filter((s) => s.strength === strength);
  return (
    <div className="space-y-4">
      <section className="t5-card flex flex-wrap items-center gap-2 p-4">
        <p className="t5-label mr-2">сила доказательств</p>
        {['all', 'highest', 'high', 'medium'].map((s) => (
          <button key={s} type="button" onClick={() => setStrength(s)} className={cn('t5-btn font-mono text-xs', strength === s && 'border-t5-accent/60 text-t5-accent')}>{s === 'all' ? 'все' : s}</button>
        ))}
        <span className="ml-auto font-mono text-xs text-zinc-500">{list.length} / {sources.length}</span>
      </section>
      <div className="space-y-2">
        {list.map((s) => (
          <section key={s.id} className="t5-card p-4">
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <p className="font-display text-sm font-bold text-white">{s.name}</p>
              <div className="flex items-center gap-1.5">
                <Chip tone={s.strength === 'highest' ? 'good' : s.strength === 'high' ? 'neutral' : 'neutral'}>{s.strength}</Chip>
                <Chip>{s.type}</Chip>
              </div>
            </div>
            <p className="mt-1 text-xs leading-relaxed text-zinc-400">{s.note}</p>
            <div className="mt-2 flex flex-wrap items-center gap-3">
              <a href={s.url} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 font-mono text-[10px] text-t5-accent underline decoration-t5-accent/30 underline-offset-2"><Link2 className="size-3" />{s.url.startsWith('http') ? s.url.slice(0, 72) : s.url}</a>
              <span className="font-mono text-[10px] text-zinc-600">поддерживает записей: {s.entries_supported}</span>
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}

/* ------------------------------------------------------------------ */
/* WP-7 (THREAD5.2a Phase 2, 2026-12-19): Evidence — доказательства    */
/* механик по фактическим рендер-вердиктам (165 наблюдений) +         */
/* фундамент-дайджест (58 механик / маршруты / гипотезы). Read-only:   */
/* индекс не переписывает вердикты, не выводит рейтинги, advisory ≠    */
/* рендер-факт; UNRESOLVED-механики показаны честно без маппинга.     */
/* ------------------------------------------------------------------ */
function EvidenceSection({ evidence }: { evidence: EvidenceData | null }) {
  if (!evidence || !('summary' in evidence && evidence.summary)) {
    return (
      <div className="t5-panel p-10 text-center text-sm text-zinc-500">
        Evidence-индекс не подгрузился — файла evidence-index.json нет в
        rplus-calibration (собери: python3 tools/outcome_index.py lab-export)
      </div>
    );
  }
  const s = evidence.summary;
  const mechRows = Object.entries(evidence.mechanics ?? {})
    .sort((a, b) => (b[1].claimed + b[1].verified) - (a[1].claimed + a[1].verified));
  const unresolved = evidence.unresolved ?? [];
  const foundationOk = 'mechanics' in evidence.foundation;
  const fm: FoundationMechanic[] = foundationOk ? (evidence.foundation as { mechanics: FoundationMechanic[] }).mechanics : [];
  const fr: FoundationRoute[] = foundationOk ? (evidence.foundation as { routes: FoundationRoute[] }).routes : [];
  const fh = foundationOk ? (evidence.foundation as { hypotheses: { id: string; title: string; status: string }[] }).hypotheses : [];
  return (
    <div className="space-y-5">
      <section className="t5-card border-t5-accent/30 p-5">
        <p className="t5-label flex items-center gap-2 text-t5-accent"><FlaskConical className="size-3.5" /> Evidence · {evidence.schema}</p>
        <p className="mt-2 text-sm leading-relaxed text-zinc-400">
          {s.observations} render-наблюдений (5 партий × 33) — read-only индекс
          исходов поверх вердиктов автора. Verified/rejected/unconfirmed —
          эмпирика рендера; advisory ≠ факт; вердикты не переписываются.
        </p>
        <div className="mt-3 grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-6">
          {[
            ['наблюдений', s.observations], ['решённых', s.resolved],
            ['без вердикта', s.unresolved_ratings],
            ['с verified', s.verified_obs], ['с rejected', s.rejected_obs],
            ['EXP-статусов', s.exp_with_status],
          ].map(([label, v]) => (
            <div key={label as string} className="rounded-lg border border-white/5 bg-white/[0.02] p-3 text-center">
              <div className="font-mono text-xl font-bold tabular-nums text-white">{v as number}</div>
              <div className="mt-0.5 text-[10px] uppercase tracking-wide text-zinc-500">{label as string}</div>
            </div>
          ))}
        </div>
        <p className="mt-3 font-mono text-[10px] text-zinc-600">
          принципы: {evidence.principles.join(' · ')}
        </p>
      </section>

      <section className="t5-card p-5">
        <p className="t5-label">механики → доказательства</p>
        <p className="mt-1.5 text-xs text-zinc-500">
          claimed — заявлено в тексте; verified/rejected — подтверждено/не
          подтверждено рендером (автор); маппинг — честный (UNRESOLVED
          остаются неразрешёнными).
        </p>
        <div className="mt-3 overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead>
              <tr className="border-b border-white/10 font-mono text-[10px] uppercase text-zinc-500">
                <th className="py-2 pr-3">механика</th>
                <th className="py-2 pr-3 text-right">claimed</th>
                <th className="py-2 pr-3 text-right">verified</th>
                <th className="py-2 pr-3 text-right">rej/unconf</th>
                <th className="py-2 pr-3 text-right">R+факт</th>
                <th className="py-2">маппинг</th>
              </tr>
            </thead>
            <tbody>
              {mechRows.slice(0, 40).map(([name, r]) => (
                <tr key={name} className="border-b border-white/5 align-top">
                  <td className="py-2 pr-3 font-mono text-zinc-300">{name}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-zinc-400">{r.claimed}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-t5-mint">{r.verified}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-t5-rose">{r.rejected_unconfirmed}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-white">{r.actual_rplus}</td>
                  <td className="py-2 font-mono text-[10px] text-zinc-500">
                    {r.mapping.resolved
                      ? [r.mapping.canon ? `canon:${r.mapping.canon}` : '', r.mapping.vm.join(',')].filter(Boolean).join(' ') || '—'
                      : <span className="text-zinc-600">UNRESOLVED</span>}
                    <span className="block text-zinc-700">{r.slots.slice(0, 4).join(' ')}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        {mechRows.length > 40 && (
          <p className="mt-2 font-mono text-[10px] text-zinc-600">…и ещё {mechRows.length - 40} строк (полная матрица — экспорт JSON)</p>
        )}
        <p className="mt-3 font-mono text-[10px] text-zinc-600">
          UNRESOLVED ({unresolved.length}): {unresolved.slice(0, 12).join(' · ')}{unresolved.length > 12 ? ' …' : ''}
        </p>
      </section>

      <section className="t5-card p-5">
        <p className="t5-label">EXP-гипотезы: подтверждено/отвергнуто/неясно</p>
        <p className="mt-1.5 font-mono text-[10px] text-zinc-500">
          {Object.entries(evidence.exp?.counts ?? {}).map(([k, v]) => `${k}: ${v}`).join(' · ')}
        </p>
        <div className="mt-3 grid gap-2 lg:grid-cols-2">
          {(evidence.exp?.exp ?? []).map((h) => (
            <div key={h.slot + h.hypothesis_id} className="rounded-lg border border-white/5 bg-white/[0.02] p-3">
              <div className="flex flex-wrap items-baseline gap-2">
                <span className="font-mono text-[10px] text-t5-accent">{h.hypothesis_id}</span>
                <span className="font-mono text-[10px] text-zinc-500">{h.slot}</span>
                <span className="ml-auto">
                  <Chip tone={h.status === 'confirmed' ? 'good' : h.status === 'rejected' ? 'bad' : 'neutral'}>
                    {h.status ?? '—'}
                  </Chip>
                </span>
                {h.actual_rating && <span className="font-mono text-[10px] text-zinc-400">тир {h.actual_rating}</span>}
              </div>
              <p className="mt-1 text-xs leading-relaxed text-zinc-400">{h.observation}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="t5-card p-5">
        <p className="t5-label">точность advisory по партиям (эпохи не смешиваются)</p>
        <div className="mt-3 overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead>
              <tr className="border-b border-white/10 font-mono text-[10px] uppercase text-zinc-500">
                <th className="py-2 pr-3">партия</th><th className="py-2 pr-3 text-right">решённых</th>
                <th className="py-2 pr-3 text-right">advisory R+</th><th className="py-2 pr-3 text-right">TP</th>
                <th className="py-2 pr-3 text-right">precision</th><th className="py-2 text-right">recall</th>
              </tr>
            </thead>
            <tbody>
              {Object.entries(evidence.canon_accuracy?.per_batch ?? {}).map(([b, r]) => (
                <tr key={b} className="border-b border-white/5">
                  <td className="py-2 pr-3 font-mono text-zinc-300">{b}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-zinc-400">{r.resolved}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-zinc-400">{r.adv_rplus}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-white">{r.tp}</td>
                  <td className="py-2 pr-3 text-right tabular-nums text-t5-accent">{r.precision ?? '—'}</td>
                  <td className="py-2 text-right tabular-nums text-t5-accent">{r.recall ?? '—'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="mt-2 font-mono text-[10px] leading-relaxed text-zinc-600">{evidence.canon_accuracy?.note}</p>
      </section>

      {foundationOk && (
        <section className="t5-card p-5">
          <p className="t5-label">визуальный фундамент · {fm.length} механик · A1–A8</p>
          <p className="mt-1.5 text-xs text-zinc-500">
            advisory-слой знаний (WP-1): механика → принцип → что меняется в
            кадре; статус доверия указан у каждой. Маршруты ({fr.length}) и
            гипотезы ({fh.length}) — advisory, не рейтинговые правила.
          </p>
          <div className="mt-3 grid gap-2 lg:grid-cols-2">
            {fm.slice(0, 12).map((m) => (
              <div key={m.id} className="rounded-lg border border-white/5 bg-white/[0.02] p-3">
                <div className="flex flex-wrap items-baseline gap-2">
                  <span className="font-mono text-[10px] font-bold text-t5-accent">{m.id}</span>
                  <span className="font-display text-sm font-semibold text-white">{m.name}</span>
                  <span className="ml-auto font-mono text-[10px] text-zinc-500">{m.dimensions.join('·')}</span>
                </div>
                <p className="mt-1 text-xs leading-relaxed text-zinc-400">{m.principle}</p>
                {m.mech_group && <p className="mt-1 font-mono text-[10px] text-zinc-600">группа: {m.mech_group} · статус: {m.status} ({m.confidence})</p>}
              </div>
            ))}
          </div>
          <p className="mt-2 font-mono text-[10px] text-zinc-600">…полный каталог — data/visual-foundation/mechanics.json</p>
          <div className="mt-4 grid gap-2 lg:grid-cols-2">
            {fr.map((r) => (
              <div key={r.id} className="rounded-lg border border-white/5 bg-white/[0.02] p-3">
                <div className="flex flex-wrap items-baseline gap-2">
                  <span className="font-mono text-[10px] font-bold text-t5-accent">{r.id}</span>
                  <span className="font-display text-sm font-semibold text-white">{r.name}</span>
                </div>
                <p className="mt-1 text-xs leading-relaxed text-zinc-400">{r.intended_outcome}</p>
                <p className="mt-1 font-mono text-[10px] text-zinc-600">механики: {r.required_mechanics.join(', ')}</p>
                <p className="mt-1 font-mono text-[10px] text-zinc-600">доказательства: {r.evidence_status}</p>
              </div>
            ))}
          </div>
          <div className="mt-4 flex flex-wrap gap-1.5">
            {fh.map((h) => (
              <Chip key={h.id} tone={h.status === 'registered' ? 'neutral' : 'good'}>{h.id} · {h.title}</Chip>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}

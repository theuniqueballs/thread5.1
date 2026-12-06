/**
 * THREAD 5 — чистые типы/функции меты инбокса (клиент+сервер, БЕЗ node).
 *
 * Выделено из либы инбокса (заказ 2026-12-03 «редактирование метки у уже
 * загруженных карточек»): карточке в браузере нужен пересорт и нормализация
 * слота/батча СРАЗУ после сохранения — без перезагрузки страницы; серверной
 * либе нужны те же функции под мета-замком. Один источник — этот модуль;
 * server-либа (inbox.ts) реэкспортирует всё наружу, её публичный API не
 * изменился.
 *
 * КРИТИЧНО (граница данных): item.slot / item.tag — АВТОРСКАЯ метка и
 * привязка файла; item.identity.slot — слот, определённый ЗРЕНИЕМ.
 * Редактирование автором НЕ переписывает зрительную оценку — оба значения
 * хранятся раздельно и различимы в UI.
 */

/* ── типы журнала (перенесены из inbox.ts без изменений) ─────────────── */

export type TriageLabel = 'sfw' | 'borderline' | 'x' | 'unknown';
export type InboxStatus = 'queued' | 'ok' | 'x' | 'analyzed' | 'error';

/** Факт-рейтинг кадра по гайду Коула (docs/RATING-REPAIR-2026-11-13.md):
 *  бейдж ≠ факт — считаем то, что ВИДНО в кадре, а не что заявлено в шапке. */
export type ColeRating = 'PG-13' | 'R' | 'R+';
/** Что несёт заряд R+: A — объект-прикрытие, B — геометрия позы+камеры. */
export type ColeCorridor = 'A' | 'B' | 'A+B';

export interface InboxIdentity {
  at: string;
  rating: ColeRating | null; // факт-рейтинг по Коу
  corridor: ColeCorridor | null; // коридор, который несёт заряд
  oneMinute: boolean | null; // one-minute test (гайд Коула §3): заряд живёт без окружения
  slot: string | null; // слот, определённый ЗРЕНИЕМ (когда тега не было)
  slotBatch: string | null; // в каком батче искали слот
  slotConfidence: 'high' | 'mid' | 'low' | null;
  note: string; // одно предложение: почему такой рейтинг
}

export interface InboxFinding {
  kind: string; // анатомия | руки | глаза | вид | камера | палитра | артефакт | композиция
  where: string;
  what: string;
}

export interface InboxItem {
  id: string;
  file: string; // имя файла внутри uploads/
  origName: string;
  size: number;
  mime: string;
  uploadedAt: string;
  tag: string | null; // каноническая метка автора, напр. «T5-16 P28»
  batch: string | null; // «T5-16» — вытащено из тега
  slot: string | null; // «P28» — вытащено из тега
  preview: string | null; // имя файла внутри previews/ (для тяжёлых оригиналов)
  status: InboxStatus;
  triage: { label: TriageLabel; reason: string; at: string };
  analysis: {
    at: string;
    severity: 'clean' | 'minor' | 'major';
    findings: InboxFinding[];
    note: string;
  } | null;
  /** Рейтинг по Коу + слот зрением (заказ автора 2026-11-21: «сам, по мануалу
   *  коуля, и определял слот картинки, чтобы тебе потом было проще»). */
  identity: InboxIdentity | null;
  authorOverride: { label: 'sfw' | 'x'; at: string } | null;
}

/* ── слот-маппинг: из имени файла и свободного текста в канонический тег ── */

/** «P07», «p4», «..._P07.webp» → номер слота 1..999. */
const SLOT_P_RE = /(?:^|[^a-z0-9])P(\d{1,3})(?![a-z0-9])/iu;
/** «07 - name.webp», «04_name.png» → номер слота. */
const LEADING_NUM_RE = /^(\d{1,3})(?:[\s_.-]|$)/u;
/** «T5-18», «t5-07» → код батча. */
const BATCH_CODE_RE = /T5-(\d{1,3})/iu;

/** Гомоглифы латиницы в кириллической раскладке (живой урок T5-28, 2026-11-21:
 *  тег «Т5-28» с кириллической Т не распарсился — batch=null у всех 33
 *  файлов, имена на диске покорёжились в «5-28__…»). Нормализуем ТОЛЬКО
 *  текст для матчинга (P/Т всегда рядом с цифрой в наших паттернах) —
 *  хранимый свободный текст остаётся как ввёл автор. */
const HOMOGLYPH_T_RE = /[\u0422\u0442]/gu; // Т т (кир.) → T (лат.)
const HOMOGLYPH_P_RE = /[\u0420\u0440]/gu; // Р р (кир.) → P (лат.)

export function normalizeHomoglyphs(s: string): string {
  return s.replace(HOMOGLYPH_T_RE, 'T').replace(HOMOGLYPH_P_RE, 'P');
}
/** «СЛОТ 12» — после гомоглиф-нормализации хвостовая Т может стать латинской. */
const SLOT_WORD_RE = /^(?:СЛО[ТT]\s*)?\d{1,3}$/iu;

function pad2(n: number): string {
  return n < 10 ? `0${n}` : String(n);
}

/** Слот из имени файла: «P07.webp», «t5-18 p7.png», «07 - name.webp» → «P07». */
export function parseSlotFromName(name: string): string | null {
  const norm = normalizeHomoglyphs(name);
  const m = SLOT_P_RE.exec(norm) ?? LEADING_NUM_RE.exec(norm);
  if (!m) return null;
  const n = Number.parseInt(m[1], 10);
  if (!Number.isInteger(n) || n < 1 || n > 999) return null;
  return `P${pad2(n)}`;
}

/** Батч из имени файла: «T5-18_07.webp» → «T5-18»; «Т5-18» (кир. Т) — тоже. */
export function parseBatchFromName(name: string): string | null {
  const m = BATCH_CODE_RE.exec(normalizeHomoglyphs(name));
  if (!m) return null;
  return `T5-${m[1]}`;
}

export interface CanonicalTag {
  tag: string | null; // канонический вид: «T5-18 P07» / «P07» / «T5-18» / свободный текст
  batch: string | null;
  slot: string | null;
}

/** Свободный текст тега → канонический { tag, batch, slot }.
 *  Гомоглифы «Т5-28»/«Р07» читаются как латиница — канонический вывод
 *  всегда латиница, свободный текст хранится как ввён. */
export function normalizeTag(raw: string | null | undefined): CanonicalTag {
  const text = (raw ?? '').trim().slice(0, 40);
  if (!text) return { tag: null, batch: null, slot: null };
  const norm = normalizeHomoglyphs(text).toUpperCase();
  const batchM = BATCH_CODE_RE.exec(norm);
  const batch = batchM ? `T5-${batchM[1]}` : null;
  const slotM = SLOT_P_RE.exec(norm);
  let slot: string | null = null;
  if (slotM) {
    const n = Number.parseInt(slotM[1], 10);
    if (Number.isInteger(n) && n >= 1 && n <= 999) slot = `P${pad2(n)}`;
  } else if (SLOT_WORD_RE.test(norm)) {
    const n = Number.parseInt(text.replace(/\D+/gu, ''), 10);
    if (Number.isInteger(n) && n >= 1 && n <= 999) slot = `P${pad2(n)}`;
  }
  if (batch || slot) {
    return { tag: [batch, slot].filter(Boolean).join(' '), batch, slot };
  }
  return { tag: text, batch: null, slot: null }; // свободная метка без слота
}

/** Порядок карточек: батч ↓ (по номеру, не строке — T5-9 < T5-10), слот ↑, внутри — новее выше. */
function slotNum(item: Pick<InboxItem, 'slot'>): number {
  const m = /P(\d{1,3})/iu.exec(item.slot ?? '');
  return m ? Number.parseInt(m[1], 10) : 9999;
}

function batchNum(item: Pick<InboxItem, 'batch'>): number {
  const m = /T5-(\d{1,3})/iu.exec(item.batch ?? '');
  return m ? Number.parseInt(m[1], 10) : 0;
}

export function sortItems(items: InboxItem[]): InboxItem[] {
  return [...items].sort((a, b) => {
    const hasA = a.batch ? 1 : 0;
    const hasB = b.batch ? 1 : 0;
    if (hasA !== hasB) return hasA ? -1 : 1; // без тега — в конец
    const na = batchNum(a);
    const nb = batchNum(b);
    if (na !== nb) return nb - na; // T5-18 выше T5-17, T5-100 выше T5-99
    const sa = slotNum(a);
    const sb = slotNum(b);
    if (sa !== sb) return sa - sb;
    return (b.uploadedAt ?? '').localeCompare(a.uploadedAt ?? '');
  });
}

/* ── редактирование метки УЖЕ загруженной карточки (заказ 2026-12-03) ──── */

/** Патч метки: ключ присутствует — поле выставляется; «» = явная очистка
 *  (пустой слот остаётся пустым); ключа нет — поле не трогаем.
 *  tag — полная метка одним полем («T5-39 P07» → батч T5-39 + слот P07);
 *  slot/batch — точечные правки (нормализация: «P7»/«7» → «P07»). */
export interface ItemEditPatch {
  tag?: string;
  slot?: string;
  batch?: string;
}

export type EditOutcome =
  | { ok: true; items: InboxItem[]; item: InboxItem }
  | { ok: false; status: 400 | 404; error: string };

/** Слот для точечной правки: «P7»/«p07»/«7»/«07»/«слот 7» → «P07»;
 *  «» → null (автор явно очистил). Мусор/вне диапазона — ошибка 400. */
export function normalizeSlotEdit(raw: string): { slot: string | null } | { error: string } {
  const text = normalizeHomoglyphs(String(raw ?? '')).trim().toUpperCase();
  if (!text) return { slot: null }; // явная очистка — пусто остаётся пустым
  const m =
    /^P\s*(\d{1,3})$/u.exec(text) ??
    /^(\d{1,3})$/u.exec(text) ??
    /^СЛО[ТT]\s*(\d{1,3})$/u.exec(text) ??
    SLOT_P_RE.exec(` ${text}`);
  if (!m) {
    return { error: `слот «${text.slice(0, 20)}» не читается — жди P01…P999 или число 1–999` };
  }
  const n = Number.parseInt(m[1], 10);
  if (!Number.isInteger(n) || n < 1 || n > 999) {
    return { error: `слот ${n} вне диапазона P01–P999` };
  }
  return { slot: `P${pad2(n)}` };
}

/** Батч для точечной правки: «T5-39»/«t5 39»/«Т5-39»/«39» → «T5-39»;
 *  «» → null (отвязать батч). Мусор/вне диапазона — ошибка 400. */
export function normalizeBatchEdit(raw: string): { batch: string | null } | { error: string } {
  const text = normalizeHomoglyphs(String(raw ?? '')).trim().toUpperCase();
  if (!text) return { batch: null }; // явная очистка
  const m = /^T5[-\s]?(\d{1,3})$/u.exec(text) ?? /^(\d{1,3})$/u.exec(text);
  if (!m) {
    return { error: `батч «${text.slice(0, 20)}» не читается — жди T5-39 или число 39` };
  }
  const n = Number.parseInt(m[1], 10);
  if (!Number.isInteger(n) || n < 1 || n > 999) {
    return { error: `батч ${n} вне диапазона T5-1…T5-999` };
  }
  return { batch: `T5-${n}` };
}

/** Применить патч метки к журналу (ЧИСТАЯ функция — иммутабельно, без диска).
 *  Граница данных соблюдена: identity.slot (зрение) не переписывается;
 *  triage/analysis/status не затрагиваются. Вызовивший гоняет это под
 *  withMetaLock поверх свежего readMeta — конкурентные правки не затирают
 *  друг друга (merge по id, не по позиции). */
export function applyItemEdit(items: InboxItem[], id: string, patch: ItemEditPatch): EditOutcome {
  const idx = items.findIndex((i) => i.id === id);
  if (idx < 0) return { ok: false, status: 404, error: `карточка ${id} в журнале не найдена` };
  const base = items[idx];

  let batch = base.batch ?? null;
  let slot = base.slot ?? null;
  // свободный текст метки живёт только пока нет ни батча, ни слота
  let freeText: string | null = base.tag && !base.batch && !base.slot ? base.tag : null;

  if (typeof patch.tag === 'string') {
    const norm = normalizeTag(patch.tag);
    batch = norm.batch;
    slot = norm.slot;
    freeText = batch || slot ? null : norm.tag;
  }
  if (typeof patch.slot === 'string') {
    const r = normalizeSlotEdit(patch.slot);
    if ('error' in r) return { ok: false, status: 400, error: r.error };
    slot = r.slot;
    if (slot) freeText = null;
  }
  if (typeof patch.batch === 'string') {
    const r = normalizeBatchEdit(patch.batch);
    if ('error' in r) return { ok: false, status: 400, error: r.error };
    batch = r.batch;
    if (batch) freeText = null;
  }

  // канонический вид: батч+слот (если хоть один есть), иначе свободный текст
  const tag = batch || slot ? [batch, slot].filter(Boolean).join(' ') : freeText;

  const item: InboxItem = { ...base, tag, batch, slot };
  const next = items.slice();
  next[idx] = item;
  return { ok: true, items: next, item };
}

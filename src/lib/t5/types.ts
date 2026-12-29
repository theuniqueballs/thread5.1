/**
 * THREAD 5 — типы, которые живут по обе стороны API.
 * Файл клиентски-безопасный: никаких node-импортов.
 */

export interface BatchListItem {
  slug: string;
  file: string;
  theme: string | null;
  title: string;
  slotCount: number;
  expCount: number;
  ocCount: number;
  ratingSpread: Record<string, number>;
  verdictCount: number;
  mtime: string;
}

export interface StoredVerdict {
  file: string;
  slug: string;
  createdAt: string;
  text: string;
}

/* ── FORGE: конвейер ботов Yodayo Tavern (дорожка картинок в thread5) ── */

/** слаг бота = имя папки bot-forge/bots/B-NN-slug (B-02 не существует — пропущен) */
export const FORGE_BOT_SLUG_RE = /^B-\d{2}-[A-Za-z0-9][A-Za-z0-9-]{0,40}$/u;

export interface ForgeOrder {
  /** слот thread5 на полке special/ («SO-22») */
  t5: string;
  /** FORGE-номер заказа («SO-14») */
  forge: string;
  order: string;
  note: string | null;
}

export interface ForgeBotTracks {
  /** сколько SO-доков лежит в папке бота (FORGE-сторона) */
  forgeSo: number;
  /** Image Editor-пачка есть (editor/IE-*.md) */
  ie: boolean;
  /** MOTION-док есть (motion/MOTION-*.md) */
  motion: boolean;
  /** превью-рендеров в renders/ */
  renders: number;
}

export interface ForgeBot {
  /** «B-08» */
  code: string;
  /** «B-08-sable» (папка) */
  slug: string;
  nickname: string | null;
  /** публичное имя карточки с эмодзи-крючком */
  name: string | null;
  /** live | draft | prototype */
  status: string | null;
  version: string | null;
  rating: string | null;
  pov: string | null;
  categories: string[];
  mtime: string;
  tracks: ForgeBotTracks;
  /** синк в thread5: заказы бота на полке special/ (specs/forge-bridge.json) */
  orders: ForgeOrder[];
}

export type T5DocGroup = 'memory' | 'ars';

export interface T5DocMeta {
  name: string;
  title: string;
  hint: string;
  group: T5DocGroup;
}

/**
 * main = полный кабинет автора: крафт-доки + ЛИЧНОЕ (вкус, живой лист, OC-канон, корпус).
 * friend-pass: личные доки вычищены в самой ветке (файлы), а список там ужат — у друга
 * свой кабинет. Здесь (main) ничего не ужинаем.
 * Группы: 'memory' — доки памяти; 'ars' — АРС · ПЛАНЕТЫ (сеансы конвейера).
 */
export const T5_DOCS: T5DocMeta[] = [
  // ── FLASH KNOWLEDGE PACK (ветка flash/5.1) ──
  { name: 'FLASH-PRIMER', title: 'FLASH-ПРАЙМЕР', hint: 'что такое Flash и как собирать батчи: 21/3/9, POS, цикл', group: 'memory' },
  { name: 'LAWS', title: 'ЗАКОНЫ', hint: 'лёгкие законы FLASH: взрослые, drawable, R+ концепт', group: 'memory' },
  { name: 'RATING-KNOWLEDGE', title: 'РЕЙТИНГИ', hint: 'гигантский аудит: лестница, 10 семейств R+, рендер-законы, доказательства', group: 'memory' },
  { name: 'CREATIVE-PLAYBOOK', title: 'КРЕАТИВ', hint: 'жанры VOLT/NICHE/EXQUISITE, тема, разнообразие, композиция', group: 'memory' },
  { name: 'OC-CANON', title: 'OC-КАНОН', hint: 'карточки персонажей: Miyu/Sol/Sue/Yui + ростер 32', group: 'memory' },
  { name: 'NEG-BASE', title: 'NEG-БАЗА', hint: 'компактные негативы: флооры, грды механик, грды канона', group: 'memory' },
  { name: 'CALIBRATION-LAB', title: 'КАЛИБР-ЛАБ', hint: 'тетрадь калибровки: статусы, наблюдения автора, журнал', group: 'memory' },
  { name: 'RATING-RUBRIC', title: 'РЕЙТИНГ-РУБРИКА', hint: 'положительные критерии R/R+ и self-review перед рендером', group: 'memory' },
  { name: 'FLASH-KNOWLEDGE-MAP', title: 'КАРТА ЗНАНИЙ', hint: 'где лежат данные, кто их читает, как доходят до промпта', group: 'memory' },
  { name: 'OC-AUDIT-32', title: 'OC-АУДИТ 32/32', hint: 'машинный аудит персонажей: покрытие канона, локов, рас', group: 'memory' },
  { name: 'FLASH-NIGHTLY-CRONS', title: 'НОЧНЫЕ КРОНЫ', hint: 'архитектура трёх ночных стадий: research/build/QA', group: 'memory' },
  { name: 'FLASH-REFINE-REPORT', title: 'ОТЧЁТ РЕФАЙНА', hint: 'что сделано, что проверено, открытые решения автора', group: 'memory' },
  { name: 'REFERENCE-FORMAT', title: 'РЕФЕРЕНС', hint: 'батчи Грега: происхождение, что берём/что нельзя', group: 'memory' },
  { name: 'ORACLE', title: 'ОРАКУЛ', hint: 'оракул V1: как читать подсказки', group: 'memory' },
  // ── перенесённые доки знаний V1 ──
  { name: 'ARS-NOVEAU', title: 'ARS NOVEAU', hint: 'раскрытие темы: истории до тегов', group: 'memory' },
  { name: 'COMPOSITION-MANUAL', title: 'КОМПОЗИЦИЯ', hint: 'ручник композиции V1', group: 'memory' },
  { name: 'JUICE-MANUAL', title: 'СОЧНОСТЬ', hint: 'ручник сочности/эччи-подачи V1', group: 'memory' },
  { name: 'RENDER-TROUBLES', title: 'ТРАВМЫ РЕНДЕРА', hint: 'каталог проблем T4 → лечение', group: 'memory' },
  { name: 'RENDERER_FACTS', title: 'ФИЗИКА РЕНДЕРА', hint: 'что рисует и что мертво', group: 'memory' },
  { name: 'NICHE', title: 'НИША', hint: 'доктрина жанра чуда', group: 'memory' },
  { name: 'TASTE', title: 'ВКУС', hint: '28 законов вкуса автора', group: 'memory' },
  { name: 'LIVING-NOTES', title: 'ЖИВОЙ ЛИСТ', hint: 'квитанции вердиктов: решения автора', group: 'memory' },
  { name: 'SPECIAL-ROSTER', title: 'РОСТЕР ГОСТЕЙ', hint: 'чужие персонажи Special Orders: канон-раны под рукой', group: 'memory' },
  { name: 'OC-BODY-ARCHIVE', title: 'АРХИВ ТЕЛ', hint: 'личный архив тел OC', group: 'memory' },
  { name: 'GOLDEN-CORPUS', title: 'КОРПУС', hint: 'золотой корпус пар POS/NEG', group: 'memory' },
  { name: 'README', title: 'ПЕТЛЯ', hint: 'как работает Flash', group: 'memory' },
  // ── реестры данных (specs, вербатим-JSON через SPEC_DOCS) ──
  { name: 'PALETTES', title: 'ПАЛИТРЫ', hint: '335 палитр: id, цвета, light_type, sd_fragment для POS', group: 'memory' },
  { name: 'POSES', title: 'ПОЗЫ', hint: '586 PL-карт: sd, категория, risk, preferred_cams, коридор', group: 'memory' },
  { name: 'CARRIERS', title: 'НОСИТЕЛИ', hint: '462 носителя 14 классов: carrier-фразы для POS', group: 'memory' },
  { name: 'RATING-TECHNIQUES', title: 'R+ ТЕХНИКИ V1', hint: '166 тег-карт V1 (история) + законы автора', group: 'memory' },
  { name: 'SPECIES', title: 'ВИДЫ · SPECIES', hint: '74 вида (кины): R-код, статус, анатомия pos_tags, clarifiers, хуки гардероба и света', group: 'memory' },
  // ── FACELOCK ADDENDUM (2026-12-27): навигация Memory — реестр и контрольная серия ──
  // (whitelist/SPEC_DOCS были, кнопок сайдбара не было — находка PHASE A)
  { name: 'FACELOCK', title: 'FACELOCK', hint: 'реестр лица: lite-строка по умолчанию, полный реестр (Core, 5 современных профилей, 25 акцентов), археология старого слоя', group: 'memory' },
  { name: 'FACELOCK-CONTROL', title: 'FACELOCK-КОНТРОЛЬ', hint: 'матрицы A/B контрольной серии: copy-ready POS/NEG, лист оценки, журнал рендеров', group: 'memory' },
  // ── ef6766f (2026-12-26): авторская ретроспектива B01/B02 — файл был, навигации не было ──
  { name: 'FLASH-B01-B02-RETROSPECTIVE', title: 'РЕТРОСПЕКТИВА B01/B02', hint: 'авторские вердикты, сравнение батчей, разбор 11 R+, уроки для следующего батча', group: 'memory' },
  // ── NOAH FLASH RECOVERY (2026-12-29): сводка внедрения + два снимка замера ──
  { name: 'FLASH-NOAH-AUDIT', title: 'NOAH-АУДИТ', hint: 'сводка восстановления: FaceLock Lite v1.2.0, рейтинги, MAIN/EXP, что внедрено и что нет', group: 'memory' },
  { name: 'FLASH-B05-POSTMORTEM', title: 'ПОСТМОРТЕМ B05', hint: 'почему MAIN однороден, а EXP сработал: замеры, двигатели, что чинить в планировании', group: 'memory' },
  { name: 'FLASH-RATING-AUDIT', title: 'АУДИТ РЕЙТИНГОВ', hint: 'карта рейтингового знания: механики R+, статусы доказательности, устаревшее, разрывы', group: 'memory' },
];

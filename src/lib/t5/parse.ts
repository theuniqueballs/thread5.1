/**
 * THREAD 5 — парсер батча. Единственный источник правды формата.
 * Читает batches/*.md (RAW+ / данбуру-формат), отдаёт типизированную структуру
 * для прилавка и API. Чистая функция: никакой fs, никакой node — можно звать
 * откуда угодно.
 */

export interface T5Slot {
  id: string; // "P01"
  position: number; // 1
  slug: string; // "lua-storm-obsidian"
  rawMeta: string; // "OC · Sol · R+ · PL163 · P52_MEIJI_DUSK"
  genre: string | null; // "OC" | "NICHE" | "VOLT" | "EXQUISITE" | "EXP"
  experimental: boolean; // ⚗ в шапке
  character: string | null; // имя OC / раса / "Guest: Имя" (гость мейн-слота)
  species: string | null; // "R17 Jellyfish-kin" — мета-токен вида (планирование Species)
  face: string | null; // "FACE:soft+tareme" — мета-токен лица (FaceLock, ADDENDUM 2026-12-27)
  guest: string | null; // "Nicole Demara" — гость из «Guest: Имя» (Guest System, 2026-12-03)
  rating: string | null; // "PG-13" | "R" | "R+" | "X"
  pose: string | null; // "PL163"
  yCard: string | null; // "Y14" — Y-first (camera.json 1.13.0 y_assembly)
  corridor: string | null; // "A" | "B" | "A+B" — коридор заявки (В31)
  channel: string | null; // полная строка Channel: (канал доставки)
  palette: string | null; // "P52_MEIJI_DUSK"
  expLetter: string | null; // "α" для EXP
  expHalf: string | null; // "A" | "B"
  thesis: string | null;
  canon: string | null;
  spine: string | null;
  stack: string | null; // "CR-W02 + CR-S17 + CR-E07 + CR-I16"
  stackIds: string[]; // ["CR-W02", ...]
  pos: string; // чистый текст тегов
  neg: string;
}

export interface T5Act {
  title: string; // "ACT I — DISCOVERY"
  slots: T5Slot[];
}

export interface T5Batch {
  slug: string; // "T5-01"
  title: string; // полный H1
  theme: string | null; // из кавычек H1
  format: string | null; // "(RAW+ / данбуру-формат)" из H1
  arc: string; // арка-проза между H1 и ТЕМА-СЛОВА
  themeWords: string[];
  movement: string | null; // ДВИЖОК (одноразовый)
  genreLegend: string | null; // ЖАНРЫ
  structure: string | null; // СТРУКТУРА
  protocol: string | null; // RENDER PROTOCOL
  acts: T5Act[];
  slots: T5Slot[]; // плоско, в порядке файла
  raw: string;
}

/** батч без полного текста: API отдаёт raw только по ?raw=1 */
export type T5BatchBody = Omit<T5Batch, 'raw'>;

// ⚗-метка может стоять ПОСЛЕ закрывающей скобки («…P153_…) ⚗») — такие слоты
// раньше выпадали из прилавка целиком (урок T5-11: 29 вместо 33). Терпим
// любой хвост без скобок после меты: жадный (.+) берёт ДО последней «)».
// FLASH-режим (FLASH-B01, 2026-12-25): IDs вида F01-01…F01-33 — группа 2;
// позиция слота — хвост после дефиса. T5-грамматика P\d{1,3} не тронута.
const SLOT_RE = /^(?:(P\d{1,3})|(F\d{2}-\d{2}))\s*[—–-]\s*(\S[^(]*?)\s*\((.+)\)\s*[^()]*$/u;
const FIELD_RE = /^(THESIS|Canon|Spine|Stack|POS|NEG):(.*)$/u;
/** поля тела вне FIELD_RE: THESIS-многострочность обязана останавливаться
 * на них, иначе «Corridor:»/«Channel:» после THESIS молча уезжают в тезис */
const BODY_FIELD_RE = /^(Corridor|Channel|Y-card):/u;
const ACT_TITLE_RE = /^(ACT\s+[IVX]+[^\n]*|EXP\s+OVERLAY[^\n]*)$/u;
const RATING_RE = /^(SFW|PG-13|R\+|R|X|XXX)$/u;
const POSE_RE = /^PL\d{1,3}$/u;
const PALETTE_RE = /^P\d{1,3}_.+$/u;
const GENRE_RE = /^(OC|NICHE|VOLT|EXQUISITE|EXP)$/u;
/** Corridor: A|B|A+B|— ; «A + B»/дефисы нормализуются (контракт gates.py v1.16.0) */
const CORRIDOR_BODY_RE = /^Corridor:\s*(A\s*\+\s*B|A\+B|A|B|—|–|-)\s*$/u;

function isActDelimiter(line: string): boolean {
  const t = line.trim();
  return t.length >= 10 && /^═+$/u.test(t);
}

/** Делитель-строка с текстом между пробегами ═ («═══ EXP-ОВЕРЛЕЙ (P25–P33) ═══»,
 *  «═══ КОНЕЦ СЛОТОВ ═══») — граница секции, НЕ контент поля. Урок T5-31:
 *  такая строка не матчилась ни делителем (текст между ═), ни заголовком акта
 *  (нет префикса ACT/EXP OVERLAY) и молча приклеивалась к NEG последнего слота
 *  перед секцией — кнопка NEG копировала мусор: «═══ EXP-ОВЕРЛЕЙ (P25–P33) ═══»
 *  в P24 T5-31 (ласт слот мейна), весь футер батча в P33 T5-20…T5-30
 *  («КОНЕЦ СЛОТОВ» + хвосты квитанций). Возвращает '' для чистого делителя,
 *  текст заголовка для именованного, null — не делитель. */
function dividerTitle(line: string | undefined): string | null {
  if (!line) return null;
  if (!/═{3,}/u.test(line)) return null;
  return line.replace(/═{3,}/gu, ' ').trim();
}

function isActTitle(lines: string[], i: number): boolean {
  const t = lines[i].trim();
  if (t.length === 0) return false;
  if (ACT_TITLE_RE.test(t)) return true;
  // общая форма: заголовок секции, зажатый между двумя разделителями ══
  // (покрывает OC BLOCK, ACT*, EXP OVERLAY и любые будущие секции)
  return isActDelimiter(lines[i - 1] ?? '') && isActDelimiter(lines[i + 1] ?? '');
}

interface SlotHeader {
  genre: string | null;
  experimental: boolean;
  character: string | null;
  guest: string | null;
  rating: string | null;
  pose: string | null;
  yCard: string | null;
  palette: string | null;
  species: string | null;
  face: string | null;
}

/** Guest System (заказ AFTER HOURS 2026-12-03): «Guest: Имя» в именной
 * позиции слота — отдельный тип происхождения персонажа мейн-слота.
 * character остаётся полной строкой (для отображения), guest — чистое имя. */
const GUEST_DECL_RE = /^Guest:\s*(.+?)\s*$/iu;
/** Species (кины) в планировании: мета-токен вида «R17 Jellyfish-kin» или
 * короткий «R17». Распознаётся ПОСЛЕ жанра/рейтинга/позы/Y-карты/палитры —
 * «R»-рейтинг и «PL/Y/P…» не пересекаются: у вида сразу R-код с цифрой.
 * Проверка токена против реестра — tools/preflight.py (species), не здесь. */
const SPECIES_RE = /^(?:R\d{1,3}|BAN-\d{2})(?:\s+\S.*)?$/u;

/** FaceLock (ADDENDUM «ANIME FACE CONSISTENCY / FACELOCK» + ADDENDUM 2,
 * 2026-12-27): мета-токен лица слота — FACE:core | FACE:soft | FACE:elegant |
 * FACE:sharp | FACE:mature | FACE:dreamy | FACE:lite | FACE:off; акценты после
 * «+» (≤2, в lite-режиме ≤1 — проверяет tools/facelock.py):
 * FACE:soft+tareme, FACE:core+sanpaku+long-eyelashes. Распознаётся ПОСЛЕ
 * жанра/рейтинга/позы/Y-карты/палитры/вида — префикс FACE: ни с чем не
 * пересекается. Проверка токена против реестра data/facelock.json —
 * tools/preflight.py (facelock), не здесь. */
const FACELOCK_RE = /^FACE:(off|[a-z-]+(?:\+[a-z-]+){0,2})$/u;

export function parseSlotHeader(rawMeta: string): SlotHeader {
  const parts = rawMeta.split('·').map((p) => p.trim()).filter(Boolean);
  const experimental = parts.some((p) => p.includes('⚗'));
  let genre: string | null = null;
  let character: string | null = null;
  let rating: string | null = null;
  let pose: string | null = null;
  let yCard: string | null = null;
  let palette: string | null = null;
  let species: string | null = null;
  let face: string | null = null;

  for (const part of parts) {
    const clean = part.replace(/⚗/gu, '').trim();
    if (genre === null && GENRE_RE.test(clean)) {
      genre = clean;
      continue;
    }
    if (rating === null && RATING_RE.test(clean)) {
      rating = clean;
      continue;
    }
    if (pose === null && POSE_RE.test(clean)) {
      pose = clean;
      continue;
    }
    // Y-first (camera.json 1.13.0): карта Y## в шапке слота рядом с PL.
    // 2026-11-20: {1,3} — серия дошла до Y521 (camera 1.16.0); {1,2} резал
    // трёхзначные id до Y51 — чип подтягивал ЧУЖУЮ карту и копировал не то
    // вплетение (урок T5-26: «Y-чип прилавка резал 3-значные карты»).
    if (yCard === null && /^Y\d{1,3}$/u.test(clean)) {
      yCard = clean;
      continue;
    }
    if (palette === null && PALETTE_RE.test(clean)) {
      palette = clean;
      continue;
    }
    if (species === null && SPECIES_RE.test(clean)) {
      species = clean;
      continue;
    }
    if (face === null && FACELOCK_RE.test(clean)) {
      face = clean;
      continue;
    }
    if (character === null && clean.length > 0 && clean !== '—') character = clean;
  }

  // Guest System (2026-12-03): гостевая декларация — отдельный тип
  // происхождения; имя гостя вытаскивается из character-позиции
  let guest: string | null = null;
  if (character) {
    const gm = character.match(GUEST_DECL_RE);
    if (gm) guest = gm[1].trim();
  }

  return { genre, experimental, character, guest, rating, pose, yCard, palette, species, face };
}

function extractExpMarker(thesis: string | null): { letter: string | null; half: string | null } {
  if (!thesis) return { letter: null, half: null };
  // 2026-11-20: длинное тире в классе — «EXP α — A: …» парсилось как null
  const m = thesis.match(/^EXP\s+([α-ω])\s*[-–—]\s*([AB])\b/u);
  if (!m) return { letter: null, half: null };
  return { letter: m[1], half: m[2] };
}

function parseStackIds(stack: string | null): string[] {
  if (!stack) return [];
  return stack.match(/CR-[A-Z]{1,2}\d{1,3}/gu) ?? [];
}

export function parseBatch(raw: string): T5Batch {
  const lines = raw.split(/\r?\n/);

  // H1
  let title = '';
  let slug = '';
  let theme: string | null = null;
  let format: string | null = null;
  const titleIdx = lines.findIndex((l) => l.startsWith('# '));
  if (titleIdx >= 0) {
    title = lines[titleIdx].replace(/^#\s+/, '').trim();
    const batchM = title.match(/Batch\s+([A-Za-z0-9._-]+)/u);
    if (batchM) slug = batchM[1];
    const themeM = title.match(/[«"]([^»"]+)[»"]/u);
    if (themeM) theme = themeM[1].trim();
    const fmtM = title.match(/—\s*(БАТЧ[^\n]*|\([^\n]*\))\s*$/u);
    if (fmtM) format = fmtM[1].trim();
  }

  // мета-строки шапки + арка
  let movement: string | null = null;
  let genreLegend: string | null = null;
  let structure: string | null = null;
  let protocol: string | null = null;
  let themeWords: string[] = [];
  const arcLines: string[] = [];

  let metaSeen = false;
  for (let i = titleIdx + 1; i < lines.length; i++) {
    const line = lines[i];
    if (isActDelimiter(line) || dividerTitle(line) !== null) break;
    const t = line.trim();
    if (t.startsWith('ТЕМА-СЛОВА')) {
      themeWords = t
        .replace(/^ТЕМА-СЛОВА[^:]*:/u, '')
        .trim()
        .split(/[,;]\s*/u)
        .map((w) => w.trim())
        .filter(Boolean);
      metaSeen = true;
      continue;
    }
    if (t.startsWith('ДВИЖОК')) {
      movement = t.replace(/^ДВИЖОК[^:]*:/u, '').trim();
      metaSeen = true;
      continue;
    }
    if (t.startsWith('ЖАНРЫ')) {
      genreLegend = t.replace(/^ЖАНРЫ[^:]*:/u, '').trim();
      metaSeen = true;
      continue;
    }
    if (t.startsWith('СТРУКТУРА')) {
      structure = t.replace(/^СТРУКТУРА[^:]*:/u, '').trim();
      metaSeen = true;
      continue;
    }
    if (t.startsWith('RENDER PROTOCOL')) {
      protocol = t.replace(/^RENDER PROTOCOL[^:]*:/u, '').trim();
      metaSeen = true;
      continue;
    }
    // арка — проза до первой мета-строки
    if (!metaSeen && t.length > 0) arcLines.push(line);
  }
  const arc = arcLines.join('\n').trim();

  // слоты
  const slots: T5Slot[] = [];
  const acts: T5Act[] = [];
  let currentAct: T5Act | null = null;
  let current: T5Slot | null = null;
  let currentField: 'pos' | 'neg' | null = null;

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const t = line.trim();

    if (isActDelimiter(line)) {
      currentField = null;
      continue;
    }
    // делитель с текстом («═══ EXP-ОВЕРЛЕЙ (P25–P33) ═══») — граница секции;
    // именованный делитель создаёт акт (урок T5-31: раньше строка глоталась
    // в NEG последнего слота секции — мусор в кнопке NEG)
    const divTitle = dividerTitle(line);
    if (divTitle !== null) {
      currentField = null;
      if (divTitle !== '') {
        currentAct = { title: divTitle, slots: [] };
        acts.push(currentAct);
      }
      continue;
    }
    if (isActTitle(lines, i)) {
      currentField = null;
      currentAct = { title: t, slots: [] };
      acts.push(currentAct);
      continue;
    }

    const slotM = t.match(SLOT_RE);
    if (slotM) {
      currentField = null;
      const pId = slotM[1]; // "P01" (T5-батчи)
      const fId = slotM[2]; // "F01-01" (FLASH-батчи)
      const id = pId ?? fId;
      const position = pId
        ? Number.parseInt(pId.slice(1), 10)
        : Number.parseInt((fId ?? '').split('-')[1] ?? '0', 10);
      const header = parseSlotHeader(slotM[4].trim());
      // ⚗ может стоять и за скобкой — как gates.py (Slot.mark смотрит всю
      // строку шапки, не только скобки; паритет прилавка и печи, 2026-11-20)
      const experimental = header.experimental || /⚗/u.test(t);
      current = {
        id,
        position,
        slug: slotM[3].trim(),
        rawMeta: slotM[4].trim(),
        thesis: null,
        canon: null,
        spine: null,
        stack: null,
        stackIds: [],
        pos: '',
        neg: '',
        ...header,
        experimental,
        corridor: null,
        channel: null,
        expLetter: null,
        expHalf: null,
      };
      slots.push(current);
      if (currentAct) currentAct.slots.push(current);
      continue;
    }

    if (!current) continue;

    // Y-first (camera.json 1.13.0): поле Y-card: в теле слота — как Corridor:/Channel:
    // 2026-11-20: {1,3} + якорь конца слова — иначе «Y-card: Y513» парсилось
    // как Y51 (жадные 2 цифры без границы) и чип копировал чужое вплетение.
    const yCardM = t.match(/^Y-card:\s*(Y\d{1,3})\b/u);
    if (yCardM) {
      current.yCard = yCardM[1];
      continue;
    }
    // коридор заявки (В31): Corridor: A|B|A+B|—; «A + B»/дефисы нормализуем
    const corrM = t.match(CORRIDOR_BODY_RE);
    if (corrM) {
      const raw = corrM[1].replace(/\s+/gu, '');
      current.corridor = ['—', '–', '-'].includes(raw) ? null : raw;
      continue;
    }
    // канал доставки: полная строка Channel: до конца строки
    const chanM = t.match(/^Channel:\s*(.+)$/u);
    if (chanM) {
      current.channel = chanM[1].trim();
      continue;
    }

    const fieldM = t.match(FIELD_RE);
    if (fieldM) {
      const key = fieldM[1];
      const rest = fieldM[2].trim();
      currentField = null;
      if (key === 'THESIS') {
        // THESIS может быть многострочным; на поля тела (Corridor:/Channel:/
        // Y-card:) обязан останавливаться — иначе они молча уезжают в тезис
        let thesisText = rest;
        let j = i + 1;
        while (j < lines.length) {
          const rawLine = lines[j];
          const nt = rawLine.trim();
          if (nt === '') {
            let k = j + 1;
            while (k < lines.length && lines[k].trim() === '') k++;
            const ahead = (lines[k] ?? '').trim();
            if (FIELD_RE.test(ahead) || BODY_FIELD_RE.test(ahead) || SLOT_RE.test(ahead) || isActTitle(lines, k) || dividerTitle(lines[k]) !== null) {
              j = k;
              break;
            }
            j = k;
            continue;
          }
          if (FIELD_RE.test(nt) || BODY_FIELD_RE.test(nt) || SLOT_RE.test(nt) || isActTitle(lines, j) || dividerTitle(rawLine) !== null) break;
          thesisText += `\n${nt}`;
          j++;
        }
        i = j - 1;
        current.thesis = thesisText.trim() || null;
        const exp = extractExpMarker(current.thesis);
        current.expLetter = exp.letter;
        current.expHalf = exp.half;
        continue;
      }
      if (key === 'Canon') {
        current.canon = rest || null;
        continue;
      }
      if (key === 'Spine') {
        current.spine = rest || null;
        continue;
      }
      if (key === 'Stack') {
        current.stack = rest || null;
        current.stackIds = parseStackIds(current.stack);
        continue;
      }
      if (key === 'POS') {
        currentField = 'pos';
        // контент на строке метки тоже забираем (защита от «POS: теги»)
        if (rest) current.pos += (current.pos ? ' ' : '') + rest;
        continue;
      }
      if (key === 'NEG') {
        currentField = 'neg';
        if (rest) current.neg += (current.neg ? ' ' : '') + rest;
        continue;
      }
    }

    if (currentField && t.length > 0) {
      // POS/NEG по канону — строго одна строка: переносы исходника это
      // перенос-обёртка длинной строки, склеиваем пробелом (урок копировалки:
      // автор дважды ловил из буфера столбик тегов вместо одной строки).
      if (currentField === 'pos') current.pos += (current.pos ? ' ' : '') + t;
      else current.neg += (current.neg ? ' ' : '') + t;
    }
  }

  // нормализация: схлопываем любые внутренние пробельные последовательности
  // (двойные пробелы ломают POS/NEG так же, как переносы)
  for (const s of slots) {
    s.pos = s.pos.replace(/\s+/gu, ' ').trim();
    s.neg = s.neg.replace(/\s+/gu, ' ').trim();
  }

  return { slug, title, theme, format, arc, themeWords, movement, genreLegend, structure, protocol, acts, slots, raw };
}

/**
 * tests/flash/parser.test.ts — парсер батчей FLASH (бриф REFINE §5.3).
 * Все партии полки: ровно 33 слота, IDs P01–P33 ровно по одному, жанры/рейтинги/
 * THESIS/POS/NEG парсятся. Проверяется реальный parseBatch — как прилавок.
 */
import { describe, expect, test } from 'bun:test';
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { parseBatch } from '../../src/lib/t5/parse';

const ROOT = join(import.meta.dir, '..', '..');
const BATCHES_DIR = join(ROOT, 'batches');
const RATINGS = ['SFW', 'PG-13', 'R', 'R+', 'X', 'XXX'];
const GENRES = ['OC', 'NICHE', 'VOLT', 'EXQUISITE', 'EXP'];

const files = readdirSync(BATCHES_DIR)
  .filter((f) => f.startsWith('T5-') && f.endsWith('.md') && !f.includes('.gate-report.'));

const flashFiles = readdirSync(BATCHES_DIR)
  .filter((f) => f.startsWith('FLASH-') && f.endsWith('.md') && !f.includes('.gate-report.') && !f.includes('PROVENANCE')
    // sidecar-эксперимент (бриф FLASH-B07 §7): вне FLASH-BNN-грамматики,
    // проверяется отдельным describe ниже — узкое исключение по точному имени
    && f !== 'FLASH-B07-TSUBAKI35-22.md');

describe('parser: грамматика 3 OC + 21 MAIN + 9 EXP', () => {
  for (const f of files) {
    test(`${f}: 33 слота, уникальные IDs 01–33, полные поля`, () => {
      const raw = readFileSync(join(BATCHES_DIR, f), 'utf8');
      const b = parseBatch(raw);
      expect(b.slug.length).toBeGreaterThan(0);
      expect(b.slots.length).toBe(33);
      // IDs ровно P01..P33, по одному
      expect(new Set(b.slots.map((s) => s.id)).size).toBe(33);
      expect(b.slots.map((s) => s.position)).toEqual(Array.from({ length: 33 }, (_, i) => i + 1));
      // грамматика
      const oc = b.slots.filter((s) => s.position <= 3);
      const main = b.slots.filter((s) => s.position > 3 && s.position <= 24);
      const exp = b.slots.filter((s) => s.position > 24);
      expect(oc.length).toBe(3);
      expect(main.length).toBe(21);
      expect(exp.length).toBe(9);
      expect(oc.every((s) => s.genre === 'OC')).toBe(true);
      // у каждого слота: жанр, рейтинг, THESIS, непустые POS/NEG
      for (const s of b.slots) {
        expect(GENRES).toContain(s.genre);
        expect(RATINGS).toContain(s.rating);
        expect(s.thesis && s.thesis.length > 0).toBe(true);
        expect(s.pos.length).toBeGreaterThan(20);
        expect(s.neg.length).toBeGreaterThan(10);
      }
      // OC-слоты: персонаж из канона (имя не null)
      for (const s of oc) {
        expect(s.character).not.toBeNull();
      }
    });
  }
});

describe('parser: нормализация POS/NEG', () => {
  test('переносы строк склеиваются в одну строку без двойных пробелов', () => {
    const raw = [
      '# Batch T5-TEST: «test» — БАТЧ',
      '═══',
      'P01 — test-slug (OC · Miyu · R+)',
      'THESIS: тестовая строка',
      'POS: 1girl, solo, test tag one,',
      'test tag two',
      'NEG: child, loli,',
      'underage',
      '',
    ].join('\n');
    const b = parseBatch(raw);
    expect(b.slots[0].pos).toBe('1girl, solo, test tag one, test tag two');
    expect(b.slots[0].neg).toBe('child, loli, underage');
    expect(b.slots[0].pos.includes('\n')).toBe(false);
  });
});

/**
 * FLASH-грамматика (обобщение 2026-12-26): 3 OC + 21 MAIN + 9 EXP = 33,
 * IDs <PREFIX>-01…<PREFIX>-33 — PREFIX выводится из имени файла
 * (FLASH-B01→F01, FLASH-B02→F02, … FLASH-BNN→FNN), F01-грамматика не сломана.
 * OC-промпты без общего тега adult woman; темы OC — per-batch реестр OC_THEMES.
 * EXP: активные R+ пробы + X-блок Грега с меткой [EXP:X · …] в тезисе;
 * граница X-блока — per-batch GREG_START (B01/B02: 28…33 — 6 слотов; B03:
 * 31…33 — 3 резерва, активных EXP 25…30 — шесть, задача автора 2026-12-27).
 */
describe('parser: FLASH-грамматика 3 OC + 21 MAIN + 9 EXP = 33', () => {
  const OC_THEMES: Record<string, string[]> = {
    'FLASH-B01.md': ['Sweet Spot', 'Moth to a Flame', 'Lip Service'],
    'FLASH-B02.md': ['Brain Drain', 'Dopamine Hit', 'Vanishing Point'],
    'FLASH-B03.md': ['Ninety-Second Window', 'Feedback Loop', 'Property Seal'],
    'FLASH-B04.md': ['Cyberpsychosis', 'Angel in Chains', 'Dirty Bitch'],
    'FLASH-B05.md': ['BROKEN HALO', 'MAINTENANCE', 'PRETTY UGLY'],
    // B06 DEUS EX MACHINA: темы автора для OC-тройки Sue/Sol/Nix
    'FLASH-B06.md': ['Baka! Hentai!', 'Wonders of Her', 'Alt-Girl Dirty Bitch'],
    // B07 GOBLIN'S FEAST: темы брифа для предложенной тройки Zia/Doe/Una
    // (кастинг — до одобрения автора; темы обязаны читаться в THESIS)
    'FLASH-B07.md': ['Cyberpsychosis', 'Caught / Tentacles', 'Wrong Moment'],
    // B08 ROOT ACCESS: отдельные темы автора для OC-троики (предложение Илона,
    // состав ждёт утверждения автора; темы обязаны читаться в THESIS;
    // ROOT ACCESS на OC-слоты не наследуется — глава 1 аудита)
    'FLASH-B08.md': ['Wild Card', 'Glass Cannon', 'Backseat Driver'],
  };
  // первый слот X-блока Грега в батче (позиция 25+NN)
  const GREG_START: Record<string, number> = {
    'FLASH-B01.md': 28,
    'FLASH-B02.md': 28,
    'FLASH-B03.md': 31,
    'FLASH-B04.md': 31,
    'FLASH-B05.md': 31,
  };
  // Батчи без блока Грега: весь EXP — активные слоты Илона (B06 — бриф
  // автора: «Грег не участвует в этом батче»; B07 — бриф FLASH-B07, тот же
  // режим); рейтинги EXP варьируются, у каждого EXP-слота — метка [EXP:…]
  const NO_GREG = new Set(['FLASH-B06.md', 'FLASH-B07.md', 'FLASH-B08.md']);
  const flashBatchFiles = flashFiles.filter((f) => /^FLASH-B\d+\.md$/.test(f));

  test('FLASH-полка: каждый FLASH-файл — батч вида FLASH-BNN (prefix извлекаем)', () => {
    expect(flashFiles.filter((f) => !/^FLASH-B\d+\.md$/.test(f))).toEqual([]);
  });

  for (const f of flashBatchFiles) {
    const prefix = `F${f.match(/^FLASH-B(\d+)\.md$/)![1]}`;
    test(`${f}: 33 слота, IDs ${prefix}-01…${prefix}-33, Greg X block ${prefix}-28…${prefix}-33, adult-woman=0 в OC`, () => {
      const raw = readFileSync(join(BATCHES_DIR, f), 'utf8');
      const b = parseBatch(raw);
      expect(b.slug.length).toBeGreaterThan(0);
      expect(b.slug).toMatch(/^FLASH-/);
      expect(/FLASH/i.test(b.title)).toBe(true);
      expect(b.slots.length).toBe(33);
      expect(new Set(b.slots.map((s) => s.id)).size).toBe(33);
      expect(b.slots.map((s) => s.id)).toEqual(
        Array.from({ length: 33 }, (_, i) => `${prefix}-${String(i + 1).padStart(2, '0')}`)
      );
      expect(b.slots.map((s) => s.position)).toEqual(Array.from({ length: 33 }, (_, i) => i + 1));
      const oc = b.slots.filter((s) => s.position <= 3);
      const main = b.slots.filter((s) => s.position > 3 && s.position <= 24);
      const exp = b.slots.filter((s) => s.position > 24);
      expect(oc.length).toBe(3);
      expect(main.length).toBe(21);
      expect(exp.length).toBe(9);
      expect(oc.every((s) => s.genre === 'OC')).toBe(true);
      // темы OC — per-batch реестр (новый батч обязан объявить свои темы),
      // по одной теме на OC-слот, три разных персонажа
      const themes = OC_THEMES[f];
      expect(themes).toBeDefined();
      themes!.forEach((theme, i) => {
        expect(oc[i].thesis ?? '').toContain(theme);
      });
      expect(new Set(oc.map((s) => s.character)).size).toBe(3);
      // OC-промпты без общего тега adult woman
      for (const s of oc) expect(/adult woman/i.test(s.pos)).toBe(false);
      // у каждого слота: жанр, рейтинг, THESIS, непустые POS/NEG
      for (const s of b.slots) {
        expect(GENRES).toContain(s.genre!);
        expect(RATINGS).toContain(s.rating!);
        expect(s.thesis && s.thesis.length > 0).toBe(true);
        expect(s.pos.length).toBeGreaterThan(20);
        expect(s.neg.length).toBeGreaterThan(10);
      }
      // EXP: активные R+ пробы; хвост позиций — X-блок/резерв Грега
      const gregStart = GREG_START[f] ?? 28;
      if (NO_GREG.has(f)) {
        // без Грега: все 9 EXP — слоты Илона с экспериментальными метками,
        // рейтинги дышат (R+/R/PG-13/SFW — B06: 25…27 дерзкие эччи,
        // 28…33 quality-tag исследование)
        expect(exp.length).toBe(9);
        for (const s of exp) expect(s.thesis ?? '').toContain('[EXP:');
      } else {
      const gregBlock = exp.filter((s) => s.position >= gregStart);
      const activeExp = exp.filter((s) => s.position < gregStart);
      expect(activeExp.length).toBe(gregStart - 25);
      expect(gregBlock.length).toBe(34 - gregStart);
      for (const s of activeExp) expect(s.rating).toBe('R+');
      for (const s of gregBlock) {
        // Грег-блок: X-слоты с меткой [EXP:X; B05 добавил легальный R+
        // (mannequin-wires) с меткой [EXP:R+ — обе метки обязательны
        if (s.rating === 'X') {
          expect(s.thesis ?? '').toContain('[EXP:X');
        } else {
          expect(s.rating).toBe('R+');
          expect(s.thesis ?? '').toContain('[EXP:R+');
        }
      }
      }
    });
  }
});

describe('parser: FLASH-B07 sidecar TSUBAKI 3.5 BENCH — 22 независимые генерации вне грамматики 33', () => {
  // пересборка sidecar (указание автора 2027-01-02): 22 независимые темы,
  // один слот = один законченный промпт; НИКАКИХ жанровых/рейтинговых меток
  // (sidecar не маркируется как production EXP·SFW); store.ts подбирает файл
  // префиксом FLASH-, парсер понимает P-идентификаторы; узкое исключение по
  // точному имени в flashFiles выше
  const SIDECAR = 'FLASH-B07-TSUBAKI35-22.md';

  test(`${SIDECAR}: существует на полке, ровно 22 слота P01…P22, без жанров/рейтингов`, () => {
    const raw = readFileSync(join(BATCHES_DIR, SIDECAR), 'utf8');
    const b = parseBatch(raw);
    expect(b.slug).toBe('FLASH-B07-TSUBAKI35-22');
    expect(b.slots.length).toBe(22);
    expect(b.slots.map((s) => s.id)).toEqual(
      Array.from({ length: 22 }, (_, i) => `P${String(i + 1).padStart(2, '0')}`)
    );
    expect(b.slots.map((s) => s.position)).toEqual(Array.from({ length: 22 }, (_, i) => i + 1));
    const ids = new Set(b.slots.map((s) => s.id));
    expect(ids.size).toBe(22);
    for (const s of b.slots) {
      // sidecar — не production-слоты: жанровых и рейтинговых меток НЕТ
      expect(GENRES).not.toContain(s.genre);
      expect(RATINGS).not.toContain(s.rating!);
      expect(s.thesis && s.thesis.length > 0).toBe(true);
      // POS — естественный язык, не пустой; NEG — служебная empty-by-protocol строка
      expect(s.pos.length).toBeGreaterThan(20);
      expect(s.neg).toContain('Negative Prompt');
      expect(s.face).toBeNull();
      expect(s.species).toBeNull();
      // мета-токен «sidecar» парсер читает в character — это и есть маркер
      // «не production-слот» на полке (жанр/рейтинг при этом пусты)
      expect(s.character).toBe('sidecar');
    }
    // уникальность тем: ни один slug не повторяется
    const slugs = b.slots.map((s) => s.slug);
    expect(new Set(slugs).size).toBe(22);
    // копирование POS корректно: чистый однострочный текст без переносов и двойных пробелов
    for (const s of b.slots) {
      expect(s.pos.includes('\n')).toBe(false);
      expect(/\s\s/.test(s.pos)).toBe(false);
    }
  });
});

describe('parser: Species (кины) — мета-токен вида в шапке слота', () => {
  // Species RESTORATION (2026-12-27): вид — возможный параметр концепции
  // слота; токен «R17 Jellyfish-kin»/«R17» в мете распознаётся как species,
  // не протекает в character/rating. Проверка реестра — preflight (python).
  const FIXTURE = `# THREAD 5.1 FLASH — Batch FLASH-TEST: «SPECIES DEMO» — БАТЧ (данбуру-формат · Flash UI pack · FLASH)

P01 — jelly-cove-drift (VOLT · R · R17 Jellyfish-kin)
THESIS: медуза-кин в бухте: капюшон несёт палитру сквозь себя
POS: 1girl, solo, translucent bell-hood at the crown, tide pool, anime style, detailed
NEG: low quality

P02 — dullahan-shelf-read (NICHE · R · R43)
THESIS: дуллахан ставит голову на полку ради угла обзора
POS: 1girl, solo, headless body walking, library shelf, anime style, detailed
NEG: low quality

P03 — oc-canon-shadow (OC · Noxx · R+)
THESIS: канон OC без плановой расы — токена нет
POS: 1girl, solo, pale glowing face, corridor, anime style, detailed
NEG: low quality

P04 — plain-human (VOLT · PG-13)
THESIS: human/plain — штатный случай без вида
POS: 1girl, solo, rooftop, anime style, detailed
NEG: low quality
`;

  const b = parseBatch(FIXTURE);

  test('токен «R17 Jellyfish-kin» → species, жанр/рейтинг не съедены, character чист', () => {
    const s = b.slots[0];
    expect(s.species).toBe('R17 Jellyfish-kin');
    expect(s.genre).toBe('VOLT');
    expect(s.rating).toBe('R');
    expect(s.character).toBeNull();
  });

  test('короткий токен «R43» тоже распознаётся', () => {
    expect(b.slots[1].species).toBe('R43');
    expect(b.slots[1].genre).toBe('NICHE');
    expect(b.slots[1].character).toBeNull();
  });

  test('OC-слот без токена: species null, имя персонажа на месте', () => {
    const s = b.slots[2];
    expect(s.species).toBeNull();
    expect(s.character).toBe('Noxx');
    expect(s.genre).toBe('OC');
    expect(s.rating).toBe('R+');
  });

  test('human/plain-слот: species null (вид не обязателен)', () => {
    expect(b.slots[3].species).toBeNull();
    expect(b.slots[3].genre).toBe('VOLT');
    expect(b.slots[3].rating).toBe('PG-13');
  });

  test('BAN-код — тоже видовой токен (ловится UI, запрещается preflight)', () => {
    const banned = parseBatch(FIXTURE.replace('R17 Jellyfish-kin', 'BAN-01 Dwarves'));
    expect(banned.slots[0].species).toBe('BAN-01 Dwarves');
  });

  test('реальная полка: B01/B02/T5 без видовых токенов, B03 несёт ровно 3, B04 несёт ровно 3', () => {
    // Species RESTORATION (2026-12-27): вид — легальный параметр концепции;
    // B03 WETWARE использует R17/R43/R67; B04 ENDLESS VOID — R46/R15/R44;
    // B05: ремонтный пакет автора 2026-12-29 распустил пару фарфоровых
    // кинцуги — осталась одна видовая карта F05-04 (R15 Porcelain-doll),
    // F05-05 стала независимой human-картой; исторические полки чисты
    const SPECIES_SLOTS: Record<string, number> = { 'FLASH-B03.md': 3, 'FLASH-B04.md': 3, 'FLASH-B05.md': 1, 'FLASH-B06.md': 2, 'FLASH-B07.md': 2 };
    for (const f of [...files, ...flashFiles]) {
      const batch = parseBatch(readFileSync(join(BATCHES_DIR, f), 'utf8'));
      const expected = SPECIES_SLOTS[f] ?? 0;
      const withSpecies = batch.slots.filter((s) => s.species !== null);
      expect(withSpecies.length).toBe(expected);
      for (const s of withSpecies) expect(s.species).toMatch(/^R\d{2} \S/);
    }
  });
});

describe('parser: FaceLock — мета-токен лица в шапке слота (ADDENDUM 2026-12-27)', () => {
  // FACE-токен FACE:core|soft|elegant|sharp|mature|dreamy|off + акценты после
  // «+» (≤2); распознаётся как face, не протекает в character/rating/species.
  // Проверка реестра — preflight (python), здесь — грамматика парсера.
  const FIXTURE = `# THREAD 5.1 FLASH — Batch FLASH-TEST: «FACELOCK DEMO» — БАТЧ (данбуру-формат · Flash UI pack · FLASH)

P01 — soft-window-tea (VOLT · R · FACE:soft)
THESIS: мягкая геометрия лица у окна
POS: 1girl, solo, stylized 2D anime face, tareme, small nose, small mouth, café window, anime style, detailed
NEG: low quality, 3d face, realistic facial structure, tsurime

P02 — sharp-alley-glance (NICHE · R · FACE:sharp)
THESIS: острая геометрия лица в переулке
POS: 1girl, solo, stylized 2D anime face, tsurime, narrowed eyes, sharp jawline, night alley, anime style, detailed
NEG: low quality, 3d face, realistic facial structure, tareme

P03 — core-baseline (VOLT · R · FACE:core+sanpaku)
THESIS: базовый Core с одним акцентом
POS: 1girl, solo, stylized 2D anime face, sanpaku, rooftop, anime style, detailed
NEG: low quality, 3d face, realistic facial structure

P04 — oc-canon-face (OC · Hana · R+)
THESIS: канон OC без face-токена — лицо несёт канон VERBATIM
POS: 1girl, solo, long wavy pale ash-blonde hair, wine-red eyes, candy shop, anime style, detailed
NEG: low quality

P05 — off-experiment (EXP · R · FACE:off)
THESIS: слой отключён для контрольного теста
POS: 1girl, solo, studio backdrop, anime style, detailed
NEG: low quality
`;

  const b = parseBatch(FIXTURE);

  test('токен «FACE:soft» → face, жанр/рейтинг/character не съедены', () => {
    const s = b.slots[0];
    expect(s.face).toBe('FACE:soft');
    expect(s.genre).toBe('VOLT');
    expect(s.rating).toBe('R');
    expect(s.character).toBeNull();
    expect(s.species).toBeNull();
  });

  test('FACE:sharp тоже распознаётся (токен целиком, с акцентами)', () => {
    expect(b.slots[1].face).toBe('FACE:sharp');
    expect(b.slots[1].genre).toBe('NICHE');
  });

  test('акценты в токене сохраняются дословно (FACE:core+sanpaku)', () => {
    expect(b.slots[2].face).toBe('FACE:core+sanpaku');
    expect(b.slots[2].rating).toBe('R');
  });

  test('OC-слот без токена: face null, имя персонажа на месте', () => {
    const s = b.slots[3];
    expect(s.face).toBeNull();
    expect(s.character).toBe('Hana');
    expect(s.genre).toBe('OC');
    expect(s.rating).toBe('R+');
  });

  test('FACE:off — тоже face-токен (экспериментальное отключение)', () => {
    expect(b.slots[4].face).toBe('FACE:off');
    expect(b.slots[4].genre).toBe('EXP');
  });

  test('FACE-токен и видовой токен живут в одной шапке; B01/B02/T5 без FACE, B03 несёт 21 (вкл. off)', () => {
    const mixed = parseBatch(FIXTURE.replace('P01 — soft-window-tea (VOLT · R · FACE:soft)', 'P01 — soft-window-tea (VOLT · R · R17 Jellyfish-kin · FACE:soft)'));
    expect(mixed.slots[0].species).toBe('R17 Jellyfish-kin');
    expect(mixed.slots[0].face).toBe('FACE:soft');
    // FaceLock ADDENDUM: слоты без токена — штатно; B03 — первый батч с face-слоем.
    // Парсер видит 21 (20 активных FACE + FACE:off — тоже face-токен);
    // python-side facelock.batch_scan считает активные отдельно (20+off 1).
    // B04 ENDLESS VOID: 22 активных + 1 off = 23 (v1.1.0 структурные акценты).
    const FACE_SLOTS: Record<string, number> = { 'FLASH-B03.md': 21, 'FLASH-B04.md': 23, 'FLASH-B05.md': 24, 'FLASH-B06.md': 30, 'FLASH-B07.md': 30, 'FLASH-B08.md': 30 };
    for (const f of [...files, ...flashFiles]) {
      const batch = parseBatch(readFileSync(join(BATCHES_DIR, f), 'utf8'));
      const expected = FACE_SLOTS[f] ?? 0;
      const withFace = batch.slots.filter((s) => s.face !== null);
      expect(withFace.length).toBe(expected);
      for (const s of withFace) expect(s.face).toMatch(/^FACE:(off|[a-z-]+(?:\+[a-z-]+){0,2})$/);
    }
  });
});

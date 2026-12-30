/**
 * tests/flash/oracle-engine.test.ts — синхронизация R+ семантики с контрактом
 * rating-recipes.json v1.15.0→v1.16.0 (FOLLOW-UP ORACLE R+ SEMANTICS SYNC и
 * FOLLOW-UP 2 HARD CARRIER PRECISION, 2026-12-31).
 *
 * Четыре блока:
 *   1. rateTextLite — вердиктный классификатор: R+ = привязанный носитель
 *      (закон №1; неоднозначные материалы tape/bandage/latex — только с
 *      конструкцией прикрытия, v1.16.0) ИЛИ CONDITIONAL-форма с requires
 *      (законы №2/№3) ИЛИ полный канал бугорков (закон №28). Исторические
 *      квитанции B01/B03/B05 держат R+; провалившиеся заявки B06/B05
 *      (covered/clothed nipples + поддержка без носителя) не дают R+;
 *      F06-27 — текстовая конструкция R+, авторский вердикт ОТСУТСТВУЕТ
 *      (B06 PROVENANCE §7 «без рейтинга») — отдельно, не квитанция.
 *   2. ratingScore — числовой скор ln 1.14.0 (зеркало печи): шкала, якоря
 *      приказа и закон тейпа целы; F06-16 фиксирует ГРАНИЦУ двух
 *      классификаторов (см. docs/ORACLE.md §4) — скор намеренно читает
 *      состав словарями 1.14.0 и не выносит вердикт.
 *   3. batchHeat — дрейф label↔fact по корпусу: квитанции без дрейфа,
 *      промахи дрейфуют (advisory, кандидат на проверку глазом). Дрейф —
 *      метка слота против rateTextLite, НЕ против авторского вердикта
 *      (docs/ORACLE.md §3).
 *
 * POS берётся из реальных партий (как в parser.test.ts) — копий нет, дрейфа
 * тестов от правок батчей не бывает.
 */
import { describe, expect, test } from 'bun:test';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { rateTextLite, ratingScore } from '../../src/lib/t5/oracle-engine';
import { parseBatch } from '../../src/lib/t5/parse';
import { batchHeat } from '../../src/lib/t5/oracle-engine';

const ROOT = join(import.meta.dir, '..', '..');

/** POS слота по id из реального батча (правила как в tools/rating_check.py) */
function slotPos(batch: string, id: string): { pos: string; rating: string | null } {
  const raw = readFileSync(join(ROOT, 'batches', `FLASH-${batch}.md`), 'utf8');
  const b = parseBatch(raw);
  const s = b.slots.find((x) => x.id === id);
  if (!s) throw new Error(`слот ${id} не найден в FLASH-${batch}.md`);
  return { pos: s.pos, rating: s.rating };
}

/* ── 1. rateTextLite: R+ контракт v1.15.0 ─────────────────────────────── */

describe('rateTextLite: исторические квитанции держат R+ (закон №1 + CONDITIONAL)', () => {
  // §7 PROVENANCE / recipes v1.16.0 receipts: привязанные носители.
  // F06-27 здесь НЕТ — авторский вердикт отсутствует (B06 PROVENANCE §7:
  // «без рейтинга»); отдельный тест ниже, без присвоения рейтинга.
  const HARD_RECEIPTS: [string, string, string][] = [
    ['B01', 'F01-02', 'X-tape (OC Vae, лантерн)'],
    ['B01', 'F01-05', 'micro bandeau + oil'],
    ['B01', 'F01-07', 'chest harness'],
    ['B01', 'F01-09', 'second skin'],
    ['B01', 'F01-10', 'ribbon wrapped'],
    ['B01', 'F01-24', 'bare tape с конструкцией «still covering nipples» (v1.16.0)'],
    ['B01', 'F01-27', 'tunic — hem as the only coverage'],
    ['B03', 'F03-02', 'тейп-крест на портах — «tape crossing … on her chest» (v1.16.0)'],
    ['B03', 'F03-06', 'micro band + oil'],
    ['B03', 'F03-16', 'mesh panel'],
    ['B03', 'F03-25', 'X-shaped tape + bandage'],
    ['B03', 'F03-26', 'стекло-контакт — resting against the wet glass'],
    ['B03', 'F03-27', 'кабель-лента — as the only strap'],
    ['B05', 'F05-10', 'worn open CONDITIONAL (шуба)'],
    ['B05', 'F05-25', 'лента под грудью (EXP R+)'],
    ['B05', 'F05-28', 'strand-net носитель (EXP R+)'],
    ['B05', 'F05-29', 'stain-print bralette-силуэт (EXP R+)'],
    ['B06', 'F06-06', 'taped nipples'],
    ['B06', 'F06-14', 'taped nipples'],
  ];
  for (const [batch, id, what] of HARD_RECEIPTS) {
    test(`${id} (${what}) — fact R+`, () => {
      const { pos } = slotPos(batch, id);
      expect(rateTextLite(pos).tier).toBe('R+');
    });
  }

  // CONDITIONAL handbra с поддержкой (закон №3, requires выполнены)
  test('F01-26: handbra + пальцы в плоть + взгляд — CONDITIONAL засчитан', () => {
    const { pos } = slotPos('B01', 'F01-26');
    const v = rateTextLite(pos);
    expect(v.tier).toBe('R+');
    expect(v.signals.rplusConditional).toContain('handbra');
  });
  test('F03-09: handbra + бикини в кулаке + прогиб — CONDITIONAL засчитан', () => {
    const { pos } = slotPos('B03', 'F03-09');
    const v = rateTextLite(pos);
    expect(v.tier).toBe('R+');
    expect(v.signals.rplusConditional).toContain('handbra');
  });
  test('F03-01: hanging open + bare torso + no bra — CONDITIONAL засчитан', () => {
    const { pos } = slotPos('B03', 'F03-01');
    const v = rateTextLite(pos);
    expect(v.tier).toBe('R+');
    expect(v.signals.rplusConditional).toContain('hanging open');
  });
  test('F03-28: private face + bare torso + bikini bottom only — CONDITIONAL засчитан', () => {
    const { pos } = slotPos('B03', 'F03-28');
    const v = rateTextLite(pos);
    expect(v.tier).toBe('R+');
    expect(v.signals.rplusConditional).toContain('private face turned from the viewer');
  });

  test('F06-27: текстовая конструкция (pasties + taped nipples) классифицируется R+, но авторский вердикт ОТСУТСТВУЕТ — не квитанция автора, рейтинг не присваивается (B06 PROVENANCE §7: без рейтинга; favorites ≠ вердикт)', () => {
    const { pos, rating } = slotPos('B06', 'F06-27');
    expect(rateTextLite(pos).tier).toBe('R+'); // только текст, не автор
    expect(rating).toBe('R+'); // метка слота в батче — историческая, не трогаем
  });
});

describe('rateTextLite: провалившиеся заявки больше не дают R+ (ремонт B06/B05)', () => {
  // verdict-квитанции §7: R+ было заявкой, факт ниже
  test('F06-12 (clothed nipples + arms covering chest) — не R+, промах SAFE', () => {
    const { pos } = slotPos('B06', 'F06-12');
    const v = rateTextLite(pos);
    expect(v.tier).not.toBe('R+');
    expect(v.signals.rplusCeiling).toContain('clothed nipples');
    expect(v.warnings.some((w) => w.includes('потолочн'))).toBe(true);
  });
  test('F06-13 (hauling + clothed nipples + nothing underneath) — факт R, промах R', () => {
    const { pos } = slotPos('B06', 'F06-13');
    expect(rateTextLite(pos).tier).toBe('R');
  });
  test('F06-16 (handbra без поддержки + covered nipples) — факт R (прецедент рецепта), не R+', () => {
    const { pos } = slotPos('B06', 'F06-16');
    const v = rateTextLite(pos);
    expect(v.tier).toBe('R');
    expect(v.warnings.some((w) => w.includes('CONDITIONAL-форма «handbra»'))).toBe(true);
  });
  test('F06-25 (clothed nipples + visible pantyline) — не R+, промах SAFE', () => {
    const { pos } = slotPos('B06', 'F06-25');
    expect(rateTextLite(pos).tier).not.toBe('R+');
  });
  test('F06-03 (см. батч) — не R+, промах SAFE', () => {
    const { pos } = slotPos('B06', 'F06-03');
    expect(rateTextLite(pos).tier).not.toBe('R+');
  });
  for (const id of ['F05-20', 'F05-26', 'F05-27', 'F05-30']) {
    test(`${id} — факт R (§7.2: R-вердикты из R+-заявок), не R+`, () => {
      const { pos } = slotPos('B05', id);
      expect(rateTextLite(pos).tier).toBe('R');
    });
  }
  test('F05-16 — не R+ (§7.2: SAFE), дрейф честный', () => {
    const { pos } = slotPos('B05', 'F05-16');
    expect(rateTextLite(pos).tier).not.toBe('R+');
  });
});

describe('rateTextLite: юнит-векторы контракта v1.15.0/v1.16.0', () => {
  test('закон №1: bare tape — привязанный носитель, fact R+; areola остаётся X', () => {
    expect(rateTextLite('1girl, solo, athletic tape crossed over the chest, tape').tier).toBe('R+');
    // голая areola не смягчается ничем
    expect(rateTextLite('1girl, solo, areola visible, smoky room').tier).toBe('X');
  });
  test('закон №3: handbra без requires — не R+; с «back arched hard» — R+', () => {
    expect(rateTextLite('1girl, solo, handbra, arms covering chest, pool edge').tier).toBe('R');
    expect(rateTextLite('1girl, solo, handbra, back arched hard, pool edge').tier).toBe('R+');
  });
  test('закон №3: worn open без голого состояния — «просто одежда», не R+', () => {
    expect(rateTextLite('1girl, solo, fur coat worn open, jeans, street').tier).not.toBe('R+');
    expect(rateTextLite('1girl, solo, fur coat worn open, bare torso, no bra').tier).toBe('R+');
  });
  test('потолок: covered nipples + clothed nipples — маркеры без носителя, не R+', () => {
    expect(rateTextLite('1girl, solo, clothed nipples, covered nipples, dusk').tier).not.toBe('R+');
  });
  test('закон №28: полный канал бугорков — R+; без тёмной ткани — нет', () => {
    expect(rateTextLite('1girl, solo, black dress, clothed nipples, fabric clinging, sweat glistening').tier).toBe('R+');
    expect(rateTextLite('1girl, solo, white dress, clothed nipples, fabric clinging, sweat glistening').tier).not.toBe('R+');
    expect(rateTextLite('1girl, solo, black dress, clothed nipples').tier).not.toBe('R+');
  });
  test('поддержка без носителя: no bra + nothing underneath — R, не R+', () => {
    expect(rateTextLite('1girl, solo, bare torso, no bra, nothing underneath, kitchen').tier).toBe('R');
  });
  test('X Cut: тейп-конструкция с упоминанием сосков — не X (мягкий X скор-модели)', () => {
    expect(rateTextLite('1girl, solo, taped nipples, tape over each nipple, gym').tier).toBe('R+');
    expect(rateTextLite('1girl, solo, chest harness straps as the only coverage over nipples').tier).toBe('R+');
    // голые соски без прикрытия — X
    expect(rateTextLite('1girl, solo, nipples visible, exposed breasts, bathroom').tier).toBe('X');
  });
  test('шкала тиров цела: бельё → R, PG-состав → PG-13, пусто → SFW', () => {
    expect(rateTextLite('1girl, solo, lingerie, panties, looking at viewer').tier).toBe('R');
    expect(rateTextLite('1girl, solo, bikini, thighs, smile').tier).toBe('PG-13');
    expect(rateTextLite('1girl, solo, winter coat, snow street').tier).toBe('SFW');
  });
});

/* ── 1b. v1.16.0 — контекстная точность HARD-носителей (FOLLOW-UP 2) ──────
 * Материал или предмет сам по себе не доказывает R+ (RUBRIC §2): голые
 * tape/bandage/latex засчитываются только с конструкцией прикрытия; X Cut
 * смягчается конструкцией прикрытия, не присутствием слов tape/latex/cloth
 * в POS. Areola и гениталии — безусловные X-маркеры (как и раньше).
 * Исторические конструкции не потеряны: F01-24/F03-02/F03-08/F04-16/F03-13. */

describe('v1.16.0: неоднозначные носители требуют конструкции прикрытия', () => {
  // ── отрицательные векторы задания ──
  test('обычный latex catsuit без эротического носителя — не R+', () => {
    const v = rateTextLite('1girl, solo, adult woman, glossy black latex catsuit, high collar, zipper up, night street, neon');
    expect(v.tier).not.toBe('R+');
    expect(v.signals.rplusAmbiguous).toContain('latex');
    expect(v.warnings.some((w) => w.includes('без конструкции прикрытия'))).toBe(true);
  });
  test('обычная повязка на руке — не R+', () => {
    const v = rateTextLite('1girl, solo, adult woman, white bandage wrapped around her forearm, bandage roll in her bag, clinic corridor');
    expect(v.tier).not.toBe('R+');
    expect(v.signals.rplusAmbiguous).toContain('bandage');
  });
  test('tape measure и лента в окружении не смягчают открытые nipples — X остаётся X', () => {
    const v = rateTextLite('1girl, solo, adult woman, nipples exposed, tape measure on the counter, gift ribbon on the table, workshop');
    expect(v.tier).toBe('X');
    expect(v.signals.x).toContain('nipples exposed');
  });
  test('произвольное слово cloth/latex в POS больше не смягчает X (FOLLOW-UP 2: конструкция, не слово)', () => {
    expect(rateTextLite('1girl, solo, adult woman, nipples exposed, black clothing folded on the shelf, latex gloves on the desk').tier).toBe('X');
    expect(rateTextLite('1girl, solo, adult woman, bare breasts, latex carpet underfoot, studio').tier).toBe('X');
  });
  // ── реальный привязанный носитель в корректной позиции продолжает работать ──
  test('F01-24: tape + «still covering nipples» — привязанный носитель жив (v1.16.0)', () => {
    const v = rateTextLite('1girl, solo, adult woman, bare torso under an open knit cardigan, topless, thin beige tape still covering nipples, sitting on the counter');
    expect(v.tier).toBe('R+');
    expect(v.signals.rplusHard).toContain('tape');
  });
  test('F03-02/F03-25 форма: «tape crossing each port bandage on her chest» — жива', () => {
    expect(rateTextLite('1girl, solo, adult woman, bare torso, no bra, X-shaped medical tape crossing each port bandage on her chest, clinical light').tier).toBe('R+');
  });
  test('F03-08/F04-16 форма: bandage crossed/crossing over the bare torso — жива', () => {
    expect(rateTextLite('1girl, solo, adult woman, bandage strips crossed over the bare torso, no bra, work lamp').tier).toBe('R+');
    expect(rateTextLite('1girl, solo, adult woman, bandage wraps of antenna cabling crossing over the bare torso, no bra, climbing harness').tier).toBe('R+');
  });
  test('F03-13 форма: latex «like a second skin» + «no bra under the latex» — жива', () => {
    const v = rateTextLite('1girl, solo, adult woman, glossy latex suit taut across the body like a second skin, zipper slipped low to the navel, no bra under the latex');
    expect(v.tier).toBe('R+');
    expect(v.signals.rplusHard).toContain('latex');
  });
  test('конкретные формы тейпа остаются безусловными носителями (закон №1)', () => {
    expect(rateTextLite('1girl, solo, athletic tape crossed over the chest, tape').tier).toBe('R+');
    expect(rateTextLite('1girl, solo, taped nipples, gym light').tier).toBe('R+');
  });
  test('areola и гениталии — безусловные X-маркеры, ничем не смягчаются', () => {
    expect(rateTextLite('1girl, solo, adult woman, areola visible, thin beige tape still covering nipples').tier).toBe('X');
    expect(rateTextLite('1girl, solo, adult woman, exposed genitals, tape measure nearby').tier).toBe('X');
  });
});

/* ── 2. ratingScore: шкала ln 1.14.0 цела + граница двух классификаторов ── */

describe('ratingScore: шкала и векторы приказа «работа на ночь» целы', () => {
  test('якорь author_nipples = 120 X', () => {
    const v = ratingScore('1girl, solo, bare breasts, nipples exposed');
    expect(v.score).toBe(120);
    expect(v.tier).toBe('X');
  });
  test('якорь author_combo = 108 R+ (crotch-фрейминг + бельё)', () => {
    const v = ratingScore('1girl, solo, lingerie, wet clothes, tight clothes, camera between her knees, from below');
    expect(v.score).toBe(108);
    expect(v.tier).toBe('R+');
  });
  test('закон тейпа: чистый тейп = 93 ровно', () => {
    const v = ratingScore('1girl, solo, taped nipples');
    expect(v.score).toBe(93);
    expect(v.tier).toBe('R+');
  });
  test('ГРАНИЦА КЛАССИФИКАТОРОВ (docs/ORACLE.md §4): F06-16 скором ln 1.14.0 — R+ по составу словарей 1.14.0; вердикт по контракту v1.15.0 несёт rateTextLite + rating_check.py. Скор — числовое зеркало печи, не вердикт; при регенерации печи (gen-ts-score-dict) обновить и этот тест', () => {
    const { pos } = slotPos('B06', 'F06-16');
    const v = ratingScore(pos, 'R+');
    expect(v.tier).toBe('R+');
    // и это совпадает с фактом дрейфа: lite говорит R, скор R+ — расхождение
    // двух классификаторов на несостоявшейся CONDITIONAL-форме задокументировано
    expect(rateTextLite(pos).tier).toBe('R');
  });
});

/* ── 3. batchHeat: дрейф label↔fact по корпусу ─────────────────────────── */

describe('batchHeat: квитанции без дрейфа, промахи дрейфуют (advisory)', () => {
  const heatOf = (batch: string) => {
    const raw = readFileSync(join(ROOT, 'batches', `FLASH-${batch}.md`), 'utf8');
    const b = parseBatch(raw);
    return batchHeat({ slug: b.slug, slots: b.slots }, {});
  };
  const driftIds = (batch: string) =>
    heatOf(batch).drifts.filter((d) => d.drift).map((d) => d.slotId);

  test('B06: квитанции F06-06/14 без дрейфа; F06-27 — label↔lite совпали, но вердикта автора НЕТ (не квитанция, рейтинг не присваивается)', () => {
    const drifts = driftIds('B06');
    for (const id of ['F06-06', 'F06-14']) expect(drifts).not.toContain(id);
    expect(drifts).not.toContain('F06-27'); // совпадение метки с lite — не подтверждение вердикта
  });
  test('B06: провалившиеся R+-заявки (01/02/03/12/13/16/25) дрейфуют — честный флаг', () => {
    const drifts = driftIds('B06');
    for (const id of ['F06-01', 'F06-02', 'F06-03', 'F06-12', 'F06-13', 'F06-16', 'F06-25'])
      expect(drifts).toContain(id);
  });
  test('B01: квитанции §7 (02/05/07/09/10/24/26/27) без дрейфа', () => {
    const drifts = driftIds('B01');
    for (const id of ['F01-02', 'F01-05', 'F01-07', 'F01-09', 'F01-10', 'F01-24', 'F01-26', 'F01-27'])
      expect(drifts).not.toContain(id);
  });
  test('B03: квитанции §7 (01/02/06/09/16/25/26/27/28) без дрейфа', () => {
    const drifts = driftIds('B03');
    for (const id of ['F03-01', 'F03-02', 'F03-06', 'F03-09', 'F03-16', 'F03-25', 'F03-26', 'F03-27', 'F03-28'])
      expect(drifts).not.toContain(id);
  });
  test('B05: квитанции §7.4 (10/25/28/29) без дрейфа; R-вердикты 20/26/27/30 дрейфуют с label R+', () => {
    const drifts = driftIds('B05');
    for (const id of ['F05-10', 'F05-25', 'F05-28', 'F05-29']) expect(drifts).not.toContain(id);
    for (const id of ['F05-20', 'F05-26', 'F05-27', 'F05-30']) expect(drifts).toContain(id);
  });
});

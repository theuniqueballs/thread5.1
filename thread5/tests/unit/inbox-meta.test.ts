import { describe, expect, test } from 'bun:test';
import {
  applyItemEdit,
  normalizeBatchEdit,
  normalizeSlotEdit,
  sortItems,
  type InboxItem,
} from '../../src/lib/t5/inbox-meta';

/* ── редактирование метки уже загруженной карточки (заказ 2026-12-03) ── */

function fakeItem(over: Partial<InboxItem> = {}): InboxItem {
  return {
    id: 'a1b2c3d4e5f6',
    file: 'T5-39__P13__20261202192449-a1b2c3d4e5f6.webp',
    origName: 'P13.webp',
    size: 1024,
    mime: 'image/webp',
    uploadedAt: '2026-12-02T19:24:49.000Z',
    tag: 'T5-39 P13',
    batch: 'T5-39',
    slot: 'P13',
    preview: null,
    status: 'analyzed',
    triage: { label: 'sfw', reason: 'классифицировано триажем', at: '2026-12-02T19:28:00.000Z' },
    analysis: {
      at: '2026-12-02T19:40:00.000Z',
      severity: 'minor',
      findings: [{ kind: 'руки', where: 'левый край', what: 'пальцев шесть' }],
      note: 'итог',
    },
    identity: {
      at: '2026-12-02T19:40:00.000Z',
      rating: 'R',
      corridor: 'A',
      oneMinute: true,
      slot: 'P13',
      slotBatch: 'T5-39',
      slotConfidence: 'high',
      note: 'R · коридор A — по фактам кадра',
    },
    authorOverride: null,
    ...over,
  };
}

describe('нормализация полей правки', () => {
  test('«P7» → «P07»; «7» → «P07»; «p07» → «P07»; «007» → «P07»', () => {
    expect(normalizeSlotEdit('P7')).toEqual({ slot: 'P07' });
    expect(normalizeSlotEdit('7')).toEqual({ slot: 'P07' });
    expect(normalizeSlotEdit('p07')).toEqual({ slot: 'P07' });
    expect(normalizeSlotEdit('007')).toEqual({ slot: 'P07' });
  });

  test('«слот 12» и кириллические гомоглифы читаются', () => {
    expect(normalizeSlotEdit('слот 12')).toEqual({ slot: 'P12' });
    expect(normalizeSlotEdit('Р07')).toEqual({ slot: 'P07' }); // кир. Р → P
    expect(normalizeBatchEdit('Т5-39')).toEqual({ batch: 'T5-39' }); // кир. Т → T
  });

  test('пустая строка — явная очистка (null), не «не трогать»', () => {
    expect(normalizeSlotEdit('')).toEqual({ slot: null });
    expect(normalizeSlotEdit('   ')).toEqual({ slot: null });
    expect(normalizeBatchEdit('')).toEqual({ batch: null });
  });

  test('батч: «39» → «T5-39»; «t5 39» → «T5-39»; «T5-04» → «T5-4» (канон без ведущих нулей)', () => {
    expect(normalizeBatchEdit('39')).toEqual({ batch: 'T5-39' });
    expect(normalizeBatchEdit('t5 39')).toEqual({ batch: 'T5-39' });
    expect(normalizeBatchEdit('T5-04')).toEqual({ batch: 'T5-4' });
  });

  test('мусор и вне диапазона P01–P999 — ошибка 400-класса', () => {
    expect('error' in normalizeSlotEdit('P0')).toBe(true); // 0 < P01
    expect('error' in normalizeSlotEdit('P1000')).toBe(true); // > P999
    expect('error' in normalizeSlotEdit('abc')).toBe(true);
    expect('error' in normalizeSlotEdit('T5-39')).toBe(true); // батч в поле слота не читается как слот
    expect('error' in normalizeBatchEdit('T5-1000')).toBe(true);
    expect('error' in normalizeBatchEdit('batch')).toBe(true);
  });
});

describe('applyItemEdit — сохранение и границы данных', () => {
  test('точечная правка слота пересобирает метку канонически', () => {
    const out = applyItemEdit([fakeItem()], 'a1b2c3d4e5f6', { slot: 'P7' });
    expect(out.ok).toBe(true);
    if (!out.ok) return;
    expect(out.item.slot).toBe('P07');
    expect(out.item.batch).toBe('T5-39');
    expect(out.item.tag).toBe('T5-39 P07');
  });

  test('полная метка одним полем: «T5-39 P07» → батч T5-39 + слот P07', () => {
    const out = applyItemEdit([fakeItem()], 'a1b2c3d4e5f6', { tag: 'T5-38 P07' });
    expect(out.ok).toBe(true);
    if (!out.ok) return;
    expect(out.item.batch).toBe('T5-38');
    expect(out.item.slot).toBe('P07');
    expect(out.item.tag).toBe('T5-38 P07');
  });

  test('явная очистка слота сохраняется пустой, батч жив', () => {
    const out = applyItemEdit([fakeItem()], 'a1b2c3d4e5f6', { slot: '' });
    expect(out.ok).toBe(true);
    if (!out.ok) return;
    expect(out.item.slot).toBeNull();
    expect(out.item.batch).toBe('T5-39');
    expect(out.item.tag).toBe('T5-39');
  });

  test('полная очистка: оба поля пустые → карточка без метки', () => {
    const out = applyItemEdit([fakeItem()], 'a1b2c3d4e5f6', { slot: '', batch: '' });
    expect(out.ok).toBe(true);
    if (!out.ok) return;
    expect(out.item.slot).toBeNull();
    expect(out.item.batch).toBeNull();
    expect(out.item.tag).toBeNull();
  });

  test('ключа нет — поле не трогаем (не «очистить», а «оставить»)', () => {
    const out = applyItemEdit([fakeItem()], 'a1b2c3d4e5f6', { batch: 'T5-38' });
    expect(out.ok).toBe(true);
    if (!out.ok) return;
    expect(out.item.slot).toBe('P13'); // не задан — не тронут
    expect(out.item.batch).toBe('T5-38');
    expect(out.item.tag).toBe('T5-38 P13');
  });

  test('неверный слот — 400 с внятной причиной, журнал не меняется', () => {
    const items = [fakeItem()];
    const out = applyItemEdit(items, 'a1b2c3d4e5f6', { slot: 'P1000' });
    expect(out.ok).toBe(false);
    if (out.ok) return;
    expect(out.status).toBe(400);
    expect(out.error).toContain('P999');
    expect(items[0].slot).toBe('P13'); // вход не мутирован
  });

  test('нет такой карточки — 404', () => {
    const out = applyItemEdit([fakeItem()], 'deadbeef00', { slot: 'P07' });
    expect(out.ok).toBe(false);
    if (out.ok) return;
    expect(out.status).toBe(404);
  });

  test('ГРАНИЦА ДАННЫХ: слот ЗРЕНИЕМ (identity.slot) не переписывается правкой автора', () => {
    const base = fakeItem();
    const identityBefore = base.identity;
    const out = applyItemEdit([base], 'a1b2c3d4e5f6', { slot: 'P20', batch: 'T5-38' });
    expect(out.ok).toBe(true);
    if (!out.ok) return;
    expect(out.item.identity?.slot).toBe('P13'); // зрение не тронуто
    expect(out.item.identity?.slotConfidence).toBe('high');
    expect(out.item.identity?.rating).toBe('R');
    expect(out.item.slot).toBe('P20'); // авторская метка — новая
    // прочая жизнь карточки не затронута
    expect(out.item.triage.label).toBe('sfw');
    expect(out.item.status).toBe('analyzed');
    expect(out.item.analysis?.findings[0].what).toBe('пальцев шесть');
    expect(out.item.file).toBe('T5-39__P13__20261202192449-a1b2c3d4e5f6.webp');
    expect(out.item.identity).toBe(identityBefore); // тот же объект — даже вложение не пересобрано
  });

  test('свободный текст метки живёт только без батча/слота', () => {
    const free = fakeItem({ tag: 'my-cool-pic', batch: null, slot: null });
    const keep = applyItemEdit([free], free.id, { batch: 'T5-40' });
    expect(keep.ok && keep.item.tag === 'T5-40').toBe(true); // канон вытеснил свободный текст
    const still = applyItemEdit([free], free.id, {});
    expect(still.ok && still.item.tag === 'my-cool-pic').toBe(true); // ничего не трогали — жив
  });

  test('иммутабельность: входной массив и карточка не мутируются', () => {
    const base = fakeItem();
    const arr = [base];
    const out = applyItemEdit(arr, base.id, { slot: 'P07' });
    expect(out.ok).toBe(true);
    expect(arr[0].slot).toBe('P13');
    expect(arr[0]).not.toBe(out.ok ? out.item : null);
  });
});

describe('applyItemEdit — конкурентные изменения (merge по id поверх свежего чтения)', () => {
  test('две правки подряд по разным полям не затирают друг друга', () => {
    let items = [fakeItem(), fakeItem({ id: 'f6e5d4c3b2a1', slot: 'P18', tag: 'T5-39 P18' })];
    // правка 1: слот первой карточки
    const r1 = applyItemEdit(items, 'a1b2c3d4e5f6', { slot: 'P20' });
    if (!r1.ok) throw new Error('r1');
    items = r1.items; // «записали на диск», следующий читает свежее
    // правка 2 (параллельный вкладка-actor): батч второй карточки
    const r2 = applyItemEdit(items, 'f6e5d4c3b2a1', { batch: 'T5-38' });
    if (!r2.ok) throw new Error('r2');
    items = r2.items;
    const first = items.find((i) => i.id === 'a1b2c3d4e5f6');
    const second = items.find((i) => i.id === 'f6e5d4c3b2a1');
    expect(first?.slot).toBe('P20'); // первая правка жива
    expect(first?.batch).toBe('T5-39');
    expect(second?.batch).toBe('T5-38'); // вторая жива
    expect(second?.slot).toBe('P18');
  });

  test('между правками метки чужой цикл (триаж) обновил соседние поля — правка не затирает их', () => {
    let items = [fakeItem()];
    const r1 = applyItemEdit(items, 'a1b2c3d4e5f6', { slot: 'P20' });
    if (!r1.ok) throw new Error('r1');
    items = r1.items;
    // параллельный триаж переписал статус/триаж той же карточки (merge по id)
    items = items.map((i) =>
      i.id === 'a1b2c3d4e5f6'
        ? { ...i, status: 'x' as const, triage: { ...i.triage, label: 'x' as const, reason: 'контент-фильтр' } }
        : i,
    );
    const r2 = applyItemEdit(items, 'a1b2c3d4e5f6', { batch: 'T5-38' });
    if (!r2.ok) throw new Error('r2');
    const it = r2.items.find((i) => i.id === 'a1b2c3d4e5f6');
    expect(it?.slot).toBe('P20'); // первая правка жива
    expect(it?.batch).toBe('T5-38');
    expect(it?.status).toBe('x'); // чужой триаж жив
    expect(it?.triage.label).toBe('x');
  });
});

describe('sortItems после правки', () => {
  test('пересортированный журнал ставит отредактированный слот на место', () => {
    const a = fakeItem({ id: 'aaaa00000001', slot: 'P07', tag: 'T5-39 P07', uploadedAt: '2026-12-02T19:24:00.000Z' });
    const b = fakeItem({ id: 'bbbb00000002', slot: 'P13', tag: 'T5-39 P13', uploadedAt: '2026-12-02T19:25:00.000Z' });
    const r = applyItemEdit([a, b], 'bbbb00000002', { slot: 'P02' });
    if (!r.ok) throw new Error('edit');
    const sorted = sortItems(r.items);
    expect(sorted.map((i) => i.slot)).toEqual(['P02', 'P07']);
  });
});

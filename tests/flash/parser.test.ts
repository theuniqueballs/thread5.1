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

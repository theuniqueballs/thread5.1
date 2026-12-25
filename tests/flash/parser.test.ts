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
  .filter((f) => f.startsWith('FLASH-') && f.endsWith('.md') && !f.includes('.gate-report.'));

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
 * FLASH-грамматика (FLASH-B01, аддендум 2026-12-25): 3 OC + 21 MAIN + 6 EXP = 30,
 * IDs F01-01…F01-30, все EXP — целевой R+, OC-промпты без общего тега adult woman,
 * три OC-темы батча обязательны, три последних EXP — явные резервы под X-заказы Грега.
 */
describe('parser: FLASH-грамматика 3 OC + 21 MAIN + 6 EXP = 30', () => {
  const OC_THEMES = ['Sweet Spot', 'Moth to a Flame', 'Lip Service'];
  for (const f of flashFiles) {
    test(`${f}: 30 слотов, IDs F01-01…F01-30, R+ на EXP, adult-woman=0 в OC`, () => {
      const raw = readFileSync(join(BATCHES_DIR, f), 'utf8');
      const b = parseBatch(raw);
      expect(b.slug.length).toBeGreaterThan(0);
      expect(b.slug).toMatch(/^FLASH-/);
      expect(/FLASH/i.test(b.title)).toBe(true);
      expect(b.slots.length).toBe(30);
      expect(new Set(b.slots.map((s) => s.id)).size).toBe(30);
      expect(b.slots.map((s) => s.id)).toEqual(
        Array.from({ length: 30 }, (_, i) => `F01-${String(i + 1).padStart(2, '0')}`)
      );
      expect(b.slots.map((s) => s.position)).toEqual(Array.from({ length: 30 }, (_, i) => i + 1));
      const oc = b.slots.filter((s) => s.position <= 3);
      const main = b.slots.filter((s) => s.position > 3 && s.position <= 24);
      const exp = b.slots.filter((s) => s.position > 24);
      expect(oc.length).toBe(3);
      expect(main.length).toBe(21);
      expect(exp.length).toBe(6);
      expect(oc.every((s) => s.genre === 'OC')).toBe(true);
      // три заданные темы — по одной на OC-слот, три разных персонажа
      OC_THEMES.forEach((theme, i) => {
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
      // все EXP — целевой R+; последние три — явные резервы под X-заказы Грега
      for (const s of exp) expect(s.rating).toBe('R+');
      for (const s of exp.slice(-3)) expect(s.thesis ?? '').toContain('RESERVE');
    });
  }
});

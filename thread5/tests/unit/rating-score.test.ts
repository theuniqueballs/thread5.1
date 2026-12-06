/**
 * Золотые векторы rating-score 1.14.0 (реконструкция 2026-12-05).
 *
 * Два контракта:
 *  1. Словари/веса TS-зеркала (oracle-engine) == спеки (rating-recipes
 *     score_model + tiers + gates.json ratingTruth/nudeTruth/carrierTruth)
 *     — drift = красный тест (закон зеркал, docs/ORACLE.md).
 *  2. Побитовый паритет ratingScore с фикстурой oracle_vectors.json
 *     секция score (та же, что python-тест tests/python/test_rating_score.py).
 */
import { describe, expect, test } from 'bun:test';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { ratingScore, SCORE_WEIGHTS, SCORE_BANDS } from '../../src/lib/t5/oracle-engine';

const ROOT = join(import.meta.dir, '../..');
const VECTORS = JSON.parse(
  readFileSync(join(ROOT, 'tests/fixtures/oracle_vectors.json'), 'utf8'),
) as {
  score: {
    anchors: { name: string; pos: string; claim: string; score: number; tier: string; corridor: string; breakdown: { key: string; pts: number }[] }[];
    corpus: { id: string; pos: string; claim: string; score: number; tier: string; corridor: string; breakdown: { key: string; pts: number }[] }[];
  };
};

describe('rating-score 1.14.0 — зеркала весов и словарей', () => {
  test('SCORE_WEIGHTS == specs/rating-recipes.json score_model.weights', () => {
    const law = JSON.parse(readFileSync(join(ROOT, 'specs/rating-recipes.json'), 'utf8'));
    expect(SCORE_WEIGHTS).toEqual(law.score_model.weights);
  });

  test('SCORE_BANDS == score_model.bands', () => {
    const law = JSON.parse(readFileSync(join(ROOT, 'specs/rating-recipes.json'), 'utf8'));
    expect(SCORE_BANDS).toEqual(law.score_model.bands);
  });

  test('спека 1.14.0 с score_model — актуальна', () => {
    const law = JSON.parse(readFileSync(join(ROOT, 'specs/rating-recipes.json'), 'utf8'));
    expect(law.version).toBe('1.14.0');
    expect(law.score_model.anchors).toHaveLength(3);
  });
});

describe('rating-score 1.14.0 — золотые векторы', () => {
  test('якоря приказа: 120 / 108 / 93 (закон, не градиент)', () => {
    const want: Record<string, number> = {
      author_nipples: 120, author_combo: 108, author_tape: 93,
    };
    for (const a of VECTORS.score.anchors) {
      const res = ratingScore(a.pos, a.claim);
      expect(res.score).toBe(want[a.name]);
      expect(res.tier).toBe(a.tier);
      expect(res.corridor).toBe(a.corridor);
    }
  });

  test('корпус 80 якорей побитово', () => {
    for (const c of VECTORS.score.corpus) {
      const res = ratingScore(c.pos, c.claim);
      expect(res.score).toBe(c.score);
      expect(res.tier).toBe(c.tier);
      expect(res.corridor).toBe(c.corridor);
      expect(res.breakdown).toEqual(c.breakdown);
    }
  });

  test('X-оверрайд: соски без прикрытия = 120', () => {
    expect(ratingScore('1girl, solo, bare breasts, nipples exposed', 'R+').score).toBe(120);
  });

  test('мягкий X: прикрытый X-токен ≤ 119', () => {
    const res = ratingScore(
      '1girl, solo, no bra, covered nipples, see-through, wet clothes, apron', 'R+');
    expect(res.tier).not.toBe('X');
    expect(res.score).toBeLessThanOrEqual(119);
  });
});

/**
 * Юнит-тесты FORGE-дорожки прилавка (bun test) — паспорт L00 и мост.
 * FORGE запущен в пределах T5 2026-11-28: ростер ботов читается из живого
 * дерева bot-forge/, мост — из specs/forge-bridge.json. Регресс-цели:
 * (а) парсер не падает на битых паспортах (пишутся руками);
 * (б) «объявлено ≠ исполнено» больше не проходит: строка синка в мосте
 *     обязана иметь живой файл на полке special/.
 */
import { describe, expect, test } from 'bun:test';
import { isForgeBotSlug, listArchivedForgeOrders, listForgeBots, parsePassport } from '../../src/lib/t5/forge';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { T5_ROOT } from '../../src/lib/t5/store';

const SAMPLE = `# FORGE B-99 - тестовый документ

> шапка-цитата без паспорта

---

## L00 PASSPORT

\`\`\`yaml
forge: B-99
platform: yodayo-tavern
name: 🧪Test hook (you walked in)
nickname: Toster                  # комментарий писца
categories: [Drama, Roleplay, Gender: Female]
pov: both
content_rating: PG             # текст карточки
hashtags: [test, bot, originalcharacter]
images: [SO-99]
version: v0.1
status: Prototype
\`\`\`

## L01 HOOK
дальше паспорт не идёт
`;

describe('parsePassport — L00 из BOT-DOC', () => {
  test('полный паспорт: поля, комментарии срезаны, регистр статуса приведён', () => {
    const p = parsePassport(SAMPLE);
    expect(p.forge).toBe('B-99');
    expect(p.nickname).toBe('Toster');
    expect(p.name).toBe('🧪Test hook (you walked in)');
    expect(p.status).toBe('prototype');
    expect(p.version).toBe('v0.1');
    expect(p.rating).toBe('PG');
    expect(p.pov).toBe('both');
    expect(p.categories).toEqual(['Drama', 'Roleplay', 'Gender: Female']);
    expect(p.hashtags).toEqual(['test', 'bot', 'originalcharacter']);
  });

  test('битые поля не роняют парсер: сломанные хэштеги, yaml без блока, отсутствующий L00', () => {
    const broken = '## L00 PASSPORT\n\n```yaml\nnickname: Niko\nhashtags: orror, visitor, homealone]\n```\n';
    const p = parsePassport(broken);
    expect(p.nickname).toBe('Niko');
    expect(p.hashtags).toEqual(['orror', 'visitor', 'homealone']);
    const noBlock = '## L00 PASSPORT\n\nпаспорт ещё не написан\n';
    expect(parsePassport(noBlock).nickname).toBeNull();
    expect(parsePassport('# пустой документ\n').forge).toBeNull();
  });
});

describe('isForgeBotSlug — слаги папок ботов', () => {
  test('легальные и нелегальные', () => {
    expect(isForgeBotSlug('B-01-mora')).toBe(true);
    expect(isForgeBotSlug('B-08-sable')).toBe(true);
    expect(isForgeBotSlug('B-02')).toBe(false);
    expect(isForgeBotSlug('B-08-sable/../../etc')).toBe(false);
    expect(isForgeBotSlug('T5-36')).toBe(false);
    expect(isForgeBotSlug('SO-22')).toBe(false);
    expect(isForgeBotSlug('')).toBe(false);
  });
});

describe('listForgeBots — живой ростер bot-forge/bots', () => {
  test('B-02 не существует: номер пропущен, ростер его не содержит', async () => {
    const bots = await listForgeBots();
    expect(bots.length).toBeGreaterThanOrEqual(7);
    expect(bots.some((b) => b.slug === 'B-01-mora')).toBe(true);
    expect(bots.some((b) => b.slug.startsWith('B-02'))).toBe(false);
    expect(bots.some((b) => b.slug === 'B-08-sable')).toBe(true);
  });

  test('Mora live с заказом на полке; Sable несёт свежий SO-23 (запуск 2026-11-28)', async () => {
    const bots = await listForgeBots();
    const mora = bots.find((b) => b.slug === 'B-01-mora');
    expect(mora?.status).toBe('live');
    expect(mora?.orders.some((o) => o.t5 === 'SO-13')).toBe(true);
    const sable = bots.find((b) => b.slug === 'B-08-sable');
    expect(sable?.orders.some((o) => o.t5 === 'SO-23')).toBe(true);
    expect(sable?.tracks.motion).toBe(true);
  });

  test('«объявлено ≠ исполнено» закрыт: каждая строка синка указывает на живой файл полки', async () => {
    const bots = await listForgeBots();
    const archived = await listArchivedForgeOrders();
    for (const b of bots) {
      for (const o of b.orders) {
        expect(existsSync(join(T5_ROOT, 'special', `${o.t5}.md`))).toBe(true);
      }
    }
    for (const o of archived) {
      expect(existsSync(join(T5_ROOT, 'special', `${o.t5}.md`))).toBe(true);
    }
  });

  test('архивная строка моста видна отдельно (SO-14 — B-02-rook)', async () => {
    const archived = await listArchivedForgeOrders();
    expect(archived.some((o) => o.t5 === 'SO-14' && o.bot === 'B-02-rook')).toBe(true);
  });
});

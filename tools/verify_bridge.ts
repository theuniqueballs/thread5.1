/**
 * tools/verify_bridge.ts — паритет моста V2 → legacy-прилавок (bun).
 *
 * Прогоняет .runtime-ui/batches/T5-42-beta.md через НАСТОЯЩИЙ парсер
 * прилавка (thread5/src/lib/t5/parse.ts — тот же код, что крутит витрину)
 * и сверяет каждый слот с эталоном сборки ядра V2 (.t5-42-beta.expected.json,
 * пишется tools/export_v2_ui.py из core.prompt.assemble_pos/assemble_neg):
 *   - 33 слота, ID/жанр/персонаж/рейтинг/code_name из контракта;
 *   - slot.pos == pos_flat сборки V2 — посимвольно;
 *   - slot.neg == neg_flat сборки V2 — посимвольно;
 *   - thesis/gag/stack/canon — null: служебное не едет в буфер.
 * Запуск из корня thread5.1: bun tools/verify_bridge.ts
 */
import { parseBatch } from '../thread5/src/lib/t5/parse';

interface ExpectedSlot {
  id: string;
  genre: string;
  rating: string;
  character: string;
  code_name: string;
  pos_flat: string;
  neg_flat: string;
}

interface Expected {
  slug: string;
  theme: string;
  slots: ExpectedSlot[];
}

const BRIDGE = '.runtime-ui/batches/T5-42-beta.md';
const EXPECTED = '.runtime-ui/batches/.t5-42-beta.expected.json';

async function main(): Promise<number> {
  const expected = JSON.parse(await Bun.file(EXPECTED).text()) as Expected;
  const batch = parseBatch(await Bun.file(BRIDGE).text());

  const problems: string[] = [];
  const push = (s: string) => problems.push(s);

  if (batch.slug !== expected.slug) push(`slug = ${batch.slug} ≠ ${expected.slug}`);
  if (batch.theme !== expected.theme) push(`тема = ${batch.theme} ≠ ${expected.theme}`);
  if (batch.slots.length !== 33) push(`слотов ${batch.slots.length} (нужно 33)`);

  const byId = new Map(batch.slots.map((s) => [s.id, s]));
  for (const e of expected.slots) {
    const ui = byId.get(e.id);
    if (!ui) { push(`${e.id}: слота нет в мосте`); continue; }
    if (ui.genre !== e.genre) push(`${e.id}: жанр ${ui.genre} ≠ ${e.genre}`);
    if (ui.rating !== e.rating) push(`${e.id}: рейтинг ${ui.rating} ≠ ${e.rating}`);
    if (ui.character !== e.character) push(`${e.id}: персонаж ${ui.character} ≠ ${e.character}`);
    if (ui.slug !== e.code_name) push(`${e.id}: slug ${ui.slug} ≠ ${e.code_name}`);
    if (ui.pos.replace(/\s+/g, ' ').trim() !== e.pos_flat) push(`${e.id}: POS моста ≠ сборке V2`);
    if (ui.neg.replace(/\s+/g, ' ').trim() !== e.neg_flat) push(`${e.id}: NEG моста ≠ сборке V2`);
    // служебное не едет в буфер
    if (ui.thesis) push(`${e.id}: THESIS утёк в мост`);
    if (ui.stack || ui.canon || ui.spine) push(`${e.id}: служебное поле в мосте`);
    for (const marker of ['THESIS', 'Гэг', 'advisory', 'Носители']) {
      if (ui.pos.includes(marker) || ui.neg.includes(marker)) push(`${e.id}: маркер «${marker}» в POS/NEG`);
    }
  }

  if (problems.length) {
    for (const p of problems) console.error('FAIL:', p);
    console.error(`паритет моста: ${problems.length} проблем`);
    return 1;
  }
  const ratings = new Map<string, number>();
  for (const s of batch.slots) ratings.set(s.rating ?? '—', (ratings.get(s.rating ?? '—') ?? 0) + 1);
  console.log(`паритет моста: OK · 33 слота · slug ${batch.slug} · рейтинги ${[...ratings].map(([k, v]) => `${k}×${v}`).join(' ')}`);
  return 0;
}

void main().then((code) => process.exit(code));

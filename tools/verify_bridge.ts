/**
 * tools/verify_bridge.ts — паритет моста V2 → legacy-прилавок (bun).
 *
 * Запуск из корня thread5.1: bun tools/verify_bridge.ts [batch_id]
 * (по умолчанию T5-42-beta).
 *
 * Прогоняет .runtime-ui/batches/<ID>.md через НАСТОЯЩИЙ парсер прилавка и
 * сверяет каждый слот с эталоном сборки ядра V2 (.<ID>.expected.json,
 * пишется tools/export_v2_ui.py из core.prompt.assemble_pos/assemble_neg):
 *   - 33 слота, ID/жанр/персонаж/рейтинг/code_name из контракта;
 *   - метаданные таксономии прилавка: жанр (VOLT/NICHE/EXQUISITE/OC/EXP),
 *     рейтинг (SFW/PG-13/R/R+/X), поза PL-id, Y-карта, палитра, ⚗-метка EXP —
 *     всё, что прилавок показывает бейджами, доехало из контракта (NIGHT
 *     SHIFT 2.0: метки больше не теряются при экспорте);
 *   - slot.pos == pos_flat сборки V2 — посимвольно;
 *   - slot.neg == neg_flat сборки V2 — посимвольно;
 *   - thesis/gag/stack/canon — null: служебное не едет в буфер.
 *
 * Парсер для паритета — «тот же код, что крутит витрину»: ПРЕДПОЧТИТЕЛЬНО
 * парсер RUNTIME-КОПИИ (.runtime-ui-app/src/lib/t5/parse.ts — канонический
 * лаунчер tools/run_ui.sh разворачивает копию и применяет оверлеи ДО
 * верификации моста; с доставки T5-50 оверлей 2.6 несёт SFW-алфавит).
 * Фолбэк — снимок thread5/ (алфавит V1 без SFW: SFW-партии в одиночном
 * запуске без runtime-копии честно FAIL — запускай канонический лаунчер).
 */
const parseBatch: typeof import('../thread5/src/lib/t5/parse').parseBatch =
  await (import('../.runtime-ui-app/src/lib/t5/parse').then(
    (m) => m.parseBatch,
    () => import('../thread5/src/lib/t5/parse').then((m) => m.parseBatch),
  ));

interface ExpectedSlot {
  id: string;
  genre: string;
  rating: string;
  character: string;
  code_name: string;
  pose: string | null;
  y_card: string | null;
  palette: string | null;
  experimental: boolean;
  pos_flat: string;
  neg_flat: string;
}

interface Expected {
  slug: string;
  theme: string;
  forbidden_markers?: string[];
  slots: ExpectedSlot[];
}

async function main(): Promise<number> {
  const batchId = process.argv[2] ?? 'T5-42-beta';
  const REPO_ROOT = `${import.meta.dir}/..`;
  const BRIDGE = `${REPO_ROOT}/.runtime-ui/batches/${batchId}.md`;
  const EXPECTED = `${REPO_ROOT}/.runtime-ui/batches/.${batchId}.expected.json`;

  const expected = JSON.parse(await Bun.file(EXPECTED).text()) as Expected;
  const batch = parseBatch(await Bun.file(BRIDGE).text());

  const problems: string[] = [];
  const push = (s: string) => problems.push(s);

  if (batch.slug !== expected.slug) push(`slug = ${batch.slug} ≠ ${expected.slug}`);
  if (batch.theme !== expected.theme) push(`тема = ${batch.theme} ≠ ${expected.theme}`);
  if (batch.slots.length !== 33) push(`слотов ${batch.slots.length} (нужно 33)`);

  // порядок секций (авторский post-flight T5-43 §5.1, 2026-12-07):
  // акты прилавка = OC CANON (3) → MAIN (21) → EXP-ОВЕРЛЕЙ (9)
  const acts = (batch as unknown as { acts?: { title: string; slots: unknown[] }[] }).acts ?? [];
  const actTitle = (t: string) => t.split(' (')[0].trim();
  const wantActs = ['OC CANON', 'MAIN', 'EXP-ОВЕРЛЕЙ'];
  const wantCounts = [3, 21, 9];
  if (acts.length < 3) {
    push(`актов ${acts.length} (нужно 3 секции: ${wantActs.join(' → ')})`);
  } else {
    acts.slice(0, 3).forEach((a, i) => {
      if (actTitle(a.title) !== wantActs[i]) push(`акт ${i}: «${a.title}» ≠ «${wantActs[i]}»`);
      if (a.slots.length !== wantCounts[i]) push(`акт «${a.title}»: ${a.slots.length} слотов, нужно ${wantCounts[i]}`);
    });
    const firstThree = batch.slots.slice(0, 3);
    if (!firstThree.every((s) => s.genre === 'OC')) push('первые три слота копировалки не OC CANON (§5.1)');
  }

  const byId = new Map(batch.slots.map((s) => [s.id, s]));
  for (const e of expected.slots) {
    const ui = byId.get(e.id);
    if (!ui) { push(`${e.id}: слота нет в мосте`); continue; }
    if (ui.genre !== e.genre) push(`${e.id}: жанр ${ui.genre} ≠ ${e.genre}`);
    if (ui.rating !== e.rating) push(`${e.id}: рейтинг ${ui.rating} ≠ ${e.rating}`);
    if (ui.character !== e.character) push(`${e.id}: персонаж ${ui.character} ≠ ${e.character}`);
    if (ui.slug !== e.code_name) push(`${e.id}: slug ${ui.slug} ≠ ${e.code_name}`);
    // таксономия прилавка: метки не теряются при экспорте (NIGHT SHIFT 2.0)
    if ((ui.pose ?? null) !== (e.pose ?? null)) push(`${e.id}: поза ${ui.pose} ≠ ${e.pose}`);
    if ((ui.yCard ?? null) !== (e.y_card ?? null)) push(`${e.id}: Y-карта ${ui.yCard} ≠ ${e.y_card}`);
    if ((ui.palette ?? null) !== (e.palette ?? null)) push(`${e.id}: палитра ${ui.palette} ≠ ${e.palette}`);
    if (ui.experimental !== e.experimental) push(`${e.id}: ⚗-метка ${ui.experimental} ≠ ${e.experimental}`);
    if (ui.pos.replace(/\s+/g, ' ').trim() !== e.pos_flat) push(`${e.id}: POS моста ≠ сборке V2`);
    if (ui.neg.replace(/\s+/g, ' ').trim() !== e.neg_flat) push(`${e.id}: NEG моста ≠ сборке V2`);
    // служебное не едет в буфер
    if (ui.thesis) push(`${e.id}: THESIS утёк в мост`);
    if (ui.stack || ui.canon || ui.spine) push(`${e.id}: служебное поле в мосте`);
    // единый список служебных маркеров (F8-в, аудит 2026-12-09): список
    // несёт сам expected.json — пишет экспортёр, верификатор читает; раньше
    // два списка велись руками и дрейфовали 7-vs-4. Фолбэк — для
    // expected.json старых экспортёров без поля
    const markers = expected.forbidden_markers ?? ['THESIS', 'Гэг', 'advisory', 'Носители'];
    for (const marker of markers) {
      if (ui.pos.includes(marker) || ui.neg.includes(marker)) push(`${e.id}: маркер «${marker}» в POS/NEG`);
    }
  }

  if (problems.length) {
    for (const p of problems) console.error('FAIL:', p);
    console.error(`паритет моста ${batchId}: ${problems.length} проблем`);
    return 1;
  }
  const ratings = new Map<string, number>();
  for (const s of batch.slots) ratings.set(s.rating ?? '—', (ratings.get(s.rating ?? '—') ?? 0) + 1);
  const genres = new Map<string, number>();
  for (const s of batch.slots) genres.set(s.genre ?? '—', (genres.get(s.genre ?? '—') ?? 0) + 1);
  console.log(`паритет моста ${batchId}: OK · 33 слота · жанры ${[...genres].map(([k, v]) => `${k}×${v}`).join(' ')} · рейтинги ${[...ratings].map(([k, v]) => `${k}×${v}`).join(' ')}`);
  return 0;
}

void main().then((code) => process.exit(code));

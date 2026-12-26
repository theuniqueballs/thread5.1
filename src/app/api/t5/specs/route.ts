import { NextResponse } from 'next/server';
import { readSpecJson } from '@/lib/t5/store';

const CACHE_CONTROL = 'public, max-age=30, stale-while-revalidate=60';

/**
 * GET /api/t5/specs?name=palettes[&id=P01_NOIR_VELVET]
 *
 * FLASH REFINE (2026-12-25): структурированный доступ к реестрам данных
 * (specs/*.json). name — ключ белого списка ниже; произвольные пути и «..»
 * отсекаются регуляркой readSpecJson (SPEC_RE). id (опционально) — фильтр по
 * полю id записи (регистронезависимо), для списков карточек.
 */
const ALLOWED: Record<string, { rel: string; listKey: string | null; label: string }> = {
  palettes: { rel: 'specs/palettes.json', listKey: 'palettes', label: 'палитры' },
  poses: { rel: 'specs/poses.json', listKey: 'poses', label: 'позы' },
  carriers: { rel: 'specs/carriers.json', listKey: 'classes', label: 'носители (классы)' },
  camera: { rel: 'specs/camera.json', listKey: 'y_cards.cards', label: 'Y-карты камеры' },
  'niche-archetypes': { rel: 'specs/niche-archetypes.json', listKey: 'archetypes', label: 'архетипы NICHE' },
  'niche-doors': { rel: 'specs/niche-doors.json', listKey: 'doors', label: 'двери NICHE' },
  'oc-canon': { rel: 'specs/oc-canon.json', listKey: 'ocs', label: 'OC-канон' },
  'rating-techniques': { rel: 'specs/rating-techniques.json', listKey: null, label: 'тег-карты V1' },
  'rating-recipes': { rel: 'specs/rating-recipes.json', listKey: null, label: 'рецептура V1' },
  'delivery-index': { rel: 'specs/delivery-index.json', listKey: 'batches', label: 'индекс сдачи' },
  // SPECIES RESTORATION (2026-12-27): виды (кины) — реестр планирования
  species: { rel: 'data/species.json', listKey: 'races', label: 'виды (кины)' },
  // FACELOCK ADDENDUM (2026-12-27): контроль анимешного лица — Core/профили/акценты
  facelock: { rel: 'data/facelock.json', listKey: 'profiles', label: 'FaceLock (лицо)' },
};

export async function GET(req: Request) {
  const url = new URL(req.url);
  const name = (url.searchParams.get('name') ?? '').trim().toLowerCase();
  const id = (url.searchParams.get('id') ?? '').trim();
  const entry = ALLOWED[name];
  if (!entry) {
    return NextResponse.json(
      { error: 'Неизвестный реестр', name, available: Object.keys(ALLOWED) },
      { status: 400 },
    );
  }
  const data = await readSpecJson<Record<string, unknown>>(entry.rel);
  if (!data) {
    return NextResponse.json({ error: 'Реестр не читается', name }, { status: 500 });
  }
  // список карточек по dot-пути (например y_cards.cards);
  // dict из массивов (carriers.classes) разворачивается в плоский список
  let list: unknown[] | null = null;
  if (entry.listKey) {
    let cur: unknown = data;
    for (const k of entry.listKey.split('.')) {
      if (cur && typeof cur === 'object' && k in (cur as Record<string, unknown>)) {
        cur = (cur as Record<string, unknown>)[k];
      } else {
        cur = undefined;
        break;
      }
    }
    if (Array.isArray(cur)) {
      list = cur;
    } else if (cur && typeof cur === 'object') {
      const vals = Object.values(cur as Record<string, unknown>);
      if (vals.length && vals.every(Array.isArray)) {
        list = vals.flat(); // carriers.classes: класс → список носителей
      } else if (vals.length && vals.every((v) => v && typeof v === 'object')) {
        list = vals; // oc-canon.ocs: имя → карточка
      }
    }
  }
  const total = list ? list.length : null;
  if (id) {
    const needle = id.toLowerCase();
    const found = list?.find(
      (c) =>
        c && typeof c === 'object' &&
        // id-фильтр по полю id записи; FaceLock ADDENDUM: профили несут код
        // в поле code (FACE:<code>) — фильтр понимает оба
        String(
          (c as Record<string, unknown>).id ??
            (c as Record<string, unknown>).code ??
            '',
        ).toLowerCase() === needle,
    );
    if (found === undefined) {
      return NextResponse.json(
        { error: 'id не найден в реестре', name, id, total },
        { status: 404 },
      );
    }
    return NextResponse.json(
      { name, id, total, entry: found },
      { headers: { 'Cache-Control': CACHE_CONTROL } },
    );
  }
  return NextResponse.json(
    {
      name,
      label: entry.label,
      version: (data as Record<string, unknown>).version ?? null,
      total,
      data: entry.listKey && list ? { [entry.listKey]: list } : data,
    },
    { headers: { 'Cache-Control': CACHE_CONTROL } },
  );
}

import { NextResponse } from 'next/server';
import { readMeta, withMetaLock, writeMeta } from '@/lib/t5/inbox';
import { applyItemEdit, type ItemEditPatch } from '@/lib/t5/inbox-meta';
import { writeAllowed, writeDenied } from '@/lib/t5/guard';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';

/**
 * PATCH /api/t5/inbox/item — редактирование метки УЖЕ загруженной карточки
 * (заказ 2026-12-03: автор не должен удалять файл и заливать его повторно
 * только ради смены P-номера).
 *
 * Тело: { id, slot?, batch?, tag? } — ключ присутствует = поле выставляется
 * (строка «» = явная очистка: пустой слот остаётся пустым), ключа нет = не
 * трогаем. Нормализация: «P7»/«7» → «P07»; «T5-39 P07» (в tag) → батч
 * T5-39 + слот P07; диапазон P01–P999/T5-1…T5-999 обязателен, мимо — 400.
 *
 * ГРАНИЦА ДАННЫХ: item.slot/item.tag — авторская метка и привязка файла;
 * item.identity.slot — слот ЗРЕНИЕМ. Правка автора НЕ переписывает зрительную
 * оценку — identity/triage/analysis/status не затрагиваются.
 *
 * Конкурентность: read-modify-write журнала под withMetaLock (merge по id
 * поверх СВЕЖЕГО чтения) — параллельный триаж/анализ/правки не затирают
 * друг друга. Пишущий эндпоинт — под действующим write guard (T5_WRITE_TOKEN).
 */
export async function PATCH(req: Request) {
  if (!writeAllowed(req)) return writeDenied();

  let body: Record<string, unknown>;
  try {
    const parsed: unknown = await req.json();
    if (typeof parsed !== 'object' || parsed === null || Array.isArray(parsed)) {
      return NextResponse.json({ error: 'ожидаю JSON-объект' }, { status: 400 });
    }
    body = parsed as Record<string, unknown>;
  } catch {
    return NextResponse.json({ error: 'ожидаю JSON' }, { status: 400 });
  }

  const id = typeof body.id === 'string' ? body.id.trim() : '';
  if (!/^[a-f0-9]{6,32}$/u.test(id)) {
    return NextResponse.json({ error: 'битый id' }, { status: 400 });
  }

  const patch: ItemEditPatch = {};
  for (const key of ['tag', 'slot', 'batch'] as const) {
    if (key in body) {
      if (typeof body[key] !== 'string') {
        return NextResponse.json({ error: `поле «${key}» жду строкой (пустая строка = очистить)` }, { status: 400 });
      }
      patch[key] = body[key] as string;
    }
  }
  if (Object.keys(patch).length === 0) {
    return NextResponse.json({ error: 'нечего менять: укажи slot, batch или tag' }, { status: 400 });
  }

  try {
    const out = await withMetaLock(async () => {
      const items = await readMeta();
      const res = applyItemEdit(items, id, patch);
      if (res.ok) await writeMeta(res.items); // сортировку держит writeMeta
      return res;
    });
    if (!out.ok) {
      return NextResponse.json({ error: out.error }, { status: out.status });
    }
    return NextResponse.json({ item: out.item });
  } catch (err) {
    return NextResponse.json(
      { error: String(err instanceof Error ? err.message : err) },
      { status: 500 },
    );
  }
}

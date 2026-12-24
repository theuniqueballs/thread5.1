import { NextResponse } from 'next/server';
import { promises as fs } from 'node:fs';
import path from 'node:path';
import { T5_ROOT } from '@/lib/t5/store';
import { parseSok } from '@/lib/t5/sok';
import type { SokOrder } from '@/lib/t5/sok';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';

/**
 * SOK — полка «самого сока» (клавиша 8, приказ «работа на ночь» 2026-12-05).
 *
 * GET            — список заказов (полные: меты + POS/NEG + идея);
 * GET ?slug=NN   — один заказ по номеру файла.
 *
 * Чтение только из sok/ репо: имя обязано быть SOK-NN.md (регекс), «..» и
 * разделители не проходят — выноса путей нет (закон прилавка). Никакой
 * записи: полка — витрина заказов, правит её писец в файлах.
 */
const SOK_DIR = path.join(T5_ROOT, 'sok');
const SOK_FILE_RE = /^SOK-\d{2}\.md$/u;

export async function GET(req: Request) {
  const slug = new URL(req.url).searchParams.get('slug') ?? '';
  try {
    if (slug) {
      if (!/^\d{1,2}$/u.test(slug)) {
        return NextResponse.json({ error: 'битый номер' }, { status: 400 });
      }
      const file = `SOK-${slug.padStart(2, '0')}.md`;
      if (!SOK_FILE_RE.test(file)) {
        return NextResponse.json({ error: 'битый файл' }, { status: 400 });
      }
      const text = await fs.readFile(path.join(SOK_DIR, file), 'utf8');
      const order = parseSok(file.replace('.md', ''), text);
      if (!order) return NextResponse.json({ error: 'кривой md' }, { status: 422 });
      return NextResponse.json(order);
    }
    const names = (await fs.readdir(SOK_DIR))
      .filter((n) => SOK_FILE_RE.test(n))
      .sort();
    const orders: SokOrder[] = [];
    for (const n of names) {
      const text = await fs.readFile(path.join(SOK_DIR, n), 'utf8');
      const order = parseSok(n.replace('.md', ''), text);
      if (order) orders.push(order);
    }
    return NextResponse.json({ orders });
  } catch {
    return NextResponse.json({ orders: [] });
  }
}

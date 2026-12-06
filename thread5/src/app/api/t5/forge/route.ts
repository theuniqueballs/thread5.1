import { NextResponse } from 'next/server';
import { listArchivedForgeOrders, listForgeBots } from '@/lib/t5/forge';

const CACHE_CONTROL = 'public, max-age=5, stale-while-revalidate=30';

/** Ростер FORGE: паспорта ботов + дорожки картинок + заказы на полке thread5. */
export async function GET() {
  try {
    const [bots, archived] = await Promise.all([listForgeBots(), listArchivedForgeOrders()]);
    return NextResponse.json({ bots, archived }, { headers: { 'Cache-Control': CACHE_CONTROL } });
  } catch (err) {
    return NextResponse.json({ error: 'Не удалось прочитать ростер FORGE', detail: String(err) }, { status: 500 });
  }
}

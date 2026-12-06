import { NextResponse } from 'next/server';
import { readBotRender } from '@/lib/t5/forge';

/** Превью-рендер бота (PNG): /api/t5/forge/<slug>/render?file=<имя.png>. */
export async function GET(req: Request, { params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const file = new URL(req.url).searchParams.get('file') ?? '';
  const buf = await readBotRender(slug, file);
  if (!buf) {
    return NextResponse.json({ error: 'рендер не найден', slug, file }, { status: 404 });
  }
  return new NextResponse(new Uint8Array(buf), {
    headers: { 'Content-Type': 'image/png', 'Cache-Control': 'public, max-age=60' },
  });
}

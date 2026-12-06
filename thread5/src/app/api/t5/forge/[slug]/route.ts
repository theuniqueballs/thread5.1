import { NextResponse } from 'next/server';
import { findForgeBot, listBotRenders, readBotDoc, readBotEditorDoc, readBotMotionDoc } from '@/lib/t5/forge';
import { parseForgeCard } from '@/lib/t5/forge-card';
import { parseBotGroups, parseMotionPresets } from '@/lib/t5/bot-copier';

const CACHE_CONTROL = 'public, max-age=5, stale-while-revalidate=30';

/** Бот FORGE: паспорт + полный текст BOT-DOC (вью рендерит как документ). */
export async function GET(_req: Request, { params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const bot = await findForgeBot(slug);
  if (!bot) {
    return NextResponse.json({ error: 'Бот FORGE не найден', slug }, { status: 404 });
  }
  const doc = await readBotDoc(slug);
  if (doc === null) {
    return NextResponse.json({ error: 'BOT-DOC не читается', slug }, { status: 500 });
  }
  const card = parseForgeCard(doc);
  const [ie, motion, renders] = await Promise.all([
    readBotEditorDoc(slug),
    readBotMotionDoc(slug),
    listBotRenders(slug),
  ]);
  const parsed = parseBotGroups(doc);
  const groups = parsed.groups;
  const motionPresets = motion ? parseMotionPresets(motion) : [];
  return NextResponse.json({ bot, doc, card, groups, motionPresets, ie, motion, renders }, { headers: { 'Cache-Control': CACHE_CONTROL } });
}

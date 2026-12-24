/**
 * SOK — полка «самого сока» (клавиша 8, приказ «работа на ночь» 2026-12-05):
 * отборные идеи уровня «самый сок — самый жир — самая крутая», с живым
 * рейтинг-скором. Никакой однотеговой хрени — только состав.
 *
 * Формат sok/SOK-NN.md:
 *   # SOK-NN — <название>
 *   скор 108 · коридор A · канал Y589        ← мета (сегменты через «·»)
 *   ## ИДЕЯ / ## POS / ## NEG — секции; POS/NEG несут ```-фенсы.
 *
 * Уроки ночи 2026-12-05 (потерянная полка, восстановлено):
 *   - blockCode возвращает СОДЕРЖИМОЕ фенса (не секцию с фенсами — CopyButton
 *     тащил ``` в генератор);
 *   - мета парсится сегментно по «·» (парсер ел всю строку разом).
 * Скор в мете — контрольный: полка показывает живой расчёт ratingScore.
 */
import type { ScoreVerdict } from './oracle-engine';

export interface SokMeta {
  score: number | null;
  corridor: string | null;
  channel: string | null;
}

export interface SokOrder {
  file: string;        // "SOK-01"
  title: string;
  meta: SokMeta;
  idea: string;        // текст секции «ИДЕЯ»
  pos: string | null;  // содержимое фенса «## POS»
  neg: string | null;
}

/** мета-строка «скор 108 · коридор A · канал Y589» → сегменты */
export function parseMeta(line: string): SokMeta {
  const meta: SokMeta = { score: null, corridor: null, channel: null };
  for (const seg of line.split('·')) {
    const s = seg.trim();
    let m = /^скор\s*(\d+)/iu.exec(s);
    if (m) {
      meta.score = Number(m[1]);
      continue;
    }
    m = /^коридор\s*([AB+]+|—)/iu.exec(s);
    if (m) {
      meta.corridor = m[1];
      continue;
    }
    m = /^канал\s*([YN]\d+|[A-Z0-9-]+)/iu.exec(s);
    if (m) meta.channel = m[1];
  }
  return meta;
}

/** блок «## POS» → теги первого ```-фенса внутри него (для копирования) */
function blockCode(text: string, heading: string): string | null {
  const re = new RegExp(`^##\\s+${heading}\\b[^\\n]*\\n([\\s\\S]*?)(?=^##\\s|$(?![\\s\\S]))`, 'imu');
  const section = re.exec(text);
  if (!section) return null;
  const fence = /```[a-z]*\n([\s\S]*?)```/u.exec(section[1]);
  // копия = чистые теги без ```-ограждений (урок ночной смены 2026-12-05:
  // CopyButton тащил фенсы в генератор)
  return fence ? fence[1].trim() : null;
}

/** секция-проза (ИДЕЯ): текст без фенсов, сжатый по строкам */
function blockProse(text: string, heading: string): string {
  const re = new RegExp(`^##\\s+${heading}\\b[^\\n]*\\n([\\s\\S]*?)(?=^##\\s|$(?![\\s\\S]))`, 'imu');
  const section = re.exec(text);
  if (!section) return '';
  return section[1]
    .replace(/```[\s\S]*?```/gu, '')
    .split('\n').map((l) => l.trim()).filter(Boolean).join(' ');
}

/** парсер SOK-файла — кривые md не роняют полку (закон ночи) */
export function parseSok(file: string, text: string): SokOrder | null {
  const titleMatch = /^#\s+(SOK-\d+)\s*[—–-]\s*(.+)$/mu.exec(text);
  if (!titleMatch) return null;
  let metaLine = '';
  for (const line of text.split('\n')) {
    if (/скор\s*\d+\s*·/iu.test(line)) {
      metaLine = line.trim();
      break;
    }
  }
  return {
    file,
    title: titleMatch[2].trim(),
    meta: parseMeta(metaLine),
    idea: blockProse(text, 'ИДЕЯ'),
    pos: blockCode(text, 'POS'),
    neg: blockCode(text, 'NEG'),
  };
}

/** живой скор заказа: расхождение с метой — видимый бейдж на карточке */
export function sokDrift(order: SokOrder, verdict: ScoreVerdict): string | null {
  if (order.meta.score != null && verdict.score !== order.meta.score) {
    return `мета ${order.meta.score} ≠ живой ${verdict.score}`;
  }
  return null;
}

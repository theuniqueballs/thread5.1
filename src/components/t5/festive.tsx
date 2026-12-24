/**
 * НОВОГОДНЕЕ ОФОРМЛЕНИЕ ТРЕДА — приказ автора 2026-12-05:
 * «пора уже делать новогоднее оформление Треда с гирляндами, маленькой
 * ёлочкой и всей такой штукой».
 *
 * Garland — нитка мерцающих лампочек под шапкой (цвета — фирменная
 * четвёрка треда: золото/малина/мята/оракул-циан), MiniTree — маленькая
 * ёлочка рядом с логотипом. Свет тёплый, без вырвиглаза: лампочки
 * мерцают мягко (prefers-reduced-motion уважаем — гасим мерцание).
 */

import type { CSSProperties } from 'react';

const BULB_COLORS = ['#f3cd7f', '#ef8aa9', '#8ce9d0', '#9adcfa'] as const;

/** Лампочка: капля на короткой ножке. delay — ступень мерцания. */
function Bulb({ x, y, color, delay }: { x: number; y: number; color: string; delay: number }) {
  return (
    <g className="t5-bulb" style={{ animationDelay: `${delay}s` }}>
      <line x1={x} y1={y - 5.5} x2={x} y2={y - 3} stroke="rgba(255,255,255,0.22)" strokeWidth="0.6" />
      <path
        d={`M ${x} ${y - 3} C ${x - 2.6 } ${y - 0.5}, ${x - 2.4 } ${y + 1.6}, ${x} ${y + 3.2 }
            C ${x + 2.4} ${y + 1.6}, ${x + 2.6} ${y - 0.5}, ${x} ${y - 3} Z`}
        fill={color}
      />
      <circle cx={x} cy={y + 0.6} r="1.5" fill="#fff" opacity="0.55" />
    </g>
  );
}

/**
 * Гирлянда: одна провисающая нить на всю ширину шапки.
 * preserveAspectRatio="none" — нить тянется, лампочки держат размер
 * через фиксированную высоту вьюпорта (32px), ширина 1440 условных.
 */
export function Garland() {
  // нить: 8 провисов на 1440 условной ширины
  const seg = 180;
  const bulbs: Array<{ x: number; y: number; delay: number }> = [];
  for (let i = 0; i <= 8; i++) {
    const x = i * seg;
    const y = i === 0 || i === 8 ? 8 : i % 2 === 1 ? 15 : 13;
    bulbs.push({ x, y: y + 4, delay: (i % 4) * 0.45 });
  }
  let d = 'M 0 12';
  for (let i = 1; i <= 8; i++) {
    const x = i * seg;
    const y = i === 8 ? 12 : i % 2 === 1 ? 19 : 17;
    d += ` Q ${x - seg / 2} ${y + 6}, ${x} ${y}`;
  }
  return (
    <div className="pointer-events-none absolute inset-x-0 top-full h-6 overflow-hidden" aria-hidden>
      <svg
        viewBox="0 0 1440 28"
        preserveAspectRatio="none"
        className="h-6 w-full"
        role="presentation"
      >
        <path d={d} fill="none" stroke="rgba(230,180,85,0.35)" strokeWidth="1" />
        {bulbs.map((b, i) => (
          <Bulb key={b.x} x={b.x} y={b.y} color={BULB_COLORS[i % BULB_COLORS.length]} delay={b.delay} />
        ))}
        {/* лампочки и на серединах провисов — гирлянда живее */}
        {[1, 3, 5, 7].map((i) => (
          <Bulb
            key={`m${i}`}
            x={i * seg + seg / 2}
            y={25}
            color={BULB_COLORS[(i + 1) % BULB_COLORS.length]}
            delay={i * 0.3}
          />
        ))}
      </svg>
    </div>
  );
}

/** Мини-ёлочка: три яруса хвои, ствол, звезда, три огонька. */
export function MiniTree({ className = '', style }: { className?: string; style?: CSSProperties }) {
  return (
    <svg
      viewBox="0 0 24 28"
      className={className}
      style={style}
      role="img"
      aria-label="Новогодняя ёлочка"
    >
      {/* ствол */}
      <rect x="11" y="23" width="2" height="4" rx="0.5" fill="#7a5b34" />
      {/* ярусы хвои: снизу вверх, приглушённая хвоя под палитру треда */}
      <path d="M12 2 L19 12 H5 Z" fill="#2f6b52" />
      <path d="M12 9 L21.5 20 H2.5 Z" fill="#387a5c" />
      <path d="M12 15 L23 24 H1 Z" fill="#418a68" />
      {/* звезда */}
      <path
        d="M12 0.8 L13.1 3 L15.5 3.2 L13.7 4.9 L14.3 7.2 L12 6 L9.7 7.2 L10.3 4.9 L8.5 3.2 L10.9 3 Z"
        fill="#f3cd7f"
        className="t5-bulb"
        style={{ animationDelay: '1.2s' }}
      />
      {/* огоньки на ёлке — фирменная четвёрка цветов */}
      <circle cx="9" cy="13.5" r="0.9" fill="#ef8aa9" className="t5-bulb" style={{ animationDelay: '0.3s' }} />
      <circle cx="15" cy="16.5" r="0.9" fill="#9adcfa" className="t5-bulb" style={{ animationDelay: '0.9s' }} />
      <circle cx="7.5" cy="19.5" r="0.9" fill="#8ce9d0" className="t5-bulb" style={{ animationDelay: '1.5s' }} />
      <circle cx="13.5" cy="21" r="0.9" fill="#f3cd7f" className="t5-bulb" style={{ animationDelay: '0.6s' }} />
    </svg>
  );
}

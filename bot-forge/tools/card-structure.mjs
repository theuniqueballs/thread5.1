// card-structure.mjs — ЕДИНАЯ правда о структуре карточки для tokens.mjs и
// forge-copy.mjs (валидация и копи-бандл обязаны видеть ОДНО И ТО ЖЕ).
//
// Объявление ожидаемого числа гритингов живёт в паспорте L00 PASSPORT:
//
//   greeting_slots: 4        # G-01..G-04 = first_mes + 3 альтернативы
//
// Правила (действуют одинаково в обоих инструментах):
//   - объявлено N  -> ровно N блоков G-01..G-0N обязаны существовать и быть
//                     непустыми; сообщение об ошибке называет конкретный слот;
//   - G-0i пуст/повреждён -> FAIL («блок существует, но пуст»);
//   - блок G-0X сверх объявления -> FAIL (подними greeting_slots или убери блок);
//   - G-04 есть, объявления нет  -> FAIL (необъявленный вход не контролируется
//                     гейтом и молча выпадает из карты — теперь это ловится);
//   - дубли заголовка ### G-0X -> FAIL (лишний блок выпал бы из карточки);
//   - объявление отсутствует -> legacy-режим B-01..B-09 (3 гритинга,
//                     MISSING информационен, поведение как до 2026-12-09);
//   - боты с открытыми слотами (B-06/B-07) объявления не имеют — их
//                     поведение не меняется; путь легализации открытого слота
//                     (greeting_slots: 2 + убрать заголовок-плейсхолдер) —
//                     за автором, не применяется задним числом.
//
// Платформа Yodayo: first_mes + alternate_greeting_1..3 = максимум 4 входа.

export const MAX_GREETING_SLOTS = 4;

export function readCardStructure(md) {
  // --- паспорт L00: первый fence после заголовка ---
  let declared = null;
  const pIdx = md.search(/^## L00 PASSPORT\b/m);
  if (pIdx >= 0) {
    const rest = md.slice(pIdx);
    const start = rest.indexOf("```");
    if (start >= 0) {
      const end = rest.indexOf("```", start + 3);
      if (end >= 0) {
        const yaml = rest.slice(start + 3, end);
        const m = yaml.match(/^greeting_slots:\s*(\d+)[ \t]*(?:#.*)?$/m);
        if (m) declared = parseInt(m[1], 10);
      }
    }
  }

  // --- заголовки гритингов: сканируем после ## L06 GREETINGS ---
  const l06 = md.search(/^## L06 GREETINGS\b/m);
  const scope = l06 >= 0 ? md.slice(l06) : md;
  const present = new Map(); // номер слота -> заголовок
  const duplicates = [];
  for (const m of scope.matchAll(/^### G-0([1-9])\b.*$/gm)) {
    const slot = parseInt(m[1], 10);
    if (present.has(slot)) duplicates.push(slot);
    else present.set(slot, m[0].trim());
  }
  return { declared, present, duplicates };
}

// greetTexts: { 1: string|null, ..., 4: string|null } — извлечённые цитаты.
// Возвращает массив сообщений FAIL (пустой массив = гейт пройден).
export function greetingGate(md, greetTexts) {
  const { declared, present, duplicates } = readCardStructure(md);
  const out = [];

  for (const slot of duplicates) {
    out.push(
      `G-0${slot}: заголовок ### G-0${slot} встречается больше одного раза — лишний блок выпадает из карточки`,
    );
  }

  if (declared == null) {
    // legacy: без объявления допустимы только G-01..G-03
    for (const slot of [...present.keys()].sort((a, b) => a - b)) {
      if (slot > 3) {
        out.push(
          `G-0${slot}: ### G-0${slot} присутствует, но паспорт L00 не объявляет greeting_slots — добавьте «greeting_slots: ${slot}» в L00 PASSPORT (необъявленный гритинг не контролируется гейтом и молча выпадает из карты)`,
        );
      }
    }
    return out;
  }

  if (declared < 1 || declared > MAX_GREETING_SLOTS) {
    out.push(
      `greeting_slots: ${declared} вне допустимого диапазона 1..${MAX_GREETING_SLOTS} (платформа: first_mes + ${MAX_GREETING_SLOTS - 1} альтернативы)`,
    );
    return out;
  }

  const found = [...present.keys()].filter((s) => s >= 1 && s <= declared).length;
  for (let i = 1; i <= declared; i++) {
    const text = greetTexts?.[i] ?? null;
    if (text != null) continue;
    if (present.has(i)) {
      out.push(
        `G-0${i}: блок ### G-0${i} существует, но пуст или повреждён (нет цитат-строк «> » после заголовка) — паспорт объявляет greeting_slots: ${declared}`,
      );
    } else {
      out.push(
        `G-0${i}: блок ### G-0${i} отсутствует — паспорт L00 объявляет greeting_slots: ${declared}, найдено ${found} из ${declared}; карточка потеряет ${i}-й гритинг`,
      );
    }
  }
  for (const slot of [...present.keys()].sort((a, b) => a - b)) {
    if (slot > declared) {
      out.push(
        `G-0${slot}: паспорт L00 объявляет greeting_slots: ${declared}, но ### G-0${slot} присутствует — поднимите greeting_slots до ${slot} или удалите блок`,
      );
    }
  }
  return out;
}

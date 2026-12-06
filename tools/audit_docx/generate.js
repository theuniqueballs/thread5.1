// generate.js — сборка итогового отчёта аудита THREAD5 в .docx
"use strict";

const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  PageBreak, Header, Footer, PageNumber, NumberFormat, SectionType,
  AlignmentType, HeadingLevel, WidthType, BorderStyle, ShadingType,
  TableLayoutType, TableOfContents, VerticalAlign,
} = require("docx");
const fs = require("fs");

const { A, B, C } = require("./content1.js");
const { D, E } = require("./content2.js");
const { F, G, H } = require("./content3.js");

// ---------- палитра ----------
const PAL = {
  primary: "162032", body: "1C2430", secondary: "5A6572",
  accent: "C9971C", surface: "F1F5F9",
};
const COVER = {
  bg: "162032", titleColor: "FFFFFF", subtitleColor: "B8C4D0",
  metaColor: "D5DEE8", accent: "E3A857", footerColor: "93A3B5",
};

const FONT_BODY = { ascii: "Times New Roman", hAnsi: "Times New Roman", eastAsia: "SimSun" };
const FONT_HEAD = { ascii: "Arial", hAnsi: "Arial", eastAsia: "SimHei" };

// ---------- хелперы ----------
function h1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    spacing: { before: 420, after: 180, line: 420, lineRule: "atLeast" },
    keepNext: true,
    children: [new TextRun({ text, bold: true, size: 32, color: PAL.primary, font: FONT_HEAD })],
  });
}

function h2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2,
    spacing: { before: 300, after: 120, line: 380, lineRule: "atLeast" },
    keepNext: true,
    children: [new TextRun({ text, bold: true, size: 28, color: PAL.primary, font: FONT_HEAD })],
  });
}

function para(text) {
  return new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    indent: { firstLine: 709 },
    spacing: { after: 120, line: 312 },
    children: [new TextRun({ text, size: 24, color: PAL.body, font: FONT_BODY })],
  });
}

function bullet(text) {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    indent: { left: 340, hanging: 0 },
    spacing: { after: 70, line: 312 },
    children: [
      new TextRun({ text: "—  ", size: 24, color: PAL.accent, bold: true, font: FONT_BODY }),
      new TextRun({ text, size: 24, color: PAL.body, font: FONT_BODY }),
    ],
  });
}

function numTitlePara(text) {
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    spacing: { before: 200, after: 40, line: 312 },
    keepNext: true,
    children: [new TextRun({ text, bold: true, size: 24, color: PAL.primary, font: FONT_BODY })],
  });
}

function cellPara(text, opts) {
  const o = opts || {};
  return new Paragraph({
    alignment: AlignmentType.LEFT,
    spacing: { line: 312, lineRule: "atLeast" },
    children: [new TextRun({
      text, size: o.size || 18, bold: !!o.bold,
      color: o.color || PAL.body, font: FONT_BODY,
    })],
  });
}

function buildTable(spec) {
  const size = spec.fontSize || 18;
  const widths = spec.widths;
  const headerRow = new TableRow({
    tableHeader: true,
    cantSplit: true,
    children: spec.headers.map((htext, i) => new TableCell({
      children: [cellPara(htext, { size: size, bold: true, color: PAL.primary })],
      shading: { type: ShadingType.CLEAR, fill: PAL.surface },
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      width: { size: widths[i], type: WidthType.PERCENTAGE },
      verticalAlign: VerticalAlign.TOP,
    })),
  });
  const rows = spec.rows.map(r => new TableRow({
    cantSplit: true,
    children: r.map((cell, i) => new TableCell({
      children: [cellPara(cell, { size })],
      margins: { top: 50, bottom: 50, left: 100, right: 100 },
      width: { size: widths[i], type: WidthType.PERCENTAGE },
      verticalAlign: VerticalAlign.TOP,
    })),
  }));
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: {
      top: { style: BorderStyle.SINGLE, size: 6, color: PAL.secondary },
      bottom: { style: BorderStyle.SINGLE, size: 6, color: PAL.secondary },
      left: { style: BorderStyle.NONE },
      right: { style: BorderStyle.NONE },
      insideHorizontal: { style: BorderStyle.SINGLE, size: 2, color: "C8D0D8" },
      insideVertical: { style: BorderStyle.SINGLE, size: 2, color: "DDE3E8" },
    },
    rows: [headerRow, ...rows],
  });
}

function tableBlock(spec) {
  const out = [];
  out.push(new Paragraph({
    keepNext: true,
    spacing: { before: 220, after: 90, line: 312 },
    children: [new TextRun({ text: spec.title, bold: true, size: 21, color: PAL.secondary, font: FONT_HEAD })],
  }));
  out.push(buildTable(spec));
  out.push(new Paragraph({ spacing: { after: 140, line: 312 }, children: [] }));
  return out;
}

// ---------- обход контента ----------
function renderBlocks(blocks) {
  const out = [];
  for (const b of blocks) {
    if (b.h1) out.push(h1(b.h1));
    else if (b.h2) out.push(h2(b.h2));
    else if (b.p) out.push(para(b.p));
    else if (b.bullets) b.bullets.forEach(x => out.push(bullet(x)));
    else if (b.numblock) {
      out.push(numTitlePara(b.numblock.title));
      out.push(para(b.numblock.text));
    }
    else if (b.table) tableBlock(b.table).forEach(x => out.push(x));
  }
  return out;
}

// ---------- обложка (рецепт R1) ----------
function splitTitleLines(title, charsPerLine) {
  if (title.length <= charsPerLine) return [title];
  const breakAfter = new Set([..."，。、；：！？", ..."的与和及之在于为", ..."-_—–·/", ..." \t"]);
  const lines = [];
  let remaining = title;
  while (remaining.length > charsPerLine) {
    let breakAt = -1;
    for (let i = charsPerLine; i >= Math.floor(charsPerLine * 0.6); i--) {
      if (i < remaining.length && breakAfter.has(remaining[i - 1])) { breakAt = i; break; }
    }
    if (breakAt === -1) {
      const limit = Math.min(remaining.length, Math.ceil(charsPerLine * 1.3));
      for (let i = charsPerLine + 1; i < limit; i++) {
        if (breakAfter.has(remaining[i - 1])) { breakAt = i; break; }
      }
    }
    if (breakAt === -1) breakAt = charsPerLine;
    lines.push(remaining.slice(0, breakAt).trim());
    remaining = remaining.slice(breakAt).trim();
  }
  if (remaining) lines.push(remaining);
  if (lines.length > 1 && lines[lines.length - 1].length <= 2) {
    const last = lines.pop();
    lines[lines.length - 1] += last;
  }
  return lines;
}

function calcTitleLayout(title, maxWidthTwips, preferredPt, minPt) {
  preferredPt = preferredPt || 40; minPt = minPt || 24;
  const charWidth = (pt) => pt * 20;
  const charsPerLine = (pt) => Math.floor(maxWidthTwips / charWidth(pt));
  let titlePt = preferredPt;
  let lines;
  while (titlePt >= minPt) {
    const cpl = charsPerLine(titlePt);
    if (cpl < 2) { titlePt -= 2; continue; }
    lines = splitTitleLines(title, cpl);
    if (lines.length <= 3) break;
    titlePt -= 2;
  }
  if (!lines || lines.length > 3) {
    lines = splitTitleLines(title, charsPerLine(minPt));
    titlePt = minPt;
  }
  return { titlePt, titleLines: lines };
}

function calcCoverSpacing(params) {
  const p = Object.assign({
    titleLineCount: 1, titlePt: 36, hasSubtitle: false, hasEnglishLabel: false,
    metaLineCount: 0, fixedHeight: 800, pageHeight: 16838, marginTop: 0, marginBottom: 0,
  }, params);
  const SAFETY = 1200;
  const usableHeight = p.pageHeight - p.marginTop - p.marginBottom - SAFETY;
  const titleHeight = p.titleLineCount * (p.titlePt * 23 + 200);
  const subtitleHeight = p.hasSubtitle ? (12 * 23 + 600) : 0;
  const englishLabelHeight = p.hasEnglishLabel ? (9 * 23 + 600) : 0;
  const metaHeight = p.metaLineCount * (10 * 23 + 100);
  const implicitParaHeight = 3 * 300;
  const contentHeight = titleHeight + subtitleHeight + englishLabelHeight + metaHeight + p.fixedHeight + implicitParaHeight;
  const remainingSpace = usableHeight - contentHeight;
  const safeRemaining = Math.max(remainingSpace, 400);
  const FOOTER_MIN = 800;
  const rawTop = Math.floor(safeRemaining * 0.45);
  const rawBottom = Math.floor(safeRemaining * 0.45);
  const bottomSpacing = Math.max(rawBottom, FOOTER_MIN);
  const topSpacing = Math.max(rawTop - Math.max(0, FOOTER_MIN - rawBottom), 400);
  const midSpacing = Math.max(safeRemaining - topSpacing - bottomSpacing, 0);
  return { topSpacing, midSpacing, bottomSpacing };
}

function buildCoverR1(config) {
  const P = config.palette;
  const padL = 1200, padR = 800;
  const availableWidth = 11906 - padL - padR - 300;
  const { titlePt, titleLines } = calcTitleLayout(config.title, availableWidth, 40, 24);
  const titleSize = titlePt * 2;
  const spacing = calcCoverSpacing({
    titleLineCount: titleLines.length, titlePt,
    hasSubtitle: !!config.subtitle, hasEnglishLabel: !!config.englishLabel,
    metaLineCount: (config.metaLines || []).length,
    fixedHeight: 400,
  });
  const accentLeft = { style: BorderStyle.SINGLE, size: 8, color: P.accent, space: 12 };
  const children = [];
  children.push(new Paragraph({ spacing: { before: spacing.topSpacing } }));
  if (config.englishLabel) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 500 },
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: P.accent, space: 8 } },
      children: [new TextRun({
        text: config.englishLabel.split("").join("  "),
        size: 18, color: P.accent, font: { ascii: "Arial", hAnsi: "Arial", eastAsia: "SimHei" },
        characterSpacing: 40,
      })],
    }));
  }
  for (let i = 0; i < titleLines.length; i++) {
    children.push(new Paragraph({
      indent: { left: padL },
      spacing: {
        after: i < titleLines.length - 1 ? 100 : 300,
        line: Math.ceil(titlePt * 23), lineRule: "atLeast",
      },
      children: [new TextRun({
        text: titleLines[i], size: titleSize, bold: true,
        color: P.titleColor, font: { eastAsia: "SimHei", ascii: "Arial", hAnsi: "Arial" },
      })],
    }));
  }
  if (config.subtitle) {
    children.push(new Paragraph({
      indent: { left: padL, right: padR }, spacing: { after: 800, line: 340, lineRule: "atLeast" },
      children: [new TextRun({
        text: config.subtitle, size: 24, color: P.subtitleColor,
        font: { eastAsia: "Microsoft YaHei", ascii: "Arial", hAnsi: "Arial" },
      })],
    }));
  }
  for (const line of (config.metaLines || [])) {
    children.push(new Paragraph({
      indent: { left: padL + 200, right: padR }, spacing: { after: 80 },
      border: { left: accentLeft },
      children: [new TextRun({
        text: line, size: 22, color: P.metaColor,
        font: { eastAsia: "Microsoft YaHei", ascii: "Arial", hAnsi: "Arial" },
      })],
    }));
  }
  children.push(new Paragraph({ spacing: { before: spacing.bottomSpacing } }));
  children.push(new Paragraph({
    indent: { left: padL, right: padR },
    border: { top: { style: BorderStyle.SINGLE, size: 2, color: P.accent, space: 8 } },
    spacing: { before: 200 },
    children: [
      new TextRun({ text: config.footerLeft || "", size: 16, color: P.footerColor, font: { ascii: "Arial", hAnsi: "Arial" } }),
      new TextRun({ text: "                                        " }),
      new TextRun({ text: config.footerRight || "", size: 16, color: P.footerColor, font: { ascii: "Arial", hAnsi: "Arial" } }),
    ],
  }));
  return [new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    layout: TableLayoutType.FIXED,
    borders: {
      top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE },
      left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE },
      insideHorizontal: { style: BorderStyle.NONE }, insideVertical: { style: BorderStyle.NONE },
    },
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [new TableCell({
        shading: { type: ShadingType.CLEAR, fill: P.bg },
        borders: {
          top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE },
          left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE },
        },
        children,
      })],
    })],
  })];
}

// ---------- сборка тела ----------
const bodyChildren = [
  ...renderBlocks(A), ...renderBlocks(B), ...renderBlocks(C),
  ...renderBlocks(D), ...renderBlocks(E), ...renderBlocks(F),
  ...renderBlocks(G), ...renderBlocks(H),
];

const runHeader = new Header({
  children: [new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: 60 },
    children: [new TextRun({
      text: "THREAD5 — тотальный системный аудит · 2026-12-05",
      size: 18, color: "808080", font: FONT_BODY,
    })],
  })],
});

const pageFooter = new Footer({
  children: [new Paragraph({
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "808080", font: FONT_BODY })],
  })],
});

// ---------- TOC-секция ----------
const tocChildren = [
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 480, after: 360, line: 380, lineRule: "atLeast" },
    children: [new TextRun({ text: "Оглавление", bold: true, size: 32, color: PAL.primary, font: FONT_HEAD })],
  }),
  new TableOfContents("Table of Contents", { hyperlink: true, headingStyleRange: "1-2" }),
  new Paragraph({
    spacing: { before: 200, line: 312 },
    children: [new TextRun({
      text: "Примечание: оглавление построено на полевых кодах Word. После правок документа обновите его: щёлкните по оглавлению правой кнопкой мыши и выберите «Обновить поле».",
      italics: true, size: 18, color: "888888", font: FONT_BODY,
    })],
  }),
  // PageBreak не нужен: тело в секции SectionType.NEXT_PAGE,
  // а PageBreak + NEXT_PAGE = пустая страница (ловится postcheck)
];

// ---------- документ ----------
const doc = new Document({
  creator: "THREAD5 System Audit",
  title: "THREAD5 — тотальный системный аудит",
  styles: {
    default: {
      document: {
        run: { font: FONT_BODY, size: 24, color: PAL.body },
        paragraph: { spacing: { line: 312 } },
      },
    },
  },
  features: { updateFields: true },
  sections: [
    { // обложка
      properties: {
        page: {
          size: { width: 11906, height: 16838 },
          margin: { top: 0, bottom: 0, left: 0, right: 0 },
        },
      },
      children: buildCoverR1({
        title: "THREAD5 — тотальный системный аудит",
        subtitle: "Форензическое ревью · карта подсистем · критические находки · приоритетная реконструкция",
        englishLabel: "TOTAL SYSTEM AUDIT · FORENSIC REVIEW · SALVAGE",
        metaLines: [
          "Объект: github.com/theuniqueballs/thread5 · ветка main · HEAD 2021fac",
          "Референс наследия: github.com/theuniqueballs/thread4 · 8a07b17",
          "Метод: шесть профильных аудитов + личная верификация критических цепочек",
          "Запущено в ходе аудита: печь 635 OK · прилавок 159/0 · валидатор PASS · гейты T5-41 PASS 0F/182W · calibrate 52/80",
          "Статус: первый этап — исследование и отчёт; репозиторий не изменялся",
        ],
        footerLeft: "THREAD5 TOTAL SYSTEM AUDIT",
        footerRight: "2026-12-05",
        palette: COVER,
      }),
    },
    { // оглавление — без номера страницы
      properties: {
        type: SectionType.NEXT_PAGE,
        page: {
          size: { width: 11906, height: 16838 },
          margin: { top: 1440, bottom: 1440, left: 1701, right: 1417 },
        },
      },
      children: tocChildren,
    },
    { // тело — арабская нумерация с 1
      properties: {
        type: SectionType.NEXT_PAGE,
        page: {
          size: { width: 11906, height: 16838 },
          margin: { top: 1440, bottom: 1440, left: 1701, right: 1417 },
          pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL },
        },
      },
      headers: { default: runHeader },
      footers: { default: pageFooter },
      children: bodyChildren,
    },
  ],
});

const OUT = process.argv[2] || "audit-report.docx";
Packer.toBuffer(doc).then(buf => {
  fs.writeFileSync(OUT, buf);
  console.log("written:", OUT, buf.length, "bytes");
});

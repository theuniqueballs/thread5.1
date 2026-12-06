#!/usr/bin/env python3
"""Convert the THREAD5 audit report .docx to a clean plain .md file.

Rules:
- Cover table (1x1)  -> H1 title + subtitle + metadata block + horizontal rule
- Word TOC field     -> replaced by a plain markdown list of sections (no page numbers)
- Word TOC note      -> dropped (field-specific, meaningless in .md)
- Heading 1          -> ##
- Heading 2          -> ###
- runs               -> **bold** / *italic* inline
- paragraphs that start with an em-dash bullet -> markdown "-"
- tables             -> GFM pipe tables (header row = first row), "|" escaped
"""
import re
import sys

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.ns import qn


def runs_to_inline(p):
    """Rebuild paragraph text with **bold** / *italic* markers from runs."""
    parts = []
    for r in p.runs:
        t = r.text
        if not t:
            continue
        b = bool(r.bold)
        i = bool(r.italic)
        if b and i:
            parts.append((t, "***"))
        elif b:
            parts.append((t, "**"))
        elif i:
            parts.append((t, "*"))
        else:
            parts.append((t, ""))
    # merge consecutive runs with the same marker
    merged = []
    for t, m in parts:
        if merged and merged[-1][1] == m:
            merged[-1][0] += t
        else:
            merged.append([t, m])
    out = []
    for t, m in merged:
        if m and t.strip():
            # keep inner spaces outside of markers: "**bold text**" not "** bold **"
            lead = t[: len(t) - len(t.lstrip())]
            trail = t[len(t.rstrip()) :]
            core = t.strip()
            out.append(f"{lead}{m}{core}{m}{trail}" if m else t)
        else:
            out.append(t if not m else t)
    return "".join(out)


def para_to_md(p):
    text = runs_to_inline(p)
    text = text.replace("\xa0", " ").strip()
    # em-dash bullet (dash itself may be a bold run) -> markdown bullet
    m = re.match(r"^(?:\*\*)?(—|–)(?:\*\*)?\s+(.*)$", text)
    if m:
        return "- " + m.group(2)
    return text


def cell_to_md(cell):
    lines = [runs_to_inline(p).strip() for p in cell.paragraphs]
    lines = [ln for ln in lines if ln]
    txt = "<br>".join(lines)
    return txt.replace("|", "\\|")


def table_to_md(t):
    rows = []
    for row in t.rows:
        rows.append([cell_to_md(c) for c in row.cells])
    if not rows:
        return ""
    ncols = max(len(r) for r in rows)
    for r in rows:
        while len(r) < ncols:
            r.append("")
    out = []
    out.append("| " + " | ".join(rows[0]) + " |")
    out.append("| " + " | ".join(["---"] * ncols) + " |")
    for r in rows[1:]:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out)


def _plain(text):
    """Strip inline markdown markers for comparisons."""
    return re.sub(r"[*_`]", "", text).strip()


def cover_to_md(t):
    """1x1 cover table -> title block."""
    cell = t.rows[0].cells[0]
    lines = []
    for p in cell.paragraphs:
        raw = runs_to_inline(p).replace("\xa0", " ").strip()
        raw = re.sub(r"\*\*?", "", raw)  # cover styling carries no bold markers
        lines.append(raw)
    lines = [ln for ln in lines if ln]

    KNOWN = {
        "TOTALSYSTEMAUDIT·FORENSICREVIEW·SALVAGE": "TOTAL SYSTEM AUDIT · FORENSIC REVIEW · SALVAGE",
        "THREAD5TOTALSYSTEMAUDIT2026-12-05": "THREAD5 TOTAL SYSTEM AUDIT 2026-12-05",
    }

    title_parts = []
    meta = []
    banner = ""
    subtitle = ""
    footer = ""
    for ln in lines:
        despace = re.sub(r"\s+", "", ln)
        if despace in KNOWN:
            nice = KNOWN[despace]
            if nice.startswith("TOTAL"):
                banner = nice
            else:
                footer = nice
            continue
        if ln.startswith("Форензическое ревью"):
            subtitle = ln
        elif re.match(r"^(Объект|Референс|Метод|Запущено|Статус)\b", ln):
            meta.append(ln)
        else:
            title_parts.append(ln)
    title = " ".join(title_parts)
    title = re.sub(r"\s+", " ", title).strip()
    title = re.sub(r"\s*—\s*$", "", title).strip()  # lone trailing em-dash from split title
    md = [f"# {title}", ""]
    if banner:
        md += [f"*{banner}*", ""]
    if subtitle:
        md += [subtitle, ""]
    if meta:
        md += [ln + "  " for ln in meta]  # hard line breaks inside one block
        md += [""]
    if footer:
        md += [f"*{footer}*", ""]
    md += ["---", ""]
    return "\n".join(md)


def build_toc(headings):
    md = ["## Оглавление", ""]
    for level, text in headings:
        if level == 1:
            md.append(f"- **{text}**")
        else:
            md.append(f"  - {text}")
    md += [""]
    return "\n".join(md)


def main(src, dst):
    doc = Document(src)
    body = doc.element.body

    blocks = []          # list of markdown strings in order
    headings = []        # (level, text) for the TOC
    seen_first_tbl = False
    toc_done = False
    skip_next_note = False

    for child in body.iterchildren():
        tag = child.tag
        if tag == qn("w:tbl"):
            t = Table(child, doc)
            if not seen_first_tbl and len(t.rows) == 1 and len(t.columns) == 1:
                blocks.append(cover_to_md(t))
                seen_first_tbl = True
            else:
                blocks.append(table_to_md(t))
        elif tag == qn("w:p"):
            p = Paragraph(child, doc)
            text = runs_to_inline(p).replace("\xa0", " ").strip()
            plain = _plain(text)
            style = p.style.name if p.style else ""

            if style.startswith("Heading"):
                level = 1 if "1" in style else 2
                txt = _plain(text)
                headings.append((level, txt))
                hashes = "##" if level == 1 else "###"
                blocks.append(f"{hashes} {txt}")
                continue

            if plain == "Оглавление":
                # emit TOC later (once we know all headings -> collect at end)
                blocks.append("@@TOC@@")
                toc_done = True
                skip_next_note = True
                continue

            if skip_next_note and plain.startswith("Примечание: оглавление"):
                skip_next_note = False
                continue

            md = para_to_md(p)
            if md:
                blocks.append(md)
        # sdt (TOC field), sectPr -> skipped

    # second pass: fill TOC placeholder
    out = []
    for b in blocks:
        if b == "@@TOC@@":
            out.append(build_toc(headings))
        else:
            out.append(b)

    md_text = "\n\n".join(out) + "\n"
    # cleanup: >3 consecutive blank lines
    md_text = re.sub(r"\n{3,}", "\n\n", md_text)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(md_text)
    print(f"written {dst}: {len(md_text)} chars, {md_text.count(chr(10))} lines")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

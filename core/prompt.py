"""core/prompt.py — Prompt Core V2 (II-04 F, II-07 §3).

POS = типизированные поля; порядок полей = порядок токенов. NEG = гарды-как-
данные (data/negative-base.json): база-43 + условные + тематические.
Конфликт-чек POS×NEG×THEME — гейт по данным (не совесть писца).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEG_FILE = ROOT / "data" / "negative-base.json"

# порядок полей POS = порядок токенов (II-04 F)
POS_FIELDS = ("quality", "subject", "identity", "body", "wardrobe", "weave",
              "action", "scene", "camera", "style")
FIELD_LABELS = {
    "quality": "качество", "subject": "субъект", "identity": "идентичность",
    "body": "тело", "wardrobe": "одежда", "weave": "клеймо",
    "action": "поза-действие", "scene": "сцена", "camera": "камера",
    "style": "стиль",
}
POS_LINE_BUDGET = 400          # калибр по практике T5-39…41: строки до 386 знаков
POS_WORDS_SOFT, POS_WORDS_HARD = 175, 220  # калибр: 135–215 слов, среднее 173
NEG_LINES_MAX = 3              # NEG ≤3 строк без абзацев


def _neg_base() -> dict:
    return json.loads(NEG_FILE.read_text(encoding="utf-8"))


def assemble_pos(slot_pos: dict) -> str:
    """Поля грамматики → POS-текст (мультистрочный формат, ≥4 семантических
    строк; поле выпадает, если пустое). Возвращает текст для копировалки."""
    lines: list[str] = []
    for field in POS_FIELDS:
        units = [u.strip() for u in (slot_pos.get(field) or []) if u and u.strip()]
        if not units:
            continue
        lines.append(", ".join(units))
    prose = [p.strip() for p in (slot_pos.get("prose") or []) if p and p.strip()]
    if prose:
        lines.append("; ".join(prose))        # помеченные проза-клаузы (≤2)
    return ",\n".join(lines)


def pos_text_flat(pos_text: str) -> str:
    """POS одной строкой (клипборд рендерера: переносы → запятые)."""
    return re.sub(r"\s*,\s*\n\s*", ", ", pos_text)


def assemble_neg(slot_neg: dict, claimed_subjects: list[str] | None = None) -> str:
    """NEG = база-43 + тематические гарды слота.

    База-43 — всегда-юниты партии: если base_units не заданы явно, NEG несёт
    ВСЮ базу (гарды с condition активны, только если их сюжетный предмет НЕ
    заявлен концепцией слота — claimed_subjects; «сюжетный предмет исключён,
    если он заявлен носителем», II-07 §3.3).
    """
    neg = _neg_base()
    claimed = {c.lower().strip() for c in (claimed_subjects or []) if c}
    selected = list(slot_neg.get("base_units") or [])
    if not selected:
        selected = [b["signal"] for b in neg["base_units"]]
    units: list[str] = []
    for u in selected:
        unit = next((b for b in neg["base_units"] if b["signal"] == u), None)
        if unit is None:
            continue  # неизвестный базовый юнит — не берём (гейт словит)
        # омоном-заявка: сюжетный предмет заявлен носителем концепции —
        # гард снимается И для always-юнитов (signature/keyring/haze…, §3.3)
        if any(u.lower() in c or c in u.lower() for c in claimed):
            continue
        if unit["condition"] == "none":
            units.append(u)
        else:
            # условие ложно (предмет не заявлен) → гард активен
            units.append(u)
    thematic = [g for g in (slot_neg.get("thematic_guards") or []) if g]
    extra = [g for g in (slot_neg.get("extra") or []) if g]
    lines: list[str] = []
    for group in (units, thematic, extra):
        if group:
            lines.append(", ".join(group))
    return "\n".join(lines[:NEG_LINES_MAX])


def pos_word_count(pos_text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'’_-]+", pos_text))


def pos_prose_share(slot_pos: dict) -> float:
    """Доля прозы: (prose + микропроза) / все слова — по полям структуры."""
    total = 0
    prose_words = 0
    for field in POS_FIELDS + ("prose",):
        units = (slot_pos.get(field) or [])
        for u in units:
            if not u:
                continue
            total += len(re.findall(r"[A-Za-z0-9'’_-]+", u))
            if field in ("prose", "action", "scene"):
                # микропроза = юниты с пробелами > 6 слов и дефис-наречиями
                words = re.findall(r"[A-Za-z0-9'’_-]+", u)
                if field == "prose" or len(words) > 6:
                    prose_words += len(words) if field == "prose" else max(len(words) - 6, 0)
    return (prose_words / total) if total else 0.0


def check_conflicts(slot: dict, theme: dict | None = None) -> list[str]:
    """Конфликт-чек POS×NEG×THEME по данным гардов (II-07 §3.3).

    1. сигнал гарда найден в POS → конфликт (глушит собственную заявку);
    2. тематический гард запрещает ТЕМА-СЛОВО, заявленное предметом кадра;
    3. NEG-юнит дублирует другой NEG-юнит.
    """
    problems: list[str] = []
    pos_text = slot.get("pos_text", "") or assemble_pos(slot.get("pos") or {})
    units = [u.strip().lower() for u in re.split(r"[,\n]", pos_text) if u.strip()]
    neg_units = [u.strip().lower() for u in
                 re.split(r"[,\n]", slot.get("neg_text") or "")
                 if u.strip()]

    for g in neg_units:
        # гард-сигнал в POS?
        if g in units or any(g == u or (len(g) >= 5 and g in u) for u in units):
            problems.append(f"гард «{g}» глушит собственный POS-юнит")
    seen: set[str] = set()
    for u in neg_units:
        if u in seen:
            problems.append(f"NEG-дубль юнита «{u}»")
        seen.add(u)
    theme_words = (theme or {}).get("theme_words") or []
    for tw in theme_words:
        for g in neg_units:
            if tw.lower() == g or (len(g) > 5 and g in tw.lower()):
                problems.append(f"тематическое слово «{tw}» запрещено гардом «{g}»")
                break
    return problems


def format_gate(slot: dict) -> list[str]:
    """Мягкие форматные проверки одного слота (formatGate+details, WARN)."""
    warns: list[str] = []
    pos_text = slot.get("pos_text") or ""
    for line in pos_text.split("\n"):
        if len(line) > POS_LINE_BUDGET:
            warns.append(f"строка POS > {POS_LINE_BUDGET} знаков ({len(line)})")
    words = pos_word_count(pos_text)
    if words > POS_WORDS_HARD:
        warns.append(f"POS-бюджет {words} слов > hard {POS_WORDS_HARD}")
    semantic_lines = [l for l in pos_text.split("\n") if l.strip()]
    if len(semantic_lines) < 4:
        warns.append(f"POS < 4 семантических строк ({len(semantic_lines)})")
    neg_text = slot.get("neg_text") or ""
    if len([l for l in neg_text.split("\n") if l.strip()]) > NEG_LINES_MAX:
        warns.append(f"NEG > {NEG_LINES_MAX} строк")
    return warns

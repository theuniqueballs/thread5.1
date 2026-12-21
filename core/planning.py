# -*- coding: utf-8 -*-
"""core/planning.py — инструменты планирования будущих партий
(директива «CONSOLIDATION + REAL VISUAL RECIPE WIRING» PART IV/V,
2026-12-20).

Два слоя:

PART IV — R+ COMPOSITIONAL DESIGN. Уроки постмортема T5-55 переведены в
КОМПОЗИЦИОННЫЕ рекомендации и рабочий инструмент планирования, а НЕ в
текстовый шаблон:
  - успех MAIN R+ коррелировал с: понятный объект-носитель; физически
    ясное состояние прикрытия; убедительная связь носитель×тело×действие;
    кадрирование, читающее визуальную механику (§2.1 постмортема);
  - буквальная формула «covering her nipples» НЕ становится обязательным
    шаблоном каждого R+ слота (анти-унификация: все промпты не должны
    выглядеть одним текстом с заменённой одеждой);
  - персонаж не носит неподходящий элемент ради прохождения механики;
  - НОВЫХ глобальных LAW/NEG-законов нет; пороги не меняются; ориентир
    R+ MAIN 5–6 остаётся advisory (core/policy main_rplus_advisory).

Инструмент: опциональное поле концепта rplus_composition — собственная
визуальная логика R+-слота (носитель/положение/взаимодействие/
читаемость/поддержка кадра). Отсутствует → проверка молчит (история
инертна); присутствует → неполнота громко WARN-ится композитору.

PART V — EXP DESIGN PRINCIPLES. Девять EXP — девять самостоятельных
исследовательских задач (не пары почти-буквальных вариаций — урок
T5-55: два похожих кадра потратили два слота, ответ не дали):
  - собственный исследовательский вопрос; ОДНА основная переменная;
  - переменная физически выражена в английском POS (не только в THESIS —
    урок E1: «переменная плотности = 2 слова в POS»);
  - условия, наблюдаемый критерий, ожидание, условия опровержения;
  - несколько независимых вопросов не объединяются в один слот.

Инструмент: расширенная схема exp_hypothesis — новые опциональные ключи
question (вопрос), pos_expression (английская переменная в POS),
falsification (условия опровержения). Схема NEW-ключей присутствует →
полнота и POS-выражение проверяются WARN-гейтом; отсутствует → молчит
(история инертна, байт-в-байт).

Оба слоя — WARN/advisory для композитора будущих партий; перевод в FAIL
— решение автора. Авторские темы EXP не придумываются: готовится
СИСТЕМА и правила, задачи определяет автор отдельно, по одной за раз.
"""
from __future__ import annotations

import re

# PART IV: собственная визуальная логика R+ слота (полные ключи схемы)
RPLUS_COMPOSITION_KEYS = (
    "carrier",            # что является носителем (объект/механика)
    "carrier_state",      # как носитель расположен / состояние прикрытия
    "body_connection",    # как взаимодействует с телом (контакт/натяжение)
    "readability",        # почему его функция читается в кадре
    "framing_support",    # какое действие/свет/кадр поддерживает замысел
)

# H5 (CORE HARDENING): placeholder-значения композиционных полей —
# формально непустые, но бессодержательные (заполненность ≠ смысл)
_RPLUS_PLACEHOLDER = {
    "х", "x", "tbd", "n/a", "na", "-", "—", "todo", "...", "??",
    "см. carrier", "same", "всё равно", "без разницы",
}

# H5: лексикон физической связи носителя с телом/одеждой — осмысленные
# механики контакта (контакт/удержание/натяжение/посадка/граница/
# точка фиксации и производные). Широкий набор = низкий риск ложного
# срабатывания на валидном авторском тексте
_BODY_CONNECTION_LEX = {
    "touch", "contact", "hold", "holds", "held", "press", "pressed",
    "tension", "taut", "wrap", "wraps", "sits", "sit", "rest", "rests",
    "seat", "fasten", "fastens", "clasp", "clip", "pinch", "grip",
    "strap", "band", "edge", "border", "against", "across", "over",
    "under", "through", "frame", "frames", "cover", "covers",
    "covering", "drape", "drapes", "draping", "hang", "hangs",
    "suspend", "suspended", "attach", "attached", "anchor", "anchored",
    "fix", "fixed", "secure", "secured", "tuck", "tucked", "gather",
    "gathered", "pin", "pinned", "cinch", "cinched", "knot", "knotted",
    "tie", "tied", "bind", "bound", "skin", "body", "chest", "waist",
    "hip", "hips", "shoulder", "shoulders", "torso", "thigh", "neck",
    "arm", "hand", "wrist", "knee", "ankle", "flush", "ride", "rides",
    "rests", "grip", "hug", "hugs", "shell", "shed", "line", "lines",
}

# H5: антонимичные пары кадра/света — одновременное присутствие в
# framing_support = внутреннее противоречие
_FRAMING_ANTONYMS = (
    ("close-up", "wide shot"), ("close-up", "full shot"),
    ("close-up", "long shot"), ("extreme close-up", "wide shot"),
    ("front", "back"), ("frontal", "from behind"),
    ("top-down", "low-angle"), ("day", "night"),
    ("sunlight", "night"), ("bright", "dark"),
)

# H4: английские стоп-слова нормализации pos_expression (паринг/дедуп
# — содержательные слова, не артикли/предлоги)
_EN_STOP = {
    "the", "a", "an", "of", "with", "in", "on", "at", "to", "her",
    "his", "its", "and", "or", "as", "by", "for", "from", "that",
    "this", "is", "are", "be", "was", "she", "he",
}

# H5: минимальная содержательная длина поля (заполненность «х» ≠ смысл)
_RPLUS_MIN_LEN = 8

# PART V: новые ключи схемы EXP-гипотезы (поверх exp_hypothesis V2)
EXP_NEW_KEYS = ("question", "pos_expression", "falsification")


def rplus_composition_check(concept: dict) -> list[str]:
    """WARN-гейт композиционной логики R+ концепта (PART IV + H5).

    Активируется ТОЛЬКО присутствием поля rplus_composition —
    исторические концепты поля не несут, проверка молчит (артефакты
    байт-в-байт). Неполная схема — громкие WARN композитору; полная —
    молча (шаблона нет: логика у каждого слота своя).

    H5 (CORE HARDENING, 2026-12-21): содержательность, не только
    непустота — БЕЗ единого текстового шаблона (собственная визуальная
    логика слота не унифицируется):
      - placeholder/короткие значения ("х", "TBD", <8 символов) — WARN;
      - бессмысленный повтор: одно нормализованное значение во всех
        пяти полях (или carrier_state дословно повторяет carrier) — WARN;
      - пустая связь: body_connection без единого маркера физической
        механики И без слов носителя — связь с телом нечитаема — WARN;
      - противоречивая камера: антонимичные кадры/свет одновременно в
        framing_support — WARN.
    Проверка композиционного ПЛАНА, не оценка изображения; рейтинг/POS
    не меняются (заявка — у автора; advisory ≠ факт).
    """
    rc = concept.get("rplus_composition")
    if not rc:
        return []
    if not isinstance(rc, dict):
        return [f"{concept.get('id')}: rplus_composition не словарь"]
    problems: list[str] = []
    cid = concept.get("id")
    values = {}
    for key in RPLUS_COMPOSITION_KEYS:
        raw = (rc.get(key) or "").strip()
        values[key] = raw
        if not raw:
            problems.append(
                f"rplus_composition: нет «{key}» — собственная визуальная "
                "логика R+ слота неполна (носитель/положение/связь с "
                "телом/читаемость/поддержка кадра; §2.1 постмортема T5-55)")
            continue
        norm = re.sub(r"\s+", "", raw).lower()
        if raw.lower() in _RPLUS_PLACEHOLDER or len(norm) < _RPLUS_MIN_LEN:
            problems.append(
                f"rplus_composition: «{key}» — placeholder/наполнение без "
                f"смысла («{raw[:24]}»): заполненность полей ≠ "
                "композиционная логика (H5)")
    # бессмысленный повтор одного значения во всех полях
    norms = [re.sub(r"\s+", " ", v).strip().lower()
             for v in values.values() if v]
    if len(norms) >= 3 and len(set(norms)) == 1:
        problems.append(
            "rplus_composition: все поля несут одно и то же значение "
            f"«{norms[0][:24]}» — это форма, не композиционная логика (H5)")
    # carrier_state дословно повторяет carrier
    if values.get("carrier") and values.get("carrier_state") \
            and re.sub(r"\s+", " ", values["carrier"]).strip().lower() == \
            re.sub(r"\s+", " ", values["carrier_state"]).strip().lower():
        problems.append(
            "rplus_composition: carrier_state повторяет название "
            "носителя без состояния/фиксации/натяжения (H5)")
    # пустая связь с телом
    bc = (values.get("body_connection") or "").lower()
    carrier_words = {w for w in re.findall(r"[a-zа-яё]+",
                                           (values.get("carrier") or "").lower())
                      if w not in _EN_STOP and len(w) > 2}
    if bc and not ({w for w in re.findall(r"[a-zа-яё]+", bc)
                    if w not in _EN_STOP}
                   & (_BODY_CONNECTION_LEX | carrier_words)):
        problems.append(
            "rplus_composition: body_connection не читается как "
            "физическая связь носителя с телом/одеждой (нет ни маркера "
            "механики контакта, ни слов носителя) — H5")
    # противоречивая камера
    fs = (values.get("framing_support") or "").lower()
    if fs:
        for a, b in _FRAMING_ANTONYMS:
            if a in fs and b in fs:
                problems.append(
                    "rplus_composition: framing_support несёт "
                    f"противоречие «{a}» × «{b}» одновременно (H5)")
                break
    claim = concept.get("exposure_intent")
    if claim and claim != "R+" and claim != "R":
        problems.append(
            f"rplus_composition без заявки R+/R (факт {claim}): "
            "композиционная логика R+ вне заявки — планировочная "
            "проверка, не гейт рейтинга")
    return problems


def _exp_has_new_schema(hyp: dict) -> bool:
    return any(hyp.get(k) for k in EXP_NEW_KEYS)


def exp_planning_check(concept: dict, slot: dict | None = None) -> list[str]:
    """WARN-гейт схемы EXP-планирования (PART V + H4).

    Активируется ТОЛЬКО новыми ключами exp_hypothesis (question/
    pos_expression/falsification): старая схема (T5-55 и история)
    инертна. Проверяет:
      - полноту новой схемы (все три ключа заполнены);
      - pos_expression (английская переменная) РЕАЛЬНО присутствует в
        POS слота (урок E1: переменная жила только в THESIS — рендерер
        её не читал). H4: сверка против ФИНАЛЬНОГО pos_text
        подготовленного слота (после ВСЕЙ проводки рецепта/Species);
        слот без pos_text (не подготовлен) — прежняя сверка по юнитам
        полей (обратная совместимость);
      - H4: атомарность главной переменной — не «ложная уверенность»:
        явный список variables > 1 элемента — WARN; compound-эвристика
        (две независимые клаузы в pos_expression без общих слов) — WARN
        NEEDS AUTHOR REVIEW (машинно недоказуемая семантика честно
        уходит на авторский разбор, а не подавляется).
    """
    hyp = concept.get("exp_hypothesis")
    if not hyp or not isinstance(hyp, dict):
        return []
    if not _exp_has_new_schema(hyp):
        return []
    cid = concept.get("id")
    problems: list[str] = []
    for key in EXP_NEW_KEYS:
        if not (hyp.get(key) or "").strip():
            problems.append(
                f"exp_plan: нет «{key}» — схема EXP неполна (вопрос/"
                "английская переменная для POS/условия опровержения; "
                "урок T5-55: задача без проверяемой постановки — "
                "не эксперимент)")
    pe = (hyp.get("pos_expression") or "").strip()
    if pe and slot is not None:
        # H4: приоритет — ФИНАЛЬНЫЙ подготовленный POS (после проводки);
        # юниты полей — fallback для неподготовленного слота
        pos_text = (slot.get("pos_text") or "").lower()
        if pos_text:
            present = re.sub(r"\s+", " ", pe.lower()).strip() in pos_text
        else:
            pos_units = [u for field in ("quality", "subject", "identity",
                                         "body", "wardrobe", "weave", "action",
                                         "scene", "camera", "style", "prose")
                         for u in ((slot.get("pos") or {}).get(field) or [])]
            flat = " ".join(pos_units).lower()
            present = (re.sub(r"\s+", " ", pe.lower()).strip()
                       in flat)
        if not present:
            problems.append(
                f"exp_plan: переменная «{pe}» отсутствует в POS слота — "
                "живёт только в THESIS (урок E1 T5-55: рендерер переменную "
                "не читал, слот потрачен)")
    # --- H4: атомарность главной переменной ---------------------
    # явный список переменных > 1 — машинная проверка
    variables = hyp.get("variables")
    if isinstance(variables, (list, tuple)) and len(variables) > 1:
        problems.append(
            f"exp_plan: «variables» перечисляет {len(variables)} "
            "переменных — EXP исследует ОДНУ главную переменную; "
            "независимые вопросы не объединяются в один слот (H4)")
    # compound-эвристика: «X and Y» без общих содержательных слов
    if pe:
        norm = re.sub(r"\s+", " ", pe.lower()).strip()
        for sep in (" and ", " + ", "; ", " also "):
            if sep in norm:
                parts = [p.strip() for p in norm.split(sep) if p.strip()]
                if len(parts) >= 2:
                    words = [{w for w in re.findall(r"[a-z-]+", p)
                              if w not in _EN_STOP}
                             for p in parts[:2]]
                    if all(words) and not (words[0] & words[1]):
                        problems.append(
                            f"exp_plan: pos_expression «{pe[:60]}» "
                            "выглядит compound-постановкой (две "
                            "независимые клаузы без общих слов) — NEEDS "
                            "AUTHOR REVIEW: одна EXP = одна переменная; "
                            "машинно атомарность не доказывается (H4)")
                        break
    return problems


def _pe_tokens(h: dict) -> set[str]:
    """Содержательные токены pos_expression (английские, без стоп-слов).

    H4: паринг/дедуп на нормализованной переменной — синонимичные
    формулировки ловятся; ОДНО общее тематическое слово два РАЗНЫХ
    теста не склеивает (jaccard по объединению, не пересечение)."""
    return {w for w in re.findall(r"[a-z-]+",
                                   (h.get("pos_expression") or "").lower())
            if w not in _EN_STOP and len(w) > 2}


def _pe_same_variable(ha: dict, hb: dict) -> bool:
    """Одна и та же переменная: дословное совпадение ИЛИ jaccard ≥ 0.75
    по нормализованным содержательным токенам (синонимичные
    формулировки expression — одна переменная; порог по объединению
    держит разные переменные с общим словом раздельными)."""
    a = (ha.get("pos_expression") or "").strip()
    b = (hb.get("pos_expression") or "").strip()
    if not a or not b:
        return False
    if re.sub(r"\s+", " ", a.lower()) == re.sub(r"\s+", " ", b.lower()):
        return True
    ta, tb = _pe_tokens(ha), _pe_tokens(hb)
    if not ta or not tb:
        return False
    return len(ta & tb) / len(ta | tb) >= 0.75


def exp_pairing_check(contract: dict) -> list[str]:
    """WARN-гейт дублей исследовательских задач (PART V + H4).

    Два EXP-слота с (почти) одинаковой постановкой — два слота без
    двух ответов (урок T5-55: E1/E1b, E2/E2b — «почти буквальные
    вариации»). Проверяются ТОЛЬКО концепты новой схемы EXP (новые
    ключи присутствуют): история инертна. Каждая EXP — самостоятельная
    задача с собственной переменной.

    H4 (CORE HARDENING): переменная определяется НОРМАЛИЗОВАННО —
    синонимичные формулировки expression (jaccard ≥ 0.75) тоже одна
    переменная, а не только дословная строка; при этом два ДРУГИХ
    теста с одним общим тематическим словом не склеиваются (порог по
    объединению). Дубль = одна переменная И похожий вопрос (≥0.6
    общих содержательных слов меньшего множества — ужесточён с 0.7:
    повтор одной задачи при вариативной формулировке вопроса).
    """
    exps = [c for c in contract.get("concepts") or []
            if c.get("exp_hypothesis")
            and isinstance(c.get("exp_hypothesis"), dict)
            and _exp_has_new_schema(c["exp_hypothesis"])]
    problems: list[str] = []
    # стоп-слово русского вопроса (предлоги/союзы — не содержание)
    _ru_stop = {"как", "на", "в", "и", "с", "со", "от", "до", "при",
                "что", "если", "ли", "же", "не", "а", "но", "или", "по",
                "за", "из", "у", "к", "о", "для", "между", "влияет",
                "влияетли"}

    def _qwords(h: dict) -> set[str]:
        return {w for w in re.findall(r"[a-zа-яё]+",
                                      (h.get("question") or "").lower())
                if w not in _ru_stop}
    for i, a in enumerate(exps):
        for b in exps[i + 1:]:
            ha, hb = a["exp_hypothesis"], b["exp_hypothesis"]
            wa, wb = _qwords(ha), _qwords(hb)
            if not wa or not wb:
                continue
            common = wa & wb
            # одна переменная (нормализованно, H4) И похожий вопрос
            same_var = _pe_same_variable(ha, hb)
            if (same_var and common
                    and len(common) / min(len(wa), len(wb)) >= 0.6):
                problems.append(
                    f"exp_plan: {a.get('id')} и {b.get('id')} — почти "
                    "одна исследовательская задача (одна переменная, "
                    "похожий вопрос): урок T5-55 — пара вариаций тратит "
                    "два слота; каждой EXP — собственный вопрос и "
                    "переменную")
    return problems

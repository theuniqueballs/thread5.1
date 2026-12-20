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

# PART V: новые ключи схемы EXP-гипотезы (поверх exp_hypothesis V2)
EXP_NEW_KEYS = ("question", "pos_expression", "falsification")


def rplus_composition_check(concept: dict) -> list[str]:
    """WARN-гейт композиционной логики R+ концепта (PART IV).

    Активируется ТОЛЬКО присутствием поля rplus_composition —
    исторические концепты поля не несут, проверка молчит (артефакты
    байт-в-байт). Неполная схема — громкие WARN композитору; полная —
    молча (шаблона нет: логика у каждого слота своя).
    """
    rc = concept.get("rplus_composition")
    if not rc:
        return []
    if not isinstance(rc, dict):
        return [f"{concept.get('id')}: rplus_composition не словарь"]
    problems: list[str] = []
    for key in RPLUS_COMPOSITION_KEYS:
        if not (rc.get(key) or "").strip():
            problems.append(
                f"rplus_composition: нет «{key}» — собственная визуальная "
                "логика R+ слота неполна (носитель/положение/связь с "
                "телом/читаемость/поддержка кадра; §2.1 постмортема T5-55)")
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
    """WARN-гейт схемы EXP-планирования (PART V).

    Активируется ТОЛЬКО новыми ключами exp_hypothesis (question/
    pos_expression/falsification): старая схема (T5-55 и история)
    инертна. Проверяет:
      - полноту новой схемы (все три ключа заполнены);
      - pos_expression (английская переменная) РЕАЛЬНО присутствует в
        POS слота (урок E1: переменная жила только в THESIS — рендерер
        её не читал);
      - одна основная переменная (pos_expression — одна постановка, не
        список из нескольких независимых вопросов).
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
        pos_units = [u for field in ("quality", "subject", "identity",
                                     "body", "wardrobe", "weave", "action",
                                     "scene", "camera", "style", "prose")
                     for u in ((slot.get("pos") or {}).get(field) or [])]
        flat = " ".join(pos_units).lower()
        norm = re.sub(r"\s+", " ", pe.lower()).strip()
        if norm and norm not in flat:
            problems.append(
                f"exp_plan: переменная «{pe}» отсутствует в POS слота — "
                "живёт только в THESIS (урок E1 T5-55: рендерер переменную "
                "не читал, слот потрачен)")
    return problems


def exp_pairing_check(contract: dict) -> list[str]:
    """WARN-гейт дублей исследовательских задач (PART V).

    Два EXP-слота с (почти) одинаковой постановкой — два слота без
    двух ответов (урок T5-55: E1/E1b, E2/E2b — «почти буквальные
    вариации»). Проверяются ТОЛЬКО концепты новой схемы EXP (новые
    ключи присутствуют): история инертна. Каждая EXP — самостоятельная
    задача с собственной переменной.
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
            # почти один вопрос: ≥70% меньшего множества содержательных
            # слов И та же переменная pos_expression
            same_var = (ha.get("pos_expression") or "").strip() \
                == (hb.get("pos_expression") or "").strip()
            if (same_var and common
                    and len(common) / min(len(wa), len(wb)) >= 0.7):
                problems.append(
                    f"exp_plan: {a.get('id')} и {b.get('id')} — почти "
                    "одна исследовательская задача (одна переменная, "
                    "похожий вопрос): урок T5-55 — пара вариаций тратит "
                    "два слота; каждой EXP — собственный вопрос и "
                    "переменную")
    return problems

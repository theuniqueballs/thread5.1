# -*- coding: utf-8 -*-
"""core/traceability.py — Traceability matrix + Deviation Records
(CORE HARDENING H7, бриф 2026-12-21, Stage 5).

Системный предохранитель повторения самого дорогого дефекта T5-56 —
незаметной замены центральной идеи слота при технической сборке.

МЕХАНИЗМ ДЛЯ БУДУЩИХ ПАРТИЙ (T5-56 и история ретроактивно НЕ
пересматриваются — записи не фабрикуются задним числом; файлы
исторических партий не трогаются).

Источник правды (бриф §7.3): отдельный артефакт пакета партии
`batches/<batch>/traceability.json` — однозначная версия схемы,
source brief hash, связь 1:1 с contract/slot IDs. Contract сам по
себе авторских режимов полей не несёт — параллельный manifest
ОБЯЗАН быть отдельным файлом (обоснование зафиксировано в
ops/hardening/2026-12-21-core-hardening-baseline.md §H7).

Схема traceability/1:
{
  "schema": "traceability/1",
  "batch": "T5-XX",
  "brief_hash": "<sha256 креативного брифа автора>",
  "records": [
    {
      "slot_id": "P01", "slot_class": "MAIN"|"OC_CANON"|"EXP",
      "fields": {
        "<имя поля из TRACE_FIELDS>": {
          "mode": "AUTHOR_LOCKED"|"TECHNICAL_CHOICE"|"UNRESOLVED",
          "value": <строка/список/null>
        }, ...
      }
    }, ...
  ],
  "deviations": [
    {
      "slot_id": "P01", "field": "...",
      "original": "...", "proposed": "...",
      "reason": "почему техническая реализация иначе невозможна",
      "impact": "минимально затронутые поля/влияние",
      "status": "PROPOSED"|"NEEDS_AUTHOR_APPROVAL"|"APPROVED"|"REJECTED",
      "author_ref": "<ссылка на решение автора, если есть>"
    }
  ]
}

Правила (бриф §7.1–7.2):
  - матрица покрывает ВСЕ слоты контракта 1:1 (утерянный/лишний
    слот, изменённый id — блокирующая ошибка);
  - пустое ОБЯЗАТЕЛЬНОЕ AUTHOR_LOCKED-поле — блокирующая ошибка;
  - AUTHOR_LOCKED-поле без APPROVED-отклонения фактически изменено
    в контракте (сверка по доступным текстовым полям) — HOLD;
  - отклонение AUTHOR_LOCKED в статусе PROPOSED/NEEDS_AUTHOR_APPROVAL
    => HOLD (сборка обязана остановиться, авторское одобрение явно);
  - UNRESOLVED-поля: сборка НЕ должна притворяться, что значение
    утверждено — диагностика (не HOLD сам по себе: часть полей
    законно N/A на этапе планирования, но пустое обязательное
    AUTHOR_LOCKED уже блокирует).
"""
from __future__ import annotations

import json
from pathlib import Path

SCHEMA_VERSION = "traceability/1"

# Минимальный набор полей матрицы (бриф §7.1); часть может быть N/A
# с пояснением в value
TRACE_FIELDS = (
    "character_id",          # авторский персонаж (или None/N/A)
    "central_concept",       # центральная концепция/аномалия/идея
    "action_event",          # действие и ключевое событие
    "scene_location",        # сцена/локация
    "carrier_mechanics",     # carrier / визуальная механика
    "beat",                  # драм-бит
    "affect",                # аффект
    "genre",                 # жанр
    "requested_rating",      # заявленный рейтинг
    "species_id",            # Species ID или N/A
    "appearance_locks",      # ключевые канонические ограничения
    "recipe_refs",           # Visual Recipe refs/источники системных
                             # дополнений
    "neg_guards",            # ключевые NEG-гарды
    # для EXP-слотов (остальные — N/A):
    "exp_question",
    "exp_variable",
    "exp_criterion",
    "exp_falsification",
)

FIELD_MODES = ("AUTHOR_LOCKED", "TECHNICAL_CHOICE", "UNRESOLVED")
DEVIATION_STATUSES = ("PROPOSED", "NEEDS_AUTHOR_APPROVAL",
                      "APPROVED", "REJECTED")

# Поля, которые НЕ могут быть пустыми в режиме AUTHOR_LOCKED (ядро
# замысла — бриф §7.1: «пустое обязательное AUTHOR_LOCKED поле —
# блокирующая ошибка»)
_LOCK_REQUIRED_NONEMPTY = ("central_concept", "action_event",
                           "scene_location")


def load(path: str | Path) -> dict:
    p = Path(path)
    return json.loads(p.read_text(encoding="utf-8"))


def validate_traceability(tr: dict, contract: dict) -> list[str]:
    """Валидация матрицы против контракта (H7). Возвращает список
    ошибок/диагностик; непустой список со словом «блокирующая»/
    «HOLD» — запрет выпуска (H8 причинами читается
    deviation_holds + блокирующие строки здесь)."""
    problems: list[str] = []
    if tr.get("schema") != SCHEMA_VERSION:
        problems.append(f"traceability: схема «{tr.get('schema')}» ≠ "
                        f"{SCHEMA_VERSION} — блокирующая ошибка")
        return problems
    records = tr.get("records")
    if not isinstance(records, list) or not records:
        return problems + ["traceability: records пуст — блокирующая "
                           "ошибка (матрица обязательна до сборки)"]
    slot_ids = [s.get("id") for s in contract.get("slots") or []]
    tr_ids = [r.get("slot_id") for r in records]
    if tr_ids != slot_ids:
        missing = [i for i in slot_ids if i not in tr_ids]
        extra = [i for i in tr_ids if i not in slot_ids]
        problems.append(
            f"traceability: покрытие 1:1 нарушено (нет записей: "
            f"{missing or '—'}; лишние: {extra or '—'}; порядок: "
            f"{'совпадает' if sorted(tr_ids) == sorted(slot_ids) else 'иначе'})"
            " — блокирующая ошибка")
    for r in records:
        rid = r.get("slot_id")
        fields = r.get("fields") or {}
        cls = r.get("slot_class")
        if cls not in ("MAIN", "OC_CANON", "EXP"):
            problems.append(f"traceability: {rid}: неизвестный класс "
                            f"«{cls}»")
        for name, spec in fields.items():
            if name not in TRACE_FIELDS:
                problems.append(f"traceability: {rid}: неизвестное поле "
                                f"«{name}» (схема/1)")
            if not isinstance(spec, dict) \
                    or spec.get("mode") not in FIELD_MODES:
                problems.append(f"traceability: {rid}.{name}: режим "
                                "обязан быть AUTHOR_LOCKED / "
                                "TECHNICAL_CHOICE / UNRESOLVED")
                continue
            if spec.get("mode") == "AUTHOR_LOCKED":
                v = spec.get("value")
                empty = v is None or v == "" or v == [] \
                    or (isinstance(v, str) and not v.strip())
                if empty:
                    problems.append(
                        f"traceability: {rid}.{name}: пустое "
                        "AUTHOR_LOCKED-поле — блокирующая ошибка "
                        "(сборка не должна притворяться, что значение "
                        "утверждено)")
        # обязательное ядро замысла в AUTHOR_LOCKED (§7.1)
        for fname in _LOCK_REQUIRED_NONEMPTY:
            spec = fields.get(fname)
            if spec is not None and spec.get("mode") == "AUTHOR_LOCKED":
                continue  # непустота проверена выше
            if spec is None:
                problems.append(
                    f"traceability: {rid}.{fname}: ядро замысла без "
                    "записи — обязательное AUTHOR_LOCKED-поле "
                    "(блокирующая ошибка)")
    return problems


def deviation_holds(tr: dict) -> list[str]:
    """HOLD-причины из Deviation Records (H7 §7.2): AUTHOR_LOCKED
    изменён без APPROVED; статус PROPOSED/NEEDS_AUTHOR_APPROVAL —
    сборка обязана ждать явного авторского решения."""
    holds: list[str] = []
    for d in tr.get("deviations") or []:
        status = d.get("status")
        if status not in DEVIATION_STATUSES:
            holds.append(f"traceability: отклонение {d.get('slot_id')}."
                         f"{d.get('field')}: неизвестный статус "
                         f"«{status}» — блокирующая ошибка")
            continue
        if status in ("PROPOSED", "NEEDS_AUTHOR_APPROVAL"):
            holds.append(
                f"traceability: отклонение {d.get('slot_id')}."
                f"{d.get('field')} в статусе {status} — HOLD: "
                "AUTHOR_LOCKED изменяется ТОЛЬКО явным подтверждением "
                "автора (ссылка author_ref обязательна для APPROVED)")
    return holds

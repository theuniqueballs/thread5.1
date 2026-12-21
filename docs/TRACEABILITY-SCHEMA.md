# TRACEABILITY MATRIX & DEVIATION RECORDS — схема/1

**CORE HARDENING H7 (бриф 2026-12-21, Stage 5).** Механизм сохранения
авторского замысла на пути `author brief → slot → final prompt` для
БУДУЩИХ партий. Исторические партии (T5-42-beta…T5-56) ретроактивно не
пересматриваются — записи задним числом не фабрикуются.

## 1. Зачем

Самый дорогой дефект T5-56 — незаметная замена центральной идеи слота
при технической сборке. Матрица делает каждое поле слота
атрибутированным (кто задал значение) и любое отклонение от
автор-локированных полей — ЯВНЫМ, с обязательным подтверждением автора.

## 2. Файл и размещение

`batches/<batch>/traceability.json` — артефакт пакета партии.
Обоснование отдельного файла (бриф §7.3): contract уже существует, но
авторских режимов полей не несёт; копировать канон/контракт в
параллельный реестр запрещено — файл — карта режимов поверх
существующих источников, однозначной версии схемы, с brief hash и
связью 1:1 с contract/slot IDs.

```json
{
  "schema": "traceability/1",
  "batch": "T5-57",
  "brief_hash": "<sha256 креативного брифа автора>",
  "records": [
    {
      "slot_id": "P01",
      "slot_class": "MAIN",
      "fields": {
        "central_concept": {"mode": "AUTHOR_LOCKED", "value": "..."},
        "action_event":    {"mode": "AUTHOR_LOCKED", "value": "..."},
        "scene_location":  {"mode": "AUTHOR_LOCKED", "value": "..."},
        "carrier_mechanics": {"mode": "AUTHOR_LOCKED", "value": "..."},
        "beat":            {"mode": "TECHNICAL_CHOICE", "value": "deal"},
        "affect":          {"mode": "UNRESOLVED", "value": null},
        "species_id":      {"mode": "TECHNICAL_CHOICE", "value": "R37"},
        "exp_question":    {"mode": "AUTHOR_LOCKED", "value": "N/A — MAIN"}
      }
    }
  ],
  "deviations": []
}
```

## 3. Поля матрицы (минимум)

`character_id` · `central_concept` · `action_event` · `scene_location` ·
`carrier_mechanics` · `beat` · `affect` · `genre` · `requested_rating` ·
`species_id` · `appearance_locks` · `recipe_refs` · `neg_guards` ·
`exp_question` · `exp_variable` · `exp_criterion` · `exp_falsification`.
Часть полей законно `N/A` (EXP-поля у MAIN-слота и наоборот) — с
пояснением в `value`.

## 4. Режимы полей

- **AUTHOR_LOCKED** — менять БЕЗ авторского approval нельзя. Пустое
  обязательное поле в этом режиме — блокирующая ошибка. Ядро замысла
  (`central_concept`, `action_event`, `scene_location`) обязано быть
  AUTHOR_LOCKED.
- **TECHNICAL_CHOICE** — исполнитель вправе выбрать техническую
  формулировку/реализацию в пределах сохранения смысла.
- **UNRESOLVED** — значение ещё не выбрано; сборка НЕ должна
  притворяться, что оно утверждено.

## 5. Deviation Record

Любое отклонение от AUTHOR_LOCKED — отдельная запись:

```json
{
  "slot_id": "P01", "field": "scene_location",
  "original": "авторская формулировка", "proposed": "технический вариант",
  "reason": "почему иначе невозможно/конфликтует",
  "impact": "минимально затронутые поля и влияние",
  "status": "PROPOSED | NEEDS_AUTHOR_APPROVAL | APPROVED | REJECTED",
  "author_ref": "ссылка на решение автора (для APPROVED)"
}
```

- `PROPOSED` / `NEEDS_AUTHOR_APPROVAL` на AUTHOR_LOCKED ⇒ **HOLD**
  (сборка останавливается до явного решения);
- `APPROVED` требует `author_ref` на конкретное решение автора;
- грамматическая нормализация смысла допустима без записи, если
  сохраняет смысл и видна в diff; смена события/механики/носителя/
  визуального акцента/вопроса эксперимента записью обязательна.

## 6. Валидация

`core/traceability.py::validate_traceability(tr, contract)` —
`tools/t5.py` / тесты / `core/readiness.py`:
- покрытие 1:1 (утерянный/лишний/переименованный слот — блокирующая
  ошибка);
- режимы/статусы из допустимых множеств;
- пустые AUTHOR_LOCKED — блокирующая ошибка;
- `deviation_holds(tr)` — HOLD-причины для readiness (H8).

Readiness-отчёт (H8) читает эти сигналы: неутверждённое отклонение или
неполная матрица → `ENGINEERING_READINESS: HOLD`.

## 7. Прецедент использования

Интеграционные тесты: `tests/test_readiness_traceability_2026_12_21.py`
(покрытие 1:1, пустой AUTHOR_LOCKED, PROPOSED→HOLD, APPROVED без HOLD,
готовность сборки mini-контракта с матрицей).

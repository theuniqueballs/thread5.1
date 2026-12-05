# THREAD 5.1

Новый дом проекта THREAD5 — осмотр и подготовка к поэтапной перестройке (Phase II: Total Reconstruction).

Залит: 2026-12-06, из рабочего среза `theuniqueballs/thread5` @ `2021fac` (2026-12-05, чистое дерево, HEAD upstream).

## Структура (пополняется партиями)

| Путь | Что это | Статус |
|---|---|---|
| `phase2-deliverables/` | Total System Audit 2026-12-05 + Phase II отчёты II-01…II-10 + бриф Phase II | залито 2026-12-06 |
| `thread5/` | снимок проекта: код, docs, specs, батчи, вердикты, SOK, тесты | пополняется батчами |
| `tools/` | скрипты аудита и конвертации (docx→md и др.) | ожидает |
| `SNAPSHOT-MANIFEST.txt` | полный инвентарь среза: 969 файлов с размерами | ожидает |
| `UPLOAD-INSTRUCTIONS.md` | как доставить остатки | залито |

## Ограничения канала API-заливки (почему не всё сразу)

- бинарные рендеры (.webp/.png/.jpg) — 89 файлов, 21.2 МБ — через API не передаются; только git push с машины;
- отдельные тексты крупнее ~110 КБ (`specs/camera.json` 1.9 МБ, `tools/gates.py` 331 КБ, `poses/palettes/pools/gates.json` и др.);
- объёмные директории (`batches/` 6.7 МБ, `tests/`, `mini-services/`, `bot-forge/`, `archive/`, `specs/gate-receipts/`, `special/`) — доставляются партиями в следующих сессиях.

Полный срез одним файлом: `thread-5.1-upload.zip` (45.6 МБ, 969 файлов) — инструкция по установке в `UPLOAD-INSTRUCTIONS.md`.

## Рабочее состояние проекта на момент среза

- последний батч T5-41 «BIZZARE GUILD» (33 слота, PASS 0F/182W, гейты 1.38.0, guest-roster 1.3.0);
- активные документы: `docs/PLAN-5.5-RECONSTRUCTION.md`, Phase II отчёты II-01…II-10 (в `phase2-deliverables/`);
- следующий этап по Phase II: бэклог II-10 (первый блок реализации).

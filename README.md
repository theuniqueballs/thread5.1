# THREAD 5.1

Новый дом проекта THREAD5 — V2 Beta (EXECUTION MODE, сборка 2026-12-06).

| Путь | Что это | Статус |
|---|---|---|
| `phase2-deliverables/` | Total System Audit 2026-12-05 + Phase II отчёты II-01…II-10 | залито 2026-12-06 |
| `thread5/` | полный исторический снимок V1 (935 файлов, манифест `SNAPSHOT-MANIFEST.txt`) | импорт 2026-12-06, read-only |
| `schemas/` · `data/` · `core/` · `tools/` · `tests/` | V2 Beta Core: персонажи, концепции, грамматика, качество, партия, LAB | сборка 2026-12-06 |
| `batches/T5-42-beta/` | первый V2-батч: DUNGEON DUNGEON · CLOCK · R+ VOLT (33 слота) | PASS 0F/2W, ждёт рендеров и вердиктов |
| `docs/V2-CORE.md` | компактная документация ядра (решения, конвейер, CLI) | живой |

## Быстрый старт

```bash
python3 tools/t5.py migrate && python3 tools/t5.py validate   # ядро + проекции
python3 tools/t5.py build T5-42-beta                          # партия: PASS
python3 -m unittest discover -s tests                         # 32 OK
```

Требование: полный срез V1 в `thread5/` (источник миграций) и Python 3.12+
(jsonschema — для контракта).

## Правила дома

- `thread5/` — история: не переписывается (AGENTS V1 №3 действует и здесь).
- Канон меняет только автор/писец по приказу; вердикты — append-only.
- Полная карта владения и решений — `docs/V2-CORE.md` и Phase II доки.

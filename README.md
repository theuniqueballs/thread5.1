# THREAD 5.1

Новый дом проекта THREAD5 — V2 Beta (EXECUTION MODE, сборка 2026-12-06).

| Путь | Что это | Статус |
|---|---|---|
| `phase2-deliverables/` | Total System Audit 2026-12-05 + Phase II отчёты II-01…II-10 | залито 2026-12-06 |
| `thread5/` | полный исторический снимок V1 (935 файлов, манифест `SNAPSHOT-MANIFEST.txt`) | импорт 2026-12-06, read-only |
| `schemas/` · `data/` · `core/` · `tools/` · `tests/` | V2 Beta Core: персонажи, концепции, грамматика, качество, партия, LAB | сборка 2026-12-06 |
| `batches/T5-42-beta/` | первый V2-батч: DUNGEON DUNGEON · CLOCK · R+ VOLT (33 слота) | ЗАМОРОЖЕН (post-flight 2026-12-06, verify-only) |
| `batches/T5-43/` | DEEP DIVE IN THE ABYSS · CLOCK · R+ VOLT (21 MAIN из фонда + 3 OC-предложение + 9 EXP) | DRAFT — AWAITING OC APPROVAL |
| `reports/` · `ops/` | аудит каталога поз, предложение A+B · вечернее обслуживание (cron-тексты) | 2026-12-06 |
| `docs/V2-CORE.md` | компактная документация ядра (решения, конвейер, CLI) | живой |

## Быстрый старт

```bash
python3 tools/t5.py migrate && python3 tools/t5.py validate   # ядро + проекции
python3 tools/t5.py build T5-42-beta                          # заморожена: verify-only
python3 tools/t5.py build T5-43                               # DRAFT: FAIL=1 «AWAITING OC APPROVAL»
python3 -m unittest discover -s tests                         # 91 OK
```

Требование: полный срез V1 в `thread5/` (источник миграций) и Python 3.12+
(jsonschema — для контракта).

## Правила дома

- `thread5/` — история: не переписывается (AGENTS V1 №3 действует и здесь).
- Канон меняет только автор/писец по приказу; вердикты — append-only.
- OC Canon topics are independent from the main batch theme. — три
  индивидуальные темы OC CANON самостоятельны относительно MAIN-темы
  (контракт `oc_topics`, гейт `check_oc_topics`; ADDENDUM №6, 2026-12-12).
- Полная карта владения и решений — `docs/V2-CORE.md` и Phase II доки.

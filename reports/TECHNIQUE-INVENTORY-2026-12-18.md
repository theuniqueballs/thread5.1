# T5-54 · КАРТА ВОССТАНОВЛЕНИЯ ТЕХНИК (директива ILON «VOLT RESTORE + IRA DOMINI LAB», 2026-12-18)

## Источники (активные · неактивные · экспериментальные · исторические)
| Источник | Записей | Статус |
|---|---|---|
| `data/rplus-calibration/techniques.json` | 229 | активный каталог R+ Lab |
| `data/rplus-calibration/combos.json` | 50 | реестр рецептов C01–C50 |
| `data/rplus-calibration/fet-directions.json` | 50 | реестр FET-01..50 |
| `data/rplus-calibration/oracle-seeds.json` | 60 | реестр сидов S01–S60 |
| `research/rplus-erotic-oracle/completion/fragments.json` | 124 | фрагменты промптов (категории) |
| `data/rplus-calibration/canon.json` | 34 | канон Коула A1–A34 (рабочий словарь механик) |
| `author_deltas` | — | авторские дельты калибровки (история) |
| `thread5/specs/rating-techniques.json (READ ONLY)` | True | исторический снимок V1 |
| `thread5/specs/rating-recipes.json (READ ONLY)` | True | исторический снимок V1 |

## Канон Коула A1–A34: полный маршрут (реестр → POS → промпт → NEG)
Закрыт маршрут у **34 из 34** механик (carrier/object классы проходят §1; все узнаются детектором; все переживают assemble_pos; NEG-конфликтов нет).

| Код | Механика | Класс | §1 | Детект | Промпт | NEG |
|---|---|---|---|---|---|---|
| A1 | Handbra | carrier | ok | да | да | да |
| A2 | Tape / pasties / tape-X | carrier | ok | да | да | да |
| A3 | Одна лента | carrier | ok | да | да | да |
| A4 | Волосы-штрана на груди | carrier | ok | да | да | да |
| A5 | Маленький объект + много груди | object | ok | да | да | да |
| A6 | Strap / ribbon на голом | carrier | ok | да | да | да |
| A7 | Пар / тень-полоса | carrier | ok | да | да | да |
| A8 | Open shirt bare | bare-state | missing_carrier | да | да | да |
| A9 | Half-peel к поясу | bare-state | missing_carrier | да | да | да |
| A10 | Wet shirt | bare-state | missing_carrier | да | да | да |
| A11 | Sling / micro bikini | carrier | ok | да | да | да |
| A12 | Жёсткий underboob | carrier | ok | да | да | да |
| A13 | Молния почти до пупка + открыто | bare-state | missing_carrier | да | да | да |
| A14 | Сильный clothing damage | carrier | ok | да | да | да |
| A15 | Cleavage tunnel | exposure | missing_carrier | да | да | да |
| A16 | Сочный cameltoe крупно | exposure | missing_bare | да | да | да |
| A17 | Kneel + носитель | carrier | ok | да | да | да |
| A18 | Cupless + tape | carrier | ok | да | да | да |
| A19 | Chest harness only | carrier | ok | да | да | да |
| A20 | Shibari chest | carrier | ok | да | да | да |
| A21 | Shirt lift mid | bare-state | ok | да | да | да |
| A22 | Track jacket open, zero under | bare-state | missing_carrier | да | да | да |
| A23 | Arm-under / breast shelf + cover | carrier | ok | да | да | да |
| A24 | Oppai rest / desk press + cover | carrier | ok | да | да | да |
| A25 | Glass press | exposure | missing_carrier | да | да | да |
| A26 | Oil + micro cover | carrier | ok | да | да | да |
| A27 | Tanlines + micro | carrier | ok | да | да | да |
| A28 | Bikini untied held (→ handbra) | carrier | ok | да | да | да |
| A29 | Bandage chest strips | carrier | ok | да | да | да |
| A30 | Opaque slime/gel strand | carrier | ok | да | да | да |
| A31 | From-below heavy cleavage | carrier | ok | да | да | да |
| A32 | Arms squeeze + open + носитель | carrier | ok | да | да | да |
| A33 | Paizuri-imply framing без X | carrier | ok | да | да | да |
| A34 | After-sex aesthetic + носитель | carrier | ok | да | да | да |

## Каталог R+ Lab (229) и рецепты Oracle (50)
- каталог: 229 записей, фрагменты проверены на выживание в промпте: 229; доступность в UI — через /api/t5/rplus (R+ Lab, выбор реален, вердикты автора хранятся отдельно)
- рецепты C01–C50: строки читаемости переживают сборку у 50 из 50

## Видимость сосков/ареол (восстановленная возможность)
- явная экспозиция areola → band **X (120)** — закон «видно соски = 120 — состояние»
- контекстная видимость (tape-контекст) не X: **да**
- NEG-2 база чиста (areola/pink nipples — только локальный цвет-гард силуэта, не анатомический запрет); LAW3 ловит подавление заявленного механизма

## Пробелы: не обнаружено — все источники в контуре

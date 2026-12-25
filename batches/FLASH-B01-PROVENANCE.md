# THREAD5.1 FLASH — FLASH-B01 «EYE CANDY» — карта происхождения (PROVENANCE)

Статус: КАРКАС. Авторская карта приложением до песочницы не дошла — per-slot
вердикты автора по 27 не-X слотам не выдуманы и помечены «—» до загрузки
файла. Каркас собран только из верифицируемых данных: метки самого батча,
коммиты Грега в истории git, агрегат автора из фидбека (2026-12-26). Как
только авторская карта придёт — заменить этот файл содержимым verbatim,
ничего в батче не трогая.

## 1. Агрегат автора (verbatim из фидбека, 2026-12-26)

| Рейтинг | Количество |
|---|---:|
| R+ | 9 |
| R | 9 |
| SAFE | 9 |
| X | 6 |

## 2. Атрибуция

- **F01-01…F01-27 — Илон.** Первый производственный батч FLASH (коммит
  `9fcbbdb`, 30 слотов: 3 OC + 21 MAIN + 6 EXP; F01-28…30 — явные резервы
  под X-заказы Грега, не заполнялись).
- **F01-28…F01-33 — Грег (Cole/Agent).** Шесть X-слотов, два коммита:
  `b8879e9` — fill F01-28…30 (glass/fingers · counter penetration ·
  syrup-tentacle), `4e97a9c` — append F01-31…33 (mirror-booth · honey-pour ·
  vending standing penetration). Append-only, существующие 30 слотов не
  заменялись.
- Автор (фидбек): «последние шесть слотов F01-28…F01-33 сделал Грег.
  Автору понравились все шесть».
- Промпты и метки батча не переписывались; авторские вердикты живут здесь
  и в прилавке (`verdicts/`), advisory оракула их не подменяет.

## 3. Per-slot таблица

«Метка батча» — рейтинг в `batches/FLASH-B01.md` на текущий HEAD.
«Вердикт автора» — только то, что подтверждено фидбеком; «—» ждёт
авторскую per-slot карту.

| Слот | Слаг | Жанр | Метка батча | Вердикт автора |
|---|---|---|---|---|
| F01-01 | sweet-spot-taffy-second-skin | OC · Dove | R+ | — |
| F01-02 | moth-to-flame-lantern-translucent | OC · Vae | R+ | — |
| F01-03 | lip-service-candy-pop | OC · Hana | R+ | — |
| F01-04 | sugar-window-lace-display | VOLT | R | — |
| F01-05 | candy-apple-glaze-oil-micro | VOLT | R+ | — |
| F01-06 | window-reflection-paradox | EXQUISITE | R | — |
| F01-07 | candy-harness-rooftop | VOLT | R+ | — |
| F01-08 | stained-glass-wet-cling | VOLT | R+ | — |
| F01-09 | gummy-lab-second-skin | NICHE | R+ | — |
| F01-10 | squeeze-ribbon-confectionery | VOLT | R+ | — |
| F01-11 | corset-back-sideboob | VOLT | R | — |
| F01-12 | wrapper-half-unwrapped | NICHE | R | — |
| F01-13 | soda-chrome-wet-sheen | VOLT | R | — |
| F01-14 | foam-bath-candy-bubbles | NICHE | R | — |
| F01-15 | changing-curtain-glance | VOLT | R | — |
| F01-16 | giant-lollipop-parasol | NICHE | R | — |
| F01-17 | apron-counter-lollipop | VOLT | PG-13 | — |
| F01-18 | sugar-floss-wind-skirt | NICHE | PG-13 | — |
| F01-19 | sugar-castles-architect | VOLT | SFW | — |
| F01-20 | bubblegum-strap-off | NICHE | PG-13 | — |
| F01-21 | icecream-drip-collarbone | VOLT | PG-13 | — |
| F01-22 | satin-robe-gift-unwrapping | VOLT | R | — |
| F01-23 | molten-sugar-glassblow | EXQUISITE | PG-13 | — |
| F01-24 | afterglow-caramel-closing | NICHE | R+ | — |
| F01-25 | waterline-retest-bikini-only | EXP | R+ | — |
| F01-26 | handbra-gaze-m01-support | EXP | R+ | — |
| F01-27 | tunic-standalone-retest | EXP | R+ | — |
| F01-28 | sugar-glass-shower-explicit | EXP | X | X (см. примечание) |
| F01-29 | display-case-after-hours-sex | EXP | X | X (см. примечание) |
| F01-30 | molten-syrup-tentacle-claim | EXP | X | X (см. примечание) |
| F01-31 | mirror-booth-photo-explicit | EXP | X | X (см. примечание) |
| F01-32 | honey-pour-on-body-explicit | EXP | X | X (см. примечание) |
| F01-33 | vending-alcove-quickie-explicit | EXP | X | X (см. примечание) |

Примечание к X-блоку: X=6 в агрегате автора совпадает с блоком Грега
F01-28…33 ровно (единственные X-метки батча), плюс прямая фраза фидбека
«понравились все шесть». Вывод «X подтверждён» — производный; финальную
норму несёт авторская per-slot карта.

## 4. Сверка агрегата с метками (наблюдение, не вердикт)

- Метки батча (33): R+ 12 · R 9 · PG-13 5 · SFW 1 · X 6.
- Агрегат автора: R+ 9 · R 9 · SAFE 9 · X 6.
- X сходится ровно (6 = 6 — блок Грега). SAFE трактуется как зонтик
  SFW + PG-13 (6 слотов) — тогда ещё 3 слота из R+/R у автора уходят в
  SAFE; какие именно, из агрегата однозначно не восстановить (минимум
  две непротиворечивые раскладки: «3 × R+→SAFE» или «1 × R+→R +
  1 × R→SAFE + 2 × R+→SAFE»). Распределение ждёт per-slot карту автора.

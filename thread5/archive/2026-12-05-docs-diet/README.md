# ДИЕТА ДОКУМЕНТОВ — 2026-12-05

**Приказ автора (дословно):** «проработал систему на предмет
работоспособности, использования последних технологий, а так же - что у нас
нет никаких ненужных висяков. документов, которые висят мёртвым грузом и
занимают место для основной рабочей силы».

**Что это:** продолжение диеты правил 2026-11-29 (archive/2026-11-29-rules-diet):
одноразовые планы/подготовки, чьи уроки уже вшиты в живые носители, покидают
`docs/`. Файлы не удалены, а переехали сюда целиком — история живёт, свалка нет.

## Что переехало (3)

| Документ | Уроки живут где |
|---|---|
| DIRTY-AUDIT-2026-11-29.md | camera.json скелет-классы экспозиции + замок tests/python/test_dirty_audit.py (v1.26.0); колода Y перешита позже трижды: yCover (T5-38), Y RECOVERY §10 (y_assembly.pl_affect_sources), SYSTEM REPAIR AFTER T5-40 (gates 1.37.0). Отложенное условие «в архив после вердикта T5-37» устарело: вердикта T5-37 не будет, T5-38/39/40 отработали колоду по факту |
| PREP-T5-40-AFTER-HOURS.md | batches/T5-40/ (полный батч 33 слота, коммит 7b580c7); Guest System — specs/salon.json guest-roster; R+-матрица и приёмка — specs/rating-recipes.json (rplus_matrix, rplus_acceptance); Motion-эксперимент — bot-forge/bots/*/motion/; Forge-аудит — bot-forge/audits/2026-12-02-BOT-REVIEW/; системный постмортем — verdicts/T5-40-system-postmortem-20261203.md |
| CONCEPT-T5-40-AFTER-HOURS.md | batches/T5-40/00-brief.md (тема AFTER HOURS исполнена в брифе партии) + stories.md; концепт-аксиомы вошли в rplus_matrix |

## Что вырезано из дерева (рецидив снапшота T5-38, повтор вырезки 2026-11-23)

Снапшот песочницы 353097f («+50 файлов приложения») вернул хвосты, которые
хирургия тройного вердикта уже вырезала, — прилавок их не использует:

- `prisma/schema.prisma` — шаблон платформы; в package.json нет prisma,
  db:* скриптов нет, прилавок БД не использует (docs/TROUBLESHOOTING.md:
  «БД не нужна (Prisma вырезан 2026-11-23)»);
- `tests/database-runtime-build.sh` — тест мёртвого механизма: цель
  `.zscripts/database-runtime-build.sh` не существует (гитигнор + вырезан),
  CI-шаг db вырезан 2026-11-23 (комментарий в ci.yml строка 112);
- `examples/websocket/` — шаблон create-next-app, никем не используется
  (grep по src/tools/tests/docs пуст).

НЕ тронуты (проверено, живые): Caddyfile (платформенный механизм,
docs/ENGINEERING.md §222 — «не трогаем»), tests/python-runtime-build.sh и
tests/python-runtime-container.sh (живой CI + tests/README), renders/
(канон-эталон oc-canon.json), tools/out/ (рабочие квитанции renderqc),
mini-services/ (живые треки), EXP-PLAN-T5-39 и LAB-PLAN-T5-39 (живые планы —
EXP-структура заказана автором 2026-12-05), PLAN-5.5-RECONSTRUCTION (волна 3
открыта), ARS-NOVEAU.md + docs/ars/ (живая навигация).

## Аудит работоспособности (та же смена)

- Прогоны: python 627 OK · bun 159/0 · валидатор PASS · tsc 0 · eslint 0 ·
  сервер :3000 → 200 · СОК-полка (клавиша 8) отвечает.
- Стек свежий: Next.js 16.1.1 · React 19 · Tailwind 4 · bun 1.3.14;
  устарели только минорные патчи @radix-ui/* (обновление — по слову автора,
  CI заморожен bun.lock --frozen-lockfile).
- Открытые хвосты (не висяки, а работа): валидатор №16 — 48 trial-палитр
  старше 2 партий (правило промоции), гейт-долг 25 секций без прямого теста,
  призраки t5delivery: T5-37 ready с 2026-11-30 · T5-39 ready · T5-40 ready.

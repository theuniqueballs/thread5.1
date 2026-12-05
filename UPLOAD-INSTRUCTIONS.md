# THREAD 5.1 — доставка остатков среза

Срез: 969 файлов, 45.6 МБ (`thread-5.1-upload.zip`, v2 — без node_modules).
Через API-канал заливки (плагин GitHub) проходят тексты ≤ ~110 КБ; бинарники и крупные файлы — только через git push с машины (ниже).

## Что уже в репозитории

- 2026-12-06: `phase2-deliverables/` — Total System Audit 2026-12-05 (md) + Phase II отчёты II-01…II-10 + бриф; README; эти инструкции.
- Далее партиями: `thread5/docs/`, `thread5/src/`, `thread5/tools/`, `thread5/specs/`, `thread5/verdicts/`, `thread5/sok/`, `SNAPSHOT-MANIFEST.txt` — актуальное состояние см. README.

## Что через API-канал не проходит (доставить с машины)

- бинарные рендеры (.webp/.png/.jpg) — 89 файлов, 21.2 МБ;
- тексты крупнее ~110 КБ: `specs/camera.json` (1.9 МБ), `tools/gates.py` (331 КБ), `specs/poses.json`, `specs/palettes.json`, `specs/pools.json`, `specs/gates.json`, `specs/oc-canon.json`, `bun.lock` и др.;
- объёмные директории: `batches/` (6.7 МБ), `tests/`, `mini-services/`, `bot-forge/`, `archive/`, `specs/gate-receipts/`, `special/`.

## Доставить весь срез одним пушем (2 минуты, с вашей машины)

```bash
git clone https://github.com/theuniqueballs/thread5.1.git t51
cd t51
unzip -o ../thread-5.1-upload.zip -d stage
cp -r stage/thread-5.1/thread5/. thread5/
cp -r stage/thread-5.1/phase2-deliverables/. phase2-deliverables/
cp -r stage/thread-5.1/tools/. tools/
cp stage/thread-5.1/SNAPSHOT-MANIFEST.txt . 2>/dev/null || true
git add -A
git commit -m "THREAD5.1: full snapshot (969 files)"
git push
```

Копирование поверх уже залитых файлов безвредно — содержимое идентично.

## Безопасность токенов

Классический `ghp_…`-токен, присланный в чат 2026-12-05, считается скомпрометированным. Отозвать: GitHub → Settings → Developer settings → Personal access tokens → Delete. Для будущих машинных пушей — fine-grained PAT или deploy key по протоколу `docs/PAT-PROTOCOL.md` исходного репозитория.

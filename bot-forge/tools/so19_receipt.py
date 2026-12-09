#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Квитанция-проверки SO-19 (B-11 Doe, титульник) — AUTHOR DECISIONS
2026-12-09 §8. Запуск: python3 bot-forge/tools/so19_receipt.py (из корня
репо thread5.1). Честные числа: токены cl100k (js-tiktoken), опенер, имя,
канон-диф против L02 v1 BOT-DOC VERBATIM, закон очков, кафе-лок, физика
слёз, PG-регистр, свободность ID, два стакана."""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SO19 = ROOT / "bot-forge/bots/B-11-doe/special/SO-19.md"
BOTDOC = ROOT / "bot-forge/bots/B-11-doe/BOT-DOC.md"
text = SO19.read_text(encoding="utf-8")


def fence_after(md, heading_re):
    m = re.search(heading_re, md, re.M)
    if not m:
        return None
    rest = md[m.start():]
    s = rest.find("```")
    if s < 0:
        return None
    e = rest.find("```", s + 3)
    return rest[s + 3:e].strip() if e > 0 else None


def block_after(md, start_re, end_res):
    """Текст-блок от строки start_re до первой строки end_res (не в фенсах)."""
    lines = md.split("\n")
    start = next(i for i, l in enumerate(lines) if re.match(start_re, l))
    body = []
    for l in lines[start + 1:]:
        if any(re.match(e, l) for e in end_res):
            break
        body.append(l)
    txt = "\n".join(body).strip()
    if txt.startswith("```"):
        txt = txt[3:]
    if txt.endswith("```"):
        txt = txt[:-3]
    return txt.strip() or None


END = (r"^NEG:", r"^POS:", r"^══", r"^ПЕЧЬ", r"^---", r"^КВИТАНЦИЯ")
pos = block_after(text, r"^POS:\s*$", END)
neg = block_after(text, r"^NEG:\s*$", END)
assert pos and neg, "нет POS/NEG блока"
pos_flat = " ".join(pos.split())
neg_flat = " ".join(neg.split())

# токены cl100k через js-tiktoken (тот же, что в печи FORGE)
tok_js = (
    "import {encodingForModel} from 'js-tiktoken';"
    "import {readFileSync} from 'fs';"
    "const e=encodingForModel('gpt-4');"
    "const t=JSON.parse(readFileSync(0,'utf8'));"
    "for (const [k,v] of Object.entries(t)) console.log(k+'\\t'+e.encode(v).length);"
)
res = subprocess.run(["node", "--input-type=module", "-e", tok_js],
                     input=json.dumps({"POS": pos_flat, "NEG": neg_flat}),
                     capture_output=True, text=True,
                     cwd=str(ROOT / "bot-forge/tools"))
assert res.returncode == 0, res.stderr
tok = dict(line.split("\t") for line in res.stdout.strip().splitlines())

checks = []

# 1. опенер эры v3.2.0 первым токеном
opener_ok = pos_flat.startswith(
    "Extremely detailed, absurdly detailed, absurdres, intricate details")
checks.append(("opener v3.2.0 первым токеном", opener_ok))

# 2. изъятые теги + жанровый тег + имя в POS = 0
banned = ["masterpiece", "best quality", "exquisite", "Doe"]
hits = {b: len(re.findall(re.escape(b), pos_flat)) for b in banned}
checks.append((f"изъятые/жанр/имя в POS = 0 ({hits})", all(v == 0 for v in hits.values())))

# 3. кириллица и em/en dash в POS/NEG = 0 (закон типографики)
bad_chars = re.findall(r"[а-яА-ЯёЁ—–]", pos_flat + " " + neg_flat)
checks.append((f"кириллица/em-dash в POS+NEG = 0 ({bad_chars[:5]})", not bad_chars))

# 4. канон-диф: Canon-блок SO-19 == канон-рану L02 v1 BOT-DOC VERBATIM
CEND = (r"^Wardrobe", r"^Spine", r"^Stack", r"^POS", r"^NEG", r"^---", r"^Race")
canon19 = block_after(text, r"^Canon:", CEND)
l02_run = fence_after(BOTDOC.read_text(encoding="utf-8"), r"^### canon\.appearance")
assert canon19 and l02_run, "нет Canon-блока SO-19 или L02-рана BOT-DOC"
c19 = " ".join(canon19.split())
l02 = " ".join(l02_run.split())
checks.append((f"канон-диф: Canon-блок SO-19 == L02 v1 BOT-DOC VERBATIM "
               f"({len(l02.split(','))} юнитов, 0 изменений)", c19 == l02))

# 5. закон очков (урок SO-12): POS-токен у лица + NEG-щит
glasses_ok = "round glasses worn at the face" in pos_flat
glasses_neg = all(w in neg_flat for w in
                  ["no glasses", "glasses taken off", "glasses in hand"])
checks.append(("закон очков: round glasses worn at the face в POS + "
               "no glasses/taken off/in hand в NEG",
               glasses_ok and glasses_neg))

# 6. кафе-лок: столик у окна + два стакана + телефон + снег/гирлянды
cafe_pos = all(w in pos_flat for w in
               ["window table", "fogged window", "garland lights",
                "phone lying face-down and dark", "fine snow"])
cafe_neg = all(w in neg_flat for w in
               ["summer", "green trees", "rain", "daylight interior",
                "large open space"])
checks.append((f"кафе-лок в POS ({cafe_pos}) и анти-локации в NEG ({cafe_neg})",
               cafe_pos and cafe_neg))

# 7. физика слёз: ровные дорожки в POS, драма в NEG
tears_pos = "even quiet tear tracks" in pos_flat and "eyes red at the rims" in pos_flat
tears_neg = all(w in neg_flat for w in
                ["rivers of tears", "dramatic crying", "sobbing"])
checks.append((f"слёзы-физика: ровные дорожки в POS ({tears_pos}), "
               f"анти-драма в NEG ({tears_neg})", tears_pos and tears_neg))

# 8. PG-регистр: эротика в POS = 0, анти-эротика в NEG
pg_bad = [w for w in ["lingerie", "cleavage", "exposed navel", "areola", "nipples"]
          if w in pos_flat]
pg_neg = all(w in neg_flat for w in
             ["lingerie", "cleavage", "exposed navel", "areola", "nipples"])
checks.append((f"PG-регистр титульника: эротика в POS = 0 ({pg_bad}), "
               f"анти-эротика в NEG ({pg_neg})", not pg_bad and pg_neg))

# 9. ID SO-19 свободен: нет SO-19 ни у одного другого бота
so19_files = sorted(
    (ROOT / "bot-forge/bots").glob("B-*/special/SO-19.md"))
only_doe = [p for p in so19_files
            if p.parent.parent.name != "B-11-doe"]
checks.append((f"ID FORGE SO-19: единственный владелец — B-11-doe "
               f"(файлов SO-19.md по кузнице: {len(so19_files)})",
               len(so19_files) == 1 and not only_doe))

# 10. два стакана (D-14): недопитый + полный лишний
two_glasses = ("one half-finished tea" in pos_flat
               and "one full glass nobody drinks" in pos_flat)
checks.append(("два стакана (D-14): half-finished + full glass nobody drinks",
               two_glasses))

print("=== SO-19 «ДЕВОЧКА У ОКНА» — КВИТАНЦИЯ-ПРОВЕРКИ (2026-12-09) ===")
print(f"POS: {tok['POS']} tok cl100k · NEG: {tok['NEG']} tok cl100k")
fails = 0
for name, ok in checks:
    print(("  PASS " if ok else "  FAIL ") + name)
    fails += 0 if ok else 1
print(f"ИТОГ: {'PASS 0F' if fails == 0 else f'FAIL {fails}F'} — {len(checks)} проверок")
sys.exit(1 if fails else 0)

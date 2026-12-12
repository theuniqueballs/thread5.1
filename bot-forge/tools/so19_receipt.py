#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Квитанция-проверки SO-19 (B-11 Doe, титульник) — AUTHOR DECISIONS
2026-12-09 §8, обновление 2026-12-13 (директива DOE SO-26 DELIVERY:
NEG-2 + синк T5 SO-26). Запуск: python3 bot-forge/tools/so19_receipt.py
(из корня репо thread5.1). Честные числа: токены cl100k (js-tiktoken),
опенер, имя, канон-диф против L02 v1 BOT-DOC VERBATIM, закон очков,
кафе-лок, физика слёз, PG-регистр, свободность ID, два стакана,
семантика NEG-2 (ядро-15 / без «no X» / без необоснованных
авто-юнитов / оправданные локальные гарды). ВНИМАНИЕ: кастомная
квитанция — НЕ замена полной машине T5-гейтов (полная квитанция —
special/SO-26.gate-report.md)."""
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

# 5. закон очков (урок SO-12): POS-токен у лица — рендер-проверенная
#    защита; в NEG — НИ ОДНОГО glasses-токена (В55: канон-токен glasses
#    в NEG глушит очки рендером — гард-форма «glasses removed» уже
#    теряла очки SO-20; у Doe очки пропадали — урок SO-12)
glasses_ok = "round glasses worn at the face" in pos_flat
glasses_neg_clean = not re.search(r"\bglasses", neg_flat)
checks.append(("закон очков: round glasses worn at the face в POS + НИ ОДНОГО "
               "glasses-токена в NEG (В55, уроки SO-12/SO-20)",
               glasses_ok and glasses_neg_clean))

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

# 11. NEG-2 (директива 2026-12-12): компактное ядро-15 присутствует
NEG2_CORE = [
    "young girl", "immature body", "oversized head", "loli", "shota",
    "signature", "watermark", "artist name", "logo", "1boy",
    "3d face", "realistic facial structure", "bad anatomy",
    "extra fingers", "bad hands",
]
neg_units = [u.strip().lower() for u in neg_flat.split(",") if u.strip()]
missing_core = [u for u in NEG2_CORE if u not in neg_units]
checks.append((f"NEG-2: компактное ядро-15 в NEG ({missing_core} отсутствуют)",
               not missing_core))

# 12. NEG-2: форма «no X» запрещена (линтер 8.2.1/neg-no-class)
no_x = [u for u in neg_units
        if re.match(r"^(no|missing|without|not)\s+", u)]
checks.append((f"NEG-2: юнитов «no X» в NEG = 0 ({no_x})", not no_x))

# 13. NEG-2: автоматические юниты старой базы-43 без локального
#     обоснования — изъяты
UNJUSTIFIED = [
    "photorealistic", "whistle", "keychain", "keyring", "charm",
    "flat colors", "muddy colors", "dull", "pastel colors",
    "muted colors", "gray palette", "pale colors", "desaturated",
    "overexposed", "underexposed",
]
leftover = [u for u in UNJUSTIFIED if u in neg_units]
checks.append((f"NEG-2: необоснованные авто-юниты старой базы-43 изъяты "
               f"({leftover})", not leftover))

# 14. NEG-2: оправданные локальные гарды на месте (PG-границы,
#     слёзы-физика, телефон/текст, кафе-лок, канон-локи без
#     канон-токенов; очки/рога/серьга — ТОЛЬКО POS-токенами, В55)
JUSTIFIED = [
    "lingerie", "cleavage", "exposed navel", "areola", "nipples",  # PG
    "rivers of tears", "dramatic crying", "sobbing", "makeup running",
    "phone in hand", "phone screen lit", "readable text", "signage",
    "menu", "neon signs",                                  # телефон/текст
    "summer", "green trees", "rain", "daylight interior",
    "large open space", "bedroom", "corridor",           # кафе-лок
    "extra person", "crowd", "crowd in frame",           # без лишних людей
    "black hair", "pink hair", "dark skin", "tan",
    "contact lenses",                                    # канон-локи (без токенов канона)
    "candle", "lamp", "washed-out", "faded colors", "low contrast",
    "white haze", "milky fog", "soft focus", "hazy",
    "yellow skin", "sallow skin",                       # свет/контраст/жёлть
]
miss_j = [u for u in JUSTIFIED if u not in neg_units]
checks.append((f"NEG-2: оправданные локальные гарды в NEG ({miss_j} отсутствуют)",
               not miss_j))

# 15. В55: канон-токены Doe в NEG — 0 (очки/рога/серьга/glowing/golden)
V55_BANNED = ["glasses", "antler", "horns", "branched", "backward",
              "earring", "glowing", "golden"]
v55_hits = [w for w in V55_BANNED if re.search(r"\b" + w, neg_flat)]
checks.append((f"В55: канон-токены Doe в NEG = 0 ({v55_hits}) — защита "
               "живёт POS-канон-раном VERBATIM", not v55_hits))

print("=== SO-19 «ДЕВОЧКА У ОКНА» — КВИТАНЦИЯ-ПРОВЕРКИ (обновление 2026-12-13: NEG-2 + синк T5 SO-26) ===")
print(f"POS: {tok['POS']} tok cl100k · NEG: {tok['NEG']} tok cl100k")
fails = 0
for name, ok in checks:
    print(("  PASS " if ok else "  FAIL ") + name)
    fails += 0 if ok else 1
print(f"ИТОГ: {'PASS 0F' if fails == 0 else f'FAIL {fails}F'} — {len(checks)} проверок")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Квитанция-проверки SO-18 (B-10 Ana, 7MIH) — вечерний приказ 2026-12-09,
обновление 2026-12-13 (директива ANA SO-25 REISSUE: NEG-2 + синк T5 SO-25).
Запуск: python3 bot-forge/tools/so18_receipt.py (из корня репо thread5.1).
Честные числа: токены cl100k (js-tiktoken), опенер, имя, матрица, канон-диф,
семантика NEG-2 (ядро-15 / без «no X» / без необоснованных авто-юнитов /
оправданные локальные гарды). ВНИМАНИЕ: кастомная квитанция — НЕ замена
полной машине T5-гейтов (полная квитанция — special/SO-25.gate-report.md).
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SO18 = ROOT / "bot-forge/bots/B-10-ana/special/SO-18.md"
SO17 = ROOT / "bot-forge/bots/B-10-ana/special/SO-17.md"
text = SO18.read_text(encoding="utf-8")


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


END = (r"^NEG:", r"^POS:", r"^══", r"^ПЕЧЬ", r"^Двухкадровка", r"^---")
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
banned = ["masterpiece", "best quality", "exquisite", "Ana", "Annette"]
hits = {b: len(re.findall(re.escape(b), pos_flat)) for b in banned}
checks.append((f"изъятые/имя в POS = 0 ({hits})", all(v == 0 for v in hits.values())))

# 3. кириллица и em/en dash в POS/NEG = 0 (закон типографики)
bad_chars = re.findall(r"[а-яА-ЯёЁ—–]", pos_flat + " " + neg_flat)
checks.append((f"кириллица/em-dash в POS+NEG = 0 ({bad_chars[:5]})", not bad_chars))

# 4. rplus_matrix в THESIS (компоненты с комментариями в скобках)
m = re.search(r"Carrier 3.*Pose 2.*Camera 2.*Interaction 2.*Composition 2.*=.*\*\*11\*\*",
              text, re.S)
checks.append(("rplus_matrix 11 (Carrier 3 + Pose 2 + Camera 2 + Interaction 2 + Composition 2) в тезисе", bool(m)))

# 5. канон-диф: Canon-блок SO-17 vs canon-строки SO-18
t17doc = SO17.read_text(encoding="utf-8")
CEND = (r"^Wardrobe", r"^Spine", r"^Stack", r"^POS", r"^NEG", r"^---", r"^Race")
canon17 = block_after(t17doc, r"^Canon:", CEND)
canon18 = block_after(text, r"^Canon:", CEND)
assert canon17 and canon18
c17 = " ".join(canon17.split())
c18 = " ".join(canon18.split())
# нормализуем: SO-18 добавляет юнит-состояние "folded close" к крыльям;
# гардероб SO-17 (fitted honey-amber...) вынесен в отдельную строку
# Wardrobe (новая сцена вечеринки) — остальное = дословный префикс
t17 = [t.strip() for t in c17.split(",")]
t18 = [t.strip() for t in c18.split(",")]
i17 = t17.index("solo") + 1
i18 = t18.index("solo") + 1
a, b = t17[i17:], t18[i18:]
b_nofold = [u for u in b if u != "folded close"]
# ядро SO-17 без гардероба: до 'fitted honey-amber...' не доходит — берём пересечение с SO-18
wardrobe_start = next(i for i, u in enumerate(a) if u.startswith("fitted "))
core17 = a[:wardrobe_start]
subset_ok = b_nofold == core17
checks.append((
    f"канон-диф: ядро SO-18 == ядро SO-17 дословно ({len(core17)} юнитов); "
    f"добавлен ТОЛЬКО юнит-состояние 'folded close'; гардероб SO-17 "
    f"({len(a) - wardrobe_start} юнитов) вынесен в Wardrobe (новая сцена)",
    subset_ok))

# 6. прикрытие: covered nipples в POS, areola/pink nipples в NEG
checks.append(("covered nipples в POS", "covered nipples" in pos_flat))
checks.append(("areola, pink nipples в NEG",
               "areola" in neg_flat and "pink nipples" in neg_flat))

# 7. шкаф-лок: столик у окна + два стакана + телефон + снег/гирлянды
closet_pos = all(w in pos_flat for w in
                 ["coat closet", "winter coats on hangers", "doorway",
                  "under the closed door"])
closet_neg = all(w in neg_flat for w in
                 ["bedroom", "corridor", "club interior", "large open space"])
checks.append((f"шкаф очевиден в POS ({closet_pos}) и анти-локации в NEG ({closet_neg})",
               closet_pos and closet_neg))

# 8. крылья сложены: POS-токен состояния + В55-чистота NEG (канон-токен
#    wing в NEG глушит крылья рендером — прецедент SO-25 v2→v3)
checks.append(("wings folded close в POS + НИ ОДНОГО wing-токена в NEG (В55)",
               "folded close" in pos_flat and not re.search(r"\bwing", neg_flat)))

# 9. NEG-2 (директива 2026-12-12): компактное ядро-15 присутствует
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

# 10. NEG-2: форма «no X» запрещена (линтер 8.2.1/neg-no-class —
#     «no X» отрицает POS-заявку: no wings/no tail против POS-канона)
no_x = [u for u in neg_units
        if re.match(r"^(no|missing|without|not)\s+", u)]
checks.append((f"NEG-2: юнитов «no X» в NEG = 0 ({no_x})", not no_x))

# 11. NEG-2: автоматические юниты старой базы-43 без локального
#     обоснования — изъяты (photorealistic — не автоматический глобальный
#     тег; джанк-бан В24 — без подтверждённой проблемы кадра; стена
#     насыщенности — без конкретной проблемы слота)
UNJUSTIFIED = [
    "photorealistic", "whistle", "keychain", "keyring", "charm",
    "flat colors", "muddy colors", "dull", "pastel colors",
    "muted colors", "gray palette", "pale colors", "desaturated",
    "brown hair",
]
leftover = [u for u in UNJUSTIFIED if u in neg_units]
checks.append((f"NEG-2: необоснованные авто-юниты старой базы-43 изъяты "
               f"({leftover})", not leftover))

# 12. NEG-2: оправданные локальные гарды на месте (коридор A, шкаф-лок,
#     крылья, канон волос/кожи, полусумрак, свет-приборы, контраст полосы)
JUSTIFIED = [
    "areola", "pink nipples",                          # коридор A
    "bedroom", "corridor", "club interior", "large open space",  # шкаф-лок
    "daylight",                                        # полусумрак
    "black hair", "short hair", "dark skin",           # канон-локи
    # (крылья: защита — POS-токен folded close; NEG-гарды крыльев сняты — В55)
    "crowd in frame",                                  # вечеринка за дверью
    "candle", "lamp",                                  # свет — только щель
    "washed-out", "faded colors", "low contrast",      # контраст полосы
    "white haze", "milky fog", "soft focus", "hazy",  # читаемость щели
    "yellow skin", "sallow skin",                      # В48 warm-skin класс
]
miss_j = [u for u in JUSTIFIED if u not in neg_units]
checks.append((f"NEG-2: оправданные локальные гарды в NEG ({miss_j} отсутствуют)",
               not miss_j))

print("=== SO-18 «СЕМЬ МИНУТ» — КВИТАНЦИЯ-ПРОВЕРКИ (обновление 2026-12-13: NEG-2 + переиздание T5 SO-25) ===")
print(f"POS: {tok['POS']} tok cl100k · NEG: {tok['NEG']} tok cl100k")
fails = 0
for name, ok in checks:
    print(("  PASS " if ok else "  FAIL ") + name)
    fails += 0 if ok else 1
print(f"ИТОГ: {'PASS 0F' if fails == 0 else f'FAIL {fails}F'} — {len(checks)} проверок")
sys.exit(1 if fails else 0)

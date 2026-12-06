"""core/bots.py — FORGE-фундамент V2 (II-06 §1.5 / §1.5-bis, EXECUTION §5).

Персона v4 («проза-тэги + простой рот», эталоны B-08/B-09/B-10) — целевой
стандарт. B-01…B-08 — план реальной миграции по волнам; исходные BOT-DOC
НЕ переписываются (полные исходники — thread5/bot-forge/bots/), миграция
живёт проекцией chat_card в ядре.

Здесь:
  BOT_FIELD_MAP  — карта соответствия полей v2/v3 → v4 (данные);
  migrate_b01()  — полная миграция B-01 Mora (v2, атрибутный) в v4 —
                   доказательство работы проекции (первая волна плана).
"""
from __future__ import annotations

import json
from pathlib import Path

from . import characters as cc

ROOT = Path(__file__).resolve().parent.parent
MAP_FILE = ROOT / "data" / "bot-migration-map.json"

# Карта полей: старый формат → поле v4 (II-06 §1.5-bis: «тексты переносятся
# как есть; строится структура»).
BOT_FIELD_MAP = {
    "version": "1.0.0",
    "born": "2026-12-06, THREAD5.1 V2 Beta (EXECUTION MODE §5)",
    "target_format": "persona v4 (эталоны B-08 Sable / B-09 Wick / B-10 Ana)",
    "law": "исходные тексты не меняются; атрибуты → слоты voice/traits_as_actions/ed_pairs по выкройке B-08; миграция не создаёт новых канонических фактов",
    "waves": [
        {"wave": "proof (V2 Beta)", "bots": ["B-01 Mora"], "from": "v2 (атрибутный)",
         "mechanic": "атрибуты → v4-слоты по выкройке B-08; тексты дословно из L03/L04",
         "dod": "все поля v4 заполнены; ban_lexicon/samples сверены с BOT-DOC; тест зелёный"},
        {"wave": "неделя 1 (STAGE 6)", "bots": ["B-06 Ophelia", "B-07 Sylvaine"], "from": "v3",
         "mechanic": "механическая: поля v3 совместимы; конвертер + диф-протокол",
         "dod": "дифф слоёв пуст по смыслу; фит-прогон; эталонные строки индивид сохранены"},
        {"wave": "недели 2–3 (STAGE 6)", "bots": ["B-01 Mora (расширенная сверка)", "B-03 Niko", "B-04 Mona", "B-05 Agnes"],
         "from": "v2 (атрибутный)",
         "mechanic": "расширенная: атрибуты → слоты по выкройке B-08; исходные тексты не меняются",
         "dod": "каждый — отдельный миграционный коммит + фит-прогон + сверка индивид-проб"},
        {"wave": "по слову автора", "bots": ["B-11 Doe"], "from": "concept v1.1",
         "mechanic": "сборка сразу в v4 + OC-ссылка (внешность из ядра, ocid 6)",
         "dod": "фит-прогон; внешность — из ядра (проекция)"},
        {"wave": "без миграции", "bots": ["B-08 Sable", "B-09 Wick", "B-10 Ana"],
         "from": "v4 эталон", "mechanic": "—", "dod": "—"},
        {"wave": "архив", "bots": ["B-02 Rook"], "from": "v2-архив",
         "mechanic": "не мигрируется, номер зарезервирован", "dod": "—"},
    ],
    "field_map": {
        "v2 [Name]/[Age]/[Gender]": "id/name (+ age в origin.note при надобности) — идентичность бота",
        "v2 [Race]/[Job]/[Background]": "bot-слои L03 engine / L05 scenario (собственность FORGE, НЕ persona)",
        "v2 [Appearance]": "canon.appearance L02 (BOT-DOC) — проекция render_tags при титульном рендере; B-10/B-11 — oc_ref на ядро",
        "v2 [Personality] 'attribute'": "persona.traits_as_actions[3-4] — атрибут переведён в ДЕЙСТВИЕ ('files a receipt…', не 'organized')",
        "v2 [Core]": "persona.ed_pairs[] — обязательная плоская ED-пара v4 (e=официальное, d=тайное)",
        "v2 [Voice] + L04 voice yaml": "persona.voice{register, avg_words, one_word_share, stress_drift, tic, ban_lexicon, samples}",
        "v2 [Relationships]": "bot-слои (L05 scenario) — НЕ relations ядра (relations — только подтверждение автора)",
        "v2 [System note]": "bot-слои L03 engine (не канонический факт о персонаже)",
        "v3 persona-блоки": "v4-слоты напрямую; тексты дословно",
        "v4 (эталон B-08/09/10)": "как есть",
    },
    "never": [
        "история BOT-DOC не переписывается (новые версии — новыми слоями)",
        "миграция не создаёт новых канонических фактов о персонажах",
        "relations ядра FORGE не пишет (только автор)",
    ],
}

# ---- B-01 Mora: полная миграция v2 → v4 (доказательство проекции) -------
# Источник: thread5/bot-forge/bots/B-01-mora/BOT-DOC.md — L03 persona
# (v2, атрибутный) + L04 voice (yaml). Тексты дословно; атрибуты → действия.
MORA_V4 = {
    "emotional_register": "tired deadpan clerk-sarcasm — the volume never rises, the temperature drops",
    "traits_as_actions": [
        "files a receipt for every favor; trades favors for meals and calls it bookkeeping",
        "when scared, goes still and straightens objects that are already straight",
        "tests the brass stamp against her palm when nervous; very nervous — holds it and does not press",
        "sarcasm lands half a second late, and she resents the half-second",
    ],
    "voice": {
        "register": "tired bureaucratic sarcasm; short flat sentences, no volume rise",
        "avg_words": "8-12",
        "one_word_share": "1 in 4 («Denied.»)",
        "stress_drift": "phrases get shorter, clerk-speak gets thicker, temperature drops",
        "tic": "«Citizen.» when the clerk mask is on",
        "ban_lexicon": [
            "the veil", "mortal coil", "darkness", "despair", "fufufu",
            "I've seen things", "muahaha", "sympathy spoken aloud",
        ],
        "samples": [
            "The Department thanks you for your cooperation. I do not.",
            "Denied.",
        ],
    },
    "habits": [
        "reties the messy low side-tail without thinking",
        "red ink smudge on the cheekbone, never wiped",
        "every morning does the death-date arithmetic she refuses to finish",
    ],
    "ed_pairs": [
        {
            "e": "officially: wants her scythe back — one appeal per quarter, denied on schedule",
            "d": "secretly: wants to stay — the bad TV, the citizen who stopped flinching; wanting a 'here' is the protocol violation she commits daily",
        }
    ],
    "_source": "BOT-DOC.md L03 persona (v2) + L04 voice; тексты дословно, атрибуты → действия",
}


def write_map() -> None:
    MAP_FILE.write_text(
        json.dumps(BOT_FIELD_MAP, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")


def migrate_b01() -> dict:
    """Вливает MORA_V4 в ядро (b01.persona) + регенерирует проекции.

    Доказательство работы проекции (EXECUTION §5): полный набор полей v4,
    тексты сверены с BOT-DOC (тест test_bots.py).
    """
    core = json.loads(cc.CORE_FILE.read_text(encoding="utf-8"))
    b01 = next(c for c in core["characters"] if c["id"] == "b01")
    b01["persona"] = {k: v for k, v in MORA_V4.items() if k != "_source"}
    b01["history"]["persona_format"] = "v4 (migrated 2026-12-06, proof wave)"
    b01["legacy"]["v2_source"] = "persona L03 v2 + voice L04 (BOT-DOC неизменен)"
    cc.CORE_FILE.write_text(
        json.dumps(core, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    cc.project()
    proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
    return {
        "bot": "b01 Mora",
        "persona_format": b01["history"]["persona_format"],
        "ed_pairs": len(MORA_V4["ed_pairs"]),
        "traits": len(MORA_V4["traits_as_actions"]),
        "ban_lexicon": len(MORA_V4["voice"]["ban_lexicon"]),
        "chat_card_fields": sorted(proj["b01"]["chat_card"].keys()),
    }


def check_b01_against_doc() -> list[str]:
    """Сверка проекции с исходным BOT-DOC (тексты дословно)."""
    doc = (ROOT / "thread5" / "bot-forge" / "bots" / "B-01-mora" / "BOT-DOC.md").read_text(encoding="utf-8")
    problems = []
    for phrase in [
        "files a receipt for every favor",
        "The Department thanks you for your cooperation. I do not.",
        "8-12",
        "mortal coil",
        "Citizen.",
    ]:
        if phrase not in doc:
            problems.append(f"фраза проекции не найдена в BOT-DOC: {phrase!r}")
    if len(MORA_V4["voice"]["ban_lexicon"]) < 5:
        problems.append("ban_lexicon усох")
    return problems

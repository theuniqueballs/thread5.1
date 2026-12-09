#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Добавить locks тройки T5-46 «WHAT THE FUCK IS THAT 3» (liebe/ila/nix)
дословно из канона ядра (data/characters.json) в data/appearance-locks.json
и регенерировать data/characters.projections.json (cc.project()).

Каст подтверждён автором 2026-12-10 (ответ на точный вопрос — ADDENDUM 02
требовал спросить при отсутствии записи о касте): Liebe → TAR HANDS ·
Nix → DIRTY BEACH · Ila → REVERSE POLARITY. Прецедент: T5-45
(miyu/mab/dove, scripts_t545/add_trio_locks.py).

Правила (locks-закон, приказ 2026-12-06):
- каждый обязательный признак = ОТДЕЛЬНЫЙ POS-юнит, дословно;
- строки не разворачиваются в символы (инцидент Miyu — закон);
- аннотации канона (русские пояснения) НЕ входят в POS-юниты — они
  живут в critical_lock/identity_note;
- adult-маркеры НЕ добавляются: канон персонажей возраст не декларирует,
  закон «возраст не придумывается»; возрастной канон проекта — все 18+
  (AUTHOR DECISIONS 2026-12-09 §1), base-43 NEG охраняет от миноров.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import characters as cc  # noqa: E402

LOCKS = ROOT / "data" / "appearance-locks.json"

TRIO = {
    # liebe: locks уже существуют с T5-43 (полный пакет, запись 2026-12-06) —
    # гард повторной записи запрещает перезапись; билдер читает существующий
    # пакет через cc.appearance_locks("liebe")
    "ila": {
        "name": "Ila",
        "source": "канон ядра data/characters.json (OCID 19; канонизация "
                  "T4-11 P17, рендер-квитанции T4-09/T4-12) — каст тройки "
                  "T5-46 подтверждён автором 2026-12-10 (ответ автора: "
                  "Ila → REVERSE POLARITY, исходник T5-36 P03 как основа), "
                  "дословно",
        "identity_units": [
            "silver-white hair, long, loose waves falling past the shoulders",
            "wide mist-white eyes, pale iris, the look of someone mid-air",
            "pale fog skin, soft matte",
        ],
        "body_units": [
            "athletic stone-kin build, strong thighs",
            "medium firm breasts (FAM-B)",
            "small ribbed-curved goat horns at the temples",
            "long drooping goat ears with pink inner",
        ],
        "critical_lock": "сигнатурный INVERTED FRAMING — камера переворачивает "
                         "мир вокруг неё (REVERSE POLARITY — её канон-"
                         "сигнатура, T5-36 P03 живой исходник); рожки "
                         "рёбристые на висках, уши козьи висячие с розовым "
                         "изнутри; гардероб-сигнатура: белый спортивный бра "
                         "+ парное бельё (в слоте OC-03 бра скукожен "
                         "переворотом — механика слота, не смена канона)",
        "no_pos_words": [],
        "adult_markers": [],
        "neg_guards": [
            "human ears", "round human ears", "warm color palette",
            "warm skin", "tan skin", "dark skin", "blonde hair",
            "red hair", "heavy armor", "straight hair",
        ],
        "identity_note": "adult-маркер в каноне отсутствует — не добавлялся "
                         "(закон: возраст не придумывается); anti_shield "
                         "канона «straight standing poses only» — ограничение "
                         "поз-регистра, не NEG-гард: слот OC-03 ведёт позу "
                         "канона (дрейф в перевёрнутом дворе — сигнатурный "
                         "регистр по T5-36 P03)",
    },
    "nix": {
        "name": "Nix",
        "source": "канон ядра data/characters.json (OCID 8) — каст тройки "
                  "T5-46 подтверждён автором 2026-12-10 (ответ автора: "
                  "Nix → DIRTY BEACH), дословно",
        "identity_units": [
            "short platinum french bob, wispy bangs, tapered nape",
            "sharp ice-blue eyes with white eyelashes, pale and almost "
            "invisible against the platinum hair",
            "mediterranean bronze skin, not olive",
        ],
        "body_units": [
            "slim athletic body",
            "small breasts, softly mounded, never flat (FAM-C)",
            "sharp angular features",
            "thin steel chain necklace with a single small key pendant "
            "at the throat",
            "thin pink scar across the front of the neck, old wound healed",
        ],
        "critical_lock": "белые ресницы — всегда (не чёрные, не тёмные); "
                         "цепочка-ключ на шее и розовый шрам на шее — "
                         "сигнатуры, не снимать; стрижка french bob НЕ "
                         "отращивается; DIRTY BEACH — гранж-образ ПОВЕРХ "
                         "канона: рваные колготки/стринги/грязь — одежда "
                         "и стайлинг слота, не мутация внешности",
        "no_pos_words": [],
        "adult_markers": [],
        "neg_guards": [
            "black eyelashes", "dark eyelashes", "brown eyelashes",
            "thick eyelashes", "olive skin", "large breasts",
            "soft rounded features", "long hair",
            "no key pendant", "no neck scar", "no scar on neck",
        ],
        "identity_note": "adult-маркер в каноне отсутствует — не добавлялся "
                         "(закон: возраст не придумывается); DIRTY BEACH "
                         "— концепт-имя (ADDENDUM 02 + §11 аудита "
                         "2026-12-08): НЕ пляж и не морская локация — "
                         "грязный гранж alt-girl образ",
    },
}


def main() -> None:
    data = json.loads(LOCKS.read_text(encoding="utf-8"))
    chars = data["characters"]
    for cid, rec in TRIO.items():
        if cid in chars:
            raise SystemExit(f"{cid}: locks уже существуют — повторная запись "
                             "запрещена, смотри гард повторной генерации")
        chars[cid] = rec
    chars = {k: chars[k] for k in sorted(chars)}
    data["characters"] = chars
    LOCKS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    # DERIVED-проекции: render_tags троек регенерируются автоматически
    cc.project()
    for cid in ("ila", "nix"):
        lk = cc.appearance_locks(cid)
        assert lk and cc.has_full_locks(cid), f"{cid}: locks не легли"
        print(f"{cid}: locks OK ({len(lk['identity_units'])} identity / "
              f"{len(lk['body_units'])} body / {len(lk['neg_guards'])} NEG)")
    lk = cc.appearance_locks("liebe")
    assert lk and cc.has_full_locks("liebe"), "liebe: пакет T5-43 не читается"
    print(f"liebe: locks уже были (T5-43) — OK ({len(lk['identity_units'])} "
          f"identity / {len(lk['body_units'])} body)")
    print("проекции characters.projections.json регенерированы (cc.project)")


if __name__ == "__main__":
    main()

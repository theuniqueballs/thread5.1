#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Добавить locks тройки T5-45 (miyu/mab/dove) дословно из канона ядра
(thread5/specs/oc-canon.json + data/characters.json) в data/appearance-locks.json
и регенерировать data/characters.projections.json (cc.project()).

Вечерний приказ 2026-12-09 (T5-45): P01 Miyu / P02 Mab / P03 Dove,
никаких замен C-canon. Прецедент: T5-44 (sue/qwen/nun-harrow, f589f57).

Правила (locks-закон, приказ 2026-12-06):
- каждый обязательный признак = ОТДЕЛЬНЫЙ POS-юнит, дословно;
- строки не разворачиваются в символы (инцидент Miyu — закон);
- аннотации канона (русские пояснения) НЕ входят в POS-юниты — они
  живут в critical_lock/identity_note;
- инструкция канона «no subsurface glow» (Mab) — по её смыслу анти-щит:
  уезжает в neg_guards, POS несёт позитивную форму «matte finish»;
- adult-маркеры НЕ добавляются: канон тройки не декларирует возраст,
  закон «возраст не придумывается»; base-43 NEG охраняет от миноров.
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
    "miyu": {
        "name": "Miyu",
        "source": "канон ядра data/characters.json (OCID 2) + "
                  "thread5/specs/oc-canon.json — вечерний приказ автора "
                  "2026-12-09 (тройка T5-45 NO FILTER), дословно; POS-форма "
                  "гетерохромии — по живому прецеденту T5-09 P02 "
                  "(heterochromia with her left eye red and right eye blue)",
        "identity_units": [
            "long straight black hair, hime cut, blunt bangs, long sidelocks",
            "heterochromia, left eye red, right eye blue",
            "warm light tan skin",
            "sharp triangular anime fangs",
        ],
        "body_units": [
            "slim elegant body",
            "soft natural-set breasts",
        ],
        "critical_lock": "гетерохромия red left / blue right — ЕДИНСТВЕННАЯ "
                         "в ростере (special_feature_note канона: cap 1 "
                         "применим к ДРУГИМ OC, не к её собственным партиям); "
                         "строки не разворачивать (инцидент Miyu — закон); "
                         "клыки — острые треугольные, не круглые зубы",
        "no_pos_words": [],
        "adult_markers": [],
        "neg_guards": [
            "single eye color", "matching eyes", "brown eyes",
            "blunt fangs", "round human teeth", "blonde hair", "red hair",
            "white hair", "silver hair", "pale skin", "dark skin",
            "curly hair", "wavy hair",
        ],
        "identity_note": "adult-маркер в каноне отсутствует — не добавлялся "
                         "(закон: возраст не придумывается); живой прецедент "
                         "T5-09 P02 держал adult woman в NEG против "
                         "milf-дрейфа; hime cut не распускать «рассыпанной "
                         "волной» — состояние волос добавляется юнитом, "
                         "не мутацией канона",
    },
    "mab": {
        "name": "Mab",
        "source": "канон ядра data/characters.json + thread5/specs/"
                  "oc-canon.json — вечерний приказ автора 2026-12-09 (тройка "
                  "T5-45 NO FILTER), дословно",
        "identity_units": [
            "glossy dark-brown doll curls, chin-to-shoulder length, "
            "uncanny fixed ringlets",
            "pale glass-grey eyes, half-lidded, a painted stillness",
            "warm bisque porcelain skin, matte finish",
        ],
        "body_units": [
            "small-boned doll frame, articulating joints",
            "ball joints at elbows and knees",
            "faint bisque seams at elbows and knees",
            "modest softly mounded breasts",
            "fixed painted blush in two small circles",
        ],
        "critical_lock": "фарфоровая КУКЛА, не обычная девушка (приказ "
                         "2026-12-09): шарнирные суставы и швы — всегда, "
                         "румянец нарисован двумя неподвижными кругами; "
                         "бисквит — никогда зеленоватый; глянец живой кожи "
                         "и subsurface glow — в NEG",
        "no_pos_words": [],
        "adult_markers": [],
        "neg_guards": [
            "human skin", "skin pores", "skin texture", "no seams",
            "no ball joints", "human joints", "glossy living skin",
            "subsurface glow", "lively expression", "warm breath visible",
            "green skin", "grey-green skin", "straight hair",
            "loose flowing hair",
        ],
        "identity_note": "инструкция канона «no subsurface glow» уехала в "
                         "neg_guards по её же смыслу (анти-щит), POS несёт "
                         "позитивную форму «matte finish»",
    },
    "dove": {
        "name": "Dove",
        "source": "канон ядра + thread5/specs/oc-canon.json (ЛОК T5-22 P16 + "
                  "канон-приказ 2026-12-05 «розовые очки и серьги-сердечки») "
                  "— вечерний приказ автора 2026-12-09 (тройка T5-45 NO "
                  "FILTER), дословно; НЕ путать с Doe (B-11, лавандовая)",
        "identity_units": [
            "bubblegum-pink hair in paired drill curls",
            "candy-red eyes, display-warm",
            "peach-cream skin",
            "pink round glasses",
            "small heart-shaped earrings",
        ],
        "body_units": [
            "young slight build",
            "small-and-softly-mounded",
            "human, no kin anatomy",
        ],
        "critical_lock": "парные кудри-дрели НЕ прячутся (механика причёски: "
                         "счёт = движение; никаких капюшонов/шапок/платков); "
                         "очки розовые круглые + серьги-сердечки — канон-"
                         "приказ 2026-12-05; flat/washboard — NEG, never POS "
                         "(закон b_fam); НЕ путать с Doe (B-11)",
        "no_pos_words": [],
        "adult_markers": [],
        "neg_guards": [
            "straight hair", "loose flowing hair", "black hair",
            "blonde hair", "blue eyes", "green eyes", "slit pupils",
            "glowing eyes", "pale grey skin", "mature", "muscular",
            "broad shoulders", "flat chest", "washboard", "no glasses",
            "child-like", "hair hidden under a hood",
        ],
        "identity_note": "young slight build — вербатим канона (писцово по "
                        "рендеру P16); adult-маркер в каноне отсутствует — "
                        "не добавлялся (закон: возраст не придумывается)",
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
    # DERIVED-проекции: essential_locks появляются у тройки автоматически
    cc.project()
    for cid in TRIO:
        lk = cc.appearance_locks(cid)
        assert lk and cc.has_full_locks(cid), f"{cid}: locks не легли"
        print(f"{cid}: locks OK ({len(lk['identity_units'])} identity / "
              f"{len(lk['body_units'])} body / {len(lk['neg_guards'])} NEG)")
    print("проекции characters.projections.json регенерированы (cc.project)")


if __name__ == "__main__":
    main()

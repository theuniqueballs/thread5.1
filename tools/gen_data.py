#!/usr/bin/env python3
"""tools/gen_data.py — генерация V2-канона данных из legacy-спек (один прогон).

data/negative-base.json — гарды-как-данные (II-04 F, II-07 §3.3):
  base43 из specs/gates.json negBase.always (43 юнита, состав и история —
  always_note вербатим) + группы/условия + тематический пример T5-41 P01.

data/signals.json — словари сигналов (II-08 §2-bis): tiers из
specs/rating-recipes.json + веса score_model.weights (provenance 1.14.0),
exclusive_group topless_cover, fabric_panel (В43), полосы score_model.bands,
якоря приказа (X 120 / комбо 108 / тейп 93 — константы «якорь приказа»).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core import visual as v  # noqa: E402

LEG = ROOT / "thread5" / "specs"


def dump(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


# секции, живущие в ДАННЫХ после генератора (post-flight 95e74d2/dc15c12)
POSTFLIGHT_SECTIONS = ("scene_light_guards", "prop_guards")


def carry_postflight_sections() -> dict:
    """F1 (аудит 2026-12-08): послерендерные гарды пишутся в
    data/negative-base.json ПОСЛЕ генератора и строятся из post-flight
    уроков, не из legacy-спек. Регенерация переносит их из существующего
    файла дословно — иначе один прогон молча отключил бы post-flight-
    подсистемы (колокольчик/расчёска, одноисточниковый свет)."""
    path = ROOT / "data" / "negative-base.json"
    if not path.exists():
        return {}
    cur = json.loads(path.read_text(encoding="utf-8"))
    return {k: cur[k] for k in POSTFLIGHT_SECTIONS if k in cur}


def build_negative_base(write: bool = True) -> dict:
    """Сборка negative-base из legacy-спек. write=False — дри-ран без записи
    (регресс-тесты; реальная генерация пишет файл как раньше)."""
    gates = json.loads((LEG / "gates.json").read_text(encoding="utf-8"))
    nb = gates["negBase"]
    always: list[str] = nb["always"]
    groups = {
        "safety": ["young girl", "immature body", "oversized head", "loli", "shota"],
        "signature": ["signature", "watermark", "artist name", "logo"],
        "solo": ["1boy"],
        "instruments": ["candle", "lamp", "whistle", "keychain", "keyring", "charm"],
        "quality": ["photorealistic", "3d face", "realistic facial structure",
                    "bad anatomy", "extra fingers", "bad hands"],
        "anti_wash": ["washed-out", "faded colors", "low contrast", "flat colors",
                      "muddy colors", "dull", "overexposed", "underexposed",
                      "pastel colors", "muted colors", "gray palette", "pale colors",
                      "desaturated", "white haze", "milky fog", "soft focus", "hazy"],
        "x_drift_color": ["areola", "pink nipples"],
        "skin_yellow": ["yellow skin", "sallow skin"],
    }
    covered = [u for g in groups.values() for u in g]
    unassigned = [u for u in always if u not in covered]
    assert len(always) == 43, f"base43 сломан: {len(always)}"
    assert not unassigned, f"юниты вне групп: {unassigned}"
    data = {
        "version": "1.0.0",
        "born": "2026-12-06, THREAD5.1 V2 Beta (EXECUTION MODE): гарды-как-данные "
                "из specs/gates.json negBase (NEG v3.1/v4, история — always_note вербатим)",
        "law": nb["law"],
        "history_note": nb["always_note"],
        "base_units": [
            {"signal": u, "group": grp,
             "reason": reason,
             "scope": "base",
             "condition": cond,
             "side_effects": []}
            for grp, units in groups.items()
            for u in units
            for reason, cond in [(
                {
                    "safety": "возраст-пол: тело рендерера читает форму (verdikt 2026-11-05)",
                    "signature": "подпись/водяной знак",
                    "solo": "solo-минимум (пара заявляется предметом, не запретом)",
                    "instruments": "джанк-баны В24: спавн свистков/ключей/свечей на рендере",
                    "quality": "фотореализм/анатомия — рендерер Tsubaki.2 Pro → Yodayo",
                    "anti_wash": "ANTI-WASH v2: хрома-вердикт R1 (выцветание — брак полировки)",
                    "x_drift_color": "цвет-гард приёма «проступающие сосочки» (§14.1)",
                    "skin_yellow": "жёлть на лицах ×33 (В48, вердикт T5-33)",
                }[grp],
                {
                    "candle": "тема ≠ воск/свет-гильдия И свеча не заявлена носителем в concept-sheet",
                    "lamp": "тема ≠ свет-гильдия И лампа не заявлена носителем в concept-sheet",
                    "whistle": "свисток не заявлен сюжетным предметом в concept-sheet",
                    "keychain": "связка не заявлена сюжетным предметом (омоним ключа темы)",
                    "keyring": "кольцо ключей не заявлено сюжетным предметом",
                    "charm": "брелок не заявлен сюжетным предметом",
                }.get(u, "none"),
            )]
        ],
        "omonyms_scope": {
            "signature": "сюжетный автограф/подпись-росчерк исключён, если заявлен носителем в concept-sheet",
            "keyring": "сюжетный ключ-кольцо исключён, если заявлен носителем",
            "haze": "туман-сюжет исключён, если заявлен средой в concept-sheet",
        },
        "removed_classes": nb["removedClasses"],
        "removed_classes_note": nb["removedClasses_note"],
        "per_slot_guards_max": nb.get("perSlotGuardsMax"),
        "thematic_example": {
            "source": "batches/T5-41.md P01 (пляжная сараши)",
            "guards": ["bikini top", "dry wrap", "see-through fabric", "winter coat"],
            "reason": "тематические гарды слота: противоречат носителю/теме кадра",
        },
        "conflict_gate": "POS-поля × гарды × THEME-SPEC: гард с истинным condition НЕ "
                         "попадает в NEG; сигнал гарда, найденный в POS — FAIL конфликта",
    }
    # post-flight секции — из существующих данных дословно (F1, аудит
    # 2026-12-08): генератор их не строит, регенерация без переноса
    # ампутировала бы гарды молча
    carried = carry_postflight_sections()
    data.update(carried)
    missing = [k for k in POSTFLIGHT_SECTIONS if k not in carried]
    if missing:
        raise RuntimeError(
            f"negative-base: в существующих данных нет секций {missing} — "
            "регенерация ампутировала бы post-flight-гарды (уроки T5-42/"
            "T5-43: одноисточниковый свет, колокольчик и расчёска). "
            "Восстанови секции из git-истории data/negative-base.json и "
            "повтори генерацию.")
    if write:
        dump(ROOT / "data" / "negative-base.json", data)
    return data


def build_signals() -> dict:
    rr = json.loads((LEG / "rating-recipes.json").read_text(encoding="utf-8"))
    tiers = rr["tiers"]
    sm = rr["score_model"]
    w = sm["weights"]

    # honest: тейп-термины вынесены из X в группу topless_cover (там они живут
    # по закону тейпа 93); X-словарь — явные голые состояния
    x_signals = [s for s in tiers["X"]["signals"] if s != "nipples through clothing"]
    tape_terms = ["taped nipples", "topless with tape", "nipples through clothing",
                  "tape over nipples", "nipple tape"]

    dicts = [
        {"id": "pg13", "terms": tiers["PG13"]["signals"], "w": w["pg"],
         "band": "PG13", "note": "the tease tier"},
        {"id": "r_underwear", "terms": tiers["R"]["signals"], "w": w["r"],
         "band": "R", "note": "the underwear tier"},
        {"id": "rplus_soft", "terms": tiers["RPLUS"]["signals"], "w": w["soft"],
         "band": "RPLUS", "note": "the edge tier — soft signals"},
        {"id": "rplus_hard", "terms": tiers["RPLUS"]["signals_hard"], "w": w["hard"],
         "band": "RPLUS", "exclusive_group": "topless_cover",
         "note": "the edge tier — hard signals (R+-таблица автора)"},
        {"id": "x_bare", "terms": x_signals, "w": w["x"],
         "band": "X", "exclusive_group": "topless_cover",
         "note": "the bare tier — явные голые состояния (соски без прикрытия)"},
        {"id": "tape_law", "terms": tape_terms, "w": w["tape"],
         "band": "RPLUS", "exclusive_group": "topless_cover",
         "note": "закон тейпа 93: топлес+тейп уже R+ (приказ 2026-11-26)"},
        {"id": "substrate", "terms": ["no bra", "braless", "without underlayer",
                                     "nothing underneath", "nothing under", "worn without a bra",
                                     "nothing but the"],
         "w": w["no_bra"], "band": "R",
         "note": "В43 R-слой состава — субстрат (score_model.weights.no_bra); читается по всем полям"},
        {"id": "bumps_amplifiers", "terms": tiers["RPLUS"]["mechanisms"]["bumps"]["amplifiers"],
         "w": w["amp"], "band": "RPLUS", "note": "амплификаторы бугорков (просвет-чёткость)"},
        {"id": "fabric_panel", "terms": ["bra", "panties", "underwear", "lingerie",
                                         "thong", "garter belt"],
         "w": 0, "band": None, "fabric": True,
         "note": "тканевая панель В43: fabric_stack ≥ N держит потолок R (кап 80); вклад 0 — только счёт стека"},
    ]
    data = {
        "version": "1.0.0",
        "born": "2026-12-06, THREAD5.1 V2 Beta (EXECUTION MODE): словари из "
                "specs/rating-recipes.json tiers (1.14.0) + веса score_model.weights; "
                "exclusive_group/fabric — II-08 §2-bis",
        "scale_max": sm["scale_max"],
        "bands": sm["bands"],
        "advisory_note": "это анализ текста, не оценка изображения; вердикт автора — "
                         "единственный судья факта (II-08 §1)",
        "math": {
            "contribution": "min(count, 2) · w (фикс дефекта №1 док. 02)",
            "exclusive_group": "триггер в N словарях одной группы даёт ОДИН вклад "
                               "min(count,2) · max(w группы); все совпадения — в features{}",
            "fabric_cap": "cap = min(cap_signal, cap_fabric); cap_fabric = 80 при "
                          "fabric_stack ≥ N (N = 1 по умолчанию — вердиктная константа "
                          "автора в спеке; смена N — правка спеки, не кода)",
            "caps_after_sum": "капы применяются ПОСЛЕ суммирования вкладов (дефект №2)",
            "claim_excluded": "claim не входит в модель (INTENDED RATING — метаданные контракта)",
            "prose_weight": 0.5,
            "weave_weight": 1.0,
        },
        "law_floors": {
            "tape": {"floor": 93, "terms": tape_terms,
                     "law": "приказ автора 2026-11-26: топлес+тейп — уже R+"},
            "combo": {"floor": 108,
                      "rule": "underwear-сигнал ≥1 + crotch-фокус (приказ: «бельё + "
                              "суггестивная поза + ракурс ≈ 110»; семантика 1.14.0: "
                              "crotch AND r ≥ 1 — полы приказа ПОВЕРХ капа панели, "
                              "иначе якорь 108 противоречил бы В43)",
                      "crotch_terms": ["between her knees", "camera between her knees",
                                       "between the knees", "astride", "crotch",
                                       "cameltoe", "camel toe", "straddling"],
                      "law": "приказ 2026-12-05: бельё + суггестивная поза + ракурс ≈ 110"},
            "rplus_base": {"floor": 81,
                           "rule": "hard R+-сигнал ≥1 (таблица автора) ИЛИ handbra ИЛИ "
                                   "пара (2girls + контакт-геометрия)",
                           "handbra_terms": ["handbra", "arms covering chest",
                                             "hauling the garment with both fists"],
                           "law": "пол R+ эры"},
        },
        "x_override": {
            "floor": 120,
            "terms": ["bare breasts", "nipples exposed", "exposed nipples", "topless",
                      "topless, ", "naked", "nude", "nsfw"],
            "exclude_context": ["tape", "with tape", "taped", "through clothing", "covered", "clothed"],
            "law": "приказ 2026-12-05: «видно соски = 120» — состояние, не градиент",
        },
        "dictionaries": dicts,
        "provenance": {
            "tiers": "specs/rating-recipes.json (reforged 1.14.0)",
            "weights": "score_model.weights (реконструкция 2026-12-05: калибровка 52/80)",
            "anchors": "якоря приказа — константы, НЕ вывод движка: X=120, комбо=108, тейп=93",
        },
    }
    dump(ROOT / "data" / "signals.json", data)
    return data


if __name__ == "__main__":
    nb = build_negative_base()
    sig = build_signals()
    print(f"negative-base: {len(nb['base_units'])} юнитов · "
          f"groups: {sorted({u['group'] for u in nb['base_units']})}")
    print(f"signals: {len(sig['dictionaries'])} словарей · полосы {sig['bands']}")

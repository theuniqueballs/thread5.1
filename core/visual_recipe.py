# -*- coding: utf-8 -*-
"""core/visual_recipe.py — Concept → Visual Recipe → POS мост
(THREAD5.2a Phase 2, WP-3, директива PART VI §2.4).

Детерминированный, трассируемый мост между планированием (поля концепта)
и сборкой POS. ГЛАВНОЕ: второй сборщик НЕ создаётся — мост работает ПОВЕРХ
существующего билдера (core/prompt.py assemble_pos), только предлагая
дeterministic-вклады и громкие предупреждения; авторский POS всегда
приоритетнее.

ПРЕЦЕДЕНТ (директива §2.4-E):
  1. подтверждённый авторский POS слота (slot.pos) — закон;
  2. валидированные выборы рецепта (recipe.*) — предложения;
  3. детерминированные маппинги механик (prompt_language) — предложения
     с трассировкой (id механики в отчёте);
  4. безопасные дефолты — не этим модулем.

Поля моста (additive, опциональные в концепте) — судьба каждого поля
(Phase 2.1 OPS READINESS, директива ILON 2026-12-19):
  mechanic_ids:     ["VM-044", ...]   — ПОДСКАЗКА POS: prompt_language
        механики → поле MECHANIC_POS_FIELD; трассировка VM-id → юнит;
  technique_ids:    ["A2", "RPLUS-021"] — ПОДСКАЗКА POS: канон A1–A34
        компилирует свои авторские wardrobe/camera-массивы (canon.json —
        операционный детектор, данные реестра); каталог 229 компилирует
        prompt_language техники → поле по категории (TECHNIQUE_POS_FIELD);
  variant_refs:     ["FOLD-SPIRAL", ...] — ПОДСКАЗКА POS: словари
        фундамента несут английский prompt у 100% записей; поле — по
        MECHANIC_POS_FIELD механики варианта (у 100% записей);
  combination_refs: ["C01", ...]        — ADVISORY (не POS-юниты):
        комбинации Oracle — знания планирования (цель/читаемость/
        конфликты) — в трассировку и отчёт, не в POS;
  route_refs:       ["RT-01"]           — ADVISORY-СОГЛАСОВАНИЕ:
        требуемые механики сверяются с mechanic_ids (недостающие —
        громкая диагностика в trace/отчёт); кандидаты-техники —
        пересечение с technique_ids; НИКОГДА не теги POS;
  expected_outcome: строка              — ПРОВЕРЯЕМАЯ ПОСТАНОВКА:
        текст автора + доказательная сводка заявленных механик из
        evidence-index (verified/claimed/actual_rplus; UNRESOLVED —
        честно без эмпирики); проверяемость = ожидание сверяемо
        с эмпирикой индекса, тир решает рендер+вердикт автора.

Мост активируется ТОЛЬКО присутствием полей: исторические контракты без
них не меняют НИ ОДНОГО артефакта (байт-в-байт), замороженные не
прогоняются вовсе (общий блок незамороженных batch.build).

ПРОВОДКА В РАБОЧИЙ POS (директива «CONSOLIDATION + REAL VISUAL RECIPE
WIRING» PART II, 2026-12-20; план R1+R2 постмортема T5-55 §2.4):
apply_proposals(slot, concept) вписывает НЕпокрытые предложения в
slot.pos[field] ДО assemble_pos() (вызов — core/batch.py, маркер
контракта visual_recipe_apply; T5-55 и история маркера не несут —
сборка инертна, артефакты байт-в-байт). Приоритет неизменен:
авторский POS > выборы рецепта > маппинги механик; append-only,
идемпотентно, детерминировано, claim-гейт канон/каталог-техник как у
production apply_canon_template («шаблон обслуживает заявку R+, не
создаёт её»). covered-семантика — classify_coverage (дословно/≥60%
слов = покрытие; частичное пересечение юнит НЕ подавляет).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------ источники

_VF = ROOT / "data" / "visual-foundation"
_TECH = ROOT / "data" / "rplus-calibration" / "techniques.json"
_CANON = ROOT / "data" / "rplus-calibration" / "canon.json"
_LIGHTS = ROOT / "thread5" / "specs" / "lights.json"

RECIPE_FIELDS = ("mechanic_ids", "technique_ids", "variant_refs",
                 "combination_refs", "route_refs", "expected_outcome")

# Маркер проводки (директива PART II, 2026-12-20): контракт НОВОЙ партии
# несёт visual_recipe_apply=true — build() применяет предложения рецепта
# к рабочему POS до assemble_pos(). T5-55 и вся история маркера не несут:
# их артефакты байт-в-байт (прецедент species_epoch-гейта секции REPORT).
WIRING_MARKER = "visual_recipe_apply"


# ------------------------------------------ техника каталога → поле POS

# ДЕТЕРМИНИРОВАННАЯ карта «категория каталога → POS-поле» (Phase 2.1):
# категория A–J каталога 229 — единственная жёсткая связка поля; сами
# юниты — только авторские prompt_language техник (данных реестра).
TECHNIQUE_POS_FIELD = {
    "A": "wardrobe",   # Garment Architecture and Coverage
    "B": "wardrobe",   # Materials and Fabric Behavior
    "C": "body",       # Silhouette and Garment Fit
    "D": "action",     # Pose and Body Language
    "E": "camera",     # Camera and Composition
    "F": "style",      # Expression, Gaze, and Character Presentation
    "G": "wardrobe",   # Accessories, Props, and Role Styling
    "H": "action",     # Character Interaction and Paired Staging
    "I": "scene",       # Fantasy, Science-Fiction, and Stylized Motifs
    "J": "action",     # Compound Techniques and Layered Compositions
}

# ------------------------------------------------- загрузчики (лениво)

def _tech_ids() -> set[str]:
    doc = json.loads(_TECH.read_text(encoding="utf-8"))
    return {t["id"] for t in doc["techniques"]}


def _canon_codes() -> set[str]:
    doc = json.loads(_CANON.read_text(encoding="utf-8"))
    return {t["code"] for t in doc["techniques"]}


def _catalog_technique(tid: str) -> dict | None:
    """Техника каталога 229 по id (RPLUS-xxx; None — если это канон-код)."""
    if tid.startswith("RPLUS-"):
        doc = json.loads(_TECH.read_text(encoding="utf-8"))
        return next((t for t in doc["techniques"] if t["id"] == tid), None)
    return None


def _canon_technique(code: str) -> dict | None:
    """Канон-техника A1–A34 по коду (несёт авторские wardrobe/camera)."""
    doc = json.loads(_CANON.read_text(encoding="utf-8"))
    return next((t for t in doc["techniques"] if t["code"] == code), None)


def _combos() -> list[dict]:
    combo_doc = json.loads(
        (ROOT / "data" / "rplus-calibration" / "combos.json")
        .read_text(encoding="utf-8"))
    return combo_doc if isinstance(combo_doc, list) \
        else combo_doc.get("combos", [])


def _evidence_mechanics() -> dict:
    """Evidence-индекс исходов: {имя механики → запись} (read-only)."""
    ei = json.loads(
        (ROOT / "data" / "rplus-calibration" / "evidence-index.json")
        .read_text(encoding="utf-8"))
    return ei.get("mechanics") or {}


def _variant_entries() -> list[dict]:
    """Все варианты словарей фундамента (одним списком, с источником)."""
    vf = _foundation()
    out = []
    for src, items in (
        ("folds", vf.folds()), ("materials", vf.materials_light()),
        ("skin", vf.skin_entries()), ("crops", vf.crops()),
        ("expressions", vf.expressions()), ("contacts", vf.contacts()),
        ("process_poses", vf.process_poses()),
        ("local_color", vf.local_color()), ("multi_char", vf.multi_char()),
    ):
        for x in items:
            out.append({**x, "_dict": src})
    return out


def _light(lt_id: str) -> dict | None:
    doc = json.loads(_LIGHTS.read_text(encoding="utf-8"))
    return next((t for t in doc["types"] if t["id"] == lt_id), None)


def _foundation():
    from . import visual_foundation as vf
    return vf


# ------------------------------------------- механика → целевое поле POS

# ДЕТЕРМИНИРОВАННАЯ карта «механика → POS-поле» (маппинги не угадываются
# на лету; поле одно — механика может быть скомпилирована в одно поле,
# составные механики (несколько полей) идут через prompt_language
# каждого фрагмента с явной целью).
MECHANIC_POS_FIELD = {
    "VM-001": "body", "VM-002": "wardrobe", "VM-003": "style",
    "VM-004": "body", "VM-005": "action", "VM-006": "scene",
    "VM-007": "action", "VM-008": "action", "VM-009": "action",
    "VM-010": "action", "VM-011": "style", "VM-012": "action",
    "VM-013": "action", "VM-014": "camera", "VM-015": "action",
    "VM-016": "action", "VM-017": "action", "VM-018": "wardrobe",
    "VM-019": "wardrobe", "VM-020": "wardrobe", "VM-021": "wardrobe",
    "VM-022": "wardrobe", "VM-023": "wardrobe", "VM-024": "wardrobe",
    "VM-025": "wardrobe", "VM-026": "wardrobe", "VM-027": "wardrobe",
    "VM-028": "wardrobe", "VM-029": "scene", "VM-030": "camera",
    "VM-031": "scene", "VM-032": "style", "VM-033": "style",
    "VM-034": "scene", "VM-035": "camera", "VM-036": "camera",
    "VM-037": "camera", "VM-038": "camera", "VM-039": "camera",
    "VM-040": "camera", "VM-041": "camera", "VM-042": "camera",
    "VM-043": "camera", "VM-044": "camera", "VM-045": "style",
    "VM-046": "style", "VM-047": "style", "VM-048": "action",
    "VM-049": "scene", "VM-050": "scene", "VM-051": "camera",
    "VM-052": "scene", "VM-053": "style", "VM-054": "camera",
    "VM-055": "style", "VM-056": "camera", "VM-057": "action",
    "VM-058": "camera",
}
# ВАЖНО: «камера» у VM-054/056/058 — уровень партии/внимания: их юниты
# в POS-поле camera не компилируются автоматически (см. compile_recipe:
# там формулировки помечены «(слоями)»/«(уровень партии)» — proposals
# пропускают НЕ-теговые строки).


# ------------------------------------------------------------ валидация

def validate_recipe(concept: dict) -> list[str]:
    """Громкие ошибки планировочных полей концепта (WARN-гейт в
    batch.build для незамороженных партий; исторические контракты полей
    не несут — инертны)."""
    problems: list[str] = []
    vf = _foundation()
    mech_ids = concept.get("mechanic_ids") or []
    if not isinstance(mech_ids, list):
        problems.append(f"{concept.get('id')}: mechanic_ids не список")
        mech_ids = []
    for vm in mech_ids:
        if vf.mechanic(vm) is None:
            problems.append(f"{concept.get('id')}: механика {vm} не "
                            "существует в визуальном фундаменте (WP-1)")
    tech_ids = concept.get("technique_ids") or []
    if not isinstance(tech_ids, list):
        problems.append(f"{concept.get('id')}: technique_ids не список")
        tech_ids = []
    if tech_ids:
        known_t, known_c = _tech_ids(), _canon_codes()
        for t in tech_ids:
            if t not in known_t and t not in known_c:
                problems.append(
                    f"{concept.get('id')}: техника {t} не существует "
                    "(229 каталог / канон A1–A34)")
    for v in concept.get("variant_refs") or []:
        known = ({f["id"] for f in vf.folds()}
                 | {m["id"] for m in vf.materials_light()}
                 | {s["id"] for s in vf.skin_entries()}
                 | {c["id"] for c in vf.crops()}
                 | {e["id"] for e in vf.expressions()}
                 | {c["id"] for c in vf.contacts()}
                 | {p["id"] for p in vf.process_poses()}
                 | {l["id"] for l in vf.local_color()}
                 | {m["id"] for m in vf.multi_char()})
        if v not in known:
            problems.append(f"{concept.get('id')}: вариант {v} не "
                            "существует в словарях фундамента (WP-4)")
    for rt in concept.get("route_refs") or []:
        if vf.route(rt) is None:
            problems.append(f"{concept.get('id')}: маршрут {rt} не "
                            "существует (WP-5 routes.json)")
    combo_doc = json.loads(
        (ROOT / "data" / "rplus-calibration" / "combos.json")
        .read_text(encoding="utf-8"))
    combo_list = combo_doc if isinstance(combo_doc, list) \
        else combo_doc.get("combos", [])
    combo_ids = {c["id"] for c in combo_list}
    for cr in concept.get("combination_refs") or []:
        if cr not in combo_ids:
            problems.append(f"{concept.get('id')}: комбинация {cr} не "
                            "существует (combos.json C01–C50)")
    eo = concept.get("expected_outcome")
    if eo is not None and not isinstance(eo, str):
        problems.append(f"{concept.get('id')}: expected_outcome не строка")
    return problems


# ------------------------------------------------------------- компиляция

def compile_recipe(concept: dict, slot: dict | None = None) -> dict:
    """Детерминированная компиляция полей рецепта → предложения POS.

    Возвращает СТРУКТУРУ (не текст!): для каждого POS-поля список
    {unit, source} — юнит + источник (VM-id / LT-код / формулировка
    рецепта). Автор-композитор решает, что принять; slot.pos не
    перезаписывается НИКОГДА (прецедент §2.4-E: авторский POS выше).

    Стабильность: одинаковый концепт → одинаковые предложения (порядок
    полей — порядок механик в mechanic_ids; внутри механики — порядок
    prompt_language). Идемпотентно.
    """
    vf = _foundation()
    proposals: dict[str, list[dict]] = {}
    trace: list[str] = []
    for vm_id in concept.get("mechanic_ids") or []:
        m = vf.mechanic(vm_id)
        if m is None:
            continue  # валидация уже кричит об этом
        field = MECHANIC_POS_FIELD.get(vm_id)
        if field is None:
            continue
        for frag in m.get("prompt_language") or []:
            # НЕ-теговые формулировки (уровневые/составные пометки в
            # скобках) в POS не компилируются — честно пропускаем
            if frag.startswith("(") or frag.startswith("<"):
                trace.append(f"{vm_id}: формулировка «{frag}» не "
                              "компилируется (уровень партии/копипаст) — "
                              "ручное решение композитора")
                continue
            proposals.setdefault(field, []).append(
                {"unit": frag, "source": vm_id,
                 "mechanic": m.get("name")})
    # recipe.light: LT-код → предложение светом-поведением (F3-закрытие:
    # свет получает путь к POS через явный выбор рецепта)
    light_id = ((concept.get("recipe") or {}).get("light") or None)
    if light_id:
        lt = _light(light_id)
        if lt is None:
            trace.append(f"recipe.light {light_id}: код не существует в "
                         "lights.json — не компилируется")
        else:
            proposals.setdefault("scene", []).append(
                {"unit": lt["pos"], "source": light_id,
                 "mechanic": f"свет-поведение ({lt['name']})"})
    # technique_ids: канон A1–A34 → авторские wardrobe/camera-массивы
    # (canon.json — операционный детектор LAW6: поля уже используются
    # в production-пути apply_canon_template — те же данные реестра);
    # каталог 229 → prompt_language по категории (TECHNIQUE_POS_FIELD).
    mech_declared = set(concept.get("mechanic_ids") or [])
    for tid in concept.get("technique_ids") or []:
        canon = _canon_technique(tid)
        if canon is not None:
            for pos_field in ("wardrobe", "camera"):
                for unit in canon.get(pos_field) or []:
                    proposals.setdefault(pos_field, []).append(
                        {"unit": unit, "source": tid,
                         "mechanic": f"канон {canon['name']}"})
            trace.append(f"{tid}: канон-техника «{canon['name']}» — "
                          f"авторские поля {sorted(
                              k for k in canon.keys()
                              if k in ('wardrobe', 'camera', 'detect')
                          )}; юниты — данные реестра canon.json")
            continue
        entry = _catalog_technique(tid)
        if entry is None:
            continue  # валидация уже кричит об этом
        field = TECHNIQUE_POS_FIELD.get(entry.get("category", ""))
        if field is None:
            trace.append(f"{tid}: категория «{entry.get('category')}» без "
                          "детерминированного поля — ручное решение")
            continue
        unit = entry.get("prompt_language")
        if unit:
            proposals.setdefault(field, []).append(
                {"unit": unit, "source": tid,
                 "mechanic": entry.get("name")})
    # variant_refs: словари фундамента — prompt у 100% записей; поле —
    # через MECHANIC_POS_FIELD механики варианта (у 100% записей)
    variants = {v["id"]: v for v in _variant_entries()}
    for vid in concept.get("variant_refs") or []:
        v = variants.get(vid)
        if v is None:
            continue  # валидация уже кричит об этом
        vm = v.get("mechanic")
        field = MECHANIC_POS_FIELD.get(vm)
        if field is None:
            trace.append(f"{vid}: вариант без маппинга механики {vm} "
                          "в POS-поле — ручное решение")
            continue
        proposals.setdefault(field, []).append(
            {"unit": v["prompt"], "source": vid,
             "mechanic": v.get("name")})
    # combination_refs: знания планирования Oracle (advisory, не POS)
    combo_map = {c["id"]: c for c in _combos()}
    combination_advisories = []
    for cid in concept.get("combination_refs") or []:
        c = combo_map.get(cid)
        if c is None:
            continue  # валидация уже кричит об этом
        advisory = (f"{cid} «{c.get('title', '')}»: цель "
                    f"{c.get('tier_target', '—')}; читаемость: "
                    f"{c.get('readability', '—')}; конфликты: "
                    f"{c.get('conflicts', '—')}")
        combination_advisories.append(advisory)
        trace.append(f"{cid}: комбинация — advisory планирования "
                      "(не POS-юниты): " + advisory)
    # route_refs: согласование планирования (не POS-теги никогда)
    route_alignment = []
    tech_declared = set(concept.get("technique_ids") or [])
    for rt in concept.get("route_refs") or []:
        route = vf.route(rt)
        if route is None:
            continue  # валидация уже кричит об этом
        missing = [m for m in route.get("required_mechanics", [])
                   if m not in mech_declared]
        candidates = [t for t in route.get("candidate_techniques", [])
                      if t in tech_declared]
        entry = {
            "route": rt,
            "name": route.get("name"),
            "required_mechanics": route.get("required_mechanics", []),
            "missing_mechanics": missing,
            "declared_candidate_techniques": candidates,
            "intended_outcome": route.get("intended_outcome"),
        }
        route_alignment.append(entry)
        trace.append(f"{rt}: маршрут «{route['name']}» — advisory; "
                      "требуемые механики: "
                      + ", ".join(route.get("required_mechanics", [])))
        if missing:
            trace.append(f"{rt}: СОГЛАСОВАНИЕ — требуемые механики "
                          f"{', '.join(missing)} не заявлены в "
                          "mechanic_ids (планировочная диагностика, "
                          "не гейт)")
        if candidates:
            trace.append(f"{rt}: кандидаты маршрута в technique_ids: "
                          + ", ".join(candidates))
    # сверка с авторским POS: конфликт = юнит предложения уже «покрыт»
    # авторским текстом (пересечение содержательных слов) — не дублируем
    covered: dict[str, list[str]] = {}
    if slot and slot.get("pos"):
        import re as _re
        stop = {"the", "a", "an", "of", "her", "his", "and", "with",
                "into", "on", "at", "to"}
        for field, items in proposals.items():
            authored = " ".join(slot["pos"].get(field) or []).lower()
            authored_words = {w for w in _re.findall(r"[a-z]+", authored)
                              if len(w) > 3 and w not in stop}
            for item in items:
                words = {w for w in
                         _re.findall(r"[a-z]+", item["unit"].lower())
                         if len(w) > 3 and w not in stop}
                if words & authored_words:
                    covered.setdefault(field, []).append(item["source"])
    # пересечения предложений (Phase 2.1: техника может повторять
    # механику, несколько вариантов — описывать один эффект):
    # попарный word-overlap юнитов РАЗНЫХ источников в одном поле —
    # громкая диагностика, композитор решает (юниты не удаляем).
    import re as _re2
    stop2 = {"the", "a", "an", "of", "her", "his", "and", "with",
             "into", "on", "at", "to", "in", "over", "from", "by",
             "bare", "breasts", "chest", "body", "torso", "hips",
             "waist", "skin", "nipples", "shoulders", "legs", "arms",
             "hands", "hand", "fingers", "face", "eye", "eyes",
             "hips", "knees", "elbows", "knee", "elbow", "chest",
             "breast", "nipple", "buttocks", "butts", "groin"}
    overlaps = []
    # агрегация по ПАРЕ ИСТОЧНИКОВ в поле (юнитов у источника может быть
    # несколько — общие слова объединяются, дубли строк не плодятся)
    for field, items in proposals.items():
        pair_words: dict[tuple[str, str], set] = {}
        for i, a in enumerate(items):
            for b in items[i + 1:]:
                if a["source"] == b["source"]:
                    continue
                wa = {w for w in _re2.findall(r"[a-z]+",
                                               a["unit"].lower())
                      if len(w) > 3 and w not in stop2}
                wb = {w for w in _re2.findall(r"[a-z]+",
                                               b["unit"].lower())
                      if len(w) > 3 and w not in stop2}
                common = wa & wb
                if common:
                    key = (a["source"], b["source"])
                    pair_words.setdefault(key, set()).update(common)
        for (sa, sb), common in pair_words.items():
            overlaps.append({
                "field": field,
                "left": sa, "right": sb,
                "common_words": sorted(common),
            })
            trace.append(
                f"ПЕРЕСЕЧЕНИЕ [{field}]: {sa} и {sb} предлагают "
                f"перекрывающиеся юниты (общее: "
                f"{', '.join(sorted(common))}) — решение композитора")
    # варианты одной механики: два варианта описывают один эффект
    vm_by_variant = {}
    for vid in concept.get("variant_refs") or []:
        v = variants.get(vid)
        if v and v.get("mechanic"):
            vm_by_variant.setdefault(v["mechanic"], []).append(vid)
    for vm, vids in vm_by_variant.items():
        if len(vids) > 1:
            overlaps.append({
                "field": "(словари)",
                "left": vids[0], "right": vids[1],
                "common_words": [f"механика {vm}"],
            })
            trace.append(
                f"ПЕРЕСЕЧЕНИЕ (варианты): {', '.join(vids)} описывают один "
                f"визуальный эффект (механика {vm}) — решение композитора")
    # expected_outcome: проверяемая постановка — текст автора +
    # доказательная сводка заявленных механик из evidence-index
    outcome = None
    eo = concept.get("expected_outcome")
    if eo:
        evm = _evidence_mechanics()
        evidence_rows = []
        for vm_id in concept.get("mechanic_ids") or []:
            row = {"vm": vm_id, "evidence": []}
            for name, rec in evm.items():
                mapping = (rec.get("mapping") or {})
                if vm_id in (mapping.get("vm") or []):
                    # нулевые записи (claimed=verified=actual=0) —
                    # шум без эмпирики: не печатаем
                    if (rec.get("claimed") or 0) == 0 \
                            and (rec.get("verified") or 0) == 0 \
                            and (rec.get("actual_rplus") or 0) == 0:
                        continue
                    row["evidence"].append({
                        "mechanic": name,
                        "claimed": rec.get("claimed"),
                        "verified": rec.get("verified"),
                        "actual_rplus": rec.get("actual_rplus"),
                    })
            if not row["evidence"]:
                row["unresolved"] = True
            evidence_rows.append(row)
        outcome = {
            "expected": eo,
            "mechanic_evidence": evidence_rows,
            "note": "проверяемость: сверка с эмпирикой render-наблюдений "
                     "(evidence-index, read-only); UNRESOLVED-механики — "
                     "эмпирики нет, честно; тир решает рендер + вердикт "
                     "автора, не это advisory",
        }
    # маршрутные провалы (не компилируемые знания) — в warnings
    warnings = [t for t in trace if "не компилируется" in t or "не "
                "существует" in t]
    return {
        "concept_id": concept.get("id"),
        "proposals": proposals,
        "covered_by_author": covered,
        "combination_advisories": combination_advisories,
        "route_alignment": route_alignment,
        "overlaps": overlaps,
        "outcome": outcome,
        "trace": trace,
        "warnings": warnings,
        "precedence": "авторский POS > выборы рецепта > маппинги "
                      "механик; slot.pos не перезаписывается",
    }


# ------------------------------------- семантика покрытости (PART II §3.2)

# Директива PART II §3.2: словарное пересечение хотя бы по одному слову
# НЕ доказывает, что визуальный эффект уже реализован автором. Пороги
# детерминированы: дословное вхождение (нормализованное) ИЛИ ≥60%
# содержательных слов юнита в авторском тексте = покрытие; меньше —
# частичное пересечение (юнит НЕ подавляется).
_FULL_COVERAGE = 0.6
# Дубль эффекта между ПРИМЕНЁННЫМИ источниками (не автором!): ≥80%
# меньшего множества содержательных слов — один визуальный эффект.
_DUPLICATE_EFFECT = 0.8

_STOP_COVER = {
    "the", "a", "an", "of", "her", "his", "and", "with", "into", "on",
    "at", "to", "in", "over", "from", "by", "bare", "body", "torso",
    "skin", "chest", "breasts", "breast", "nipples", "nipple",
    "shoulders", "legs", "arms", "hands", "hand", "fingers", "face",
    "eye", "eyes", "hips", "waist", "knees", "elbows", "knee", "elbow",
}


def _content_words(text: str) -> set[str]:
    import re as _re
    return {w for w in _re.findall(r"[a-z]+", (text or "").lower())
            if len(w) > 3 and w not in _STOP_COVER}


def _norm(text: str) -> str:
    import re as _re
    return _re.sub(r"\s+", " ", (text or "").lower()).strip()


def classify_coverage(unit: str, authored_text: str) -> dict:
    """Семантическая классификация покрытости юнита текстом поля.

    Три исхода (директива §3.2):
      full    — предложение уже реализовано автором: дословное
                нормализованное вхождение ИЛИ ≥60% содержательных слов
                юнита присутствуют в тексте поля → юнит НЕ добавляется
                (дубль не создаётся);
      partial — частичное пересечение (0 < доля < 60%) → юнит
                ПРИМЕНЯЕТСЯ: lexical overlap не доказательство покрытия;
      none    — содержательных пересечений нет → юнит применяется.
    """
    words = _content_words(unit)
    if not words:
        # содержательных слов нет (короткий/стоп-юнит) — честно считаем
        # непокрытым; идемпотентность страхует точная проверка в поле
        return {"status": "none", "ratio": 0.0, "common": [],
                "verbatim": False}
    have = _content_words(authored_text)
    common = words & have
    ratio = len(common) / len(words)
    verbatim = _norm(unit) in _norm(authored_text)
    if verbatim or ratio >= _FULL_COVERAGE:
        return {"status": "full", "ratio": round(ratio, 3),
                "common": sorted(common), "verbatim": verbatim}
    if common:
        return {"status": "partial", "ratio": round(ratio, 3),
                "common": sorted(common), "verbatim": False}
    return {"status": "none", "ratio": 0.0, "common": [],
            "verbatim": False}


def _same_effect(a: str, b: str) -> bool:
    """Один визуальный эффект у двух юнитов: ≥80% меньшего множества
    содержательных слов (минимум 2 общих слова)."""
    wa, wb = _content_words(a), _content_words(b)
    if not wa or not wb:
        return False
    common = wa & wb
    return len(common) >= 2 and \
        len(common) / min(len(wa), len(wb)) >= _DUPLICATE_EFFECT


# ------------------------------------------------------------- проводка R1+R2

def apply_proposals(slot: dict, concept: dict) -> dict:
    """Проводка предложений рецепта в РАБОЧИЙ POS слота (R1+R2 §2.4).

    Вызывается core/batch.py ДО assemble_pos() для контрактов с маркером
    visual_recipe_apply. Второй сборщик не создаётся — юниты идут в
    slot.pos существующего билдера. Прецедент приоритета неизменен:
      1. подтверждённый авторский POS слота — закон;
      2. валидированные выборы рецепта — предложения;
      3. детерминированные маппинги механик — предложения с трассировкой.

    Правила:
      - append-only: новые юниты добавляются в КОНЕЦ поля; существующие
        юниты никогда не изменяются и не удаляются;
      - идемпотентно: юнит уже в поле (точное совпадение) — no-op;
        повторный вызов на том же слоте — ноль диффа;
      - детерминировано: порядок стабилен (порядок полей реестровых
        выборок концепта); одинаковый концепт → одинаковый POS;
      - R2: канон-техники A1–A34 маршрутизируются в ГОТОВЫЙ
        production-механизм rplus_hardening.apply_canon_template (те же
        авторские массивы canon.json + anti_fill в NEG — прецедент
        T5-54), catalog RPLUS-техники — их prompt_language в поле
        категории; канон/каталог claim-гейтятся заявкой R+ («шаблон
        обслуживает заявку, не создаёт её», прецедент apply_*): слоты
        R/SFW их не получают — эскалация рейтинга машиной запрещена,
        автор пишет такой юнит сам (авторский POS приоритетнее);
      - механики VM-*, варианты словарей и recipe.light — нейтральные
        визуальные механики: применяются к любой заявке (это выбор
        автора в рецепте);
      - покрытость — семантическая (classify_coverage): full — не
        дублируем; partial/none — применяем (§3.2);
      - дубль эффекта между ПРИМЕНЁННЫМИ источниками: один эффект —
        один юнит, второй источник честно фиксируется (§3.1);
      - author-текст поля не трогаем НИКОГДА (никаких перезаписей).

    Возвращает отчёт проводки для gate-report (§3.4): applied/
    covered/claim_gated/duplicate_effect/canon_templates + trace —
    источник каждого применённого юнита виден (source → field[+unit]).
    """
    comp = compile_recipe(concept, slot)
    canon_tech = [t for t in (concept.get("technique_ids") or [])
                  if t in _canon_codes()]
    claim = slot.get("claim")
    pos = slot.setdefault("pos", {})
    # H2 (CORE HARDENING, 2026-12-21): НЕИЗМЕНЯЕМЫЙ авторский снимок
    # POS/NEG до ЛЮБОЙ проводки (включая R2 apply_canon_template):
    # системно добавленные юниты не должны попадать в «авторские»
    # (прежняя механика list(existing) брала ПОСЛЕДУЮЩИЙ AFTER-мутаций
    # снимок — канон-юниты приписывались автору). Снимок — источник
    # истины для покрытости на ПРОТЯЖЕНИИ всей сборки.
    author_pos_snapshot = {f: list(u) for f, u in pos.items()}
    author_neg_snapshot = list((slot.get("neg") or {}).get("extra") or [])
    applied: list[dict] = []
    covered: list[dict] = []
    claim_gated: list[dict] = []
    dup_effect: list[dict] = []
    canon_rows: list[dict] = []
    trace: list[str] = []

    # --- R2: канон-техники → готовый production-механизм -----------
    if canon_tech:
        from .rplus_hardening import apply_canon_template
        for code in canon_tech:
            if claim != "R+":
                reason = (f"claim {claim or '—'} ≠ R+: канон-техника "
                          "обслуживает заявку R+ (шаблон не создаёт "
                          "заявку) — юниты не применяются")
                claim_gated.append({"source": code, "reason": reason,
                                    "status": "CLAIM_GATED"})
                trace.append(f"{code}: {reason}")
                continue
            snap = {f: list(u) for f, u in pos.items()}
            snap_neg = list((slot.get("neg") or {}).get("extra") or [])
            try:
                apply_canon_template(slot, code)
            except ValueError as e:
                trace.append(f"{code}: apply_canon_template — {e}")
                continue
            added = [{"field": f, "unit": u}
                     for f in pos for u in pos[f]
                     if f not in snap or u not in snap[f]]
            neg_added = [u for u in (slot.get("neg") or {})
                         .get("extra") or []
                         if u not in snap_neg]
            if not added and not neg_added:
                trace.append(f"{code}: apply_canon_template — механика "
                             "уже опознана/юниты на месте (no-op)")
            for a in added:
                applied.append({"field": a["field"], "unit": a["unit"],
                                "source": code,
                                "coverage": "none",
                                "status": "SYSTEM_INSERTED",
                                "via": "apply_canon_template",
                                "author_unit": a["unit"] in
                                author_pos_snapshot.get(a["field"], [])})
                trace.append(f"applied: {code} → {a['field']}"
                             f"[+ «{a['unit']}»] "
                             "(apply_canon_template)")
            for u in neg_added:
                trace.append(f"applied NEG-guard: {code} → "
                             f"neg.extra[+ «{u}»]")
            canon_rows.append({"code": code,
                               "pos_units": added,
                               "neg_guards": neg_added})

    # --- предложения механик/вариантов/каталога/света -----------------
    for field, items in comp["proposals"].items():
        existing = pos.setdefault(field, [])
        # H2 (CORE HARDENING): авторские юниты поля — из НЕИЗМЕНЯЕМОГО
        # снимка ДО проводки (канон-юниты R2 уже в existing — их больше
        # НЕЛЬЗЯ приписывать автору); идемпотентность — против existing
        # (авторские + уже применённые системные)
        author_units = author_pos_snapshot.get(field, [])
        authored_text = ", ".join(author_units)
        applied_this_field = [a["unit"] for a in applied
                              if a["field"] == field]
        for item in items:
            unit, source = item["unit"], item["source"]
            if source in canon_tech:
                # обработано apply_canon_template выше (или claim-гейт)
                continue
            catalog = source.startswith("RPLUS-")
            if catalog and claim != "R+":
                reason = (f"claim {claim or '—'} ≠ R+: техника реестра "
                          "R+-калибровки применяется только к заявке R+ "
                          "(эскалация рейтинга машиной запрещена; автор "
                          "пишет юнит сам — авторский POS приоритетнее)")
                claim_gated.append({"source": source, "reason": reason,
                                    "field": field, "unit": unit,
                                    "status": "CLAIM_GATED"})
                trace.append(f"{source}: {reason}")
                continue
            if unit in author_units:
                covered.append({"field": field, "unit": unit,
                                "source": source, "ratio": 1.0,
                                "verbatim": True,
                                "status": "AUTHOR_AUTHORED"})
                trace.append(f"покрыто авторским POS (дословно): "
                             f"{source} → {field} — не добавляем (дубль "
                             "не создаётся)")
                continue
            if unit in existing:
                trace.append(f"{source}: юнит уже в {field} — "
                             "no-op (идемпотентно)")
                continue
            cov = classify_coverage(unit, authored_text)
            if cov["status"] == "full":
                covered.append({"field": field, "unit": unit,
                                "source": source,
                                "ratio": cov["ratio"],
                                "verbatim": cov["verbatim"],
                                "status": "AUTHOR_FULLY_COVERS"})
                trace.append(
                    f"покрыто текстом поля ({'дословно' if cov['verbatim'] else f"semantics {cov['ratio']:g}"}): "
                    f"{source} → {field} — не добавляем (дубль не "
                    "создаётся)")
                continue
            # дубль эффекта между ПРИМЕНЁННЫМИ источниками (не автором —
            # частичное авторское пересечение юнит НЕ подавляет, §3.2)
            twin = next((u for u in applied_this_field
                         if _same_effect(unit, u)), None)
            if twin is not None:
                dup_effect.append({"field": field, "unit": unit,
                                   "source": source, "twin": twin,
                                   "status": "DUPLICATE_EFFECT_SUPPRESSED"})
                trace.append(f"дубль эффекта: {source} «{unit}» ≈ уже "
                              f"применённое «{twin}» — один эффект один "
                              "юнит (бессмысленного дублирования нет)")
                continue
            existing.append(unit)
            applied_this_field.append(unit)
            applied.append({"field": field, "unit": unit,
                             "source": source,
                             "coverage": cov["status"],
                             "status": ("PARTIAL_OVERLAP"
                                        if cov["status"] == "partial"
                                        else "SYSTEM_INSERTED")})
            trace.append(f"applied: {source} → {field}[+ «{unit}»]"
                         + (" (частичное авторское пересечение — юнит "
                            "не подавляется)" if cov["status"] == "partial"
                            else ""))

    counts = {
        "applied": len(applied),
        "covered_by_author": len(covered),
        "claim_gated": len(claim_gated),
        "duplicate_effect": len(dup_effect),
        "canon_templates": len(canon_rows),
    }
    trace.append(f"проводка {concept.get('id')}: применено "
                 f"{counts['applied']}, покрыто автором "
                 f"{counts['covered_by_author']}, claim-гейт "
                 f"{counts['claim_gated']}, дублей эффекта "
                 f"{counts['duplicate_effect']}")
    return {
        "slot": slot.get("id") or concept.get("id"),
        "claim": claim,
        "concept_id": concept.get("id"),
        "applied": applied,
        "covered_by_author": covered,
        "claim_gated": claim_gated,
        "duplicate_effect": dup_effect,
        "canon_templates": canon_rows,
        "trace": trace,
        "counts": counts,
        "precedence": "авторский POS > выборы рецепта > маппинги "
                      "механик; исходные авторские юниты не изменены "
                      "(append-only)",
    }


def recipe_report(contract: dict, wiring: dict | None = None) -> dict:
    """REPORT для gate-report: какие слоты несут визуальный рецепт,
    какие предложения скомпилированы, что покрыто автором.

    H2 (CORE HARDENING, 2026-12-21): при переданном wiring (фактические
    отчёты apply_proposals по слотам — подготовительный слой build)
    отчёт строится по ФАКТИЧЕСКОМУ результату проводки (статусы юнитов
    AUTHOR_AUTHORED / AUTHOR_FULLY_COVERS / SYSTEM_INSERTED /
    PARTIAL_OVERLAP / DUPLICATE_EFFECT_SUPPRESSED / CLAIM_GATED), а не
    по повторной компиляции на уже мутированном слоте. wiring=None
    (исторический контракт без маркера — класс T5-55) — прежняя
    compile-семантика, байт-в-байт (история инертна).
    """
    slots = {s.get("id"): s for s in contract.get("slots") or []}
    rows = []
    for c in contract.get("concepts") or []:
        has = any(c.get(f) for f in RECIPE_FIELDS)
        if not has:
            continue
        slot = slots.get(c.get("id")) or {}
        comp = compile_recipe(c, slot)
        w = (wiring or {}).get(c.get("id"))
        if w is not None:
            # --- фактический результат проводки (H2) ---------------
            units_detail = []
            for a in w.get("applied") or []:
                units_detail.append({
                    "field": a["field"], "unit": a["unit"],
                    "source": a["source"],
                    "status": a.get("status") or "SYSTEM_INSERTED",
                    "via": a.get("via"),
                })
            for u in w.get("covered_by_author") or []:
                units_detail.append({
                    "field": u["field"], "unit": u["unit"],
                    "source": u["source"],
                    "status": u.get("status") or "AUTHOR_FULLY_COVERS",
                    "ratio": u.get("ratio"),
                    "verbatim": u.get("verbatim"),
                })
            for g in w.get("claim_gated") or []:
                units_detail.append({
                    "field": g.get("field"), "unit": g.get("unit"),
                    "source": g["source"],
                    "status": g.get("status") or "CLAIM_GATED",
                    "reason": g.get("reason"),
                })
            for d in w.get("duplicate_effect") or []:
                units_detail.append({
                    "field": d["field"], "unit": d["unit"],
                    "source": d["source"],
                    "status": d.get("status") or
                    "DUPLICATE_EFFECT_SUPPRESSED",
                    "twin": d.get("twin"),
                })
            rows.append({
                "slot": c.get("id"),
                "mechanics": c.get("mechanic_ids") or [],
                "techniques": c.get("technique_ids") or [],
                "variants": c.get("variant_refs") or [],
                "combinations": c.get("combination_refs") or [],
                "routes": c.get("route_refs") or [],
                "expected_outcome": c.get("expected_outcome") or None,
                "proposed_units": {f: [i["unit"] for i in items]
                                   for f, items in
                                   comp["proposals"].items()},
                "units_detail": units_detail,
                "units_detail_source": "wiring (фактический результат "
                                       "проводки)",
                "counts": w.get("counts") or {},
                "covered_by_author": w.get("covered_by_author") or [],
                "combination_advisories": comp["combination_advisories"],
                "route_alignment": comp["route_alignment"],
                "overlaps": comp["overlaps"],
                "outcome": comp["outcome"],
            })
            continue
        # --- историческая семантика (wiring не применялся) ----------
        covered_map = comp["covered_by_author"]
        units_detail = []
        for field, items in comp["proposals"].items():
            covered_sources = set(covered_map.get(field) or [])
            for i in items:
                units_detail.append({
                    "field": field, "unit": i["unit"],
                    "source": i["source"],
                    "covered_by_author": i["source"] in covered_sources,
                })
        rows.append({
            "slot": c.get("id"),
            "mechanics": c.get("mechanic_ids") or [],
            "techniques": c.get("technique_ids") or [],
            "variants": c.get("variant_refs") or [],
            "combinations": c.get("combination_refs") or [],
            "routes": c.get("route_refs") or [],
            "expected_outcome": c.get("expected_outcome") or None,
            "proposed_units": {f: [i["unit"] for i in items]
                               for f, items in comp["proposals"].items()},
            "units_detail": units_detail,
            "units_detail_source": "compile (wiring не применялся)",
            "covered_by_author": comp["covered_by_author"],
            "combination_advisories": comp["combination_advisories"],
            "route_alignment": comp["route_alignment"],
            "overlaps": comp["overlaps"],
            "outcome": comp["outcome"],
        })
    return {"visual_recipe": bool(rows), "rows": rows}


def recipe_gate(contract: dict) -> list[str]:
    """WARN-гейт незамороженной партии: громкие ошибки планировочных
    полей. Инертен для контрактов без полей фундамента (история
    байт-в-байт не задета)."""
    problems: list[str] = []
    for c in contract.get("concepts") or []:
        # только НОВЫЕ планировочные поля: исторические контракты
        # (T5-42…T5-54) их не несут → гейт инертен, артефакты не меняются.
        # recipe.light сам по себе НЕ активирует гейт (исторические
        # контракты несут его повсеместно): предложение света
        # компилируется compile_recipe, когда рецепт активен полями.
        if any(c.get(f) for f in RECIPE_FIELDS):
            problems += [f"recipe: {p}" for p in validate_recipe(c)]
    return problems

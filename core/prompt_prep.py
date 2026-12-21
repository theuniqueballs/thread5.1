# -*- coding: utf-8 -*-
"""core/prompt_prep.py — единый канонический подготовительный слой контракта
(CORE HARDENING H1, бриф 2026-12-21, Stage 1).

ОДИН production-путь подготовки входа для аналитики: build
(core/batch.py) и LAW CLI (tools/law_check.py / tools/t5.py law)
получают ОДИНАКОВЫЙ подготовленный контракт — wiring рецепта/Species
применяется РОВНО один раз, финальные POS/NEG собираются тем же кодом,
advisory считается ПОСЛЕ подготовки. Расхождение класса
«CLI LAW на raw контракте vs build на подготовленном» (свидетельство
T5-56: 35 vs 37 наблюдений — расхождение эпох входа) закрывается
архитектурно: оба потребителя читают результат ЭТОЙ функции.

Контракт функции подготовки (бриф §H1):
  - принимает исходный contract и параметры режима;
  - НЕ меняет исходный объект/файл — работает на глубокой копии
    (mutation boundary: единственная точка мутации — возвращаемая
    копия; исходник остаётся нетронутым);
  - применяет visual_recipe_apply / species_pos_wiring ровно один раз
    и только для незамороженных контрактов (правила ночи 2026-12-20
    PART II/III сохранены: маркер в контракте + batch не в FROZEN);
  - собирает final POS/NEG тем же кодом, что и production build
    (core/prompt.assemble_pos / assemble_neg с теми же параметрами
    эпох law_epoch/neg_epoch, что разрешает build);
  - вычисляет advisory только после подготовки POS;
  - возвращает подготовленный contract/slots + отчёты проводки
    (recipe/species wiring reports + wiring-warns) + профиль эпохи;
  - НЕ пишет файлы и НЕ обновляет историю сам по себе.

Историческая инертность: контракт без маркеров проводки (T5-42-beta…
T5-55) получает preparation = raw-слоты + pos_text/neg_text + advisory
— ровно то, что строил build до этого слоя (байт-в-байт артефакты
verify-only замороженных не меняются; проверяется регрессией
tests/test_prompt_prep_parity_2026_12_21.py).
"""
from __future__ import annotations

import copy

from . import prompt as pp
from . import quality as q
from . import species as spw
from . import visual_recipe as vrmod

# batch не в этом списке → проводка разрешена (правило build() передано
# параметром frozen — единый реестр заморозки живёт в core.batch.FROZEN;
# импорт оттуда создал бы цикл, потому frozen передаётся вызывающим кодом)


def prepare_contract(contract: dict, *, batch_id: str,
                     frozen: bool = False) -> dict:
    """Подготовить канонический аналитический вход партии (H1).

    Возвращает:
      {
        "contract":   подготовленная копия (slots с pos_text/neg_text,
                    advisory, проводкой wiring при маркерах),
        "recipe_wirings":  {slot_id: apply_proposals-отчёт},
        "species_wirings": {slot_id: wire_slot_species-отчёт},
        "wiring_warns":    [строки WARN проводки species (blocked)],
        "profile":        профиль закона (LAW-2/2.1/2.2 | None),
        "post_law":       bool эпохи,
        "strict_neg":     bool эпохи NEG-2,
        "wired":          bool — применялась ли проводка (маркеры + не FROZEN),
      }
    Исходный contract не мутируется. Файлы не пишутся.
    """
    prepared = copy.deepcopy(contract)
    profile, post_law = q.resolve_law_profile(prepared.get("law_epoch"))
    strict_neg = pp.resolve_neg_epoch(prepared.get("neg_epoch"))

    concepts_by_id = {c.get("id"): c
                      for c in prepared.get("concepts") or []}
    apply_recipe = bool(prepared.get(vrmod.WIRING_MARKER)) and not frozen
    apply_species = bool(prepared.get(spw.SPECIES_POS_MARKER)) and not frozen
    recipe_wirings: dict = {}
    species_wirings: dict = {}
    wiring_warns: list[str] = []
    slots = []
    for s in prepared["slots"]:
        if apply_recipe:
            c = concepts_by_id.get(s.get("id"))
            if c is not None and any(c.get(f) for f in vrmod.RECIPE_FIELDS):
                recipe_wirings[s["id"]] = vrmod.apply_proposals(s, c)
        if apply_species:
            wired = spw.wire_slot_species(s, concepts_by_id.get(s.get("id")))
            if wired is not None:
                if wired.get("blocked"):
                    wiring_warns.append(
                        f"speciesWiring: {wired['slot']}: "
                        f"{wired['blocked']}")
                else:
                    species_wirings[s["id"]] = wired
        pos_text = pp.assemble_pos(s.get("pos") or {})
        # эпоха NEG наследуется решением build (F7/§4.1): post-LAW — по
        # границе слова, strict base_units — NEG-2 (параметры те же).
        # Слот без neg (синтетика/минимальный контракт) — пустой NEG
        # (устойчивость к partial-контрактам, как в старом CLI-пути)
        neg_text = s.get("neg_text") or pp.assemble_neg(
            s.get("neg") or {}, claimed_subjects=s.get("claimed_subjects"),
            word_boundary=post_law, strict_base_units=strict_neg)
        slots.append({**s, "pos_text": pos_text, "neg_text": neg_text})
    prepared["slots"] = slots

    # H6 (CORE HARDENING): финальный POS-бюджет — на ФИНАЛЬНОМ pos_text
    # каждого слота ПОСЛЕ всей проводки, с атрибуцией источников
    # (авторские слова = сборка исходного pos до проводки; системные =
    # итог − авторские). Токенизация — документированная каноническая
    # pp.pos_word_count (regex [A-Za-z0-9'’_-]+); лимит —
    # pp.POS_WORDS_HARD (220; не поднимается этой задачей).
    pos_budget: list[dict] = []
    for raw_s, s in zip(contract.get("slots") or [], prepared["slots"]):
        final_words = pp.pos_word_count(s.get("pos_text") or "")
        author_words = pp.pos_word_count(
            pp.assemble_pos(raw_s.get("pos") or {}))
        pos_budget.append({
            "slot": s.get("id"),
            "words": final_words,
            "author_words": author_words,
            "system_words": max(final_words - author_words, 0),
            "limit": pp.POS_WORDS_HARD,
            "over": final_words > pp.POS_WORDS_HARD,
        })

    # advisory — ПОСЛЕ подготовки POS (как в production build: анализируется
    # рабочий pos слота после проводки, эпоха law_epoch атрибутируется)
    analyzer = q.SignalAnalyzer()
    for s in prepared["slots"]:
        s["advisory"] = analyzer.analyze(s.get("pos") or {},
                                         post_law=post_law,
                                         profile=profile)

    # H3.2 (CORE HARDENING): финальный канон-аудит на ПОДГОТОВЛЕННОМ
    # prompt — после ВСЕЙ проводки (recipe+species), на собранных
    # pos_text/neg_text: locks/NEG-гарды/инверсии из данных персонажей.
    # Инертен для контрактов без wiring-маркеров (история байт-в-байт).
    canon_audit = spw.final_canon_audit(prepared)

    return {
        "contract": prepared,
        "recipe_wirings": recipe_wirings,
        "species_wirings": species_wirings,
        "wiring_warns": wiring_warns,
        "canon_audit": canon_audit,
        "pos_budget": pos_budget,
        "profile": profile,
        "post_law": post_law,
        "strict_neg": strict_neg,
        "wired": apply_recipe or apply_species,
    }


def prepared_digest(prep: dict) -> str:
    """Детерминированный канонический дайджест подготовленного входа
    (бриф §6.1: «Final POS/NEG/advisory совпадают byte-for-byte или по
    документированному deterministic canonical serialization»).

    Сериализация: только аналитически значимые поля слотов
    (pos/neg/pos_text/neg_text/advisory/claim/id) в порядке контракта,
    json.dumps(sort_keys=True, ensure_ascii=False) — стабильно и
    воспроизводимо; одинаковый вход → одинаковый digest всегда.
    """
    import hashlib
    import json
    payload = []
    for s in prep["contract"]["slots"]:
        payload.append({
            "id": s.get("id"),
            "claim": s.get("claim"),
            "pos": s.get("pos"),
            "neg": s.get("neg"),
            "pos_text": s.get("pos_text"),
            "neg_text": s.get("neg_text"),
            "advisory": s.get("advisory"),
        })
    blob = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()

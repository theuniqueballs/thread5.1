"""core/batch.py — Batch Engine V2 (II-04 H).

BRIEF → CONCEPT SHEET → CONTRACT.json → ASSEMBLY (33 POS/NEG) →
QUALITY (гейты + квитанция) → RENDER LIST → VERDICT CAPTURE.

Стандарт 33 = 21 MAIN + 3 OC_CANON + 9 EXP — свят (инвариант).
Контракт читают гейты — «гейт проверяет контракт, а не пересказ писца».

FROZEN (post-flight 2026-12-06, приказ по T5-42): замороженная партия
НЕ пересобирается и не переписывается. build() для замороженной партии
работает в режиме verify-only: всё считается в памяти, сверяется с
диском байт-в-байт (receipt — кроме даты), файлы не трогаются.
Расхождение = кто-то изменил контракт или гейты — это громкий FAIL,
а не тихая перезапись истории.

ПОЛИТИКА В КОНВЕЙЕРЕ (вечерний приказ 2026-12-06): для ВСЕХ новых
(незамороженных) партий build() ДО записи артефактов прогоняет
core/policy.py без возможности обхода: состав 21/3/9, запрет активных
OC в MAIN без author_directive, подтверждение тройки OC CANON автором,
полные appearance locks тройки, exp_hypothesis для EXP с активным OC,
конфликт «камера × действие» (урок P03), запрещённые слова POS
(no_pos_words, Ruuj: young), честность рейтинга (advisory ≠ факт;
actual_render_rating без author_verdict — гейт). Замороженные партии
политикой не пересматриваются: несоответствие T5-42 — исторический
задокументированный дефект, не повод переписать историю.
"""
from __future__ import annotations

import hashlib
import json
import os
from datetime import date
from pathlib import Path

from . import ab
from . import characters as cc
from . import concepts as cn
from . import law
from . import lights as lt
from . import policy as pol
from . import prompt as pp
from . import prompt_prep as prep_mod
from . import quality as q
from . import readiness as rd
from . import species as spw
from . import visual as vv
from . import visual_recipe as vrmod

ROOT = Path(__file__).resolve().parent.parent
BATCHES = ROOT / "batches"

# Замороженные партии: пост-флайт приказ 2026-12-06 по T5-42 — партия
# получилась удачной по общему визуальному результату, несмотря на
# дефекты; дефекты задокументированы политикой, никакой пересборки
# задним числом.
FROZEN = {
    "T5-42-beta": ("post-flight freeze 2026-12-06: рендеры и вердикты автора — "
                   "история; состав MAIN и компактизация — задокументированные "
                   "дефекты против новой политики, не повод для пересборки"),
    # Author post-flight freeze 2026-12-07 (ad1a9bd: authoring_status контракта
    # «FINAL — FROZEN VISUAL REFERENCE», enforce — этот словарь): T5-43 —
    # успешный visual reference, вердикты автора (8×R+, фавориты P20/P23) —
    # batches/T5-43/verdicts.md; политика партии не пересматривается.
    "T5-43": ("author post-flight freeze 2026-12-07: успешный visual reference; "
              "рендеры, POS/NEG, контракт и вердикты автора — история; "
              "пересборка и перезапись запрещены"),
}
FIELD_TITLES = {
    "quality": "качество", "subject": "субъект", "identity": "идентичность",
    "body": "тело", "wardrobe": "одежда", "weave": "клеймо (1:1)",
    "action": "поза-действие", "scene": "сцена", "camera": "камера",
    "style": "стиль", "prose": "проза (≤2)",
}


def build(batch_id: str) -> dict:
    """Собрать партию из контракта: T5-NN.md + concepts.md + gate-report.md.

    Замороженная партия (FROZEN) — verify-only: артефакты пересчитываются
    в памяти и сверяются с диском; НИ ОДИН файл партии не переписывается.
    """
    bdir = BATCHES / batch_id
    contract = json.loads((bdir / "contract.json").read_text(encoding="utf-8"))
    chars = cc.load_core()
    projections = json.loads(
        cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]

    # --- ЕДИНЫЙ ПОДГОТОВИТЕЛЬНЫЙ СЛОЙ (CORE HARDENING H1, 2026-12-21,
    # Stage 1): подготовка контракта для аналитики вынесена в
    # core/prompt_prep.prepare_contract — ОДИН путь для build И LAW CLI
    # (tools/law_check.py). Функционально идентичен прежнему встроенному
    # блоку (функции/условия/параметры те же): эпоха law_epoch/neg_epoch
    # решается тем же кодом; wiring рецепта/Species — теми же вызовами по
    # тем же маркерам (маркер в контракте + batch не в FROZEN); финальные
    # POS/NEG собираются теми же assemble_pos/assemble_neg с теми же
    # параметрами; advisory — после подготовки POS. Слой работает на
    # ГЛУБОКОЙ КОПИИ (mutation boundary): исходный загруженный contract
    # больше не мутируется — вход build байт-в-байт тот же вход, что
    # получает CLI. Артефакты всех исторических партий — байт-в-байт
    # прежние (проверяется verify-only замороженных и регрессией
    # tests/test_prompt_prep_parity_2026_12_21.py).
    prep = prep_mod.prepare_contract(
        contract, batch_id=batch_id, frozen=batch_id in FROZEN)
    contract = prep["contract"]
    profile, post_law = prep["profile"], prep["post_law"]
    recipe_wirings = prep["recipe_wirings"]
    species_wirings = prep["species_wirings"]
    wiring_warns = prep["wiring_warns"] + prep["canon_audit"]

    # --- гейты (QUALITY)
    gates = q.lint_gates(contract, chars, projections)
    # SPECIES WIRING: диагностика запрещённых/карантинных рас из проводки
    # (PART III: banned/quarantine не назначаются никогда — громкий WARN)
    gates["warn"] += wiring_warns
    # SPECIES (директива ILON §3, 2026-12-17): Species-метрика появляется
    # только у незамороженных партий — замороженные артефакты байт-в-байт
    # (species-секция снимается до рендера; прецедент — oracle-gate выше)
    if batch_id in FROZEN:
        (gates.get("report") or {}).pop("species", None)
    concept_problems = cn.validate_concepts(contract["concepts"],
                                            contract["standard"])
    gates["fail"] += [f"concepts: {p}" for p in concept_problems]

    # --- сигнальный анализ (advisory, НЕ факт): вычислен ЕДИНЫМ
    # подготовительным слоем (H1) — prepare_contract считает advisory
    # на ПОДГОТОВЛЕННОМ pos ПОСЛЕ проводки тем же analyzer/эпохой/
    # профилем и теми же значениями, что прежний встроенный блок
    # (F1/F2 эпохи закона, аудит 2026-12-10/11); регрессия parity
    # (tests/test_prompt_prep_parity_2026_12_21.py) сверяет байт-в-байт.
    # Блок здесь — документационная точка: значения приходят из
    # prep["contract"].

    # --- LAW-гейт (F5, аудит 2026-12-10; LAW §5): проверки подключены к
    # реальному build. Уровень REPORT: вердикт печатается в gate-report,
    # конвейерные ярусы (FAIL/WARN) не меняются — перевод в FAIL для
    # post-LAW партий — решение автора. До-LAW партии (без маркера
    # law_epoch, включая замороженные) LAW-гейтом не прогоняются — их
    # артефакты байт-в-байт; до-LAW flood под гейтом — решение автора (а).
    if post_law:
        gates["law"] = law.law_report(contract)
        # R+ ASSEMBLY HARDENING (постмортем T5-53, директива 2026-12-18,
        # §1): LAW6 по умолчанию WARN/REPORT; перевод в FAIL — решение
        # автора: contract-поле rplus_hardening_fail или env T5_RPLUS_HARDFAIL
        # (FAIL — только нарушения формулы §1 claim R+; guard-варнинги §3/§6
        # и жанровая матрица §4 — WARN при любом режиме, soft по директиве)
        hard_fail = (contract.get("rplus_hardening")
                     and (contract.get("rplus_hardening_fail")
                          or os.environ.get("T5_RPLUS_HARDFAIL")))
        if hard_fail:
            law6_claim = [p for tag, p in (gates["law"] or {}).get(
                "problems", []) if tag == "LAW6"
                and "rplusHardening[claim]" in p]
            gates["fail"] += [f"rplusHardening: {p}" for p in law6_claim]

    # --- LAW6-эскалация (постмортем T5-53, директива ILON 2026-12-18):
    # hardening-находки едут в gate-report как REPORT/WARN по умолчанию;
    # перевод в FAIL — только явное решение автора (contract-поле
    # rplus_hardening_fail или env T5_RPLUS_HARDFAIL). Без решения
    # # автора конвейерные ярусы не меняются.
    if (contract.get("rplus_hardening_fail")
            or os.environ.get("T5_RPLUS_HARDFAIL")):
        hard = [p for tag, p in
                (gates.get("law") or {}).get("problems", [])
                if tag == "LAW6"]
        gates["fail"] += [f"rplus_hardening: {p}" for p in hard]

    # --- ORACLE ADVISORY (директива THREAD5.1 «INTEGRATE R+ EROTIC
    # ORACLE INTO EXISTING V2», 2026-12-17, crosswalk 09): мягкий ориентир
    # объёма R+ MAIN 5–6 для дизайна будущих контрактов — REPORT, не
    # гейт, не квота (перевод в FAIL/WARN — решение автора). Замороженные
    # партии ключа не получают — артефакты байт-в-байт.
    if batch_id not in FROZEN:
        gates["oracle"] = pol.main_rplus_advisory(contract)
        # Oracle usage (директива ILON §2, 2026-12-17): реестры Oracle в
        # реальном планировании — отчёт появляется ТОЛЬКО когда концепты
        # партии несут oracle-ссылки (fet/combos/fragments/seeds);
        # исторические партии ключа не получают — артефакты не меняются
        usage = pol.oracle_usage_report(contract)
        if usage["total_refs"]:
            gates["oracle"]["usage"] = usage

    # --- ПОЛИТИКА (post-flight T5-42, вечерний приказ 2026-12-06):
    # незамороженная партия не может обойти гейты политики — проверка
    # идёт в общем конвейере ДО записи артефактов, отключить нельзя.
    # Замороженная партия (T5-42-beta) политикой не пересматривается.
    if batch_id not in FROZEN:
        policy_problems = pol.validate_future_contract(contract)
        for s in contract["slots"]:
            policy_problems += pol.check_no_pos_words(s)
        records = [pol.rating_record(s) for s in contract["slots"]]
        policy_problems += pol.check_rating_honesty(records)
        gates["fail"] += [f"policy: {p}" for p in policy_problems]
        # PROSE SUPPLEMENTS TAGS (NIGHT SHIFT 2.0, 2026-12-07): аудит прозы
        # против тегов — WARN для незамороженных партий (замороженные не
        # пересматриваются задним числом, байт-в-байт verify не трогаем)
        for s in contract["slots"]:
            gates["warn"] += [f"{s['id']} prose: {w}"
                              for w in pp.prose_gate(s)]
        # LIGHTS = TYPE, NOT DEVICE (NIGHT SHIFT 2.0, приоритет 3): свет —
        # характером, не прибором; прибор — только осознанный предмет сцены;
        # одноисточниковые сцены — с NEG-гардами против спавна дубликатов
        legal_props = set(
            ((contract.get("theme") or {}).get("theme_words") or {})
            .get("legal_as_object") or [])
        for s in contract["slots"]:
            gates["warn"] += [f"{s['id']} light: {w}"
                              for w in lt.slot_light_check(s, legal_props)]
        # A+B СЛОЙ (NIGHT SHIFT 2.0, приоритет 4): реальные связи A×B и
        # согласованность регулировки силы B — advisory-WARN (B обязана
        # усиливать A, уровень — договор, не ярлык)
        for s in contract["slots"]:
            ap = s.get("ab_pair")
            if not ap:
                continue
            cam_units = (s.get("pos") or {}).get("camera") or []
            act_units = (s.get("pos") or {}).get("action") or []
            gates["warn"] += [f"{s['id']} ab: {w}"
                              for w in ab.pair_check(ap.get("a"), ap.get("b_pose"), cam_units)]
            gates["warn"] += [f"{s['id']} ab: {w}"
                              for w in ab.regulation_consistency(
                                  ap.get("regulation", ""), act_units, cam_units)]
        # §3.1 КАЛИБРОВКИ 2026-12-11: противоречивая геометрия — ошибки
        # композиции (не правила рейтинга) ловятся до него: задняя камера
        # против фронтального акцента, дубль прикрытия, поправление без
        # следствия, невидимое бельё. Advisory-WARN, все слоты без
        # исключения (замороженные партии гейтом не проходят — блок
        # незамороженных)
        for s in contract["slots"]:
            gates["warn"] += ab.check_geometry_contradiction(s)

        # DUAL-LAYER (Oracle crosswalk 07, 2026-12-17): второй верхний
        # слой под/над механическим носителем — WARN для композитора
        # будущих партий; Т5-52 P03/P33 (рендер-инъекция слоя) текстовым
        # гейтом не ловятся — задокументировано в §13.4 RATING-CALIBRATION
        for s in contract["slots"]:
            gates["warn"] += [f"{s['id']} dual: {w}"
                              for w in pp.check_dual_layer_carrier(s)]

        # POST-MORTEM T5-50 (директива 2026-12-15, PART 3/4/6/10): классы
        # дефектов, найденных рендер-проходом автора — WARN для композитора
        # БУДУЩИХ партий (перевод в FAIL — решение автора; замороженные
        # партии этим блоком не проходят, байт-в-байт verify не задет):
        #   - инверсные гарды («no ball joints» против ball joints POS —
        #     прямой конфликт P03);
        #   - «second person in frame» против вторичной сущности сцены
        #     (голограмма-компаньон P05, робот, отражение);
        #   - кадр weave × camera (суффикс клейма против кропа камеры,
        #     три инструкции кропа в одной камере — 14 слотов T5-50);
        #   - гигиена локальных тематических гардов (per_slot_guards_max,
        #     универсальные гарды без слот-основания, дубликаты ядра);
        #   - заявленные контроли EXP против фактических промптов (поза
        #     «контролируема», а PL-id меняются — PART 4).
        for s in contract["slots"]:
            gates["warn"] += [f"{s['id']} neg: {w}"
                              for w in pp.check_negation_conflicts(s)]
            gates["warn"] += [f"{s['id']} neg: {w}"
                              for w in pp.check_entity_guard_suppression(s)]
            gates["warn"] += [f"{s['id']} camera: {w}"
                              for w in pp.check_weave_camera_crop(s)]
        gates["warn"] += [f"negHygiene: {w}"
                          for w in pp.check_thematic_guard_hygiene(contract)]
        gates["warn"] += [f"expControl: {w}"
                          for w in pp.check_exp_controlled_variables(contract)]

        # R+ COMPOSITIONAL DESIGN + EXP DESIGN PRINCIPLES (директива
        # PART IV/V, 2026-12-20): композиционная логика R+ слота
        # (rplus_composition) и новая схема EXP-планирования (question/
        # pos_expression/falsification) — опциональные ПОЛЯ концептов;
        # отсутствуют у истории → проверки молчат (артефакты байт-в-байт).
        # Уровень WARN для композитора; перевод в FAIL — решение автора.
        from . import planning as pln
        slots_by_id = {s.get("id"): s for s in contract.get("slots") or []}
        for c in contract.get("concepts") or []:
            gates["warn"] += [f"{c.get('id')} {w}"
                              for w in pln.rplus_composition_check(c)]
            gates["warn"] += [f"{c.get('id')} {w}"
                              for w in pln.exp_planning_check(
                                  c, slots_by_id.get(c.get("id")))]
        gates["warn"] += [f"expPlan: {w}"
                          for w in pln.exp_pairing_check(contract)]

        # VISUAL RECIPE (THREAD5.2a Phase 2, WP-3): концепт → визуальный
        # рецепт → POS-мост. Громкие WARN для планировочных полей
        # (mechanic_ids/technique_ids/variant_refs/combination_refs/
        # route_refs/expected_outcome) ТОЛЬКО когда концепт их несёт —
        # исторические контракты инертны (байт-в-байт не задет).
        # REPORT о скомпилированных предложениях — в gate-report.
        # ПРОВОДКА (директива PART II/III, 2026-12-20): отчёты
        # применённых юнитов рецепта и Species вкладываются в REPORT —
        # только когда маркеры visual_recipe_apply/species_pos_wiring
        # активны (исторические контракты артефактов не меняют).
        gates["warn"] += vrmod.recipe_gate(contract)
        recipe_rep = vrmod.recipe_report(contract, wiring=recipe_wirings)
        if recipe_rep["visual_recipe"]:
            if recipe_wirings:
                recipe_rep["wiring"] = recipe_wirings
            gates.setdefault("report", {}).setdefault(
                "visual_recipe", recipe_rep)
        if species_wirings:
            slot_species = {
                sid: (wired.get("race"))
                for sid, wired in species_wirings.items()}
            gates.setdefault("report", {}).setdefault(
                "species_wiring", {
                    "slots": species_wirings,
                    "balance": spw.wiring_balance_report(
                        {s["id"]: None for s in contract["slots"]}
                        | slot_species),
                })

    # --- окно ротации (28 поз/89 палитр/Y последних 3 партий)
    window = vv.rotation_window(contract["rotation_window"]["batches"])
    hits = []
    for c in contract["concepts"]:
        r = c["recipe"]
        if r.get("y_card") and r["y_card"] in window["y_cards"]:
            hits.append(f"{c['id']}: Y {r['y_card']} в окне ротации")
        if c.get("palette_id") and c["palette_id"].split("_")[0] in window["palettes"]:
            hits.append(f"{c['id']}: палитра {c['palette_id']} в окне ротации")
        if r.get("pose_ref") and r["pose_ref"] in window["poses"]:
            hits.append(f"{c['id']}: поза {r['pose_ref']} в окне ротации")
    gates["fail"] += hits

    # WARN-бюджет исполняется (F4, аудит 2026-12-09): константа WARN_BUDGET
    # (II-04 §I) существовала и печаталась, но превышение не порождало ни
    # FAIL, ни отчёта — бюджет был декорацией. Семантика WARN не меняется
    # (soft по дизайну; перевод в FAIL — решение автора), но превышение
    # громко репортится в квитанции и gate-report.
    if len(gates["warn"]) > gates["warn_budget"]:
        gates["warn_over_budget"] = len(gates["warn"]) - gates["warn_budget"]

    # --- READINESS (CORE HARDENING H8, 2026-12-21): СТРУКТУРНЫЙ PASS
    # (существующая семантика receipt.verdict) ОТДЕЛЬНО от допуска к
    # выпуску: ENGINEERING_READINESS (PASS/HOLD) + AUTHORING_READINESS
    # (READY_FOR_AUTHOR_REVIEW / NEEDS_AUTHOR_REVIEW / HOLD) +
    # RENDER_READINESS=NOT_RENDER_VERIFIED (до авторского рендер-прохода
    # факт визуального качества не заявляется). Receipt-семантика НЕ
    # меняется; REPORT-секция — только для незамороженных. Источник —
    # подготовительный слой (pos_budget/canon_audit/wiring_warns) +
    # планировочные гейты + traceability.json пакета, если он задан (H7:
    # механизм будущих партий; исторические пакеты файла не несут —
    # ретроактивно не фабрикуется). WARN budget/LAW findings — с
    # disposition-логикой (неразобранные = UNRESOLVED, не скрываются).
    if batch_id not in FROZEN:
        tr_data = None
        tr_path = bdir / "traceability.json"
        if tr_path.exists():
            try:
                tr_data = json.loads(tr_path.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                tr_data = None
        gates.setdefault("report", {})["readiness"] = \
            rd.build_readiness_report(
                prep, gates=gates, fails=len(gates["fail"]),
                traceability=tr_data)
        # H6: финальный POS-бюджет по слотам (с атрибуцией источников)
        # — в REPORT; рендер печатает секцию POS-БЮДЖЕТ с превышениями
        gates.setdefault("report", {})["pos_budget"] = prep["pos_budget"]

    # --- артефакты: запись или (для замороженных) сверка без записи.
    # Имя файла — из batch_id контракта (для T5-42-beta это «T5-42.md» —
    # имя историческое, заморозка байт-в-байт не меняется).
    artifacts = {
        f"{contract['batch_id']}.md": render_batch_md(contract, gates),
        "concepts.md": cn.render_concepts_md(contract),
        "gate-report.md": render_gate_report(contract, gates),
    }
    receipt = {
        "batch": contract["batch_id"], "date": date.today().isoformat(),
        "fail": len(gates["fail"]), "warn": len(gates["warn"]),
        "sha256": hashlib.sha256(
            json.dumps(contract, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16],
        "verdict": "PASS" if not gates["fail"] else "FAIL",
    }
    if contract.get("authoring_status"):
        receipt["authoring_status"] = contract["authoring_status"]
    if profile:
        # F2 (аудит 2026-12-11): квиток несёт профиль закона — доставка
        # advisory привязана к версии калибровки (аддендум В1/В4);
        # до-LAW партии — ключа нет, receipt байт-в-байт
        receipt["law_profile"] = profile
    if batch_id in FROZEN:
        return _verify_frozen(batch_id, bdir, artifacts, receipt, gates)
    # Дата квитка — штамп СОСТОЯНИЯ, а не прогона (та же семантика летучего
    # поля, что и в _verify_frozen): повторная сборка с теми же смысловыми
    # полями сохраняет прежнюю дату — статусные прогоны не грязнят дерево.
    receipt_path = bdir / "receipt.json"
    if receipt_path.exists():
        try:
            old_receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            old_receipt = None
        if isinstance(old_receipt, dict) and all(
                old_receipt.get(k) == receipt.get(k)
                for k in ("batch", "fail", "warn", "sha256", "verdict",
                          "authoring_status") if k in receipt):
            receipt["date"] = old_receipt.get("date", receipt["date"])
    for name, text in artifacts.items():
        (bdir / name).write_text(text, encoding="utf-8")
    receipt_path.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    return {"receipt": receipt, "gates": gates}


def _verify_frozen(batch_id: str, bdir: Path, artifacts: dict,
                   receipt: dict, gates: dict) -> dict:
    """Verify-only для замороженной партии: сверка с диском, записи нет.

    T5-42.md / concepts.md / gate-report.md — байт-в-байт; receipt — по
    стабильным полям (batch/fail/warn/sha256/verdict; дата — летучее поле
    и не сравнивается). Расхождение — громкий FAIL: кто-то изменил
    контракт или гейты замороженной партии.
    """
    problems: list[str] = []
    for name, text in artifacts.items():
        disk = (bdir / name).read_text(encoding="utf-8") if (bdir / name).exists() else None
        if disk != text:
            problems.append(
                f"{batch_id}/{name}: пересчёт не совпал с замороженным файлом "
                "(контракт или гейты изменились?) — перезапись запрещена")
    disk_receipt = json.loads((bdir / "receipt.json").read_text(encoding="utf-8"))
    for field in ("batch", "fail", "warn", "sha256", "verdict"):
        if disk_receipt.get(field) != receipt[field]:
            problems.append(
                f"{batch_id}/receipt.json: поле {field}: диск «{disk_receipt.get(field)}» "
                f"≠ пересчёт «{receipt[field]}» — замороженная квитанция разошлась")
    if problems:
        raise RuntimeError(
            "FROZEN «" + batch_id + "» не воспроизводится: "
            + "; ".join(problems)
            + ". Перезапись замороженной партии запрещена (post-flight 2026-12-06)."
            + FROZEN.get(batch_id, ""))
    return {"receipt": disk_receipt, "gates": gates, "frozen": True,
            "frozen_reason": FROZEN[batch_id]}


# ------------------------------------------------------------- T5-NN.md

def render_batch_md(con: dict, gates: dict) -> str:
    t = con["theme"]
    lines = [
        f"# THREAD 5.1 — {con['batch_id']} «{con['title'].upper()}» — БАТЧ",
        "",
    ]
    if con.get("authoring_status"):
        # хвост статуса — от статуса, не константа: подтверждённая партия
        # (FINAL/PASS) выпущена, DRAFT — ждёт автора (T5-43, NIGHT SHIFT 2.0
        # 2026-12-07: раньше «ждёт автора» печатался и для выпущенной)
        released = "FINAL" in con["authoring_status"].upper() or "PASS" in con["authoring_status"].upper()
        tail = ("— партия выпущена; фактический тир неизвестен до вердикта автора"
                if released else
                "— окончательного PASS нет, партия ждёт решения автора")
        lines += [f"СТАТУС: **{con['authoring_status']}** {tail}", ""]
    lines += [
        f"V2 BETA · ядро: {con['core_version']} · MODE: **{con['mode']}** · "
        f"стиль: **{con.get('target_style', '—')}** · стандарт 33 = 21 MAIN + "
        f"3 OC CANON + 9 EXP · слот-грамматика V2 (типизированные поля)",
        "",
        f"## ТЕМА: {t['name']}",
    ] + [f"- {a}" for a in t.get("axioms", [])] + [
        "", "## ANTI",
    ] + [f"- {a}" for a in t.get("anti", [])] + [
        "", f"## PROMISE: {t.get('promise', '—')}",
        "",
        "## THEME-ECHO (словарь предметов)",
        ", ".join(t.get("echo_vocabulary", [])),
        "",
        "## ТЕМА-СЛОВА (легально как предмет / никогда)",
        "- легально как предметы: " + ", ".join(t.get("theme_words", {}).get("legal_as_object", [])),
        "- никогда (IP/титул): " + ", ".join(t.get("theme_words", {}).get("never", [])),
        "",
        f"## ГИПОТЕЗА ПАРТИИ: {con.get('hypothesis', '—')}",
        "",
        f"## ОЖИДАНИЯ (фальсифицируемые): " + "; ".join(con.get("expectations", [])),
        "",
        "## СЛОТЫ (33)",
        "",
    ]
    hyps = {c["id"]: c.get("exp_hypothesis")
            for c in (con.get("concepts") or [])}
    for s in con["slots"]:
        lines += render_slot(s, hyps.get(s["id"]))
    lines += ["", "## КВИТАНЦИЯ",
              f"- FAIL: {len(gates['fail'])} · WARN: {len(gates['warn'])} "
              f"(бюджет ≤{gates['warn_budget']}) · полная глубина — gate-report.md"]
    if gates.get("warn_over_budget"):
        lines += [f"- ВНИМАНИЕ: WARN-БЮДЖЕТ ПРЕВЫШЕН — {len(gates['warn'])} > "
                  f"{gates['warn_budget']} (перебор {gates['warn_over_budget']}); "
                  "II-04 §I: метрика не декорация, решение о FAIL — за автором"]
    lines += [f"- advisory-полосы: " + ", ".join(
                  f"{s['id']}={s['advisory']['advisory_band']}" for s in con["slots"])[:1000],
              "- R+ VOLT — авторский интент партии, НЕ автоматическое "
              "доказательство фактического результата (II-A2)"]
    return "\n".join(lines) + "\n"


def render_slot(s: dict, hyp: dict | None = None) -> list[str]:
    # advisory-доступ выровнен (F6, аудит 2026-12-09): строкой ниже был
    # недостижимый гард if s.get('advisory') — при отсутствии advisory
    # прямое s['advisory']['advisory_band'] поднимало бы KeyError раньше.
    # Отсутствие advisory теперь честно печатается «—», поведение при
    # наличии advisory — байт-в-байт прежнее
    adv = s.get("advisory") or {}
    score = f" ({adv['score']})" if adv.get("score") is not None else ""
    out = [
        f"### {s['id']} — {s.get('code_name', '')} "
        f"({s.get('genre', '—')} · {s.get('character_name', s.get('character_id', '?'))} · "
        f"{s.get('claim', '—')} · advisory {adv.get('advisory_band', '—')}"
        f"{score})",
        "",
    ]
    if s.get("thesis"):
        out += [f"THESIS: «{s['thesis']}»", ""]
    if s.get("gag_stack"):
        out += ["Гэг-стек: " + " · ".join(s["gag_stack"]), ""]
    out += ["POS:", s["pos_text"], "", "NEG:", s["neg_text"], ""]
    if s.get("claimed_subjects"):
        out += [f"Носители концепции (гарды условных юнитов сняты): "
                + ", ".join(s["claimed_subjects"]), ""]
    # EXP-протокол гипотезы (F2, аудит 2026-12-09): полный протокол
    # эксперимента доезжает до авторского артефакта — автор ревьюит
    # утверждение/переменную/контроль/критерий без открытия contract.json
    # (II-04 §E). ГАРД по criterion: поле появилось в T5-45; гипотезы
    # замороженных T5-42-beta/T5-43 его не несут — их артефакты не меняются
    # (verify-only байт-в-байт; регтест закрепляет эту предпосылку)
    if hyp and hyp.get("criterion"):
        out += [
            f"EXP-ПРОТОКОЛ «{hyp.get('hypothesis_id', '—')}»:",
            f"- утверждение: {hyp.get('statement', '—')}",
            f"- переменная: {hyp.get('variable', '—')}",
            f"- контроль: {hyp.get('control', '—')}",
            f"- ожидание: {hyp.get('expectation', '—')}",
            f"- критерий: {hyp.get('criterion', '—')}",
            "",
        ]
    # R+ VOLT: использованные сигналы и полы приказа — только когда контракт
    # несёт доказательство (поле новых партий; T5-42 его не имеет — история
    # не перерисовывается)
    ev = s.get("rating_evidence")
    if ev:
        sig = ", ".join(ev.get("signals") or []) or "—"
        floors = ", ".join(ev.get("floors") or []) or "—"
        out += [f"R+ VOLT: сигналы — {sig}; полы приказа — {floors}; "
                "фактический тир — неизвестен до вердикта автора", ""]
    return out


# --------------------------------------------------------- gate-report.md

def render_gate_report(con: dict, gates: dict) -> str:
    lines = [
        f"# GATE REPORT — {con['batch_id']} (V2 diet, II-08 §3.4)",
        "",
    ]
    if con.get("authoring_status"):
        lines += [f"СТАТУС: **{con['authoring_status']}**", ""]
    lines += [
        f"FAIL: **{len(gates['fail'])}** · WARN: **{len(gates['warn'])}** "
        f"(бюджет {gates['warn_budget']}; полный список — здесь, цензуры нет)",
        "",
        "## FAIL (HARD)",
    ]
    if gates.get("warn_over_budget"):
        # F4 (аудит 2026-12-09): WARN_BUDGET исполняется — превышение
        # громко репортится здесь и в квитанции; WARN остаётся soft,
        # перевод в FAIL — решение автора (II-04 §I)
        lines += [
            f"## WARN-БЮДЖЕТ ПРЕВЫШЕН: {len(gates['warn'])} > "
            f"{gates['warn_budget']} (перебор {gates['warn_over_budget']}) — "
            "II-04 §I исполняется; решение о переводе в FAIL — за автором",
            "",
        ]
    lines += [f"- {f}" for f in gates["fail"]] or ["- пусто"]
    lines += ["", "## WARN (SOFT, гипотезы до вердикт-статистики)"]
    lines += [f"- {w}" for w in gates["warn"]] or ["- пусто"]
    law_rep = gates.get("law")
    if law_rep:
        # F5 (аудит 2026-12-10): машиночитаемый след LAW-прогона — только у
        # post-LAW партий (маркер law_epoch); до-LAW партии артефактами не
        # меняются. REPORT-уровень: FAIL из LAW — решение автора.
        # F2 (аудит 2026-12-11): вердикт печатает профиль закона
        lines += [
            "", "## LAW (PROMPT AUTHORING LAW — REPORT, не гейт)",
            f"- вердикт: {law_rep['verdict']} · профиль закона: "
            f"{law_rep.get('profile') or '—'} · перевод в FAIL — решение "
            "автора (F5 аудита 2026-12-10)",
        ]
        lines += [f"- {tag}: {msg}" for tag, msg in law_rep["problems"]] \
            or ["- чисто — все пять проверок пройдены"]
        lines += [f"- note: {n}" for n in law_rep["notes"]]
    oracle_rep = gates.get("oracle")
    if oracle_rep:
        # ORACLE (2026-12-17, crosswalk 09): мягкий ориентир объёма R+ MAIN
        # — REPORT для композитора следующих партий; не гейт, не квота;
        # requested rating ≠ фактический тир (rating_honesty)
        lines += [
            "", "## ORACLE (R+ EROTIC — advisory, не гейт)",
            f"- ориентир R+ MAIN: {oracle_rep['rplus_main']} из "
            f"{oracle_rep['main_total']} (мягкая цель 5–6; вердикт "
            f"{oracle_rep['verdict']}; перевод в FAIL/WARN — решение автора)",
        ]
        lines += [f"- note: {n}" for n in oracle_rep["notes"]]
        usage = oracle_rep.get("usage")
        if usage:
            # Oracle usage (директива ILON §2): реестры Oracle в реальном
            # планировании партии — какие FET-направления/рецепты/фрагменты/
            # сидов задействованы слотами. REPORT: ссылки — авторские,
            # тиров реестром не выдаётся (никаких автоматических решений)
            lines += [
                f"- реестры Oracle в планировании: слотов со ссылками "
                f"{usage['slots_with_oracle']} · всего ссылок "
                f"{usage['total_refs']} — FET {len(usage['used']['fet'])} · "
                f"рецептов {len(usage['used']['combos'])} · фрагментов "
                f"{len(usage['used']['fragments'])} · сидов "
                f"{len(usage['used']['seeds'])}",
                f"- задействовано: {', '.join(usage['used']['fet'] + usage['used']['combos']) or '—'}",
            ]
    dr = gates["report"]
    lines += [
        "", "## REPORT (метрики, не гейтят)",
        f"- драм-биты: {dr['distinct_beats']} — {dr['beat_counts']}",
        f"- семьи носителей: {dr['carrier_families']} — {dr['carrier_family_counts']}",
        f"- дистанции: {dr['distances']} · ракурсы: {dr['angles']} · "
        f"фрейминги: {dr['framings']}",
        f"- клетки D×A: {dr['cell_counts']}",
        f"- аффекты: {dr['affect_counts']}",
        f"- граничные попадания (анти-формульный маркер): {dr['boundary_hits']}",
    ]
    sp_dr = (dr.get("species") or {})
    if sp_dr and con.get("species_epoch"):
        # SPECIES (директива ILON §3, 2026-12-17): использование рас —
        # в отчёте разнообразия; REPORT, не гейт (слоты без расы — штатно).
        # Печатается только у партий с маркером species_epoch (новые
        # партии): исторические gate-report'ы не перегенерируются другим
        # текстом — прецедент дрейф-№2 (ночь 12-17) и P3 плана UNIFIED.
        lines += [
            f"- Species: слотов с расой {sp_dr.get('slots_with_species')} из "
            f"{sp_dr.get('slots_with_species', 0) + sp_dr.get('human_or_plain_slots', 0)}"
            f" · различных рас {sp_dr.get('distinct_species')} — {sp_dr.get('species_counts')}"
            f" · без расы (человек) {sp_dr.get('human_or_plain_slots')}",
        ]
    vrep = (dr.get("visual_recipe") or {})
    if vrep:
        # VISUAL RECIPE (WP-3, THREAD5.2a Phase 2): детерминированный мост
        # концепт→POS. REPORT только у партий, чьи концепты несут
        # планировочные поля фундамента — артефакты истории не меняются.
        lines += ["", "## VISUAL RECIPE (WP-3 — предложения POS, advisory)"]
        for row in vrep["rows"]:
            lines += [
                f"- {row['slot']}: механики {', '.join(row['mechanics'])} · "
                f"техники {', '.join(row['techniques']) or '—'} · варианты "
                f"{', '.join(row.get('variants') or []) or '—'} · "
                f"комбинации {', '.join(row.get('combinations') or [])
                              or '—'} · маршруты "
                f"{', '.join(row['routes']) or '—'} · ожидание "
                f"{row['expected_outcome'] or '—'}",
            ]
            for ud in row.get("units_detail") or []:
                lines.append(
                    f"    - [{ud['field']}] «{ud['unit']}»"
                    + (" — покрыто автором"
                       if ud.get("covered_by_author") else "")
                    + (f" (источник: {ud['source']})"))
            for adv in row.get("combination_advisories") or []:
                lines.append(f"    - комбинация (advisory): {adv}")
            for ra in row.get("route_alignment") or []:
                miss = ', '.join(ra.get("missing_mechanics") or []) or '—'
                cand = ', '.join(
                    ra.get("declared_candidate_techniques") or []) or '—'
                lines.append(
                    f"    - маршрут {ra.get('route')} «{ra.get('name')}»: "
                    f"требует {', '.join(ra.get('required_mechanics')
                                          or []) or '—'} · НЕ заявлено "
                    f"в mechanic_ids: {miss} · кандидаты в technique_ids: "
                    f"{cand} · intended: {ra.get('intended_outcome')}")
            for ov in row.get("overlaps") or []:
                lines.append(
                    f"    - ПЕРЕСЕЧЕНИЕ [{ov.get('field')}]: {ov.get('left')}"
                    f" и {ov.get('right')} — общее: "
                    f"{', '.join(ov.get('common_words') or [])}"
                    " — решение композитора")
            outcome = row.get("outcome")
            if outcome:
                lines.append(
                    f"    - исход (проверяемая постановка): «"
                    f"{outcome.get('expected')}»")
                for er in outcome.get("mechanic_evidence") or []:
                    if er.get("unresolved"):
                        lines.append(
                            f"      · {er.get('vm')}: UNRESOLVED — "
                            "эмпирики в индексе нет, ожидание "
                            "проверяемо только рендером+вердиктом автора")
                    else:
                        for e in er.get("evidence") or []:
                            lines.append(
                                f"      · {er.get('vm')} → механика "
                                f"«{e.get('mechanic')}»: claimed "
                                f"{e.get('claimed')} · verified "
                                f"{e.get('verified')} · actual_rplus "
                                f"{e.get('actual_rplus')}")
                lines.append(
                    "      · тир решает рендер + вердикт автора "
                    "(evidence-index — read-only эмпирика, advisory)")
        lines += [
            "- приоритет: авторский POS > выборы рецепта > маппинги "
            "механик; slot.pos не перезаписывается",
        ]
        wiring = vrep.get("wiring") or {}
        if wiring:
            # ПРОВОДКА РЕЦЕПТА (PART II §3.4, 2026-12-20): не декоративная
            # секция — доказательство воздействия на реальный POS. Видно:
            # скомпилировано → применено (источник каждого юнита) →
            # покрыто автором → claim-гейт → дубли эффекта.
            lines += ["",
                      "### ПРОВОДКА (visual_recipe_apply — предложения "
                      "реально применены в рабочий POS)"]
            for sid, w in wiring.items():
                c = w.get("counts") or {}
                lines += [
                    f"- {sid} (claim {w.get('claim') or '—'}): применено "
                    f"{c.get('applied', 0)} · покрыто автором "
                    f"{c.get('covered_by_author', 0)} · claim-гейт "
                    f"{c.get('claim_gated', 0)} · дублей эффекта "
                    f"{c.get('duplicate_effect', 0)}",
                ]
                for a in w.get("applied") or []:
                    via = (f" ({a['via']})" if a.get("via") else "")
                    extra = (" (частичное авторское пересечение — юнит "
                             "не подавляется)"
                             if a.get("coverage") == "partial" else "")
                    lines.append(
                        f"    - применено: {a['source']} → "
                        f"{a['field']}[+ «{a['unit']}»]{via}{extra}")
                for cv in w.get("covered_by_author") or []:
                    how = ("дословно" if cv.get("verbatim")
                           else f"semantics {cv.get('ratio'):g}")
                    lines.append(
                        f"    - покрыто авторским POS ({how}): "
                        f"{cv['source']} «{cv['unit']}» → {cv['field']} — "
                        "юнит не дублируется")
                for g in w.get("claim_gated") or []:
                    lines.append(
                        f"    - claim-гейт: {g['source']} — {g['reason']}")
                for d in w.get("duplicate_effect") or []:
                    lines.append(
                        f"    - дубль эффекта: {d['source']} "
                        f"«{d['unit']}» ≈ применённое «{d['twin']}» — "
                        "один эффект один юнит")
                for t in w.get("canon_templates") or []:
                    if t.get("neg_guards"):
                        lines.append(
                            f"    - канон-шаблон {t['code']}: NEG-гарды "
                            f"anti_fill[+ {', '.join(t['neg_guards'])}]")
            lines += [
                "- порядок: append-only; повторная сборка детерминирована; "
                "повторное применение идемпотентно (юнит уже в поле — no-op)",
            ]
    sw_rep = (dr.get("species_wiring") or {})
    if sw_rep:
        # SPECIES POS WIRING (PART III, 2026-12-20): расы реально вписаны
        # в анатомию identity/body (не wardrobe) + clarifier + анти-морда
        # гарды NEG (системный фикс класса P16 постмортема T5-55).
        lines += ["", "## SPECIES POS WIRING (species_pos_wiring)"]
        for sid, w in (sw_rep.get("slots") or {}).items():
            origin = w.get("origin") or "—"
            lines.append(
                f"- {sid}: {w.get('race')} {w.get('race_name', '')} "
                f"· источник: {origin}")
            if w.get("body_tags"):
                lines.append(f"    - body[+]: {'; '.join(w['body_tags'])}")
            if w.get("identity_clarifier"):
                lines.append(
                    f"    - identity[+ clarifier]: "
                    f"{w['identity_clarifier']}")
            if w.get("neg_guards"):
                lines.append(
                    f"    - neg.extra[+ анти-морда]: "
                    f"{', '.join(w['neg_guards'])}")
            if w.get("note"):
                lines.append(f"    - {w['note']}")
        bal = sw_rep.get("balance") or {}
        if bal:
            lines += [
                f"- баланс партии: слотов с расой "
                f"{bal.get('slots_with_species')} из "
                f"{bal.get('slots_total')} · ориентир ~½ "
                f"({bal.get('target_band')} — advisory, не квота) · "
                f"в диапазоне: {bal.get('in_target_band')}",
                f"- {bal.get('note', '')}",
            ]

    # --- READINESS (CORE HARDENING H6/H8, 2026-12-21): структурный
    # результат и допуск к выпуску — РАЗДЕЛЬНО; бюджет финального POS —
    # по слотам с атрибуцией источников. Только незамороженные партии
    # (замороженные — байт-в-байт verify-only, секций не несут).
    rd_rep = (gates.get("report") or {}).get("readiness")
    if rd_rep is not None:
        lines += [
            "",
            "## READINESS (допуск к выпуску — отдельно от "
            "structural verdict, H8)",
            f"- STRUCTURAL_RESULT: **{rd_rep['structural_result']}** "
            "(существующая семантика receipt.verdict — не меняется)",
            f"- ENGINEERING_READINESS: **"
            f"{rd_rep['engineering_readiness']}**",
            f"- AUTHORING_READINESS: **{rd_rep['authoring_readiness']}**",
            f"- RENDER_READINESS: **{rd_rep['render_readiness']}** — "
            "до авторского рендер-прохода факт визуального качества "
            "не заявляется",
        ]
        for r in rd_rep.get("hold_reasons") or []:
            lines.append(f"  - HOLD: {r}")
        for r in rd_rep.get("review_reasons") or []:
            lines.append(f"  - REVIEW: {r}")
        for r in rd_rep.get("info_reasons") or []:
            lines.append(f"  - info: {r}")
        lines.append(f"  - {rd_rep['dispositions']['note']}"
                     f" (LAW findings: "
                     f"{rd_rep['dispositions']['law_findings']})")
        lines.append(f"  - {rd_rep['advisory_note']}")
    pb_rep = (gates.get("report") or {}).get("pos_budget")
    if pb_rep:
        over = [b for b in pb_rep if b.get("over")]
        lines += [
            "",
            "## POS-БЮДЖЕТ (финальный POS после всех проводок, H6)",
            f"- токенизация: `[A-Za-z0-9'’_-]+` (pp.pos_word_count) · "
            f"лимит {pb_rep[0]['limit'] if pb_rep else '—'} · превышений: "
            f"**{len(over)}** из {len(pb_rep)} слотов",
        ]
        for b in over:
            lines.append(
                f"  - {b['slot']}: {b['words']} слов > {b['limit']} "
                f"(авторские {b['author_words']}, системная проводка "
                f"+{b['system_words']}) — тихого обрезания нет")
    lines += [
        "",
        "## Якоря приказа (фикстуры, НЕ вывод движка)",
        "- X=120 (видно соски без прикрытия) · комбо=108 (бельё+поза+ракурс) · "
        "тейп=93 (топлес+тейп) — константы приказов 2026-11-26 / 2026-12-05",
        "",
        "## Заявления честности",
        "- advisory-полосы — анализ ТЕКСТА, не изображений; вердикт автора — "
        "единственный судья факта",
        "- diversity-пороги — рекомендации-гипотезы (soft) до набора "
        "вердикт-статистики (II-07 §1.5)",
    ]
    return "\n".join(lines) + "\n"

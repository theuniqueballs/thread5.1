"""core/policy.py — Cast & Composition Policy V2 (post-flight T5-42, 2026-12-06).

Политика состава партии + послерендерные уроки, как ИСПОЛНИМЫЙ код
(не отчёт). Источник данных — data/cast-policy.json.

Правила:
  1. Канонический состав 33 = 21 MAIN + 3 OC CANON + 9 EXP (свят);
  2. MAIN собирается из визуального фонда (расы/кины, телосложения, лица,
     волосы/глаза, одежда, франшизные гости по брифу). Активный OC CANON —
     НЕ автоматический источник каста для MAIN (исключение — прямой приказ
     автора: author_directive в слоте). T5-42 заморожен: его состав MAIN —
     исторический факт, не повод для пересборки;
  3. Тройка OC CANON выбирается АВТОРОМ под тему (rule_source —
     thread5/specs/oc-canon.json). Автор молчит → предложить три кандидатуры,
     не подставлять реестр молча. Для тройки обязательны полные каноничные
     ограничения внешности (essential appearance locks);
  4. EXP — эксперименты: слот с активным OC требует exp_hypothesis
     (одна переменная); кандидаты не становятся каноном без вердикта автора.

Замороженные партии (core/batch.py FROZEN) политикой не пересматриваются:
никаких автоматических исправлений задним числом.

Вечерний приказ 2026-12-06: политика В КОНВЕЙЕРЕ — core/batch.py build()
прогоняет validate_future_contract / check_no_pos_words / честность
рейтинга для всех незамороженных партий до записи артефактов; обход
невозможен (интеграционные тесты TestPolicyPipeline).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import characters as cc
from . import prompt as pp

ROOT = Path(__file__).resolve().parent.parent
POLICY_FILE = ROOT / "data" / "cast-policy.json"

_POLICY_CACHE: dict | None = None


def load() -> dict:
    global _POLICY_CACHE
    if _POLICY_CACHE is None:
        _POLICY_CACHE = json.loads(POLICY_FILE.read_text(encoding="utf-8"))
    return _POLICY_CACHE


def standard() -> dict:
    return load()["standard"]


# --------------------------------------------------------------- валидация каста

def _active_oc_ids() -> set[str]:
    return {cid for cid, c in cc.load_core().items()
            if c["kind"] == "OC" and c["status"] == "active"}


def validate_cast(concepts: list[dict]) -> list[str]:
    """Проверка каста БУДУЩЕЙ партии по политике состава.

    Вызывается конвейером (core/batch.py) и авторингом новых партий ДО
    записи артефактов. Замороженные партии (T5-42-beta) через этот гейт
    не пропускаются — политика без задних чисел.
    """
    problems: list[str] = []
    std = standard()

    # 1. состав 21/3/9
    classes = [c.get("class") for c in concepts]
    if len(concepts) != std["total"]:
        problems.append(f"каст: {len(concepts)} слотов, хочу {std['total']}")
    for cls, want in (("MAIN", std["main"]), ("OC_CANON", std["oc_canon"]),
                      ("EXP", std["exp"])):
        got = classes.count(cls)
        if got != want:
            problems.append(f"класс {cls}: {got}, хочу {want}")

    active_oc = _active_oc_ids()

    # 2. MAIN — запрет автозаполнения активными OC
    for c in concepts:
        if c.get("class") != "MAIN":
            continue
        cid = c.get("character_id")
        if cid in active_oc and not c.get("author_directive"):
            problems.append(
                f"{c.get('id')}: MAIN {cid} — активный OC CANON. MAIN собирается "
                "из визуального фонда; активный OC в мейне — только прямой "
                "приказ автора (author_directive)")

    # 3. OC CANON — тройка по авторскому решению + полные ограничения
    trio = [c for c in concepts if c.get("class") == "OC_CANON"]
    if trio and not all(c.get("author_directive") for c in trio):
        problems.append(
            "тройка OC CANON не подтверждена автором (author_directive): "
            "молчание автора → ПРЕДЛОЖИТЬ три кандидатуры (policy.propose_oc_trio), "
            "не заполнять молча")
    for c in trio:
        cid = c.get("character_id")
        if cid is None:
            problems.append(
                f"{c.get('id')}: OC CANON без персонажа ядра — тройку собирают "
                "из каноничных OC с полными locks, не из визуального фонда")
            continue
        if not cc.has_full_locks(cid):
            problems.append(
                f"{c.get('id')}: OC CANON {cid} без полных каноничных ограничений "
                "внешности (essential appearance locks) — тройка требует их")

    # 4. EXP — слот с активным OC требует гипотезу (одна переменная)
    for c in concepts:
        if c.get("class") != "EXP":
            continue
        cid = c.get("character_id")
        second = c.get("second_character_id")
        if (cid in active_oc or second in active_oc) and not c.get("exp_hypothesis"):
            problems.append(
                f"{c.get('id')}: EXP с активным OC ({cid or second}) без "
                "exp_hypothesis — существующий персонаж в EXP только под "
                "гипотезу одной переменной")
    return problems


def validate_future_slots(slots: list[dict]) -> list[str]:
    """Послерендерные уроки композиции для будущих слотов (post-flight):

    - T5-42: конфликт «камера × действие» (урок P03; с 2026-12-12 —
      и chest-зона TORSO_ZONE, урок P03/P20 T5-47);
    - T5-43: конфликт архитектуры рук (урок P14 — скрещенные руки +
      ладони на поверхности = лишние руки на рендере);
    - T5-43: голые токены предметов без составной формы (урок
      «колокольчик и расчёска» — bell/comb читаются бытовыми предметами);
    - T5-47 (стадия 2 ночи 2026-12-12, F6а–в): lean-into-lens ×
      eye-level фронтальный портрет (диагностика P03 — риск выворота
      шеи); ≥2 малых предметов в шейно-плечевой зоне при действии в
      верхней зоне (артефакт P08).

    Вызывается конвейером и авторингом следующих партий; замороженные
    T5-42/T5-43/T5-47 не пересматриваются задним числом."""
    problems: list[str] = []
    for s in slots:
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_camera_action_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_limb_pose_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_bare_prop_tokens(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_lean_neck_conflict(s)]
        problems += [f"{s.get('id')}: {p}"
                     for p in pp.check_neck_shoulder_props(s)]
    return problems


def validate_future_contract(contract: dict) -> list[str]:
    """Полный гейт БУДУЩЕЙ партии: каст + слоты + дрейф поз + темы.
    Один вход для новых билдеров.

    Директива автора 2026-12-12 (T5-48 VERDICT INGEST + POLICY /
    CALIBRATION REWORK): + VOLT minimum R (§2), + умная ротация тройки
    OC (§3), + согласование эпох закона и NEG (§4.1/§6.2). Исторические
    партии не пересматриваются: T5-48 (VOLT PG-13 ×3, повтор тройки
    T5-47) — задокументированные несоответствия новой политике, зафик-
    сированные в отчёте, не повод для пересборки отрендеренной партии.
    """
    return (validate_cast(contract.get("concepts") or [])
            + validate_future_slots(contract.get("slots") or [])
            + pp.check_pose_action_drift(contract)
            + check_oc_topics(contract)
            + check_volt_minimum_rating(contract)
            + check_oc_trio_rotation(contract)
            + check_neg_epoch(contract))


# --------------------------------------------- VOLT minimum R (директива §2)
#
# Правило автора (2026-12-12): VOLT не может иметь requested rating ниже
# R. VOLT — не просто категория необычной композиции: в ней присутствует
# эротическое, возбуждающее или иное явно сексуально заряжённое
# направление, соответствующее как минимум R. Задумка ниже R — NICHE,
# не VOLT. Фактический тир после рендера НЕ переписывается ради статистики:
# VOLT-слот с фактическим PG-13 помечается VOLT_RENDER_TIER_MISMATCH
# (наблюдение в LAB-сторе), requested rating не подменяет факт.

VOLT_MINIMUM_TIERS = ("R", "R+", "X")


def check_volt_minimum_rating(contract: dict) -> list[str]:
    """Запрет сборки VOLT-слота с заявкой ниже R (precheck/contract
    validation, директива §2.1–2.3). Возвращает список проблем."""
    problems: list[str] = []
    for s in contract.get("slots") or []:
        if (s.get("genre") or "").strip().upper() != "VOLT":
            continue
        claim = s.get("claim")
        if claim in VOLT_MINIMUM_TIERS:
            continue
        problems.append(
            f"{s.get('id')} VOLT: заявка {claim!r} ниже R — VOLT несёт явно "
            "сексуально заряжённое направление уровня минимум R; концепция "
            "ниже R — NICHE, не VOLT (директива 2026-12-12, §2)")
    return problems


def volt_render_mismatch_slots(contract: dict,
                                observations: list[dict]) -> list[str]:
    """После рендера: VOLT-слоты с фактическим тиром ниже R (§2.4).

    Фактический PG-13/SFW сохраняется как реальный результат автора —
    тир не исправляется ради красивой статистики и не подменяется
    requested rating. Возвращает метки «PXX: VOLT_RENDER_TIER_MISMATCH
    (факт <R, сохранён как есть)» для LAB/отчёта."""
    by_slot = {o.get("slot_id"): o for o in observations or []}
    marks: list[str] = []
    for s in contract.get("slots") or []:
        if (s.get("genre") or "").strip().upper() != "VOLT":
            continue
        obs = by_slot.get(s.get("id"))
        if not obs:
            continue
        actual = obs.get("actual_render_rating")
        if actual in (None, "R", "R+", "X"):
            continue  # Pending — не выдумываем; R+ и выше — норма VOLT
        marks.append(
            f"{s['id']}: VOLT_RENDER_TIER_MISMATCH (факт {actual} < R — "
            "сохранён как реальный результат, тир не поднимается и не "
            "подменяется заявкой)")
    return marks


# --------------------------------------- умная ротация тройки OC (директива §3)
#
# Правило автора (2026-12-12, после повтора T5-47 → T5-48): по умолчанию
# персонажи непосредственно предыдущей партии не выбираются; предпочитать
# давно не появлявшихся; учитывать пригодность под тему и полноту канона;
# НЕ абсолютный запрет и НЕ требование прокрутить весь каст; явный запрос
# автора на конкретного OC всегда приоритетен и разрешает повтор; если
# трёх подходящих без недавнего повтора нет — не добавлять случайных и не
# повторять молча: вывести причину и запросить решение автора.


def _batch_sort_key(batch_id: str) -> tuple:
    """Ключ порядка партий: T5-42-beta < T5-43 < … < T5-48 (суффикс
    «-beta» — ранняя вариация того же номера)."""
    m = re.match(r"^T5-(\d+)(.*)$", str(batch_id or ""))
    if not m:
        return (0, 1, str(batch_id))
    return (int(m.group(1)), 1 if m.group(2) else 0, str(batch_id))


def oc_participation_history() -> dict[str, dict]:
    """История участия OC в партиях по диску (batches/*/contract.json).

    Возвращает {batch_id: {"oc_canon_trio": sorted ids тройки OC CANON,
    "participants": sorted ids всех OC в любых слотах партии}}. Порядок
    партий выводится сортировкой ключа (T5-42-beta < … < T5-48).
    Повреждённый контракт партии — громкий ValueError (история ротации —
    policy-критичные данные, тихий пропуск подменял бы факт)."""
    batches_dir = ROOT / "batches"
    active_oc = _active_oc_ids()
    history: dict[str, dict] = {}
    for cdir in sorted(batches_dir.iterdir()):
        cfile = cdir / "contract.json"
        if not cfile.is_file():
            continue
        try:
            contract = json.loads(cfile.read_text(encoding="utf-8"))
        except (ValueError, OSError) as e:
            raise ValueError(
                f"{cdir.name}: contract.json не читается — история ротации "
                f"OC не собирается молча ({e})") from e
        trio, participants = set(), set()
        concepts = {c.get("id"): c for c in contract.get("concepts") or []}
        for s in contract.get("slots") or []:
            cid = s.get("character_id")
            if cid not in active_oc:
                continue
            participants.add(cid)
            c = concepts.get(s.get("id")) or {}
            if c.get("class") == "OC_CANON":
                trio.add(cid)
        history[cdir.name] = {"oc_canon_trio": sorted(trio),
                              "participants": sorted(participants)}
    return history


def _previous_batch(history: dict, current_batch: object) -> str | None:
    """Непосредственно предыдущая партия по номеру (текущая исключается).

    T5-50 (2026-12-14): «предыдущая» — старший номер НИЖЕ собираемой
    партии, а не просто максимум по остальным — иначе сборка T5-50
    превращала T5-49 в «следующую» и cooldown считался от будущего.
    Батчи с номером выше текущего (собираемые позже/параллельно)
    исключаются; равные (T5-42-beta vs T5-42) не «предыдущие» сами себе.
    """
    cur = _batch_sort_key(current_batch)
    if cur[0] == 0:  # небатчевый сентинел («__new__», T9-99 вне диска) —
        # партия ЕЩЁ не в истории: её номер выше всех существующих
        # (тесты и proposal используют такие маркеры для «собираемой»)
        cur = (10 ** 9, 1, "")
    others = [b for b in history if b != current_batch
              and _batch_sort_key(b) < cur]
    if not others:
        return None
    return max(others, key=_batch_sort_key)


def check_oc_trio_rotation(contract: dict,
                           history: dict | None = None) -> list[str]:
    """Полный молчаливый повтор тройки OC CANON предыдущей партии — FAIL.

    Директива §3: не абсолютный запрет (частичное пересечение допустимо —
    автор может намеренно вернуть конкретного персонажа), но полный повтор
    «как в прошлый раз» молча не собирается. Явное решение автора
    разрешает повтор: контракт несёт oc_canon_trio.explicit_author_repeat
    = true (автор поимённо подтвердил повтор тройки — прецедент T5-48,
    где повтор был прямым приказом автора, остаётся историей).
    T5-48 задним числом не меняется: повтор зафиксирован как основание
    нового правила (директива §3)."""
    oc_concepts = [c for c in contract.get("concepts") or []
                   if c.get("class") == "OC_CANON"]
    if not oc_concepts:
        return []
    trio = {c.get("character_id") for c in oc_concepts if c.get("character_id")}
    if len(trio) < 3:
        return []  # неполную тройку ловит validate_cast — свой гейт
    history = history if history is not None else oc_participation_history()
    prev = _previous_batch(history, contract.get("batch_id"))
    if not prev:
        return []  # предыдущей партии нет — правилу нечего проверять
    prev_trio = set(history[prev]["oc_canon_trio"])
    if not prev_trio or trio != prev_trio:
        return []  # не полный повтор
    oc_meta = contract.get("oc_canon_trio") or {}
    if oc_meta.get("explicit_author_repeat") is True:
        return []  # явное решение автора — повтор разрешён (§3.5)
    return [
        f"тройка OC CANON {sorted(trio)} полностью повторяет тройку "
        f"предыдущей партии {prev} — умная ротация по умолчанию не выбирает "
        "персонажей предыдущей партии (директива 2026-12-12, §3): "
        "ротация (propose_oc_trio) либо явное решение автора "
        "(oc_canon_trio.explicit_author_repeat=true)"]


# ------------------------------------- согласование эпох LAW × NEG (§4.1/§6.2)

LAW_21_HISTORICAL_BATCHES = {"T5-48"}
"""LAW-2.1 — историческая эпоха T5-48 (первая партия профиля). Новые партии
не собираются под LAW-2.1: hold-81 floor снят с будущих партий директивой
§8 (T5-48: 0/8 подтверждений R+ у hold-81-заявок, P02 пересмотрен)."""


def check_neg_epoch(contract: dict) -> list[str]:
    """Партия новой эпохи закона собирается со строгой семантикой NEG.

    - law_epoch=LAW-2.2 (профиль после переработки R+ calibration) требует
      neg_epoch=«NEG-2»: компактное ядро базы + явные списки base_units,
      никакого автоматического разворачивания пустого списка (§4.1);
    - law_epoch=LAW-2.1 вне исторической партии T5-48 — отказ: hold-81
      floor не возвращается в будущие партии (§6.2/§8), T5-48 — история.
    """
    law = contract.get("law_epoch")
    neg = contract.get("neg_epoch")
    problems: list[str] = []
    if law == "LAW-2.2" and neg != "NEG-2":
        problems.append(
            "контракт LAW-2.2 без neg_epoch=NEG-2 — новая эпоха закона "
            "собирается со строгой семантикой NEG (компактное ядро + "
            "явные списки base_units, §4.1 директивы 2026-12-12)")
    if (law == "LAW-2.1"
            and contract.get("batch_id") not in LAW_21_HISTORICAL_BATCHES):
        problems.append(
            f"контракт собран под LAW-2.1 вне исторической партии "
            f"{sorted(LAW_21_HISTORICAL_BATCHES)} — новые партии несут "
            "LAW-2.2 (директива §6.2: hold-81 floor снят с будущих партий "
            "после T5-48 0/8; T5-48 — отрендеренная история, не "
            "пересобирается)")
    return problems


# ------------------------------------------------ темы OC CANON (ADDENDUM №5 §X)
#
# Дополнение «OC CANON TOPIC COMPLIANCE» (2026-12-12): системная причина
# потери индивидуальных тем — тема жила ТОЛЬКО в свободном тексте thesis
# слота, ядро её не читало (0 обращений к thesis в core/), единственной
# «проверкой» был разовый assert билдера на вхождение ИМЕНИ темы в thesis
# — формальное упоминание названия, не содержательная реализация (§X.5
# директивы прямо запрещает считать это достаточным).
#
# Контракт тем — единственное место хранения: сам контракт партии
# (никакого параллельного реестра/второй системы). Активация — в
# validate_future_contract (конвейер build() и авторинг _precheck):
# замороженные партии гейтом не прогоняются (байт-в-байт), исторические
# до-директивные партии при пересборке честно FAIL — их не пересобирают.

def _pos_text(slot: dict) -> str:
    """POS-текст слота: собранный или развёрнутый из полей грамматики."""
    if slot.get("pos_text"):
        return slot["pos_text"]
    parts: list[str] = []
    for v in (slot.get("pos") or {}).values():
        if isinstance(v, list):
            parts += [str(x) for x in v]
        else:
            parts.append(str(v))
    return " ".join(parts)


def _distinctive_tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", (text or "").lower())
            if len(w) > 3}


def check_oc_topics(contract: dict) -> list[str]:
    """Контракт индивидуальных тем тройки OC CANON (ADDENDUM №5 §X).

    Общая тема батча и индивидуальные темы OC — два уровня задания, они
    не заменяют друг друга: MAIN ориентируется на тему батча; каждый
    OC-слот обязан реализовывать СВОЮ тему пользователя; EXP —
    самостоятельная категория (без пользовательских тем OC).

    oc_topics = {"status": "CONFIRMED",  # строго CONFIRMED (ADDENDUM №6): любой другой статус — отказ до генерации
                 "assignments": [        # ровно по числу OC-концептов
                   {"slot_id": "P01", "character_id": "zia",
                    "user_topic": "<тема автора вербатим>",
                    "scene_reasoning": "<как тема проявляется в конкретной сцене слота — содержательное объяснение, не пересечение токенов>",
                    "realization": ["<видимый элемент>", ...]},  # ≥ 2
                 ]}

    Возвращает список проблем (пустой = контракт тем исполнен).
    """
    problems: list[str] = []
    concepts = contract.get("concepts") or []
    slots = contract.get("slots") or []
    oc_concepts = [c for c in concepts if c.get("class") == "OC_CANON"]
    oc_topics = contract.get("oc_topics")

    # §X.1/§X.2: пользовательские темы живут только на OC-слотах —
    # перенос в MAIN/EXP обязательство не закрывает
    oc_ids = {c["id"] for c in oc_concepts}
    for s in slots:
        if s.get("user_topic") and s.get("id") not in oc_ids:
            problems.append(
                f"{s['id']} ocTopics: пользовательская тема вне OC-слота — "
                "индивидуальные темы принадлежат OC CANON, MAIN следует "
                "теме батча, EXP — самостоятельная категория")

    if not oc_concepts:
        if oc_topics:
            problems.append("ocTopics: контракт тем без OC-концептов — "
                            "темы привязываются к тройке OC CANON")
        return problems

    if not oc_topics:
        problems.append(
            "ocTopics: тройка OC CANON без контракта индивидуальных тем — "
            "с ADDENDUM №5 (2026-12-12, §X) новый авторинг обязан нести "
            "oc_topics: общая тема батча НЕ заменяет индивидуальные темы "
            "(до-директивные партии не пересобираются, их история не "
            "переписывается задним числом)")
        return problems

    status = (oc_topics.get("status") or "").strip().upper()
    # ADDENDUM №6 PART 3: статус строго CONFIRMED — произвольный
    # статус (DRAFT/TBD/MAYBE/пустой) не проходит; PENDING AUTHOR —
    # неопределённость, автор фиксирует назначение до генерации
    if status != "CONFIRMED":
        problems.append(
            f"ocTopics: статус «{status or '—'}» ≠ CONFIRMED — назначение "
            "тем не зафиксировано; неопределённость не выдумывается "
            "молча: автор фиксирует «OC-слот → персонаж → тема» до "
            "генерации")
        return problems

    assignments = oc_topics.get("assignments") or []
    if len(assignments) != len(oc_concepts):
        problems.append(
            f"ocTopics: назначений {len(assignments)}, OC-слотов "
            f"{len(oc_concepts)} — каждый OC-слот получает ровно одну тему")
        return problems

    slot_by_id = {s.get("id"): s for s in slots}
    theme_name = ((contract.get("theme") or {}).get("name") or "").strip().lower()
    seen_topics: dict[str, str] = {}
    seen_slots: dict[str, str] = {}
    oc_pos_tokens: dict[str, set[str]] = {}
    oc_realization: dict[str, list[set[str]]] = {}

    for a in assignments:
        sid = a.get("slot_id")
        topic = (a.get("user_topic") or "").strip()
        realization = a.get("realization") or []
        if sid not in oc_ids:
            problems.append(f"ocTopics: {sid or '—'} не OC-слот — тема "
                            "назначается только слоту тройки OC CANON")
            continue
        if sid in seen_slots:
            problems.append(f"ocTopics: {sid} назначен дважды")
            continue
        seen_slots[sid] = topic
        if not topic:
            problems.append(f"ocTopics: {sid} без темы пользователя")
            continue
        if not (a.get("character_id") or "").strip():
            problems.append(
                f"ocTopics: {sid}: назначение без персонажа — явное "
                "соответствие «слот → персонаж → тема» обязательно "
                "(полнота распределения, §X.4)")
            continue
        if topic.lower() in seen_topics:
            problems.append(
                f"ocTopics: тема «{topic}» назначена дважды "
                f"({seen_topics[topic.lower()]} и {sid}) — каждая тема "
                "используется ровно один раз")
        else:
            seen_topics[topic.lower()] = sid
        if theme_name and topic.lower() == theme_name:
            problems.append(
                f"ocTopics: {sid}: индивидуальная тема = имени общей темы "
                f"«{topic}» — подмена уровня: тема батча не заменяет "
                "индивидуальную тему OC (§X.2)")
        c = next(x for x in oc_concepts if x["id"] == sid)
        if a.get("character_id") and a["character_id"] != c.get("character_id"):
            problems.append(
                f"ocTopics: {sid}: назначен {a['character_id']}, концепт "
                f"несёт {c.get('character_id')} — соответствие слот ↔ "
                "персонаж обязательное распределение до генерации (§X.4)")

        # §X.5: содержательная реализация — видимые элементы в POS слота
        s = slot_by_id.get(sid) or {}
        pos_tokens = _distinctive_tokens(_pos_text(s))
        oc_pos_tokens[sid] = pos_tokens

        # ADDENDUM №6 PART 3: содержательное объяснение КАК тема
        # проявляется в конкретной сцене слота — не только пересечение
        # токенов: уникальные слова ещё не доказывают, что смысл темы
        # действительно перенесён в промпт
        reasoning = (a.get("scene_reasoning") or "").strip()
        r_tokens = _distinctive_tokens(reasoning)
        if not reasoning:
            problems.append(
                f"ocTopics: {sid}: нет scene_reasoning — содержательного "
                "объяснения того, как тема проявляется в конкретной сцене "
                "слота (токены-пересечение темы и POS — недостаточное "
                "доказательство смысла, ADDENDUM №6)")
        elif r_tokens and r_tokens <= _distinctive_tokens(topic):
            problems.append(
                f"ocTopics: {sid}: scene_reasoning дословно повторяет "
                "название темы — нужно объяснение реализации в сцене, "
                "не повтор пользовательской темы")
        elif not (r_tokens & pos_tokens):
            problems.append(
                f"ocTopics: {sid}: scene_reasoning не связано со сценой "
                "слота (нет общих токенов с POS) — объяснение обязано "
                "описывать фактическую сцену промпта, не абстрактную "
                "тему")
        elems: list[set[str]] = []
        if len(realization) < 2:
            problems.append(
                f"ocTopics: {sid}: realization < 2 конкретных видимых "
                "элементов — что делает тему узнаваемой на изображении?")
        for el in realization:
            el_tokens = _distinctive_tokens(el)
            elems.append(el_tokens)
            if not el_tokens:
                problems.append(
                    f"ocTopics: {sid}: элемент реализации «{el}» без "
                    "различимых токенов")
            elif not (el_tokens & pos_tokens):
                problems.append(
                    f"ocTopics: {sid}: элемент «{el}» отсутствует в POS — "
                    "тема записана, но промпт её игнорирует (§X.5)")
        oc_realization[sid] = elems

    missing = [sid for sid in sorted(oc_ids) if sid not in seen_slots]
    if missing:
        problems.append(f"ocTopics: OC-слоты без темы: {missing}")

    # §X.5 swap-тест: три OC-промпта не взаимозаменаемы — у каждого ≥ 2
    # якоря темы, которых нет в POS двух других
    for sid, elems in oc_realization.items():
        other_tokens: set[str] = set()
        for other_sid, tok in oc_pos_tokens.items():
            if other_sid != sid:
                other_tokens |= tok
        distinctive = sum(1 for el in elems if el and not (el & other_tokens))
        if len(oc_pos_tokens) > 1 and distinctive < 2:
            problems.append(
                f"ocTopics: {sid}: различимых якорей темы {distinctive} "
                "(<2) — промпт переносим на другой OC-слот без потерь: "
                "индивидуальная тема реализована недостаточно конкретно "
                "(§X.5 swap-тест)")
    return problems


# --------------------------------------------------------------- предложение тройки

def propose_oc_trio(theme_hints: list[str] | None = None,
                    explicit_choices: list[str] | None = None,
                    previous_batch: str | None = None) -> dict:
    """Предложить три кандидатуры в тройку OC CANON для авторского решения.

    УМНАЯ РОТАЦИЯ (директива автора 2026-12-12, §3 — после повтора
    T5-47 → T5-48):
    1. По умолчанию НЕ предлагаются персонажи, участвовавшие в
       непосредственно предыдущей партии (история по диску; предыдущая —
       старший номер партии, не считая собираемой).
    2. При прочих равных предпочитаются давно не появлявшиеся (сортировка
       по давности последнего участия).
    3. Пригодность под тему (theme_hints) — главный ранг; полнота канона
       обязательна: кандидатом становится только OC с полными appearance
       locks (тройка без полных locks не собирается — validate_cast).
       Персонаж НЕ выбирается только ради формальной ротации.
    4. Это не абсолютный запрет и не требование прокрутить весь каст:
       явный запрос автора (explicit_choices) всегда приоритетен и
       РАЗРЕШАЕТ ПОВТОР — поимённо выбранные автором OC идут первыми с
       пометкой author_choice.
    5. Если трёх подходящих кандидатов без недавнего повтора найти не
       удалось — список короче трёх с ключом ask_author и причиной:
       случайных/неподходящих OC не добавляем, старых молча не повторяем —
       решение за автором.

    Ранжирование детерминировано (тема → давность → алфавит); ничего не
    пишется ни в контракт, ни в ядро.
    """
    hints = [h.lower() for h in (theme_hints or []) if h]
    history = oc_participation_history()
    current = previous_batch  # собираемая партия в истории не значится
    prev = _previous_batch(history, current)
    recent = set(history[prev]["participants"]) if prev else set()
    last_used: dict[str, int] = {}
    for bid, rec in history.items():
        n = _batch_sort_key(bid)[0]
        for cid in rec["participants"]:
            last_used[cid] = max(last_used.get(cid, 0), n)
    explicit = [c for c in (explicit_choices or []) if c]

    scored: list[tuple] = []
    for cid, c in cc.load_core().items():
        if c["kind"] != "OC" or c["status"] != "active":
            continue
        if not cc.has_full_locks(cid):
            continue  # полнота канона обязательна (§3.3) — тройка без locks не собирается
        if cid in explicit:
            continue  # явные выборы автора обрабатываются отдельно (первые)
        if cid in recent and cid not in explicit:
            continue  # default cooldown (§3.1); явный запрос автора — в explicit
        blob = " ".join(filter(None, [
            c["name"],
            " ".join(str(m) for m in c["appearance"].get("signature_marks") or []),
            c["appearance"].get("hair") or "",
            c["appearance"].get("kin_race") or "",
            (c["usage"].get("notes") or "") if isinstance(c["usage"], dict) else "",
        ])).lower()
        score = sum(1 for h in hints if h and h in blob)
        scored.append((-score, last_used.get(cid, 0), cid, c["name"]))
    scored.sort()  # тема → давность (меньше = давно не появлялся) → алфавит

    proposals: list[dict] = []
    for cid in explicit:
        c = cc.load_core().get(cid)
        if c is None or c.get("kind") != "OC" or c.get("status") != "active":
            continue
        proposals.append({
            "character_id": cid, "name": c["name"],
            "full_locks": cc.has_full_locks(cid),
            "author_choice": True,
            "last_used_batch": last_used.get(cid),
        })
    for _s, _u, cid, name in scored[:max(0, 3 - len(proposals))]:
        proposals.append({
            "character_id": cid, "name": name,
            "full_locks": True,
            "last_used_batch": last_used.get(cid),
        })
    ask_author = len(proposals) < 3
    out = {
        "proposal": proposals,
        "note": ("ПРЕДЛОЖЕНИЕ — решает автор. Молчание автора ≠ выбор. "
                 "Включение в тройку OC CANON требует полных каноничных "
                 "ограничений внешности (essential appearance locks)."),
        "source": ("умная ротация автора 2026-12-12 (§3): по умолчанию без "
                   "участников предыдущей партии, предпочтение давно не "
                   "появлявшимся, полные locks обязательны; явный выбор "
                   "автора (author_choice) разрешает повтор; <3 "
                   "подходящих → ask_author, без случайной подмены"),
        "rotation": {
            "previous_batch": prev,
            "cooldown_default": sorted(recent) if prev else [],
            "rule": ("не абсолютный запрет; полный молчаливый повтор тройки "
                     "запрещён гейтом check_oc_trio_rotation; повтор по "
                     "явному решению автора — oc_canon_trio."
                     "explicit_author_repeat=true"),
        },
    }
    if ask_author:
        out["ask_author"] = (
            f"подходящих кандидатов без недавнего повтора меньше трёх "
            f"({len(proposals)}/3"
            + (f", предыдущая партия {prev}" if prev else "")
            + "): случайные/неподходящие OC не добавляются и старые молча "
            "не повторяются — решение за автором (директива §3.6)")
    return out


# --------------------------------------------------------------- честность рейтинга

def rating_record(slot: dict) -> dict:
    """Честная запись рейтинга: ЧЕТЫРЕ раздельных поля, не одно.

    requested_rating — заявка контракта (целевой интент, не доказательство);
    text_advisory   — advisory машины по тексту (полоса+score+confidence);
    actual_render_rating — фактический тир РЕНДЕРА, None до вердикта автора
                           (только автор заполняет, после рендера);
    author_verdict  — вердикт автора (delivered/not-delivered/…), None до него.

    Слот «доставил R+» нельзя писать только из claim=R+.
    """
    advisory = slot.get("advisory") or {}
    return {
        "slot": slot.get("id"),
        "requested_rating": slot.get("claim"),
        "text_advisory": {
            "band": advisory.get("advisory_band"),
            "score": advisory.get("score"),
            "confidence": advisory.get("confidence"),
            "note": advisory.get("note"),
        },
        "actual_render_rating": slot.get("actual_render_rating"),
        "author_verdict": slot.get("author_verdict"),
        "law": load()["rating_honesty"],
    }


def check_rating_honesty(records: list[dict]) -> list[str]:
    """Гейт честности: actual/verdict заполняет ТОЛЬКО автор; advisory —
    текст; заявка ≠ факт. Веса не подгоняются (якоря — ручные константы)."""
    problems: list[str] = []
    for r in records:
        sid = r.get("slot")
        if r.get("actual_render_rating") is not None and r.get("author_verdict") is None:
            problems.append(
                f"{sid}: фактический тир заполнен без вердикта автора — "
                "actual_render_rating ставит только автор")
        if r.get("text_advisory", {}).get("band") and not r.get("text_advisory", {}).get("note"):
            problems.append(f"{sid}: advisory без пометки «анализ текста»")
    return problems


# ---------------------------------- MAIN R+ объём (Oracle crosswalk 09)
#
# Директива THREAD5.1 «INTEGRATE R+ EROTIC ORACLE INTO EXISTING V2»
# (2026-12-17), crosswalk строка 09: мягкий ориентир 5–6 R+ MAIN в
# дизайне контракта следующих партий — REPORT, не гейт, не квота.
# Источник: комментарий-коррекция Issue №1 §5.1–5.2 (T5-52 недозаложил
# R+ MAIN: только P06/P14, оба tape-93; ориентиры T5-49 ≈ 6, T5-50 ≈ 5)
# + Oracle 09-production-guidelines. Перевод в FAIL/WARN — решение
# автора; requested rating ≠ фактический тир (rating_honesty).

MAIN_GENRES = ("VOLT", "NICHE")   # MAIN-пул партии (OC/EXP — не MAIN)
TAPE_CARRIER_RE = re.compile(r"\btape\b|\btaped\b|tape-93", re.I)


def main_rplus_advisory(contract: dict) -> dict:
    """Мягкий ориентир объёма R+ MAIN — REPORT для gate-report, не гейт.

    Считает заявленные R+ среди MAIN-слотов (genre VOLT/NICHE) и носители
    tape-93 среди них. Вердикты:
      OK              — объём в ориентире 5–6 (или выше — не проблема);
      BELOW_TARGET    — меньше 5: контракт недозаложил R+ MAIN — чинить
                        дизайн контракта, не надежду на генератор;
      NO_RPLUS_MAIN   — ноль: заявленного R+ в MAIN нет вовсе.
    Носители: все R+ MAIN на одном tape-93 — advisory о разнообразии
    (confirmed standalone без тейпа: mesh-knots/harness-straps/latex).
    Никаких понижений тиров и правок партий — отчёт для композитора
    следующих партий. MAIN-жанры без заявки R+ — безразличны к отчёту.

    ILON §2 (2026-12-17): расширен решением автора «доля tape до 30%
    среди R+ MAIN — мягкая рекомендация, не запрет» — tape_share теперь
    вычисляется явно (доля + вердикт TAPE_WITHIN/TAPE_OVER_SOFT) и
    семьями носителей R+ MAIN (carrier_family концептов). Всё — REPORT:
    перевод в FAIL/WARN — решение автора, автоматических рейтинговых
    решений нет.
    """
    pol = load().get("main_rplus_volume") or {}
    lo, hi = (pol.get("soft_target") or [5, 6])[0], (pol.get("soft_target") or [5, 6])[1]
    main_slots = [s for s in contract.get("slots") or []
                  if (s.get("genre") or "").strip().upper() in MAIN_GENRES]
    rplus = [s for s in main_slots
             if (s.get("claim") or "").strip().upper() == "R+"]
    tape_ids: list[str] = []
    for s in rplus:
        pos = s.get("pos") or {}
        blob = " ".join((pos.get("wardrobe") or [])
                        + (pos.get("weave") or [])).lower()
        if TAPE_CARRIER_RE.search(blob):
            tape_ids.append(s.get("id"))
    n, tape_n = len(rplus), len(tape_ids)
    notes: list[str] = []
    if not main_slots:
        verdict = "NO_MAIN"
        notes.append("MAIN-слоты в контракте не найдены — ориентир "
                     "не применим")
    elif n == 0:
        verdict = "NO_RPLUS_MAIN"
        notes.append(
            "заявленных R+ MAIN нет вовсе — ориентир 5–6 требует дизайна "
            "контракта, не надежды на генератор (Oracle 09)")
    elif n < lo:
        verdict = "BELOW_TARGET"
        notes.append(
            f"R+ MAIN: {n} из {len(main_slots)} — ниже мягкого ориентира "
            f"{lo}–{hi} (исторические якоря: T5-49 ≈ 6 · T5-50 ≈ 5; "
            "T5-52 недозаложил: только P06/P14, оба tape-93): вернуть "
            "объём на этапе дизайна контракта")
    else:
        verdict = "OK"
        notes.append(
            f"R+ MAIN: {n} из {len(main_slots)} — в мягком ориентире "
            f"{lo}–{hi} (не гейт; выше ориентира — не проблема)")

    # --- tape share (решение автора: ≤30% мягкая рекомендация) ---
    tape_share_pct = round(100.0 * tape_n / n, 1) if n else 0.0
    tape_share_verdict = "NO_TAPE" if tape_n == 0 else (
        "TAPE_WITHIN_SOFT" if tape_share_pct <= 30.0 else "TAPE_OVER_SOFT")
    if n and tape_n:
        share_note = (f"tape-93 несут {tape_n} из {n} R+ MAIN — доля "
                      f"{tape_share_pct}% от мягкой рекомендации ≤30%")
        if tape_n == n:
            share_note += (" — все R+ MAIN на одном носителе: опереться на "
                           "confirmed standalone без тейпа (mesh-knots · "
                           "harness-straps · latex-second-skin)")
        else:
            share_note += " — носители разнесены"
        notes.append(share_note)
    elif n:
        notes.append("tape-93 среди R+ MAIN не заявлено — квота «≤30%» "
                     "выполнена с запасом")

    # --- семьи носителей R+ MAIN (разнообразие, REPORT) ---
    fam_counts: dict[str, int] = {}
    concept_by_slot = {c["id"]: c for c in contract.get("concepts") or []}
    for s in rplus:
        c = concept_by_slot.get(s.get("id")) or {}
        fam = (c.get("carrier_family") or "—").strip() or "—"
        fam_counts[fam] = fam_counts.get(fam, 0) + 1
    carrier_families_note = (
        "семьи носителей R+ MAIN: " + ", ".join(
            f"{fam}×{cnt}" for fam, cnt in sorted(
                fam_counts.items(), key=lambda x: -x[1])) if fam_counts else
        "семьи носителей R+ MAIN: концептов без полей — разнообразие не "
        "оценивается")
    notes.append(carrier_families_note + "; квота «≤30% tape» — мягкая цель "
                 "ПОСЛЕ возврата объёма, не закон")
    return {
        "verdict": verdict,
        "rplus_main": n,
        "main_total": len(main_slots),
        "tape_carriers": tape_n,
        "tape_share_pct": tape_share_pct,
        "tape_share_verdict": tape_share_verdict,
        "soft_target": [lo, hi],
        "carrier_family_counts": fam_counts,
        "notes": notes,
    }


# ------------------------------------------------- Oracle usage (ILON §2)

def oracle_usage_report(contract: dict) -> dict:
    """Использование реестров Oracle партией — REPORT, не гейт.

    Директива ILON §2: «Сделай Oracle доступным в реальном планировании
    партии, а не только в документации». Контракт несёт необязательные
    ссылки слотов на реестры (concepts[].oracle: {fet, combo, fragments,
    seeds}). Отчёт агрегирует: какие FET-направления/рецепты C01–C50/
    фрагменты/сидов задействованы, какие из них заявлены в R+ MAIN/EXP.
    Присутствие ссылок — авторское решение планировщика; их отсутствие
    — не дефект (реестры advisory). Оценки тиров реестром НЕ выдаются
    (никаких автоматических рейтинговых решений)."""
    used = {"fet": [], "combos": [], "fragments": [], "seeds": []}
    per_slot: dict[str, dict] = {}
    for c in contract.get("concepts") or []:
        o = c.get("oracle") or {}
        if not o:
            continue
        per_slot[c["id"]] = {
            "fet": o.get("fet") or [],
            "combo": o.get("combo") or [],
            "fragments": o.get("fragments") or [],
            "seeds": o.get("seeds") or [],
        }
        for f in o.get("fet") or []:
            if f not in used["fet"]:
                used["fet"].append(f)
        for k in o.get("combo") or []:
            if k not in used["combos"]:
                used["combos"].append(k)
        for fr in o.get("fragments") or []:
            if fr not in used["fragments"]:
                used["fragments"].append(fr)
        for sd in o.get("seeds") or []:
            if sd not in used["seeds"]:
                used["seeds"].append(sd)
    total = sum(len(v) for v in used.values())
    return {
        "slots_with_oracle": len(per_slot),
        "used": used,
        "per_slot": per_slot,
        "total_refs": total,
        "note": "Oracle-реестры в планировании: ссылки — авторские; "
                "advisory-данные; оценка тиров реестром не выдаётся",
    }


# --------------------------------------------------------------- no_pos_words

def check_no_pos_words(slot: dict) -> list[str]:
    """Слова, запрещённые в POS персонажа (Ruuj: 'young' подталкивает
    рендерер к юному лицу — взрослость подаётся взрослыми маркерами)."""
    cid = slot.get("character_id")
    banned = cc.no_pos_words(cid)
    if not banned:
        return []
    problems: list[str] = []
    for field, units in (slot.get("pos") or {}).items():
        for u in units or []:
            for w in banned:
                if re.search(rf"\b{re.escape(w)}\b", u, re.I):
                    problems.append(
                        f"{slot.get('id')}: слово «{w}» запрещено в POS {cid} "
                        f"(поле {field}: «{u}»)")
    return problems

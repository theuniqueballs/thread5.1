"""core/lab.py — LAB / Feedback Core V2 (II-04 J, EXECUTION §6).

Вердикт автора — главный источник истины о конечном изображении; отрица-
тельный результат — первый класс (T5-40). Гипотезы несут протокол одной
переменной (H-23 — образец). Золотой корпус: вердикт → якорь
{claim, delivered, author_note, ph_text}.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCHES = ROOT / "batches"


def verdict_template(batch_id: str) -> str:
    """Место для рендер-вердиктов по каждому слоту (заполняет автор)."""
    bdir = BATCHES / batch_id
    contract = json.loads((bdir / "contract.json").read_text(encoding="utf-8"))
    # advisory-колонка считается машиной (F3, аудит 2026-12-09: раньше
    # стоял жёсткий «—» — колонка притворялась данными; SignalAnalyzer —
    # тот же анализ текста, что в gate-report: advisory не решает судьбу,
    # вердикт автора — единственный судья)
    from .quality import SignalAnalyzer, resolve_law_profile
    analyzer = SignalAnalyzer()
    # F1/F2 (аудит 2026-12-11): эпоха контракта доезжает до вердикт-шаблона
    # и разрешается через реестр law_profiles — post-LAW партия получает
    # advisory-колонку и атрибуцию своего профиля (demo D1: раньше analyze
    # звался с дефолтом legacy). До-LAW партии (без маркера, включая
    # замороженные) — legacy-путь, шаблон байт-в-байт.
    profile, post_law = resolve_law_profile(contract.get("law_epoch"))
    lines = [
        f"# VERDICTS — {batch_id} (LAB, заполняет автор)",
        "",
        "Статусы: delivered / not-delivered / better-than-claim / worse / "
        "rejected · тир: SFW / PG-13 / R / R+ / X (факт изображения, не заявка).",
        "Вердикт автора — единственный судья; advisory машины — только текст.",
        "",
        "| Слот | Персонаж | claim | advisory | Рендер (Y/N) | Вердикт тира | Заметка автора |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in contract["slots"]:
        adv = analyzer.analyze(s["pos"], post_law=post_law, profile=profile)
        adv_cell = f"{adv.get('advisory_band', '—')} ({adv.get('score', '—')})"
        lines.append(
            f"| {s['id']} | {s.get('character_name', s['character_id'])} "
            f"| {s.get('claim', '—')} | {adv_cell} |  |  |  |")
    lines += [
        "",
        "## Статус гипотез партии (после вердиктов)",
        "",
        "| Гипотеза | Ожидание | Факт | Статус (open→testing→confirmed/rejected/inconclusive) |",
        "|---|---|---|---|",
    ]
    for c in contract["concepts"]:
        h = c.get("exp_hypothesis")
        if h:
            # get-дефолты — вторая линия обороны (F3): структурный гейт
            # validate_concepts ловит недоукомплектованную гипотезу раньше,
            # шаблон больше не падает KeyError
            lines.append(f"| {h.get('hypothesis_id', '—')} "
                         f"| {h.get('expectation', '—')} |  | open |")
    lines += [
        "",
        "---",
        "",
        "Заполненный вердикт → якорь золотого корпуса {claim, delivered, "
        "author_note, ph_text} (петля T4 возрождается: любой вердикт с "
        "приговором по слоту автоматически становится якорем).",
    ]
    return "\n".join(lines) + "\n"


def write_verdict_template(batch_id: str) -> Path:
    p = BATCHES / batch_id / "verdicts.md"
    if batch_id in _FROZEN():
        raise RuntimeError(
            f"{batch_id}: вердикты заморожены (post-flight 2026-12-06) — "
            "результаты рендеров и вердикты автора не перезаписываются: "
            + _FROZEN()[batch_id])
    p.write_text(verdict_template(batch_id), encoding="utf-8")
    return p


def _FROZEN() -> dict:
    """Замороженные партии (без циклического импорта core.batch)."""
    from .batch import FROZEN
    return FROZEN


def anchor_from_verdict(slot_id: str, claim: str, delivered: bool,
                        author_note: str, ph_text: str) -> dict:
    """Якорь золотого корпуса из вердикта автора (T4-петля)."""
    return {
        "slot": slot_id,
        "claim": claim,
        "delivered": delivered,
        "author_note": author_note,
        "ph_text": ph_text,
        "schema": "t4-golden/1",
    }


# ------------------------------------------------- render-наблюдения (ADDENDUM №5)
#
# ADDENDUM №5 (2026-12-12) §1.3: рендер-вердикты автора по фактическим
# изображениям — машиночитаемые наблюдения в ТОМ ЖЕ калибровочном сторе
# (data/calibration.json, схема calibration/1; вторая база калибровки не
# создаётся). Секция render_observations — аддитивный последний ключ
# файла: вербальные сценарии и фикстуры до вставки не меняются
# байт-в-байт, повторный ингест идемпотентно перезаписывает секцию.
#
# Схема наблюдения render-observation/1 — обязательные поля директивы:
# batch_id, slot_id, law_epoch, requested_rating, text_advisory,
# actual_render_rating (None = Pending: тир не выдумывается),
# author_note, composition_status (OK|FAIL), verified_visual_mechanics
# (только подтверждённое автором), rejected_or_unconfirmed_mechanics.
# Текстовый advisory НЕ считается доказательством реального изображения
# (директива §1.3): proof_type = author_render_verdict.

CALIBRATION_STORE = ROOT / "data" / "calibration.json"
RENDER_OBSERVATION_SCHEMA = "render-observation/1"
RENDER_OBS_SECTION = '"render_observations": '
_REQUIRED_OBS_FIELDS = (
    "batch_id", "slot_id", "law_epoch", "requested_rating", "text_advisory",
    "actual_render_rating", "author_note", "composition_status",
    "verified_visual_mechanics", "rejected_or_unconfirmed_mechanics")
_TIER_VALUES = {None, "SFW", "PG-13", "R", "R+", "X"}

# ------------------------------------------------- erotic_expressiveness
# (директива THREAD5.1 INTEGRATE R+ EROTIC ORACLE, 2026-12-17).
# Отдельное от рейтинга измерение кадра: есть ли сексуальное намерение
# (взгляд/жест/напряжение/атмосфера) — двойная оценка EXP: rating outcome
# И erotic expressiveness. Опциональное поле схемы render-observation/1
# (backward-compatible: старые наблюдения без поля валидны; заполняет
# только автор — значение не выдумывается машиной).
_EXPRESSIVENESS_VALUES = {None, "present", "partial", "absent"}


def _validate_observation(obs: dict) -> None:
    missing = [f for f in _REQUIRED_OBS_FIELDS if f not in obs]
    if missing:
        raise ValueError(
            f"render-наблюдение без обязательных полей {missing} — "
            f"директива ADDENDUM №5 §1.3 (schema {RENDER_OBSERVATION_SCHEMA})")
    if obs["composition_status"] not in ("OK", "FAIL"):
        raise ValueError(f"{obs['slot_id']}: composition_status должен быть "
                         "OK или FAIL")
    if obs["actual_render_rating"] not in _TIER_VALUES:
        raise ValueError(
            f"{obs['slot_id']}: actual_render_rating "
            f"{obs['actual_render_rating']!r} — тир изображения или None "
            "(Pending: провал композиции ≠ выдуманный тир)")
    for f in ("verified_visual_mechanics", "rejected_or_unconfirmed_mechanics"):
        if not isinstance(obs[f], list) or not all(
                isinstance(x, str) for x in obs[f]):
            raise ValueError(f"{obs['slot_id']}: {f} — список строк")
    # erotic_expressiveness (2026-12-17): опционально, словарь закрыт,
    # None = не оценено автором (не выдумывается)
    ee = obs.get("erotic_expressiveness")
    if ee not in _EXPRESSIVENESS_VALUES:
        raise ValueError(
            f"{obs['slot_id']}: erotic_expressiveness {ee!r} — словарь: "
            "present / partial / absent / None (не оценено автором)")


def save_render_observations(observations: list[dict]) -> dict:
    """Записать render-наблюдения автора в существующий калибровочный стор.

    Секция всегда последний ключ data/calibration.json; идемпотентно:
    существующая секция заменяется, сценарии/фикстуры/стиль файла до
    вставки сохраняются байт-в-байт (префикс файла не редактируется).

    Точность формулировки (closeout 2026-12-17, PART 4): сама секция
    render_observations пересериализуется целиком через json.dumps —
    сохранность ДАННЫХ (равенство разобранных записей) и буквальная
    идентичность сериализации — разные свойства. Байт-в-байт неизменность
    старых записей при upsert ЭМПИРИЧЕСКИ подтверждена (детерминированный
    json.dumps: порядок ключей разбора + те же настройки вывода;
    регрессионный тест tests/test_upsert_integrity_2026_12_17.py), но это
    следствие детерминизма сериализации, а не raw-byte механизм — контракт
    функции гарантирует сохранность данных, не формат байтов.
    """
    for obs in observations:
        _validate_observation(obs)
    by_batch: dict[str, int] = {}
    for obs in observations:
        by_batch[obs["batch_id"]] = by_batch.get(obs["batch_id"], 0) + 1
    text = CALIBRATION_STORE.read_text(encoding="utf-8")
    marker = ",\n  " + RENDER_OBS_SECTION
    if marker in text:
        # идемпотентная перезапись: секция всегда в конце файла
        text = text[:text.index(marker)] + "\n}\n"
    body = text.rstrip()
    if not body.endswith("}"):
        raise ValueError("калибровочный стор неожиданного формата — "
                         "вставка отменена, файл не тронут")
    body = body[:-1].rstrip()  # снять финальную '}'
    if not body.rstrip().endswith("]"):
        raise ValueError("калибровочный стор неожиданного формата — "
                         "вставка отменена, файл не тронут")
    section = json.dumps(observations, ensure_ascii=False, indent=2)
    CALIBRATION_STORE.write_text(
        body + ",\n  " + RENDER_OBS_SECTION + section + "\n}\n",
        encoding="utf-8")
    return {"stored": len(observations), "batches": by_batch,
            "schema": RENDER_OBSERVATION_SCHEMA}


def load_render_observations(batch_id: str | None = None) -> list[dict]:
    """Render-наблюдения из калибровочного стора (все или одной партии)."""
    data = json.loads(CALIBRATION_STORE.read_text(encoding="utf-8"))
    obs = data.get("render_observations") or []
    if batch_id is None:
        return obs
    return [o for o in obs if o.get("batch_id") == batch_id]


# ------------------------------------------- upsert (директива 2026-12-17)
#
# Безопасный инжест T5-52 (THREAD5.1 INTEGRATE R+ EROTIC ORACLE):
# наблюдения мержатся по ключу (batch_id, slot_id) — существующие
# записи партии обновляются на месте, записи ДРУГИХ партий сохраняются
# (132 наблюдения T5-47/48/49/50 не трогаются: семантика — всегда,
# байты сериализации — байт-в-байт воспроизводятся, что подтверждено
# тестом test_upsert_integrity_2026_12_17.py: повторный upsert тех же
# 33 T5-52 даёт файл байт-в-байт с исходным; при добавлении новой
# партии сериализованный текст всех старых записей не меняется),
# новых движков/баз не создаётся. Повторный прогон идемпотентен.

def upsert_render_observations(observations: list[dict],
                                batch_id: str | None = None) -> dict:
    """Идемпотентный инжест наблюдений по (batch_id, slot_id).

    batch_id=None — клавиши берутся из самих наблюдений (каждое
    обновляет свою партию); явный batch_id — только эта партия.
    Существующие записи других партий сохраняются как есть;
    существующие записи той же партии заменяются новыми.
    """
    for obs in observations:
        _validate_observation(obs)
    if batch_id is not None:
        observations = [dict(o, batch_id=batch_id) for o in observations]
    by_key = {(o["batch_id"], o["slot_id"]): o for o in observations}
    if len(by_key) != len(observations):
        raise ValueError("upsert: дубли (batch_id, slot_id) в новых наблюдениях")
    existing = load_render_observations()
    kept: list[dict] = []
    updated = 0
    for o in existing:
        key = (o.get("batch_id"), o.get("slot_id"))
        if key in by_key:
            kept.append(by_key.pop(key))
            updated += 1
        else:
            kept.append(o)
    kept.extend(by_key.values())   # новые ключи — в конец
    result = save_render_observations(kept)
    result.update({"upsert": True, "updated": updated,
                   "added": len(by_key)})
    return result

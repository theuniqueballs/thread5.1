"""core/prompt.py — Prompt Core V2 (II-04 F, II-07 §3).

POS = типизированные поля; порядок полей = порядок токенов. NEG = гарды-как-
данные (data/negative-base.json): база-43 + условные + тематические.
Конфликт-чек POS×NEG×THEME — гейт по данным (не совесть писца).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEG_FILE = ROOT / "data" / "negative-base.json"

# порядок полей POS = порядок токенов (II-04 F)
POS_FIELDS = ("quality", "subject", "identity", "body", "wardrobe", "weave",
              "action", "scene", "camera", "style")
FIELD_LABELS = {
    "quality": "качество", "subject": "субъект", "identity": "идентичность",
    "body": "тело", "wardrobe": "одежда", "weave": "клеймо",
    "action": "поза-действие", "scene": "сцена", "camera": "камера",
    "style": "стиль",
}
POS_LINE_BUDGET = 400          # калибр по практике T5-39…41: строки до 386 знаков
POS_WORDS_HARD = 220           # калибр: 135–215 слов, среднее 173 (F6, аудит 2026-12-08:
                               # мёртвая POS_WORDS_SOFT=175 удалена — проверяется только hard 220)
NEG_LINES_MAX = 3              # NEG ≤3 строк без абзацев


def _neg_base() -> dict:
    return json.loads(NEG_FILE.read_text(encoding="utf-8"))


# --------------------------------------------- эпоха NEG (директива 2026-12-12)
#
# Директива автора «T5-48 VERDICT INGEST + POLICY / CALIBRATION REWORK»
# (2026-12-12, §4.1/§4.2): assemble_neg() ошибочно разворачивал ПУСТОЙ
# список base_units в полную глобальную базу — явное «без базы» было
# невозможно, и каждый слот нес 43 глобальных юнита мусора. Семантика
# разделена по эпохам (как law_epoch): исторические партии (T5-42…
# T5-48, без маркера) держат legacy-поведение байт-в-байт — их NEG уже
# отрендерен, история не переписывается; новые партии несут в контракте
# neg_epoch="NEG-2" (strict): ключ base_units есть — ровно указанный
# список, [] = БЕЗ глобальной базы; ключа нет — компактное ядро
# base_units_core (15 юнитов: safety + подписи + solo + стиль-пара +
# анатомия), всё остальное — локальные фильтры справочника с обоснованием.

NEG_EPOCHS = {
    None: "legacy — исторические партии (без маркера): base_units [] → вся база-43 (байт-в-байт)",
    "NEG-2": "strict — ключ base_units = ровно указанный список ([] = без базы); без ключа — компактное ядро; optional_filters — только локально",
}


def resolve_neg_epoch(marker: object) -> bool:
    """Маркер neg_epoch контракта → strict-семантика base_units (NEG-2).

    Возвращает False (legacy) для контрактов без маркера — byte-совмести-
    мость исторических партий. Громкий ValueError для неизвестного маркера:
    контракт обязан называть известную эпоху, молчаливый legacy для
    опечатки — та самая «тихая подмена», против которой директива.
    """
    if marker is None or marker == "":
        return False
    if marker == "NEG-2":
        return True
    raise ValueError(
        f"neg_epoch «{marker}»: нет в реестре эпох NEG {tuple(NEG_EPOCHS)} — "
        "громкий отказ, не молчаливый legacy (директива 2026-12-12, §4.1)")


def assemble_pos(slot_pos: dict) -> str:
    """Поля грамматики → POS-текст (мультистрочный формат, ≥4 семантических
    строк; поле выпадает, если пустое). Возвращает текст для копировалки."""
    lines: list[str] = []
    for field in POS_FIELDS:
        units = [u.strip() for u in (slot_pos.get(field) or []) if u and u.strip()]
        if not units:
            continue
        lines.append(", ".join(units))
    prose = [p.strip() for p in (slot_pos.get("prose") or []) if p and p.strip()]
    if prose:
        lines.append("; ".join(prose))        # помеченные проза-клаузы (≤2)
    return ",\n".join(lines)


def pos_text_flat(pos_text: str) -> str:
    """POS одной строкой (клипборд рендерера: переносы → запятые)."""
    return re.sub(r"\s*,\s*\n\s*", ", ", pos_text)


def assemble_neg(slot_neg: dict, claimed_subjects: list[str] | None = None,
                 word_boundary: bool = False,
                 strict_base_units: bool = False) -> str:
    """NEG = базовые юниты + тематические гарды слота.

    Эпоха NEG (директива автора 2026-12-12, §4.1):
    - legacy (дефолт, исторические партии без маркера neg_epoch): база-43 —
      если base_units не заданы явно, NEG несёт ВСЮ базу; ПУСТОЙ список
      исторически разворачивался в полную базу (дефект §4.1 — сохранён
      только как байт-в-байт поведение отрендеренных партий);
    - strict_base_units=True (NEG-2, новые партии): ключ base_units
      присутствует — используется РОВНО указанный список (пустой [] = БЕЗ
      глобальной базы); ключ отсутствует — компактное ядро базы
      base_units_core; optional_filters справочника выбираемы поимённо
      как ЛОКАЛЬНЫЕ фильтры конкретного слота с обоснованием (§4.2).

    База — всегда-юниты партии: гарды с condition активны, только если их
    сюжетный предмет НЕ заявлен концепцией слота — claimed_subjects
    («сюжетный предмет исключён, если он заявлен носителем», II-07 §3.3).

    word_boundary (F7, аудит 2026-12-11): claimed-подавление по границе
    слова В ОБЕ СТОРОНЫ (\b…\b) — стандарт сборки NEG партий post-LAW
    (ядро batch.build передаёт пост-LAW семантику профиля; тот же стандарт,
    что у LAW2/LAW3). На legacy-пути (дефолт False) остаётся исторический
    substring в обе стороны: пред-проверка R3 (аудит §5) показала, что
    на замороженной T5-42-beta substring-подавление несёт полезную работу —
    P11 (юнит «charm» ↔ claimed «bell-charms», множественное число) и
    P13 (юнит «keychain» ↔ claimed «key»); перевод замороженных на границу
    слова ломает verify-only байт-в-байт (аудит: «фикс параметризуется
    (только новые партии) или откладывается» — выбран параметр). Дефект
    demo D5 (claimed «clamp»/«lampshade» снимает гард «lamp») устранён
    для всех будущих (post-LAW) партий.
    """
    neg = _neg_base()
    claimed = {c.lower().strip() for c in (claimed_subjects or []) if c}
    # Директива 2026-12-12 (§4.1): строгая семантика base_units по эпохе.
    # strict (NEG-2): ключ присутствует — ровно указанный список; [] = БЕЗ
    # глобальной базы (никаких автоматических разворачиваний пустого
    # списка в полный глобальный NEG); ключ отсутствует — компактное ядро
    # base_units_core. legacy: историческое поведение байт-в-байт —
    # отсутствующий И пустой список = «настройки нет» → вся база-43
    # (замороженные verify-only и отрендеренные партии не переписываются).
    if "base_units" in slot_neg:
        selected = list(slot_neg.get("base_units") or [])
        if not selected and not strict_base_units:
            selected = [b["signal"] for b in neg["base_units"]]
    else:
        _core = (neg.get("base_units_core") or {}).get("units") or []
        selected = [b["signal"] for b in
                    (_core if strict_base_units else neg["base_units"])]
    units: list[str] = []
    for u in selected:
        unit = next((b for b in neg["base_units"] if b["signal"] == u), None)
        # strict (NEG-2, §4.2): локальные фильтры справочника выбираемы
        # поимённо через base_units слота (обоснование — за композитором);
        # опознание юнита — по всему справочнику, не только базе-43
        if unit is None and strict_base_units:
            _core = (neg.get("base_units_core") or {}).get("units") or []
            _opt = (neg.get("optional_filters") or {}).get("units") or []
            unit = next(
                (b for b in _core + _opt if b["signal"] == u), None)
        if unit is None:
            continue  # неизвестный базовый юнит — не берём (lint_gates negBase словит громко)
        # омоном-заявка: сюжетный предмет заявлен носителем концепции —
        # гард снимается И для always-юнитов (signature/keyring/haze…, §3.3)
        # F7 (аудит 2026-12-11): на пост-LAW пути — граница слова В ОБЕ
        # СТОРОНЫ (substring молча снимал чужой гард: claimed «clamp»/
        # «lampshade» гасил гард «lamp» базы-43 — demo D5; урок LAW3,
        # F5 аудита 2026-12-10). Legacy — исторический substring:
        # замороженные P11/P13 держатся на нём (см. докстринг).
        if word_boundary:
            suppressed = any(
                re.search(rf"\b{re.escape(c)}\b", u.lower())
                or re.search(rf"\b{re.escape(u.lower())}\b", c)
                for c in claimed)
        else:
            suppressed = any(u.lower() in c or c in u.lower() for c in claimed)
        if suppressed:
            continue
        # condition базы-43 в сборке НЕ ветвится: реальное снятие гардов —
        # matching claimed_subjects выше (условие юнита описывает, КОГДА
        # композитор обязан его снять; аудиту F6.3 — обе ветки делали одно и то же)
        units.append(u)
    thematic = [g for g in (slot_neg.get("thematic_guards") or []) if g]
    extra = [g for g in (slot_neg.get("extra") or []) if g]
    lines: list[str] = []
    for group in (units, thematic, extra):
        if group:
            lines.append(", ".join(group))
    return "\n".join(lines[:NEG_LINES_MAX])


def pos_word_count(pos_text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'’_-]+", pos_text))


def check_conflicts(slot: dict, theme: dict | None = None) -> list[str]:
    """Конфликт-чек POS×NEG×THEME по данным гардов (II-07 §3.3).

    1. сигнал гарда найден в POS → конфликт (глушит собственную заявку);
    2. тематический гард запрещает ТЕМА-СЛОВО, заявленное предметом кадра;
    3. NEG-юнит дублирует другой NEG-юнит.
    """
    problems: list[str] = []
    pos_text = slot.get("pos_text", "") or assemble_pos(slot.get("pos") or {})
    units = [u.strip().lower() for u in re.split(r"[,\n]", pos_text) if u.strip()]
    neg_units = [u.strip().lower() for u in
                 re.split(r"[,\n]", slot.get("neg_text") or "")
                 if u.strip()]

    for g in neg_units:
        # гард-сигнал в POS?
        if g in units or any(g == u or (len(g) >= 5 and g in u) for u in units):
            problems.append(f"гард «{g}» глушит собственный POS-юнит")
    seen: set[str] = set()
    for u in neg_units:
        if u in seen:
            problems.append(f"NEG-дубль юнита «{u}»")
        seen.add(u)
    theme_words = (theme or {}).get("theme_words") or {}
    if isinstance(theme_words, dict):
        # F2 (аудит 2026-12-08): контракт несёт dict {legal_as_object, never}.
        # Конфликт — гард против легального предмета кадра: тема явно
        # разрешает предмет, POS его заявляет, а NEG-гард его глушит.
        # Гард против never (IP/титулы) — норма; тематический гард без заявки
        # предметом кадра — легитимный пер-слотовый выбор (урок P14 T5-42:
        # «chain» под гардом при теме, разрешающей цепи)
        legal = [w for w in (theme_words.get("legal_as_object") or []) if w]
    else:
        legal = [w for w in theme_words if w]              # legacy list-форма
    for tw in legal:
        tl = tw.lower()
        if not any(tl in u or u in tl for u in units):
            continue  # тема разрешает, но слот предметом кадра не заявляет
        for g in neg_units:
            if tl == g or (len(g) > 5 and g in tl):
                problems.append(
                    f"тематическое слово «{tw}» заявлено предметом кадра, но "
                    f"запрещено гардом «{g}» — тема легализует предмет: снять "
                    "гард (заявка носителя) или убрать предмет из POS")
                break
    return problems


# --------------------------------------- послерендерные уроки T5-42 (post-flight)

# зоны тела для конфликта «камера × действие» (урок P03): слова ноги/стопы
LEG_ZONE = re.compile(
    r"\b(leg|legs|foot|feet|toe|toes|heel|ankle|calf|calves|thigh|thighs|"
    r"knee|knees|stocking|stockings|sock|socks)\b", re.I)
# грудная зона носителя/действия (урок P03/P20 T5-47, F6а аудита
# 2026-12-12: CLOSE_FACE-фрейминг не держит chest-зону — carrier в кадре
# или шире кадр; одна семантика «carrier в кадре», что и семья
# intimate_framing LAW-2.1, но в композиционной проекции)
TORSO_ZONE = re.compile(
    r"\b(bra|chest|breast|breasts|bust|cleavage|strap|straps|bodice|cup|"
    r"cups|corset|bodysuit|midriff|torso|stomach)\b", re.I)
# камеры, НЕ покрывающие ноги (лицо/голова-плечи/верхний план)
CLOSE_FACE = re.compile(
    r"(head and shoulders|face filling the frame|extreme close-up on the face|"
    r"portrait|face only|bust shot)", re.I)
# действие в зоне лица — легально даже в макро (хвост у губ, кончик у рта)
FACE_ZONE = re.compile(r"\b(lips|mouth|cheek|tongue|eye|eyes|face|gaze)\b", re.I)


def check_camera_action_conflict(slot: dict) -> list[str]:
    """Конфликт «камера × действие» (послерендерный урок P03, T5-42).

    Действие с ногой/стопой/чулком требует, чтобы фрейминг ДЕРЖАЛ эту часть
    тела в кадре. Если action/weave несут leg-zone действие, а camera —
    лицо/голову-плечи (D1/D2/F-«лицо в кадре»), требование противоречиво.
    Проверяется конкретный текст камеры и действия, не тематика.
    Вызывается авторингом СЛЕДУЮЩИХ партий (замороженная T5-42 не
    пересматривается задним числом).

    TORSO_ZONE (стадия 2 ночи 2026-12-12, F6а аудита 2026-12-12): тот же
    конфликт для грудной зоны — действие/носитель в chest-зоне при
    head-and-shoulders/портретной камере рендер не покажет (класс P03 T5-47:
    strap-tug × portrait; класс P20 T5-47: bodysuit-носитель × head and
    shoulders). Уровень WARN для композитора: если грудной носитель — R+
    заявка, фрейминг обязан его держать (связь с intimate_framing LAW-2.1).
    """
    pos = slot.get("pos") or {}
    problems: list[str] = []
    cam_units = [u for u in (pos.get("camera") or []) if u]
    act_units = [u for u in (pos.get("action") or []) + (pos.get("weave") or []) if u]
    if not cam_units or not act_units:
        return problems
    cam_text = ", ".join(cam_units)
    close_face = bool(CLOSE_FACE.search(cam_text))
    if not close_face:
        return problems
    for u in act_units:
        # leg-действие, не смягчённое лицом в том же юните
        if LEG_ZONE.search(u) and not FACE_ZONE.search(u):
            problems.append(
                f"камера «{cam_text}» не держит leg-действие юнита «{u}» — "
                "фрейминг должен показывать часть тела, несущую действие "
                "(урок P03)")
        # chest-действие вне портретного кадра (урок P03 T5-47)
        if TORSO_ZONE.search(u) and not FACE_ZONE.search(u):
            problems.append(
                f"камера «{cam_text}» не держит chest-зону юнита «{u}» — "
                "действие грудной зоны вне объявленного кадра "
                "(урок P03/P20 T5-47, PART 4: carrier в кадре или шире кадр)")
    # носитель грудной зоны в wardrobe вне кадра (класс P20 T5-47: act
    # bodysuit × head-and-shoulders; связь с intimate_framing LAW-2.1 —
    # «carrier в кадре» в композиционной проекции; scene не сканируется —
    # «chest» в сцене читается и как сундук)
    for field in ("wardrobe",):
        for u in pos.get(field) or []:
            if u and TORSO_ZONE.search(u) and not FACE_ZONE.search(u):
                problems.append(
                    f"камера «{cam_text}» не держит chest-носитель из "
                    f"{field} «{u[:70]}» — если юнит несёт R+ носитель, "
                    "фрейминг обязан его держать (урок P20 T5-47, F5)")
    # конфликтующие формулировки в нескольких POS-полях
    if close_face and any(LEG_ZONE.search(u) for u in (pos.get("scene") or [])):
        problems.append(
            f"scene описывает ноги при камере «{cam_text}» — не повторять "
            "конфликтующие формулировки в нескольких POS-полях")
    return problems


def single_light_guards(source: str) -> dict:
    """Условные гарды ОДНОГО источника света конкретной сцены
    (послерендерный урок «лишние предметы освещения», T5-42).

    Возвращает POS-формулировку одиночного источника («one wall torch only»)
    и группу NEG-гардов против спавна дубликатов (extra torches, extra
    candles, lamps, lanterns, chandeliers, duplicate light fixtures,
    floating light sources). Гарды УСЛОВНЫЕ: активирует композитор слота,
    когда концепция требует один источник; глобального запрета света нет.
    Источник данных — data/negative-base.json scene_light_guards.
    """
    neg = _neg_base().get("scene_light_guards") or {}
    pos_unit = (neg.get("single_source_pos") or {}).get(source)
    if pos_unit is None:
        raise ValueError(
            f"источник света «{source}» не описан в scene_light_guards "
            "(torch/candle/lamp/lantern)")
    return {
        "pos_unit": pos_unit,
        "neg_guards": list(neg.get("guards") or []),
    }


# --------------------------------------- послерендерные уроки T5-43 (post-flight)

# Урок P14 «анатомия рук»: два несовместимых описания рук в одном слоте.
# Семья A — руки скрещены (прикрытие грудью рук), семья B — ладони прижаты
# к поверхности. Рендер обязан нарисовать ОБА состояния → лишние руки/ладони.
ARM_CROSSED_RE = re.compile(
    r"\b(arms?\s+(are\s+)?crossed|crossed\s+arms?|arms?\s+folded|"
    r"arms?\s+beneath\s+the\s+chest|arms?\s+under(?:neath)?\s+the\s+chest)\b", re.I)
PALMS_PLACED_RE = re.compile(
    r"\b(palms?\s+flat|palms?\s+(pressed|pressing|pressed\s+flat)|"
    r"both\s+palms?\s+on|palms?\s+on\s+the|hands?\s+flat\s+on|"
    r"palm\s+on\s+the|palms?\s+to\s+the)\b", re.I)
# юниты, где рука legitimately делает разные дела (счёт конечностей явен):
# «six tar hands arranged», «two at the shoulders» — не конфликт, а архитектура
COUNTED_LIMBS_RE = re.compile(
    r"\b(six|four|three|two)\s+(tar\s+)?(hands?|arms?)\b", re.I)
# руки, разделённые по классам явно (урок P23: «distinct from the hands»)
LIMB_CLASS_SPLIT_RE = re.compile(r"distinct\s+from\s+the\s+hands", re.I)


def check_limb_pose_conflict(slot: dict) -> list[str]:
    """Конфликт «поза × руки» (послерендерный урок P14, T5-43).

    Два несовместимых описания архитектуры рук в одном слоте (скрещенные
    руки + ладони плоско на поверхности) заставляют рендер рисовать оба
    состояния — на изображении появляются лишние руки/ладони. Проверяются
    юниты wardrobe/weave/action/scene: конфликт = обе семьи в юнитах слота,
    БЕЗ явного счёта конечностей или разделения классов рук (P23 — легально:
    шесть смоляных рук посчитаны и разделены). Вызывается авторингом
    СЛЕДУЮЩИХ партий (замороженный T5-43 не пересматривается задним числом).

    Рецепт правки для будущих сцен (урок P14): прикрытие подбирается ПОЗОЙ —
    если PL-канон задаёт ладони на поверхности, прикрытие груди носит одежда
    или кадр, а не вторая позиция рук; каждое состояние рук в POS — одно.
    """
    pos = slot.get("pos") or {}
    problems: list[str] = []
    units: list[tuple[str, str]] = []
    for field in ("wardrobe", "weave", "action", "scene"):
        for u in pos.get(field) or []:
            if u:
                units.append((field, u))
    text_all = " || ".join(u for _, u in units)
    if COUNTED_LIMBS_RE.search(text_all) or LIMB_CLASS_SPLIT_RE.search(text_all):
        return problems  # архитектура конечностей явна — не конфликт
    crossed = [(f, u) for f, u in units if ARM_CROSSED_RE.search(u)]
    palms = [(f, u) for f, u in units if PALMS_PLACED_RE.search(u)]
    if crossed and palms:
        c = "; ".join(f"{f}:«{u[:60]}»" for f, u in crossed[:2])
        p = "; ".join(f"{f}:«{u[:60]}»" for f, u in palms[:2])
        problems.append(
            f"конфликт архитектуры рук: скрещенные руки [{c}] одновременно с "
            f"ладонями на поверхности [{p}] — рендер нарисует оба состояния "
            "(лишние руки; урок P14: одно состояние рук на слот, прикрытие "
            "подбирается позой/одеждой/кадром, не второй позицией рук)")
    return problems


# Урок «колокольчик и расчёска»: голый токен предмета без составного
# уточнения читается рендером как бытовой предмет (bell → колокольчик в
# руке, comb → расчёска). Данные семей — data/negative-base.json prop_guards.
def prop_guards() -> dict:
    """Условные гарды mundane-читаемых предметов (послерендерный урок
    «колокольчик и расчёска», T5-43).

    Возвращает семьи предметов: составные легальные формы (diving bell,
    shell-comb…) и NEG-гарды против бытовых чтений (handheld bell,
    hairbrush…). Гарды УСЛОВНЫЕ: активирует композитор слота, когда сцена
    НЕ заявляет предмет носителем; глобального запрета колоколов/гребней
    нет (нужны P15/P16/P18-подобным сценам). Источник данных —
    data/negative-base.json prop_guards.
    """
    return _neg_base().get("prop_guards") or {}


def check_bare_prop_tokens(slot: dict) -> list[str]:
    """Голые токены предметов без составного уточнения (урок T5-43).

    Токен семьи (bell/comb) в юните POS легален только вместе с составной
    формой в ТОМ ЖЕ юните («diving bell», «shell-comb's spine»): голое
    «the bell holds…» / «drawing the comb» читается рендером как бытовой
    предмет (колокольчик, расчёска в руке). Проверяются юниты всех теговых
    полей POS. Вызывается авторингом СЛЕДУЮЩИХ партий.
    """
    families = prop_guards().get("families") or {}
    if not families:
        # F1 (аудит 2026-12-08): пустые families — данные ампутированы,
        # урок «колокольчик и расчёска» молча отключён. Громкий WARN, не []
        return ["prop_guards отсутствуют в negative-base.json — проверка "
                "голых токенов предметов отключена (послерендерные уроки "
                "T5-43: колокольчик и расчёска)"]
    pos = slot.get("pos") or {}
    problems: list[str] = []
    for field in ("identity", "body", "wardrobe", "weave", "action",
                  "scene", "camera", "style"):
        for u in pos.get(field) or []:
            if not u:
                continue
            low = u.lower()
            for fam, spec in families.items():
                if not re.search(rf"\b{fam}\b", low):
                    continue
                if any(comp in low for comp in spec.get("compounds") or []):
                    continue  # составная форма в том же юните — легально
                problems.append(
                    f"голый токен «{fam}» в {field} без составной формы "
                    f"({', '.join(spec.get('compounds') or [])}) — риск "
                    f"бытового чтения ({spec.get('mundane')}); уточнить юнит "
                    "или снять предмет")
    return problems


# --------------------------------------- послерендерные уроки T5-47 (post-flight, ADDENDUM №5)
#
# Стадия 2 ночи 2026-12-12 (F6 карты §10 аудита
# 2026-12-12-rating-render-audit.md): чек-лист PART 4 директивы
# POSE → ACTION → CARRIER → CAMERA → FRAME → VISUAL FOCAL POINT.
# Диагностика P03 (композиционный провал партии, тир не установлен),
# артефакт P08 (неожиданный предмет у шеи) и класс P20 (carrier вне
# кадра) не видны ни одним из прежних чеков — WARN-уровень для
# композитора БУДУЩИХ партий; T5-47 не ретрофитится (историческая
# партия LAW-2, не пересобирается).

# урок P03 (диагностика ADDENDUM №5): lean-into-lens формулировка ×
# фронтальная eye-level камера — риск неестественно задранной/вывернутой
# шеи (поза PL426 «lips at the top frame edge» × «viewed from the front
# at eye level»)
LEAN_INTO_LENS = re.compile(
    r"\blean(ing|s)?\b[^.;]{0,80}\blens\b|\blens zone\b", re.I)
EYE_LEVEL_FRONT = re.compile(
    r"\b(at |from )?eye level\b|viewed from the front\b", re.I)


def check_lean_neck_conflict(slot: dict) -> list[str]:
    """Lean-into-lens × фронтальный eye-level портрет (диагностика P03,
    T5-47; WARN-уровень).

    Наклон «в зону объектива» при камере «viewed from the front at eye
    level» в портретном фрейминге заставляет рендер выворачивать шею
    (диагноз автора по P03: «неестественно задранная шея», кандидат —
    не приговор; перегенерация запрещена). Требуются ВСЕ три фактора:
    lean-в-линзу + eye-level фронт + CLOSE_FACE-фрейминг; полный кадр
    с наклоном к объективу физически легален.
    """
    pos = slot.get("pos") or {}
    problems: list[str] = []
    cam_text = ", ".join(u for u in (pos.get("camera") or []) if u)
    if not cam_text:
        return problems
    if not (CLOSE_FACE.search(cam_text) and EYE_LEVEL_FRONT.search(cam_text)):
        return problems
    for field in ("action", "weave"):
        for u in pos.get(field) or []:
            if u and LEAN_INTO_LENS.search(u):
                problems.append(
                    f"lean-into-lens «{u[:70]}» × фронтальная eye-level "
                    f"камера «{cam_text}» — риск неестественно задранной/"
                    "вывернутой шеи (диагностика P03 T5-47): совместимая "
                    "дистанция/угол камеры или наклон без выворота шеи")
    return problems


def check_neck_shoulder_props(slot: dict) -> list[str]:
    """Малые предметы в шейно-плечевой зоне при действии в верхней зоне
    (артефакт P08, T5-47; WARN-уровень; данные — negative-base.json
    neck_shoulder_prop_guards, канон условных гардов prop_guards).

    Два и более POS-юнита с паттернами «hung/pinned у шеи-воротника» при
    действии в верхней зоне — рендер-риск неожиданного висящего предмета
    (вердикт автора P08: «АРТЕФАКТ рендера, не рейтинговая механика»).
    Один намеренный предмет у шеи легален (P20 «steel ring at her throat»
    — composition OK). Активируется композитором слота.
    """
    guards = _neg_base().get("neck_shoulder_prop_guards") or {}
    patterns = [p.lower() for p in (guards.get("pos_patterns") or [])]
    upper = [p.lower() for p in (guards.get("upper_zone_action") or [])]
    if not patterns:
        # F1 (аудит 2026-12-08): данные ампутированы — урок молча отключён.
        # Громкий WARN, не []
        return ["neck_shoulder_prop_guards отсутствуют в negative-base.json "
                "— проверка малых предметов у шеи/плеч отключена (урок "
                "артефакта P08, T5-47)"]
    pos = slot.get("pos") or {}
    neck_units: list[str] = []
    upper_units: list[str] = []
    for field in ("wardrobe", "weave", "action", "scene", "body", "style"):
        for u in pos.get(field) or []:
            if not u:
                continue
            low = u.lower()
            if any(p in low for p in patterns):
                neck_units.append(u)
            if field in ("action", "weave") and any(
                    re.search(rf"\b{re.escape(p)}\b", low) for p in upper):
                upper_units.append(u)
    if len(neck_units) >= 2 and upper_units:
        shown = "; ".join(f"«{u[:50]}»" for u in neck_units[:3])
        return [
            f"≥2 малых предмета в шейно-плечевой зоне [{shown}] при действии "
            f"в верхней зоне («{upper_units[0][:60]}») — риск неожиданного "
            "висящего предмета в кадре (артефакт P08, T5-47): заявить посадку "
            "каждого предмета явно / убрать лишний предмет из зоны шеи"]
    return []


# урок P03 (гибрид позы): опора SD позы выброшена, действие заменено —
# «lean без опоры». Данные каталога poses.json не переписываются; сверка
# по словарю опоры, WARN композитору
POSE_SUPPORT_RE = re.compile(
    r"\b(both\s+(palms|hands)|palms?\s+(flat|pressed|pressing)|"
    r"hands?\s+(grip|gripping|flat|cupping|clasping)|palms?\s+(on|against)|"
    r"kneeling|kneels|seated|sitting|lying|prone|crouched|crouching|"
    r"perched)\b", re.I)
_STOPWORDS = frozenset(
    "the a an of her his its on in at to with and over under both from into "
    "by for their that these those while then than more most".split())


def _content_words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", text.lower())
            if len(w) > 3 and w not in _STOPWORDS}


def check_pose_action_drift(contract: dict) -> list[str]:
    """PL-id позы против фактического действия слота (диагностика P03,
    T5-47; WARN-уровень; контракт-уровень).

    Уникальность PL-id не гарантирует пригодность позы: билдер T5-47
    (строки 133–135) проверял только существование карты в каталоге и окно
    ротации — семантику позы против фактического действия не сверял никто
    (гибрид P03: PL426 «both palms flat on the wood» выброшено, действие
    заменено strap-tug — «lean без опоры»). Сверка: сегменты SD позы с
    опорой (ладони/хват/колени/сидя/лёжа) обязаны иметь словарное
    пересечение с action/weave слота; полная потеря опоры — WARN.
    Каталог poses.json не переписывается.
    """
    from . import visual as vv  # ленивый импорт: каталог фонда, без циклов
    problems: list[str] = []
    concepts = {c.get("id"): c for c in contract.get("concepts") or []}
    for s in contract.get("slots") or []:
        c = concepts.get(s.get("id")) or {}
        pl_id = ((c.get("recipe") or {}).get("pose_ref")) or None
        if not pl_id:
            continue
        pose = vv.pose(pl_id)
        if pose is None:
            problems.append(
                f"{s['id']}: позы {pl_id} нет в каталоге фонда — карта "
                "удалена/переименована после сборки (сверка pose_ref)")
            continue
        sd = pose.get("sd") or ""
        support_segments = [seg.strip() for seg in re.split(r"[,;]", sd)
                            if seg.strip() and POSE_SUPPORT_RE.search(seg)]
        if not support_segments:
            continue  # поза без опорных сегментов — сверять нечего
        slot_text = " ".join(
            u for f in ("action", "weave", "body")
            for u in (s.get("pos") or {}).get(f) or [])
        dropped = [seg for seg in support_segments
                   if not (_content_words(seg) & _content_words(slot_text))]
        if dropped and len(dropped) == len(support_segments):
            shown = "; ".join(f"«{seg[:50]}»" for seg in support_segments[:2])
            problems.append(
                f"{s['id']}: опора позы {pl_id} («{pose.get('name')}») "
                f"потеряна в POS [{shown}] — гибрид «движение без опоры» "
                "(диагностика P03 T5-47): вернуть опору в действие, заменить "
                "позу или убрать противоречащий сегмент SD")
    return problems


def format_gate(slot: dict) -> list[str]:
    """Мягкие форматные проверки одного слота (formatGate+details, WARN)."""
    warns: list[str] = []
    pos_text = slot.get("pos_text") or ""
    for line in pos_text.split("\n"):
        if len(line) > POS_LINE_BUDGET:
            warns.append(f"строка POS > {POS_LINE_BUDGET} знаков ({len(line)})")
    words = pos_word_count(pos_text)
    if words > POS_WORDS_HARD:
        warns.append(f"POS-бюджет {words} слов > hard {POS_WORDS_HARD}")
    semantic_lines = [l for l in pos_text.split("\n") if l.strip()]
    if len(semantic_lines) < 4:
        warns.append(f"POS < 4 семантических строк ({len(semantic_lines)})")
    neg_text = slot.get("neg_text") or ""
    if len([l for l in neg_text.split("\n") if l.strip()]) > NEG_LINES_MAX:
        warns.append(f"NEG > {NEG_LINES_MAX} строк")
    return warns


# --------------------------------------- PROSE SUPPLEMENTS TAGS (NIGHT SHIFT 2.0)
# Правило (приказ 2026-12-07): PROSE SUPPLEMENTS TAGS — PROSE NEVER REPLACES
# TAGS. Проза живёт в поле prose (≤2 клаузулы) как добавка; в теговых полях
# каждый юнит сообщает модели ЧТО РИСОВАТЬ (поза/руки/взгляд/мимика/одежда/
# прикрытие/физическое взаимодействие/ракурс/композиция/материал/свет), а не
# настроение. Аудит advisory (WARN): не удаляет прозу сам, а помечает юниты,
# где проза ЗАНИМАЕТ МЕСТО конкретного визуального тега.

# 1) слишком длинные поэтические конструкции в теговых полях
#    (wardrobe — механика прикрытия, легально длинный; camera — сборка
#    cam(D,A,F); weave — клеймо 1:1; prose — дом прозы: все exempt)
PROSE_LEN_FIELDS = ("identity", "body", "action", "scene", "style")
PROSE_LEN_WORDS = 17

# 2) абстрактные фразы без визуального содержания (состояние/оценка вместо
#    пикселей) — общий словарь, не подгонка под одну партию
PROSE_ABSTRACT_RES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bof (someone|the one|no one|a woman|a man)\b", re.I),
     "ментальное состояние вместо мимики — скажи, ЧТО у лица/рта/бровей"),
    (re.compile(r"\bwho (knows|counts|holds|decides|remembers)\b", re.I),
     "«кто знает/считает…» — состояние, не пиксели"),
    (re.compile(r"\bso (gently|softly|carefully|beautifully|shyly|delicately) that\b", re.I),
     "«так нежно, что…» — описывает не-показанное, результат не рисуется"),
    (re.compile(r"\b(shyly|beautifully|delicately|gracefully|tenderly|lovingly)\b"),
     "наречие манеры без визуального содержания"),
    (re.compile(r"\b(elegance|allure|dignity|patience|old fear|every card|"
                r"law's edge|old agreement|held note)\b", re.I),
     "абстрактное существительное — не рисуется; конкретика или поле prose"),
    (re.compile(r"\b(\d{2,4}s|retro|vintage|old-school|Showa)\b", re.I),
     "эпоха вместо описания формы — волосы/стиль описываются формой, объёмом, "
     "длиной, направлением прядей, структурой укладки и силуэтом (80s-style "
     "риск: лицо и глаза уезжают в ретро-аниме; ориентир — современный "
     "качественный anime rendering)"),
)

# 3) достаточность конкретных тегов: обязательные визуальные измерения
PROSE_REQUIRED_FIELDS = ("identity", "body", "wardrobe", "action", "scene",
                         "camera", "style")
EXPRESSION_RE = re.compile(
    r"\b(gaze|glance|eyes|smile|mouth|brow|lips|expression|grin)\b", re.I)
# механика прикрытия R+-слота: что именно держит кадр (сигналы приказа).
# F1 (аудит 2026-12-10): «covered nipples» удалена из механик — PROMPT
# AUTHORING LAW §4: фраза НЕ является доказательством R+ (и слот с ней без
# явной механики прикрытия обязан WARN-иться). Regex живёт только в
# незамороженной ветке prose_gate (batch.py) — замороженные партии его не
# прогоняют; live-эффект на партии без этой фразы — ноль (счётчик
# T5-46: 0 вхождений; замороженные не пересобираются)
RPLUS_MECHANICS_RE = re.compile(
    r"(handbra|with tape|palms covering|tar hands|"
    r"tar prints|cupped ink)", re.I)

# 4) повторяющиеся смысловые единицы: near-дубли между РАЗНЫМИ КОНТЕНТНЫМИ
#    полями. Поля-объявления (identity — цвет глаз/волос, body — анатомия и
#    канон) КОНТЕНТНЫМИ полями ссылуются по грамматике: «pearl-grey gaze» в
#    style поверх «pearl-grey eyes» в identity — не дубль, а цвет + направление.
#    weave — клеймо 1:1, дублирует по конструкции: exempt.
PROSE_DUP_FIELDS = ("wardrobe", "action", "scene", "camera", "style")
PROSE_DUP_SHARE = 0.55

# 5) агрегатный бюджет прозы (II-04 §F): «Бюджет прозы = prose + микропроза
#    action/scene ≤ 30 % слов» — до F5-фикса 2026-12-09 правило существовало
#    только в документе (аудит: гейта не существует, в T5-41 фактически ~61%)
PROSE_SHARE_MAX = 0.30


def prose_gate(slot: dict) -> list[str]:
    """PROSE SUPPLEMENTS TAGS — PROSE NEVER REPLACES TAGS (аудит, WARN).

    Пять классов замечаний (приказ NIGHT SHIFT 2.0, 2026-12-07; класс 5 —
    F5-фикс ночной смены 2026-12-09, II-04 §F исполняется):
      1. слишком длинные поэтические конструкции в теговых полях;
      2. абстрактные фразы без визуального содержания;
      3. недостаточность конкретных тегов (пустое измерение, нет мимики,
         R+ без явной механики прикрытия);
      4. повторяющиеся смысловые единицы между полями;
      5. агрегатная доля прозы (prose + микропроза action/scene) > 30%
         слов POS — перекос «партия-поэма» на уровне слота.
    Аудит не удаляет прозу — он помечает кандидатов на переписывание:
    художественная добавка переезжает в поле prose (≤2), конкретный визуал
    остаётся тегом.
    """
    pos = slot.get("pos") or {}
    problems: list[str] = []

    # 1) длинная поэтика в теговых полях
    for field in PROSE_LEN_FIELDS:
        for u in pos.get(field) or []:
            n = pos_word_count(u)
            if n > PROSE_LEN_WORDS:
                problems.append(
                    f"поле {field}: юнит {n} слов > {PROSE_LEN_WORDS} — "
                    "поэтическая конструкция вместо тегов")

    # 2) абстрактные фразы без визуального содержания
    #    (все совпадения, не первое: юнит может нести несколько классов прозы)
    for field in POS_FIELDS:
        for u in pos.get(field) or []:
            for rx, hint in PROSE_ABSTRACT_RES:
                m = rx.search(u)
                if m:
                    problems.append(
                        f"поле {field}: абстракция «{m.group(0)}» — {hint}; "
                        "проза живёт в поле prose (≤2)")

    # 3) достаточность конкретных тегов
    for field in PROSE_REQUIRED_FIELDS:
        if not [u for u in (pos.get(field) or []) if u.strip()]:
            problems.append(f"недостаточность: поле {field} пустое")
    expr_blob = " ".join((pos.get("style") or []) + (pos.get("action") or []))
    if not EXPRESSION_RE.search(expr_blob):
        problems.append("недостаточность: ни взгляда, ни мимики в style/action")
    if slot.get("claim") == "R+":
        mech_blob = " ".join((pos.get("wardrobe") or []) + (pos.get("weave") or []))
        if not RPLUS_MECHANICS_RE.search(mech_blob):
            problems.append(
                "недостаточность: R+-слот без явной механики прикрытия "
                "в wardrobe/weave (сигнал ≠ кадр)")

    # 4) повторяющиеся смысловые единицы между разными полями
    sigs = []
    for field in PROSE_DUP_FIELDS:
        for u in pos.get(field) or []:
            words = {w.lower() for w in re.findall(r"[a-z]{4,}", u)}
            if words:
                sigs.append((field, u, words))
    for i in range(len(sigs)):
        for j in range(i + 1, len(sigs)):
            f1, u1, w1 = sigs[i]
            f2, u2, w2 = sigs[j]
            if f1 == f2:
                continue
            shared = len(w1 & w2)
            if shared and shared / min(len(w1), len(w2)) >= PROSE_DUP_SHARE:
                problems.append(
                    f"дубль смысла: {f1} «{u1[:44]}…» ↔ {f2} «{u2[:44]}…» "
                    f"({shared} общих слов) — одно и то же дважды")

    # 5) агрегатный бюджет прозы (II-04 §F, F5 аудита 2026-12-09): prose +
    #    микропроза action/scene ≤ 30 % слов POS. Тело Y-клейма (weave)
    #    бюджетом не считается — это рецепт 1:1, не проза (II-04 §F);
    #    микропроза — те же poetic-юниты, что ловит класс 1
    #    (> PROSE_LEN_WORDS). Четыре класса выше — поре-юнитно, этот —
    #    агрегатный перекос «партия-поэма» на уровне слота
    w_all = sum(pos_word_count(u) for f in POS_FIELDS + ("prose",)
                for u in pos.get(f) or [])
    w_all -= sum(pos_word_count(u) for u in pos.get("weave") or [])
    w_prose = sum(pos_word_count(u) for u in pos.get("prose") or [])
    w_micro = sum(pos_word_count(u) for f in ("action", "scene")
                  for u in pos.get(f) or []
                  if pos_word_count(u) > PROSE_LEN_WORDS)
    if w_all and (w_prose + w_micro) / w_all > PROSE_SHARE_MAX:
        problems.append(
            f"доля прозы {w_prose + w_micro}/{w_all} слов "
            f"({100 * (w_prose + w_micro) / w_all:.0f}%) > 30% (II-04 §F) — "
            "поэтика занимает кадр; переложи прозу в поле prose (≤2) или теги")
    return problems

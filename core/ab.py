"""core/ab.py — A+B слой сочетаемости: ПРОТОТИП (вечерний приказ 2026-12-06).

Не подсистема, не гейт, не часть rating engine. Один вопрос: поддерживает ли
выбранная поза (B) заявленный эротический сигнал (A), или B — случайная поза,
которая ничего не усиливает?

ОПРЕДЕЛЕНИЯ — ИСТОРИЧЕСКИЕ, не выдуманы здесь (thread5/specs/poses.json):

  corridor A   — «раскрытие тела + грудь закрыта объектом: руки / лента /
                 ткань в руках» (оракул Yodayo, факт R+ считается по кадру)
  corridor B   — «поза + камера несут интим: низкий ракурс, straddle,
                 mid-action с одеждой»
  corridor A+B — оба коридора сразу
  SUPPORT      — без своего коридора, несёт камерой/каналом
  NICHE        — высокий тир не цель
  UNKNOWN      — классификатор не увидел — глаз автора решает

Новый слой (предложение, прототип на нескольких слотах T5-43):
  A — эротический сигнал / носитель / способ прикрытия / визуальный акцент;
  B — конкретная поза из существующего каталога (реальный PL-id);
  камера, направление взгляда и выражение лица поддерживают пару.
  Регулировка интенсивности связки: A-led / Balanced / B-led.

Проверки — ADVISORY: pair_check()/regulation_consistency() возвращают
список замечаний композитору слота; в конвейере замечания идут в
gates["warn"] НЕЗАМОРОЖЕННЫХ партий (core/batch.py, NIGHT SHIFT 2.0
приоритет 4 — докстринг «в гейты не идёт» устарел, поправлен аудитом
2026-12-08 F6.6; решение о пригодности по-прежнему — автор по рендеру).
Прототип применяется в EXP-слотах T5-43 и в таблице ab-pairs; никакого
переписывания сетки/рейтинга/UI.
"""
from __future__ import annotations

import re

from . import prompt as pp
from . import visual as vv

REGULATIONS = ("B-subtle", "B-balanced", "B-dominant")

# старые имена (вечерний приказ 2026-12-06) — принимаются и нормализуются:
# A-led ≡ B-subtle · Balanced ≡ B-balanced · B-led ≡ B-dominant
REGULATION_ALIASES = {"A-led": "B-subtle", "Balanced": "B-balanced",
                      "B-led": "B-dominant"}

# Сила B относительно A — три ПОНЯТНЫХ уровня управления интенсивностью
# позы (NIGHT SHIFT 2.0, приоритет 4), не три случайных набора тегов.
# Каждый уровень — конкретная семантика композиции: что несёт кадр и что
# обязаны делать action/camera, чтобы уровень был честно заявлен.
REGULATION_SPECS: dict[str, dict] = {
    "B-subtle": {
        "name": "поза тихая — сигнал ведёт",
        "meaning": "A (носитель/прикрытие) — главное в кадре; B обслуживает: "
                   "поза минимальна и не перетягивает внимание",
        "action": "действие несёт ≤2 позовых бита; без крупной геометрии "
                  "(straddle/spread/all-fours/arch/sprawl) — она спорит с A",
        "camera": "камера держит носитель A (грудь/руки/ткань), макро на "
                  "лицо допустимо только если лицо и есть A",
        "share": "примерно треть позового вклада в кадр",
    },
    "B-balanced": {
        "name": "поза и сигнал усиливают друг друга",
        "meaning": "A и B в диалоге: поза показывает тело так, что носитель "
                   "читается лучше, и наоборот",
        "action": "действие несёт ключевой бит позы + одно взаимодействие "
                  "с носителем A (рука/ткань/лента в работе)",
        "camera": "камера держит и тело (геометрию позы), и носитель A",
        "share": "половина позового вклада в кадр",
    },
    "B-dominant": {
        "name": "поза-локомотив — сигнал лёгкий акцент",
        "meaning": "B ведёт кадр: тело и геометрия позы главное; A — акцент, "
                   "который делает позу осмысленной",
        "action": "действие несёт полную геометрию позы (движение/разворот/"
                  "наклон) + лёгкое касание носителя A",
        "camera": "камера открывает геометрию позы (кадр по бедра/в рост); "
                  "макро на лицо запрещено — поза не влезет",
        "share": "две трети позового вклада в кадр",
    },
}

# крупная геометрия позы — маркеры B-dominant-класса в тексте действия
BIG_GEOMETRY_RE = re.compile(
    r"\b(straddle|all-fours|sprawl|spread(ing)? (legs|knees)|arch(ed|ing) "
    r"back|thrust|lean-back|bent over)\b", re.I)

# A-архетипы: сигнал/носитель/прикрытие + что поза обязана поддерживать.
# Источник формулировок — исторические коридоры poses.json + примеры приказа.
A_ARCHETYPES: dict[str, dict] = {
    "covering-hands": {
        "name": "прикрытие груди руками или предметом",
        "corridors": ("A", "A+B"),          # раскрытие + объект у груди
        "pose_vocabulary": ("palm", "hand", "arm", "chest", "breast", "cover", "press", "cup", "cross"),
        "camera_no": "face-filling",         # камера обязана держать грудь/руки в кадре
        "gaze": "вниз на зрителя или в камеру",
        "expression": "смущённое / мягкое / с вызовом",
    },
    "fabric-traces": {
        "name": "ткань, ленты, следы материала на коже",
        "corridors": ("A", "A+B"),
        "pose_vocabulary": ("ribbon", "fabric", "silk", "veil", "shawl", "wrap",
                            "strap", "towel", "drape", "pool", "slide", "slip", "haul"),
        "camera_no": None,
        "gaze": "через плечо / в сторону откатки ткани",
        "expression": "полусонное / довольное / ждущее",
    },
    "underwear-fastening": {
        "name": "бельё и взаимодействие с застёжками",
        # каталог: позы-застёжки (corset-lace/zipper/strap) живут в коридоре A
        # («раскрытие + грудь закрыта объектом»); B-коридор — straddle-геометрия
        # без застёжки, она под комбо-якорь 108, не под этот архетип
        "corridors": ("A", "A+B"),
        "pose_vocabulary": ("clasp", "strap", "hook", "zip", "zipper", "lace",
                            "garter", "corset", "button", "unclipped", "half-laced", "knot"),
        "camera_no": None,
        "gaze": "вниз на собственные руки / на зрителя через плечо",
        "expression": "сосредоточенное / игривое",
    },
    "tar-hands": {
        "name": "чёрная смола: следы ладоней и множество рук",
        "corridors": ("A", "A+B"),           # руки — объект прикрытия по теме OC-2 T5-43
        "pose_vocabulary": ("palm", "hand", "press", "hold", "cover", "rising",
                             "tide", "haul", "tide-net", "rope", "arc"),
        "camera_no": "face-filling",
        "gaze": "из смолы на зрителя — медленная, читаемая",
        "expression": "спокойное / завороженное / с вызовом",
    },
}


def corridor_of(pl_id: str) -> str | None:
    """Коридор позы по каталогу (A/B/A+B/SUPPORT/NICHE/UNKNOWN)."""
    p = vv.pose(pl_id)
    return (p or {}).get("corridor")


def poses_by_corridor() -> dict[str, list[str]]:
    """Каталог по коридорам (только реальные PL-id из фонда)."""
    out: dict[str, list[str]] = {}
    for p in vv.poses():
        out.setdefault(p.get("corridor") or "UNKNOWN", []).append(p["id"])
    return out


def pair_check(a_id: str, pl_id: str, camera_units: list[str] | None = None) -> list[str]:
    """Совместимость A × B — advisory, не гейт.

    Возвращает список замечаний композитору слота:
      1. поза обязана существовать в каталоге (выдуманные описания вместо
         PL-id — запрещены и ловятся здесь);
      2. коридор позы поддерживает коридор A-архетипа (B не случайна);
      3. словарь позы пересекается со словарём A (слабая проверка — ноль
         пересечений значит «поза молчит про сигнал»);
      4. камера не глушит носитель A (face-filling против грудных A).
    """
    a = A_ARCHETYPES.get(a_id)
    if a is None:
        return [f"A-архетип «{a_id}» не описан (доступны: {', '.join(A_ARCHETYPES)})"]
    problems: list[str] = []
    pose = vv.pose(pl_id)
    if pose is None:
        return [f"поза «{pl_id}» не в каталоге (586 карт) — B берётся только "
                "реальным PL-id, не выдуманным описанием"]
    corridor = pose.get("corridor")
    if corridor not in a["corridors"]:
        problems.append(
            f"поза {pl_id} («{pose['name']}», коридор {corridor or 'UNKNOWN'}) не "
            f"поддерживает A «{a_id}» (нужно {'/'.join(a['corridors'])}): "
            "B не усиливает A — случайная поза")
    blob = f"{pose['name']} {pose['sd']}".lower()
    if not any(w in blob for w in a["pose_vocabulary"]):
        problems.append(
            f"поза {pl_id} молчит про A «{a_id}»: словарь позы не пересекается "
            f"с носителем ({', '.join(a['pose_vocabulary'][:6])}…)")
    if a["camera_no"] == "face-filling" and camera_units:
        cam_text = ", ".join(camera_units)
        if pp.CLOSE_FACE.search(cam_text):
            problems.append(
                f"камера «{cam_text}» не держит носитель A «{a_id}» в кадре — "
                "фрейминг обязан показывать часть тела, несущую сигнал (урок P03)")
    return problems


def support_hint(a_id: str) -> str:
    """Что камера/взгляд/мимика должны поддержать для данного A."""
    a = A_ARCHETYPES.get(a_id)
    if a is None:
        return ""
    return f"взгляд: {a['gaze']}; мимика: {a['expression']}"


def normalize_regulation(regulation: str) -> str | None:
    """Каноническое имя уровня (B-subtle/B-balanced/B-dominant); старые
    имена (A-led/Balanced/B-led) нормализуются, неизвестные — None."""
    if regulation in REGULATIONS:
        return regulation
    return REGULATION_ALIASES.get(regulation)


def regulation_check(regulation: str) -> list[str]:
    """Регулировка силы B относительно A: B-subtle / B-balanced / B-dominant.

    Старые имена (A-led/Balanced/B-led, приказ 2026-12-06) принимаются как
    алиасы — контракты старой сборки не ломаются; канон — новые имена."""
    if normalize_regulation(regulation) is None:
        return [f"регулировка «{regulation}» не описана (доступны: "
                + ", ".join(REGULATIONS) + "; алиасы: "
                + ", ".join(f"{k}→{v}" for k, v in REGULATION_ALIASES.items())
                + ")"]
    return []


def regulation_consistency(regulation: str, action_units: list[str],
                          camera_units: list[str]) -> list[str]:
    """Заявленный уровень силы B против фактического текста слота (advisory).

    Уровень — не ярлык, а договор: если заявлена тихая поза (B-subtle), а
    действие несёт крупную геометрию — уровень противоречит тексту; если
    заявлена поза-локомотив (B-dominant), а камера макро на лицо — поза
    не поместится в кадр. Замечание композитору, не гейт.
    """
    reg = normalize_regulation(regulation)
    if reg is None:
        return regulation_check(regulation)
    problems: list[str] = []
    action_blob = ", ".join(action_units or [])
    camera_blob = ", ".join(camera_units or [])
    if reg == "B-subtle" and BIG_GEOMETRY_RE.search(action_blob):
        problems.append(
            "заявлена B-subtle (поза тихая, сигнал ведёт), а действие несёт "
            "крупную геометрию позы — уровень противоречит тексту: либо "
            "уровень B-balanced/B-dominant, либо убрать геометрию")
    if reg == "B-dominant":
        if pp.CLOSE_FACE.search(camera_blob):
            problems.append(
                "заявлена B-dominant (поза-локомотив), а камера макро на "
                "лицо — геометрия позы не влезет в кадр (урок P03)")
        if not action_units:
            problems.append(
                "заявлена B-dominant (поза-локомотив), а действие пусто — "
                "поза не заявлена ничем")
    return problems


# --- §3.1 калибровки 2026-12-11: ПРОТИВОРЕЧИВАЯ ГЕОМЕТРИЯ ---------------
# Директива автора «FULL RATING SYSTEM CALIBRATION & INTEGRATION», §3.1:
# невозможные/противоречивые описания ловятся ДО рейтинга — это ошибки
# композиции и авторинга, не правила рейтинга. Advisory-уровень (как и
# весь A×B-слой): замечание композитору с объяснением, что менять.

REAR_CAMERA_RE = re.compile(
    r"\b(rear view|from behind|behind her|back to the camera|"
    r"rear three-quarter|over the shoulder)\b", re.I)
FRONT_CAMERA_RE = re.compile(
    r"\b(frontal|from the front|facing the camera|front view)\b", re.I)
FRONT_ONLY_DETAIL_RE = re.compile(
    r"\b(cameltoe|camel toe|cleavage|front-clasp|between her legs|"
    r"front opening)\b", re.I)
BACK_ACCENT_RE = re.compile(
    r"\b(open back|bare back|exposed back|back line|open-back)\b", re.I)
HAND_COVER_CHEST_RE = re.compile(
    r"\b(hands? (cupping|covering|over|on) (her |the )?(chest|breasts|"
    r"nipples|bare chest))\b", re.I)
OPAQUE_BRA_RE = re.compile(
    r"\b(opaque bra|wearing a bra|her bra stays?|bra already|"
    r"bra remains on)\b", re.I)
ADJUSTING_RE = re.compile(
    r"\b(adjust(ing)? (her |the )?(strap|bra|top|garment)|"
    r"fix(ing)? (her |the )?(strap|top))\b", re.I)
TENSION_RE = re.compile(
    r"\b(tension|taut|pull|slip(s|ping)? off|shift|loosen|tighten)\b", re.I)
UNDERWEAR_MENTION_RE = re.compile(
    r"\b(panties|underwear|thong|garter)\b", re.I)
FAR_CAMERA_RE = re.compile(
    r"\b(full body|full-body|wide shot|wide angle|from afar|far shot|"
    r"extreme long shot)\b", re.I)


def check_geometry_contradiction(slot: dict) -> list[str]:
    """§3.1 калибровки (директива 2026-12-11): противоречивая геометрия.

    Пять классов противоречий (формулировки директивы, дословно):
      1. камера сзади, а рейтинговая заявка зависит от фронтального
         элемента (cameltoe/декольте/передняя застёжка);
      2. фронтальная камера, а видимым акцентом заявлена открытая спина;
      3. рука «закрывает соски», когда их уже закрывает непрозрачный бюст
         (жест дублирует прикрытие);
      4. «поправление» одежды без видимого изменения натяжения/позиции;
      5. бельё упомянуто, но камера его показать не может (дальний
         полный кадр).

    Это НЕ правила рейтинга: противоречие — ошибка композиции; проверка
    объясняет, что должно измениться (камера, предмет или заявка).
    Advisory: замечание композитору слота (в gates["warn"] незамороженных
    партий — тот же ярус, что pair_check/regulation_consistency).
    """
    problems: list[str] = []
    pos = slot.get("pos") or {}
    camera = ", ".join((pos.get("camera") or []) + (pos.get("action") or []))
    wardrobe = ", ".join((pos.get("wardrobe") or []) + (pos.get("weave") or []))
    blob = f"{wardrobe} {camera}".lower()
    sid = slot.get("id", "?")

    # 1. задняя камера против фронтального элемента как видимого акцента
    if REAR_CAMERA_RE.search(camera) and not FRONT_CAMERA_RE.search(camera) \
            and FRONT_ONLY_DETAIL_RE.search(blob):
        problems.append(
            f"{sid} geometry: камера сзади, а видимый акцент заявлен "
            "фронтальным (cameltoe/декольте/передний элемент) — §3.1: "
            "сменить камеру на фронтальную/три-четверти или заменить акцент")

    # 2. фронтальная камера против «открытая спина — видимый акцент»
    if FRONT_CAMERA_RE.search(camera) and not REAR_CAMERA_RE.search(camera) \
            and BACK_ACCENT_RE.search(wardrobe):
        problems.append(
            f"{sid} geometry: камера спереди, а акцентом заявлена открытая "
            "спина — §3.1: развернуть камеру за спину или перенести акцент")

    # 3. рука закрывает то, что уже закрывает непрозрачный бюст
    if HAND_COVER_CHEST_RE.search(blob) and OPAQUE_BRA_RE.search(blob):
        problems.append(
            f"{sid} geometry: рука «закрывает грудь», которую уже закрывает "
            "непрозрачный бюст — §3.1: жест дублирует прикрытие; убрать "
            "бюст (голая грудь + рука) или убрать дубль из заявки")

    # 4. поправление одежды без видимого изменения
    if ADJUSTING_RE.search(blob) and not TENSION_RE.search(blob):
        problems.append(
            f"{sid} geometry: поправление одежды заявлено без видимого "
            "изменения позиции/натяжения — §3.1: описать видимое следствие "
            "(strap slips off the shoulder / taut edge) или убрать жест")

    # 5. бельё упомянуто при дальнем полном кадре
    if UNDERWEAR_MENTION_RE.search(wardrobe) and FAR_CAMERA_RE.search(camera):
        problems.append(
            f"{sid} geometry: бельё упомянуто, но дальний полный кадр его "
            "не покажет — §3.1: либо приблизить камеру, либо снять упоминание "
            "(не упоминать невидимое — урок сценария 88)")
    return problems

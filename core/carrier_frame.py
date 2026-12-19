# -*- coding: utf-8 -*-
"""core/carrier_frame.py — ЕДИНАЯ СЕМАНТИЧЕСКАЯ ПОЛИТИКА «носитель в кадре»
(THREAD5.2a Phase 2, WP-6; директива PART XI §2.9 WP-6).

ЗАЧЕМ: одна и та же семантика — «фрейминг обязан держать зону, несущую
заявку/носитель» — была закодирована в 4+ местах с разными словарями:
  core/prompt.py        check_camera_action_conflict (уроки P03/P20) — WARN
  core/ab.py            pair_check, camera_no=face-filling (урок P03) — WARN
  core/rplus_hardening  carrier_in_frame_check §6 (LAW6: REPORT/WARN,
                        FAIL только по автор-решению rplus_hardening_fail)
  core/law.py           _r_slot_evidence («…в кадре» — метки факта,
                        не проверка: потребляет ту же семантику для
                        evidence-строк R-слотов)

ПОЛИТИКА (каноническая формулировка, единственная):
  1. Носитель/зона заявки обязан(а) быть в кадре: камера типа
     «только лицо», «строгий профиль/со спины», «full-body/wide» без
     chest-фрейма НЕ держит носитель на груди (классы P03/P20 T5-47,
     LAW-2.1 intimate_framing в композиционной проекции, §6 T5-53).
  2. Одна crop-инструкция на камеру (урок 14 слотов T5-50).
  3. Действие в зоне тела требует, чтобы эта зона была в кадре
     (leg-действие против портрета — урок P03).
ПРЕЦЕДЕНТЫ/ЯРУСЫ сохраняются БЕЗ изменений: каждый модуль отвечает за
свою проверку и свой ярус (WARN/REPORT/FAIL-решение автора); этот модуль
— общий дом предикатов и канонических тегов диагностики, НЕ супер-гейт
(директива WP-6: «Do not combine unrelated gate logic into a new
super-gate»).

Предикаты переиспользуются модулями как собственные имена (совместимость:
prompt.py и дальше экспортирует CLOSE_FACE/TORSO_ZONE/LEG_ZONE; ab.py
обращается через pp.CLOSE_FACE; rplus_hardening держит имена
FACE_ONLY_RE/…). Пользовательские тексты сообщений НЕ меняются —
диагностика получает общий канонический словарь СЕМЕЙСТВА, не новый текст.
"""
from __future__ import annotations

import re

# ------------------------------------------------------------- ПОЛИТИКА

POLICY = {
    "family": "carrier-in-frame",
    "canonical": [
        "фрейминг обязан держать зону, несущую заявку/носитель",
        "одна crop-инструкция на камеру",
        "действие в зоне тела требует, чтобы зона была в кадре",
    ],
    "lessons": ["P03 (T5-42 leg-действие при портрете)",
                "P20 (T5-47 bodysuit при head-and-shoulders)",
                "14 слотов T5-50 (многочисленные crop-инструкции)",
                "T5-53 P07/P33 (§6: строгий профиль/спина глушат носитель)"],
    "consumers": {
        "core/prompt.py::check_camera_action_conflict": "WARN — зоны "
        "действия/носителя против CLOSE_FACE камеры",
        "core/ab.py::pair_check": "WARN — A-архетип face-filling против "
        "CLOSE_FACE камеры",
        "core/rplus_hardening.py::carrier_in_frame_check": "§6 LAW6 — "
        "REPORT/WARN (FAIL — только rplus_hardening_fail)",
        "core/law.py::_r_slot_evidence": "метки факта «…в кадре» для "
        "R-слотов (не проверка — потребление семантики)",
    },
}

# --------------------------------------------- канонические предикаты

# ЗОНЫ ТЕЛА (владелец определений — этот модуль; б/совместимость имён
# в prompt.py): ноги/стопы; грудная зона носителя/действия; лицо-группа
LEG_ZONE = re.compile(
    r"\b(leg|legs|foot|feet|toe|toes|heel|ankle|calf|calves|thigh|thighs|"
    r"knee|knees|stocking|stockings|sock|socks)\b", re.I)
TORSO_ZONE = re.compile(
    r"\b(bra|chest|breast|breasts|bust|cleavage|strap|straps|bodice|cup|"
    r"cups|corset|bodysuit|midriff|torso|stomach)\b", re.I)
FACE_ZONE = re.compile(
    r"\b(lips|mouth|cheek|tongue|eye|eyes|face|gaze)\b", re.I)

# КАМЕРЫ, НЕ ДЕРЖАЩИЕ зону (в композиционной проекции):
CLOSE_FACE = re.compile(
    r"(head and shoulders|face filling the frame|extreme close-up on the face|"
    r"portrait|face only|bust shot)", re.I)
# §6-словарь (rplus_hardening):
CHEST_FRAME_RE = re.compile(
    r"\b(waist[- ]?up|upper body|cowboy|mid[- ]thigh|medium shot|"
    r"three[- ]?quarter|bust shot)\b", re.I)
FACE_ONLY_RE = re.compile(
    r"\b(close[- ]?up on (?:her |the )?face|face[- ]filling|"
    r"portrait)\b", re.I)
REAR_ONLY_RE = re.compile(
    r"\b(strict profile|from behind|rear view|back to (?:the )?camera|"
    r"viewed from behind|from the back)\b", re.I)
FRONTAL_RE = re.compile(
    r"\b(frontal|from the front|facing the camera|front view|"
    r"three[- ]?quarter)\b", re.I)
FULL_FRAME_RE = re.compile(
    r"\b(full[- ]?body|full figure|full[- ]length|wide shot|"
    r"small figure|head[- ]to[- ]toe)\b", re.I)
CARRIER_NOUN_RE = re.compile(
    r"\b(tape|tapes|harness|harnesses|mesh|ribbon|ribbons|strap|straps|"
    r"band|bands|patch|patches|pasties|palm|palms|hand|hands|"
    r"book|books|boards|folio|volume|bouquet|bouquets|fan|fans|"
    r"polaroid|polaroids|photograph|photographs|print|prints|"
    r"scarf|scarves|vine|vines|scale|scales|slime|gel|gels|steam|"
    r"wave|waves|crest|crests|hologram|holograms|shadow|shadows|"
    r"water|waters|paint|paints|chain|chains|rope|ropes|latex|"
    r"strand|strands|bead|beads|braid|braids|hair|breastplate|cuirass|"
    r"armor|armour|petal|petals|belt|belts|seatbelt)\b", re.I)

# ------------------------------------------- канонические теги семей
DIAGNOSTIC_TAGS = {
    "carrier_out_of_frame": "камера не держит носитель/зону заявки",
    "crop_conflict": "больше одной crop-инструкции",
    "leg_zone_out_of_frame": "leg-действие вне кадра камеры",
    "torso_zone_out_of_frame": "chest-зона носителя/действия вне кадра",
}


def family_diagnostic(tag: str) -> str:
    """Каноническое представление диагностики семейства: тег + смысл.
    Модули держат свои пользовательские тексты (б/совместимость),
    теги — общий словарь."""
    return f"carrier-in-frame[{tag}]: {DIAGNOSTIC_TAGS.get(tag, tag)}"


def camera_holds_chest(cam_text: str) -> bool:
    """Держит ли камера chest-зону: chest-фрейм или фронтальность."""
    return bool(CHEST_FRAME_RE.search(cam_text or "")
                or FRONTAL_RE.search(cam_text or ""))


def camera_close_face(cam_text: str) -> bool:
    """Камера типа «только лицо/голова-плечи» (не держит torso/leg)."""
    return bool(CLOSE_FACE.search(cam_text or "")
                or FACE_ONLY_RE.search(cam_text or ""))


def one_crop_instruction(cam_text: str) -> bool:
    """Не более одного класса кропа в камере (урок T5-50)."""
    classes = sum(bool(rx.search(cam_text or "")) for rx in
                  (CHEST_FRAME_RE, FULL_FRAME_RE, FACE_ONLY_RE))
    return classes <= 1

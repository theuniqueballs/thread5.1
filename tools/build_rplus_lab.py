#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_rplus_lab.py — R+ CALIBRATION LAB (директива автора
2026-12-13, «BUILD: R+ CALIBRATION LAB — 200-ENTRY RESEARCH AUDIT +
INTERACTIVE UI»; расширение — директива THREAD5.1 «INTEGRATE R+ EROTIC
ORACLE INTO EXISTING V2», 2026-12-17).

Собирает исследовательский датасет из 10 категорийных модулей
(tools/rplus_lab_data/cat_[a-j].py; базовые 20 записей на категорию = 200,
плюс восстановленные из V1-арсенала записи RPLUS-201+) в:

  data/rplus-calibration/techniques.json    — записи, полный контракт
  data/rplus-calibration/sources.json       — индекс источников + покрытие
  data/rplus-calibration/relationships.json  — матрица взаимодействий

Расширение 2026-12-17 (восстановление V1-арсенала, Oracle-директива):
  - аудит «ровно 200» заменён на ≥200 с непрерывными ID RPLUS-001..N;
  - категории держат минимум 20 записей (верхний предел не ограничен);
  - новые поля записи: role (роль в кадре) и origin (происхождение);
  - правило «одна пара техник — одна связь»: разные типы связей для
    одной и той же пары — ошибка билда (закрепление closeout 2026-12-16,
    263→255);
  - --with-deltas: после сборки применить все авторские дельты
    (data/rplus-calibration/author-delta-*.json по порядку дат) —
    канонический полный пайплайн одной командой.

АУДИТ (§9 директивы) выполняется при каждой сборке и валит билд при
нарушении: ≥200 записей; уникальные стабильные ID; категории ≥20; каждое
поле осмысленно; rating_potential и confidence из допустимых; каждый
entry ссылается ≥1 источник; все источники реально упомянуты; все
rel-цели существуют; типы связей допустимы; нет синоним-дублей имён;
нейтральный язык (без эксплицитной анатомии/ругани — сканер запрещённых
токенов); ни одна запись не рекомендует глобальный бан тематического
элемента.

Датасет — исследовательский ресурс калибровки автора. Он НЕ интегрируется
в продакшн-промпты автоматически и не меняет рейтинговое поведение
конвейера (§10 директивы).

Идемпотентен: повторный прогон перезаписывает те же файлы.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

DATA_DIR = ROOT / "data" / "rplus-calibration"
CATEGORIES = [
    ("A", "Garment Architecture and Coverage",
     "Архитектура одежды и прикрытия"),
    ("B", "Materials and Fabric Behavior",
     "Материалы и поведение ткани"),
    ("C", "Silhouette and Garment Fit",
     "Силуэт и посадка"),
    ("D", "Pose and Body Language",
     "Позы и язык тела"),
    ("E", "Camera and Composition",
     "Камера и композиция"),
    ("F", "Expression, Gaze, and Character Presentation",
     "Выражение, взгляд и подача"),
    ("G", "Accessories, Props, and Role Styling",
     "Аксессуары, предметы и роль-стайлинг"),
    ("H", "Character Interaction and Paired Staging",
     "Взаимодействие персонажей"),
    ("I", "Fantasy, Science-Fiction, and Stylized Visual Motifs",
     "Фэнтези/Sci-Fi и стилизованные мотивы"),
    ("J", "Compound Techniques and Layered Compositions",
     "Компаунды и слоёные композиции"),
]
CAT_LETTERS = [c[0] for c in CATEGORIES]
REL_TYPES = ("complementary", "compatible", "context-dependent",
             "redundant", "conflicting", "high-risk")
POT_VALUES = ("PG-13", "R", "R+")
CONF_VALUES = ("Low", "Medium", "High")

# ------------------------------------------------- роль и происхождение
# Директива THREAD5.1 INTEGRATE R+ EROTIC ORACLE (2026-12-17): карточка
# несёт РОЛЬ в кадре (носитель прикрытия / гардероб / материал / посадка /
# поза / камера / намерение / реквизит / взаимодействие / сцена / компаунд)
# и ПРОИСХОЖДЕНИЕ (базовый каталог 2026-12-13 / восстановлено из V1-арсенала).
ROLE_VALUES = ("carrier", "wardrobe", "material", "fit", "pose", "camera",
               "intent", "prop", "interaction", "scene", "compound")
ORIGIN_VALUES = ("v2-core", "v1-restored")
# роль по умолчанию — по категории; исключения (карточки, чья главная
# механика — прикрытие области груди, канон R+ Oracle) — явно:
ROLE_BY_CATEGORY = {"A": "wardrobe", "B": "material", "C": "fit", "D": "pose",
                    "E": "camera", "F": "intent", "G": "prop", "H": "interaction",
                    "I": "scene", "J": "compound"}
ROLE_OVERRIDES = {
    # карточки-носители покрытия из базового каталога (роль задаётся здесь,
    # а не правкой 200 исходных записей cat-файлов):
    "RPLUS-015": "carrier",   # адгезивные накладки (пейсти)
    "RPLUS-020": "carrier",   # туника-подол (P26 T5-49 — авторский фаворит)
    "RPLUS-021": "carrier",   # латекс second-skin (A-подтверждение P29 T5-52)
    "RPLUS-022": "carrier",   # мокрая ткань-оболочка
    "RPLUS-028": "carrier",   # открыто-сетчатое полотно (A-подтверждение P25 T5-52)
    "RPLUS-137": "carrier",   # функциональный harness (A-подтверждение P26 T5-52)
    "RPLUS-130": "carrier",   # лента/повязка на груди
    "RPLUS-163": "carrier",   # драпировка водной массой
    "RPLUS-170": "carrier",   # полупрозрачная слизь
    "RPLUS-191": "carrier",   # ватерлиния (компаунд-носитель)
    "RPLUS-017": "carrier",   # фартук-фронт
    "RPLUS-019": "carrier",   # распахнутый халат на поясе
}

# Ручные оверрайды «сырых» letter-ссылок (исторические оговорки авторинга):
# (источник записи, сырая ссылка) → канонический numeric ID.
RAW_OVERRIDES = {
    ("RPLUS-057", "RPLUS-C57"): "RPLUS-006",  # мини-подол: редундантен с микро-пропорцией
    ("RPLUS-043", "RPLUS-C03"): "RPLUS-006",  # высокая линия ноги ↔ микро-покрытие
    ("RPLUS-148", "RPLUS-H08"): "RPLUS-118",  # разделённый ↔ контрастный взгляд
}

# --------------------------------------------------------------- источники
SOURCES = [
    dict(id="SRC-01", name="Danbooru — Tag Groups (индекс таксономий)",
         url="https://danbooru.donmai.us/wiki_pages/tag_groups",
         type="public art-tagging taxonomy", strength="high",
         note="Индексный список тег-групп публичной арт-таксономии: одежда, "
              "аксессуары, композиционные и материальные конвенции. "
              "Подтверждает существование устойчивых групп визуальных "
              "конвенций как классов."),
    dict(id="SRC-02", name="Danbooru — Tag Group: Attire",
         url="https://danbooru.donmai.us/wiki_pages/tag_group:attire",
         type="public art-tagging taxonomy", strength="high",
         note="Таксономия одежды: headwear/topwear/bottomwear/uniforms/"
              "swimsuits/traditional/jewelry. Подтверждает классы конструкций "
              "гарнитура как устойчивые словарные единицы."),
    dict(id="SRC-03", name="Danbooru — Latex (tag wiki)",
         url="https://danbooru.donmai.us/wiki_pages/latex",
         type="public art-tagging taxonomy", strength="high",
         note="Материал-конвенция: плотный блестящий «second skin»-материал. "
              "Подтверждает чтение латекса как отдельного визуального класса."),
    dict(id="SRC-04", name="Danbooru — Shiny Clothes (tag wiki)",
         url="https://danbooru.donmai.us/wiki_pages/shiny_clothes",
         type="public art-tagging taxonomy", strength="high",
         note="Блеск одежды: спандекс/лайкра/нейлон/латекс/кожа/шёлк/мокрая "
              "ткань. Подтверждает «блеск» как самостоятельный материал-"
              "механизм."),
    dict(id="SRC-05", name="Wikipedia — Contrapposto",
         url="https://en.wikipedia.org/wiki/Contrapposto",
         type="definitional reference", strength="high",
         note="Классическое определение контрапоста: вес на одной ноге, "
              "плечи и бёдра в противофазе. Основа позовой механики."),
    dict(id="SRC-06", name="Wikipedia — Kimono",
         url="https://en.wikipedia.org/wiki/Kimono",
         type="definitional reference", strength="high",
         note="Конструкция кимоно: прямой крой из одного полотна, оби, "
              "воротниковая линия. Основа традиционной обёрточной одежды."),
    dict(id="SRC-07", name="Wikipedia — Yukata",
         url="https://en.wikipedia.org/wiki/Yukata",
         type="definitional reference", strength="high",
         note="Юката: летний облегчённый кимono-класс, прямые швы, "
              "летняя носка. Основа фестивальной конвенции."),
    dict(id="SRC-08", name="Clip Studio Paint (Art Rocket) — fabric folds",
         url="https://www.clipstudio.net/how-to-draw/archives/157926",
         type="practitioner tutorial", strength="medium",
         note="Поведение складок по материалам: толстые — широкие редкие, "
              "тонкие — многочисленные; жёсткость определяет точки натяжения. "
              "Подтверждает материал-зависимую драпировку."),
    dict(id="SRC-09", name="Anime Art Academy — shading clothes",
         url="https://animeartacademy.com/p/how-to-draw-shadows-on-anime-clothes",
         type="practitioner tutorial", strength="medium",
         note="Затенение одежды в аниме-стиле: тёмные пятна, складки, мягкие "
              "ткани, влияние углов камеры. Практическая опора материальных "
              "и световых записей."),
    dict(id="SRC-10", name="StudioBinder — camera shots guide",
         url="https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots",
         type="professional reference", strength="high",
         note="Систематика крупностей и углов (вкл. cowboy shot). Основа "
              "кадровой терминологии."),
    dict(id="SRC-11", name="Adobe — camera shots & angles",
         url="https://www.adobe.com/creativecloud/video/production/cinematography/camera-shots-and-angles.html",
         type="professional reference", strength="high",
         note="Нижний/верхний/оверхед ракурсы и их читаемость. Подтверждает "
              "эффекты направлений камеры."),
    dict(id="SRC-12", name="StudioBinder — rim light",
         url="https://www.studiobinder.com/blog/what-is-a-rim-light-photography-definition",
         type="professional reference", strength="high",
         note="Контровой контур-свет и отделение от фона. Основа световых "
              "записей категории E."),
    dict(id="SRC-13", name="Lightfolio — boudoir posing guide",
         url="https://www.lightfolio.com/guides/boudoir-photography",
         type="practitioner guide", strength="medium",
         note="Позирование будуарной съёмки: recline/lean/детали белья, "
              "вкл. pin-up стили. Основа интимных поз и будуарного компаунда."),
    dict(id="SRC-14", name="FixThePhoto — pin-up poses",
         url="https://fixthephoto.com/pin-up-poses.html",
         type="practitioner guide", strength="medium",
         note="Классические pin-up позы (S-поза, руки у груди/талии). "
              "Подтверждает устойчивость винтажных позовых конвенций."),
    dict(id="SRC-15", name="Stable Diffusion Art — anime prompts",
         url="https://stable-diffusion-art.com/anime-models-and-prompts",
         type="prompt-design discussion", strength="medium",
         note="Тег-ориентированное промпт-строение для аниме-моделей: "
              "субъект/ракурс/композиция управляются словарём. Основа "
              "нейтрального prompt_language."),
    dict(id="SRC-16", name="MonAI wiki — anime prompting",
         url="https://wiki.monai.art/en/tutorials/anime_prompting",
         type="prompt-design discussion", strength="medium",
         note="Словарь тегов как язык промпта. Подтверждает переносимость "
              "нейтральных формулировок в генерацию."),
    dict(id="SRC-17", name="80Level — shape language & readability",
         url="https://medium.com/@EightyLevel/character-design-shape-language-and-readability-6ee4bb6f98a6",
         type="practitioner editorial", strength="medium",
         note="Силуэт и читаемость в персонажном дизайне: силуэт обязан "
              "читаться мгновенно. Основа записей о силуэтных рисках."),
    dict(id="SRC-18", name="Walt Disney Family Museum — Shape Language (PDF)",
         url="https://www.waltdisney.org/sites/default/files/2020-04/T%26T_ShapeLang_v9.pdf",
         type="institutional teaching material", strength="medium",
         note="Форма как язык персонажа: базовые силуэтные коды. Поддержка "
              "силуэт-категории."),
    dict(id="SRC-19", name="THREAD5.1 — render observations (data/calibration.json)",
         url="data/calibration.json",
         type="existing project dataset (author verdicts)", strength="highest",
         note="99 машинно-читаемых рендер-наблюдений T5-47/48/49 (вердикты "
              "автора): tape-93 18/20, latex P25, cameltoe P27, prone+arch "
              "P29, туника P26, смешанный стек P33. Сильнейшая проектная "
              "доказательная база."),
    dict(id="SRC-20", name="THREAD5.1 — T5-49 AUTHOR VERDICT (2026-12-13)",
         url="batches/T5-49/verdicts.md",
         type="previous author feedback", strength="highest",
         note="Вердикт автора по T5-49: уроки разнообразия носителей, "
              "не-наслоения механик, сохранения тематических идентификаторов. "
              "Прямые эмпирические ориентиры каталога."),
    dict(id="SRC-21", name="THREAD5.1 — T5-48 verdict ingest (hold-81 misses)",
         url="batches/T5-48/verdicts.md",
         type="existing project dataset (author verdicts)", strength="high",
         note="Провалы hold-81-семьи (P02/P04/P08/P09): предмет перед "
              "грудью ≠ R+ без открытого тела. Ограничение: подтверждений "
              "окклюзии-как-прикрытия нет — записям про окклюзию присвоен "
              "осторожный вес."),
    dict(id="SRC-22", name="THREAD5 — V1 specs: rating-techniques.json (166)",
         url="thread5/specs/rating-techniques.json",
         type="historical project taxonomy (V1 arsenal, READ ONLY)", strength="high",
         note="Исторический арсенал V1: 166 техник в 7 визуальных блоках с "
              "тировыми отметками (pg13/r/rplus/x) и ловушками. Источник "
              "восстановления R-механик (бельё/чулки/процесс снятия/"
              "fanservice-классика) и анти-паттернов (ЛОВУШКА-маркеры). "
              "Тировые отметки V1 — исторический контекст, НЕ законы V2."),
    dict(id="SRC-23", name="Issue #1 — R+ Erotic Oracle (advisory research)",
         url="https://github.com/theuniqueballs/thread5.1/issues/1",
         type="advisory research package", strength="medium",
         note="Исследовательский пакет Oracle (2026-12-16, advisory only): "
              "канон R+ как функции носителя, анти-паттерн dual-layer, "
              "направляющие позы/камеры/взгляда, сборочная эвристика "
              "«1 носитель + намерение». Не меняет LAW-2.2/NEG-2/пороги/"
              "сборку; идейная рамка восстановления V1-арсенала."),
    dict(id="SRC-24", name="T5-52 — авторские рендер-вердикты (2026-12-16)",
         url="batches/T5-52/verdicts.md",
         type="existing project dataset (author verdicts)", strength="highest",
         note="Рендер-проход автора T5-52 (33 слота; 7 R+ / 16 R / 9 PG-13 / "
              "1 SFW): A-подтверждённые носители без tape-93 — mesh-узлы "
              "P25, harness-лямки P26, латекс-вторая-кожа P29, сценический "
              "harness OC P01; оговорки P03 (dual-layer) и P27–P33. "
              "Матрица «заявка ↔ advisory ↔ факт» — прямые эмпирические "
              "ориентиры для карточек-носителей."),
]
SOURCE_IDS = {s["id"] for s in SOURCES}

# Нейтральный язык (§2 директивы): эксплицитная анатомия и ругань запрещены
# в deliverables; нейтральные эквиваленты передают механику.
BANNED_TOKENS = [
    "nipple", "areola", "genital", "vagina", "vulva", "penis", "cum",
    "semen", "orgasm", "explicit sex", "hardcore", "porn", "porno",
    "hentai", "nsfw", "blowjob", "creampie", "xxx",
    "сосок", "сосков", "генитал", "вагин", "пенис", "сперм",
    "порно", "хентай", "минет", "эякул",
]
_BANNED_RES = [(t, re.compile(r"(?<![а-яa-z])" + re.escape(t), re.I)) for t in BANNED_TOKENS]

CAT_NAME = {c[0]: c[1] for c in CATEGORIES}
CAT_RU = {c[0]: c[2] for c in CATEGORIES}

# --------------------------------------------------- нормализация letter-ID
_LETTER_RE = re.compile(r"^RPLUS-([A-J])(\d{1,3})$")


def _norm_target(raw: str, source_id: str) -> str:
    """RPLUS-X## (буквенно-локальная нотация авторинга) → канонический ID."""
    if (source_id, raw) in RAW_OVERRIDES:
        return RAW_OVERRIDES[(source_id, raw)]
    m = _LETTER_RE.match(raw)
    if not m:
        return raw  # уже канонический numeric вид
    letter, digits = m.group(1), int(m.group(2))
    i = CAT_LETTERS.index(letter)
    lo, hi = i * 20 + 1, i * 20 + 20
    if lo <= digits <= hi:  # глобальный номер внутри категории
        return f"RPLUS-{digits:03d}"
    if digits <= 20:  # локальный индекс внутри категории
        return f"RPLUS-{i * 20 + digits:03d}"
    if lo <= 100 + digits <= hi:  # авторская нотация без ведущей «1» (137→«37»)
        return f"RPLUS-{100 + digits:03d}"
    raise ValueError(f"ненормализуемая ссылка {raw} (из {source_id})")


# ------------------------------------------------------------------ сборка
def load_entries() -> list[dict]:
    import importlib
    entries = []
    for letter in CAT_LETTERS:
        mod = importlib.import_module(f"rplus_lab_data.cat_{letter.lower()}")
        for e in mod.ENTRIES:
            entries.append(e)
    return entries


def main() -> int:
    raw_entries = load_entries()
    errors: list[str] = []

    # ---- §9.1 (расширение 2026-12-17): ≥200, непрерывные ID 001..N
    if len(raw_entries) < 200:
        errors.append(f"записей {len(raw_entries)} < 200 (минимум базового каталога)")

    # ---- нормализация ID и категорий
    by_id: dict[str, dict] = {}
    for e in raw_entries:
        if not re.match(r"^RPLUS-\d{3}$", e["id"]):
            errors.append(f"невалидный ID {e['id']}")
        if e["id"] in by_id:
            errors.append(f"дубль ID {e['id']}")
        if e["cat"] not in CAT_LETTERS:
            errors.append(f"{e['id']}: категория {e['cat']}")
        by_id[e["id"]] = e

    # последовательность 001..N (стабильные ID; расширение аддитивно:
    # 001..200 — базовый каталог 2026-12-13, 201+ — восстановление V1)
    n_total = len(raw_entries)
    expect = {f"RPLUS-{n:03d}" for n in range(1, n_total + 1)}
    if set(by_id) != expect:
        errors.append(f"ID-набор ≠ 001..{n_total:03d}: "
                      f"нет {sorted(expect - set(by_id))[:5]}, "
                      f"лишние {sorted(set(by_id) - expect)[:5]}")

    # ---- §9.4 (расширение): категории держат ≥20 записей
    cat_counts = {}
    for e in raw_entries:
        cat_counts[e["cat"]] = cat_counts.get(e["cat"], 0) + 1
    for letter in CAT_LETTERS:
        if cat_counts.get(letter, 0) < 20:
            errors.append(f"категория {letter}: {cat_counts.get(letter, 0)} < 20")

    # ---- §9.5–8: поля осмысленны
    required_text = ("name", "desc", "mech", "prompt", "frag")
    required_lists = ("ctx", "req", "fail", "risk", "lay", "compat", "ev")
    for e in raw_entries:
        for f in required_text:
            if not isinstance(e.get(f), str) or len(e[f].strip()) < 3:
                errors.append(f"{e['id']}: пустое поле {f}")
        for f in required_lists:
            if not isinstance(e.get(f), list) or not e[f]:
                errors.append(f"{e['id']}: пустой список {f}")
        if e["pot"] not in POT_VALUES:
            errors.append(f"{e['id']}: pot={e['pot']}")
        if e["conf"] not in CONF_VALUES:
            errors.append(f"{e['id']}: conf={e['conf']}")
        for c in e["compat"]:
            if c not in CAT_LETTERS:
                errors.append(f"{e['id']}: compat={c}")
        for s in e["ev"]:
            if s not in SOURCE_IDS:
                errors.append(f"{e['id']}: источник {s} не существует")
        # роль/происхождение (расширение 2026-12-17): словарь закрыт
        role = e.get("role")
        if role is not None and role not in ROLE_VALUES:
            errors.append(f"{e['id']}: role={role} (словарь: {ROLE_VALUES})")
        origin = e.get("origin")
        if origin is not None and origin not in ORIGIN_VALUES:
            errors.append(f"{e['id']}: origin={origin} (словарь: {ORIGIN_VALUES})")

    # ---- §9.3: синоним-дубли имён
    names = [e["name"].lower() for e in raw_entries]
    if len(set(names)) != len(raw_entries):
        dupes = sorted({n for n in names if names.count(n) > 1})
        errors.append(f"дубли имён: {dupes}")

    # ---- §9.13: ни одна запись не рекомендует глобальный бан
    ban_pat = re.compile(r"(не баним|запрет|глобальн\w+ бан|ban\b)", re.I)
    for e in raw_entries:
        for field in ("desc", "mech"):
            hits = ban_pat.findall(e[field])
            if hits:
                errors.append(f"{e['id']}: формулировка бана в {field}")

    # ---- §2/§14: нейтральный язык
    for e in raw_entries:
        blob = " ".join([e[f] for f in required_text]) + " " + " ".join(
            x for f in required_lists for x in (e[f] if isinstance(e[f], list) else []))
        for tok, rx in _BANNED_RES:
            if rx.search(blob.lower()):
                errors.append(f"{e['id']}: запрещённый токен «{tok}»")

    # ---- связи: нормализация, существование целей, типы; «одна пара —
    # одна связь» (закрепление closeout 2026-12-16): для одной и той же
    # пары техник не может быть двух разных типов связей — различия
    # контекста живут в reason, а не в дубле типа
    pairs: dict[tuple, dict] = {}
    pair_types: dict[tuple, str] = {}
    for e in raw_entries:
        for raw_t, rtype, reason in e.get("rel", []):
            target = _norm_target(raw_t, e["id"])
            if target == e["id"]:
                errors.append(f"{e['id']}: связь на себя ({raw_t})")
                continue
            if target not in by_id:
                errors.append(f"{e['id']}: цель {target} не существует")
                continue
            if rtype not in REL_TYPES:
                errors.append(f"{e['id']}: тип связи {rtype}")
                continue
            if len(reason.strip()) < 5:
                errors.append(f"{e['id']}→{target}: пустая причина")
            pair_key = (min(e["id"], target), max(e["id"], target))
            if pair_key in pair_types and pair_types[pair_key] != rtype:
                errors.append(
                    f"пара {pair_key[0]}×{pair_key[1]}: тип {pair_types[pair_key]} "
                    f"противоречит {rtype} — одна пара = одна связь "
                    "(оговорки контекста — в reason)")
                continue
            pair_types[pair_key] = rtype
            key = (pair_key[0], pair_key[1], rtype)
            pairs.setdefault(key, {
                "a": key[0], "b": key[1], "type": rtype,
                "reason": reason, "evidence": [],
                "directions": [],
            })
            rec = pairs[key]
            if e["ev"][:1]:
                rec["evidence"].extend(s for s in e["ev"] if s not in rec["evidence"])
            rec["directions"].append(f"{e['id']}→{target}")

    # ---- §5: покрытие источников (каждый источник реально упомянут)
    ev_counts: dict[str, int] = {}
    for e in raw_entries:
        for s in e["ev"]:
            ev_counts[s] = ev_counts.get(s, 0) + 1
    uncovered = sorted(SOURCE_IDS - set(ev_counts))
    if uncovered:
        errors.append(f"источники без записей: {uncovered}")

    if errors:
        print("AUDIT FAIL — датасет не собран:")
        for err in errors[:40]:
            print("  ✗", err)
        print(f"… итого ошибок: {len(errors)}")
        return 1

    # --------------------------------------------------------------- выход
    techniques = []
    for e in raw_entries:
        redundant = [t for (t, rt, _r) in e.get("rel", [])
                     if rt == "redundant" or rt == "high-risk"
                     if _norm_target(t, e["id"]) != e["id"]]
        # роль: явная в записи → оверрайд носителей → по категории;
        # происхождение: явное в записи → базовый каталог (расширение
        # 2026-12-17: фильтры «носитель» и «историческое против нового» в UI)
        role = e.get("role") or ROLE_OVERRIDES.get(e["id"]) \
            or ROLE_BY_CATEGORY[e["cat"]]
        origin = e.get("origin") or "v2-core"
        techniques.append({
            "id": e["id"],
            "name": e["name"],
            "category": e["cat"],
            "category_name": CAT_NAME[e["cat"]],
            "category_name_ru": CAT_RU[e["cat"]],
            "description": e["desc"],
            "visual_mechanism": e["mech"],
            "prompt_language": e["prompt"],
            "rating_potential": e["pot"],
            "r_plus_confidence": e["conf"],
            "context_dependencies": e["ctx"],
            "visual_requirements": e["req"],
            "failure_modes": e["fail"],
            "readability_risks": e["risk"],
            "layering_risks": e["lay"],
            "compatible_categories": e["compat"],
            "redundant_combinations": redundant,
            "recommended_prompt_fragment": e["frag"],
            "research_evidence": e["ev"],
            "role": role,
            "origin": origin,
            "author_status": "not_reviewed",
            "author_rating": None,
            "author_notes": "",
        })

    relationships = {
        "schema": "rplus-relationships/1",
        "types": list(REL_TYPES),
        "pair_count": len(pairs),
        "pairs": sorted(pairs.values(), key=lambda p: (p["a"], p["b"], p["type"])),
    }

    sources_payload = {
        "schema": "rplus-sources/1",
        "principle": ("Никогда не запрещать тематически уместный визуальный "
                      "элемент лишь за распространённость/узнаваемость "
                      "(вердикт T5-49, 2026-12-13). Повтор управляется "
                      "распределением, ротацией и вариацией — не глобальным "
                      "баном. Негативное ограничение обосновывается "
                      "конкретной продемонстрированной проблемой и по "
                      "возможности локально."),
        "sources": [
            {**s, "entries_supported": ev_counts.get(s["id"], 0)} for s in SOURCES
        ],
    }

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "techniques.json").write_text(
        json.dumps({"schema": "rplus-techniques/1", "count": len(techniques),
                    "techniques": techniques}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    (DATA_DIR / "sources.json").write_text(
        json.dumps(sources_payload, ensure_ascii=False, indent=2),
        encoding="utf-8")
    (DATA_DIR / "relationships.json").write_text(
        json.dumps(relationships, ensure_ascii=False, indent=2),
        encoding="utf-8")

    # --with-deltas (расширение 2026-12-17): применить ВСЕ авторские дельты
    # по порядку дат — полный канонический пайплайн одной командой;
    # отсутствие дельт или падение применения — громкий отказ
    if "--with-deltas" in sys.argv:
        sys.path.insert(0, str(ROOT / "scripts_rplus"))
        import apply_author_delta
        rc = apply_author_delta.main()
        if rc:
            return rc
        print("  авторские дельты применены (--with-deltas)")

    # ---------------------------------------------------------------- аудит
    pot_counts, conf_counts = {}, {}
    for t in techniques:
        pot_counts[t["rating_potential"]] = pot_counts.get(t["rating_potential"], 0) + 1
        conf_counts[t["r_plus_confidence"]] = conf_counts.get(t["r_plus_confidence"], 0) + 1
    rel_type_counts = {}
    for p in pairs.values():
        rel_type_counts[p["type"]] = rel_type_counts.get(p["type"], 0) + 1
    print("AUDIT PASS — датасет собран:")
    print(f"  записей: {len(techniques)} (уникальные ID 001..{n_total:03d})")
    role_counts = {}
    for t in techniques:
        role_counts[t["role"]] = role_counts.get(t["role"], 0) + 1
    origin_counts = {}
    for t in techniques:
        origin_counts[t["origin"]] = origin_counts.get(t["origin"], 0) + 1
    print(f"  роли: {role_counts}")
    print(f"  происхождение: {origin_counts}")
    print(f"  категории: {' · '.join(f'{l}={cat_counts[l]}' for l in CAT_LETTERS)}")
    print(f"  potential: {pot_counts}")
    print(f"  confidence: {conf_counts}")
    print(f"  связи: {len(pairs)} пар · по типам: {rel_type_counts}")
    print(f"  источники: {len(SOURCES)} · покрытие: "
          f"{min(ev_counts.values())}..{max(ev_counts.values())} записей/источник")
    print(f"  нейтральный язык: {len(BANNED_TOKENS)} запрещённых токенов — 0 находок")
    print(f"  файлы: {DATA_DIR}/techniques.json · sources.json · relationships.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

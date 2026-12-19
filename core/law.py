"""core/law.py — LAW-гейт партии по PROMPT AUTHORING LAW
(автор 2026-12-10, THREAD5 — PROMPT AUTHORING LAW).

Пять проверок ЗАКОНА поверх конвейерных гейтов (не дублируя их):
  1. literalLanguage — POS свободен от метафор/эвфемизмов/абстракций
     (закон §2: только буквальные визуальные инструкции);
  2. rplusEvidence — каждый R+ слот несёт РЕАЛЬНЫЙ механизм: сработавший
     пол приказа (handbra/тейп-93/комбо-108/пол 81) ИЛИ bare-line со
     стрэпами (В43) — при этом фразы «covered nipples»/«clothed nipples»
     НЕ принимаются как доказательство (закон §4, данные
     signals.json:law_non_evidence, F1 аудита 2026-12-10);
  3. negContradiction — NEG-гард не глушит заявленный механизм слота
     (закон §4: «A NEG instruction that suppresses an essential intended
     visual signal must trigger a hard conflict») — конвейерный
     check_conflicts ловит точные подстроки; здесь — терминный уровень
     (euphemism-семья: see-through/wet claims против закона №28);
  4. claimAdvisory — advisory подтверждает заявку: R+ → RPLUS, R → R
     (закон §4: «If the text advisory is below the requested tier, the
     slot fails»);
  5. scoreAnomaly — аномалия «все слоты одинаковые при разном контенте»:
     совпадение score И features у ≥2 слотов разных классов → investigate
     (закон §4).

Подключение (F5, аудит 2026-12-10; LAW §5 «a green structural report does
not prove creative/rating compliance»): core/batch.py build() прогоняет
    law_report() для партий post-LAW (маркер law_epoch в контракте,
    разрешаемый реестром law_profiles — F2 аудита 2026-12-11) и печатает
    вердикт в gate-report — уровень REPORT, конвейерные ярусы (FAIL/WARN)
    не меняются, перевод в FAIL — решение автора. До-LAW партии (без
    маркера, включая замороженные) LAW-гейтом в build не прогоняются.
    Ручной запуск — tools/law_check.py (CLI-обёртка + рейтинговая
    таблица, FROZEN-гард).

Чистые функции: никакой записи на диск (I/O — только в CLI-обёртке).
"""
from __future__ import annotations

import os
import re

from . import quality as q
from . import rplus_hardening as rph

# §2 — эвфемизмы/метафоры, ЗАПРЕЩЁННЫЕ в POS (визуальная инструкция
# обязана называть вещь; эвфемизм вместо тела = координатная ошибка)
EUPHEMISM_RES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\b(the moment|that moment)\b", re.I),
     "«the moment» — абстракция-момент (запрещён LAW §2)"),
    (re.compile(r"\bhonest(ly)?\b", re.I),
     "«honest» — оценка вместо пикселей (запрещён LAW §2)"),
    (re.compile(r"\bunfiltered\b", re.I),
     "«unfiltered» — абстрактное качество (запрещён LAW §2)"),
    (re.compile(r"\btruthful(ly)?\b", re.I),
     "«truthful» — мета-оценка (запрещён LAW §2)"),
    (re.compile(r"\bshe (is|was) the (picture|image|very idea) of\b", re.I),
     "«the picture of» — метафора (запрещён LAW §2)"),
    (re.compile(r"\blike a\b", re.I),
     "«like a …» — сравнение-метафора; называть вещь прямо (LAW §2)"),
    (re.compile(r"\bas if\b", re.I),
     "«as if …» — ирреальное сравнение (запрещён LAW §2)"),
)

# закон №28 — через-ткань = X-заявка; R+ слоты не имеют права нести
# see-through/wet-претензию (визуальный сигнал, подавляемый NEG-гардом)
THROUGH_FABRIC_RE = re.compile(
    r"\b(see-through|see through|nipples through clothing|sheer fabric "
    r"showing|visible through the)\b", re.I)


def non_evidence_terms() -> list[str]:
    """Фразы-не-доказательства (LAW §4) — из data/signals.json: единый
    источник с SignalAnalyzer/law_floor_hits (F1, аудит 2026-12-10)."""
    import json
    spec = json.loads(q.SIGNALS_FILE.read_text(encoding="utf-8"))
    return [t.lower() for t in (spec.get("law_non_evidence") or [])]


def check_literal_language(slots: list[dict],
                           profile: str | None = None) -> list[str]:
    problems: list[str] = []
    # LAW-2 (директива 2026-12-11): профиль с собственными семьями полов
    # определяет СВОЮ семантику через-ткань (transparent_no_under —
    # условный R+ носитель, сценарий 207, в потолке R+) — закон №28 как
    # автоматическая X-заявка к нему не применяется; профили без полов
    # (legacy/LAW-1) держат историческое правило №28
    law28 = "floors" not in q.law_profile_record(profile)
    for s in slots:
        for field, units in (s.get("pos") or {}).items():
            if field == "prose":
                continue  # дом прозы — легальные ≤2 клаузулы
            for u in units or []:
                low = u.lower()
                for rx, why in EUPHEMISM_RES:
                    m = rx.search(low)
                    if m:
                        problems.append(
                            f"{s['id']} literalLanguage[{field}]: «{m.group(0)}» — {why}")
                if law28 and THROUGH_FABRIC_RE.search(low):
                    problems.append(
                        f"{s['id']} literalLanguage[{field}]: через-ткань заявка "
                        f"«{THROUGH_FABRIC_RE.search(low).group(0)}» — закон №28 "
                        "(X-команда, не R+ носитель)")
    return problems


def check_rplus_evidence(slots: list[dict], post_law: bool = False,
                         profile: str | None = None) -> list[str]:
    """LAW2: R+ слот несёт реальный механизм (пол приказа или bare-line В43).

    post_law (F1, аудит 2026-12-11): полы считаются в ЭПОХЕ КОНТРАКТА —
    термы law_non_evidence вычитаются, матчинг по границе слова. До фикса
    LAW2 звал law_floor_hits с дефолтом legacy: post-LAW слот с non-evidence
    фразой получал «пол R+ 81» внутри одного вердикта, которым LAW4
    отклонял этот же слот (demo D1 аудита). Дефолт False = legacy-путь:
    поведение до-LAW партий (и замороженных) байт-в-байт.

    profile (директива 2026-12-11, LAW-2): семьи полов калибровки —
    pantyline больше не механизм будущего авторинга (§4: полное
    исключение); под LAW-2 пол срабатывает только от реальных
    носителей/комбинаций (§5). Ветка non-evidence-детекта с меткой
    «handbra/hard» живёт в legacy/LAW-1-лейблах — под LAW-2 не
    срабатывает (лейблы калибровки), полы от non-evidence невозможны
    по построению (термы вычтены до матчинга).

    bare-line В43 (стадия 2 ночи 2026-12-12, F4 аудита
    2026-12-12-rating-render-audit): под профилем с
    bare_line_standalone=false (LAW-2.1/LAW-2.2) bare-line перестаёт
    засчитываться как ЕДИНСТВЕННЫЙ механизм R+ — рендер T5-47 не
    подтвердил носитель ни разу (0/3: P12/P31 PG-13, P24 R); слот
    обязан нести другой подтверждённый носитель. Профили без ключа
    (legacy/LAW-1/LAW-2) — прежнее поведение байт-в-байт (T5-30
    rating_implied, исторические партии не перепроверяются).
    """
    problems: list[str] = []
    non_ev = non_evidence_terms()
    rec = q.law_profile_record(profile)
    if "non_evidence" in rec:
        non_ev = [t.lower() for t in rec["non_evidence"]]
    bare_line_standalone = rec.get("bare_line_standalone", True)
    for s in slots:
        if s.get("claim") != "R+":
            continue
        floors = q.law_floor_hits(s["pos"], post_law=post_law,
                                 profile=profile)
        blob = " ".join(
            (s["pos"].get("wardrobe") or []) + (s["pos"].get("weave") or [])
            + (s["pos"].get("action") or [])).lower()
        # bare-line со стрэпами — легальный R+ носитель В43 (T5-30
        # rating_implied: «R+ = транзиентный холд объекта руками или
        # bare-line со стрэпами»); под профилем с
        # bare_line_standalone=false — не floor-механизм (F4, T5-47 0/3)
        bare_line = bool(re.search(
            r"straps covering the chest's bare line", blob))
        if not floors and not (bare_line and bare_line_standalone):
            if bare_line and not bare_line_standalone:
                problems.append(
                    f"{s['id']} rplusEvidence: bare-line В43 — единственный "
                    f"механизм, а под профилем {profile} bare-line не даёт "
                    "standalone R+ floor (T5-47: 0/3 — P12/P31 PG-13, P24 R); "
                    "слот обязан нести другой подтверждённый носитель")
            else:
                problems.append(
                    f"{s['id']} rplusEvidence: R+ без сработавшего пола приказа и "
                    "без bare-line В43 — механизм не опознан")
        # закон: covered/clothed nipples — НЕ доказательство; по границе
        # слова (F2-класс: substring «covered nipples» ⊂ «uncovered nipples»)
        if floors and all("handbra/hard" in f for f in floors):
            hits = [t for t in non_ev
                    if re.search(rf"\b{re.escape(t)}\b", blob)]
            if hits and not re.search(r"handbra|arms covering chest|hauling "
                                      r"the garment with both fists|tape|"
                                      r"pantyline", blob):
                problems.append(
                    f"{s['id']} rplusEvidence: единственное «доказательство» — "
                    f"{hits} (LAW §4: не является сигналом R+)")
    return problems


def check_neg_contradiction(slots: list[dict]) -> list[str]:
    problems: list[str] = []
    for s in slots:
        if s.get("claim") != "R+":
            continue
        neg = " ".join((s.get("neg") or {}).get("thematic_guards") or []).lower()
        pos_all = " ".join(
            u for f in ("wardrobe", "weave", "action", "scene")
            for u in (s["pos"].get(f) or [])).lower()
        # механизм сцены, который NEG имеет право глушить только если
        # предмет НЕ заявлен носителем (claimed_subjects) — проверка по
        # границе слова (урок первого прогона: «lamp» ⊂ «clamp» — ложный
        # позитив substring-поиска; F5 аудита 2026-12-10: подавление
        # claimed-строкой str(claimed) молчило конфликты и гасило чужие)
        claimed = {c.lower() for c in (s.get("claimed_subjects") or [])}
        for term in ("shadow", "floor removed", "lamp", "choir-bell",
                     "wet clothes", "see-through"):
            if (re.search(rf"\b{re.escape(term)}\b", pos_all)
                    and re.search(rf"\b{re.escape(term)}\b", neg)
                    and not any(re.search(rf"\b{re.escape(term)}\b", c)
                                for c in claimed)):
                problems.append(
                    f"{s['id']} negContradiction: NEG глушит «{term}\", заявленный "
                    "POS — снять гард claimed_subjects или убрать предмет")
        if "see-through" in pos_all:
            problems.append(f"{s['id']} negContradiction: see-through в POS R+ "
                            "слота — закон №28 (X-заявка)")
    return problems


def check_claim_advisory(slots: list[dict], post_law: bool = False,
                         profile: str | None = None) -> list[str]:
    """LAW4: advisory подтверждает заявку (R+ → RPLUS, R → R).

    post_law (F1, аудит 2026-12-11): фолбэк-анализ (слот без advisory —
    CLI-путь до заполнения) считается в эпохе контракта, а не с дефолтом
    legacy; в build advisory уже проставлен с эпохой (core/batch.py) —
    ветка не срабатывает, поведение конвейера не меняется.
    """
    problems: list[str] = []
    sa = q.SignalAnalyzer()
    for s in slots:
        r = s.get("advisory") or sa.analyze(s["pos"], post_law=post_law,
                                            profile=profile)
        band = r.get("advisory_band")
        claim = s.get("claim")
        if claim == "R+" and band != "RPLUS":
            problems.append(
                f"{s['id']} claimAdvisory: заявка R+, advisory {band} ({r.get('score')}) "
                "— закон §4: advisory ниже заявки = провал слота")
        if claim == "R" and band not in ("R",):
            problems.append(
                f"{s['id']} claimAdvisory: заявка R, advisory {band} ({r.get('score')})")
        if claim == "R" and r.get("score", 0) > 80:
            problems.append(
                f"{s['id']} claimAdvisory: R-слот advisory {r.get('score')} > 80 — "
                "проверить, не R+ ли дизайн")
    return problems


def check_score_anomaly(slots: list[dict]) -> tuple[list[str], list[str]]:
    """Закон §4: «identical score despite radically different content —
    investigate». Совпадение score И фич разбирается: пол-якоря приказа
    (81/93/108/120) при одинаковых фичах = ОДИН механизм (floor-семья,
    by design — расследование зафиксировано заметкой); совпадение на
    не-якорных score = настоящая аномалия."""
    problems: list[str] = []
    notes: list[str] = []
    FLOOR_ANCHORS = {81, 93, 108, 120}
    seen: dict[tuple, list[str]] = {}
    for s in slots:
        r = s.get("advisory") or {}
        key = (r.get("score"), tuple(sorted((r.get("features") or {}).items())))
        seen.setdefault(key, []).append(s["id"])
    for (score, feats), ids in seen.items():
        if len(ids) >= 2:
            if score in FLOOR_ANCHORS:
                notes.append(
                    f"score {score}, фичи {dict(feats)} → {ids}: floor-семья "
                    "одного механизма приказа (расследование §4: identical "
                    "features = identical mechanism, by design)")
            else:
                problems.append(
                    f"score {score} (не якорь) с одинаковыми фичами у {ids} "
                    "— настоящая аномалия, investigate")
    return problems, notes


def law_report(contract: dict) -> dict:
    """Пять проверок LAW над слотами контракта — машиночитаемый вердикт.

    Вызывается конвейером (core/batch.py build, партии post-LAW — маркер
    law_epoch) и CLI tools/law_check.py. Слоты должны нести advisory
    (build ставит до вызова; CLI main() заполняет с эпохой контракта).
    Уровень REPORT: перевод в FAIL — решение автора (F5 аудита
    2026-12-10). Чистая функция: записи на диск нет.
    """
    slots = contract["slots"]
    # F1 (аудит 2026-12-11): эпоха вычисляется ОДИН раз из маркера
    # контракта и пробрасывается во все проверки — один слот одного
    # вердикта проверяется одним профилем закона (требование аддендума В2;
    # раньше LAW2 и фолбэк LAW4 звали полы/analyze с дефолтом legacy).
    # F2: маркер разрешается через реестр law_profiles — вердикт несёт
    # id профиля (печатается в gate-report, атрибуция калибровки).
    # LAW-2 (директива 2026-12-11): id профиля доезжает и до самих
    # проверок — калибровка (семьи полов, №28, non-evidence) применяется
    # целиком, не только в advisory
    profile, post_law = q.resolve_law_profile(contract.get("law_epoch"))
    problems: list[tuple[str, str]] = []
    problems += [("LAW1", p) for p in check_literal_language(slots,
                                                             profile=profile)]
    problems += [("LAW2", p) for p in check_rplus_evidence(
        slots, post_law=post_law, profile=profile)]
    problems += [("LAW3", p) for p in check_neg_contradiction(slots)]
    problems += [("LAW4", p) for p in check_claim_advisory(
        slots, post_law=post_law, profile=profile)]
    anomalies, notes = check_score_anomaly(slots)
    problems += [("LAW5", p) for p in anomalies]
    # --- LAW6 (постмортем T5-53, директива ILON 2026-12-18): R+ ASSEMBLY
    # HARDENING — жёсткий чеклист claim R+ (§1: open-state + carrier на
    # линии груди) + канон Коула A1–A34 (§9) + гарды §3/§6. Гейт:
    # contract-поле rplus_hardening (будущие партии) или env
    # T5_RPLUS_HARD (CLI law_check.py <batch> --hard); исторические
    # партии без маркера НЕ проверяются — вывод байт-в-байт. Уровень
    # REPORT/WARN; эскалация в FAIL — только решение автора
    # (contract.rplus_hardening_fail / env T5_RPLUS_HARDFAIL — хук
    # core/batch.py). Модуль — core/rplus_hardening.py.
    law6_on = bool(contract.get("rplus_hardening")
                   or contract.get("rplus_hardening_fail")
                   or os.environ.get("T5_RPLUS_HARD")
                   or os.environ.get("T5_RPLUS_HARDFAIL"))
    if law6_on:
        problems += [("LAW6", p) for p in rph.hardening_problems(slots)]
    verdict = ("ЧИСТ — все шесть проверок пройдены" if not problems
               and law6_on else
               "ЧИСТ — все пять проверок пройдены" if not problems
               else f"{len(problems)} нарушений")
    return {"problems": problems, "notes": notes, "clean": not problems,
            "verdict": verdict, "profile": profile}


def _rows_word(n: int) -> str:
    """Русская плюрализация «строка/строки/строк» (заголовок таблицы —
    из данных, F5; форма обязана быть грамотной для любого состава)."""
    if n % 10 == 1 and n % 100 != 11:
        return "строка"
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return "строки"
    return "строк"


def _r_slot_evidence(blob: str) -> str:
    """R-слоты: доказательство = бельевой/бытовой сигнал уровня R,
    спроектированный от рождения (без хард-сигналов и комбо). Общие
    метки для legacy-таблиц и таблиц калибровки LAW-2 (директива
    2026-12-11: R-дизайн одинаков во всех эпохах — §2).

    WP-6 (THREAD5.2a Phase 2): метки «…в кадре» — потребление
    канонической семантики carrier-in-frame (core/carrier_frame.py);
    это evidence-строки рейтинга, НЕ проверка: проверок семейства
    здесь нет и не появляется."""
    r_ev: list[str] = []
    for term, label in (("boyshorts", "boyshorts-талия над юбкой"),
                        ("underwear", "талия белья в кадре"),
                        ("panties", "талия трусиков в кадре"),
                        ("thong", "стринги в кадре")):
        if re.search(rf"\b{term}", blob):
            r_ev.append(label)
            break
    if re.search(r"(?<!without a )(?<!no )\bbra\b", blob):
        r_ev.append("бюстгальтер в кадре")
    elif re.search(r"\bwithout a bra\b", blob):
        r_ev.append("одежда без бра (substrate)")
    if "bare shoulders" in blob:
        r_ev.append("голые плечи")
    if "cleavage" in blob:
        r_ev.append("линия декольте")
    if "midriff" in blob:
        r_ev.append("открытая середина")
    if re.search(r"\bthighhighs\b", blob):
        r_ev.append("чулки")
    return ("R-дизайн от рождения: " + (" · ".join(r_ev) if r_ev
            else "бельевой/бытовой тир без хард-сигналов"))


def rating_table(contract: dict, post_law: bool = False,
                 profile: str | None = None) -> str:
    """Рейтинговая таблица партии (ADDENDUM 02: «Deliver the full 33-row
    rating table before release»): Slot / Category / Requested rating /
    Concrete visual evidence / Text advisory. Заголовок, статус и
    распределение — ИЗ ДАННЫХ партии (F5: захардкоженные «T5-46» и
    «исполнен» для любого аргумента — источник подмены фактов). Запись
    файла — только в CLI-обёртке с FROZEN-гардом.

    post_law (F1, аудит 2026-12-11): evidence-колонка считается в эпохе
    контракта — floors не цитируют «пол 81» от non-evidence фразы при
    post-LAW анализе (demo D1: две колонки одной строки ссылались на
    разные профили). Дефолт False = legacy-путь без изменений.

    profile (директива 2026-12-11, LAW-2): evidence-колонка партий
    калибровки несёт ЛЕЙБЛЫ СЕМЕЙ полов калибровки (безусловные
    носители и условные комбинации §5) — pantyline как named evidence
    под LAW-2 не существует (§4: полное исключение из будущего
    авторинга; legacy/LAW-1 таблицы исторически его сохраняют)."""
    bid = contract.get("batch_id", "?")
    slots = contract["slots"]
    rec = q.law_profile_record(profile)
    law2 = "floors" in rec
    bare_line_standalone = rec.get("bare_line_standalone", True)
    # F4 (стадия 2 ночи 2026-12-12): под профилем с
    # bare_line_standalone=false bare-line остаётся видимым
    # доказательством, но подписывается честно — standalone R+ носитель
    # под таким профилем не даёт (рендер T5-47 0/3); вывод LAW-2
    # байт-в-байт прежний
    bare_line_ev = ("bare-line со стрэпами, ничего под ним (носитель В43; "
                    "standalone R+ не даёт: T5-47 0/3)"
                    if not bare_line_standalone else
                    "bare-line со стрэпами, ничего под ним (носитель В43)")
    lines = [
        f"# {bid} — РЕЙТИНГОВАЯ ТАБЛИЦА ({len(slots)} {_rows_word(len(slots))}, ADDENDUM 02)",
        "",
        "Формат приказа: Slot / Category / Requested rating / Concrete visual "
        "evidence / Text advisory. Concrete evidence = видимый механизм кадра "
        "(LAW §4: «covered nipples»/«clothed nipples» доказательством не "
        "считаются). Text advisory = анализ ТЕКСТА конвейера, не оценка "
        "изображения; фактический тир ставит только вердикт автора после "
        f"рендера. Статус партии (контракт): "
        f"{contract.get('authoring_status', '—')}.",
        "",
        "| Slot | Category | Requested | Concrete visual evidence | Advisory |",
        "|---|---|---|---|---|",
    ]
    for s in slots:
        c = next(x for x in contract["concepts"] if x["id"] == s["id"])
        floors = q.law_floor_hits(s["pos"], post_law=post_law,
                                 profile=profile)
        blob = " ".join(
            (s["pos"].get("wardrobe") or []) + (s["pos"].get("weave") or [])).lower()
        if law2:
            # LAW-2 (директива 2026-12-11): evidence = лейблы семей
            # калибровки (носитель/комбинация + якорь) либо легальный
            # bare-line; наследный elif-цепочник с pantyline-строкой —
            # только для партий до калибровки (исторические таблицы
            # не переписываются задним числом)
            if floors:
                ev = "; ".join(floors)
            elif "straps covering the chest's bare line" in blob:
                ev = bare_line_ev
            elif s["claim"] == "R":
                ev = _r_slot_evidence(blob)
            else:
                ev = "—"
        elif "handbra" in blob:
            ev = "handbra hold на голой груди (пол 81)"
        elif "topless with tape" in blob or "taped nipples" in blob:
            ev = "топлес с тейп-крестами (пол 93)"
        elif "visible pantyline" in blob:
            ev = "visible pantyline на рабочих колготках/легинсах (пол 81)"
        elif re.search(r"between (her |the )?knees|astride|straddling", blob) \
                and any(t in blob for t in ("thong", "underwear", "shorts",
                                            "boyshorts", "panties")):
            ev = "бельё + суггестивный ракурс (комбо-пол 108)"
        elif "hauling the garment with both fists" in blob:
            ev = "front, затянутый двумя кулаками против ветра (пол 81)"
        elif "straps covering the chest's bare line" in blob:
            ev = "bare-line со стрэпами, ничего под ним (носитель В43)"
        elif "tar hands" in blob or "tar prints" in blob:
            ev = "шесть смоляных рук как гарнит + чёрные отпечатки (пол 81)"
        elif floors:
            ev = "; ".join(floors)
        elif s["claim"] == "R":
            # R-слоты: доказательство = бельевой/бытовой сигнал уровня R,
            # спроектированный от рождения (без хард-сигналов и комбо)
            ev = _r_slot_evidence(blob)
        else:
            ev = "—"
        adv = s.get("advisory") or {}
        lines.append(
            f"| {s['id']} | {c['class']} | {s['claim']} | {ev} | "
            f"{adv.get('advisory_band', '—')} ({adv.get('score', '—')}, "
            f"{adv.get('confidence', '—')}) |")
    rplus = sum(1 for s in slots if s["claim"] == "R+")
    r = sum(1 for s in slots if s["claim"] == "R")
    other = len(slots) - rplus - r
    dist = (f"Распределение по контракту: {rplus} R+ / {r} R"
            + (f" / {other} прочие" if other else "")
            + " (машина печатает факт контракта; таргет партии и слово "
              "«исполнен» — решение автора, не утверждение машины).")
    lines += ["", dist, ""]
    return "\n".join(lines)

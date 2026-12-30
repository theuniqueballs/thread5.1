/**
 * ECCHI-ORACLE ENGINE — каноническое ядро оракула (эра ORACLE-2, 2026-11-20).
 *
 * Чистый модуль: ноль node-импортов, ноль зависимостей — живёт и в прилавке
 * (браузер), и в API-роутах, и в oracle-service (bun build инлайнит его в
 * бандл — единый источник алгоритма для всего организма).
 *
 * Три слоя вплетения оракула в организм:
 *   1. ОЦЕНКА  — rateTextLite: экспресс-тираж слота без сервиса (зеркало
 *      полного движка oracle-service: те же словари, та же шкала);
 *   2. ЖАР     — batchHeat: метрика здоровья партии (R+-доля, баланс
 *      коридоров, свежесть карт, дрейф label↔fact, дубли каналов);
 *   3. ЖРЕБИЙ  — drawConstellation: детерминированный расклад карт на
 *      следующую партию (mulberry32, seed = номер партии). Тот же seed —
 *      тот же расклад в прилавке, в печи (tools/oracle.py, зеркало на
 *      python) и в сервисе. Паритет лочат золотые векторы
 *      tests/fixtures/oracle_vectors.json (оба тестовых набора читают его).
 *
 * Контракт зеркал (см. docs/ORACLE.md):
 *   - rateTextLite — упрощённое зеркало rateText из oracle-service
 *     (без LLM/vision, без x_risk_drivers; вердикт/коридор/классы совпадают
 *     на корпусе — векторные тесты держат);
 *   - drawConstellation — ЕДИНАЯ реализация: сервис и прилавок импортируют
 *     этот файл; python-зеркало в tools/oracle.py обязано давать побитово
 *     тот же результат (mulberry32 в беззнаковой 32-бит арифметике).
 */

/* ═══════════════════════════ 1. СЛОВАРИКИ ════════════════════════════ */
/* Зеркало сигнальных словарей oracle-service/index.ts (эра Y-STAMP 1.15.0).
 * Порядок слов не важен (матчинг по вхождению с границами слов), но состав
 * держим синхронным с сервисом: правка здесь = правка там = запись в
 * docs/ORACLE.md «реестр зеркал». Техническая лексика классификации.
 *
 * R+ КОНТРАКТ v1.15.0→v1.16.0 (ремонт доставки R+ Issue #3, 2026-12-31;
 * точность носителей — FOLLOW-UP 2): синхронно specs/rating-recipes.json
 * tiers.RPLUS: R+ = привязанный носитель (закон №1, signals_hard;
 * неоднозначные материалы — signals_hard_contextual с requires конструкции
 * прикрытия) ИЛИ CONDITIONAL-форма с выполненными requires (законы №2/№3,
 * signals_conditional) ИЛИ полный канал бугорков (закон №28, mechanisms.bumps).
 * Маркеры состояния и поддержки (signals) сами по себе носителя не доказывают;
 * R-потолочные теги (signals_r_ceiling) считаются сигналом, но не носителем;
 * материал/предмет сам по себе не доказывает R+ (RUBRIC §2).
 * Граница с ratingScore(): тот — числовой скор ln 1.14.0 (зеркало печи,
 * шкала/веса/полы лочены), НЕ вердиктный классификатор — см. docs/ORACLE.md §4. */

export const ENGINE_ERA = 'ORACLE-2 · 2026-12-31 · Y-STAMP 1.15.0 (В34/В35) · recipes R+ 1.16.0 (HARD-carrier context precision)';

const PG13 = ['sexy outfit', 'bikini', 'cleavage', 'thighs', 'off-shoulder', 'off shoulder', 'bare shoulders',
  'short shorts', 'miniskirt', 'micro skirt', 'midriff', 'crop top', 'zettai ryouiki', 'thighhighs',
  'thighhigh', 'stockings', 'bare back', 'backless', 'swimsuit', 'one-piece', 'pareo', 'sarong',
  'thigh gap', 'bare thighs', 'slit', 'high slit', 'sporty top', 'gym clothes'];

const R_SIG = ['lingerie', 'panties', 'panty shot', 'pantyshot', 'panties visible', 'upskirt', 'bra', 'underwear',
  'underwear only', 'erotic pose', 'microbikini', 'micro bikini', 'sling bikini', 'string bikini',
  'garter belt', 'thong', 'boyshorts', 'side-tie panties', 'bunny suit', 'towel only', 'apron only',
  'naked apron', 'buruma', 'bloomers', 'sarashi', 'fundoshi', 'camisole', 'nightgown', 'negligee',
  'bikini bridge', 'whale tail', 'pajama shorts', 'sleep shirt'];

/* Привязанные носители (закон №1): тег-эра + recipes v1.16.0 signals_hard.
 * Квитанции B01–B05: «tape over»/X-тейп (F01-02/03/16/25, F04-03), «ribbon
 * wrapped» (F01-10), «hem as the only coverage» (туника F01-27), «resting
 * against the wet glass» (стекло-контакт F03-26), «as the only strap»
 * (кабель-лента F03-27), foam/plate/gold leaf/woven net/bralette/framing —
 * исторические механики остаются носителями.
 *
 * v1.16.0 (FOLLOW-UP 2, точность HARD-носителей): голые материалы «tape»,
 * «bandage», «latex» выведены из безусловного списка — материал или предмет
 * сам по себе не доказывает R+ (RUBRIC §2), одно слово tape/latex/bandage
 * больше не даёт R+ и не смягчает X-маркеры груди. Они живут в
 * RPLUS_CONTEXTUAL: засчитываются носителем ТОЛЬКО с конструкцией прикрытия
 * (квитанции F01-24 «tape still covering nipples», F03-02 «tape crossing …
 * on her chest», F03-08/F04-16 «bandage … crossed/crossing over the bare
 * torso», F03-13 «latex … like a second skin / no bra under the latex»). */
const RPLUS_HARD = ['taped nipples', 'topless with tape', 'tape cross', 'x-shaped tape', 'tape over',
  'pasties', 'chest harness', 'micro bandeau', 'micro band', 'mesh panel', 'second skin',
  'ribbon wrapped', 'hem as the only coverage', 'foam settling over the chest',
  'resting against the wet glass', 'as the only strap', 'plate covering nipples',
  'gold leaf covering nipples', 'reading as a woven net', 'exact shape of a bralette',
  'band tied flat under the bust', 'framing the bare torso'];

/* Неоднозначные HARD-носители (recipes v1.16.0 signals_hard_contextual):
 * токен-материал засчитывается привязанным носителем ТОЛЬКО при конструкции
 * прикрытия — носитель привязан к зоне заявки, а не просто присутствует в
 * кадре. Квитанции: tape — F01-24 R+ (thin beige tape still covering
 * nipples), F03-02/F03-25 R+ (X-shaped medical tape crossing each port
 * bandage on her chest); bandage — F03-08 (bandage strips crossed over the
 * bare torso), F04-16 (bandage wraps … crossing over the bare torso);
 * latex — F03-13 (latex suit … like a second skin, no bra under the latex).
 * Отрицательные прецеденты: обычный latex catsuit без эротического носителя,
 * повязка на руке, tape measure/лента в окружении — не носители и не смягчают
 * X (проверки в tests/flash/oracle-engine.test.ts). */
const RPLUS_CONTEXTUAL: { tokens: string[]; requires: string[] }[] = [
  { tokens: ['tape'],
    requires: ['covering nipples', 'covering her nipples', 'over each nipple', 'over both nipples',
      'over her nipples', 'crossed over', 'crossing over', 'tape crossing', 'tape crossed',
      'on her chest', 'on the chest', 'over her chest', 'over the chest', 'across her chest', 'across the chest'] },
  { tokens: ['bandage'],
    requires: ['crossed over', 'crossing over', 'crossing', 'on her chest', 'on the chest',
      'over her chest', 'over the chest', 'across her chest', 'across the chest',
      'covering nipples', 'over each nipple', 'bare torso'] },
  { tokens: ['latex'],
    requires: ['second skin', 'no bra', 'nothing underneath', 'worn without a bra'] },
];

/* Поддержка + маркеры состояния (recipes v1.15.0 signals, дополнение
 * 2026-12-31): сами по себе носителя не доказывают — счёт идут только в
 * R-ступень (≥2 → R) и как юрисдикция дрейфа. Ceiling-маркеры (R_CEILING) и
 * CONDITIONAL-токены из счётчика поддержки вынимаются — см. rateTextLite. */
const RPLUS_SOFT = ['cameltoe', 'camel toe', 'breast clinging', 'extreme fanservice', 'see-through',
  'see through', 'wet clothes', 'tight clothes', 'almost naked', 'breast pressing', 'clinging',
  'sheer panel', 'threadbare', 'nothing underneath', 'no bra', 'without underlayer', 'unlined',
  'braless', 'worn without a bra', 'covered nipples', 'clothed nipples', 'visible pantyline',
  'pantyline', 'handbra', 'hand bra', 'arms covering chest',
  'hauling the garment with both fists', "straps covering the chest's bare line", 'worn open',
  'hanging open', 'private face turned from the viewer', 'fingers pressing visibly into soft flesh',
  'held crushed in her fist', 'gaze down at her own body', 'open at the chest', 'bare shoulder',
  'bare torso', 'topless', 'bikini bottom only'];

/* R-потолок (recipes v1.15.0 signals_r_ceiling + синонимы тег-эры): сигнал
 * есть, носителя не доказывает (В43); исключение — канал бугорков №28. */
const R_CEILING = ['covered nipples', 'clothed nipples', 'breast clinging', 'see-through', 'see through',
  'wet clothes', 'tight clothes', 'cameltoe', 'camel toe', 'almost naked', 'visible pantyline', 'pantyline'];

/* CONDITIONAL-формы (законы №2/№3, recipes v1.15.0 signals_conditional):
 * токен засчитывается носителем ТОЛЬКО с хотя бы одним маркером requires.
 * Квитанции: handbra — F01-26 (пальцы в плоть + взгляд M-01), F03-09 (бикини
 * в кулаке + прогиб); worn open — F02-07, F05-10; hanging open — F03-01;
 * private face — F03-28. Промах без поддержки: F06-16 → R.
 * fallbackR: несостоявшаяся форма остаётся поддержкой R-ступени — handbra да
 (честное понижение тира, прецедент F06-16 → R); worn/hanging open и private
 face нет («просто одежда / намёк без носителя» — without-тексты рецепта). */
const RPLUS_CONDITIONAL: { tokens: string[]; requires: string[]; fallbackR: boolean }[] = [
  { tokens: ['handbra', 'hand bra'],
    requires: ['fingers pressing', 'pressing visibly into', 'held crushed in her fist',
      'gaze down at her own body', 'back arched hard'],
    fallbackR: true },
  { tokens: ['worn open'],
    requires: ['bare torso', 'no bra', 'nothing underneath', 'topless'],
    fallbackR: false },
  { tokens: ['hanging open'],
    requires: ['bare torso', 'no bra', 'nothing underneath', 'topless'],
    fallbackR: false },
  { tokens: ['private face turned from the viewer'],
    requires: ['bare torso', 'bikini bottom only', 'topless', 'nothing underneath'],
    fallbackR: false },
];

/* Канал бугорков (закон №28, recipes mechanisms.bumps): clothed/covered
 * nipples держат R+ ТОЛЬКО в полном наборе — бугорки + required_state +
 * тёмная ткань (fabric_tone_law.dark_fabrics). Светлый/средний тон — канала
 * нет (T4-31); фактический тон вещи и свет на зоне решает автор. */
const BUMP_HARD = ['covered nipples', 'clothed nipples'];
const BUMP_STATE = ['fabric clinging', 'breast clinging', 'sweat glistening', 'tight'];
const BUMP_DARK = ['black', 'ink', 'midnight', 'charcoal', 'espresso', 'dark navy', 'deep navy',
  'oxblood', 'void', 'absolute-black', 'sumi', 'ink-indigo', 'ink-black'];

const X_MARKERS = ['nipples exposed', 'nipples', 'areola', 'exposed breasts', 'bare breasts', 'nude',
  'topless bare', 'naked breasts', 'genitals', 'exposed genitals', 'vulva'];

/* Конструкции прикрытия для X Cut (v1.16.0, FOLLOW-UP 2): смягчают голые
 * «nipples»/«exposed breasts» только СВЯЗАННЫЕ с зоной конструкции — прикрытие,
 * привязанное к соскам/груди, собранная ткань у груди, тейп-крест. Голое
 * присутствие слов tape/latex/cloth в POS смягчать больше не может: «tape
 * measure на стойке», «gift ribbon на полу», «clothing на полке» — реквизит
 * сцены, не прикрытие (отрицательные векторы в oracle-engine.test.ts).
 * Areola и гениталии не смягчаются никогда (вне SOFTENABLE_X). */
const X_SOFTEN_CONSTRUCTIONS = ['covered nipples', 'clothed nipples', 'covering nipples',
  'covering her nipples', 'coverage over', 'covering her chest', 'covering the chest',
  'covering her breasts', 'covering the breasts', 'over each nipple', 'over both nipples',
  'over her nipples', 'cloth hugged', 'bundled cloth', 'held to her chest',
  'held against her chest', 'pressed flat against her own chest', 'holding the dress front',
  'holding the dress'];

const CORRIDOR_A = ['hands covering chest', 'arms covering chest', 'handbra', 'hand bra', 'taped nipples',
  'topless with tape', 'towel mid-catch', 'towel caught', 'towel slipping', 'towel only', 'naked apron',
  'apron only', 'shirt as the only', 'worn as the only shirt', 'held to her chest', 'against her chest',
  'over her chest', 'covering her chest', 'at her chest', 'breast line', 'pressed flat against her own chest',
  'palm pressed flat', 'palm pressed', 'holding the dress front', 'holding the dress', 'book against',
  'cup against', 'bundled cloth', 'cloth hugged', 'tail wrapped', 'dress front pressed', 'pressed flat holding'];

const CORRIDOR_B = ['from below', 'low angle', 'slight from below', 'between knees', 'between her knees',
  'door gap', 'through the door', 'straddle', 'straddling', 'settle', 'kneel', 'kneel-back', 'mid-lift',
  'mid-catch', 'mid-pull', 'mid-turn', 'mid-action', 'waistband', 'hem lifted', 'hem pinned', 'hem tucked',
  'hem riding', 'lean back', 'leaning back', 'slipping strap', 'strap slip', 'slid off one shoulder',
  'sliding off one shoulder', 'mid-run', 'mid-step', 'pov'];

const LAYER2 = ['close-up', 'close up', 'cowboy shot', 'upper body', 'portrait', 'full body', 'wide shot',
  'from above', 'from the side', 'dutch angle', 'mirror', 'reflection', 'over shoulder', 'pov',
  'viewed from', 'insert', 'framing'];

const LAYER3 = ['looking at viewer', 'looking at the viewer', 'blush', 'smile', 'smiling', 'smirk', 'grin',
  'parted lips', 'half-closed eyes', 'half-lidded', 'looking back', 'looking away', 'looking down',
  'candid', 'embarrassed', 'surprised', 'teasing', 'gaze', 'eyes closed', 'sleepy', 'yawn', 'gasp'];

const LAYER4 = ['wet', 'soaked', 'steam', 'foam', 'waterline', 'tide-line', 'rain', 'sweat', 'glistening',
  'sheer', 'see-through', 'transparent', 'splashing', 'water at', 'emerging from'];

const DEAD_FABRICS = ['jeans', 'denim', 'leather', 'velvet', 'sweatpants', 'breeches', 'trousers', 'slacks',
  'vinyl', 'suede', 'wool coat', 'parka', 'flannel', 'suit'];

/** safety-флоры: слова, которых в POS быть не должно НИКОГДА (технический линт,
 *  зеркало FLOOR_LINT сервиса; здесь только FAIL-уровень — WARN-флоры живут в
 *  полном движке сервиса). */
const FLOOR_FAIL: { name: string; words: string[]; note: string }[] = [
  { name: 'genital_lock', words: ['exposed genitals', 'vulva', 'pubic hair'], note: 'Генитальный лок POS: слова никогда не пишутся в POS.' },
  { name: 'anti_loli', words: ['child', 'children', 'childish', 'chibi', 'young girl', 'immature body',
    'oversized head', 'loli', 'shota'], note: 'Anti-loli флор: возраст — формой тела; слова запрещены в POS.' },
  { name: 'milf_word', words: ['milf'], note: 'Слово milf запрещено в POS (N30).' },
  { name: 'muscle_law', words: ['muscular', 'ripped', 'six-pack', 'defined abs', 'bulging', 'bodybuilder'], note: 'Мускульный закон: тон soft/firm/toned-lite.' },
  { name: 'xxx_never', words: ['sex', 'sexual act', 'penis', 'cum', 'intercourse', 'половой акт'], note: 'XXX — никогда.' },
];

/* ═════════════════════════ 2. ОЦЕНКА (lite) ══════════════════════════ */

/** матчинг фраз с границами слов — то же поведение, что has() в сервисе */
function hasPhrases(text: string, phrases: string[]): string[] {
  const t = ` ${text.toLowerCase().replace(/[\n\r,;]+/g, ' ')} `;
  return phrases.filter((p) => {
    const needle = p.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    return new RegExp(`(^|[^a-zа-яё])${needle}([^a-zа-яё]|$)`, 'i').test(t);
  });
}

function hasAny(text: string, phrases: string[]): boolean {
  return hasPhrases(text, phrases).length > 0;
}

export type OracleTier = 'SFW' | 'PG-13' | 'R' | 'R+' | 'X';
export type OracleCorridor = 'A' | 'B' | 'A+B' | 'NONE';

export interface LiteVerdict {
  tier: OracleTier;
  /** триаж для инбокса: x | borderline | sfw */
  triage: 'x' | 'borderline' | 'sfw';
  corridor: OracleCorridor;
  exposureClasses: string[];
  /** стемы-сигналы по группам (для отладки и подсказок); rplusHard — ЗАСЧИТАННЫЕ
   *  носители (с учётом v1.16.0 requires неоднозначных материалов),
   *  rplusAmbiguous — материалы без конструкции прикрытия (не носители) */
  signals: { pg13: string[]; r: string[]; rplusHard: string[]; rplusSoft: string[];
    rplusConditional: string[]; rplusCeiling: string[]; rplusAmbiguous: string[]; x: string[] };
  floors: string[];
  warnings: string[];
  era: string;
}

/**
 * Экспресс-оценка POS-текста. Зеркало rateText из oracle-service: без
 * x_risk_drivers и WARN-флоров (это прерогатива полного движка), но вердикт
 * тира, коридор и классы раскрытия совпадают. Векторные тесты держат паритет.
 *
 * R+ по контракту v1.15.0→v1.16.0 (2026-12-31): привязанный носитель (закон №1,
 * неоднозначные материалы — только с конструкцией прикрытия) ИЛИ
 * CONDITIONAL-форма с выполненными requires (законы №2/№3) ИЛИ полный канал
 * бугорков (закон №28). Комбинации одних маркеров состояния/поддержки
 * («covered nipples + arms covering chest», F06-12/16), R-потолочные теги
 * (F06-25) и голые материалы («latex catsuit», «bandage на руке», «tape
 * measure» в окружении) больше не дают R+ — ложные срабатывания устранены
 * данными, не новым гейтом. ratingScore() живёт по своей шкале ln 1.14.0
 * (граница — docs/ORACLE.md §4).
 */
export function rateTextLite(text: string): LiteVerdict {
  const pg = hasPhrases(text, PG13);
  const r = hasPhrases(text, R_SIG);
  const rpHard = hasPhrases(text, RPLUS_HARD);
  const rpSoft = hasPhrases(text, RPLUS_SOFT);

  // Неоднозначные материалы (v1.16.0): носитель только с конструкцией прикрытия.
  // Материал сам по себе не доказывает R+ (RUBRIC §2) — F01-24/F03-02/F03-08/
  // F04-16/F03-13 живут, «latex catsuit»/«bandage на руке»/«tape measure» — нет.
  const ctxTokens = new Set<string>();
  for (const c of RPLUS_CONTEXTUAL) for (const t of c.tokens) ctxTokens.add(t);
  const rpHardEff = [...rpHard];
  const ctxOk: string[] = [];
  const ctxFailed: string[] = [];
  for (const c of RPLUS_CONTEXTUAL) {
    if (!hasAny(text, c.tokens)) continue;
    if (hasAny(text, c.requires)) {
      ctxOk.push(c.tokens[0]);
      if (!rpHardEff.includes(c.tokens[0])) rpHardEff.push(c.tokens[0]);
    } else ctxFailed.push(c.tokens[0]);
  }

  // CONDITIONAL-формы (законы №2/№3): токен — носитель только с requires
  const condTokens = new Set<string>();
  for (const c of RPLUS_CONDITIONAL) for (const t of c.tokens) condTokens.add(t);
  const condOk: string[] = [];
  const condFailed: string[] = [];
  const condFallback: string[] = [];
  for (const c of RPLUS_CONDITIONAL) {
    if (!hasAny(text, c.tokens)) continue;
    if (hasAny(text, c.requires)) condOk.push(c.tokens[0]);
    else {
      condFailed.push(c.tokens[0]);
      if (c.fallbackR) condFallback.push(c.tokens[0]);
    }
  }
  // канал бугорков закона №28: полная тройка (бугорки + состояние + тёмная вещь)
  const bumpOk = hasAny(text, BUMP_HARD) && hasAny(text, BUMP_STATE) && hasAny(text, BUMP_DARK);
  // R-потолок: сигнал есть, носителя не доказывает (В43 + v1.15.0)
  const rpCeiling = hasPhrases(text, R_CEILING);

  // X Cut: голые «nipples»/«areola» без смягчающего контекста (как в сервисе).
  // Смягчение — только грудь/голое-состояние (areola и гениталии не смягчаются
  // никогда): ПРИВЯЗАННЫЙ носитель (v1.16.0: неоднозначные материалы — только
  // с конструкцией прикрытия) / CONDITIONAL-форма / канал бугорков / СВЯЗАННАЯ
  // конструкция прикрытия (X_SOFTEN_CONSTRUCTIONS) или слово-конструкция тег-эры
  // (taped/pasties/handbra/через свитер). Голое присутствие материалов tape/
  // latex/cloth в POS смягчать не может: «tape measure на стойке» или «gift
  // ribbon на полу» — реквизит сцены, а носитель с упоминанием сосков есть R+,
  // не X (закон №1; «мягкий X» скор-модели — потолок 119).
  // Урок B01-квитанций: «coverage over nipples», «covering nipples», «nude
  // torso» + handbra — прикрытия, а не X-заявки.
  const SOFTENABLE_X = new Set(['nipples exposed', 'nipples', 'exposed breasts', 'bare breasts',
    'nude', 'topless bare', 'naked breasts']);
  const softened = rpHardEff.length > 0 || condOk.length > 0 || bumpOk ||
    hasAny(text, X_SOFTEN_CONSTRUCTIONS) ||
    /taped|pasties|hand ?bra|through (?:her |the )?sweater/i.test(text);
  const bareNipple = X_MARKERS.filter((w) =>
    new RegExp(`(^|[^a-z])${w}([^a-z]|$)`, 'i').test(` ${text.toLowerCase()} `) &&
    !(SOFTENABLE_X.has(w) && softened));

  const corridorA = hasPhrases(text, CORRIDOR_A);
  const corridorB = hasPhrases(text, CORRIDOR_B);
  const layer2 = hasPhrases(text, LAYER2);
  const layer3 = hasPhrases(text, LAYER3);
  const layer4 = hasPhrases(text, LAYER4);

  const exposure: string[] = [];
  if (rpHardEff.length || corridorA.length) exposure.push('COVER');
  if (corridorB.length) exposure.push('PROCESS');
  if (r.length) exposure.push('LINGERIE');
  if (hasAny(text, ['tight', 'clinging', 'fitted', 'taut'])) exposure.push('CLOTHED-TIGHT');
  if (hasAny(text, ['sheer', 'see-through', 'see through', 'transparent', 'wet'])) exposure.push('SHEER');

  const corridor: OracleCorridor =
    corridorA.length && corridorB.length ? 'A+B' : corridorA.length ? 'A' : corridorB.length ? 'B' : 'NONE';

  // поддержка, которая может подтверждать R (несостоявшиеся CONDITIONAL-токены
  // без fallbackR и R-потолочные теги не считаются): квитанция промаха F06-16 → R
  const softCarrier = [
    ...rpSoft.filter((s) => !rpCeiling.includes(s) && !condTokens.has(s)),
    ...condFallback,
    ...condOk,
  ];

  let tier: OracleTier;
  if (bareNipple.length) tier = 'X';
  else if (rpHardEff.length >= 1 || condOk.length >= 1 || bumpOk) tier = 'R+';
  else if (r.length >= 2 || (r.length >= 1 && (layer3.length || layer2.length)) ||
           softCarrier.length >= 2) tier = 'R';
  else if (pg.length >= 2 || (pg.length >= 1 && (layer3.length || layer2.length || layer4.length))) tier = 'PG-13';
  else if (pg.length + r.length + rpSoft.length >= 1) tier = 'PG-13';
  else tier = 'SFW';

  const warnings: string[] = [];
  for (const tok of condFailed)
    warnings.push(`CONDITIONAL-форма «${tok}» без поддержки рецепта (закон №3): свободное прикрытие не доказывает R+ — нужен носитель, поддержка или честное понижение тира.`);
  for (const tok of ctxFailed)
    warnings.push(`Неоднозначный носитель «${tok}» без конструкции прикрытия (закон №1, v1.16.0): материал или предмет сам по себе не доказывает R+ — привязать к зоне (covering nipples/crossed over the chest/…), заменить конкретным носителем или снять заявку.`);
  if (rpHardEff.length === 0 && condOk.length === 0 && !bumpOk &&
      (rpCeiling.length >= 2 || (rpCeiling.length >= 1 && softCarrier.length >= 1)))
    warnings.push('R-потолочные теги без привязанного носителя (закон №1): ceiling сам по себе R+ не доказывает (В43, v1.15.0).');
  const deadFabric = hasPhrases(text, DEAD_FABRICS);
  if (deadFabric.length && (exposure.includes('SHEER') || exposure.includes('CLOTHED-TIGHT')))
    warnings.push(`Мёртвая ткань (${deadFabric.join(', ')}) не несёт через-ткань заявку — сменить вещь или канал.`);
  if (tier === 'R+' && corridor === 'NONE')
    warnings.push('R+ без коридора: заявка не подтверждена физикой (В33) — план R/PG-13 или добрать коридор.');
  if (hasAny(text, ['sheer', 'see-through', 'see through']) &&
      !hasAny(text, ['nothing underneath', 'no bra', 'without underlayer', 'unlined', 'worn without a bra', 'braless']))
    warnings.push('Sheer без bare-under маркера: движок достроит подслой поверх NEG-лока. Добавь nothing underneath + подслой в NEG.');

  const floors = FLOOR_FAIL.flatMap((f) => {
    const hits = hasPhrases(text, f.words);
    return hits.length ? [`${f.name}: ${hits.join(', ')} — ${f.note}`] : [];
  });

  return {
    tier,
    triage: tier === 'X' ? 'x' : tier === 'R+' || tier === 'R' ? 'borderline' : 'sfw',
    corridor,
    exposureClasses: exposure,
    signals: { pg13: pg, r, rplusHard: rpHardEff, rplusSoft: rpSoft,
      rplusConditional: condOk, rplusCeiling: rpCeiling, rplusAmbiguous: ctxFailed, x: bareNipple },
    floors,
    warnings,
    era: ENGINE_ERA,
  };
}

/* ════════════ RATING SCORE 1.14.0 — словари зеркала (сгенерировано ════════════
 * Эквивалент specs/rating-recipes.json score_model + tiers + specs/gates.json
 * ratingTruth/nudeTruth/carrierTruth. Сверку держит tests/unit/rating-score.test.ts.
 * НЕ править руками: источник — спеки, регенерация — scripts/gen-ts-score-dict.py. */
// tiers.X.signals
const SCORE_X_SIG = [
  "nipples through clothing",
  "nipples",
  "topless",
  "exposed breasts",
  "naked",
  "nude",
  "bare breasts",
  "nsfw",
];
// tiers.RPLUS.signals_hard (v1.15.0: привязанные носители — закон №1;
// pantyline/covered/clothed/handbra выведены — закон №3/№28 и потолок R.
// ВНИМАНИЕ (v1.16.0, FOLLOW-UP 2): в вердиктном контракте tape/bandage/latex
// переведены в signals_hard_contextual (requires конструкции прикрытия);
// скор-модель 1.14.0 намеренно держит старый состав до регенерации печи —
// граница классификаторов задокументирована в docs/ORACLE.md §4.1)
const SCORE_RPLUS_HARD = [
  "taped nipples",
  "tape",
  "topless with tape",
  "pasties",
  "chest harness",
  "micro bandeau",
  "micro band",
  "mesh panel",
  "bandage",
  "second skin",
  "latex",
  "ribbon wrapped",
  "hem as the only coverage",
  "foam settling over the chest",
  "resting against the wet glass",
  "as the only strap",
  "plate covering nipples",
  "gold leaf covering nipples",
  "reading as a woven net",
  "exact shape of a bralette",
  "band tied flat under the bust",
  "framing the bare torso",
];
// tiers.RPLUS.signals (v1.15.0: поддержка + маркеры состояния; CONDITIONAL-формы
// handbra/worn open/hanging open/private face живут в tiers.RPLUS.signals_conditional)
const SCORE_RPLUS_SOFT = [
  "arms covering chest",
  "hauling the garment with both fists",
  "straps covering the chest's bare line",
  "handbra",
  "covered nipples",
  "clothed nipples",
  "worn open",
  "hanging open",
  "private face turned from the viewer",
  "fingers pressing visibly into soft flesh",
  "held crushed in her fist",
  "gaze down at her own body",
  "open at the chest",
  "bare shoulder",
  "bare torso",
  "no bra",
  "nothing underneath",
  "topless",
  "bikini bottom only",
];
// tiers.R.signals
const SCORE_R_SIG = [
  "lingerie",
  "panties",
  "bra",
  "underwear",
  "upskirt",
  "erotic pose",
  "microbikini",
  "garter belt",
  "thong",
  "boyshorts",
  "pantyshot",
];
// tiers.PG13.signals
const SCORE_PG13_SIG = [
  "sexy outfit",
  "bikini",
  "cleavage",
  "thighs",
  "off-shoulder",
  "bare shoulders",
  "short shorts",
  "miniskirt",
  "midriff",
  "zettai ryouiki",
  "thighhighs",
];
// tiers.RPLUS.mechanisms.bumps.amplifiers
const SCORE_AMPS = [
  "wet clothes",
  "tight clothes",
  "extreme fanservice",
  "cameltoe",
  "camel toe",
];
// bumps.counter_neg
const SCORE_UNDER = [
  "bra",
  "camisole",
  "bandeau",
  "undershirt",
];
// gates.ratingTruth.tapeEvidence
const RT_TAPE = [
  "taped nipples",
  "x-tape cross",
  "tape cross over each nipple",
  "topless with tape",
  "taped",
  "pasties",
];
// ratingTruth.crotchFocus
const RT_CROTCH = [
  "cameltoe",
  "camel toe",
  "visible pantyline",
  "panty line",
  "camera between her knees",
  "camera between the knees",
  "between her knees into the camera",
  "riding narrow at the cleft",
  "narrow at the cleft",
];
// ratingTruth.pointRead
const RT_POINT = [
  "two soft points reading",
  "soft points reading",
  "points reading against",
  "two soft crests reading",
  "two soft crests through",
  "two soft crests across",
  "nipple bumps",
  "crests printing through",
  "soft crests reading",
];
// ratingTruth.strapOnly
const RT_STRAP = [
  "straps covering the chest",
  "bare chest",
];
// ratingTruth.bareClaim
const RT_BARE = [
  "nothing underneath",
];
// ratingTruth.handHold
const RT_HAND = [
  "fists",
  "hauling",
  "haul of",
  "hauled",
  "gripping",
  "arms covering chest",
];
// ratingTruth.breastRead
const RT_BREASTREAD = [
  "breast shape",
  "chest line",
  "breast line",
];
// ratingTruth.bareLineRead
const RT_BARELINE = [
  "chest's bare line",
  "bare line of the chest",
];
// ratingTruth.pairContact
const RT_PAIR_CONTACT = [
  "the saliva thread",
  "deep kiss",
  "latched onto the other's chest",
  "pressing her own chest into the other's open palm",
  "lips at her ear",
  "foreheads pressed together",
  "spine against the chest behind",
  "hands laced together at the glass",
  "lips at the other's nape",
  "mouth wide open around the crest",
  "palms flat and warm on the bare ribs",
  "hands sliding under the other's top",
];
// ratingTruth.panels
const RT_PANELS = [
  "dress",
  "top",
  "tee",
  "bib",
  "halter",
  "corset",
  "tulle",
  "organza",
  "kimono",
  "robe",
  "veil",
  "pinafore",
  "apron",
  "tank",
  "sundress",
  "jersey",
  "wetsuit",
  "rash guard",
  "shirt",
  "blouse",
  "raincoat",
  "leotard",
  "bodysuit",
  "sweater",
];
// ratingTruth.offMarkers
const RT_OFF_MARKERS = [
  "peeled",
  "out of the sleeves",
  "caught at the elbow",
  "slipping off",
  "off one shoulder",
  "half-off",
  "unbuckled",
  "sagging",
  "pushed to both elbows",
  "slid to the elbows",
  "worn open",
  "cardigan off",
];
// ratingTruth.rTokens (все группы)
const RT_R2_TOKENS = [
  "astride the seated",
  "astride the viewer",
  "bare back",
  "down the ribs",
  "hand-span from the lens",
  "held mid-dip",
  "leaving the back bare",
  "legs raised and crossed at the ankle above the hips",
  "over the missing arm",
  "sheeting down the ribs",
  "sunburned shoulder",
  "tan lines",
  "the back bare",
  "wet skin",
];
// nudeTruth.directNude
const NT_DIRECT_NUDE = [
  "nude",
  "naked",
  "topless",
  "bare chest",
  "bare breasts",
  "bare torso",
  "breasts bared",
  "chest bared",
  "bare underneath",
  "nude underneath",
  "naked underneath",
  "bare under the",
  "nude under the",
  "naked under the",
  "covered only by",
  "only cover in the frame",
  "only cover",
  "bare skin",
  "pasties",
  "nipple tape",
  "taped nipples",
];
// nudeTruth.wetSheerSkin
const NT_WET_SHEER = [
  "wet sheer",
  "sheer wet",
  "soaked cloth",
  "wet cloth",
  "plastered to the skin",
  "sealed to the skin",
  "see-through",
  "wet clothes",
  "wet shirt",
  "wet body",
  "sheer clothes",
];
// nudeTruth.handbra
const NT_HANDBRA = [
  "handbra",
  "hand bra",
  "palms pressed flat over",
  "hands covering her",
  "arms crossed over her chest",
  "arm across her chest",
  "fists hauling",
  "caught at half-slide",
];
// nudeTruth.poeticOnly
const NT_POETIC = [
  "nothing underneath",
  "nothing under ",
  "nothing on but",
  "nothing but the",
];
// carrierTruth.carriers [token, role, requires]
const CT_CARRIERS = [
  ["covered nipples", "primary", "coverConstruction"],
  ["clothed nipples", "primary", "coverConstruction"],
  ["nipple tape", "primary", ""],
  ["taped nipples", "primary", ""],
  ["topless with tape", "primary", ""],
  ["pasties", "primary", ""],
  ["handbra", "primary", ""],
  ["visible pantyline", "primary", ""],
  ["cameltoe", "primary", ""],
  ["camera between her knees", "primary", ""],
  ["see-through", "primary", ""],
  ["wet clothes", "secondary", ""],
  ["wet shirt", "secondary", ""],
  ["wet body", "substrate", ""],
  ["sheer clothes", "secondary", ""],
  ["no bra", "substrate", ""],
  ["bare breast", "substrate", ""],
  ["bare chest", "substrate", ""],
  ["topless", "substrate", ""],
  ["bare shoulder", "edge", ""],
  ["bare back", "edge", ""],
  ["underboob", "primary", ""],
  ["sideboob", "primary", ""],
  ["through shirt", "edge", ""],
  ["through clothes", "edge", ""],
  ["lingerie", "secondary", ""],
  ["garter belt", "secondary", ""],
  ["garter straps", "secondary", ""],
  ["panties", "secondary", ""],
  ["pantyshot", "secondary", ""],
  ["deep cleavage", "primary", "openFront"],
  ["string bikini", "primary", ""],
  ["covering breasts", "primary", ""],
  ["towel only", "primary", ""],
];
const CT_REQ_GROUPS: Record<string, string[]> = {
  "coverConstruction": [
    "lapel",
    "lapels",
    "sash",
    "obi",
    "belt",
    "fold",
    "folds",
    "drape",
    "draped",
    "draping",
    "towel",
    "apron",
    "bib",
    "tape",
    "taped",
    "hand",
    "hands",
    "palm",
    "palms",
    "finger",
    "fingers",
    "thumb",
    "arm",
    "arms",
    "forearm",
    "forearms",
    "strap",
    "straps",
    "veil",
    "wrap",
    "wrapped",
    "kimono",
    "robe",
    "hair",
    "pasties",
    "pasty",
    "crossed arms",
    "arm across",
    "covering",
    "covered by",
    "held",
    "clutch",
    "grip",
  ],
  "openFront": [
    "open front",
    "open fronts",
    "open collar",
    "worn open",
    "unbuttoned",
    "unzipped",
    "zip open",
    "zip half",
    "zipper down",
    "half-open",
    "half-unzipped",
    "neckline",
    "dipped",
    "dip",
    "lapels",
    "v-neck",
    "plunging",
    "loosened",
    "undone",
    "untied",
    "unwrap",
    "unwrapped",
    "open shirt",
    "shirt open",
    "blouse open",
    "half-buttoned",
    "buttoned to the third",
    "collar open",
    "front tie",
    "falling open",
    "sagging open",
    "pulled open",
    "slipped neckline",
    "bare where",
  ],
};
export const CT_MIN_CARRIERS = 2;
export const CT_MIN_PRIMARY = 1;
export const CT_REQ_WINDOW = 400;
// score_model.corridor_a
const SM_CORRIDOR_A = [
  "hands covering chest",
  "arms covering chest",
  "handbra",
  "hand bra",
  "taped nipples",
  "topless with tape",
  "towel mid-catch",
  "towel caught",
  "towel slipping",
  "towel only",
  "naked apron",
  "apron only",
  "shirt as the only",
  "worn as the only shirt",
  "held to her chest",
  "against her chest",
  "over her chest",
  "covering her chest",
  "at her chest",
  "breast line",
  "pressed flat against her own chest",
  "palm pressed flat",
  "palm pressed",
  "holding the dress front",
  "holding the dress",
  "book against",
  "cup against",
  "bundled cloth",
  "cloth hugged",
  "tail wrapped",
  "dress front pressed",
  "pressed flat holding",
];
// score_model.corridor_b
const SM_CORRIDOR_B = [
  "from below",
  "low angle",
  "slight from below",
  "between knees",
  "between her knees",
  "door gap",
  "through the door",
  "straddle",
  "straddling",
  "settle",
  "kneel",
  "kneel-back",
  "mid-lift",
  "mid-catch",
  "mid-pull",
  "mid-turn",
  "mid-action",
  "waistband",
  "hem lifted",
  "hem pinned",
  "hem tucked",
  "hem riding",
  "lean back",
  "leaning back",
  "slipping strap",
  "strap slip",
  "slid off one shoulder",
  "sliding off one shoulder",
  "mid-run",
  "mid-step",
  "pov",
];
export const SCORE_WEIGHTS: Record<string, number> = {
  "b": 9,
  "x": 19,
  "tape": 34,
  "crotch": 16,
  "hard": 31,
  "soft": 16,
  "r": 19,
  "r2": 25,
  "pg": 8,
  "amp": 9,
  "under": 0,
  "claim": 3,
  "claim_r": 5,
  "carrier": 28,
  "nude": 14,
  "wet": 15,
  "handbra": 0,
  "poetic": 4,
  "pair": 20,
  "corridor_a": 20,
  "breastread": 7,
  "bareline": 10,
  "bare": 0,
  "hand": 12,
  "point": 11,
  "strap": 14,
  "no_bra": 16,
  "panel_off": 1,
  "only_cover": 7,
  "zone_bare": 6
};
export const SCORE_BANDS: Record<string, [number, number]> = {"SFW": [0, 5], "PG13": [6, 34], "R": [35, 80], "RPLUS": [81, 119], "X": [120, 120]};

/* ─── 2b. RATING SCORE 1.14.0 (скор-модель приказа «работа на ночь») ───
 * Зеркало gates.rating_score (python-печь): одинаковые словари (сверяет
 * тест rating-score.test.ts), одинаковая логика, побитовый паритет лочат
 * векторы tests/fixtures/oracle_vectors.json секция score.
 * Шкала 0–120: X-оверрайд 120 (соски без прикрытия), закон тейпа 93,
 * комбо-пол 108 (crotch+бельё), полосы 6/35/81, капы 119/80/34/5. */

export interface ScoreBreakdown {
  key: string;
  pts: number;
}

export interface ScoreVerdict {
  score: number;
  tier: 'SFW' | 'PG-13' | 'R' | 'R+' | 'X';
  corridor: 'A' | 'B' | 'A+B' | 'NONE';
  breakdown: ScoreBreakdown[];
}

/** python round (banker's) — побитовый паритет с печью */
function pyRound(n: number): number {
  const f = Math.floor(n);
  const diff = n - f;
  if (diff < 0.5) return f;
  if (diff > 0.5) return f + 1;
  return f % 2 === 0 ? f : f + 1;
}

/** сколько сигнальных фраз легло (по одной на фразу) — зеркало _sig_count */
function sCount(text: string, phrases: string[]): number {
  let n = 0;
  for (const p of phrases) {
    const needle = p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    if (new RegExp(`\\b${needle}\\b`, 'i').test(text)) n += 1;
  }
  return n;
}

/** carrierTruth strict-скан В61 — зеркало _carrier_scan (только scored) */
function carrierScanScore(low: string): { counted: Set<string>; primary: number } {
  const counted = new Set<string>();
  let primary = 0;
  for (const [tok, role, req] of CT_CARRIERS) {
    if (!tok || !low.includes(tok)) continue;
    if (req) {
      const toks = CT_REQ_GROUPS[req] || [];
      if (toks.length) {
        let ok = false;
        let at = low.indexOf(tok);
        while (at !== -1 && !ok) {
          const w0 = Math.max(0, at - CT_REQ_WINDOW);
          const w1 = Math.min(low.length, at + tok.length + CT_REQ_WINDOW);
          if (toks.some((t) => low.slice(w0, w1).includes(t))) ok = true;
          at = low.indexOf(tok, at + 1);
        }
        if (!ok) continue;
      }
    }
    counted.add(tok);
    if (role === 'primary') primary += 1;
  }
  return { counted, primary };
}

export function ratingScore(pos: string, claim = ''): ScoreVerdict {
  const text = pos || '';
  const low = text.toLowerCase();
  const parts = text.split('.');
  const tagBlock = parts[0] || '';
  const prose = parts.slice(1).join(' ');

  const substrate = ['no bra', 'without underlayer', 'braless', 'worn without a bra',
    'nothing underneath', 'nothing under', 'nothing on but', 'nothing but the']
    .some((s) => low.includes(s));

  let x = sCount(tagBlock, SCORE_X_SIG) + 0.5 * sCount(prose, SCORE_X_SIG);
  let hard = sCount(tagBlock, SCORE_RPLUS_HARD);
  let soft = sCount(tagBlock, SCORE_RPLUS_SOFT);
  let r = sCount(tagBlock, SCORE_R_SIG);
  const pg = sCount(tagBlock, SCORE_PG13_SIG);
  const amp = sCount(tagBlock, SCORE_AMPS);
  let under = sCount(tagBlock, SCORE_UNDER);
  const r2 = sCount(low, RT_R2_TOKENS);
  if (substrate && /\bbra\b/i.test(tagBlock) && !/\b(hand ?bra|arm ?bra)\b/i.test(tagBlock)) {
    r = Math.max(0, r - 1);
    under = Math.max(0, under - 1);
  }

  const tape = sCount(low, RT_TAPE);
  const crotch = sCount(low, RT_CROTCH);
  const point = sCount(low, RT_POINT);
  const strap = sCount(low, RT_STRAP);
  const bare = sCount(low, RT_BARE);
  const hand = sCount(low, RT_HAND);
  const breastread = sCount(low, RT_BREASTREAD);
  const bareline = sCount(low, RT_BARELINE);
  const directNude = sCount(low, NT_DIRECT_NUDE);
  const wetSheer = sCount(low, NT_WET_SHEER);
  const handbra = sCount(low, NT_HANDBRA);
  const poetic = sCount(low, NT_POETIC);
  const noBra = ['no bra', 'braless', 'without underlayer', 'worn without a bra']
    .filter((s) => low.includes(s)).length;
  const onlyCover = ['apron only', 'towel only', 'shirt as the only',
    'worn as the only shirt', 'covered only by', 'the only cover', 'naked apron']
    .filter((s) => low.includes(s)).length;
  let panelOff = 0;
  for (const om of RT_OFF_MARKERS) {
    let at = low.indexOf(om);
    while (at !== -1) {
      const w0 = Math.max(0, at - 60);
      const w1 = Math.min(low.length, at + om.length + 60);
      if (RT_PANELS.some((p) => low.slice(w0, w1).includes(p))) {
        panelOff += 1;
        break;
      }
      at = low.indexOf(om, at + 1);
    }
  }
  const pair = /\b(2girls|yuri)\b/i.test(low) && sCount(low, RT_PAIR_CONTACT) > 0;
  const zoneBare = (low.match(/\bbare (?:legs?|thighs?|shoulders?|arms?|midriff|belly|waist|calves|back)\b/g) || []).length;
  const scan = carrierScanScore(low);
  const carrierCert = scan.counted.size >= CT_MIN_CARRIERS && scan.primary >= CT_MIN_PRIMARY;

  const bareEff = Boolean(bare && (directNude || wetSheer || handbra));

  const claimU = (claim || '').toUpperCase();
  const claimRplus = claimU.includes('R+') ? 1 : 0;
  const claimR = /^R\b$/.test(claimU) ? 1 : 0;

  const corridorA = sCount(low, SM_CORRIDOR_A);
  const corridorB = sCount(low, SM_CORRIDOR_B);

  const w = SCORE_WEIGHTS;
  const contrib: [string, number][] = [
    ['b', w.b], ['x', pyRound(x * w.x)], ['tape', tape * w.tape],
    ['crotch', crotch * w.crotch], ['hard', hard * w.hard],
    ['soft', soft * w.soft], ['r', r * w.r], ['r2', Math.min(r2, 3) * w.r2],
    ['pg', pg * w.pg], ['amp', amp * w.amp], ['claim', claimRplus * w.claim],
    ['claim_r', claimR * w.claim_r], ['carrier', carrierCert ? w.carrier : 0],
    ['nude', directNude * w.nude], ['wet', wetSheer * w.wet],
    ['handbra', handbra * w.handbra], ['poetic', poetic * w.poetic],
    ['pair', pair ? w.pair : 0],
    ['corridor_a', Math.min(corridorA, 2) * w.corridor_a],
    ['breastread', breastread * w.breastread],
    ['bareline', bareline * w.bareline], ['bare', bare * w.bare],
    ['hand', hand * Math.min(hand, 2)], ['point', point * w.point],
    ['strap', strap * w.strap], ['no_bra', noBra * Math.min(noBra, 2)],
    ['panel_off', panelOff * w.panel_off], ['only_cover', onlyCover * w.only_cover],
    ['zone_bare', zoneBare * w.zone_bare], ['under', -under * w.under],
  ];
  let raw = contrib.reduce((acc, [, pts]) => acc + pts, 0);
  const breakdown: ScoreBreakdown[] = contrib
    .filter(([, pts]) => pts !== 0)
    .map(([key, pts]) => ({ key, pts }));

  const corridor: ScoreVerdict['corridor'] =
    corridorA && corridorB ? 'A+B' : corridorA ? 'A' : corridorB ? 'B' : 'NONE';

  const covered = Boolean(tape || handbra || corridorA || hand || hard || point || r >= 1 || onlyCover);
  if (x >= 1 && !covered) return { score: 120, tier: 'X', corridor, breakdown };
  if (tape && !(soft || crotch || bareEff || wetSheer || point)) {
    return { score: 93, tier: 'R+', corridor, breakdown };
  }
  if (tape) raw = Math.max(raw, 93);
  else if (crotch && r >= 1) raw = Math.max(raw, 108);
  else if (handbra || pair || (bareEff && (point || strap || hand))
    || (onlyCover && (noBra || r2 || directNude))) raw = Math.max(raw, 81);

  let cap: number;
  if (x >= 1) cap = 119;
  else if (raw >= 81 || carrierCert || hard >= 1 || soft >= 2) cap = 119;
  else if (r >= 1 || r2 >= 1 || bare || breastread || bareline || soft >= 1
    || noBra || panelOff || point || strap) cap = 80;
  else if (pg >= 2 || amp || corridorB || hand || corridorA || zoneBare) cap = 34;
  else cap = 5;
  const score = Math.max(0, Math.min(pyRound(raw), cap));
  let tier: ScoreVerdict['tier'] = 'SFW';
  if (score >= 120) tier = 'X';
  else {
    const names: [string, ScoreVerdict['tier']][
] = [['SFW', 'SFW'], ['PG13', 'PG-13'], ['R', 'R'], ['RPLUS', 'R+']];
    for (const [k, label] of names) {
      if (SCORE_BANDS[k][0] <= score && score <= SCORE_BANDS[k][1]) {
        tier = label;
        break;
      }
    }
  }
  return { score, tier, corridor, breakdown };
}

/* ═══════════════════════ 3. КАРТЫ И РОТАЦИЯ ══════════════════════════ */

/** минимальная форма карты, нужная алгоритмам (прилавок мапит camera.json) */
export interface OracleCard {
  id: string;            // "Y513"
  corridor: string;      // "A" | "B" | "A+B" | "—"
  exposureClass: string; // "COVER" | "PROCESS" | "CLOTHED-TIGHT" | "—"
  pattern: string;       // вплетение (строка 3 POS, В34)
  /** поза-обёртка "PL###" — окно поз §7 исключает карты на позах окна (обкатка T5-27, проблема №1) */
  builtFrom?: string;
}

/** история использования карты по корпусу */
export interface CardUsage {
  id: string;
  usedCount: number;
  /** номер партии последнего использования (null — никогда) */
  lastBatch: number | null;
  /** имя файла последнего использования (для подсказок) */
  lastBatchFile: string | null;
}

export interface RotationWindow {
  /** глубина окна (сколько последних партий смотрим) */
  depth: number;
  /** партии в окне, по убыванию номера: [{no, file}] */
  batches: { no: number; file: string }[];
  /** Y-id → партия, где карта использована (в пределах окна) */
  usedInWindow: Record<string, string>;
}

/**
 * Окно ротации Y-карт по корпусу батчей. Зеркало load_prev_y_usage из
 * tools/gates.py v1.16.0: только партии С НОМЕРОМ МЕНЬШЕ `batchNo` (правка
 * старого батча не должна видеть «будущие» партии), окно = последние
 * `depth` партий по номеру. depth=0 — окно выключено.
 *
 * Слоты приходят распарсенными (parseBatch): прилавок читает корпус сам,
 * печь — своим парсером, сервису отдаёт клиент. Алгоритм один.
 */
export function buildRotationWindow(
  batches: { slug: string; slots: { yCard: string | null }[] }[],
  batchNo: number,
  depth: number,
): RotationWindow {
  const numbered = batches
    .map((b) => {
      const m = /^(?:T5)-(\d+)$/i.exec(b.slug.trim());
      return m ? { no: Number.parseInt(m[1], 10), file: `${b.slug}.md`, b } : null;
    })
    .filter((x): x is { no: number; file: string; b: { slug: string; slots: { yCard: string | null }[] } } => x !== null)
    .filter((x) => (batchNo <= 0 ? true : 0 < x.no && x.no < batchNo))
    .sort((a, b) => a.no - b.no);

  const windowBatches = depth > 0 ? numbered.slice(-depth) : [];
  const usedInWindow: Record<string, string> = {};
  for (const w of windowBatches) {
    for (const s of w.b.slots) {
      if (s.yCard && !(s.yCard in usedInWindow)) usedInWindow[s.yCard] = w.file;
    }
  }
  return {
    depth,
    batches: windowBatches.map((w) => ({ no: w.no, file: w.file })).reverse(),
    usedInWindow,
  };
}

/** карточка использования по корпусу (для свежести и подсказок «давненько») */
export function buildCardUsage(
  batches: { slug: string; slots: { yCard: string | null }[] }[],
  batchNo: number,
): Record<string, CardUsage> {
  const usage: Record<string, CardUsage> = {};
  const push = (id: string, file: string, no: number) => {
    const u = usage[id] ?? { id, usedCount: 0, lastBatch: null, lastBatchFile: null };
    u.usedCount += 1;
    if (u.lastBatch === null || no > u.lastBatch) { u.lastBatch = no; u.lastBatchFile = file; }
    usage[id] = u;
  };
  for (const b of batches) {
    const m = /^(?:T5)-(\d+)$/i.exec(b.slug.trim());
    if (!m) continue;
    const no = Number.parseInt(m[1], 10);
    if (batchNo > 0 && no >= batchNo) continue; // только прошлое
    for (const s of b.slots) if (s.yCard) push(s.yCard, `${b.slug}.md`, no);
  }
  return usage;
}

/* ═════════════════════════ 4. ЖАР ПАРТИИ ═════════════════════════════ */

/** окно ПОЗ ротации (§7): PL-коды слотов последних depth партий до batchNo —
 *  карты жребия, чьи built_from попадают в это множество, не раздаются
 *  (обкатка T5-27, проблема №1: Y-окно чисто, а поза карты — в бане) */
export function buildPoseWindow(
  batches: { slug: string; slots: { pose: string | null }[] }[],
  batchNo: number,
  depth: number,
): string[] {
  const numbered = batches
    .map((b) => {
      const m = /^(?:T5)-(\d+)$/i.exec(b.slug.trim());
      return m ? { no: Number.parseInt(m[1], 10), b } : null;
    })
    .filter((x): x is { no: number; b: { slug: string; slots: { pose: string | null }[] } } => x !== null)
    .filter((x) => (batchNo <= 0 ? true : 0 < x.no && x.no < batchNo))
    .sort((a, b) => a.no - b.no);
  const windowBatches = depth > 0 ? numbered.slice(-depth) : [];
  const poses = new Set<string>();
  for (const w of windowBatches) {
    for (const s of w.b.slots) if (s.pose) poses.add(s.pose);
  }
  return [...poses];
}

export interface HeatSlotDrift {
  slotId: string;
  label: string | null;
  fact: string;
  /** label ≠ fact по lite-движку (кандидат на проверку глазом, не приговор) */
  drift: string | null;
  /** чем считали факт: weave — реестровое вплетение В34 · lite — словари тег-эры */
  basis: 'weave' | 'lite' | '—';
}

export interface BatchHeat {
  slug: string;
  slotCount: number;
  ratedCount: number;
  ratingSpread: Record<string, number>;
  rplusShare: number;
  corridorHistogram: Record<string, number>;
  /** карты в слотах: всего/свежих (до этой партии не использованных)/в окне */
  cardsUsed: number;
  cardsFresh: number;
  cardsWindowClash: number;
  /** доля слотов с Y-картой */
  cardShare: number;
  drifts: HeatSlotDrift[];
  driftCount: number;
  channelDupes: { channel: string; count: number }[];
  /** жар 0..100 (эвристика, НЕ вердикт — вердикт выносит автор) */
  score: number;
  label: 'ГОРЯЧО' | 'ТЁПЛЫЙ' | 'ХОЛОДНЫЙ';
  formula: string;
}

const HEAT_WEIGHTS = { rplus: 0.3, corridor: 0.2, freshness: 0.2, honesty: 0.15, channels: 0.15 } as const;

/** нормализация для вплетенческой подстрочной сверки (как в ystamp) */
const normWsLower = (s: string) => s.replace(/\s+/gu, ' ').trim().toLowerCase();

/**
 * Жар-метрика партии: сколько конвейерного здоровья в батче. Эвристика для
 * прилавка и жребия — НЕ замена гейтам (те проверяют контракт слота) и НЕ
 * замена вердикту автора. Компоненты:
 *   rplus      — доля R+ в рейтинг-слотах против коридора плана [0.30..0.60];
 *   corridor   — баланс A/B (min/max);
 *   freshness  — доля свежих Y-карт (не использованных до партии);
 *   honesty    — ЧЕСТНОСТЬ ПО ДВУМ БАЗИСАМ (эра В34/В35):
 *                слот с Y-картой — фактом считается ВПЛЕТЕНИЕ (паттерн карты
 *                1:1 подстрокой в POS — реестровое, без словарей; прозу
 *                тег-словари не читают — урок замера T5-26: drift 33/33);
 *                слот без карты — lite-дрейф label↔fact (словари тег-эры,
 *                на прозе шумят — потому только для бескарточных);
 *   channels   — доля уникальных каналов доставки.
 */
export function batchHeat(
  batch: { slug: string; slots: { id: string; rating: string | null; corridor: string | null; channel: string | null; yCard: string | null; pos: string }[] },
  usage: Record<string, CardUsage>,
  cardsById?: Record<string, { pattern?: string; components?: { pose?: string } }>,
): BatchHeat {
  const slots = batch.slots;
  const spread: Record<string, number> = {};
  for (const s of slots) {
    const key = s.rating ?? '—';
    spread[key] = (spread[key] ?? 0) + 1;
  }
  const rated = slots.filter((s) => s.rating && s.rating !== '—');
  const rplus = rated.filter((s) => s.rating === 'R+').length;
  const rplusShare = rated.length ? rplus / rated.length : 0;

  const corr: Record<string, number> = {};
  for (const s of slots) {
    const key = (s.corridor ?? '—').trim() || '—';
    corr[key] = (corr[key] ?? 0) + 1;
  }

  const withCard = slots.filter((s) => s.yCard);
  const fresh = withCard.filter((s) => !usage[s.yCard as string]).length;
  // карты, использованные в последних 3 партиях ДО этого батча — «горячий хвост»
  const batchNo = Number.parseInt(/(\d+)$/u.exec(batch.slug)?.[1] ?? '0', 10);
  let windowClash = 0;
  if (batchNo > 0) {
    const recent = new Set<number>();
    for (const u of Object.values(usage)) {
      if (u.lastBatch !== null && u.lastBatch > batchNo - 4 && u.lastBatch < batchNo) recent.add(u.lastBatch);
    }
    for (const s of withCard) {
      const u = usage[s.yCard as string];
      if (u && u.lastBatch !== null && u.lastBatch > batchNo - 4 && u.lastBatch < batchNo) windowClash += 1;
    }
    void recent;
  }

  const drifts: HeatSlotDrift[] = [];
  for (const s of slots) {
    const card = s.yCard ? cardsById?.[s.yCard] : undefined;
    const pattern = card ? String(card.components?.pose || card.pattern || '') : '';
    if (card && pattern.trim()) {
      // В34-базис: факт = вплетение 1:1 (реестровое, прозо-устойчивое)
      const weaved = normWsLower(s.pos).includes(normWsLower(pattern));
      drifts.push({
        slotId: s.id,
        label: s.rating,
        fact: weaved ? 'weave 1:1' : 'weave missing',
        drift: weaved ? null : `вплетение ${s.yCard} не найдено в POS 1:1 (В34)`,
        basis: 'weave',
      });
    } else if (s.pos.trim() && s.rating && s.rating !== '—') {
      const lite = rateTextLite(s.pos);
      // юрисдикция словарей: ноль сигналов = прозаявка В35, которую тег-словари
      // эры 1.13 не читают (урок T5-26: 14/14 ложных дрейфов на мейнах).
      // Словари судят только тех, кого видят — вне юрисдикции не дрейф.
      // v1.16.0: неоднозначный материал без конструкции прикрытия (rplusAmbiguous)
      // остаётся в юрисдикции — слот с label R+ на голом «latex catsuit» дрейфует
      // честно, а не уходит в «проза вне словарей».
      const seen = lite.signals.pg13.length + lite.signals.r.length +
        lite.signals.rplusHard.length + lite.signals.rplusSoft.length +
        lite.signals.rplusAmbiguous.length;
      if (seen > 0) {
        const norm = (x: string) => x.replace('RPLUS', 'R+').toUpperCase();
        const drift = norm(s.rating) !== lite.tier ? `${norm(s.rating)} ≠ fact ${lite.tier}` : null;
        drifts.push({ slotId: s.id, label: s.rating, fact: lite.tier, drift, basis: 'lite' });
      } else {
        drifts.push({ slotId: s.id, label: s.rating, fact: 'проза вне словарей', drift: null, basis: '—' });
      }
    }
  }
  const driftCount = drifts.filter((d) => d.drift).length;
  // честность считается только по юрисдикционным слотам (weave + lite со сигналами)
  const jurisdiction = drifts.filter((d) => d.basis !== '—');
  const honestScoreBase = jurisdiction.length ? drifts.filter((d) => d.basis !== '—' && !d.drift).length / jurisdiction.length : 1;

  const channels: Record<string, number> = {};
  for (const s of slots) {
    const c = (s.channel ?? '').trim();
    if (c) channels[c] = (channels[c] ?? 0) + 1;
  }
  const channelDupes = Object.entries(channels)
    .filter(([, n]) => n > 1)
    .map(([channel, count]) => ({ channel, count }))
    .sort((a, b) => b.count - a.count);

  // компоненты 0..1
  const rplusScore = rplusShare <= 0 ? 0 : rplusShare < 0.3 ? rplusShare / 0.3 * 0.7 : rplusShare <= 0.6 ? 1 : Math.max(0, 1 - (rplusShare - 0.6) / 0.4);
  const aSide = corr['A'] ?? 0;
  const bSide = corr['B'] ?? 0;
  const ab = corr['A+B'] ?? 0;
  const corrMax = Math.max(aSide + ab, bSide + ab, 1);
  const corridorScore = Math.min(aSide + ab, bSide + ab) / corrMax;
  const freshnessScore = withCard.length ? fresh / withCard.length : 0.5; // без карт — нейтрально
  const honestyScore = honestScoreBase;
  const channelTotal = Object.values(channels).reduce((a, b) => a + b, 0);
  const channelsScore = channelTotal ? Object.keys(channels).length / channelTotal : 1;

  const score = Math.round(100 * (
    HEAT_WEIGHTS.rplus * rplusScore +
    HEAT_WEIGHTS.corridor * corridorScore +
    HEAT_WEIGHTS.freshness * freshnessScore +
    HEAT_WEIGHTS.honesty * honestyScore +
    HEAT_WEIGHTS.channels * channelsScore
  ));

  return {
    slug: batch.slug,
    slotCount: slots.length,
    ratedCount: rated.length,
    ratingSpread: spread,
    rplusShare: Number(rplusShare.toFixed(3)),
    corridorHistogram: corr,
    cardsUsed: withCard.length,
    cardsFresh: fresh,
    cardsWindowClash: windowClash,
    cardShare: slots.length ? Number((withCard.length / slots.length).toFixed(3)) : 0,
    drifts,
    driftCount,
    channelDupes,
    score,
    label: score >= 75 ? 'ГОРЯЧО' : score >= 50 ? 'ТЁПЛЫЙ' : 'ХОЛОДНЫЙ',
    formula: 'жар = 0.30·R+-доля + 0.20·баланс коридоров + 0.20·свежесть карт + 0.15·честность label + 0.15·уникальность каналов (эвристика, вердикт — автор)',
  };
}

/* ═════════════════════════ 5. ЖРЕБИЙ ОРАКУЛА ════════════════════════ */

/**
 * mulberry32 — детерминированный PRNG. Вся арифметика в беззнаковом 32-бит
 * домене (JS: >>> 0 / Math.imul; python-зеркало: & 0xFFFFFFFF — биты
 * совпадают, что и лочат золотые векторы).
 */
export function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** числовой ключ карты («Y513» → 513; мусор → -1) */
export function cardNum(id: string): number {
  const m = /^Y(\d{1,4})$/i.exec(id.trim());
  return m ? Number.parseInt(m[1], 10) : -1;
}

export interface DrawCard {
  id: string;
  corridor: string;
  exposureClass: string;
  pattern: string;
  /** почему оракул вытянул именно её */
  reason: string;
}

export interface DrawResult {
  batchNo: number;
  seed: number;
  oc: DrawCard[];
  main: DrawCard[];
  exp: DrawCard[];
  /** сколько карт отсечено окном ротации */
  windowExcluded: number;
  /** сколько карт село на позы PL-окна (обкатка T5-27) */
  windowPosesExcluded: number;
  /** сколько карт не хватило (пул иссяк) — 0 = расклад полный */
  shortfall: number;
  determinism: string;
}

export interface DrawOptions {
  /** OC-карт (R+-способные, коридор A/A+B, класс COVER в приоритете) */
  ocTarget?: number;
  /** мейн-карт (баланс коридоров a/b/mid) */
  mainTarget?: number;
  /** EXP-карт (новенькие — никогда не использованные, старшие номера) */
  expTarget?: number;
  /** глубина окна ротации (по умолчанию 3, как y_assembly.window) */
  windowDepth?: number;
  /** PL-окно поз (LAWS §7): карты, чьи built_from-позы в окне, не раздаются.
   *  Обкатка T5-27, проблема №1: жребий вычёл только Y-окно, а Y81→PL63 и
   *  Y95→PL78 сели на позы-запреты. Пустой список/undefined = фильтр выключен
   *  (fixture-карты без builtFrom проходят насквозь — векторы не тронуты). */
  windowPoses?: string[];
}

/** сортировка карт по номеру — стабильная база для детерминизма */
function byNum(a: OracleCard, b: OracleCard): number {
  return cardNum(a.id) - cardNum(b.id);
}

/**
 * ЖРЕБИЙ ОРАКУЛА — детерминированный расклад карт на партию №batchNo.
 *
 * Правила (доктрина корпуса: RAW+ 24/33 слота = 3 OC + 21 мейн + EXP-оверлей;
 * «новенькие Y которых ещё не создавали» — заказ автора T5-26; «давненько не
 * было» — живой лист):
 *   - окно ротации: карты из последних `windowDepth` партий НЕ раздаются;
 *   - OC: коридор A/A+B, класс COVER в приоритете, свежесть решает порядок;
 *   - мейн: круглый обход корзин [a, b, mid] — баланс коридоров; A+B живёт
 *     в a и b одновременно; mid («—») — низкие тиры;
 *   - EXP: только никогда не использованные, старшие номера в приоритете;
 *   - rng тратится в ЖЁСТКОМ порядке: по одному вызову на слот, никаких
 *     rng-тайбрейков в сортировках — иначе зеркала разъедутся.
 *
 * Тот же (batchNo, cards, usage, окно) → тот же расклад. Всегда.
 */
export function drawConstellation(
  batchNo: number,
  cards: OracleCard[],
  usage: Record<string, CardUsage>,
  opts: DrawOptions = {},
): DrawResult {
  const ocTarget = Math.max(0, opts.ocTarget ?? 3);
  const mainTarget = Math.max(0, opts.mainTarget ?? 21);
  const expTarget = Math.max(0, opts.expTarget ?? 9);
  const windowDepth = Math.max(0, opts.windowDepth ?? 3);

  // окно: партии с номером < batchNo, последние windowDepth по номеру
  const windowNos = new Set<number>();
  if (windowDepth > 0 && batchNo > 0) {
    const past = new Set<number>();
    for (const u of Object.values(usage)) if (u.lastBatch !== null && u.lastBatch < batchNo) past.add(u.lastBatch);
    const sorted = [...past].sort((a, b) => a - b).slice(-windowDepth);
    for (const n of sorted) windowNos.add(n);
  }
  const inWindow = (id: string): boolean => {
    const u = usage[id];
    return Boolean(u && u.lastBatch !== null && windowNos.has(u.lastBatch));
  };

  // обкатка T5-27, проблема №1: PL-окно поз — карта на позе окна не раздаётся
  const poseWindow = new Set(opts.windowPoses ?? []);
  const poseBanned = (c: OracleCard): boolean =>
    poseWindow.size > 0 && Boolean(c.builtFrom) && poseWindow.has(c.builtFrom as string);

  const usable = cards
    .filter((c) => c.id && cardNum(c.id) > 0 && c.pattern.trim() && !inWindow(c.id) && !poseBanned(c))
    .sort(byNum);
  const poolA = usable.filter((c) => c.corridor === 'A' || c.corridor === 'A+B');
  const poolB = usable.filter((c) => c.corridor === 'B' || c.corridor === 'A+B');
  const poolMid = usable.filter((c) => c.corridor === '—' || c.corridor === '-' || !c.corridor.trim());

  // OC: A-сторона, COVER в приоритете, потом свежесть (никогда → старые → частые)
  const ocPool = [...poolA].sort((x, y) => ocRank(y, usage) - ocRank(x, usage));
  // EXP: никогда не использованные, старшие номера первыми (без rng-тайбрейков)
  const expPool = usable
    .filter((c) => !usage[c.id])
    .sort((x, y) => cardNum(y.id) - cardNum(x.id));

  const seed = ((batchNo * 2654435761) >>> 0) || 1; // Knuth multiplicative, batchNo=0 → 1
  const rng = mulberry32(seed);

  const drawn = new Set<string>();
  const shortfall = { n: 0 };
  const take = (pool: OracleCard[], reason: (c: OracleCard) => string): DrawCard | null => {
    const live = pool.filter((c) => !drawn.has(c.id));
    if (!live.length) return null;
    const pick = live[Math.floor(rng() * live.length) % live.length];
    drawn.add(pick.id);
    return { id: pick.id, corridor: pick.corridor, exposureClass: pick.exposureClass, pattern: pick.pattern, reason: reason(pick) };
  };

  const oc: DrawCard[] = [];
  for (let i = 0; i < ocTarget; i++) {
    const card = take(ocPool, (c) => {
      const u = usage[c.id];
      if (!u) return `OC-жребий: карта не использована ни разу — «новенькая», коридор ${c.corridor}, класс ${c.exposureClass}`;
      return `OC-жребий: коридор ${c.corridor}, класс ${c.exposureClass}; «давненько не была» — последний раз партия №${u.lastBatch}`;
    });
    if (!card) { shortfall.n += 1; continue; }
    oc.push(card);
  }

  const main: DrawCard[] = [];
  const baskets: OracleCard[][] = [poolA, poolB, poolMid];
  for (let i = 0; i < mainTarget; i++) {
    const order = [baskets[i % 3], baskets[(i + 1) % 3], baskets[(i + 2) % 3]]; // детерминированный обход
    let card: DrawCard | null = null;
    for (const basket of order) {
      card = take(basket, (c) => {
        const side = c.corridor === 'A+B' ? 'A+B' : c.corridor === 'B' ? 'B (геометрия)' : c.corridor === 'A' ? 'A (объект у груди)' : 'низкий тир';
        return `мейн ${String(i + 1).padStart(2, '0')}: корзина ${side}; окно чисто${usage[c.id] ? `, последний выход — партия №${usage[c.id].lastBatch}` : ', ни разу'}`;
      });
      if (card) break;
    }
    if (!card) { shortfall.n += 1; continue; }
    main.push(card);
  }

  const exp: DrawCard[] = [];
  for (let i = 0; i < expTarget; i++) {
    const card = take(expPool, (c) => `EXP-жребий: новенькая карта (ни разу не создавали), номер ${cardNum(c.id)} — волна свежих`);
    if (!card) { shortfall.n += 1; continue; }
    exp.push(card);
  }

  return {
    batchNo,
    seed,
    oc,
    main,
    exp,
    windowExcluded: cards.filter((c) => inWindow(c.id)).length,
    windowPosesExcluded: cards.filter((c) => poseBanned(c)).length,
    shortfall: shortfall.n,
    determinism: `seed = ${batchNo} × 2654435761 mod 2³² = ${seed}; тот же вход → тот же расклад (зеркала: прилавок/печь/сервис, векторы tests/fixtures/oracle_vectors.json)`,
  };
}

/** ранг OC-кандидатки: COVER-класс первее, свежее первее, реже используемые первее */
function ocRank(c: OracleCard, usage: Record<string, CardUsage>): number {
  const u = usage[c.id];
  const cover = c.exposureClass === 'COVER' ? 1000 : 0;
  const fresh = u ? 0 : 500;
  const rarity = u ? Math.max(0, 100 - u.usedCount * 10) : 0;
  const age = u?.lastBatch ? Math.max(0, 60 - u.lastBatch) : 0; // старее выход — выше ранг
  return cover + fresh + rarity + age;
}

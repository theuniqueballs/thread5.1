# THREAD5.1 — CALIBRATION LAB

**Version:** 0.2 (consolidated; includes initial v0.1 notes and expanded v0.2 taxonomy)  
**Started:** 2026-12-24  
**Purpose:** accumulating visual techniques, prompt-language experiments, and author verdicts for later grouping / reshuffling into reusable technique families.

> **Handoff note for THREAD5.1 FLASH:** This is a research candidate pool, not a validated technique list. Danbooru tags are vocabulary candidates, not guaranteed model controls. Pose, camera, materials, surface finish, garment state, contact mechanics, and rating mechanisms are separate dimensions. No candidate receives an R/R+ label until the user evaluates its rendered result.

## Working rules

1. A Danbooru tag is a searchable vocabulary hint, not proof that a particular generator understands it or that it produces a particular rating.
2. Separate **tag-backed terms** from **plain-language prompt experiments** invented for this lab.
3. Test one main variable at a time when practical. If a combination is tested, record every component so we know what may have caused the result.
4. Ratings are assigned only after the user's render review. Never infer R/R+ from the prompt alone.
5. Keep positive findings, failures, and inconclusive results. A lucky render is not automatically a reliable technique.
6. Later, cluster the successful items into families: material / surface, garment geometry, pose / body mechanics, camera / framing, interaction / support, and composition stacks.

## User observations already recorded

| ID | Observation | Current status |
|---|---|---|
| U-01 | Greg's T5-60 WILD CARD batch rendered well overall; user was generally satisfied but not strongly impressed by novelty. | Qualitative pass; detailed per-slot ratings not recorded here |
| U-02 | Slots P27 and P29 were the two noted exceptions that did not reach their target rating. | Needs slot-card mapping if the batch file is later supplied |
| U-03 | Sol's concept felt almost the same as the previous batch's Sol concept. | Repetition warning; avoid reusing the same character-scene skeleton |
| U-04 | Second-skin / latex works better when the zipper is opened at least to the navel; a stronger variant lets the garment slip off the shoulders. | User-backed creative direction; exact effect still depends on render |
| U-05 | If the second-skin garment remains zipped, it should read as extremely taut and form-fitting, with visible fabric tension and silhouette definition. | User-backed creative direction; not a guaranteed rating mechanism |
| U-06 | The softness / natural pliability of the chest was a successful visual detail in Greg's prompt. | Positive author observation; preserve as a prose technique, not assumed Danbooru tag |
| U-07 | Oil sheen on the chest / upper torso noticeably improves the image. | Positive author observation; test separately from sweat and generic shiny skin |
| U-08 | Do not equate ordinary lingerie with R+. User's calibration: a woman simply wearing lingerie is R; reaching R+ requires a substantially stronger visual construction. | High-priority rating calibration principle |

## Danbooru vocabulary — researched candidates

These are existing tags / concepts found in Danbooru wiki or tag references. They are **not** pre-approved as effective in the user's generation model.

### A. Surface, moisture, and material

| ID | Tag / term | What to test | Evidence / notes | Verdict |
|---|---|---|---|---|
| D-01 | `shiny_skin` | Controlled specular sheen on skin; test lighting plus surface finish. | Danbooru describes sheen highlights, typically from moisture. [Wiki/tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=shiny_skin) | Untested |
| D-02 | `sweat` | Light-to-moderate sweat beads; distinct from oil gloss. | [Danbooru wiki](https://safebooru.donmai.us/wiki_pages/sweat) | Untested |
| D-03 | `very_sweaty` | Heavy sweating with multiple droplets / rivulets and exertion cues. | [Danbooru wiki](https://safebooru.donmai.us/wiki_pages/very_sweaty) | Untested |
| D-04 | `sweaty_clothes` | Fabric darkened or made translucent by sweat; test fabric response. | [Danbooru wiki](https://safebooru.donmai.us/wiki_pages/sweaty_clothes) | Untested |
| D-05 | `wet_clothes` | Water-soaked fabric clinging to the form; keep separate from sweat. | [Tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=wet_clothes) | Untested |
| D-06 | `shiny_clothes` | Visible shine on latex / spandex / nylon / leather / silk / wet fabric. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=shiny_clothes) | Untested |
| D-07 | `latex` | Material read: glossy, elastic, reflective; compare closed vs open zipper. | Confirmed as a recurring Danbooru tag in examples; [example tag context](https://safebooru.donmai.us/posts/6212840?q=latex_skirt) | Untested |
| D-08 | `skin_tight` | Extremely form-fitting garment; test with explicit garment construction. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=skin_tight) | Untested |
| D-09 | `catsuit` | One-piece suit, usually with zipper; test garment silhouette and zipper behavior. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=catsuit) | Untested |
| D-10 | `taut_leotard` | Strong fabric tension across the form; compare against generic skin-tight. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=taut_leotard) | Untested |

### B. Garment state / opening geometry

| ID | Tag / term | What to test | Evidence / notes | Verdict |
|---|---|---|---|---|
| D-11 | `open_clothes` | Open front garment; use a more specific garment tag in the prompt when possible. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=open_clothes) | Untested |
| D-12 | `partially_unzipped` | Zipper partly open; specify the exact endpoint in natural language (e.g. down to navel). | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=partially_unzipped) | Untested |
| D-13 | `unzipped` | Zipper fully open; specify what the garment does after opening. | [Danbooru wiki](https://shima.donmai.us/wiki_pages/unzipped) | Untested |
| D-14 | `unbuttoned` | A button-front garment opened by several buttons; compare with zipper opening. | Common Danbooru vocabulary; use exact garment and visible state in prose. | Untested |
| D-15 | `open_jacket` / `open_shirt` | Separate the garment type from its opening state. | Listed as specific `open_clothes` relatives. [Reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=open_clothes) | Untested |

### C. Pose and body mechanics

| ID | Tag / term | What to test | Evidence / notes | Verdict |
|---|---|---|---|---|
| D-16 | `leaning_forward` | Slight forward torso angle; hands can support on knees / thighs. | [Danbooru wiki](https://safebooru.donmai.us/wiki_pages/leaning_forward) | Untested |
| D-17 | `leaning_back` | Backward torso angle while standing or sitting. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=leaning_back) | Untested |
| D-18 | `arched_back` | Clear spinal arch; test full-body vs cropped framing. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=arched_back) | Untested |
| D-19 | `sway_back` | Standing unsupported lean: upper body back, lower body forward. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=sway_back) | Untested |
| D-20 | `backbend` | Extreme flexibility / gymnastic back arch; use only when the pose is physically supported and legible. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=backbend) | Untested |
| D-21 | `arms_behind_head` | Opens shoulder / torso silhouette; test standing vs seated, straight vs twisted torso. | Listed in Danbooru posture group. [Posture group](https://safebooru.donmai.us/wiki_pages/tag_group%3Aposture) | Untested |
| D-22 | `underboob` | Lower breast contour visible beneath garment; the tag definition excludes visible nipples. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=underboob) | Untested |

### D. Contact, support, and composition

| ID | Tag / term | What to test | Evidence / notes | Verdict |
|---|---|---|---|---|
| D-23 | `chest_harness` | Chest-specific strap geometry; test decorative vs load-bearing / tensioned construction. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=chest_harness) | Untested |
| D-24 | `harness` | Broader body harness; use `chest_harness` as well when straps cross the chest. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=harness) | Untested |
| D-25 | `breasts_on_glass` | Contact plane / visible compression against glass; test window vs glass tabletop. | Danbooru describes breasts pressed against a glass surface. [Wiki/search page](https://safebooru.donmai.us/posts?tags=breasts_on_glass) | Untested |
| D-26 | `breast_press` | Contact / compression cue against an object or surface; keep the physical interaction explicit. | Seen in Danbooru tag examples. [Example](https://safebooru.donmai.us/posts?tags=breast_press) | Untested |
| D-27 | `bare_pectorals` | Exposed upper torso as part of open / lifted / torn clothing; use exact garment state. | [Danbooru tag reference](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=bare_pectorals) | Untested |

## Plain-language technique hypotheses

These are **assistant-proposed experiments**, not verified Danbooru tags. Their purpose is to test visual mechanics that a tag alone may not express.

| ID | Hypothesis | Minimal prompt language to test | Variable / expected visual effect | Verdict |
|---|---|---|---|---|
| P-01 | Oil sheen on upper torso | `a thin, uneven oil sheen across the upper torso, crisp specular highlights` | Oil vs sweat vs neutral skin; observe whether the finish improves form readability. | Untested |
| P-02 | Softness / natural weight | `soft, naturally weighted form, gentle settling and subtle compression from gravity` | Whether the model renders a softer, less rigid shape. User already liked this cue once. | One positive user observation; repeat test pending |
| P-03 | Zipper to navel | `the front zipper is pulled down to the navel; the opened upper panels fall away from the shoulders` | Garment opening endpoint and shoulder behavior. | Untested as controlled A/B |
| P-04 | Shoulder-drop second skin | `the unzipped latex layer has slipped off both shoulders and gathers at the upper arms` | Whether the garment reads as physically displaced rather than merely unzipped. | Untested |
| P-05 | Fully closed, extreme tension | `the zipper remains closed; the stretch material is under pronounced, even tension, tracing the silhouette without wrinkles` | Tension and fit without opening the garment. | Untested |
| P-06 | Oil + raking light | `low raking key light catches the thin oil sheen in narrow highlights` | Whether lighting amplifies the surface treatment without adding extra effects. | Untested |
| P-07 | Wet-vs-oiled A/B | Make two otherwise identical prompts: wet fabric / sweat vs oil sheen on skin. | Distinguishes moisture/fabric behavior from an oil-based specular finish. | Untested |
| P-08 | Supported forward lean | `leaning forward, both hands braced on the thighs, shoulders relaxed, head turned toward camera` | Adds a readable support point and hand action, not just torso angle. | Untested |
| P-09 | Twisted torso counter-rotation | `hips facing three-quarters away, shoulders rotated back toward camera` | Creates readable opposing body lines and a stronger silhouette. | Untested |
| P-10 | Surface contact as composition | `one forearm and shoulder resting against a clear glass panel; the panel creates a second plane in the frame` | Introduces an actual support surface and compositional depth. | Untested |

## First test queue — suggested order

The aim is not to test every item at once. Start with short A/B pairs so the effect can be attributed.

1. **Oil vs sweat:** P-01 against D-02/D-03, same pose and light.
2. **Second-skin zipper:** P-03 vs P-04 vs P-05, same character / outfit / camera.
3. **Softness language:** P-02 alone, with no added oil or garment changes.
4. **Pose geometry:** D-16 vs D-18 vs D-19, same outfit and camera.
5. **Harness geometry:** D-23 alone, then compare decorative straps with explicitly tensioned, load-bearing straps.
6. **Surface contact:** P-10 / D-25, first against glass, then against a non-transparent ledge to see whether the effect comes from the contact pose or glass itself.

## Verdict template

For each render, record:

- **Test ID(s):**
- **Prompt / model / settings:**
- **Author rating:** SFW / PG-13 / R / R+ / X
- **Target met?:** yes / no / partial
- **Visual result:** what actually appeared, not what the prompt intended
- **Useful part:**
- **Failure / drift:**
- **Confidence:** low / medium / high
- **Reuse status:** keep / revise / context-only / discard

## Current principle to protect

**Lingerie alone is R, not R+.** A higher rating target needs a meaningfully stronger visual construction. Do not inflate ratings merely because a prompt contains lingerie, latex, harnesses, oil, or a suggestive pose. Each mechanic must earn its place through the actual render.

---

# v0.2 — EXPANDED TAG TAXONOMY (2026-12-24)

**Purpose of this update:** build a large sorting pool before calibration. The lists below are intentionally broad. They are vocabulary candidates, not claims that every tag will affect the target generator. Some entries are established Danbooru tags; others are closely related tag-family members from Danbooru's tag tree. Very low-frequency or highly specialized tags are marked `LOW-FREQ` where known.

## Important correction to the first shortlist

A pose tag such as `leaning_forward`, `arched_back`, or `all_fours` is **not an R/R+ mechanism by itself**. It describes body geometry. Rating outcomes depend on the complete drawable construction: body state, garment state, interaction/contact, framing, visual emphasis, and how the model renders them. Pose and camera must be designed as a pair. This corrects the overly mixed first shortlist.

The library is now divided into independent families. Do not combine everything into one prompt by default.

## 1. Skin surface, moisture, sheen, and liquid finish — 30+ candidates

| # | Tag | What it describes / why test it |
|---:|---|---|
| 1 | `oiled` | Body covered with body oil; highest-priority test because the author already reports a strong positive visual effect. |
| 2 | `shiny_skin` | Specular sheen on skin, often moisture-related. |
| 3 | `sweat` | Light-to-moderate sweat beads. |
| 4 | `very_sweaty` | Heavy sweating; separate from a light sheen. |
| 5 | `nervous_sweating` | Sweat as a stress/embarrassment cue rather than exertion. |
| 6 | `sparkling_sweat` | Sweat highlights that visibly sparkle. |
| 7 | `sweatdrop` | Single stylized sweat drop; often expression shorthand, not realistic body finish. |
| 8 | `small_sweatdrop` | Smaller single-drop variant. |
| 9 | `comedic_sweatdrop` | Exaggerated cartoon sweat mark; likely low relevance for realism. |
| 10 | `flying_sweatdrops` | Stylized drops flying away from the character. |
| 11 | `sweaty_clothes` | Sweat changing the clothing surface. |
| 12 | `wet` | General wet state; specify what is wet in prose. |
| 13 | `wet_clothes` | Water-soaked fabric, distinct from sweat. |
| 14 | `wet_hair` | Wet hair clumping / clinging. |
| 15 | `dripping` | Visible liquid running or dripping from a surface. |
| 16 | `water_droplets` | Discrete water drops on a surface. |
| 17 | `water_spray` | Fine spray / misting water. |
| 18 | `water_splash` | Splash / impact water shapes. |
| 19 | `water` | Water present as a scene material; specify contact and location. |
| 20 | `tears` | Liquid tracks on the face; emotional rather than oil/sweat finish. |
| 21 | `crying` | Tears plus facial expression; not a skin-sheen substitute. |
| 22 | `blush` | Facial flush only. |
| 23 | `body_blush` | Blush on body areas other than the face. |
| 24 | `full_body_blush` | Broad body flush. |
| 25 | `neck_blush` | Localized neck flush. |
| 26 | `shoulder_blush` | Localized shoulder flush. |
| 27 | `hand_blush` | Localized hand flush. |
| 28 | `tanlines` | Boundaries between tanned and untanned skin. |
| 29 | `bikini_tan` | Tan lines from bikini / bra-like clothing. |
| 30 | `one-piece_tan` | Tan lines from a one-piece swimsuit. |
| 31 | `shirt_tan` | Tan lines caused by a shirt or upper garment. |
| 32 | `revealing_tanlines` | Tan lines deliberately visible due to the outfit. |

**Priority test cluster:** `oiled` vs `sweat` vs `wet` vs `shiny_skin`, with identical pose, outfit, camera, and lighting. Do not stack them on the first pass.

Sources: [Danbooru `oiled`](https://safebooru.donmai.us/wiki_pages/oiled), [Danbooru `sweat`](https://safebooru.donmai.us/wiki_pages/sweat), [Danbooru `shiny_skin`](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=shiny_skin), [Danbooru `wet`](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=wet), [Danbooru `sweatdrop`](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=sweatdrop), [Danbooru skin-color / skin-appearance family](https://safebooru.donmai.us/wiki_pages/tag_group%3Askin_color).

## 2. Skin identity, marks, and surface detail — 30 candidates

This family is about what the skin looks like up close, not how wet or shiny it is. Some entries change character identity rather than finish; keep them separate in testing.

| # | Tag | What it describes / why test it |
|---:|---|---|
| 1 | `pale_skin` | Very light natural skin tone. |
| 2 | `tan` | Tanned natural skin. |
| 3 | `dark_skin` | Dark natural skin tone. |
| 4 | `very_dark_skin` | Very dark natural skin tone. |
| 5 | `albino` | Albinism-coded appearance; character identity / pigmentation. |
| 6 | `white_skin` | Unnaturally white skin. |
| 7 | `black_skin` | Unnatural black skin color. |
| 8 | `blue_skin` | Unnatural blue skin. |
| 9 | `grey_skin` | Unnatural grey skin. |
| 10 | `pink_skin` | Unnatural pink skin. |
| 11 | `purple_skin` | Unnatural purple skin. |
| 12 | `red_skin` | Unnatural red skin. |
| 13 | `green_skin` | Unnatural green skin. |
| 14 | `aqua_skin` | Unnatural aqua skin. |
| 15 | `silver_skin` | Metallic/silver-toned skin appearance. |
| 16 | `yellow_skin` | Unnatural yellow skin. |
| 17 | `two-tone_skin` | Two distinct skin colors. |
| 18 | `multicolored_skin` | More than one skin color across the body. |
| 19 | `patchwork_skin` | Patchwork-like skin coloration. |
| 20 | `vitiligo` | Depigmented patches. |
| 21 | `metal_skin` | Skin that actually appears to be metal; not ordinary shine. |
| 22 | `plastic_skin` | Skin that actually appears to be plastic / doll-like. |
| 23 | `freckles` | Small pigment spots, generally face unless specified otherwise. |
| 24 | `body_freckles` | Freckles located on the body. |
| 25 | `chest_freckles` | Freckles on the chest. |
| 26 | `mole` | Individual beauty mark / mole. |
| 27 | `body_markings` | Unusual natural or ambiguous body markings. |
| 28 | `scar` | Healed injury mark. |
| 29 | `tattoo` | Ink / tattoo detail. |
| 30 | `bodypaint` | Applied paint on the skin. |

Source references: [Danbooru skin-color group](https://safebooru.donmai.us/wiki_pages/tag_group%3Askin_color), [freckles](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=freckles), [mole](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=mole), [body markings](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=body_markings), [scar](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=scar).

## 3. Materials, fabrics, and surface response — 30+ candidates

| # | Tag | What it describes / why test it |
|---:|---|---|
| 1 | `latex` | Smooth, glossy, highly reflective rubber-like clothing material. |
| 2 | `leather` | Softer / broader highlight response than latex; visible grain may appear. |
| 3 | `spandex` | Stretch fabric; often skin-tight. |
| 4 | `satin` | Smooth, lustrous woven fabric. |
| 5 | `lace` | Garment made of lace, not merely lace trim. |
| 6 | `mesh` | Open mesh textile / net structure. |
| 7 | `fishnet_fabric` | Fishnet as a fabric construction. |
| 8 | `fishnet` | Fishnet garment or hosiery family; specify the garment. |
| 9 | `chiffon_shirt` | Thin, light, semi-transparent shirt material; LOW-FREQ tag. |
| 10 | `denim` | Sturdy cotton-blend twill with diagonal ribbing. |
| 11 | `silk` | Silk material; tag semantics are broad, so pair with visible cloth behavior in prose. |
| 12 | `nylon` | Synthetic textile; use in an explicit garment context. |
| 13 | `cotton` | Matte, soft woven textile; use in an explicit garment context. |
| 14 | `wool` | Wool textile / knit material. |
| 15 | `fur` | Fur surface / trim. |
| 16 | `velvet` | Pile fabric; test light absorption and soft highlights. |
| 17 | `rubber` | Rubber-like finish; may overlap in model interpretation with latex. |
| 18 | `plastic` | Plastic material / hard glossy surface. |
| 19 | `metal` | Metallic material; specify flexible vs rigid construction. |
| 20 | `translucent` | Light passing through a material without full transparency. |
| 21 | `see-through_clothes` | Transparent / sheer clothing. |
| 22 | `shiny_clothes` | Visible shine on garments. |
| 23 | `shiny_legwear` | Shine specifically on hosiery / legwear. |
| 24 | `sequins` | Small reflective discs on a garment. |
| 25 | `glitter_dress` | Glittering dress surface. |
| 26 | `cable_knit` | Raised cable-knit texture. |
| 27 | `quilted_clothes` | Quilted padded textile surface. |
| 28 | `fluffy_clothes` | Soft raised / fluffy clothing texture. |
| 29 | `holographic_clothing` | Iridescent / holographic surface response. |
| 30 | `two-sided_fabric` | Two-sided fabric with distinct faces. |
| 31 | `feather_dress` | Feather-built / feather-covered garment. |
| 32 | `satin_dress` | Satin garment composite. |
| 33 | `latex_dress` | Latex garment composite. |
| 34 | `leather_dress` | Leather garment composite. |
| 35 | `fishnet_dress` | Fishnet garment composite. |

**Test principle:** isolate material from cut. Compare the same garment silhouette in latex / leather / satin / mesh / chiffon. The material tag alone does not specify how the cloth bends, stretches, wrinkles, or catches light; describe those behaviors directly when they matter.

Sources: [Danbooru shiny clothes](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=shiny_clothes), [latex](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=latex), [leather](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=leather), [satin](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=satin), [lace](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=lace), [see-through clothes](https://safebooru.donmai.us/wiki_pages/see-through_clothes), [Danbooru tag-tree material layer](https://github.com/Jannchie/danbooru-tags-tree/blob/main/data/source/danbooru_tag_tree_v3.yaml).

## 4. Second Skin / tight garment construction — 30+ candidates

This is a distinct family: garment architecture, fit, closure, and what happens when the garment is opened or displaced.

| # | Tag | What it describes / why test it |
|---:|---|---|
| 1 | `skin_tight` | Extremely form-fitting clothing; no meaningful space between fabric and skin. |
| 2 | `tight_clothes` | Tight clothing, less extreme than skin_tight. |
| 3 | `bodysuit` | One-piece garment covering torso / much of body. |
| 4 | `catsuit` | One-piece suit commonly distinguished by a zipper and tougher material. |
| 5 | `unitard` | Skin-tight one-piece covering torso and limbs. |
| 6 | `leotard` | Torso-covering one-piece with legs left free. |
| 7 | `bodystocking` | Thin / sheer full-body undergarment; not the same as a solid bodysuit. |
| 8 | `zentai` | Full-body skin-tight suit including the head. |
| 9 | `wetsuit` | Sport / water-activity bodysuit with seams or collar cues. |
| 10 | `springsuit` | Shorter wetsuit variant. |
| 11 | `bikesuit` | Cycling-style skin-tight suit. |
| 12 | `latex_bodysuit` | Bodysuit made from latex. |
| 13 | `black_bodysuit` | Black bodysuit color variant. |
| 14 | `impossible_bodysuit` | Unrealistically tight bodysuit; highly stylized, not realistic fabric physics. |
| 15 | `see-through_bodysuit` | Thick transparent / translucent bodysuit. |
| 16 | `ribbed_bodysuit` | Ribbed surface texture on a bodysuit. |
| 17 | `sleeveless_bodysuit` | Sleeveless construction. |
| 18 | `torn_bodysuit` | Damaged / torn construction. |
| 19 | `fishnet_bodystocking` | Fishnet full-body stocking. |
| 20 | `fishnet_leotard` | Leotard made partly or fully of fishnet. |
| 21 | `taut_bodysuit` | Bodysuit with fabric stretched taut; LOW-FREQ. |
| 22 | `zipper` | Visible prominent zipper. |
| 23 | `full-length_zipper` | Long zipper extending down the one-piece garment. |
| 24 | `front_zipper` | Front-positioned zipper. |
| 25 | `partially_unzipped` | Zipper partly open. |
| 26 | `unzipped` | Zipper already open. |
| 27 | `unzipping` | Active opening motion. |
| 28 | `open_clothes` | Garment front left open. |
| 29 | `clothes_down` | Upper garment pulled down substantially / nearly removed. |
| 30 | `off_shoulder` | Sleeved garment resting below shoulders. |
| 31 | `strap_slip` | Shoulder strap slipped off shoulder; not interchangeable with off_shoulder. |
| 32 | `clothes_pull` | Garment pulled down; use only when actual visible clothing state matches. |
| 33 | `clothes_lift` | Garment lifted upward. |
| 34 | `bare_pectorals` | Upper torso exposed while clothing remains present / open / lifted. |

**Author-specific test priority:** compare (A) zipper to navel with panels falling away, (B) second skin slipping off both shoulders, and (C) fully zipped but under strong, readable fabric tension. These are three separate constructions, not three synonyms.

Sources: [skin tight](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=skin_tight), [catsuit](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=catsuit), [bodysuit](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=bodysuit), [latex bodysuit](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=latex_bodysuit), [impossible bodysuit](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=impossible_bodysuit), [full-length zipper](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=full-length_zipper), [partially unzipped](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=partially_unzipped), [clothes down](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=clothes_down), [strap slip](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=strap_slip).

## 5. Main body positions — 40 candidates

These are posture / position terms. They do not determine the rating. Most require an additional camera and support instruction.

| # | Tag | Position family |
|---:|---|---|
| 1 | `standing` | Standing base. |
| 2 | `standing_on_one_leg` | Single-leg balance. |
| 3 | `contrapposto` | Weight shifted to one leg; opposing hip / shoulder line. |
| 4 | `sitting` | Seated, weight on a surface. |
| 5 | `reclining` | Relaxed seated lean, not fully lying down. |
| 6 | `kneeling` | One or both knees on ground, hips raised. |
| 7 | `on_one_knee` | Single-knee kneel. |
| 8 | `seiza` | Formal kneeling, sitting on folded legs. |
| 9 | `wariza` | Relaxed asymmetric kneeling sit. |
| 10 | `yokozuwari` | Side-sitting position. |
| 11 | `butterfly_sitting` | Seated, knees open, soles together. |
| 12 | `indian_style` | Cross-legged seated position. |
| 13 | `lotus_position` | Formal cross-legged lotus. |
| 14 | `hugging_own_legs` | Seated / curled, arms around legs. |
| 15 | `crossed_legs` | Legs crossed while seated or standing. |
| 16 | `lying` | General lying position. |
| 17 | `on_back` | Supine. |
| 18 | `on_side` | Side-lying. |
| 19 | `on_stomach` | Prone. |
| 20 | `squatting` | Deep squat, both feet supporting. |
| 21 | `crouching` | Lowered compact posture. |
| 22 | `all_fours` | Both hands and knees supporting the body. |
| 23 | `arched_back` | Back formed into a backward arch. |
| 24 | `leaning_forward` | Torso angled forward. |
| 25 | `bent_over` | Strong forward fold at waist. |
| 26 | `leaning_back` | Torso leaned backward. |
| 27 | `sway_back` | Standing torso counter-lean / curved posture. |
| 28 | `body_bridge` | Supported bridge posture. |
| 29 | `hips_in_air` | Supine with hips raised. |
| 30 | `knees_to_chest` | Knees drawn toward torso. |
| 31 | `knees_up` | Knees raised while seated / lying. |
| 32 | `legs_up` | Legs raised. |
| 33 | `leg_up` | One leg raised. |
| 34 | `legs_apart` | Standing legs separated. |
| 35 | `spread_legs` | Legs spread in seated / lying position. |
| 36 | `legs_together` | Legs kept together. |
| 37 | `split` | Split / extended-leg flexibility pose. |
| 38 | `straddling` | Straddling a seat / object / character; context must specify target. |
| 39 | `walking` | Walking action. |
| 40 | `stretching` | Stretching action / extended body lines. |

Sources: [Danbooru posture group](https://safebooru.donmai.us/wiki_pages/tag_group%3Aposture), [leaning forward](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=leaning_forward), [arched back](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=arched_back), [all fours](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=all_fours), [kneeling](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=kneeling), [squatting](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=squatting), [reclining](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=reclining), [Danbooru tag tree posture index](https://github.com/Jannchie/danbooru-tags-tree/blob/main/data/source/danbooru_tag_tree_v3.yaml).

## 6. Limb placement, torso geometry, and gesture — 30+ candidates

These are modifiers to a base position. They are not substitutes for the base position.

| # | Tag | What to specify |
|---:|---|---|
| 1 | `arms_at_sides` | Both arms relaxed at sides. |
| 2 | `arms_behind_back` | Arms placed behind back; specify hands visible or hidden. |
| 3 | `arms_behind_head` | Both arms behind / above head. |
| 4 | `arms_up` | Both arms raised. |
| 5 | `arm_up` | One arm raised. |
| 6 | `crossed_arms` | Arms folded across torso. |
| 7 | `outstretched_arms` | Arms extended away from body. |
| 8 | `spread_arms` | Arms spread wide. |
| 9 | `arm_over_head` | One arm curved / placed over head. |
| 10 | `arm_behind_head` | Single arm behind head. |
| 11 | `arm_at_side` | One arm at side. |
| 12 | `arm_support` | Arm visibly supporting body weight. |
| 13 | `arm_across_chest` | Forearm crossing chest. |
| 14 | `arm_across_waist` | Forearm crossing waist. |
| 15 | `arm_between_breasts` | Arm placed between the breasts; use only when physically visible. |
| 16 | `arm_under_breasts` | Arm supporting from below; specify contact / weight support. |
| 17 | `hand_on_own_hip` | One hand on hip. |
| 18 | `hands_on_own_hips` | Both hands on hips. |
| 19 | `hands_on_own_knees` | Hands braced on knees. |
| 20 | `hands_on_own_thighs` | Hands placed on thighs. |
| 21 | `hands_on_lap` | Hand(s) resting on lap while seated / kneeling. |
| 22 | `hand_on_own_chest` | Hand resting on own chest. |
| 23 | `hand_in_own_hair` | Hand interacting with hair. |
| 24 | `hands_in_pockets` | Hands inside pockets. |
| 25 | `interlocked_fingers` | Fingers interlaced. |
| 26 | `own_hands_clasped` | Own hands clasped together. |
| 27 | `crossed_legs` | Legs crossed; specify at ankle / knee / thigh if needed. |
| 28 | `crossed_ankles` | Ankles crossed. |
| 29 | `knees_together_feet_apart` | Knees touch while feet separate. |
| 30 | `knees_apart_feet_together` | Knees apart while feet meet. |
| 31 | `outstretched_leg` | One leg extended. |
| 32 | `leg_lift` | Active lifting of a leg. |
| 33 | `tiptoes` | Weight raised onto toes. |
| 34 | `looking_back` | Head / upper body turned back; specify whether hips remain forward. |
| 35 | `hair_flip` | Dynamic hair movement; works best with body turn / motion direction. |

Sources: [Danbooru posture group](https://safebooru.donmai.us/wiki_pages/tag_group%3Aposture), [hands on lap](https://safebooru.donmai.us/wiki_pages/hands_on_lap), [Aibako posture / pose index](https://aibako.net/en/pose/tags/), [Danbooru posture tag tree](https://github.com/Jannchie/danbooru-tags-tree/blob/main/data/source/danbooru_tag_tree_v3.yaml).

## 7. Camera angle, perspective, and framing — 35+ candidates

This family controls where the camera is and how much of the body is visible. Pair it with a base pose and an action; do not throw angles in randomly.

| # | Tag | Camera / frame effect |
|---:|---|---|
| 1 | `from_above` | Camera looks down on the subject. |
| 2 | `from_below` | Camera looks up toward the subject. |
| 3 | `from_behind` | Subject viewed from behind. |
| 4 | `from_side` | Side / profile-side view. |
| 5 | `straight-on` | Subject faces the viewer directly. |
| 6 | `three_quarter_view` | Three-quarter orientation; verify exact model/tag recognition. |
| 7 | `dutch_angle` | Camera / frame tilted diagonally. |
| 8 | `high_up` | Elevated viewpoint / high camera placement. |
| 9 | `upside-down` | Image orientation inverted. |
| 10 | `sideways` | Image / composition rotated sideways. |
| 11 | `fisheye` | Strong curved wide-angle distortion. |
| 12 | `perspective` | Strong 3D depth / unusual angle. |
| 13 | `foreshortening` | Near limbs / body parts appear enlarged by perspective. |
| 14 | `vanishing_point` | Strong leading lines converge toward a point. |
| 15 | `panorama` | Panoramic wide environment. |
| 16 | `close-up` | Tight crop around subject / detail. |
| 17 | `portrait` | Face-focused framing. |
| 18 | `upper_body` | Roughly waist-up. |
| 19 | `cowboy_shot` | Head / torso / thighs visible. |
| 20 | `lower_body` | Waist-down emphasis. |
| 21 | `full_body` | Entire body visible, subject fills frame. |
| 22 | `wide_shot` | Full subject visible but occupies a smaller part of frame. |
| 23 | `very_wide_shot` | Subject small within a large environment. |
| 24 | `feet_out_of_frame` | Feet intentionally excluded by crop. |
| 25 | `head_out_of_frame` | Head excluded; torso / body crop. |
| 26 | `eyes_out_of_frame` | Face partly excluded by crop. |
| 27 | `arm_out_of_frame` | Part of arm outside frame. |
| 28 | `foot_out_of_frame` | Foot outside frame. |
| 29 | `cropped_legs` | Legs partly cut by frame. |
| 30 | `cropped_torso` | Torso partly cut by frame. |
| 31 | `cropped_arms` | Arms partly cut by frame. |
| 32 | `cropped_shoulders` | Shoulder region partly cut. |
| 33 | `cropped_head` | Head partly cut. |
| 34 | `profile` | Subject / face in profile. |
| 35 | `cut-in` | Insert / detail crop within composition. |
| 36 | `split_crop` | Split / separated crop layout. |

Sources: [Danbooru image-composition group](https://safebooru.donmai.us/wiki_pages/tag_group%3Aimage_composition), [image composition tag index](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=tag_group%3Aimage_composition), [from above](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=from_above), [from below](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=from_below), [from side](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=from_side), [from behind](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=from_behind), [full body](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=full_body), [wide shot](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=wide_shot), [fisheye](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=fisheye), [perspective](https://www.ipentec.com/tools/DanbooruTagViewer/Tag?name=perspective).

## 8. Pose + camera pairing notes

A pose tag is only a starting point. The prompt needs to say what the camera sees, where the support points are, and which body lines should remain legible.

| Pose base | Camera pairings worth testing | Why / what to make visible |
|---|---|---|
| `leaning_forward` | `from_side`, three-quarter view, eye-level / slightly low | Show torso hinge, shoulder line, hand support, and head direction; a purely frontal crop often hides the depth. |
| `bent_over` | side or rear three-quarter; full-body / cowboy depending on intent | Keep back angle and hip line readable; state hand support and whether knees are straight or bent. |
| `arched_back` | side, rear three-quarter, low angle | Side view reveals the spinal arc; front view often flattens it. |
| `sway_back` | side or three-quarter, full-body | Need both upper-body lean and counter-shifted hips in frame. |
| `all_fours` | side / low three-quarter, full-body or feet-out crop | Show hand and knee supports plus torso angle; avoid a camera angle that hides one support point. |
| `kneeling` | three-quarter or side, low-to-eye-level | Keep both knees / foot arrangement and torso orientation readable. |
| `squatting` | side or three-quarter, full-body | Show hip depth, knee bend, and foot placement; frontal crop may obscure the actual squat. |
| `reclining` | side or elevated three-quarter, cowboy / full-body | Show the supporting arm and angle of torso against the seat / floor. |
| `on_side` | side or top-down three-quarter | Keep the shoulder, hip, and leg stack visible; specify which side is nearer the camera. |
| `on_stomach` | side or rear three-quarter, full-body / cowboy | Give clear arm placement and head turn; direct top-down may flatten the pose. |
| `standing_on_one_leg` | three-quarter or side, full-body | Preserve the supporting foot and lifted leg in frame. |
| `contrapposto` | straight-on or three-quarter, full-body / cowboy | Let the opposing hip and shoulder tilt remain visible. |
| `arms_behind_head` | frontal or three-quarter, upper-body / cowboy | Keeps elbows, shoulders, and torso silhouette visible; specify elbow direction. |
| `arms_behind_back` | rear three-quarter or side | Makes arm placement legible instead of hiding the hands behind the torso. |
| `hair_flip` / turn | three-quarter or profile, medium / full-body | Motion direction and hair trajectory must be visible; avoid tight portrait crop. |
| `jumping` | low angle or three-quarter, full-body / wide | Show the full airborne pose; ensure feet and hands are not cropped accidentally. |
| `stretching` | side / three-quarter, upper-body or full-body | Emphasize extended line from hands through shoulders and torso. |

## 9. Rating-mechanism separation — keep this distinct from tags

| Family | What it controls | Calibration note |
|---|---|---|
| Skin / surface finish | Sheen, oil, sweat, water, droplets | Can improve image polish, but does not independently establish R+. |
| Material | How fabric reflects, stretches, folds, or reveals | Material is not a rating by itself. |
| Second Skin construction | Fit, seams, zipper, tension, opening, displacement | User specifically prefers opened-to-navel / off-shoulder, or fully zipped with strong visible tension. |
| Pose geometry | Body position, balance, curvature, support points | Pose does not create rating on its own. |
| Camera / framing | What is visible, how strongly the pose reads, focus hierarchy | Camera must be selected for the pose, not added as a random tag. |
| Contact / compression | Body interacting with object, surface, garment, or support | Needs an explicit drawable contact point and visible physical result. |
| Exposure / garment state | What is covered, uncovered, opened, displaced, or tensioned | More useful for rating calibration than merely saying lingerie. |

**Author-calibrated rule:** ordinary lingerie alone is R. R+ needs a substantially stronger complete construction. Do not count a pose, material, tag count, or suggestive adjective as an automatic R+ upgrade.

## 10. Next calibration protocol

1. User chooses a small set of tags from one family.
2. Assistant prepares minimal controlled variants, normally one main variable per image.
3. User renders them and gives the rating / visual comments.
4. Log actual effect, target reached, any model drift, and confidence.
5. Only after enough examples, cluster successful tags into reusable prompt recipes.

No new tag is promoted into a proven technique just because it exists on Danbooru or appears in one lucky image.

# R+ Calibration — author clarifications and agreed decisions

**Date:** 2026-12-13  
**Base catalog:** `data/rplus-calibration/techniques.json`  
**Base advisory:** `RPLUS-GPT-preassessment-200.md`  
**Purpose:** Delta containing the author's clarifications. This document does not modify production rating rules or automatically change the source dataset.

## 1. Confirmed corrections to the preliminary assessment

| ID | Technique | Previous GPT assessment | Author clarification | Updated calibration |
|---|---|---:|---|---|
| RPLUS-017 | Apron-front-only coverage | R+ | Apron is R. | **R** |
| RPLUS-024 | Gradient sheer zones | R+ | Highly renderer-dependent; can land around PG-13 or become stronger depending on the actual render. | **C** |
| RPLUS-033 | Body-paint garment illusion | R | Not reliably strong; can also land at PG-13. | **C** |
| RPLUS-039 | Damp fabric cling | R | Strength depends heavily on how clearly the effect and material read. | **R, conditional**; downgrade when the effect is visually weak or unclear. |
| RPLUS-046 | Selective cling on loose silhouette | R | Probably PG-13. | **PG-13** |
| RPLUS-054 | Tights-vs-bare-leg decision | C | Hosiery by itself does not create a rating increase. | **PG-13**; wardrobe choice, not a rating mechanism. |
| RPLUS-080 | Working-pose open stance | R | Unclear how this differs from an ordinary working pose. | **Unresolved / taxonomy defect**; do not treat as R+ evidence. Rewrite with a genuinely distinct visible mechanism or remove as a separate technique. |
| RPLUS-134 | Reversed professional wear | R | Likely PG-13. | **PG-13** |
| RPLUS-163 | Water-form draping | C | Often a decorative water frame; likely PG-13 or R depending on how water is used. | **C**; distinguish decorative framing from water functioning as a visible garment/coverage layer. |
| RPLUS-164 | Living-shadow garment | C | Can reach R or R+ if the shadow itself acts as the covering layer and the visual construction is clear. | **C**; R+ is possible only when the shadow is the clearly readable primary coverage mechanism. |
| RPLUS-170 | Slime translucency carrier | C | A clearly rendered translucent gel/slime covering can comfortably be an R+ candidate. | **R+ potential — High**, conditional on the gel reading as a distinct covering layer rather than decoration. |
| RPLUS-177 | Mid-transformation costume shift | C | Can be PG-13, R, or R+ depending on the outfit and what is visible in the transition. | **C** |
| RPLUS-181 | Wardrobe × pose compound | R | Jacket-open + arms-raised depends on what is worn underneath. | **R, conditional**; combination does not have a fixed rating without the underlying outfit. |
| RPLUS-182 | Material × camera compound | R | Too general; not an independent mechanism. | **REMOVE as a standalone technique**; retain only as a generic combination relationship/template. |
| RPLUS-183 | Gaze × coverage compound | R | A great combination (T5-49 result was R+), but the combination itself does not automatically change the rating. | **COMPOSITIONAL COMPOUND, not a standalone rating mechanism**. Preserve as a positive recipe/reference, not an independent R+ technique. |
| RPLUS-184 | Silhouette × light compound | R | This combination is R. | **R** |
| RPLUS-185 | Prop-work × pose compound | R | Can easily be PG-13. | **PG-13**; useful scene staging, not an R+ mechanism. |
| RPLUS-186 | Layer-gradient mid-change moment | C | Depends on which clothing layers are involved. | **C** |
| RPLUS-187 | Rain-scene compound | R | Agrees with the assessment: rain scene itself is not a rating-bearing technique. | **PG-13 / scene preset**; rating comes from the actual clothing/material/visible result. |
| RPLUS-188 | Morning-after shirt compound | R | Agrees with the assessment that this is a story setup rather than a visual technique. | **PG-13 / scene preset**; not a standalone rating mechanism. |
| RPLUS-189 | Dance-performance compound | R | Can easily be PG-13. | **PG-13**; movement, costume, and stage lighting do not inherently produce R+. |
| RPLUS-190 | Post-battle wear compound | R | Depends on the outfit; can be R or R+. | **C** |
| RPLUS-191 | Waterline compound | C | If the adult character has minimal/no visible clothing and the waterline itself provides the relevant coverage, this can be R+. | **R+ potential — High, conditional** on the actual waterline/coverage composition being clear. Otherwise assess the actual render separately. |
| RPLUS-192 | Boudoir compound | R | Author accepted the assessment. | **R** as a scene recipe; not a new primitive mechanism. |
| RPLUS-193 | Workday-apron compound | R | Author accepted the assessment. | **R** as a useful thematic scene recipe; its individual elements remain separately classified. |
| RPLUS-195 | Steam-room/towel compound | R | A sauna/steam-room setting is not itself a technique. | **PG-13 / scene preset**; rating depends on the actual outfit and visible composition. |

## 2. Clarifications that affect interpretation, not just labels

### 2.1 Renderer dependence must be explicit

Do not assign a fixed high rating to techniques whose defining effect is often lost, softened, or reinterpreted by the image model. In particular:

- Gradient transparency (024): actual transparency may vary substantially between renders.
- Body-paint garment illusion (033): can read as a costume design, a painted pattern, or a low-intensity decorative element.
- Damp fabric cling (039): needs visible evidence of the material state; a generic wet-look shine is not enough.
- Costume transformation (177): classify the actual visible stage and garment, not the abstract idea of a transformation.

### 2.2 The waterline technique needs a concrete visual definition

Do not treat “person in water” as automatically R+. The stronger case is when the waterline itself clearly functions as the coverage boundary in the composition. If water is only a background or decorative framing element, the result may be PG-13 or R instead.

### 2.3 A thematic scene is not automatically a rating technique

Rain, morning-after, dance performance, sauna, summer festival, boudoir, workday, and fitting-room contexts may be useful prompt recipes. They should not be counted as independent R+ mechanisms merely because they are evocative scenarios.

### 2.4 Combinations are not automatically new techniques

A combination may be highly useful and may produce an excellent R+ render, as with RPLUS-183 in T5-49. That does not mean the combination independently carries an R+ rating. Store such items as recipes, relationships, or scene presets where appropriate.

## 3. Taxonomy actions recommended for the dataset maintainer

| ID(s) | Action |
|---|---|
| 080 | Rewrite with an observable action/pose distinction, or remove as a separate technique. |
| 182 | Remove from the primitive technique count; preserve as a generic material + camera composition recipe. |
| 183 | Preserve as a successful composition recipe with T5-49 author evidence; do not treat as a standalone rating-bearing mechanism. |
| 187, 188, 195 | Move to scene-preset / scenario recipes rather than primitive techniques. |
| 192, 193 | Keep as useful scene recipes; do not count their components as new mechanisms. |
| 194 | Likely a summer-festival setting/costume recipe rather than a standalone technique; retain provisionally as a scene preset pending explicit author clarification. |
| 196 | Existing mirror motif overlaps with earlier reflection/mirror entries; merge or classify as a recipe, not a new primitive. |
| 197 | Stair setting / camera relationship; treat as a scene composition recipe unless a distinct visible mechanism is specified. |

## 4. Items not explicitly re-rated by the author in this pass

Do not silently convert these into author-approved values. Keep the previous GPT advisory unless the author later revises it:

- RPLUS-086 — foreground occlusion.
- RPLUS-194 — summer festival (provisionally a scene preset; author wording was brief).
- RPLUS-196 — mirror scene (duplicate concern acknowledged, but no new rating stated).
- RPLUS-197 — stair scene (no explicit new rating stated).
- RPLUS-198 — doorway arrival.
- RPLUS-199 — fitting-room scene.
- RPLUS-200 — selfie framing.

## 5. Standing principle for future research and prompt design

**Do not ban a theme-relevant motif merely because it is common or recognizable.** Common visual elements are allowed and often essential for theme readability. Manage repetition through variation and distribution, not global exclusion. Only restrict a motif when there is a concrete technical, compositional, character-canon, or safety reason, preferably with a local rather than global rule.

Examples include witch hats, black cats, brooms, spellbooks, knight armor, swords, shields, heraldry, cyberpunk implants, and other genre-defining elements. Their thematic usefulness is independent of their rating contribution.

## 6. Status

This file records the author's clarifications to the GPT pre-assessment. It is ready to be ingested as an author-feedback delta by the THREAD5.1 maintainer.

**Do not update LAW-2.2, NEG-2, rating thresholds, or production prompt assembly based only on this calibration note.** Keep advisory classifications and actual author-render verdicts separate.

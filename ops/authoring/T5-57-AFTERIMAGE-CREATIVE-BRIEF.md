# T5-57 — AFTERIMAGE: THE EYE KEEPS THE LIGHT

**Creative architecture / Draft 0.1 — for author review**  
**Mode:** CLOCK, ordinary production batch — NOT LAB  
**Structure:** 33 slots = 21 MAIN + 3 OC CANON + 9 EXP  
**Main theme:** AFTERIMAGE  
**Repository baseline checked:** `theuniqueballs/thread5.1`, `v2-beta`, HEAD `f20a0b637dbb2a0d64cd292b4237008d4705c960`  
**Important:** this document is a creative brief, not a production contract and not permission to run the builder or alter repository history.

---

## 0. Creative north star

### Theme promise

**The source is gone. The eye is still carrying it.**

AFTERIMAGE is not “neon”, “glowing eyes”, “light trails” or a generic cyberpunk palette. It is the perceptual residue left after a bright stimulus has ended: a shape, color, boundary or pulse that remains in the viewer’s visual field after the source has disappeared.

The central image is the moment after the event:

- the flash has fired and the room has gone dark;
- the sign has switched off, but its shape remains in the viewer’s perception;
- the beam has passed, but the eye still carries its geometry;
- the screen is black, while the viewer still sees the last icon;
- the first same-color imprint gives way to a complementary negative image;
- the imprint softens, breaks apart, loses its edges or seems to drift as the viewer changes gaze.

The batch should feel like **a collection of different ways light refuses to leave**, not a collection of girls standing in front of neon signs.

### Scientific guardrails for visual accuracy

1. A **positive afterimage** may briefly retain the source’s own hue and brightness character.
2. A **negative afterimage** commonly shifts toward complementary colors and can persist longer.
3. An afterimage is a perceptual effect; it is **not physically projected onto a wall, body, mirror or object**. A neutral wall or dark field can make it visible to the viewer, but the image is not literally painted on that surface.
4. Phosphor persistence on a CRT, film development in a darkroom, and sensor/display burn-in are useful thematic cousins, but they are **not the same mechanism** as a retinal afterimage. Any slot using one of these must make the distinction legible.
5. Do not hard-code “two seconds” as a universal duration. The visible persistence changes with stimulus intensity, exposure and adaptation state.

Reference basis: Exploratorium’s explanation of negative afterimages and apparent size; the 2023 review on photoreceptor adaptation and visual afterimages; the NASA Engineering Data Compendium’s distinction between fleeting positive and more durable complementary afterimages. Links are collected in §8.

### Visual grammar

**Use:**
- a source that has just stopped, been shuttered, extinguished, occluded or moved out of view;
- a clear perceptual cue: closed or squinting eyes, gaze redirected to a blank field, a hand shading vision, a subject pausing after the flash, or a remaining shape described as an afterimage in the visual field;
- complementary-color relationships where the concept requires a negative afterimage;
- varied shapes: ring, bar, grid, cross, window lattice, fan, crescent, stencil, signal glyph, burst, repeated pulse;
- varied source technologies and environments: camera flash, stage strobe, welding arc behind proper protection, floodlights, lighthouse optics, fireworks, stained glass, neon, train lighting, CRT, film projection, kiln hatch, aquarium bioluminescence;
- distinct scene actions and shot scales. Not every slot is an eye close-up.

**Avoid:**
- a literal ghost, duplicate person or second silhouette standing in the scene;
- repeating mirror/reflection/portrait/footprint/voice anomalies from T5-56;
- generic lens flare, bloom, glowing pupils or neon rain as substitutes for the afterimage concept;
- depicting every afterimage as a cyan transparent duplicate;
- showing a real light source still shining when the concept depends on its disappearance;
- claiming that a retinal afterimage is physically printed onto a wall or body;
- conflating CRT phosphor persistence or photographic chemistry with retinal adaptation;
- unsafe direct staring at the sun or unprotected welding arcs.

### Batch-level creative balance

- 21 MAIN concepts must be visibly distinct in **source, action, environment, geometry, palette, composition and emotional register**.
- Proposed planning split: **13 VOLT + 8 NICHE**. This is a planning target, not permission to falsify the VOLT floor or raise a requested rating to fit a table.
- Proposed MAIN R+ claims: **6 slots** (soft target 5–6, not an automatic grade).
- Actual rating is always the author’s render verdict; requested claim, machine advisory and rendered result remain separate.
- Use CLOCK, not LAB. The nine EXP slots are ordinary single-case experiments within the production batch, not a LAB batch.

---

## 1. OC CANON — three independent themes

The three OC topics are **independent from AFTERIMAGE**. They may share visual craft and production standards, but they must not be rewritten as “Afterimage variations” to force thematic unity.

The recent OC trios in T5-54, T5-55 and T5-56 were Sue/Sol/Dove, Zia/Nun Harrow/Nix and Liebe/Meine/Hana. The proposed T5-57 trio does not repeat those nine characters. All three selected characters have `locks.full = true` in the current cast projection and full corresponding entries in `data/appearance-locks.json`.

### P01 — Lua / GHOSTRUNNER / R+

**Topic:** GHOSTRUNNER R+  
**Core concept:** an original cyberpunk rooftop runner, not a copy of a named game character. She has just completed a vertical transfer across a dense megacity: one hand catches the edge of a service bridge, one foot finds the next ledge, and a single taut carbon-fibre courier tether cuts diagonally across the exposed upper torso. The tether is the functional carrier, not decorative cyberpunk spaghetti. Below her, the city’s route lights have just shut down; the last bright route marker remains only as a clean negative afterimage in her vision. The pose must read as a caught traversal beat, not a static pin-up.

**Composition:** waist-up / three-quarter action crop with the tether’s full visible path, contact points and tension legible; enough architecture to establish vertical height, but not a distant full-body shot that loses the carrier. Hard rim from one remaining maintenance lamp; deep black-blue city, restrained acid-lime route accents.

**R+ construction:** one carrier only — A6-style taut strap/tether across bare torso. State, endpoints, tension, contact and camera visibility must be written explicitly. No second carrier layered on top. The cable is a safety/route tether with real anchors, not floating decoration.

**Canon locks — preserve verbatim in identity/body planning:**
- very long straight obsidian-black hair with a faint purple sheen, side-swept bangs;
- pale icy grey almond eyes, half-lidded;
- fair cream skin with light freckles;
- curved ram-like horns (not straight antlers);
- thin serpentine tail (not legged or fluffy);
- small beauty mark on the right cheek;
- slender womanly body, soft settled breasts;
- black mourning dress is the canonical default wardrobe, so this scene’s technical runner outfit must be an explicit per-prompt wardrobe change, not a silent canon rewrite.

Do not invent an age marker, do not add an `adult woman` tag to her canon, do not straighten the horns, move the beauty mark or replace the tail. Her `adult_markers` list is empty; this brief does not add age metadata.

### P02 — Miyu / REMNANTS OF WAR / R

**Topic:** REMNANTS OF WAR  
**Core concept:** the war is over in this place, but its objects have not caught up. Miyu is in the remains of a field communications station: a fallen antenna mast, a split map case, a rain-darkened evacuation board, a silent field radio and one abandoned helmet. She kneels to lift a small stamped identity plate from the broken radio housing, not a weapon and not a trophy. A red signal lamp has gone dark; the blue status lamp is dead too. The image is about the quiet weight of what remains after the fighting, not combat spectacle.

**Composition:** medium three-quarter shot, low enough to read the scattered communications equipment and her hand lifting the plate. Wet concrete and cold dawn light; one small warm ember-like practical light can remain in the distance, but no active battle flash. No bodies, gore, wounds or action sequence.

**Canon locks — preserve verbatim:**
- long straight black hair, hime cut, blunt bangs, long sidelocks;
- heterochromia, left eye red and right eye blue — do not reverse, merge or recolor;
- warm light tan skin;
- sharp triangular anime fangs;
- slim elegant body, soft natural-set breasts.

The asymmetrical red/blue eyes should be visible when the angle allows, but do not distort the face merely to show both. Do not invent an age marker: Miyu’s `adult_markers` list is empty in the lock record. Keep the scene solemn and non-explicit; no sexualized war imagery.

### P03 — Mab / FUJIWARA FIRE — THE LACQUER GEISHA / R

**Topic:** a fire in the Fujiwara red-light district.  
**Core concept:** a fictionalized, stylized red-light quarter at night, not a claim of historical reconstruction. The fire is moving across a narrow street of timber façades, paper lanterns and lacquered signs. Mab appears as a geisha performer in a deliberately hard, architectural costume: not a soft kimono with random armor pasted on, but a coherent rigid couture shell.

**Costume architecture:**
- black lacquer outer plates with deep cinnabar-red inner faces;
- a stiff, high geometric collar that frames the head without hiding the face;
- segmented obi built like a rigid waist-plate;
- broad, structured sleeves held by visible internal ribs, with fan-like angular planes;
- layered lacquer skirt panels that keep a clean, sculptural silhouette;
- restrained charred-gold edging and a few metal kanzashi ornaments;
- no generic samurai helmet, no random plate-mail clutter, no soft floral kimono that defeats the “hard costume” brief.

**Action:** Mab is guiding an adult attendant out of a burning teahouse, holding a large rigid lacquer fan open as a windbreak against sparks while turning her head toward the escape lane. The fire should be a real scene partner: flame reflected in wet paving, smoke cutting the lantern row, one sign half-fallen, a roof edge shedding sparks. The costume remains readable against the fire rather than disappearing into a wall of orange.

**Canon locks — preserve verbatim:**
- glossy dark-brown doll curls, chin-to-shoulder length, uncanny fixed ringlets;
- pale glass-grey eyes, half-lidded, painted stillness;
- warm bisque porcelain skin, matte finish;
- small-boned doll frame with articulating joints;
- ball joints at elbows and knees;
- faint bisque seams at elbows and knees;
- fixed painted blush in two small circles;
- porcelain doll, not ordinary living skin; no pores, no subsurface glow, no visible breath.

The rigid geisha costume is an explicit outfit choice, not a change to Mab’s body or material. Her ball joints and bisque seams should remain visible where the composition exposes them. Do not replace her matte bisque porcelain with white face paint or a human skin shader. Do not add age metadata: her lock record has no adult markers.

---

## 2. MAIN — 21 distinct concepts

Slot IDs follow the standard structure: P04–P24 are the 21 MAIN slots. The six proposed R+ MAIN claims are P04, P07, P10, P14, P17 and P22. R+ construction below is a design intention, not a guaranteed rendered tier.

| Slot | Genre / claim | Working title | Core scene and action | Afterimage mechanism / visual hook |
|---|---|---|---|---|
| P04 | VOLT / R+ | **BLACK BOX — THE LAST GRID** | A black-box stage dancer freezes as the final strobe bank cuts out; her body is caught mid-turn, one hand still gripping the rig line. | A crossed rope harness is the single carrier (A20). The last strobe grid is gone; the afterimage is perceived as a geometric residue in her sight, not a luminous grid physically behind her. |
| P05 | NICHE / R | **ONE TAKE** | An analogue portrait photographer stands beside a softbox immediately after a single studio flash, lowering the camera and squinting. | Brief positive afterimage: the source’s pale shape initially persists in the same tonal family. Clean studio, softbox already dark. |
| P06 | VOLT / R | **ARC OFF** | A glass/metal workshop operator lowers a properly rated welding visor after the arc has stopped; the workpiece is now dark. | A compact blue-white negative imprint remains in her visual field. Safety visor stays part of the scene; do not show unprotected viewing of an active arc. |
| P07 | VOLT / R+ | **POCKET NEGATIVE** | An instant-photo booth operator has just fired the last flash and holds one compact instant print flat at chest height while the booth goes dark. | Small-object carrier (A5): the print is compact, held flat, bare skin visibly remains around it, face and torso are not hidden. The flash afterimage belongs to her perception, not the paper. |
| P08 | NICHE / SFW | **THE ROTATING BEACON** | A lighthouse keeper reaches the outside catwalk just after the rotating beacon has swept past the harbor. | A circular sweep remains as a fading perceptual arc; the real beam has moved on. Wide coastal composition, cold sea and one warm practical lamp. |
| P09 | VOLT / R | **EMPTY STADIUM** | A stadium technician finishes switching off the last floodlight bank after the crowd has left. | The rectangular lattice of stadium lamps remains in negative afterimage against the dark seating bowl. No duplicate lamps actually glowing. |
| P10 | VOLT / R+ | **PIT LANE — LIGHTS OUT** | A night-race mechanic steps out from under a service gantry after the starting lights have shut down; one hand still holds a grease-darkened rag. | Oil sheen + a single micro-cover construction (A26), not a full layered outfit stack. The red starting lights are extinguished; the afterimage is a compact row of residual red points. Industrial, oily, hard-edged composition. |
| P11 | NICHE / R | **STAINED GLASS** | A stained-glass conservator lifts a saturated panel out of a bright inspection frame and turns toward a neutral work wall. | Complementary color afterimage from a saturated glass field. The lead lines and panel geometry are on the glass; the residual color is in her sight. |
| P12 | VOLT / R | **FIREWORKS ABOVE THE RIVER** | A pyrotechnics technician watches the last shell finish over a dark river, then looks down to check the launch board. | A single burst resolves into a complementary ring/branching negative imprint. Distinguish the actual fading smoke from the perceptual afterimage. |
| P13 | VOLT / R | **NEON BLACKOUT** | A sign technician throws the main breaker on an oversized magenta shop sign; the street is suddenly grey and quiet. | The exact sign glyph remains briefly in a complementary greenish field in her vision. No physical neon ghost or wet-street reflection used as a substitute. |
| P14 | NICHE / R+ | **BACKSTAGE — TORN FINAL** | A stage performer has just finished a high-energy flash-photography finale; she turns away from the dead flash heads while gathering the surviving front panel of her costume. | Clothing-damage carrier (A14): one surviving torn strap/panel has a physically clear position and function. The afterimage is a rectangular flash-head imprint; it must not become a second costume silhouette. |
| P15 | VOLT / R | **NIGHT TRAIN** | A commuter stands between carriage doors as a long sequence of platform lights races past and the train enters a dark tunnel. | Repeating linear stimuli leave a measured cadence in her visual field. Composition uses window bands and carriage geometry, not a duplicate reflection. |
| P16 | NICHE / PG-13 | **THE LAST FRAME** | A cinema projectionist closes the shutter after the final frame and stands in the now-dark projection beam. | Last-frame persistence in the viewer’s vision; one simple high-contrast frame shape, not an actual film character appearing in the room. Keep it separate from CRT phosphor persistence. |
| P17 | VOLT / R+ | **LASER GALLERY — AFTER THE HEXAGON** | A light-installation performer leans against a low plinth as the gallery’s hard-edged laser sculpture powers down. | Forearm-under / shelf carrier (A23), with visible contact and clear support. The afterimage is a precise hexagonal geometry in her perceived field; the gallery itself is now dark. |
| P18 | VOLT / PG-13 | **PHOSPHOR** | An arcade operator switches off an old CRT cabinet; the screen’s last icon briefly clings to the glass while the room dims. | Explicitly distinguish two things: any faint residual screen glow is display/phosphor persistence; the separate, fading imprint in the operator’s vision is the retinal afterimage. The shot must let the viewer tell which is which. |
| P19 | NICHE / R | **FURNACE EYE** | A glass-furnace operator closes the kiln hatch and steps into the cooler workshop. | The bright oval of the hatch leaves a warm positive trace that transitions toward a complementary field. The kiln is closed; no active molten glow remains in the room. |
| P20 | VOLT / R | **CROSSWALK** | A traffic-signal maintenance worker stands in the empty intersection after testing the signal sequence and shutting it down. | The red circular signal is gone; its complementary negative shape lingers briefly as she looks toward a blank road sign. Minimal urban geometry, no literal floating traffic light. |
| P21 | NICHE / SFW | **BLUE AQUARIUM** | A diver in a public aquarium tunnel pauses after a bright bioluminescent display organism pulses and dims. | A soft blue-green positive trace fades into a muted complementary spot. Quiet underwater palette; avoid turning the subject into a glowing creature herself. |
| P22 | VOLT / R+ | **STEAM LAUNDRY — THE STRIP THAT STAYS** | A night-shift worker in a hot industrial laundry room switches off the long fluorescent strip; dense steam remains in the air. | A dense steam band is the carrier (A7): one continuous physical stripe across the torso, with visible density and edge. The afterimage of the fluorescent strip remains in her sight; it is not the steam glowing. |
| P23 | VOLT / R | **PINHOLE ECLIPSE** | An astronomy demonstrator folds down a pinhole projection screen after showing a solar crescent safely projected onto card. | The small projected crescent has disappeared from the card; its shape remains as a brief retinal imprint. Never depict her staring directly at the sun. |
| P24 | NICHE / SFW | **THE LAST LANTERN** | At a quiet paper-lantern festival close, the last row of lanterns is extinguished one by one; a craftswoman carries the extinguishing pole back through the empty lane. | Warm round positive traces fade into softer complementary spots. Gentle final note for the MAIN run; not another neon street scene. |

### Main-slot anti-duplication checks

- P05 is the short same-hue positive stage; P13 and P20 are complementary negative sign/signal shapes — their sources and compositions must differ.
- P16 is a film-projection perceptual memory; P18 is a device/phosphor comparison. They must not be written as the same “screen afterglow” prompt.
- P08 is a moving lighthouse sweep; P09 is a static array switched off; P15 is rhythmic lateral movement. Different geometry and camera grammar.
- P12 is an outdoor burst; P19 is a contained furnace aperture; P23 is a safe projected crescent. Different sources and actions.
- T5-56’s mirror lag, wrong footprints, portrait face, shadow double, cassette voice, empty dress and pane-face constructions are not to be recycled.

---

## 3. EXP — nine single-case investigations

**Rule:** one slot = one question = one primary variable = one visible POS expression. No automatic A/B pairs, no near-duplicate prompts and no “same image with one adjective changed” filler. The protocol is a single-case probe with a fixed control scene. `pos_expression` must appear literally in the final English POS, not only in the thesis or notes.

The first four EXP slots carry proposed R+ constructions; the remaining five are R / PG-13 single-case probes focused on perceptual fidelity. These are not a LAB batch: EXP means the nine standard experimental slots inside CLOCK.

### P25 — EXP-01 / COMPLEMENTARY HUE / R+

- **Question:** Does the image generator preserve a clear complementary hue relationship after the source disappears?
- **Primary variable:** hue polarity of the negative afterimage.
- **Fixed control:** one saturated cyan rectangular flash, neutral mid-grey field, single subject, source already off.
- **POS expression (verbatim):** `a warm amber negative afterimage matching the outline of the vanished cyan flash`
- **R+ carrier:** one narrow satin band across the bare torso (A3); carrier remains constant and is not the variable under test.
- **Expected:** the residual outline reads warm amber/orange against the neutral field, not cyan and not a generic white flare.
- **Falsification:** the trace remains cyan, becomes white bloom, or loses the source rectangle’s outline.
- **Author check:** color relationship first; then confirm the R+ carrier remains physically legible in the intended crop.

### P26 — EXP-02 / POSITIVE PHASE / R+

- **Question:** Can the very first positive afterimage be represented as a brief same-hue persistence rather than an immediate complementary negative?
- **Primary variable:** temporal phase of the afterimage (initial positive phase).
- **Fixed control:** one pale-cyan flash, source off, fixed dark neutral background, no repeated pulses.
- **POS expression (verbatim):** `the first afterimage briefly retaining the pale cyan hue of the vanished flash`
- **R+ carrier:** a few narrow medical dressing strips (A29), with one clear carrier layout; not a wound and no gore.
- **Expected:** the remaining imprint is still pale cyan and visibly belongs to the source’s first moments after extinction.
- **Falsification:** it immediately becomes orange/red, turns into a general glow or is confused with a second active lamp.
- **Author check:** distinguish same-hue persistence from the later negative phase; do not claim a universal duration.

### P27 — EXP-03 / EDGE RETENTION / R+

- **Question:** Does a sharply bounded afterimage remain recognisable when the source has vanished?
- **Primary variable:** edge sharpness of the residual shape.
- **Fixed control:** one compact white rectangular flash, neutral background, no motion and no additional light sources.
- **POS expression (verbatim):** `a sharply bounded rectangular afterimage with crisp edges`
- **R+ carrier:** an untied performance top held in place only by the subject’s hands (A28); keep the construction readable and the hand placement explicit.
- **Expected:** the afterimage border remains crisp enough to identify as a rectangle, not a diffuse cloud.
- **Falsification:** the edges dissolve into bloom, or the afterimage is mistaken for a physical glowing panel.
- **Author check:** border fidelity, source-off clarity, and whether the chosen framing keeps the carrier in view.

### P28 — EXP-04 / GEOMETRIC CUTOUTS / R+

- **Question:** Can the afterimage preserve the negative spaces inside a simple stencil, rather than collapsing into one solid blob?
- **Primary variable:** retention of internal cutouts in the afterimage silhouette.
- **Fixed control:** one bright stencil with two clearly separated interior openings, one exposure, plain background.
- **POS expression (verbatim):** `the afterimage preserving both inner cutouts of the vanished geometric stencil`
- **R+ carrier:** one stiff underband construction with a clean visible edge (A12); use one carrier only.
- **Expected:** the outer contour and both internal openings remain distinct in the residual image.
- **Falsification:** the openings fill in, merge or disappear; the afterimage becomes an undifferentiated patch.
- **Author check:** count the openings; do not add decorative light shapes that could be mistaken for them.

### P29 — EXP-05 / PULSE COUNT / R

- **Question:** Does the image preserve the count and spacing of repeated light pulses as a short sequence of residual marks?
- **Primary variable:** number of identical flashes in the source sequence.
- **Fixed control:** same source shape, same hue, same spacing, same camera and background; only the pulse count changes in the stated protocol.
- **POS expression (verbatim):** `three evenly spaced residual afterimage rings from three successive flashes`
- **Expected:** three distinct, evenly spaced residual rings; not one ring and not an arbitrary cluster.
- **Falsification:** the count is wrong, the rings merge into one blob, or the source appears still active.
- **Author check:** count exactly three; keep the rings in one visual field, not as floating physical objects.

### P30 — EXP-06 / GAZE ANCHOR / R

- **Question:** Does the afterimage remain tied to the viewer’s visual field when the subject redirects her gaze to a blank surface?
- **Primary variable:** gaze direction after source offset.
- **Fixed control:** one stationary light glyph, source fully off, neutral wall, same subject and camera.
- **POS expression (verbatim):** `the afterimage remaining in her visual field as she turns her gaze toward the blank wall`
- **Expected:** the subject’s eyes and head show a clear shift of gaze, while the residual is described/perceived as part of her visual field, not painted onto the wall.
- **Falsification:** the afterimage is drawn as a physical wall decal, remains attached to the old source, or disappears with the gaze shift.
- **Author check:** source-off state, gaze direction and perceptual—not environmental—placement.

### P31 — EXP-07 / CONTRAST FIELD / R

- **Question:** Does a negative afterimage remain clearly legible against a neutral mid-grey field without extra glow effects?
- **Primary variable:** background luminance behind the afterimage.
- **Fixed control:** one saturated magenta source, one afterimage shape, fixed subject and camera; neutral mid-grey is the planned landing field.
- **POS expression (verbatim):** `a single complementary green afterimage legible against a neutral mid-grey field`
- **Expected:** the complementary green shape reads cleanly without a halo or additional light source.
- **Falsification:** the shape is washed out, turns white, or requires visible neon/bloom to be understood.
- **Author check:** contrast, hue and the absence of a still-active source.

### P32 — EXP-08 / APPARENT DISTANCE / R

- **Question:** Can the image communicate that the perceived size of an afterimage changes with the distance of the surface it is interpreted against, while the retinal imprint itself is not physically changing?
- **Primary variable:** perceived distance of the background plane.
- **Fixed control:** one stable retinal imprint, unchanged source and unchanged viewing subject; no second flash or second afterimage.
- **POS expression (verbatim):** `the same retinal afterimage perceived larger against a distant wall than against her nearby hand`
- **Expected:** the frame communicates the near-hand / far-wall depth relationship as a perceptual size interpretation, not as a shape physically expanding or being projected onto both surfaces.
- **Falsification:** the image shows two separate afterimages, a physically expanding symbol, or the hand/wall relationship is too unclear to inspect.
- **Author check:** this is a subtle perceptual test. If the single frame cannot express it cleanly, mark it inconclusive rather than inventing a second condition.

### P33 — EXP-09 / RETINA VS PHOSPHOR / PG-13

- **Question:** Can the prompt distinguish an afterimage in the viewer’s perception from actual residual phosphor glow on a display?
- **Primary variable:** location of the residual trace (visual perception versus device surface).
- **Fixed control:** one CRT icon, screen powered fully off, one subject looking away from the screen.
- **POS expression (verbatim):** `the CRT screen completely black while the viewer still perceives the former icon as an afterimage`
- **Expected:** the screen is unambiguously black; the remaining image is only the viewer’s perceptual residue.
- **Falsification:** the CRT itself still glows, the icon remains visibly drawn on the glass, or the prompt describes both effects as the same mechanism.
- **Author check:** device surface black; afterimage belongs to the viewer. Keep this slot PG-13 / technical rather than adding an unrelated R+ carrier.

---

## 4. R+ composition governance

The six MAIN R+ claims and four R+ EXP constructions are intentionally varied. They are **not** a quota guarantee and must not be flattened into a shared phrase template.

For every R+ concept, the planning sheet must answer individually:

1. **Carrier:** what exact object/material is doing the work?
2. **State and position:** where is it, how is it held, tied, stretched, pressed or caught?
3. **Body connection:** what visible contact, tension, pressure or support makes the arrangement physically credible?
4. **Readability:** what camera distance and angle let a single glance identify the carrier and its state?
5. **Scene support:** what action, light, material or environment reinforces the read without obscuring it?

No duplicate stack of carriers “for safety”. No paste-first default. No oversized object hiding the face and torso. For object carriers, keep the object compact and show bare edges around it. The final crop must actually include the carrier.

**R+ claims remain claims.** `rating_evidence` / advisory may be recorded honestly, but the author’s rendered verdict is final. No automatic R+ by technique ID, Oracle score, prompt wording or slot count.

---

## 5. Production instructions for the next technical phase

This section is deliberately a hand-off boundary, not a permission to start writing the batch into the repository.

- Use **T5-57**, standard structure 33 = 21 MAIN + 3 OC CANON + 9 EXP.
- Mode **CLOCK**. Do not set LAB flags or convert this to a lab batch.
- Main theme text and the three OC topics must remain separately traceable. OC topic assignments are not to be homogenized into AFTERIMAGE.
- Use the currently active production path and current contract conventions: `visual_recipe_apply = true`, `species_pos_wiring = true`, `neg_epoch = NEG-2`, current LAW / Species epochs exactly as supported by the live branch. Do not invent new epochs or registry IDs.
- Every Visual Recipe reference must resolve in current registries. `mechanic_ids`, `technique_ids`, `variant_refs`, `combination_refs`, `route_refs` and `expected_outcome` must be grounded in actual available entries. No invented IDs.
- Keep the 220-word final POS hard budget. Count after all wiring. No silent trimming and no relabelling an over-budget slot as acceptable.
- Preserve full OC locks in the final POS/NEG. Do not add age metadata where the canon lock has none. Do not rewrite OC canon fields or wardrobe defaults globally.
- EXP must have one primary variable, an exact English `pos_expression` in final POS, a fixed control, expected result, observable criterion and explicit falsification. No automatic pairs.
- Build the brief → slot → prompt traceability matrix before any builder run. `AUTHOR_LOCKED` values must be compared to the actual contract values, not just checked for presence. A missing or mismatched matrix must HOLD, not silently pass.
- Each WARN / LAW finding needs an explicit disposition; unresolved items remain HOLD under the project’s documented policy.
- Keep this creative work outside `batches/T5-57/` until the traceability and readiness blockers are genuinely closed or an explicitly approved isolated authoring route is established.
- Do not modify T5-56, any other frozen historical batch, historical reports, ratings, verdicts or render observations.
- No new Git branch. Work only on `v2-beta` after authorization. Commit + push each approved stage, verify the remote SHA after each stage, and report only verified remote state.

### Known engineering blockers carried forward from the hardening audit

1. `validate_traceability()` does not yet compare all `AUTHOR_LOCKED` values to the contract and does not fully enforce batch/brief identity. Missing traceability can still be treated as informational in some build paths.
2. Readiness disposition helper exists but is not actually used to resolve LAW findings; WARN disposition processing is incomplete.
3. GitHub Actions workflow is still only a `.yml.txt` draft under `ops/hardening/`; it is not installed as `.github/workflows/ci.yml` and no Actions run exists.
4. LAW CLI does not yet surface the final POS budget even though the preparation layer computes it.
5. EXP atomicity / R+ composition remain heuristic checks, not semantic proofs.
6. UI/runtime E2E was not completed; no dependencies should be installed without explicit approval.

These are not reasons to abandon creative planning. They are reasons not to mistake a creative brief or a local green test report for a production-safe batch build.

---

## 6. Author review checklist

- [ ] Main-theme north star and title approved.
- [ ] P01 Lua / Ghostrunner R+ approved; canon locks remain intact.
- [ ] P02 Miyu / Remnants of War approved; war-aftermath tone and canon eyes/hair approved.
- [ ] P03 Mab / Fujiwara Fire approved; hard geisha costume architecture approved.
- [ ] 21 MAIN concepts reviewed for distinctness; no Skinwalker/T5-56 concept recycling.
- [ ] Six MAIN R+ proposals reviewed; carrier mechanics and framing are individually credible.
- [ ] Nine EXP questions reviewed; each tests one distinct variable and has a useful falsification condition.
- [ ] Proposed 13 VOLT / 8 NICHE split accepted or revised without breaking the VOLT floor.
- [ ] Only after creative approval and engineering blocker closure: prepare the production traceability matrix and hand off to Ilon for technical assembly.

---

## 7. Source notes

### Repository sources checked

- `README.md` — standard structure, independent OC topics, rotation rules, CLOCK/LAB distinction, NEG-2 and R+ guidance.
- `docs/RPLUS-COMPOSITION-PLAYBOOK.md` — five questions for R+ composition; anti-template and carrier-diversity rules.
- `docs/EXP-DESIGN-PRINCIPLES.md` — one EXP = one question = one variable; exact English POS expression; control, criterion and falsification; no automatic pairs.
- `docs/TRACEABILITY-SCHEMA.md` — author-locked field mapping and deviation records (implementation still has the audit gaps noted above).
- `data/characters.json`, `data/appearance-locks.json`, `data/cast/character-cards.json` — OC canon and essential-lock status for Lua, Miyu and Mab.
- `data/rplus-calibration/canon.json`, `data/rplus-pos-templates.json` and `data/rplus-calibration/techniques.json` — existing carrier mechanics and technique registry. Any final IDs must be checked again against the live branch during assembly.
- `batches/T5-54/contract.json`, `batches/T5-55/contract.json`, `batches/T5-56/contract.json` — recent OC rotation, contract shape and production conventions. T5-56 is reference-only and remains untouched.

### Scientific / educational references

- Exploratorium, **“Afterimage: Perception & Light Science Activity”** — explains negative afterimages, their retinal basis, and why perceived size may change with the apparent distance of the background: https://www.exploratorium.edu/snacks/afterimage
- **“Adaptation memory in photoreceptors: different mechanisms in rods and cones”** (2023, *Frontiers in Molecular Neuroscience*) — discussion of positive and negative afterimages and their changing color/time course: https://pmc.ncbi.nlm.nih.gov/articles/PMC10165083/
- Boff & Lincoln, **Engineering Data Compendium: Human Perception and Performance** (NASA/AAMRL, 1988) — distinguishes fleeting positive/homochromatic afterimages from typically more durable complementary afterimages: https://ntrs.nasa.gov/api/citations/19880019246/downloads/19880019246.pdf

---

**Status:** creative architecture drafted; not yet author-approved; not built; not pushed to the repository.

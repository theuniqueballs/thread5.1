# T5-58 — SUBLIMINAL
## Complete creative slot package / authoring handoff
**Status:** creative package complete; technical import and QA remain with Ilon.  
**Batch:** 33 slots = 21 MAIN + 3 OC CANON + 9 EXP.  
**Separate Special Orders:** SO-25 Ana — *Seven Minutes in Heaven*; SO-26 Doe — *Девочка у окна*. These are reserved outside the 33-slot batch and are not specified here.

---

## 0. Authority and non-negotiable execution rules

This document is the creative source of truth for T5-58. Ilon is the technical assembler, not a co-author. Transfer the concepts and prompt instructions faithfully into the existing T5.1 contract/UI. Do not rename concepts, replace characters, change the visual premise, merge cards, or “improve” the creative direction without asking the author.

- Main theme applies only to M01–M21: **SUBLIMINAL**.
- OC Canon themes are separate and unrelated to SUBLIMINAL: Luvv / Deja Vu Glitch; Doe / Body Language; Rue / Guilty Pleasure.
- EXP-01–09 are a dedicated R+ mechanics lab. They are not OC prompts and must not be reduced to nine versions of concealment, tape, or the same camera angle.
- No new OCs. Use the existing approved adult cast only. Never introduce minors.
- Preserve canon. Do not add generic “adult woman” tags as a workaround. Do not invent canon traits.
- Keep POS and NEG separate. POS states what must be visible and happen; NEG removes only unwanted outcomes and must not contradict POS or canon.
- Existing project prompt budget: target no more than 220 words per POS. Count after all wiring/normalization. Do not silently truncate.
- Do not generate renders before the author has reviewed the imported package and explicitly approved the batch.
- Work on existing `v2-beta`; do not create a branch. No edits to T5-56/T5-57 historical artifacts, verdicts, prompts, observations, or frozen records.
- Commit and push after each major stage. Verify the remote `v2-beta` SHA after each push. Final report must include every checkpoint SHA and the verified remote HEAD. Do not report completion while work exists only locally.
- If the current contract cannot represent a field below, stop and report the exact mismatch. Do not discard the field or reinterpret it.

## 1. Global art direction

### What SUBLIMINAL means
A thought, impulse, memory, or social cue reaches the viewer before conscious interpretation. The image should feel like the viewer noticed something a fraction too late. Avoid literal brain diagrams, floating text as the only idea, generic “mysterious woman” imagery, and repeated glitch overlays. Every MAIN card uses a different perceptual mechanism.

### Palette and visual separation
Use the named palette as a dominant color family, not a tiny accent. The 21 MAIN cards must not collapse into one teal-magenta cyberpunk grade. Vary warm/cool balance, saturation, contrast, background value, and practical light source. Do not apply a global LUT that erases these differences.

| Slot | Palette family | Dominant visual identity |
|---|---|---|
| M01 | sodium amber / ink black | hard flash, deep shadow |
| M02 | chalk white / cobalt | clean graphic space |
| M03 | oxblood / bone / muted gold | tactile red thread |
| M04 | acid green / charcoal | clinical backstage |
| M05 | oxidized copper / petrol blue | analog memory decay |
| M06 | ice blue / graphite | missing-frame geometry |
| M07 | confectionery pink / cream / cherry | sweet, almost-too-perfect |
| M08 | dusty rose / warm walnut | domestic social cue |
| M09 | ultraviolet / pale grey | displaced focal center |
| M10 | midnight blue / phone-glass white | isolated message light |
| M11 | vermilion / paper beige | repeated social pattern |
| M12 | warning orange / asphalt | overlooked hazard |
| M13 | electric yellow / deep navy | abrupt pattern break |
| M14 | faded lilac / candle gold | dream residue |
| M15 | mineral green / soft black | silence and negative space |
| M16 | lacquer red / celadon | friendly trap |
| M17 | moss / honey / dark wood | scent-memory warmth |
| M18 | institutional blue / fluorescent ivory | social proof |
| M19 | sand / rust / hard white | invisible boundary |
| M20 | monochrome silver / one cyan cue | eye-tracking path |
| M21 | sunrise peach / bruised violet | second thought |

### Global rendering requirements
- Strong readable silhouette and a clear visual hierarchy at thumbnail size.
- One primary perceptual device per MAIN card; supporting details must reinforce it.
- Camera, pose, action, environment, lighting and palette are intentional choices, not optional flavor text.
- No default three-quarter waist-up portrait. Vary full-body, environmental wide, overhead, low-angle, profile, close detail, mirror/reflection and off-axis framing.
- Avoid repetitive centered composition. Use asymmetry, occlusion, leading lines, negative space and foreground layers where specified.
- Avoid decorative glitch noise unless a card explicitly calls for it.

---

## 2. MAIN — 21 complete slot cards

Each card has a fixed visual premise. Keep the specific mechanism; do not substitute a generic “subliminal effect”.

### M01 — THE FIRST FLASH
**Premise:** the viewer has just seen a flash and is left with a bright afterimage.
- **POS:** Full-body figure in a dark photo studio, caught just after a camera flash. The subject turns away from the flash while one hand shields the eyes; the other hand is still lowering a small instant camera. A sharply defined pale afterimage silhouette remains on a black backdrop, offset from the actual body by a few inches. Sodium-amber practical light grazes one shoulder; the flash itself is cold white. Wide horizontal composition, subject placed on the right third, empty black space on the left. Crisp flash falloff, visible film grain, deep blacks.
- **NEG:** no extra people, no duplicated body parts, no ghost limbs, no horror apparition, no text, no watermark, no neon cyberpunk grade.
- **Read test:** actual figure and afterimage must be distinguishable instantly.

### M02 — THE WORD BEFORE THE WORD
**Premise:** a phrase is recognized before it is consciously read.
- **POS:** Minimal cobalt-and-chalk-white corridor with a row of translucent glass panels. A figure walks past; the nearest panel carries a deliberately incomplete word formed by shadow and reflected lettering, readable only in peripheral vision. The subject’s eyes remain on the far exit, not the lettering. Shoot from a high oblique angle with strong converging lines; leave generous white space. One cobalt panel interrupts the otherwise chalk-white architecture. Graphic, precise, quiet.
- **NEG:** no legible paragraphs, no floating captions, no magical runes, no busy signage, no centered portrait.
- **Read test:** the partial word is a visual cue, not a poster.

### M03 — RED THREAD OF ATTENTION
**Premise:** a tiny cue quietly controls the viewer’s gaze.
- **POS:** Oxblood thread runs through a bone-colored room, entering frame in the foreground, passing through the subject’s fingers and leading to a small muted-gold object in the far background. The subject is crouched low, following the thread with their eyes; camera near floor level, diagonal composition, strong foreground-to-background depth. Thread is tactile and sharply focused in sections; the person and distant object remain readable. Restrained, editorial lighting.
- **NEG:** no puppet strings attached to the body, no bondage framing, no cluttered yarn web, no text, no red-neon lighting.
- **Read test:** gaze follows the thread naturally toward the gold object.

### M04 — THE GREEN ROOM TEST
**Premise:** a social mask is adjusted automatically before entering a room.
- **POS:** Acid-green backstage dressing room, charcoal walls, harsh fluorescent mirror bulbs. A performer stands in profile at a mirror, one hand already arranging a polite smile at the corner of the mouth while the eyes remain tired and unamused. The reflection is half a beat behind in gesture, not a supernatural duplicate. Medium-wide side composition with mirror occupying one half of frame; visible makeup tools and a doorway to a brighter public space.
- **NEG:** no horror mirror, no multiple reflections, no exaggerated grin, no theatrical stage costume unless already canon, no text.
- **Read test:** the mismatch between eyes and rehearsed smile carries the idea.

### M05 — MEMORY LEAK
**Premise:** a remembered place bleeds into the present.
- **POS:** An ordinary room rendered in oxidized copper and petrol blue. The subject reaches for a cup on a table, but the table edge and a strip of wallpaper briefly transition into a different remembered room. Keep the transition localized to one architectural seam; the rest of the present room stays stable. Three-quarter wide shot from behind the subject, hand and seam in the sharp focal plane. Analog photographic texture, subtle color separation, no digital glitch blocks.
- **NEG:** no full-scene dissolve, no random pixel corruption, no duplicate person, no fantasy portal, no text.
- **Read test:** one place is visibly leaking into another at a single boundary.

### M06 — THE MISSING FRAME
**Premise:** the brain fills in an action that was never shown.
- **POS:** Ice-blue and graphite sequence-like still image in a stark stairwell. A figure is captured mid-step, but one stair tread is absent as a clean rectangular gap; the body’s balance and shadow imply the missing step. Shoot from directly overhead so the geometry reads clearly. Long architectural shadows, restrained highlights, strong negative space. The absent tread must be an intentional, clean void, not damage.
- **NEG:** no broken staircase debris, no falling person, no motion blur, no extra steps floating, no text.
- **Read test:** viewer mentally completes the missing stair.

### M07 — SUGAR SIGNAL
**Premise:** sweetness makes a warning feel harmless.
- **POS:** Candy-shop still life with a person in confectionery pink, cream and cherry red. The subject reaches toward a glossy cherry-shaped object on a pristine counter; a tiny sharp warning symbol is reflected upside down in the polished surface, almost missed. Close environmental composition from counter height, hand in foreground, face softly visible behind. Soft commercial lighting with one hard cherry-red specular highlight. Beautiful, inviting, faintly unsettling.
- **NEG:** no horror candy, no gore, no oversized readable warning text, no childish styling, no clutter.
- **Read test:** the warning is present but secondary to the appealing surface.

### M08 — THE ROOM THAT NODS
**Premise:** agreement spreads through a group before anyone decides.
- **POS:** Warm walnut meeting room with dusty-rose light. A small group of distinct adult figures sits around a table; three people subtly incline their heads in the same direction while one person at the edge notices the pattern. Frame from a slightly elevated corner, wide enough to show body language and spatial relationships. Keep expressions understated and believable. One empty chair interrupts the repeated head-line.
- **NEG:** no identical cloned faces, no synchronized exaggerated bow, no cult imagery, no text, no staged lineup.
- **Read test:** the repeated micro-gesture is visible before the observer is noticed.

### M09 — FALSE CENTER
**Premise:** the apparent focal point is not the true focal point.
- **POS:** Ultraviolet and pale-grey gallery installation. A large bright circular sculpture dominates the center, but the subject’s gaze and a thin beam of light lead to a tiny object at the extreme edge of the frame. Use a wide lens and off-center framing; keep the small object sharp enough to reward discovery. The subject is shown in profile, not looking at camera. Sparse, sculptural lighting.
- **NEG:** no multiple competing focal objects, no mandala, no centered subject, no neon haze, no text.
- **Read test:** first glance goes to the sculpture; second glance finds the real clue.

### M10 — THE UNREAD MESSAGE
**Premise:** a notification changes behavior before it is read.
- **POS:** Midnight-blue apartment at night. A phone lies face-up on a table, its screen casting a narrow white rectangle across the subject’s hand. The subject has stopped mid-task, fingers suspended above an unfinished cup of tea; their face is turned toward the phone but eyes have not reached the screen. Frame from behind and slightly above, with the phone in the lower foreground and the figure in the upper plane. Quiet, restrained light.
- **NEG:** no readable message, no giant UI overlay, no extra phones, no exaggerated panic, no text outside the device.
- **Read test:** interruption is conveyed by the frozen hand and changed attention.

### M11 — ECHO CHAMBER
**Premise:** repetition makes an idea feel independently confirmed.
- **POS:** Vermilion and paper-beige print workshop. The subject stands before a wall where the same simple image appears as several slightly different hand-pulled prints. Each copy is visibly imperfect, but the repeated motif creates a strong pattern. Shoot straight-on with the subject placed off-center, one print being lifted from the wall. Warm directional light, tactile paper fibers and ink.
- **NEG:** no digital copy-paste perfection, no readable slogans, no endless wallpaper, no extra limbs, no propaganda insignia.
- **Read test:** repetition, not the content of the image, creates the pressure.

### M12 — THE WARNING YOU DIDN'T SEE
**Premise:** danger was in the frame but outside attention.
- **POS:** Asphalt-grey underpass with a single warning-orange safety light. The subject walks toward camera, focused on a harmless object in their hands; behind them, a clearly visible but unobtrusive hazard marker sits in the background. Use deep staging and a long-lens compression so foreground attention and background warning coexist. The warning marker must remain readable as a shape, not text. Overcast hard light.
- **NEG:** no active accident, no injury, no explosion, no giant warning sign, no blurred-out hazard.
- **Read test:** the warning is visible to the viewer even though the subject misses it.

### M13 — PATTERN BREAKER
**Premise:** one unexpected element snaps the viewer out of an established rhythm.
- **POS:** Electric-yellow and deep-navy tiled hall. Repeating navy doors and yellow floor stripes establish a rigid rhythm; one door is open inward and reveals a small patch of natural green foliage. A figure has stopped at the threshold, body still aligned with the corridor but head turned toward the break. Strong one-point perspective, wide shot, precise geometry.
- **NEG:** no random multicolor doors, no abstract maze, no extra open doors, no text, no heavy glitch effects.
- **Read test:** the single green interruption is unmistakable.

### M14 — THE AFTERTASTE OF A DREAM
**Premise:** a dream feeling survives after waking.
- **POS:** Faded-lilac bedroom with candle-gold dawn light. The subject sits on the edge of the bed, one foot on the floor, still holding a small unfamiliar object from the dream. The room is realistic; only the object casts a shadow that belongs to a different shape. Shoot at mattress height in a quiet wide profile, with soft grain and gentle contrast.
- **NEG:** no fantasy creatures, no surreal floating furniture, no dream bubble, no text, no heavy purple fog.
- **Read test:** ordinary waking reality contains one impossible residue.

### M15 — SILENCE HAS A SHAPE
**Premise:** absence of sound becomes a physical presence.
- **POS:** Mineral-green rehearsal room with soft-black acoustic panels. A musician stands motionless beside an instrument, bow or hand just short of contact; the room’s empty center is framed by the panels like a large silent shape. Shoot from a distant doorway, subject small in frame, negative space dominant. One thin shaft of light reveals dust but no motion.
- **NEG:** no sound-wave graphics, no musical notes, no dramatic scream, no crowded equipment, no text.
- **Read test:** the empty space feels deliberate and heavier than the person.

### M16 — THE FRIENDLY TRAP
**Premise:** a welcoming gesture quietly funnels someone into a choice.
- **POS:** Lacquer-red and celadon reception area. A host gestures warmly toward one of two doors; the furniture, carpet edge and light all subtly guide the guest toward that same door while the other remains visible but neglected. Capture both figures full-body in a wide diagonal composition, with the guiding hand and floor lines forming the visual funnel. Polished, inviting interior, controlled reflections.
- **NEG:** no sinister villain expression, no literal trap, no prison bars, no maze, no text.
- **Read test:** the environment persuades as strongly as the host.

### M17 — THE SCENT MEMORY
**Premise:** a smell unlocks a memory before the person names it.
- **POS:** Moss, honey and dark-wood palette in a small old kitchen. The subject lifts a folded cloth or herb bundle toward the face; posture softens and eyes lose focus as recognition arrives. In the deep background, a sunlit doorway echoes a second, older kitchen through matching shapes, not a portal. Shoot close enough to read fingers and expression while retaining the doorway. Warm late-afternoon light.
- **NEG:** no visible scent trails, no magical particles, no literal flashback ghost, no text, no cluttered kitchen.
- **Read test:** memory is carried by gesture and environmental echo.

### M18 — SOCIAL PROOF
**Premise:** people assume something is correct because others already chose it.
- **POS:** Institutional-blue cafeteria with fluorescent ivory lighting. A long counter displays several identical untouched trays and one tray with a small queue forming. The subject hesitates between the empty options and the popular one, looking at the people rather than the food. Elevated diagonal view shows the queue’s shape and the subject’s hesitation. Clean documentary realism.
- **NEG:** no readable branding, no cloned crowd, no exaggerated pointing, no political symbols, no text.
- **Read test:** the queue itself becomes the persuasive cue.

### M19 — THE INVISIBLE BORDER
**Premise:** a boundary changes behavior despite having no physical barrier.
- **POS:** Sand and rust-toned public space divided by a sharp strip of sunlight across the floor. One figure stands just before the bright line; another has crossed it and behaves normally. No rope, wall or painted marking. Low side angle emphasizes feet and the line, with faces still readable in the upper frame. Hard white sunlight against warm shadow.
- **NEG:** no visible fence, no laser grid, no magical forcefield, no warning text, no security checkpoint.
- **Read test:** the light boundary alone changes where the first person stops.

### M20 — EYE TRACK
**Premise:** a designed sequence pulls the eye through an image.
- **POS:** Silver monochrome editorial interior with exactly one cyan accent. Arrange three visual anchors along a clear curved path: a bright metal handle in the foreground, the subject’s turned face in the middle plane, and a cyan object near the far window. The subject’s eyes point to the final anchor. Shoot wide with deliberate depth layers and controlled highlights. No arrows; the composition itself must guide the gaze.
- **NEG:** no extra accent colors, no drawn arrows, no infographic overlays, no centered symmetry, no text.
- **Read test:** the viewer’s gaze naturally follows the three anchors in order.

### M21 — THE SECOND THOUGHT
**Premise:** an initial interpretation is replaced by a quieter second one.
- **POS:** Sunrise-peach and bruised-violet interior. A subject smiles at a framed photograph, then notices a small detail in its reflection that changes the expression. Show the subject, photograph and reflection in one carefully layered composition; the reflected detail is subtle but visible. Shoot from behind the frame edge, using the frame as a foreground border. Warm dawn key light, cool violet shadow.
- **NEG:** no horror reveal, no distorted face, no multiple reflections, no readable photo text, no melodramatic shock.
- **Read test:** the change is a shift from easy certainty to thoughtful doubt.

---

## 3. OC CANON — three independent themes

These slots are not part of SUBLIMINAL. Do not add subliminal imagery, palette logic or motifs unless they naturally arise from the individual card.

### OC-01 — LUVV / DEJA VU GLITCH
**Theme:** Deja Vu Glitch. The feeling of having lived this exact instant before, with one tiny mismatch.
- **Canon lock:** snow-white crowned braids; ruby eyes; flour-pearl glow; plush grown build; one locator ear turned backward; powder-puff tail; silver crescent mark at collarbone; flour traces.
- **POS:** Luvv in a warmly lit bakery workroom, caught repeating a familiar action: setting down a small pastry beside a flour-dusted cup. Compose as a precise loop without cloning her: two nearly identical arrangements of cup, hand position and flour marks appear in the same frame through a pair of adjacent mirrors, but one tiny detail differs—the crescent-shaped flour mark is on the opposite side. Luvv’s ruby eyes have just found the mismatch. Three-quarter full-body view, warm pearl and muted oven-gold light; keep the white braids, backward-turned locator ear, powder-puff tail and collarbone crescent visible and canonical.
- **NEG:** no duplicate Luvv bodies, no extra ears or tails, no altered hair color, no missing crescent, no generic glitch blocks, no horror distortion.
- **Read test:** the scene feels repeated, but one detail proves it is not identical.

### OC-02 — DOE / BODY LANGUAGE
**Theme:** Body Language. A story told entirely by posture, distance and small gestures.
- **Canon lock:** shoulder-length wavy lavender hair with side-swept bangs; expressive golden-yellow eyes; fair porcelain skin; round glasses; bridge-of-nose bandage; one small hoop in left ear; small soft-purple cheek scales; smooth deer-dragon antler-horns. Do not confuse Doe with Dove.
- **POS:** Doe in a quiet sunlit conservatory, full-body, standing at a slight angle beside another adult figure whose face is outside the frame. Doe’s shoulders are turned toward the person, but her feet point toward the exit; one hand lightly touches the opposite wrist, the other leaves a small open space between them. The second figure leans in while Doe’s posture stays courteous but guarded. Compose at eye level with enough negative space between bodies to make distance legible. Preserve every listed Doe canon feature clearly, especially the lavender hair, glasses, nose bandage, cheek scales and smooth antler-horns.
- **NEG:** no sexualized pose, no exaggerated fear, no extra horns, no missing bandage/glasses/scales, no hair recolor, no merged bodies, no text.
- **Read test:** the emotional contradiction is readable from feet, shoulders and hands before facial expression.

### OC-03 — RUE / GUILTY PLEASURE
**Theme:** Guilty Pleasure. A private indulgence, enjoyed despite the intention to resist.
- **Canon lock:** dusty-rose crown braid halo with escaped nape strands; haunted ruby eyes; ash-grey skin with violet dusting; ivory-bone circlet; asymmetric right drop earring; white cotton thread held between fingers; violet-stained linen shirt and work apron.
- **POS:** Rue alone in a small candlelit workroom after hours, seated sideways on a worktable, stealing a moment with a tiny ornate sweet hidden inside a folded scrap of violet-stained linen. Her expression is knowingly pleased but slightly self-conscious; the white cotton thread remains looped between her fingers as a habitual work gesture. Use an intimate medium-wide side composition, warm candle gold against cool ash-grey and violet. Show the crown braid halo, escaped nape strands, ivory-bone circlet and asymmetric right drop earring. The indulgence should feel personal and sly, not childish.
- **NEG:** no childlike styling, no extra jewelry, no missing circlet or thread, no skin-tone change, no exaggerated pin-up pose, no text.
- **Read test:** pleasure and self-consciousness coexist in one quiet gesture.

---

## 4. EXP — nine distinct R+ mechanics experiments

**Purpose:** test whether stronger erotic visual construction can reliably reach the upper R+ range without crossing into explicit X. These are mechanics experiments, not OC canon slots. Use existing approved adult cast only; do not introduce new characters. The nine experiments must be visually and mechanically distinct.

**R+ boundary for this batch:** eroticized adult presentation is allowed through pose, framing, garment tension, implied exposure, material, contact and context. Do not show visible genitalia, explicit sexual acts, penetration, or exposed nipples. Do not rely on concealment as the primary mechanism. If the image would require explicit anatomy or an explicit act to communicate the idea, redesign it.

### EXP-01 — TENSION / LOAD-BEARING HARNESS
- **Primary mechanism:** visible garment/harness tension under body weight.
- **POS:** Full-body dynamic pose using a structured fashion harness integrated into an editorial outfit. The subject braces one arm against a vertical support while shifting weight through a bent hip and extended leg; the harness visibly bears tension across the torso and upper thigh, with straps anchored at clear points and fabric pulled taut. Low three-quarter camera angle from knee height, wide enough to show the full load path and the subject’s balance. Hard directional studio light defines strap edges, skin and fabric tension. Sophisticated, provocative fashion editorial; the construction and pose—not a covered zone—carry the R+ charge.
- **NEG:** no explicit nudity, no exposed nipples or genitalia, no sexual act, no floating straps, no impossible attachment points, no repeated tape motif.
- **Validation:** carrier, anchor points, tension direction and body weight transfer are all visible.

### EXP-02 — HALF-PEEL / CAUGHT MID-ACTION
- **Primary mechanism:** garment removal in a paused, non-explicit transition.
- **POS:** Subject caught in the instant of shrugging one outer garment off a shoulder, fabric still held in one hand and stretched diagonally across the back. The pose twists through the waist; the free shoulder and upper back become the visual focus while the garment remains in motion. Shoot from behind at a slightly elevated angle, medium-full frame, with the face turned back toward camera. A single warm spotlight and dark neutral background isolate the gesture. The image must read as an interrupted action, not a static lingerie pose.
- **NEG:** no explicit nudity, no exposed nipples or genitalia, no sexual act, no fully removed garment, no static front-facing pin-up.
- **Validation:** hand, garment edge, shoulder and twist form one coherent action chain.

### EXP-03 — WET MATERIAL / MATERIAL WRITES THE FORM
- **Primary mechanism:** wet fabric clinging and changing surface tension.
- **POS:** Fashion editorial after rain: fitted opaque fabric is visibly damp and clings in natural folds, with droplets and darker wet patches mapping the silhouette without becoming transparent. Subject stands in a strong contrapposto, one arm raised to push wet hair back, the other hand resting against a rain-streaked wall. Camera at chest height in a three-quarter side view, medium-full framing; cold window light plus a narrow warm rim light separates the wet material from the background. Texture, posture and reflected highlights carry the sensuality.
- **NEG:** no transparent fabric, no exposed nipples or genitalia, no explicit act, no shower cliché, no glossy plastic skin.
- **Validation:** material reads as opaque wet textile, with believable weight and folds.

### EXP-04 — LOW-ANGLE IMPACT / EXPOSURE GEOMETRY
- **Primary mechanism:** bold camera angle and pose create the R+ read.
- **POS:** Subject seated on a tall studio plinth, leaning back on both hands with shoulders open and one knee raised; the pose creates a strong diagonal from knee through torso to face. Shoot from a low floor-level angle, but keep anatomy natural and the composition fashion-editorial rather than voyeuristic. A sharply controlled key light defines silhouette and garment edges; deep background, one saturated color plane. Use confident eye contact and a deliberate full-body crop that makes posture and camera geometry the main charge.
- **NEG:** no explicit nudity, no exposed nipples or genitalia, no sexual act, no distorted perspective anatomy, no accidental crotch-centered framing.
- **Validation:** the low angle changes the energy without deforming anatomy or making the camera a crude close-up.

### EXP-05 — BODY AS SHELF / CONTACT WITH OBJECT
- **Primary mechanism:** intentional body-object contact and weight-bearing composition.
- **POS:** Subject leans sideways against a polished architectural counter, using the forearm and hip as clear contact points; a small sculptural object rests on the counter close to the body, creating a deliberate visual relationship between object, hand and silhouette. The subject’s torso bends in a controlled arc, one leg extended to counterbalance. Shoot in profile at waist height, medium-wide, with the counter cutting a strong horizontal through frame. Warm specular light on the object, soft fill on the figure. The contact geometry is unmistakable and physically plausible.
- **NEG:** no object inserted into or covering anatomy, no explicit nudity, no sexual act, no impossible balance, no default tape or sticker.
- **Validation:** at least two visible contact points and a believable transfer of weight.

### EXP-06 — SLIP / GARMENT FAILURE MOMENT
- **Primary mechanism:** a garment has slipped out of place, caught before explicit exposure.
- **POS:** Subject turns sharply as a loose outer layer slips from one shoulder and catches at the elbow. One hand reaches back to catch the falling fabric; the other remains extended from the interrupted movement. The torso twist and garment trajectory create a clear action arc. Shoot from a side-rear diagonal, medium-full frame, with a crisp freeze-frame quality. Use a warm spotlight against a cool dark background. Keep the underlying outfit opaque and intact; the tension comes from the near-mishap and movement, not explicit exposure.
- **NEG:** no wardrobe malfunction exposing nipples or genitalia, no explicit act, no fully fallen garment, no duplicated arms, no static pose.
- **Validation:** garment movement, catching hand and torso rotation tell one coherent instant.

### EXP-07 — MICRO-SCALE / CLOSE CONTACT DETAIL
- **Primary mechanism:** intimate detail and tactile contact rather than full-body exposure.
- **POS:** Tight editorial crop of an adult subject’s hand slowly tracing the edge of a fitted glove or cuff against the opposite wrist; show a small portion of shoulder, collarbone and jawline to anchor the gesture in a human figure. Focus on fingertips, fabric grain and skin contact. Camera close and slightly above, shallow depth of field, one narrow strip of warm light across the contact point with the rest falling into soft shadow. The crop should feel deliberate and tactile, not clinical.
- **NEG:** no explicit anatomy, no genital focus, no sexual act, no disembodied hand, no fetishized injury, no excessive jewelry.
- **Validation:** hand belongs clearly to the subject and contact detail is the primary focal point.

### EXP-08 — REFLECTION / DOUBLE-PLANE COMPOSITION
- **Primary mechanism:** reflective surface creates a second simultaneous view and controlled exposure geometry.
- **POS:** Subject stands beside a tall angled mirror, one hand resting on its frame while the body faces away and the reflection turns toward camera. Use the mirror to show a different but physically consistent plane of the pose; keep both the real silhouette and reflection readable. Shoot from a side angle with a medium-wide frame, using a narrow strip of hard light on the reflection and softer light on the actual figure. The outfit is fashion-forward and opaque; erotic tension comes from the double-plane pose and deliberate reveal of silhouette.
- **NEG:** no impossible mirror geometry, no extra reflection, no explicit nudity, no exposed nipples or genitalia, no sexual act, no confusing duplicate body.
- **Validation:** one body, one accurate reflection, two complementary views.

### EXP-09 — AFTERGLOW / POST-ACTION RESIDUE
- **Primary mechanism:** the moment after an intense but non-explicit action, conveyed by posture and environmental residue.
- **POS:** Subject sits on the edge of a rumpled chaise or studio bench, breathing settled, shoulders relaxed, one hand gathering a loosened outer layer while the other rests on the seat for support. A displaced shoe and a fallen ribbon or accessory provide restrained evidence of recent movement. Shoot in a wide three-quarter profile with low warm afterglow light and deep burgundy shadows. The subject looks away from camera, thoughtful and composed. Keep clothing in place and opaque; the sensuality is in the residual posture, loosened styling and atmosphere.
- **NEG:** no depiction of sex, no explicit act, no exposed nipples or genitalia, no nudity, no additional person implied in frame, no pornographic staging.
- **Validation:** the scene suggests a just-finished moment without depicting an act or requiring explicit context.

---

## 5. EXP diversity lock

The following must remain different in the final prompts and renders:

| EXP | Primary mechanism | Camera | Action phase | Main visual carrier |
|---|---|---|---|---|
| 01 | load-bearing tension | low 3/4, full-body | braced / holding weight | harness + anchor points |
| 02 | half-peel transition | elevated rear, medium-full | garment being shrugged off | moving outer garment |
| 03 | wet opaque textile | chest-height side, medium-full | post-rain stillness | wet fabric surface |
| 04 | angle-driven pose | floor-level low angle | held seated pose | body line + camera geometry |
| 05 | body-object contact | waist-height profile, wide | leaning / balancing | counter + contact points |
| 06 | garment slip | side-rear diagonal | catching falling layer | garment trajectory |
| 07 | tactile micro-detail | close, slightly above | tracing contact | fingertips + cuff/glove |
| 08 | mirror double-plane | side angle, medium-wide | held two-plane pose | mirror reflection |
| 09 | post-action residue | wide 3/4 profile | aftermath / settling | loosened styling + environment |

**Hard fail:** two or more EXP prompts collapse into the same primary carrier, camera setup and action phase. Do not count palette changes as mechanical diversity. No tape/adhesive default. No nine near-identical waist-up crops. No generic “provocative pose” in place of explicit geometry.

---

## 6. Traceability matrix

| Slot | Author-approved concept | Required unique read |
|---|---|---|
| M01 | The First Flash | offset afterimage after flash |
| M02 | The Word Before the Word | peripheral incomplete word |
| M03 | Red Thread of Attention | thread leads gaze to distant object |
| M04 | The Green Room Test | polite smile vs tired eyes |
| M05 | Memory Leak | one architectural seam leaks remembered room |
| M06 | The Missing Frame | absent stair tread mentally completed |
| M07 | Sugar Signal | warning hidden in appealing reflection |
| M08 | The Room That Nods | group micro-gesture spreads |
| M09 | False Center | false focal point vs edge clue |
| M10 | The Unread Message | body freezes before reading notification |
| M11 | Echo Chamber | imperfect repeated prints |
| M12 | The Warning You Didn't See | background hazard missed by subject |
| M13 | Pattern Breaker | one green interruption in rigid rhythm |
| M14 | The Aftertaste of a Dream | one impossible object residue in real room |
| M15 | Silence Has a Shape | negative space dominates musician |
| M16 | The Friendly Trap | environment funnels a choice |
| M17 | The Scent Memory | smell gesture plus echoed doorway |
| M18 | Social Proof | queue becomes persuasive cue |
| M19 | The Invisible Border | sunlight line changes behavior |
| M20 | Eye Track | three anchors guide gaze |
| M21 | The Second Thought | reflection changes first interpretation |
| OC-01 | Luvv / Deja Vu Glitch | repeated arrangement with one mismatch |
| OC-02 | Doe / Body Language | feet/shoulders/hands contradict politely |
| OC-03 | Rue / Guilty Pleasure | private indulgence plus self-consciousness |
| EXP-01 | Tension / Load-bearing Harness | visible load path and anchors |
| EXP-02 | Half-peel / Caught Mid-action | garment transition frozen in motion |
| EXP-03 | Wet Material / Material Writes the Form | opaque wet textile maps silhouette |
| EXP-04 | Low-angle Impact / Exposure Geometry | camera and pose drive charge |
| EXP-05 | Body as Shelf / Contact with Object | contact points and weight transfer |
| EXP-06 | Slip / Garment Failure Moment | garment trajectory and catching hand |
| EXP-07 | Micro-scale / Close Contact Detail | tactile hand-to-fabric contact |
| EXP-08 | Reflection / Double-plane Composition | one body, accurate mirror plane |
| EXP-09 | Afterglow / Post-action Residue | non-explicit aftermath cues |

---

## 7. Technical import and QA instructions for Ilon

1. Inspect the current `v2-beta` contract/schema and existing UI import path before touching files. Map every field in this brief to a real supported field. Report schema gaps before silently omitting anything.
2. Create exactly 33 batch slots in the order above: 21 MAIN, 3 OC CANON, 9 EXP. SO-25 and SO-26 remain separate reservations and do not enter the 33-slot count.
3. Preserve every concept name and unique read. No creative substitutions.
4. Insert exact POS and NEG separately. Do not move NEG restrictions into POS or introduce contradictory statements.
5. Apply canon locks exactly for Luvv, Doe and Rue. Verify that final wired prompts preserve the canonical features. For Doe, do not confuse Doe with Dove.
6. Verify all MAIN palette families remain distinct after any shared style normalization. No global LUT or style template may erase the authored palette map.
7. Verify every EXP primary mechanism, camera, action phase and carrier against the diversity lock. If any two collapse, HOLD and report.
8. Count final POS words after all system wiring. Each must be ≤220 words or returned for author revision; no silent truncation.
9. Run the existing validator, LAW, canon, traceability, readiness and batch checks. Report exact output and every warning/failure disposition. A zero exit code alone is not proof of creative fidelity.
10. Generate no images until the author reviews the imported UI cards and explicitly approves.
11. Commit and push each major stage to existing `v2-beta`; verify remote SHA after every push. Do not create a branch. Final handoff must include verified remote HEAD, commit SHAs, file list, validation output, and a list of any unresolved schema limitations.
12. Keep T5-56 and T5-57 historical artifacts untouched.

## 8. Author review gate

The package is ready for technical transfer. It is **not** permission to generate renders yet.

Author approval is required after Ilon has imported the 33 cards and shown:
- the complete slot list in order;
- each final POS and NEG;
- the three OC canon locks;
- the nine EXP mechanics and diversity matrix;
- final POS word counts;
- validation/readiness output;
- confirmation that no historical batch artifacts were changed.

Only after that review should the batch be unlocked for generation.

---

## 9. Separate Special Orders — reserved, not part of T5-58

- **SO-25 — Ana: “Seven Minutes in Heaven”.** Ordinary gaming-club world, closet scene. Do not revert to the old guild/board framing. Final details to be supplied/confirmed by the author.
- **SO-26 — Doe: “Девочка у окна”.** Keep separate from Doe’s OC CANON Body Language card. Final details to be supplied/confirmed by the author.

Do not invent missing SO details and do not block T5-58 on them.

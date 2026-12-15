<a id="english-summary"></a>

# Drawing review loop

[Versión en español](../../../es/skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md)

Review starts with what the image must communicate, not with the first defect someone points out. It works with or without an original. In an observation study, compare with the original. In a new drawing, check each trait against the relevant reference and the complete image against the brief. Do not measure resemblance that the brief does not require or apply every technique by default.

## Integrated reconstruction by area

**Divide the image for coverage, not to constrain thinking or painting.** Inventory the entire scene and keep states for each area and subpart (`fix`, `preserve`, `open`, `not applicable` with a reason). Start with the whole image to understand lighting, proportions and support; zoom in to read construction and material; zoom back out to the whole object and its neighbors to follow relationships. A crop is a window, not a boundary: widen it or change the framing if a fold, gradient, reflection, fiber, crossing or shadow extends beyond its edge. Switch scales again **before, during and after painting**. Do not force the edit to fit its first mask.

1. **Observe in depth before touching anything.** With reference and study separate, then registered if the views match, record each subpart's shape, orientation, scale, support and occlusion; local color, temperature and reflected color; light, halftones, form, contact and cast shadows; gradient start, end, direction, slope and width; and structural texture, grain, wear, sheen and joins. Record missing evidence and traits to keep intact. Map each discrepancy to its rubric ID and weight or log a gap. Do not call a user hint an independent observation.

   **Required fine-grained observation record before painting:** save the clean reference, a wider crop including neighbors, and native-resolution micro-crops of each junction or material change. In each view mark two anchors, proportions or widths along the part, and what occludes what. Follow each line, color change, highlight, fiber and shadow from origin to disappearance; where lighting changes, record comparable values and cross-sectional profiles at several points. Describe texture structure, density, direction and variation before choosing a brush. Mark each claim `observed / inferred / uncertain` with its evidence; zoom cannot create detail the source lacks. Inspect crop boundaries and return to the wider view to check continuity. Do not start the area until every applicable feature has a record and a visible test; if essential evidence is missing, open another authorized view or leave only that decision pending.

2. **Paint one complete area in a single candidate.** Define a visible change in how the area reads, not a pixel count. On an editable copy, address all failing cues together. Separate layers and a technical order are fine, but do not split the color, texture, lights, shadows and gradients of the same reconstruction across rounds. Rebuild an entire plane or junction where the cause requires it; protect what already works. An isolated adjustment may be a diagnostic control, not a substitute for the integrated candidate or evidence of area-level progress.
3. **Compare before adopting.** A = previous version, B = integrated reconstruction. Compare reference, A and B without guides at micro scale, at object scale with immediate surroundings and at final size. If there is a false seam, color jump or cut-off gradient, widen the inspection and recheck both sides. Use overlays for placement, clean side-by-side views for color and material, and difference maps only for extent. A critical unresolved feature cannot pass because another cue improved; retain the baseline when B does not read better or causes a regression.
4. **Turn each failure into a test for the next version.** Record `symptom → evidence → cause (observation / hypothesis / execution / integration / validation) → rule to change → regression check → result`. Separate rules present but skipped, incorrect guidance and missing guidance. After an integrated candidate fails, re-observe and change the mechanism before trying another intensity variation. Record whether the check prevents the same failure without hints; documenting a rule does not demonstrate transfer.

**Control test:** a fold reads as a stripe and its weave stops abruptly. Merely darkening the stripe or adding uniform weave fails. One candidate must show ridge, trough and fall; color and halftones must follow the same form; the weave must turn and fade appropriately; and the cloth must still sit on its support in the whole image. If the first crop does not show the fold's origin or support, widen the frame before correcting it.

## Multilevel quality test for each change

**Unit of review: one action with a stable ID and a test at every level, not a folder of imagery or a global score.** If a reconstruction contains several changes (form, light, color, texture), each keeps its own ID. They may share one candidate but do not inherit each other's verdicts. For a live project, add the [closure record](CONTROL_COBERTURA.md#per-change-closure-record) to the existing log.

| Level | What it checks | Example deviation → correction |
|---|---|---|
| 1 · Feature in a native crop | Concrete observation, anchors, proportion, direction, edge, gradient or expected weave. Compare A (last valid), B (candidate) and source; never invent detail by zooming in. | A fiber heads the wrong way → repaint its path and shadow and retest level 1. |
| 2 · Junction and neighbors | Which part occludes which, continuity, contact, shadow and temperature on both sides. Widen the view to the start and end and reconcile both regions' notes. | An accurate local edge leaves a halo along its neighbor → reopen both records and fix the join, not just the edge. |
| 3 · Whole element | Form, weight and material read without guides under coherent light; do not lose an already valid cue on reduction. | Texture reads in the crop but the object looks like plastic → change value masses, turning planes or finish distribution rather than automatically adding grain. |
| 4 · Composition and output | At delivery size (and in thumbnail when global readability matters), test visual hierarchy, coherent light, support and protected areas. | The object gains contrast but no longer belongs in the scene → correct its value and color relationships with the setting and retest affected areas. |

1. **Specify the four pass conditions before painting.** At each level state what must be visible, the anchored reference and the deviation that invalidates the result. Where it can be measured without false precision, fix the unit, tolerance and method before viewing B (e.g. registration tolerance in export pixels, relative width of a contact area or a local value difference). For a perceptual cue, state the contrast explicitly: “the shadow touches its support and does not read as a detached stroke.” Record rubric ID, available weight, preserved traits and dependent checks. A high score cannot compensate for a critical failure.
2. **Run and record evidence at every level.** Record revision, scale/framing, source, observed result and status: `pass`, `deviation`, `blocked` or `not applicable` (only with an upfront reason, never for lack of time). An overlay checks registration and contour; it cannot replace inspecting unblended color, light or texture. A red difference map measures extent, not quality.
3. **Correct from the first level that fails.** Diagnose the cause, record the correction and rebuild all dependent cues in that area together. A higher-level deviation can invalidate a local reading: revise the note and reopen its record and its neighbor's rather than concealing a bad join. Rerun the failed level and all affected levels and regions, including previously verified ones. If two candidates repeat a failure, change the mechanism or get missing evidence; keep A.
4. **Close only on evidence from the same version.** Tick `[x]` only when all four applicable levels pass for B, their evidence can be opened, and protected parts do not regress. Do not close an element or scene while an applicable action remains open. A coverage validator verifies fields, not images or artistic approval.

## Construction checks within the same reconstruction

These checks order the layers in one candidate; they are not separate deliveries or work rounds. Check each element and then the applied composition at final size. A good crop cannot compensate for a defect in the whole image.

| Cycle | What changes | Gate before moving on |
|---|---|---|
| 1 · Sketch | Silhouette, proportions, perspective, support and overlaps. Note light and texture without rendering them yet. | Form reads without shadows in the sketch and in the applied version. |
| 2 · Shadow masses | Place light and dark masses and distinguish form, contact and cast shadows. Use a small number of values; do not use gradients to correct the masses. | Volume, support and light direction read with simple, coherent masses. |
| 3 · Gradients | Refine transition rate and direction, and the width and hardness of edges. Do not move masses or the silhouette to compensate. | Every transition explains the turn of a form or its material without halos or excessive contrast, in crop and whole image. |

If a transition fails, check whether its masses were placed correctly before retouching it. If an important contour changes, return to sketch and revalidate the area's shadows and gradients. Reopen earlier gates if the geometry or lighting placement changes. Add grain, weave and highlights only after these checks.

To measure resemblance to the reference and detect an overly geometric finish, apply the [weighted rubric](RUBRICA_CORRESPONDENCIA_VISUAL.md) before passing each cycle.

For every correction, record the criterion's owning ID, nominal and effective weights, and criterion coverage. If a criterion is missing, record the gap rather than altering weights during the review.

In cycles 2 and 3, use the [light audit](RUBRICA_CORRESPONDENCIA_VISUAL.md#light-and-values--22-points) to distinguish value masses, form shadows, cast shadows, gradients and contrast.

## Review variables in order

| ID | Variable | What to observe | Visible test |
|---|---|---|---|
| C1 | Intent, gesture and focus | What should read first, where the eye goes and in what direction, masses and negative space. | Unlabelled thumbnail without guides: do the subject, action and point of focus read? |
| F1 | Silhouette, proportions and placement | Axes, tilt, relative sizes, gaps, support and contact between forms. | Compare silhouettes and three relative anchors without shadows or texture when possible. |
| F2 | Perspective, foreshortening and construction | Turning planes, convergence, ellipses, volume, overlaps and depth order. | View the crop with guides on a separate sheet and then without them. The form must still read. |
| L1 | Value masses and contrast | Where lights, midtones and darks fall; overall range versus local contrast. | In a reduced greyscale view, volume must read before grain is added. |
| L2 | Light, gradient and shadows | Separate illuminated face, form shadow, contact and cast shadow. Record value jump, transition distance and direction separately. | A/B at identical shape: change only gradient intensity or width. Verify support without halos and depth without false lines. |
| K1 | Color and temperature | Temperature of paper, shadows and lights, saturation and local color relationships. | Compare equivalent light and midtone swatches. Also compare in grey to detect unintended value shifts. |
| M1 | Material structure | Direction, scale, density and continuity of grain, threads, pores, scales, hair or fibers. How they turn or compress with the form. | Two crops of the material on different planes should read as the same material in different orientations. |
| M2 | Grain and marks at two scales | Relief of the unit and detail within it. Which strokes group, overlap or disappear. | Compare at matching widths and final size. If there is only noise or stamping, return to M1 before adding detail. |
| E1 | Edges and detail hierarchy | Hard, soft and lost edges; emphasis and transitions between layers. | Return to the whole without guides. The focus has enough detail and no outline or texture competes without reason. |
| I1 | Integration and output | Consistency of light, perspective and contact across areas; crop, legibility and final medium. | Compare with the last valid version and review every neighboring contact. Reopen upstream variables if the form changes. |

These are iteration axes, not quality scores. Record each as `pasa` (pass), `iterar` (iterate), `preservar` (preserve) or `fuera_de_alcance` (out of scope), with a reason. A stylized illustration can omit realistic perspective, grain or microdetail **if the brief calls for it**. Check that the choice is consistent. If evidence is missing, say so and keep the trait open rather than substituting a number for observation.

## Working procedure

For the initial inspection and any remeasurement, use the [Observation subskill](subskills/observacion/SKILL.md) for spatial registration and a record per trait.

1. **Set the baseline.** Save the version, intent, output scale and references. Read the whole image first. Inventory all visible areas with the [coverage gate](CONTROL_COBERTURA.md). Divide each area by plane, material or function where its behavior changes. Mark what must be preserved.
2. **Walk the variables before painting.** For each area, note the observed discrepancy, crop evidence, probable cause (not necessarily certain), severity and verdict. Fix comprehension and geometry before values and support, and values and support before material and finish. Use the [technique pull plan](PLAN_TECNICAS.md) only for the next block. Pull a technique by ID and cause, not by object: L2 applies to a cloth fold as well as a stone face.
3. **Define a testable reconstruction.** State what stays fixed, which linked cues will change and how they should read in the area and the whole. Widen the initial crop if it hides a relationship.
4. **Try and compare.** Save A as the last valid version and B as the integrated reconstruction. Inspect B without its rationale first, then in matching crops and the whole scene at the same scale. If there is an authorized original, put it on the left. Look for changes in nearby areas and verify invariants such as position, alpha, values or layers when possible. Metrics and difference maps substantiate scope, not visual quality.
5. **Decide and repeat.** Adopt B as the baseline only if it improves the criterion without a meaningful regression. Otherwise revert and change the hypothesis rather than adding adornment. After **two trials fail for the same cause**, re-observe the original or reference, or try a different technique before a third attempt. If silhouette, primary light or material changed, reopen dependent tests and their contacts. Keep useful evidence even if it is rejected.
6. **Close or leave pending.** Inspect the entire scene at least once in thumbnail and at output size. Every inventoried area needs a verdict and no defect that breaks the intent can remain unresolved on an approved result. If further work is not justified for the brief, record what is deferred and why. Ask a person only for a changed goal, a genuine expressive choice or an essential unavailable reference, not to find something the agent can inspect. Reopen, verify and save the version and pending issues.

**Per-pass record:** `area · ID · evidence · hypothesis · criterion · fixed variables · A/B · regressions · decision · next check`.

**Transfer examples**

- A curtain looks painted onto the wall: test **L2** (contact and falloff) before **M1**. If the weave turns correctly but the cloth still lacks weight, return to contact rather than emphasizing texture.
- In a portrait, the hands distract from the face: check **F1/F2** before softening their edge in **E1**. If anatomy is coherent and the hands still draw the eye, the issue may be contrast or focus, not size.
- Matte metal and wood are hard to tell apart: keep form values fixed and test **M1** independently. Metal does not acquire longitudinal grain from sharing the background's hue.

<a id="despiece-recursivo-obligatorio--del-grupo-a-la-microforma"></a>

### Three review scales: layer, element and composition
Make an attempt → compare against both the reference and the previous attempt → point to one visible discrepancy → rebuild the relevant cues together → compare again. The three reviews cannot substitute for one another:

1. **Isolated layer:** compare its contribution alone and toggled. Did it improve the intended volume, edge, grain, light or shadow without changing another layer for the worse? Archive the attempt; do not promote the hypothesis as fact.
2. **Complete element:** check its combined layers at detail and scene scale. Silhouette, material and support must agree. If the layer passed but the element did not, go back to the causal layer rather than retouching everything.
3. **Composition:** measure relative scale in a matching frame and inspect the thumbnail before re-entering detail. Check perspective, light direction, negative spaces, supports and occlusion. If two otherwise good elements do not fit, fix their relationship. Approval of an element does not approve the montage.

**When a result becomes learning:** Retain a rule only with before/after evidence and an explicit scope. A local pass applies only to that element; name exactly what the director approved. Unresolved visible improvements stay in the attempt log. Transfer requires passing a different scene chosen by the evaluator with supports removed one at a time.

## Required recursive breakdown · from group to microform

A crop is not a terminal leaf if it contains two visible traits that require different decisions. A toe, for example, has a tip, an attachment, a nail and flexion marks. Walk **scene → object → part → microform**. At every level give the node a name and a crop with anchors that include some of the neighboring part. At each leaf, record contour and position, material and direction, light–midtone–shadow and contact, and anything that cannot be observed. Keep splitting as long as a **visible distinction changes what to draw**. Do not invent pores or hidden parts to fill the table. Before closing a group, make sure every visible child has a verdict. A group verdict does not settle its children. If there is a real uncertainty, leave it open and explain why.

**Leaf loop:** inspect enlarged with its neighbor → write down where it differs → test one small change (form before shadow and material) → compare it in the crop alongside the neighbor → reassemble and return to final size. If retouching creates an artificial edge after reassembly, reject it even if the close-up looks better.

**Optional examples:** consult the [example archive](../../ejemplos/README.md) only if you need a comparable precedent. Do not load it by default or during a transfer test that excludes examples.

## Verifiable micro-detail and complementary references

- **Define what you must see before painting.** For every independent trait, record its anchor, relative width and length, curvature changes, visible overlap, material, and where the edge opens, gets lost or returns. A mark does not substitute for a plane. In a thin part, record the visible surface, free edge, hidden edge and transition into the support separately. If a source does not resolve something, mark it uncertain rather than inventing it.
- **Diagnose in order.** Register at uniform scale with two anchors outside the detail and check a third. Do not use the edge you want to correct to align the views. If support or angle still fails with grain off, return to sketch. Keep a common baseline and separate shape/values, texture and edge detail onto three test sheets. Do not compensate for the wrong silhouette by darkening it or reinforce an outline to make up for an unreadable plane.
- **Find grain that follows value and material.** Compare no grain, fine stipple and irregular groups with gaps. Limit texture to where the reference shows it and let it taper into the midtones. Look for unwanted rims, dirt-like noise or repeated patterns. Check each microform in its crop beside the neighboring plane, with a 50% overlay when the view permits, then in the whole at output size. Keep zoom-only improvements as evidence, not as resolved issues.
- **Whenever the task permits, search online for visual references before sketching.** Prefer collections with clear provenance and terms. Record URL, author, known rights, observed trait and what you will take from it. For a new scene, use separate sources for separate questions (for example form, drapery and light), commit to one perspective and lighting scheme, and draw an original composition. Do not transplant pixels, compositions or incompatible light. Where internet access or a suitable reference is unavailable, record this and work with what you have. Do not publish third-party references without checking that you have permission.
- **Verifiable closure:** record each variant, what changed, what stayed fixed, its evidence and verdict. Mark `no verificado` (unverified) if it depends on questionable registration. Record the general rule in the skill, and case-specific coordinates, scores and tests in the example folder. A local study does not demonstrate transfer.

### Local color, light and surface marks

- Before lighting, map the dominant and observable secondary local hues by area. Paint patches of different sizes and edges that follow the volume. Do not apply the same color gradient across all materials.
- Then apply one common light source. Separate light direction and value from local color, and check again in grey. Highlight width, intensity and hardness vary with the material. The same white pinprick on every object flattens the composition.
- Distinguish patches that change pigment from cavities that also affect relief. Add cavities sparingly, with a darker center and an irregular edge on the lit face when it is visible. Reserve near-black for genuine recesses, not every mark. Check in both crop and full view that they do not look like repeated spots or added dirt.

**Recesses and surface marks.** Distinguish the curved shoulder, lit interior wall and occluded bottom. First check that the recess reads without lines. Then add broken strokes varied in color, width and angle that turn as they move from one plane to another and lose contrast as they enter shadow. Do not simulate an interior depression with a flat ring, a regular fan or a notched silhouette.

**Microrelief and finish.** On a porous satin surface, resolve pigment, macroform, the profile of each dimple and reflection separately. A pore is not a black dot. Its lit rim and shadow-facing wall alternate at different scales. Vary pore size, lighting and density by group and compress groups according to foreshortening. Add a broad, diffuse highlight broken by the local relief last. The light should neither erase the pores nor form a mirror patch. Check both the crop and the whole composition.

**Variable-specific regularity.** Do not confuse edge shape, size, spacing and sheen. A surface can call for irregular outlines at fairly consistent spacing. Build any regular spacing on the volume first; perspective compresses it toward the edges. Do not use a flat grid as a substitute for the turn or exaggerate randomness without evidence.

### Setting and support surfaces

1. **Before adding detail:** make a test without the main subjects. Place background, support surface, planes and joins; mark the perspective axis and the light source. If horizontal and vertical are unclear or you cannot tell which piece is in front, fix values and edges rather than adding weave.
2. **By material:** wood grain follows the plane and perspective and breaks at joins or changes of face. Threads follow the fabric's drape and change direction and density as the fold turns. Draw ridge, valley and shadow before weave. Avoid the same rhythm everywhere.
3. **On reassembly:** verify contacts at two scales. Short contact shadows anchor touching parts. Cast shadows explain the gap and light direction. Materials read at final size without distracting from the subject. If you only see them in an enlargement, revisit value masses. If they compete with the main figure, reduce contrast or density locally.

Treat the setting and support check as a diagnostic, not independent validation.

**Recesses viewed in profile.** If the far rim hides the recess, keep the silhouette. Narrow the opening in perspective, shade progressively toward the bottom and leave a restrained lighter near lip if the light supports it. The crop must convey depth without a dark ring or new notches in the profile.

**Volume and wear test.** On fabric, hide the weave and check that ridge, valley and the break at the edge still read in volume. Then warp the weave around the turn and lower its emphasis in shadow. On worn metal, place a few dents on the profile and verify that they change the width and continuity of reflections. Then add local patina and small groups of wear marks oriented by use, without symmetry or uniform noise across the surface. Validate both the crop and the whole.

**Diffuse colored reflections.** Matte metal can take on a nearby object's color without mirroring its silhouette. Separate the reflection from local color, patina and contact shadow. Place the patch near the object that causes it and warp and broaden its falloff with the curve. Preserve the difference between a soft halo and a glint on the edge. Removing the source should remove its color patch, not patina or the lighting of the metal itself.

### Base curves, occlusion and pressure-driven graphite

Use these checks before adding detail, both for a new scene and for matching a reference. Do not assume a texture or setting works in every medium.

| Variable | Reusable procedure | How to decide |
| --- | --- | --- |
| Organic silhouette | Mark support points, widest points, axes and real changes of tilt. Join them with broad curves. Add localized irregularities of unequal sizes and spacing only where growth, tension or wear explain them. | Inspect the filled silhouette and the complete scene. If it looks perfectly geometric, restore the missing change of plane. If it undulates in periodic waves, remove those details before altering volume. |
| Proportions between objects | Use one object or visual measurement as an anchor. Compare the others at scene scale, with their viewpoint and distance, before painting skin, grain or weave. Recheck overlaps, support and shadow after a resize. | Compare thumbnails with identical framing. A size change must fix the relationship without accidental overlaps or ambiguous support. |
| Form shadow, contact and cast shadow | Model in three layers: turn of the object; short contact shadow at the support; and cast shadow widening and fading with distance. Bounce from the support can lift the inside of a form shadow without becoming a light outline. | Check in grey with grain off, then in color. If the object floats, shift or narrow contact rather than darkening the entire object or painting a stripe. |
| Graphite grain and pressure | Separate paper tooth, graphite load and stroke direction. Test at least three combinations on a shared baseline: uniform control grain; two sizes with local graphite load in the midtone; variable pressure with uncovered paper and short strokes oriented with the plane. Do not confuse surface texture with pencil pressure. | Fix silhouette and light. Compare form/values with and without texture at 100% and final size. Reject grain that looks like dirt, a rim, a grid or isolated stains. Do not compensate for weak volume by raising contrast across all the texture. |
| Relief in colored materials | Separate local color, relief and highlight. Give a coarse texture a lit side and a falloff distinct from a matte or smooth surface. Grain amplitude, spacing and visibility change according to what receives light. | It should read as the intended material in crop and whole. If it only reads enlarged, adjust scale or grouping. If it looks stamped, reduce regularity. Weave must follow the fold, not cross it in a straight line like a print. |

Save adopted, rejected and untested results separately. A local demonstration is not proof of transfer.

**Hard graphite and tiny paper reserves.** To imitate small spots of uncovered paper, modulate only graphite deposition. Leave uneven gaps and calibrate density in lights, midtones and shadows. Compare the same shadow without texture, with fine gaps and with clustered gaps. Do not paint white dots over the graphite or infer an exact pencil grade from the image alone: paper, pressure and tip can produce the same effect. If it only reads under zoom, leave the test pending.

# Tools, settings, diagnosis and verification

[Versión en español](../../../es/skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md)

Read only the route you need. Do not assume an installed app, tablet or generator. **Verified** means there is a reproducible repository artifact; **starting point** is a calibration proposal for the new canvas, not a certified preset. Do not install tools, use external services, or change book artwork without applicable authorization. Use authorized visual sources without transferring their pixels into the painting. See [Krita and GIMP commands, presets and pressure evidence](EDITORES_Y_PRESION.md).

## 1. Tool selection and outputs

| Task | First choice | Check before committing to it | Output |
|---|---|---|---|
| Explore framing, perspective and masses | Raster thumbnail or masked code sketch | Compare reference and new canvas without unequal scaling | Two or three thumbnails only if framing is being decided, then choose one |
| Graphite, washes or locally editable painting | Krita, separate guides, masses, values, color, detail and contact | Make a fresh sample with a lost edge, a firm one and a transition; save and reopen | Native KRA if used, flat PNG and 100% crop |
| Masks, crops, adjustments, painting and raster export | GIMP when available | Toggle a mask without altering the source and reopen the project; mouse or emulation is not physical pressure | Native XCF if used, flat PNG |
| Reproducible forms, strokes, shadows and comparisons without UI | Python, NumPy and Pillow; SciPy only if needed | Run a small piece and reopen it; retain per-layer seeds, original inputs and dependencies | Script, per-layer RGBA PNG, flat PNG, and ORA only if important data survive |
| Image generator | Only when available, authorized and allowed by the exercise | Check actual reference, masking, local-edit and seed controls; do not send private references externally without authorization or attribute generation to pen, CLI or manual marking | Original output, actual tool/settings, authorized inputs and visual check |

A route does not pass if it can't **view the output**. If it cannot edit layers, deliver the stages you actually have and disclose the limitation. OpenRaster exchanges common raster layers; keep the native master as masks and modes may not travel intact, and inspect on reopening.

## 2. Document and brush setup

- **Size:** set destination, aspect ratio, crop and margins from the brief. A5 (148 × 210 mm) at 300 ppi is about **1748 × 2480 px** before bleed. Use the printer's profile and bleed for print; use destination pixel size for screen.
- **Units:** starting diameters below use a **1000 px** short edge; multiply by actual short edge / 1000. Outline weight and texture density remain visual decisions.
- **Layer order, bottom to top:** paper/background; setting; cast/contact shadows; element masses; masked form shadows; color/light; per-material textures; accents; top guides off at export. A shadow cast onto another element belongs above the receiver and below the caster with the receiving mask, regardless of the generic stack.
- **Preflight:** three comparable fine/medium/wide marks, patches testing one versus several passes, and one firm and one soft edge. Use actual target size and profile, not zoom. If physical pressure is unverified, use chosen size/opacity per pass or programmatic width; do not claim native stylus support.

| Calibration profile | Diameter for 1000 px short edge | Opacity | Flow if exposed | Adjust when… |
|---|---:|---:|---:|---|
| Construction graphite | 1–3 px | 30–55% | 25–45% | Raise visibility for review, then lower the layer before finish. |
| Detail graphite | 1–4 px | 35–70% | 25–55% | If hard and uniform, reduce contrast or break the edge; don't thicken every outline. |
| Graphite shading | 5–22 px | 20–45% | 15–35% | Narrow the gesture at turns; vary spacing if it looks printed. |
| Color or gray wash | 25–100 px | 15–40% | 10–30% | If muddy, reduce overlaps before adding saturation; compare buildup. |
| Contact and accent | 2–9 px | 35–70% | 30–60% | Tighten where weight rests; lift or break a continuous black line. |

In Krita start with Normal blend mode, a dry graphite tip and soft wash tip. Change **only opacity or only flow** first; compare single and repeated passes. Test tablet pressure in size alone before testing deposition. In GIMP use comparable starting diameter and opacity; if flow is unavailable, hardness is not a substitute. Try repeated passes or a separate layer and recheck. Documentation: [Krita opacity and flow](https://docs.krita.org/en/reference_manual/brushes/brush_settings/opacity_and_flow.html), [GIMP dynamics](https://docs.gimp.org/3.0/ro/gimp-tool-dynamics.html), [GIMP paint tools](https://docs.gimp.org/3.2/en_GB/gimp-tools-paint.html). The table is for calibration, not official editor settings.

## 3. Code route: match parameters to symptoms

Before tone, use [construction and separate overlay QA](BOCETO_Y_SUPERPOSICION.md). Distinguish an editor suggestion from a verified code run.

- **Canvas:** log working-frame or crop W,H and supersampling S when used. Resize once at the end if applicable and check that fine graphite survives. A presentation JPEG is not a full-size layer.
- **Geometry:** set curve points, position, scale and occlusion before color or grain. Normalize relative coordinates when documenting another format; don't stretch a figure non-uniformly.
- **Tone:** record base value, amplitude, center and spatial scale of light/shadow. Establish broad values first. Measure edge radius in final-canvas units; protect contours with masks. Don't globally darken when only the ankle fails.
- **Material:** orient strokes around volume. Keep coarse and fine grain separate; tune amplitude, spacing and direction independently. If periodic, break the repetition and check the thumbnail rather than adding random noise.
- **Regeneration:** record Python/library versions, seeds and input hashes. Example settings are embedded, **not automatically CLI options**. Only log generator controls such as strength, seed or steps when the tool exposes them; vary one at a time. Don't simulate unavailable parameters.

Archive actual `python --version` and `python -m pip freeze`. Compare before/after RGBA PNG with identical origins and dimensions; stop if they differ. Compare the changed-pixel bounding box against declared scope. JPEG/PNG cannot verify pixel identity against one another. For manual painting, overlay same-framing exports and toggle the adjustment.

## 4. Color deserves the same scrutiny as drawing

1. Assign dominant, supporting and focal-accent roles. About 3–5 useful families plus paper/neutrals can be a starting set, not a ceiling. For known characters, record skin/hair/clothing/material swatches in midlight without making one RGB universal under every light. Derive swatches by observation, not by inserting the reference into the art.
2. Make value and color thumbnails; check both at intended size. Grayscale should show front/behind and focus. If a necessary edge vanishes because hues share a value, adjust local value or the edge. Then check actual temperature and chromatic contrast in color.
3. Save local hue, light, halftone, form shadow, bounce and deepest contact per material where present. Establish actual light, ambient and bounce temperature first; warm light does not always mean cool shadows. Start with three useful samples if more add nothing; expand when needed.
4. Change one dimension at a time: value for lost separation, saturation for distracting areas, hue/temperature for inconsistent lighting. Compare edge, finish and contact-color changes for skin, wood, pottery, leather or cloth. Avoid one gray or sepia wash over everything.
5. Use narrow bounce and justified shifts at turns and occlusion. Preserve paper light where it sustains a wash. At 100% inspect bleed, halos, posterization and texture; at output size, verify hue supports form rather than noise. Test transparent outputs against light and dark.

6. Export and reopen. Embed sRGB for screen where supported; convert only a copy as specified by the printer. Log and compare a print proof's profile if available; otherwise say print reproduction was not checked. Assigning a profile and converting colors are different.

## 5. Diagnosis tailored to each drawing

1. Set action, focus, destination and required traits. Select 2–4 scene-specific risks (e.g. foreshortening, three planes without outlines, wood vs. clay, night lighting or a likeness). State observable failure, test and pass condition before retouching.
2. Diagnose down the causal order: composition/camera → geometry/scale → light/support/occlusion → color/material → micro-detail. Mark absent risks not applicable with a reason.
3. Change one cause on one layer, freeze others, record initial and revised settings. Recheck region and whole. Revert regressions or failures and test the next hypothesis rather than retouching blindly.
4. Save unlabeled thumbnail, output-size view and native 100% crop of the main risk, and open the delivered file. When colored, compare grayscale and final color. Log successes and unresolved items. More detail does not imply a higher score or transfer.

| Failure | First localized action | Pass test |
|---|---|---|
| Action is unclear | Try silhouette and space around the gesture; choose one thumbnail. | The gesture reads without texture or explanation. |
| Element distorts in the montage | Restore axis, anchors, camera height and relative scale; rebuild dependent contact. | Small silhouette and shared ground read. |
| Object floats or has a halo | Remove inherited shadow; place narrow contact where it bears weight and separate the cast shadow. | Toggling changes weight, not the object's volume. |
| Texture looks stamped/overwhelms form | Break repetition, orient marks along material planes. | Volume reads at thumbnail size, material at 100%. |
| Attractive palette but competing zones | Reduce secondary-area saturation or contrast. | Focus reads in color and gray. |
| Skin or shadow looks dirty | Compare equal-value swatches; change one layer's temperature or saturation. | Skin, leather and shadow separate under common light with no new outline. |
| Detailed image with unclear junctions | Draw overlap order, anchor and narrow occlusion shadow first. | Follow the element end to end without guessing. |
| Delivered color/detail differs | Reopen profile, dimensions and format; compare against master in the same view. | Essential features survive at output size; otherwise export a corrected copy. |

**Per-pass record:** `criterion and region · defect evidence · hypothesis · layer/tool/setting before→after · local/global tests · improvement/regression/pending · decision`. Scope any approval to layer, element, composition or transfer. For the exam, use the [new-scene rubric](PRUEBA_TRANSFERENCIA.md) plus scene-specific risks, not a general resemblance claim.

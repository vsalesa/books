# Bowl case · observational copying record

[Visual reference](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png) · [earlier full-scene recreation](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg) · [isolated foot](../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/PIE_SANDALIA_ESTUDIO.jpg) · [isolated cord](../../../../common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_ESTUDIO.jpg). The full-scene recreation predates this method: it distorted the foot and overused a uniform stroke for the cord. It is the observed baseline, not an independent trial. The book original is unchanged.

## Rules extracted

- **R1-proporciones (hypothesis).** Observed: relative sizes of the bowl, foot, and two stones. Do: use the bowl width as a unit and measure footprints and gaps before fine strokes. Check: foot/bowl proportion, cord/sole thickness, and the bowl–foot gap must read in the thumbnail.
- **R2-pie (tested in this exercise).** Observed: toes emerge from the same instep, and leather and sole have thickness. Do: draw the forefoot as one mass, grade widths, and shade the leather where it touches skin. Check: toes, strap, and sole read in a crop and at output size.
- **R3-cordel (tested in this exercise).** Observed: strands change faces as they turn and overlap one another. Do: alternate three strands along the axis, add loose fibers, and keep the shadow separate. Check: the twist reads enlarged and looks neither like a stripe nor a hose at output size.
- **R4-apoyo (hypothesis).** Observed: the isolated foot has no ground shadow, while the old illustration grouped shadows. Do: remove the old foot shadow when replacing it, rebuild sole contact, and adjust the cord shadow to its receiving plane. Check: no doubled shadow or gap beneath the sole; the cord shadow lands on blanket or bowl according to the segment.

## Plan and dependencies

- **P1-pie · done**. Isolated view and 1320x646 layer. Instep, straps, and toes read.
- **P2-cordel · done** (after P1-pie). Isolated view, positioned layer, and separate shadow. Twist reads at both scales.
- **P3-proporciones · provisional check** (after P2-cordel). Silhouette thumbnail and relative sizing guide. Compare bowl/sole, cord/sole edge, and foot-to-bowl gap.
- **P4-montaje · first trial not approved** (after P3-proporciones). Composite identified as a test. Replace only the layers studied and refine contact and occlusion. Preserve the original.
- **P5-lectura · pending** (after P4-montaje). Whole-scene comparison. The scene must read as a thumbnail and materials must be distinguishable close up.

Víctor updated the order: **improve the bowl, review the foot, compare proportions, and only then assemble**. Keep the rope. [New isolated bowl](../../../../common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_ESTUDIO.jpg): volume and contact checked, but its finish is not yet on a par with the cord. Víctor will select a different scene when he feels the study is sufficient. [Rules and plan as data](datos/cuenco.json).

## Review log · isolated bowl

Víctor approved the **isolated overturned bowl**, not the foot or composite. The check ended with the [corrected bowl](../../../../common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_ESTUDIO.jpg): shape and resting plane first, then contact beneath the edge and broken grain in different directions on body and wooden foot. The [earlier illustration](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg) shows the baseline issue. Retain the bowl's shadow as a separate layer and fit it to the blanket to preserve volume in the composite. **Lesson consolidated for this item; composition and transfer still pending.** Improving the human foot remains the next independent task.

## Controlled iteration · toes and foot lighting

[Before](https://github.com/vsalesa/books/blob/2d8edc42e75a1bc0790d6a2b252c21e39d8d0113/escuela-agentes/dibujo/PIE_SANDALIA_ESTUDIO.jpg) · [next attempt](https://github.com/vsalesa/books/blob/08635bb2ffc4a4e94e6e205a6c8ccca234802554/escuela-agentes/dibujo/PIE_SANDALIA_ESTUDIO.jpg). Nail edges were softened and the shadow below the toes changed without moving the sole or redrawing leather. A difference of 10.020 RGBA pixels was verified within x895–1058, y303–402 in the 1320 × 646 frame; none changed outside the region. This is an observed improvement, not approval of the part or composition. See [how to reproduce the trial](../../../skills/copiar-por-observacion/MANUAL.md).

## Open review · leg and sandal

Víctor noted that the angle and shape of leg and foot, toe detail, sandal joints, and both sets of shadows still need work. He singled out **shadows on the leg**. The second toe iteration does not address this diagnosis.

Proceed one pass at a time: **check the leg, ankle, and foot axes** and fix the pose; **model the leg's form shadow** in a separate layer, prioritizing the calf and ankle turn; then review foot and toes, leather joints, and sole contact. Do not alter bowl or cord in these passes. Compare at 100 % and output size. See [operational checklist and criteria](../../../skills/copiar-por-observacion/MANUAL.md#leg-foot-and-sandal-finish).

**Status:** foot open, composition on hold. P3 can measure a provisional frame but does not replace pose review or authorize assembly. No new visual correction is claimed as executed.

### Pose comparison · two angle changes

[A/B/C view](../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIERNA_EJE_COMPARATIVA.jpg) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/scripts/estudio_eje_pierna.py). A is the baseline; B and C change the upper leg's axis displacement (amplitudes **7 and 14 px** in the original frame). Displacement returns to zero at the border and before the strap. It is a geometry variation on our drawing, not on reference pixels. The RGBA comparison confines both changes to x1139–1317, y1–149, leaving the foot and sandal untouched. Existing shadows move with the geometry: **they were not repainted**.

**Diagnosis:** B gives a more natural transition, though the change is small. C exaggerates the side curve and introduces an inflection that should not be adopted. Do not replace the canonical foot with these trials. Test calf/ankle form and light separately; cord and bowl remain untouched. Reproduce: `python pruebas/pie/dedos/conjunto/scripts/estudio_eje_pierna.py PIE_CAPA_1320x646.png` using [the baseline layer](https://github.com/vsalesa/books/blob/08635bb2ffc4a4e94e6e205a6c8ccca234802554/escuela-agentes/dibujo/PIE_CAPA_1320x646.png).

### Form-shadow comparison · without moving the pose

[Before/after](../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIERNA_SOMBRA_COMPARATIVA.jpg) · [transparent shadow](../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIERNA_SOMBRA_CAPA_1320x646.png) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/scripts/estudio_sombra_pierna.py). Used the previous canonical drawing, not B/C, to keep pose separate from light. The trial added a midtone on the side turning away from light and a lighter darkening near the ankle. The center stays bright. The adjustment diminishes toward the strap; no cast shadow was added beneath the sole.

**Check:** 17.027 pixels change within x1139–1276 and y0–159; alpha is identical. Straps, sole, and toes are excluded. The change adds some volume without darkening the entire leg; it does not establish finish or approval. Keep the shadow as a trial layer; the canonical foot, cord, bowl, and book artwork remain intact.

Reproduce from the [canonical foot layer](https://github.com/vsalesa/books/blob/08635bb2ffc4a4e94e6e205a6c8ccca234802554/escuela-agentes/dibujo/PIE_CAPA_1320x646.png): `python pruebas/pie/dedos/conjunto/scripts/estudio_sombra_pierna.py PIE_CAPA_1320x646.png` (Pillow and NumPy).


### Toe anatomy · new trial

[Before and after](../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_COMPARATIVA.jpg) · [updated study](https://github.com/vsalesa/books/blob/586cb7117549d222a2105a55e8eca03baafb2c66/escuela-agentes/dibujo/PIE_SANDALIA_ESTUDIO.jpg) · [source](../../../../common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py). Toes were redrawn in perspective from a shared forefoot: different visible shapes and lengths, short occlusions, nails with a lost edge, and creases that follow the turn of the phalanx. Prior contact shadow was retained to isolate the change. Compared with 08635bb, 10.176 RGBA pixels change, all within x895–1058, y305–402 (1320 × 646). No straps or sole moved, and neither leg angle nor shadow trials were incorporated.

Enlarged, the direction and creases of each toe are clearer; reduced, the group reads as part of the foot. Some gaps still need subtler edges, so this is not approval of the entire part. Reusable detail criteria are in [the skill](../../../skills/copiar-por-observacion/SKILL.md) and [the manual](../../../skills/copiar-por-observacion/MANUAL.md#toes-resolve-form-before-nails). Bowl, cord, composite, and book artwork were untouched.


### Organic leather detail · two instep straps

[Comparison](../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/TIRAS_COMPARATIVA.jpg) · [study](../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/PIE_SANDALIA_ESTUDIO.jpg) · [source](../../../../common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py). The reference was cropped for observation only: native window `x=1215–1769, y=245–594` of the 1820 × 864 original, checked against the full image. It contributes no pixels to the drawing. The front strap turns from light above the foot to shadow where it bends into the sole; part of the crossing strap disappears below the first and stitching breaks up. This drawing hypothesis does not imply the original used the same technique.

- **Front strap:** I redistributed visible width through the curve and added graded values and short creases where it turns toward its anchor.
- **Crossing strap:** I tapered the edge toward the sole, lost the edge in the overlap, and interrupted repetitive stitches. No random irregularities were added across the entire profile.

RGBA comparison: **10.478 pixels** change, confined to x951–1196, y272–387; the leg, exposed toes, sole, upper strap, and heel counter were not redrawn. Texture and profile are less mechanical; the join at the sole still needs work. This is a trial, not approval. The [bilingual crop and detail rule](../../../skills/copiar-por-observacion/SKILL.md#crop-the-reference-to-understand-detail) gives similar examples for faces, hair, shadow, and expression; those motifs are not yet tested on another drawing.


### First composite and side-by-side comparison with the original

[Comparison with the original](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_ORIGINAL_Y_ESTUDIO.jpg) · [initial flattened study](https://github.com/vsalesa/books/blob/d3f4372e6c3a23081a08a4c0aad9f85c2b488654/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.jpg) · [initial editable ORA, 14 layers](https://github.com/vsalesa/books/blob/d3f4372e6c3a23081a08a4c0aad9f85c2b488654/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/scripts/estudio_montaje_cuenco.py). Show the original at left only for review, study at right. Whole views and two sandal crops are shown at matched widths, preserving aspect ratios. Repeat this format in future trials.

**P3:** 1320 × 646 study frame; bowl width 465 px, sole about 410 px (ratio 0,88 versus about 0,87 by visual reading of the original); around 9 px of horizontal separation at row y390 with alpha >90. These are projected dimensions specific to this frame. The isolated cord is still around 10 px thick; its contact with the wood matters more than fine-tuning that number.

**P4:** paper, path, blanket, and stones were retained from the first drawing; the studied parts were replaced and the old combined shadow removed. The sole gained its own contact shadow. The cord has a rear span and a visible span with a short wood contact. The drawing regenerates without the original: rerunning without `--reference` yielded identical contents in the flattened view and every internal ORA file.

**P5 still does not pass.** Overall placement is now good enough for comparison, but our blanket is flatter and the straps still look smooth. In the original, the weave changes direction and density up the fold, catches the contact around bowl and sole, and breaks into irregular fringe groups. It is the highest-impact fix for the next pass; also review the leather edge and roughness, the regular sheen on the bowl, and cord contact over raised surfaces. This is not a finished scene, a transfer test, or a replacement for the book artwork.

**Reproduce:** gather `ESCUELA_DIBUJO_CUENCO_COMPLETO.ora`, `PIE_CAPA_1320x646.png`, the two `CUENCO_VOLCADO_*` layers, and the two `CORDEL_*` layers at 1320 × 646 in one folder. Run `python pruebas/cuenco/montaje-y-tono/scripts/estudio_montaje_cuenco.py carpeta --out salidas` (Pillow and NumPy; DejaVu Sans for the comparison). Add `--reference original.png` only to generate the observation sheet as well.

### First fold beneath the sole · trial not incorporated

[Original, before, and trial](../../../../common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_PLIEGUE_COMPARATIVA.jpg) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/scripts/estudio_pliegue_manta.py). Only the blanket layer was tested: value relief for one fold and short marks that vary in direction and density down the slope. 10.563 visible pixels change within x857–1150, y401–500. Pose and all other layers stay fixed. The original is shown alongside for comparison and is not used to draw.

**Outcome:** the fold is suggested in the crop, but the blanket remains too flat as a thumbnail. In the original, the edge and weave deform together. Extra contrast and marks on a flat patch do not replace that. Not incorporated into the working composite. Next proposal: redraw the profile and crest below the sole **without grain**, verify that the weight reads at thumbnail size, and only then reorient the weave. Do not hide the issue by changing foot lighting or moving the stones.

Reproduce the trial: `python pruebas/manta/pliegues-y-volumen/scripts/estudio_pliegue_manta.py CUENCO_MONTAJE_ESTUDIO.ora --out prueba_manta --reference original.png`. The reference argument is optional and only generates the comparison sheet.


### Sandal · compare dimensions before adding texture

[Straps: original, before, and adjustment](../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/TIRAS_DIMENSION_COMPARATIVA.jpg) · [toes: original, dimensions, and shadow](../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_DIMENSION_Y_SOMBRA.jpg) · [reproducible trials](../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/scripts/estudio_ajuste_sandalia.py). The original front strap is not a narrow ribbon: it widens visibly as it wraps the foot and its connection to the sole is readable. We widened only the section descending over the instep and moved the anchor toward the heel while preserving the far section; on the crossing strap, we widened the visible face without lengthening the whole arch. 9.378 RGBA pixels change (x1005–1191, y272–386). Leather and outsole roughness and contact shadow are for a later pass; the study was not incorporated.

The toe trials used **the same previous foot, not the altered straps**. Separate `toe-shape` (visible width/reach, 8.556 pixels) from `toes` (same shape plus shorter shadow and a suggested crease, 4.191 pixels compared with the shape trial). Toe roots, leg, sole, and straps stay fixed. The original toe planes are fuller and shadow ties them into the forefoot. Ours still look flat; losing an outline is not enough if each phalanx plane is unresolved. The trials are not approved. With `pie_semilla_capas.txt` next to the script, run `python estudio_ajuste_sandalia.py --mode straps|toe-shape|toes` and choose a mode (each produces a PNG/JPG pair; run in separate folders). Mode `base` recreates the prior layer byte for byte.

**Open passes, one variable at a time:** geometry of straps and toes; contact shadow and leather/sole detail; blanket profile and shadows onto the ground, then weave and fringe; stone volume and roughness; shadow and variable density of gravel and ground. Every delivery shows the original on the left and a matching crop of the feature. Both versions of the skill contain the rule for checking perspective, form, shadows, and surface.


### Front stone · planes before grain

[Original, before, planes, and planes plus grain](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRA_GRANO_COMPARATIVA.jpg) · [transparent trial layer](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_RUGOSIDAD_CAPA_1320x646.png) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_grano_piedra.py). The original crop (x1180–1514, y608–802) retains a rounded body with small breaks and grouped grain. We tried distinct faces first and then chips, pores, and fine grain at varying density. With grain hidden, the shape remains. With grain visible, the lit face stops looking blurred; the lower edge and blanket contact still feel soft.

RGBA check: 13.584 pixels change within x882–1066 and y445–550. Silhouette and cast shadow are unchanged. Rear stone, gravel, blanket, and composite are untouched. Reproduce: `python pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_grano_piedra.py CUENCO_MONTAJE_ESTUDIO.ora --out prueba_piedra --reference original.png` (Pillow and NumPy; comparison optional). The general roughness approach is stored in both skills, with no assumption that mineral grain works for leather, cloth, wood, or paper. Testing on a different item is pending; this layer is not integrated.


### Front stone · shape and highlights in two passes

[Original, before, and new form](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRA_FORMA_COMPARATIVA.jpg) · [original and same shape with/without highlights](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRA_LUCES_COMPARATIVA.jpg) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_forma_piedra.py).

1. **Shape:** cut the point from the lower side and raised the top shoulder, checking the filled contour. Silhouette goes from 185 × 106 to 176 × 118 px at alpha >90; the base remains at y550. Existing grain follows the deformation; it was not repainted. See [shape layer](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_FORMA_CAPA_1320x646.png).
2. **Light:** same silhouette. The broad lit plane was separated from five pale accents on edges facing the light. Do not distribute whites to all pores or draw a continuous bright rim. 7.074 RGB pixels change, with identical alpha, within x903–1053, y438–505. See [highlight layer](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_LUCES_CAPA_1320x646.png).

These are trials of the front stone, not incorporated changes or final-art approval. Contact and cast shadow on the blanket remain a separate trial. Reproduce: `python estudio_forma_piedra.py CUENCO_MONTAJE_ESTUDIO.ora PIEDRAS_RUGOSIDAD_CAPA_1320x646.png --out prueba_forma --reference original.png`. The reference is optional and used only in comparisons. Both skill versions carry the general criterion.


#### Refinement: relative lights and gradual falloff

[Original and three lighting trials](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRA_LUCES_COMPARATIVA.jpg). Víctor clarified that highlights need not be white. With the contour fixed and ground shading intact, compare three states: no retouch, gradient only, and gradient with accents. Working choice: start with the soft version to show the turn of the matte stone; keep select accents only where a real edge justifies them.

**Reproducible trial parameters (not a universal recipe).** The gradient uses a broad elliptical patch on the top face, centered at (995,460), scales x42/y16 and approximate maximum gain of +14 RGB levels, balanced by a midtone of up to −9 near the turning plane. The soft lift is capped at 242/255 without lowering existing highlights. The comparison variant adds five discrete spots oriented by plane, with local blur of 0,52 px and lift capped at 250/255 (no global whitening). Changes are clipped to the stone’s visible interior. 7.101 pixels change in the gradient and 7.074 in the accented version, each versus the same untreated silhouette. Alpha and ground contact are unchanged. [Gradient layer](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_DEGRADADO_CAPA_1320x646.png) · [version with accents](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_LUCES_CAPA_1320x646.png) · [source](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_forma_piedra.py). Neither was incorporated into the composite.


#### Reading highlights toward the left · branching trial

[Original, previous gradient, and trial with change map](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-delantera/imagenes/PIEDRA_LUZ_RAMIFICADA_COMPARATIVA.jpg) · [transparent layer](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-delantera/imagenes/PIEDRAS_LUZ_RAMIFICADA_CAPA_1320x646.png) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-delantera/scripts/estudio_luz_ramificada_piedra.py). At Víctor's direction we looked for the “trident” effect he described in the original: three transitions opening toward the left. It is an observation about how planes read, not a tracing or a symbol to draw.

The three paths in this trial have left endpoints x923/917/931 and maximum amplitudes of 13/16/9 levels before alpha weighting. They narrow toward the ends, midtones are subtracted smoothly, and the paths are combined by maximum to avoid a blown-out knot. Lift is capped at 242/255 without reducing existing highlights. The amplified map appears below the image, never in the art. **Verified:** 5.840 pixels change (x919–1028, y440–508), with identical alpha and no change to the blanket shadow. At full size the difference remains subtle; the three planes do not yet read as clearly as in the original. Not incorporated into the working composite.


#### Correcting visible light and silhouette

Víctor observed that the branches were visible only on the amplified map and the previous outline had become too round. The map verifies where the change was made, **not** whether it reads in the image. Saved the [comparison without map: original, previous trial, revised contour, and lit contour](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRA_LUZ_VISIBLE_COMPARATIVA.jpg). Control crops below use the same scale without amplifying values.

- **Form:** roughly halved the prior deformation, restoring the break at the shoulder without reverting to the initial point. From 185 × 106 px initially and 176 × 118 px in the overly round trial to **181 × 112 px** in this trial; base remains at y550. [Shoulder layer](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_HOMBRO_CAPA_1320x646.png).
- **Light:** three transitions and midtones, with minor grain reduction limited to lit areas. Lift capped at 237/255 without whitening previously light regions. Versus the revised shape, 9.205 pixels change, 3.363 by at least 10 mean RGB levels; alpha is identical. [Layer with applied light](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_LUZ_VISIBLE_CAPA_1320x646.png). The light now reads in the stone, although the three faces are clearer in the crop than in the wider view. Not approved or integrated; shadow and blanket untouched.
- **Regenerate:** with `estudio_forma_piedra.py` beside the [regeneration script](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_luz_visible_piedra.py), run `python estudio_luz_visible_piedra.py CUENCO_MONTAJE_ESTUDIO.ora PIEDRAS_RUGOSIDAD_CAPA_1320x646.png --out prueba_visible`. Supply `--reference original.png --previous PIEDRAS_LUZ_RAMIFICADA_CAPA_1320x646.png` only for the comparison sheet.


### Front stone in the working composite

[Original, earlier composite, and composite with the stone](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/CUENCO_PIEDRA_COMPARATIVA.jpg) · [flattened composite](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_MONTAJE_ESTUDIO.jpg) · [editable ORA, 14 layers](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_ESTUDIO.ora) · [integration recipe](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_apoyo_piedra.py). Working decision: useful for testing the stone's contact within the scene, even though its silhouette differs from the original and the three lights do not fully read. Finish is not approved.

Replaced the front stone with [the version with a shoulder and visible light](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/caras-y-apoyo/imagenes/PIEDRAS_LUZ_VISIBLE_CAPA_1320x646.png), not the rear stone. Removed its earlier shadow and drew a narrow contact shadow beside the base plus a soft falloff down and left. The stone’s own light is unchanged. **Check:** 21.855 visible pixels within x877–1067, y439–581. Only the stone layer, contact layer, and two composite views change in the ORA. The half with the rear stone is unchanged. Book artwork was not altered.

**Status of other parts:** overturned bowl and braided cord are already integrated as studies; the isolated bowl was approved, and the cord retains its braid but its wrap over the wood needs a whole-scene review. The incorporated sandal contains prior toe and leather improvements; latest tests of strap proportions, toe highlights, and leg tilt and shadow remain separate. The blanket remains from the initial composite and lacks fold relief, weave following the relief, ground contact, and fringe grouping. Gravel and rear stone have not received the same level of finish. In the whole scene the front stone floats less, but light and fabric still make it visibly an exercise compared with the original.

**Regenerate:** `python pruebas/piedras-y-suelo/caras-y-apoyo/scripts/estudio_apoyo_piedra.py base.ora PIEDRAS_LUZ_VISIBLE_CAPA_1320x646.png --out salidas --reference original.png`. Use the [first pinned composite](https://github.com/vsalesa/books/blob/d3f4372e6c3a23081a08a4c0aad9f85c2b488654/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora) as base; do not chain the recipe onto the output. The reference serves only the comparison sheet.


### Preflight before the next work session

[Detailed analysis, ten checks, and evidence](ANALISIS_PREVIO_CUENCO.md). From this session onward, do not paint an area without first completing detailed observation. The sheet does not modify layers or establish visual results.


### Rear stone · a pass after completing observation

[Composition comparison](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-trasera/imagenes/CUENCO_PIEDRA_POSTERIOR_COMPARATIVA.jpg) · [stages](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-trasera/imagenes/PIEDRA_POSTERIOR_ETAPAS.jpg) · [recipe](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-trasera/scripts/estudio_piedra_posterior.py). Applied A1–A4 of the previous record. An alternative shape and value trial had a brighter opening and lower silhouette; it was rejected in favor of this one, which preserves a higher diagonal and reduces highlights. Compared in stages: form/values, grain grouped by plane, and contact shadow. Visible changes were confined respectively to x112–332/y142–279, x114–330/y144–277, and x80–303/y226–309. The front stone and other layers are identical. Review: the stone floats less, but the blanket still does not visually support the surroundings as in the original. Not declared finished.

Save as a working composite without replacing book artwork. Reproduce from the [pinned previous composite](https://github.com/vsalesa/books/blob/99da96e8fa17026f2f1b4e115cd8ce1af2a609cc/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora): `python pruebas/piedras-y-suelo/piedra-trasera/scripts/estudio_piedra_posterior.py base.ora --out salidas --reference original.png`. The reference is not included in the render.


### Blanket beneath the sole · profile, highlights, and shadow before weave

[Comparison with the original](../../../../common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/imagenes/MANTA_FORMA_Y_APOYO_COMPARATIVA.jpg) · [stages](../../../../common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/imagenes/MANTA_FORMA_Y_APOYO_ETAPAS.jpg) · [editable composite](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_ESTUDIO.ora) · [recipe](../../../../common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/scripts/estudio_forma_manta.py). Two strengths were tried. The first yielded an overly uniform dark outline; the second lowers contrast where the edge lifts and tones down some inherited marks so volume can be judged. In order: (1) deformed the edge and raised the fold crest without repainting the weave; (2) separated lit plane, midtone, and valley shadow without new lines; (3) added a separate contact layer below the cloth. No repainting on sole, stones, rope, bowl, or stony ground.

Changes stay under the sole: 25.614 profile pixels, 22.664 tonal adjustment pixels, and 9.425 cast contact pixels. Only the blanket layer changed and its contact layer was added; the other source PNGs were verified unchanged. At thumbnail size a ridge now rises and falls, but the original has more inflections and it has not yet been woven over. Retain as work in progress, not approval. Pending: oriented weave and fringe, then stony ground.

Reproduce: `python pruebas/manta/puntas-y-perfil/scripts/estudio_forma_manta.py base.ora --out salidas --reference original.png`, using the [composite with both stones](https://github.com/vsalesa/books/blob/cd91c1185c6b9a537c766fde262daf379e0175ff/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora).


### Weave for the blanket and fringe clusters for the edge

[Original, before, weave, and fringe](../../../../common/ejemplos/cuenco/pruebas/manta/flecos/imagenes/MANTA_TRAMA_Y_FLECOS_COMPARATIVA.jpg) · [weaving recipe](../../../../common/ejemplos/cuenco/pruebas/manta/trama-y-grano/scripts/estudio_trama_manta.py). B7/C8: after a provisional profile and volume check, tested two thread families in perspective, with breaks and variable extent. The weave compresses into the valley and follows the turn, where another moderate light and shadow pass was tried. Then irregular fringe was added in short and long bunches, with small shadows in a separate layer. The first pass was rejected because weave and fringes were too subdued relative to the reference. **Check:** 186.498 visible pixels for weave and surface-value adjustment and 7.703 for fringe/shadows. Only the cloth layer changed and the tuft shadow layer was added. Smooth areas remain regular and the cloth-to-ground contrast needs better integration; not approved.

Reproduce from the [form-and-contact composite](https://github.com/vsalesa/books/blob/3592bd032e3a7d36d996873dd5bad560e8cb7bc2/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora): `python pruebas/manta/trama-y-grano/scripts/estudio_trama_manta.py base.ora --out salidas --reference original.png`.

### Stony ground around the blanket

[Original, before, pebbles, and shadows](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/gravilla/imagenes/PEDREGAL_COMPARATIVA.jpg) · [recipe](../../../../common/ejemplos/cuenco/pruebas/piedras-y-suelo/gravilla/scripts/estudio_pedregal.py) · [current editable composite](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_ESTUDIO.ora). D9/D10: drew 428 pebbles and grains in clusters, with quiet areas, lit faces, and increasing sizes toward the foreground. Rejected a larger shadow that made pebbles seem pasted on. The new pass leaves faint dust as a base and separates short contact from soft falloff. **Visible check:** 51.208 ground/gravel pixels and 11.359 shadow pixels. Adds separate layers beneath the blanket without modifying any earlier PNG. The resulting working composite has 18 layers. Ground is still cleaner than the original; the effect of the cloth edge and the transition between fine sand and gravel remain open. This is neither final art nor a replacement for the original.

Reproduce: first run the blanket section/weave recipe on its pinned base, then feed that output into `python pruebas/piedras-y-suelo/gravilla/scripts/estudio_pedregal.py base.ora --out salidas --reference original.png`. Both scripts use the reference only in comparison sheets. Observe again before making the next correction instead of applying changes in bulk.


### First use of external techniques: local glazing

[Original, before, and both passes](../../../../common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_VELADURA_COMPARATIVA.jpg) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/scripts/estudio_veladura_manta.py). Preflight analysis published in [integrated painting techniques](../../../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md). Secondary reference: [plain-weave wool, 90.5.159, Met](https://www.metmuseum.org/art/collection/search/443645); useful for identifying thread families, not for this cloth's drape or lighting. The wash/glaze sequence was adapted for a Python mask and alpha composite trial; no external engine was used or simulated.

- **Layer 1:** broad glaze with a nominal maximum of 0,27 before masking. Reserved a softened strip along the crest and preserved existing threadwork. 17.868 visible pixels change within x939–1209, y409–520; 95th percentile of mean RGB differences: 27.
- **Layer 2:** rejected an overly oval patch. The retained trial confines gentler darkening to the valley arc; 5.736 pixels change versus layer 1, within x951–1198, y412–474, with a 95th percentile of 11,67. No original layer changes; outputs are generated separately. The light is not repainted and ground, contacts, and parts retain their pixels outside the local area.
- **Verdict:** the first pass clarifies the fold without erasing weave. The second does little at output scale and is not yet integrated. Weave remains too periodic; inspect and test it separately instead of muddying the valley with more tone.

Reproduce from the [pinned 18-layer composite](https://github.com/vsalesa/books/blob/30e1717b7d28f7c264270852b6bb8d246e3332ad/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora) with `python pruebas/manta/pliegues-y-volumen/scripts/estudio_veladura_manta.py base.ora --out salidas --reference original.png`. The reference is optional and used for comparison only. The trial ORA is reproducible with the script; do not overwrite the master.


### Preparing the high ridge of the blanket

[Prior plan for techniques and checks](NOTAS_TECNICAS_DEL_CASO.md#aplicación-antes-de-pintar--cresta-alta-detrás-del-cuenco). Compare values leading to the tip first, without changing its outline or weave. Preparing the record alone does not establish a result.


### Light narrows toward the tip of the high fold

[Original, before, fixed and tapering widths](../../../../common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/imagenes/MANTA_LUZ_PUNTA_COMPARATIVA.jpg) · [trial layer](../../../../common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/imagenes/MANTA_LUZ_PUNTA_CAPA_1320x646.png) · [regeneration script](../../../../common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/scripts/estudio_luz_punta_manta.py). Applied the [technique record agreed before painting](../../../skills/copiar-por-observacion/PLAN_TECNICAS.md). The control uses a constant radius of 12 px; the trial adjusts it from 4,8 to 18,6 px from tip to broad section and varies light and midtone on both sides. Silhouette and weave are preserved, with no added lines, pure whites, or ground shadow. 9.999 visible pixels change with fixed width and 10.496 with a tapered gradient against the same starting point; the main changes fall within x453–603 and y101–227, with identical alpha.

**Reading:** the crest now separates from the receding face without a difference map, and the width change reads in the crop. It does not yet match the more organic chain of folds in the original; our silhouette remains too high and simple. Do not reuse the light strip as a universal recipe or incorporate it yet. Reproduce from the [pinned baseline composite](https://github.com/vsalesa/books/blob/30e1717b7d28f7c264270852b6bb8d246e3332ad/escuela-agentes/dibujo/CUENCO_MONTAJE_ESTUDIO.ora) with `python pruebas/manta/puntas-y-perfil/scripts/estudio_luz_punta_manta.py base.ora --out salidas --reference original.png`; the reference only feeds the comparison.

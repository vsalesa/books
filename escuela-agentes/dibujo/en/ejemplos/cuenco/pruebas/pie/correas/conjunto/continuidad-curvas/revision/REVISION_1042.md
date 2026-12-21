# 1042 · Dec 21, 15:30 Madrid · Ten outline and light corrections 1042 · 40 comparisons since plate 1002 (89 since 953).

Not adopted. A1 and A4a highlights recede, but A4b retains the transverse seam and D1 creates an isolated mark. Retained 992 and master unchanged; archive 35/100.

One render of ten changes (438 pixels). Twelve controls passed; red marks changes from 1041 alone. A4a (skin) and A4b (leather) have disjoint edit supports; their crops overlap to show their relationship. The whole-foot sheet includes 992 and the 50% original overlay.

[Full foot comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_PIE.jpg) · [Ten numbered crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_RECORTES.jpg)

- **(corrección)** A1: bright notch is fainter, not gone.
- **(corrección)** A3: distal fall improves without moving its neighbor.
- **(corrección)** A4a: less lateral skin glare.
- **(corrección)** A4b: transverse leather join still visible.
- **(corrección)** A5: upper shoulder appears without touching support.
- **(corrección)** B4: local light recovered before the fall.
- **(corrección)** C1: clearer valley with a dark entry mark.
- **(corrección)** D1: both slopes are clearer, but read as an isolated mark.
- **(corrección)** D2: more continuous inner return, still faint.
- **(corrección)** D4: clearer upper face; distal contact unchanged.

Next: keep local evidence, not the entire 1042 study. Isolate D1's patch and extend the A4b transition; do not replay fields or start thread texture.

## Follow-up diagnostic: continuity across the surface

[700% plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_CARAS_POS1042.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_caras_pos1042.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_caras_pos1042.py). No new drawing. Relative luma subtracts the local smoothed background (σ 2.25 px); it is neither physical width nor a standalone acceptance criterion.

- **A4b (F1b 1.10; L5c 0.59):** at x=1114–1120, peak relative luma rises from ~0 to 43 between y=349 and 350, compared with 7→44 in the original. But at y=352–353, 1042 still peaks at 36 and 39 versus 18 and 4. Lowering one critical pixel won't fix this join: the same plane needs to roll off across adjacent rows. Before revisiting the protected y≥350 boundary, separate leather from skin and confirm both anchors.
- **C1 (F1b 1.10; L5c 0.59):** relative-luma RMSE falls from 21.96 to 13.38. At x=1195, y=221–227, even the peak is −1 versus +29 in the original. The trough improves but its bright lip stops at the patch exit. Trace that lip instead of darkening the entry again.
- **D1 (F1b 1.10; L5c 0.59):** RMSE falls from 23.24 to 14.15 at y=250–254, but peak relative luma at y=255–259 is only 0–6 (original: 38–48, x=1266–1276). The light alongside the fold lacks longitudinal continuity. Confirm the surface at both ends before changing the field; do not broaden the mark or touch the D5 shadow.

Weights are nominal, not cumulative deductions. Reproduce from the scripts directory with `python continuidad_caras_pos1042.py ORIGINAL.png 992.png 1041.png 1042.png OUTPUT`, using the registration from `lote_planos_1015.py`. The two diagnostic runs produced byte-identical plates and CSVs. Only draw the next batch if an A1–D5 review yields at least ten independent, measured, compatible corrections.

## A1–D5 sweep before the next batch

**New evidence in two areas; neither painted.** [Separate B3 and C2 normals](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/normales_enlace_pos1042.py). Run from scripts: `python normales_enlace_pos1042.py ORIGINAL.png 992.png 1042.png OUTPUT.csv`. 21 stations between the 1017 knots, three scales, two identical CSVs. Slopes are luma per pixel, not width.

| ID | Prior decision |
|---|---|
| A1 | Do not repeat the brightness adjustment; the residual notch still lacks a newly measured skin/leather separation. |
| A2 | Keep the crossing; distinguish face from edge before moving the anchor. |
| A3 | Keep the local fall as evidence; no other corresponding stretch measured. |
| A4 | A4b continuity remains open; do not alter A4a or remove the y≥350 guard without two anchors. |
| A5 | Preserve lower contact; do not change the shoulder again without different evidence. |
| B1 | Do not reopen the treated trough without checking its exit join. |
| B2 | Do not alter the diagonal; no two new corresponding contours. |
| B3 | **(corrección) Prepare the inside of the fold**, separate from the lower rise. At x=1132, 1133, 1135, 1136 the median fall is 22.18 in the original and 2.20 in 1042 at σ1.15; the shortfall holds at the other two scales. Preserve the measured lower edge. |
| B4 | Keep the local light evidence only; leave lower contact unchanged. |
| C1 | Missing bright lip identified; prepare exit anchors instead of repeating the dark entry. |
| C2 | **(corrección) Prepare the turn before the knot** without moving the cord. At x=1214, 1215, 1217, 1219 the fall at σ1.15 is at −4.00 px in 1042 versus 0.00 in the original (medians); the sign of the offset holds at the other scales. The later rise is not the turn. |
| C3 | Do not move knot or cord: a new distinguishable leather stretch is missing. |
| C4 | Keep the outer contour guarded; a new exit of the inner turn remains to be measured. |
| D1 | Prepare a continuous light path with two anchors; do not repeat the patch or extend it into D5. |
| D2 | Keep the inner return; identify a fresh station beyond the tested band. |
| D3 | Retain the local join; do not confuse it with D5. |
| D4 | Preserve distal contact; do not reintroduce a second sole. |
| D5 | Real shadow guarded; skin continuity still needed without repeating the lightening. |

B3 and C2 map to nominal F1b (1.10) and L5c (0.59); do not stack deductions. Neither is ready to paint: confirm the longitudinal path and neighboring controls first. Fewer than ten changes ready; 1042 remains a candidate, 992 retained, archive 35/100.

## Check: paired edges before changing widths

[Reproducible measurement](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/pares_anchura_pos1042.py): from scripts, run `python pares_anchura_pos1042.py ORIGINAL.png 992.png 1042.png OUTPUT.csv`. 36 oblique normals, three scales, two identical CSVs. Figures use common-grid pixels and are separations between opposing slopes, not confirmed widths. Enlarged visual check: the leather edge, its relief and the shadow on skin are not interchangeable.

| Area | Evidence and decision before drawing |
|---|---|
| A3/A4 | y=328–342, excluding y=334 (the reference peak jumps to an internal streak at σ1.15). Median 48.5 in 1042 versus 55.0–56.0 in the original; at σ1.15 the negative edge falls 4.5 px farther out and the positive edge 11 px farther in. Do not widen symmetrically: first distinguish leather from skin on the A4 side, leaving the lower guard untouched. |
| B2/B3 | x=1152–1168, excluding x=1158 (peak jump). At σ1.15: 43.25 versus 44.75; even the sign of the difference reverses at σ0.65. No stable evidence for widening B. The inner fall already measured in B3 is a different feature, not the lower edge. |
| C1 | x=1168–1180, before the C1 patch. At σ1.15: 22.5 versus 25.5, both 1042 peaks about 1.5 px farther in; the shortfall holds at the other two scales. Check whether the lower transition belongs to leather or shadow before moving either edge. No shortfall at x=1180 at this scale. |
| D2/D3 | y=286–292: median inner peak matches at σ1.15 (−10.5); the outer peak is +7.25 versus +8.75. Median separation drops from 19.5 to 17.75. Look for continuity on the outside alone without moving the inside or D5. At y=276–284 the dominant inner edge changes: do not extrapolate upward. |

F1b (1.10) for profile continuity and L5c (0.59) as a check for tonal confusion; nominal weights, do not stack deductions. D2 is a candidate for confirmation, not a drawn trial or an approved correction. No change to version, rubric or archive.

### Which edges survive a small registration error

[Measured contours marked on both crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAZAS_PARES_POS1042.jpg) · [Sensitivity script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/estabilidad_pares_pos1042.py). Nine translations of the original (−0.75, 0, +0.75 px on each axis), three scales. Yellow: falling luma. Red: rising luma. The plate shows nominal registration at σ1.15; the script's CSV also records the runner-up peak to detect when an internal streak overtakes an edge. This test neither changes the registration nor proves physical width by itself.

- **Outer A4 (corrección):** at y=336, 338, 340, the original's red edge is farther out under every perturbation, by 8–12 px on the common grid. The yellow trace over skin has competing peaks. Prepare only the outer corridor above y=343; do not infer how much to widen all of A or repeat the A4b join at y=349–353.
- **B3:** the red marker jumps between face and shadow by up to 20 px at x=1158. Reject it as a width measure; the inner fold remains a separate problem.
- **C1:** at x=1172, the red marker jumps by up to 9 px and its runner-up peak reaches 95.5%. Do not move the lower edge based on that reading; locate the leather edge separately from the shadow first.
- **Outer D2 (corrección):** at y=276, 278, 280, 282, 284, 286 and 288, the red edge is 0.5–4 px farther out in the original; at y=290–292 it is no longer robustly separated. Use those last rows as exit anchors. Do not move the inner edge, its light, or the D5 area.

Outer A4 and outer D2 are bounded geometry candidates, distinct from previous surface adjustments. They map to F1b (nominal 1.10), with L5c (nominal 0.59) as the check against mistaking light for geometry. No new drawing.

### Where each outer correction starts and ends

[Inventory of row-wise peaks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclajes_exteriores_pos1042.py). From scripts: `python anclajes_exteriores_pos1042.py ORIGINAL.png 1042.png OUTPUT.csv`. 83 rows at three scales; two identical CSVs (1,171 peaks recorded). This horizontal section checks longitudinal joins rather than estimating width again.

- **Outer A4 (corrección):** the largest clear offsets precede the final bulge: y=324, 330, 334 give 13, 11 and 10 px at σ1.15. At y=338, the dominant crest at x=1115.5 matches, but the original has another farther out at x=1119.5, which connects to y=343–344 where both contours match. Preserve that exit and do not drag the A4b join. Do not anchor the start at y=324: that already has a large difference. Trace upward to the A/B crossing and preserve occlusion before preparing the field.
- **Outer D2 (corrección):** at y=255, the match at x=1280.5 is a false outer anchor: in the original the weaker peak x=1286.5 (9.73 versus 15.81) continues to x=1287.5 at y=259 and x=1291.5 at y=268. At y=284, the exterior still differs by 3 px, and at y=290 it matches at x=1294.5. Preserve that exit; do not start at y=276 or join to the inner peak at y=255. Locate the start at the D-to-knot join before moving the contour. Keep the geometry field separate from interior light D1 and shadow D5.

Both edits remain pending an upper anchor. F1b (nominal 1.10), L5c (nominal 0.59) to distinguish the inner crest; no new score, painting, or archive increment.

### Entries and three separately measured contacts

[Contact check](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_apoyos_pos1042.py): from scripts, run `python continuidad_apoyos_pos1042.py ORIGINAL.png 1042.png OUTPUT.csv`. 22 reference stations, three scales, byte-identical reproduced CSV. These are signed slopes at the original's location, not contour displacements.

- **Outer A4 / outer D2:** the enlarged view does not confirm a free entry anchor. A4 starts under the crossing: at y=312 the original's x=1097.5 marker competes with x=1128.5 (9.1 versus 9.3 at σ1.15); the strongest peak does not identify the sloping leather edge under the crossing. In D2, y=232 has two equal signals (16.1) separated by 7 px, and at y=238 the inner peak x=1270.5 outweighs the outer peak x=1278.5 (26.2 versus 19.2). Do not anchor at the cord or extend either line underneath the occlusion.
- **A5 (corrección):** at x=1124–1139, before the 1042 shoulder, a diagonal fall/return pair is missing. At σ1.15, medians are 9.88/12.17 in the original versus 1.07/−3.38 in 1042. The return reverses sign at 6/6 stations across all three scales. Prepare one transition edit rather than counting its sides separately; protect the lower contact.
- **B4 (corrección pending anchors):** at the end of B, x=1218–1230, the expected rise is −2.60 versus +16.42 at σ1.15. Its height varies sharply: check whether it belongs to the leather edge or the shadow at the turn before linking it. Do not repeat the 1042 highlight.
- **D4 (corrección):** at x=1236–1248 the original has a continuous positive edge at y=333.5–335.5, median 17.18 at σ1.15; 1042 registers 0.15. This is above and before the protected contact, not a second sole. Prepare that edge without extrapolating to the distal contact or the already tested x≥1250 field.

A5 and D4 join preparation under L5c (nominal 0.59), with P5a (nominal 0.40) as the contact check. Do not stack deductions or count B4 as ready. No new version.

### Four lighting edits prepared for a combined batch

[Reproducible fields](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparacion_bandas_pos1042.py) · [Numerical check](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preparacion_bandas_pos1042.csv). From scripts, run `OPENBLAS_NUM_THREADS=1 python preparacion_bandas_pos1042.py ORIGINAL.png 1042.png OUTPUT.csv`. The fit uses even stations and two scales; the check holds out odd stations and three different scales. Fit lighting slopes without importing reference pixels or moving a silhouette. No image was generated.

| ID | Edit (corrección) | Predicted RMSE at σ1.15 | Protected by construction |
|---|---|---:|---|
| A5 | Recover the fall and return of the diagonal transition. | 10.88→7.41 | x≥1142 and rows y≥377; earlier shoulder untouched. |
| B3 | Recover the inner fall of the fold without widening B. | 13.32→11.10 | Rows y≥322; the visible lower edge will be checked separately. |
| C2 | Recover the leather turn before the knot. | 12.36→9.35 | Rows y≥240 and x≥1231; cord stays in place. |
| D4 | Recover the upper edge before contact. | 13.19→9.32 | Rows y≥340 and x≥1250; distal contact untouched. |

12/12 holdouts reduce predicted error without overlap or channel clipping. Longitudinal variation is limited at the ends, but check the full foot for new marks. The response on neighboring bands reaches 2.01 slope units, not zero. L5c (nominal 0.59) and, for A5/D4, P5a (0.40) as a contact check. Four prepared fields, not four trials or four accepted edits. At least six additional compatible edits are needed before drawing.

### Three more transitions, leaving protected areas untouched

[Reproducible fields](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparacion_enlaces_pos1042.py) · [Numerical check](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preparacion_enlaces_pos1042.csv). From scripts, run `OPENBLAS_NUM_THREADS=1 python preparacion_enlaces_pos1042.py ORIGINAL.png 1042.png OUTPUT.csv`. Same even-station fit and odd-station holdout, now also row-oriented for D3. The four previous fields reproduce their byte-identical CSV; the three new ones overlap neither those fields nor each other.

| ID | Edit (corrección) | Predicted error at σ1.15 |
|---|---|---:|
| A1i | Recover the inner trough at x=1005–1023, y≈289–291. Leave the bright edge y≥295 and the previously tested notch x≈1037 untouched. | 18.04→11.89 |
| C1l | Continue the bright lip after x=1195, do not darken the entry again. Keep the lower edge y≥227 protected. | 9.04→8.03 |
| D3l | Recover the light return at y=301–320, below the earlier join. Protect the inner fall without shifting the contour. | 10.57→8.31 |

9/9 holdouts reduce predicted error without channel clipping. Do not count B1 x=1132–1136 as another edit: its fall at y=313–314 is the same B3 fold. Do not include D1 yet: at y=255–259 the crest falls on the D5 shadow guard and has not been separated. L5c (nominal 0.59); do not stack contour deductions. Seven fields prepared in all; at least three compatible edits still needed. No render, acceptance or archive increment.

## 1043 plan · ten edits for a single render

[Numbered plate before painting](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MAPA_BANDAS_1043.jpg) · [Ten-band check](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preparacion_remates_pos1042.csv) · [Fields](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparacion_remates_pos1042.py) · [Plate code](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/mapa_bandas_1043.py). The plate shows the original and unchanged 1042 with the exact bounds of each edit support. Start the candidate from 1042 and compare with retained 992 as well. Leave the master, silhouettes and stitching untouched.

| ID | Decision |
|---|---|
| A1 | 05 (corrección): recover the inner trough separate from the bright edge. |
| A2 | Out: crossing anchor not isolated. |
| A3 | 08 (corrección): recover the light of the first inner plane above y=346, distinct from the end worked in 1042. |
| A4 | Out: keep crossing guards and transverse join untouched. |
| A5 | 01 (corrección): connect the fall and return of the diagonal transition. |
| B1 | Out: the feature measured at x=1132–1136 belongs to B3, do not double count. |
| B2 | 09 (corrección): soften the overly sharp slope before x=1175; do not shift the diagonal. |
| B3 | 02 (corrección): recover the inner fall while preserving width. |
| B4 | Out: the edge and shadow are not yet separated. |
| C1 | 06 (corrección): continue the bright lip without reworking the dark entry. |
| C2 | 03 (corrección): recover the turn before the knot, do not move the cord. |
| C3 | Out: the candidate highlight may belong to the knot. |
| C4 | Out: need anchors to change the end of the turn. |
| D1 | Out: the lower crest partly matches the D5 guard. |
| D2 | Out: do not move the edge from a false anchor. |
| D3 | 07 (corrección): recover the light return below the join, not the edge. |
| D4 | 04 (corrección): recover the upper edge and preserve distal contact. |
| D5 | 10 (corrección): balance slopes in the skin at y=263–272 before the tested end; do not lighten the entire blur or touch x≥1264 or the cord. |

The three new fields reduce predicted RMSE at σ1.15: A3 16.75→11.98; B2 4.48→3.76; D5 4.03→3.25. All 30 holdouts improve numerically without overlap or channel clipping. This does not imply visual improvement. L5c (nominal 0.59); for A5/D4 use P5a (0.40) as a contact check, not a duplicate penalty. Render all ten together and check supports, 100% view, crops, red against 1042 and the 50% overlay. Do not retain a candidate with a new mark.

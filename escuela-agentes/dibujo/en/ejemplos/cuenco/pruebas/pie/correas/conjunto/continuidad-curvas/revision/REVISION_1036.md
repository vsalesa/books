# Dec 20, 09:00 Madrid · Ten volume sections 1036 · 34 comparisons since 1002 was shown at 19:45 (83 since plate 953).

B2 and C2 regain local volume without shifting their edges. A1 and D5 leave light patches that do not follow the form. Not adopted: retained 992, master unchanged.

[A1–D5](PLAN_1036.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/volumen_1036.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1036.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_volumen_1036.py)

One rendering, 1900 pixels, ten disjoint masks, 0/42 closed checks; archive 29/100. Strict exit 0, eight clear controls. B2/x1186: −3.29→−21.14 (reference −27.46); C2/y237: +1.23→−14.78 (reference −21.93). D5/y259: +1.20→+19.35, but the full-foot reading does not improve.

- (corrección) A1: ridge appears as an isolated patch.
- (corrección) A3: leather is more convex; skin untouched.
- (corrección) A5: rebound decreases, hollow still incomplete.
- (corrección) B2: valley reads better without moving the ramp.
- (corrección) B4: shoulder appears, but contact separates.
- (corrección) C1: upper plane brightens; still too uniform.
- (corrección) C2: inner valley returns without shifting cord.
- (corrección) C3: local relief rises; C4 protection intact.
- (corrección) C4: inner fold darkens without moving outline, still far at y187.
- (corrección) D5: measured convexity rises, leaving a light patch.

Next: keep B2/C2 as local evidence. Do not retry a centered D5 highlight; the skin needs a transition connected to surrounding values, not an isolated ridge.

## 20 Dec, 09:30 Madrid · Tonal continuity (no new drawing)

24 successive differences per station, median of three lines and two smoothing scales (σ 0.8 and 1.4). A new reversal requires opposing reference and candidate slopes of magnitude ≥3 levels/pixel, not present at that threshold in 992. These are neither independent samples nor width measurements.

- **A1**: 4 new reversals at σ 0.8 and 1 at σ 1.4. At x1000, y286→287, the reference rises by +4.55 while the edit goes from −2.67 to −4.20. The highlight does not continue in the direction of the face.
- **D5**: no new reversals at the threshold, but the fall starts too early and concentrates. At y259, σ 0.8, the largest fall from x1257 to x1263 is at x1259→1260 (−8.48) in 1036, versus x1261→1262 (−18.67) in the reference. At x1262→1263, 1036 falls just −1.38 against −11.19. Do not shift the brightness peak: the transition into the leather shadow is the problem, and that shadow remains protected.
- **B2/C2**: B2 adds no reversals at either scale. C2 adds one at σ 0.8 in y237, none at 1.4; both remain local clues, not acceptance.

Reproduce from scripts/ with `python diagnostico_continuidad_pos1036.py ORIGINAL RETAINED CANDIDATE OUTPUT.csv`. 992 against itself: zero new reversals. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_continuidad_pos1036.py). Not a new trial; 29/100, 992 retained, master untouched.

## 20 Dec, 10:00 Madrid · C4: separate the turn from the silhouette

Matched-scale comparison across 20 heights at two smoothing scales (σ 0.8 and 1.4). The skin-to-fold fall is measured separately from the leather-to-background rise. Slope peaks do not define width on their own: reject them if they hit the search limit or jump to another structure.

- **y187:** inner turn at x1262.5 in the reference, x1259.5 in 992 and 1036 at both scales. The outer edge is at x1267.5 versus x1273.5; 1036 leaves it unchanged. The two signals are 5 versus 14 px apart: darkening the middle does not correct the turn's offset.
- **y191:** inner turn still 2–3 px toward the skin in 1036. At y199 it remains 2–3 px off, without any edit. In the upper part, the consistent direction for the inner fold is rightward (towards the leather), without chasing the outer silhouette.
- **y207–217:** the reference hits the inner search limit at y207 and switches peaks between scales at y217. Do not extend the same correction downwards or remove the C3 guard; the contact line there is still unresolved.

Next: trace the upper turn between two anchors and taper it before the junction. Keep the outer silhouette fixed in this upper region during the test too, not just at y207–224. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_c4_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_bordes_c4_pos1036.py). From scripts/, run `python diagnostico_bordes_c4_pos1036.py ORIGINAL RETAINED CANDIDATE OUTPUT.csv`. No new drawing; 992 retained, 29/100.

## 20 Dec, 10:30 Madrid · Screening isolated contributions

[Sheet](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/aportes_pos1036.jpg) · [Footprints](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/aportes_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejo_aportes_pos1036.py). These are crops from existing trials, not a new drawing. 11 complete footprints checked against 992: no overlap or proximity to other edits from the same study within 2 px (Manhattan distance). Technical separation does not imply visual improvement.

- A1: exclude the light patch.
- A2: exclude; the crossing must read clearly, not merely lighten.
- A3: exclude; the relief does not restore the edge.
- A4: exclude; leaves a step.
- A5: exclude; the band remains separate from the contact.
- B1: exclude; the 1035 pixel group touches another edit, isolate first.
- B2: retain as local candidate; the 1036 valley adds no measured reversals.
- B3: exclude; likewise needs its footprint separated.
- B4: exclude; the shoulder does not restore the join.
- C1: retain as local candidate; 1032 transition without brightening the whole face.
- C2: retain as local candidate; 1036 works before the cord without shifting it.
- C3: exclude; falls short of reference relief and leaves a dark mark.
- C4: exclude from recombination; prepare the upper turn with the measured anchors.
- D1: exclude; no isolated candidate in this selection.
- D2: protected; ambiguous edge signals.
- D3: exclude; transition smoother in 1032, but the turn flattens.
- D4: retain as local candidate; 1035 reduces contrast without adding a second sole.
- D5: exclude; no centered brightening.

Four reusable contributions for comparison, **not approved as a group**. Not enough to execute. Combine only when there are at least ten distinct defensible changes, including new treatments for failures without a contribution, and check the whole foot. Reproduce alongside the clean PNGs for 1031, 1032, 1035 and 1036: `python cotejo_aportes_pos1036.py ORIGINAL RETAINED OUTPUT_PREFIX`. 992 retained, 29/100.

## 20 Dec, 11:00 Madrid · B1 and B3: separate the fields, do not crop the result

The footprints touch when dilated (B1: 9 neighboring pixels; B3: 7), but their original fields do not overlap. The sum of all 11 fields reproduces archived 1035 **exactly**. No candidate was recomposed and no reference pixels were copied. The sheet shows unmodified 1035 in the clean panel; only red isolates a footprint.

- **B1 is a recoverable local contribution:** 176 pixels. Across 24 stations the slope-peak RMS error drops from 2.29 to 1.87 px; at x1143–1153 it drops from 3.19 to 2.39 px. The maximum second-difference jump does not increase (1 px). This is not width or acceptance; review the join at final scale.
- **B3 stays out:** 210 pixels. All four fitted contrasts get closer, but the light strip over the neighboring material remains visible. Before rebuilding, separate contact from face lighting instead of trimming the same strip.

B1 joins B2, C1, C2 and D4 as the fifth isolatable contribution. The minimum of ten is not met. [Sheet](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/anclas_aisladas_pos1036.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_aisladas_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/aislar_anclas_pos1036.py). From scripts/, run `python aislar_anclas_pos1036.py ORIGINAL RETAINED PNG_1035 OUTPUT_PREFIX`. 992 retained; master and 29/100 counter unchanged.

## 20 Dec, 11:30 Madrid · Anchors for rebuilding profiles

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_reconstruccion_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_reconstruccion_pos1036.py). Three-line medians at two scales; record signed peaks without calling them widths. Reject peaks at window edges, weak peaks and peaks that switch structures. The CSV flag only filters window edges and amplitude; it does not replace comparison.

- **A1**: x1018–1028, the reference's lower transition lies 2–6 px higher. At x1022, 992 rises by +49.09 against +21.64. Build one softer edge, replacing the old one instead of highlighting the ridge again.
- **A2**: at y302 the reference rises at x1103.5 (+21.90) and falls at x1106.5 (−17.88). 992 has no reliable pair. Do not move an undetected edge: reconstruct the narrow visible strip between leather and gap without extrapolating into the occlusion.
- **A4**: y337–346, the rise is 4–8 px to the right. Build a continuous curve and terminate column by column; do not repeat the horizontal end that left a step.
- **C4**: y185–199, the inner fold needs to move 2–4 px toward the leather. Taper before the join and keep the upper and lower outer silhouette fixed.
- **D3**: y287–291, the fall is 3–5 px to the right at both scales. At y285 two signals compete: do not interpolate through that row. Consider only the continuous lower span without entering D5.
- **D1/D5**: not ready. D1 jumps between incompatible offsets/directions; D5 has no matching fall in 992 at both scales. Protect the Achilles shadow and separate the planes before editing.

These five targets prepare new corrections; the five isolated contributions from older trials do not count as new changes toward the minimum. No trial 1037 was generated. From scripts/, run `python anclas_reconstruccion_pos1036.py ORIGINAL RETAINED OUTPUT.csv`. 992 retained, 29/100.

## 20 Dec, 12:00 Madrid · Plan 1037: rebuild material planes

[Reference and 992, five crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/pares_material_pos1036.jpg) · [Tonal pairs](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_material_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/pares_material_pos1036.py). These are value signals, not widths. Two scales and three-line medians. See the preceding section for the first five findings. Ten scoped new interventions for **one output**; not executed yet.

- A1 (corrección): replace the harsh lower transition with one anchored ramp; protect the ridge.
- A2 (corrección): rebuild the visible strip's rise and fall without moving the occlusion.
- A3 (corrección): rebuild the leather-to-skin turn as a pair, without dragging skin. At y346 the reference falls at x1064.5 and rises at x1068.5; 992 lacks the rise at both scales.
- A4 (corrección): rebuild the profile and taper per column, not horizontally.
- A5 (corrección): follow the diagonally rising shoulder in y365–375 (x1141.5→1125.5 at σ 1.4). Gradually taper the fall toward y373, where it weakens. Do not draw a fixed line.
- B1: do not redo the tangent; retain the 1035 contribution separately.
- B2: do not move the ramp; retain the 1036 valley separately.
- B3 (corrección): soften the false inner contact edge from within the leather face. At x1158, 992 falls −12.69 at y338.5 with no matching fall shown there; the next reference minimum hits the search limit at y352.5. Do not move the sole or fill the gap.
- B4 (corrección): model the shoulder and nearby fall together (x1209, y347.5→353.5 at σ 1.4); do not drag the sole's distal rise.
- C1: do not brighten the whole face; 1032 contribution stays separate.
- C2: protect the cord; 1036 tonal contribution stays separate.
- C3: exclude; relief remains ambiguous next to the neighboring strip.
- C4 (corrección): recover the upper inner turn and taper before the join; hold the outer silhouette fixed.
- D1 (corrección): rebuild only the inner fall x1268.5→1271.5 in y243–253, with lower confidence at y249; the rise jumps 7 px between rows, so do not use it to move the profile.
- D2: protected; competing edge signals.
- D3 (corrección): recover the lower curve only at y287–291, excluding competing peaks at y285.
- D4: contact and background protected; 1035 contribution stays separate.
- D5: protected where no matching fall is found, with no lightening or shadow shift.

Before drawing: measured anchors, disjoint masks, cord and shadows protected. If one of the ten edits loses support after outlining it, revise the plan; do not pad. Older contributions do not count toward the minimum. Reproduce with `python pares_material_pos1036.py ORIGINAL RETAINED OUTPUT_PREFIX`. 992 retained, 29/100.

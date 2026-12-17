# Ten joins together 1004

**Dec 16, 23:00 Madrid.** Ten corrections in one output: 1,239 pixels from control 1003, without overlap. The A2 gap and D5 blur are reduced. The A3 double edge and C4 kink remain. 1004 rejected, 992 retained, master untouched. 2 comparisons since 1002 was shown at 19:45 (51 since plate 953).

[![1004](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_PIE.jpg)

[Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1004_RECORTES.jpg) · [Mapa de decisiones previo / Prior decision map](REVISION_1003.md#salidas-a3-c2-c4)

1003 was only a technical control, not a retained study. Nine joins were constructed with smooth pigment fields falling to zero before the controls; C4 was rebuilt with material from copy 999 at the same height, not from the reference. C4 preflight follows the exterior edge at y222–228 and confirms that it approaches the existing branch at y234–235, excluding the branch switch lower down. Red shows changed pixels versus 1003 only.

- [ ] **A1** · Excluded: no new separation of lower arch and the skin fold.
- [ ] (corrección) **A2** · Gap between branches +21.68→+5.18 (reference +6.00); the upper arc still reads as added. Partial.
- [ ] (corrección) **A3** · Secondary rise increases from +7.50 to +8.08 (reference +2.60). Failed.
- [ ] **A4** · Excluded: the turn and seat still lack a shared anchor.
- [ ] (corrección) **A5** · Left drop −27.15→−24.30 (reference −12.44); the tab remains stiff. Partial.
- [ ] (corrección) **B1** · Leather flank −9.69→−15.14 (reference −18.00); clearer, but the whole exit does not connect. Partial.
- [ ] **B2** · Excluded: preserve measured curve and width.
- [ ] **B3** · Excluded: the edge cannot be separated from shadow over a sufficient run.
- [ ] (corrección) **B4** · Transverse gradient +14.36→+13.22 (reference +4.20); the lateral cut remains visible. Partial.
- [ ] **C1** · Excluded: preserve the upper edge that already agrees.
- [ ] (corrección) **C2** · Lip drop −4.29→−12.67 (reference −16.50); the shape is still discontinuous. Partial.
- [ ] (corrección) **C3** · The join softens the lower cut in the crop, without validating the whole knot. Partial.
- [ ] (corrección) **C4** · Exterior edge x1267→1274 at y224 (reference x1273); an internal cut is introduced. Failed.
- [ ] **D1** · Excluded: the lace-tip transition still switches branches.
- [ ] **D2** · Excluded: preserve the lower arc; do not infer the upper one.
- [ ] **D3** · Excluded: the partial volume result does not justify retouching the same area again.
- [ ] (corrección) **D4** · Entry −10.32→−8.30 (reference +19.80), still reversed. Failed.
- [ ] (corrección) **D5** · Early skin drop +17.82→+4.47 (reference −2.29); core and contact preserved, residual blur remains. Partial.

Nominal rubric: F1b (1.10) A2/A3/C4; L5c (0.59) C2/D5; P3c (0.50) B1/C3; P5a (0.40) A5/B4/D4. Scores and weights unchanged.

**Decision: do not adopt 1004.** Measured joins improve locally, but the whole foot still shows added lines at A and a stiff C return. Preserve partial evidence; do not iterate with the same fields or repeat warping, rectangular patches, or D5 lightening. Next hypothesis: trace the complete visible face and its junctions as one connected shape first, checking that an old edge does not survive beneath it. 999 previous candidate, 992 retained study, 982 paint base and 452 master untouched.

[Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1004.csv) · [Control C4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preflight_c4_1004.csv) · [Cotejo / Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1004.csv) · [Python estudio / Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1004.py) · [Python cotejo / Metrics](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_empalmes_1004.py)

<a id="caras-conectadas-a3-c4"></a>

## Separate false joins in A3 and C4 · 23:30 Madrid

Clean crops and 50% original overlay. For A3, sum upward pixel steps within the skin-to-leather fall; for C4, measure the dominant vertical rise at each x inside the return, with an exterior edge control. Three offsets of ±1 px and scales σ 0.7/1.0/1.4. The measurements do not identify widths.

- **A3:** at y346 and y350, the sum of rises between x1055 and x1061 in 1004 is +9.55 to +29.33; in the reference it is 0 to +6.46. The added rise falls at x1058 in all 18 sections from 1004. In 999 this span barely rises (0 to +0.22); the reconstruction introduced the double profile rather than inheriting it from the toe.
- (corrección) **A3:** start from the untouched 999 skin in that flank. Design one skin-to-leather fall into the trough, joining the two surfaces before applying pigment, at x1055–1071/y342–354. Do not retouch the lip on top of 1004 or add a third band. Preserve the toe and the A4 return. Check that the sum of rises on the skin flank does not exceed the reference range and that only one trough remains. F1b (1.10 nominal).
- **C4:** inside x1265/1268/1271, the three reference columns do not share a strong dominant rise at the same height across the 27 sections. 1003 and 1004 give 27/27 rises of ≥7 in the y217–220 band, narrowed to y218–219 in 1004. At x1274, however, the reference does brighten there in all nine probes: that is an exterior edge control and must not be erased. The persistent step is no longer just an exterior position problem.
- (corrección) **C4:** reconstruct one inner return face between x1264–1272/y216–225, continuous on both sides of y219. Preserve x≤1261 (lace/knot) and x≥1274 (exterior exit); do not shift the whole contour again. Check removal of the internal seam separately from external profile continuity. F1b (1.10 nominal).

Two new hypotheses to batch together; do not recount 1004 adjustments as corrections. No repaint or changes to scores or effective weights.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_conectadas_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_conectadas_1004.py)

<a id="anclas-a2-b4"></a>

## Anchors for the A2 crest and B4 seat · Dec 17, 00:00 Madrid

Clean crops and 50% original overlay. Vertical probes around the transitions, with lateral shifts of −1/0/+1 px and scales σ 0.7/1.0/1.4. Band medians describe surfaces under the probe, not physical boundaries or a width change.

- **A2:** before the arc already tested, at x1050/1054 the reference has an upper drop at y240–242 with a slope of −17.03 to −8.84; 1004 preserves the 999 profile, with only −4.90 to −1.61 and the peak spread over y240–248. At x1058 the receiving face remains too bright (subsequent difference +9.17 to +44.79 versus −5.82 to +10.38). Closing the gap at x1068 did not connect the crest to its start.
- (corrección) **A2:** extend the upper face to its visible start at x1049–1060/y239–260, joining it to the leather already below it. Define a shared boundary with the skin before assigning tone and check at x1058 that no detached light band remains. Do not remake the x1068 patch or move the opposite edge or B. F1b (1.10 nominal).
- **B4:** before the end, at x1196 the footbed brightens after the turn by +5.45 to +10.14 in the reference and +28.10 to +37.51 in 1004. Further on at x1208 the reference still brightens (+4.46 to +18.70), but 1004 darkens (−15.09 to −6.11). The main rise at x1208 already agrees at y347–348. The error changes sign within the same face and is not solved by another side patch.
- (corrección) **B4:** construct a single narrow receiving face from x1195 to x1213, connected to the terminal turn and the support already visible at both ends. Check the order of values after the turn on both sides of x1204 instead of lighting another isolated point. Preserve the end of the diagonal and lower rim; do not draw under occlusion. P5a (0.40 nominal).

A2, A3, B4 and C4 are defined for the next combined output. Do not recount 1004 retouches. No repaint below ten. No score or effective weight changes.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_a2_b4_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_a2_b4_1004.py)

<a id="raices-a5-b1-c2"></a>

## Visible roots of A5, B1, and C2 · Dec 17, 00:30 Madrid

Clean crops and 50% original overlay. Vertical probes with lateral offsets −1/0/+1 px and scales σ 0.7/1.0/1.4. The initial drop, turning face and receiving surface are separated. Positions are tonal signals, not measured widths or evidence of hidden edges.

- **A5:** at x1070 the reference falls into shadow at y385 in all nine readings, while 1004 does so at y389–390. The root-to-shadow difference is +27.80 to +43.38 in the reference versus +10.27 to +14.95 in 1004. The issue is not only the square end; the tab is not connected to the leather above it.
- (corrección) **A5:** connect the visible face of A to the tab at x1067–1072/y381–391, joining root and existing center without adding a boundary at the footbed. Preserve the toe, everything below y395 and the rim. Do not repeat the side cut attempted in 1003/1004. F1b (1.10 nominal).
- **B1:** at x1113/1117, beyond most of the latest patch, the reference drops at y306–308 with slopes −28.43 to −8.14; 1004 drops at y308–309 with −9.18 to −4.66. The upper face to shadow difference remains −0.01 to +13.50 in 1004 versus +28.42 to +70.23 in the reference. The central improvement does not construct the entry.
- (corrección) **B1:** build the visible leather entry at x1110–1122/y302–314 and join it to the section already turning at x1121. Hold the A silhouette and the exit to skin from y315 fixed. Do not fill the obscured part or repeat the shading at x1125. P3c (0.50 nominal).
- **C2:** at x1202 the face-to-shadow difference is +26.84 to +37.46 in the reference; in 1004 it is −1.99 to +16.46. At x1210 part of the drop is recovered without resolving the proximal join. At x1194/1198 the reference has a different profile; do not apply a uniform shift.
- (corrección) **C2:** connect the beginning of the lip at x1198–1206/y222–233 to the leather face continuing to the right, without extending it onto the skin again. Solve as a shared boundary with x1194 used as an outer control; preserve x≥1207 and y≥237. L5c (0.59 nominal).

A2, A3, A5, B1, B4, C2 and C4 are seven new changes. No repaint or score or weight change. Do not draw an output below ten.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/raices_a5_b1_c2_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/raices_a5_b1_c2_1004.py)

### Apoyos C3 y D4 · Dec 17, 01:00 Madrid

Registered reference, controls 999/1004, clean crops and 50% overlay. Tonal probes use three radii and three heights per station; the crest does not measure width.

- (corrección) **C3:** connect the short crest of the front branch to the cord without touching the C4 return. At y241, the 1004 crest matches the reference at x1232–1233, but at y247–250 it stays at x1233 versus x1230–1231. At y247 the x1231−x1236 difference is +8.78 to +23.51 in 1004 versus +26.71 to +59.47 in the reference. Join x1228–1238/y242–251 as one face aligned to y241; protect x≥1241. F1b (1.10 nominal).
- (corrección) **D4:** rebuild the receiving surface from x1253–1259/y326–332 into the middle face without shifting the sole rim. At y330, the x1254→1258 step is negative in all nine 1004 probes (−12.38 to −0.53) and positive in the reference (+8.83 to +25.37). At y334 the 1004 step instead overshoots (+4.66 to +11.33 versus −10.58 to +1.36). Use the lower seat from y334 as a control rather than extending the lift. P5a (0.40 nominal).
- **D5:** the blur is reduced, but the y272–274 skin gradient still has the opposite sign from the reference. Do not count another edit before finding a reproducible boundary between skin and contact shadow.

Nine changes ready: A2, A3, A5, B1, B4, C2, C3, C4, and D4. No repaint. One independent change is still needed before the batch; 1004 rejected, 992 retained, master untouched.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/receptores_c3_d4_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/receptores_c3_d4_1004.py)

<a id="flanco-inferior-d5"></a>

### Lower flank of the D5 blur · Dec 17, 01:30 Madrid

At x1255→1260/y272–274, all nine raw reference transects rise (+6 to +22); only one rises in 1004 (−6 to +3). Across three scales, the reference rises in 27/27 (+6.26 to +16.66), versus 0/27 in 1004 (−6.49 to −1.77). The 999/1004 pixels at x1252–1272/y272–277 are identical (1004 D5 footprint ends at y271). The steep drop sits further right: scope the receiving skin flank x1255–1263/y272–276 between the upper join and lower skin. Hold the core x≥1267 and the upper section y≤271 fixed. L5c (0.59 nominal). Do not repeat the upper 1004 lift.

- **A1** · Out: lower arc and fold cannot be separated.
- (corrección) **A2** · Connect the upper crest to its root.
- (corrección) **A3** · Remove the double lip with one skin-to-leather transition.
- **A4** · Out: no shared turning and support landmark.
- (corrección) **A5** · Connect the tab to the leather above it.
- (corrección) **B1** · Complete the visible entry without moving A.
- **B2** · Out: preserve measured width and curve.
- **B3** · Out: rim and shadow are still ambiguous.
- (corrección) **B4** · Join the exit to the footbed without shortening.
- **C1** · Out: preserve the aligned upper edge.
- (corrección) **C2** · Connect the lip root without extending it onto skin.
- (corrección) **C3** · Connect the front knot to the cord.
- (corrección) **C4** · Remove the internal join while holding the outer contour.
- **D1** · Out: the tab still switches branches in comparison.
- **D2** · Out: preserve the lower arc without inferring the upper.
- **D3** · Out: no new contour to justify a repeat edit.
- (corrección) **D4** · Rebuild the entry of the seat without shifting the rim.
- (corrección) **D5** · Recover the lower skin flank without painting the shadow core.

Ten corrections scoped and all 18 markers reviewed. Not yet rendered; 992 retained, master untouched.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/flanco_d5_1004.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/flanco_d5_1004.py)

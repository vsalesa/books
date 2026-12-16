# Ten shapes together 1003

**Dec 16, 20:00 Madrid.** One output, ten corrections and 1,840 pixels from 999, with no overlap. C3 recovers both flanks in 10/13 sections and A5 separates the tab better. A2 detaches, A3 doubles the edge and C4 adds a step. 1003 rejected, 992 retained, master untouched. 1 comparison since 1002 was shown at 19:45 (50 since plate 953).

[![1003](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FORMAS_1003_RECORTES.jpg) · [Mapa de decisiones previo / Prior decision map](REVISION_1002.md#retorno-a3-d4)

The shapes use continuous sections, pigments from the study palette and a separate mask for each point. The run verifies that the ten masks do not overlap and that the rest of the image is identical to 999. The reference is used only for measurement and comparison. Red denotes changed pixels versus 999, not improvements.

- [ ] **A1** · Excluded: do not split the skin fold from the lower arch without better evidence.
- [ ] (corrección) **A2** · The upper crest dominates in 12/27 probes (base 0, reference 26); a detached arc appears. Failed.
- [ ] (corrección) **A3** · Trough at x1066 at y346 (base 1062, reference 1067); the whole foot still shows two edges. Failed.
- [ ] **A4** · Excluded: do not repeat the tone patch; the turn and seat remain unresolved.
- [ ] (corrección) **A5** · Contrast from −13.51 to +41.57 (reference +54.04); the tab closes better but remains square. Partial.
- [ ] (corrección) **B1** · Rise moves from y316 to 318 (reference 318); the turn reads as an isolated block. Failed.
- [ ] **B2** · Excluded: protect previously measured width and central curvature.
- [ ] **B3** · Excluded: do not extend the edge shadow over an ambiguous change in slope.
- [ ] (corrección) **B4** · Post-seat reversal disappears in 21/36 probes (base 0, reference 36); a straight cut remains. Partial.
- [ ] **C1** · Excluded: do not shift or resoften the upper boundary that already agrees.
- [ ] (corrección) **C2** · Rise moves from y233 to 239 (reference 235): overshoot with a hard cut. Failed.
- [ ] (corrección) **C3** · Both flanks in 10/13 sections (base 1, reference 13); the front still ends in a horizontal cut. Partial.
- [ ] (corrección) **C4** · Edge x1269→1277 at y216 (reference 1277); the new return creates a visible step. Failed.
- [ ] **D1** · Excluded: the lace tip is confounded with another contour branch.
- [ ] **D2** · Excluded: preserve the lower arc control; no homologous upper join.
- [ ] (corrección) **D3** · Inner flank rises from +4.42 to +7.13 (reference +16.45); continuous volume is not recovered. Partial.
- [ ] (corrección) **D4** · Rise +4.28 to +11.38 (reference +15.24); clearer near the center, not across the whole contact. Partial.
- [ ] **D5** · Excluded: preserve prior partial evidence; do not repeat lightening of the blur.

Nominal rubric: F1b (1.10) A2/A3/C2/C4; L5c (0.59) A3/C2/D3; P3c (0.50) B1/C3; P5a (0.40) A5/B4/D4. Scores and weights unchanged.

**Decision: do not adopt 1003.** Better measured points do not outweigh new kinks. Do not repeat the same synthetic profile clipped to a rectangle. The next hypothesis must join existing faces with masks that reach real junctions without leaving parallel outlines. Prioritize A2 crest continuity, the C3 flanks and the C4 boundary. None of these corrections is accepted. 999 previous candidate, 992 retained study, 982 paint base and 452 master untouched.

[Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1003.csv) · [Cotejo / Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1003.csv) · [Python estudio / Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_formas_1003.py) · [Python cotejo / Metrics](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_formas_1003.py)

<a id="costuras-a2-c4"></a>

## Why A2 and C4 detach in 1003 · 20:30 Madrid

The clean crops and 1003 overlay were compared. Vertical probes in the reference, 999 and 1003 repeat with −1/0/+1 px lateral offsets and σ 0.7/1.0/1.4. The gradients describe value transitions within the faces, not a measured width.

- **A2:** at x1062–1071 the rise separating the two branches is +14.20 to +30.27 in all 36 probes in 1003, versus +0.12 to +11.53 in the matching reference probes. The lower drop stays at the same coordinates as in 999 and its gradient changes by less than 0.02. At x1068 the two transitions have opposite signs: rise at y262–263, drop at y269–272. The new crest did not replace the old boundary; it added a second piece above it.
- (corrección) **A2:** replace the old boundary and intervening light gap as **one face connected** to the existing leather. At x1062–1071 the mask must cross the old drop (down to y278 in the lower sections) and end inside leather without leaving two apparent boundaries. Enter and leave the area at visible junctions rather than a narrow box. Preserve the skin above, unconfirmed width and x≥1083. Check that the gap diminishes without creating another boundary into leather or altering B. F1b (1.10 nominal).
- **C4:** at x1270 the exit maximum in 999 falls at y216; 1003 concentrates it at y220 (+21.99 to +35.31, reference +1.92 to +4.99 in the same window). At x1270 and x1273 an early rise also appears at y206. The new boundary coincides with the edge of the mask rather than a knot junction. No replacement is ready: first locate the visible lower boundary of the return against the knot, rather than shifting the step again or forcing a tangent. F1b (1.10 nominal).

One new proposal for the next pass; the ten from 1003 are not counted again. No change to scores or effective weights. Next, check where the C3 front ends and whether it coincides with the lower C4 step.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costuras_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/costuras_1003.py)

<a id="empalme-c3-a5"></a>

## C3 lace join and A5 tab shoulder · 21:00 Madrid

Clean crop and 50% overlay. Horizontal probes with row offsets −1/0/+1 px and σ 0.7/1.0/1.4. The faces on either side of the C3 maximum or A5 minimum are analyzed separately. Gradient extrema are not interpreted as material width.

- **C3:** at y238 the 1003 front agrees with the reference at x1233–1234. At y246–250 the reference moves to x1230–1231 in all 27 probes; both 999 and 1003 remain at x1233. At y242–244 the reference probe switches to another branch: do not infer the path from an isolated maximum. The study meets the upper target without constructing its exit.
- (corrección) **C3:** keep the upper y228–240 study as evidence, not an accepted edit. Rebuild the visible join of the front into the lace at y238–249 as one section that turns into the existing strand, not a bright patch ending at y242. Protect x≥1241, the C4 return and the lace from y250. Require homologous flanks where available and a continuous exit in clean crops and the whole foot. P3c (0.50 nominal).
- **A5:** at y392–394 the left flank of 1003 stays at x1065 in all 18 probes; the reference varies from x1061 to 1066. At y392 the left drop is −34.21 to −15.68 in 1003, versus −17.37 to −6.77 in the reference. On the right, the reference retains a clear transition at x1072 at y394. The 1003 tab looks square because of the added left edge, not because the center needs to be darkened again.
- (corrección) **A5:** keep the right junction near x1072 as a reference and reconstruct only the left shoulder of the tab in x1061–1070/y389–396. Let it lose definition toward the footbed instead of trimming it at x1065. Do not touch the toe, the footbed from y397, or repaint the dark center. Verify both sides and contact at final scale. P5a (0.40 nominal).

A2, A5 and C3 are three new, compatible hypotheses. No repaint below ten. No change to scores or effective weights; C4 still needs the return separated from the lace tip.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/salidas_c3_a5_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/salidas_c3_a5_1003.py)

<a id="empalmes-b1-b4"></a>

## B1 entry face and B4 lateral join · 21:30 Madrid

Clean crop and 50% overlay. Vertical probes around the turn and horizontal gradient on its flank, with lateral offsets −1/0/+1 px and scales σ 0.7/1.0/1.4. The transitions describe changes in value within visible faces, not physical dimensions.

- **B1:** at x1125 the 1003 rise into the skin agrees with the reference at y317–318. On the upper flank the drop lies at y311–312 (−11.17 to −7.84) versus y308–309 (−27.23 to −14.54) in the reference. The block in the copy does not resolve the leather face between that drop and the exit to skin. Moving the bright spot again does not restore the flank.
- (corrección) **B1:** construct only the shoulder on the leather side, around x1121–1133 and y306–314, using the existing continuation of B as the join. Connect it into the turn while protecting the exit into skin at y317–319, A and x≥1136. Do not add a dark line or reconstruct under A. Require both flanks to read at whole-foot scale. P3c (0.50 nominal).
- **B4:** the largest rise at x1209 already agrees at y347–348, but at x1203 1003 introduces a transverse gradient of +7.57 to +19.75 versus +0.96 to +4.61 in 999 and +1.92 to +10.13 in the reference. It coincides with the straight entry to the patch in the crop. This is not evidence that the lower edge should be moved or the terminal section lengthened.
- (corrección) **B4:** rebuild only the side junction of the footbed with the entry to the terminal turn, x1199–1207/y343–351, following the continuity of the light face into the measured center. Do not reconstruct the entire band again. Avoid the jump at x1203 and protect y352 onward, x≥1208 and B's end. Check continuity and ensure the value does not fall again ahead of the rim. P5a (0.40 nominal).

Five proposals ready: A2, A5, B1, B4 and C3. No repaint below ten. No change to scores or effective weights.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_b_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/empalmes_b_1003.py)

<a id="conexion-d4-d5"></a>

## D4 entry and D5 skin gradient · 22:00 Madrid

Clean crops and 50% overlay of 1003. Horizontal differences in two spans at each height are measured with three offsets (−1/0/+1 px) and scales σ 0.7/1.0/1.4. The contrasts do not measure width or turn a value minimum into an edge.

- **D4:** at y330 the x1254→1258 span brightens in all nine reference probes (+8.83 to +25.37); 999, 1002 and 1003 all darken in all nine. The 1003 entry ranges from −14.26 to −2.30 even though it brightens from x1258 into x1263. The problem is not in the same part as the central patch. At y334 the sign changes, so do not extrapolate.
- (corrección) **D4:** connect the plane entering at x1254–1259 to the central seat without moving it or brightening it wholesale. Limit to y329–332; blend along the actual contact without drawing a new rim or suppressing the shadow against the heel. Protect x≥1260 in this pass and preserve the lower rim. P5a (0.40 nominal).
- **D5:** from x1255 to x1262, the reference loses no light in any of the 27 probes at y268/270/272. 1003 and 999 darken in all 27 (up to +20.67 of loss). 1002 shortens the blur but does not restore the direction of the gradient. Meanwhile, the adjacent drop from x1262 to x1269 is stronger in the reference. Flattening both faces would treat the contact as if it were all blur.
- (corrección) **D5:** extend the gentle skin slope to the beginning of the shadow, using x1254–1256 as a stable anchor. Rebuild only the x1257–1265/y266–271 skin plane and join it to the existing slope before x1269. Do not whiten an isolated blotch or repeat the threshold-width reduction. Hold the shadow core and leather from x1269 and rows y≥272 fixed. Verify slope direction and preserved contact as well as prior reach. L5c (0.59 nominal).

Seven proposals: A2, A5, B1, B4, C3, D4 and D5. No repaint below ten. No change to scores or effective weights.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/conexion_talon_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/conexion_talon_1003.py)

<a id="salidas-a3-c2-c4"></a>

## One edge at A3, C2 lip, and C4 exit · 22:30 Madrid

Clean crop and 50% comparison. Probes on both sides of each junction, with −1/0/+1 px offsets and σ 0.7/1.0/1.4. Peaks describe transitions, not physical widths.

- **A3:** at y346 and y350 1003 shows a rise at x1058 in all 18 probes, +3.18 to +11.02. In the reference the weaker first rise is at x1055–1057 and never exceeds +4.74. 1003 brings the right trough closer but adds a lip toward the toe. (corrección) Rebuild one contact arc at y342–351, x1055–1069, blending away the false lip without shifting the toe or lengthening the strap. Join leather front to skin through one transition; do not draw a second trough. F1b (1.10 nominal).
- **C2:** at x1207 and x1210 the reference has a dark lip at y229–232 followed by the exit toward skin at y233–236. In 1003 the exit is down at y238–241 and the first flank is no stronger than −6.29 in magnitude, versus −22.19 to −11.00 in the reference. (corrección) Recover the face of the leather lip at x1205–1212/y227–236 and join it to the existing transition without extending the patch through y238–241 or changing skin from y244. Do not remake the whole profile. L5c (0.59 nominal).
- **C4:** at y222–226 the inner drop around x1259–1261 broadly agrees between reference and copy. The reference background edge follows x1273–1274 in all 27 probes; 1003 returns to x1264–1268 immediately after y220. The measurable defect is the background exit, separate from the inner lace. (corrección) Build the outermost contour as one continuous exit through y226 while preserving the inner drop at x≤1261. Keep the existing lace and knot; do not create a step at y221 or force an unverified lower join. Check the distal join before repainting: do not use y227–229 as an anchor if it switches branches. F1b (1.10 nominal).

### Complete map before execution

First check that the ten masks respect controls and reach real joints. Use the existing linked numbered plate 986; its zones are unchanged. Apply each change once in a single output without taking pixels from the reference. Check at equal scale, with a 50% overlay, crop by ID and whole foot. If a correction fails preflight, do not draw with fewer than ten.

- [ ] **A1** · No: no new separation of lower arch and the skin fold.
- [ ] (corrección) **A2** · Yes: join the old edge and intervening light into the same face.
- [ ] (corrección) **A3** · Yes: remove the double contact along the big toe.
- [ ] **A4** · No: the turn and seat still lack a shared anchor.
- [ ] (corrección) **A5** · Yes: restore continuity in the left shoulder of the tab.
- [ ] (corrección) **B1** · Yes: rebuild the exposed leather shoulder without moving the exit.
- [ ] **B2** · No: preserve the measured curve and width.
- [ ] **B3** · No: the edge cannot be separated from shadow over a sufficient run.
- [ ] (corrección) **B4** · Yes: join the footbed laterally into the terminal section.
- [ ] **C1** · No: preserve the upper edge that already agrees.
- [ ] (corrección) **C2** · Yes: recover the lip without extending the cut over the skin again.
- [ ] (corrección) **C3** · Yes: join the front to the existing lace.
- [ ] (corrección) **C4** · Yes: reconstruct the exit of the return through y226, with prior distal check.
- [ ] **D1** · No: the lace-tip transition still switches branches.
- [ ] **D2** · No: preserve the lower arc; do not infer the upper one.
- [ ] **D3** · No: partial volume in 1003 does not justify retouching the same area again.
- [ ] (corrección) **D4** · Yes: connect the entry side with the central seat.
- [ ] (corrección) **D5** · Yes: restore the skin gradient without touching contact shadow or leather.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/salidas_a3_c2_c4_1003.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/salidas_a3_c2_c4_1003.py)

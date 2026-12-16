# Ten face corrections together 1002

Ten distinct changes in one output, 1,101 pixels from 999, no overlap. D5 reduces the shallow blur without moving its core; A5 separates the tab more clearly. C2 is too dark and C3 still lacks a continuous face. 1002 rejected; 999 previous candidate, 992 retained, 982 base, master 452 untouched. 49 comparisons.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1002_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1002_RECORTES.jpg) · [Plan CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/plan_1002.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1002.csv) · [C3 CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_c3_1002.csv) · [D5 CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_d5_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1002.py)

All 18 points were reviewed before execution; the plan records scope and inclusion. **A1** adds an intervention distinct from the 1001 displacement: at x925–950, five reference stations above the lip (x925–945) had a dark wall 4–9 px from the local peak; at x930–940 the band mean was ≈103–108 in the reference and 149–165 in 999. Recover part of the dark face without moving the lip again or treating the peak as the edge. Red is relative only to 999. No second variant was repainted.

### Result by point

- [ ] (correction) **A1** · The wall gains volume; the contour still differs from the reference. Partial.
- [ ] (correction) **A2** · Excluded: the bright wedge crosses both bands and the materials are not separated.
- [ ] (correction) **A3** · The face recovers light but overshoots at x1067/y347 (142→167 versus 88); do not retain.
- [ ] (correction) **A4** · Groove is attenuated (95→115 versus 122 at y358); still check for a visible band.
- [ ] (correction) **A5** · The tab reads more clearly but remains too light in the centre (178→153 versus 85).
- [ ] (correction) **B1** · The contact darkens; it overshoots in all three probes and reads as a patch.
- [ ] (correction) **B2** · Excluded: central arc and width remain controls.
- [ ] (correction) **B3** · Excluded: homologous run is too short; preserve the flank next to B1.
- [ ] (correction) **B4** · Excluded: unmatched endpoint and failed held-out turns.
- [ ] (correction) **C1** · The ankle transition softens locally; check for a new halo.
- [ ] (correction) **C2** · The turn is too dark; at x1209 it falls from 118 to 83 versus 152. Do not retain.
- [ ] (correction) **C3** · Light increases at three points, but just 1/13 rows has enough contrast on both sides, unchanged from 999 (reference 13/13). Front not recovered.
- [ ] (correction) **C4** · Excluded: held-out turns fail, preserve the visible return.
- [ ] (correction) **D1** · Excluded: earlier partial result; no homologous anchor for the loose end.
- [ ] (correction) **D2** · Excluded: lower arc is a control and the upper join is unanchored.
- [ ] (correction) **D3** · Excluded: the skin fold cannot be separated from leather along the entire junction yet.
- [ ] (correction) **D4** · Local supporting face reads better (146→165 versus 173 at x1259), not proof of full rim alignment.
- [ ] (correction) **D5** · Reach falls from 11–13 to 6–10 px (reference 7–8), same six troughs as 999. Partial; too short at two heights.

The A5 footbed (y≥398 in its window), C3 return (x≥1241), vicinity of B3, and D5 trough/leather side (x≥1270) were preserved pixel for pixel in their check windows. C3 and D5 were measured with their diagnostic scripts; their historical output label is updated to 1002 in the CSVs. Other readings are 3 × 3 medians, not edge positions, global likeness or acceptance. Nominal rubric: F1b (1.10) for A1; L5c (0.59) for A3/A4/C1/C2/D5; P5a (0.40) for A5/D4; P3c (0.50) for B1/C3. No score updates.

**Decision:** retain local evidence, not 1002 as a base, and do not integrate. The next approach must separate C3's front geometry from tonal control and avoid darkening turn bands with a single recipe. Do not recount these ten completed attempts.


<a id="limites-receptor-a5-c2"></a>

## A5 footbed and C2 turn boundaries · 17:30 Madrid

Three 3 × 3 medians at each x with a common −1/0/+1 px shift and smoothing at three scales (σ 0.6/1.0/1.4). Compare clean crops and 50% overlay. Differences identify relative changes between visible faces; they do not establish an edge, width or material on their own.

- **A5:** at x=1066/1068/1070/1072, the reference lightens from the tab toward the footbed in all 36 sections (y393 to y397, with tolerance). The range is −34 to +19 in 999 and −8 to +24 in 1002, versus +21 to +87 in the reference. At the nominal setting (σ=1.0), x1066/1068/1070 still have reversed order in 1002: −5.08/−2.37/−0.60. The form still fades before contact despite the tonal improvement.
- (correction) **A5:** draw the visible boundary of the tab into the footbed at x1066–1072 as a shape closure with its own curve, without changing y≥397 in that window or dragging the toe to the left. Do not repaint the whole face again. The y392–394 band belongs to leather and the band below preserves the supporting face. Check value order, visible termination without a step and the protected footbed. P5a (0.40 nominal).
- **C2:** on the skin beneath the strap, the y249−y244 difference is negative in all nine readings at x1213 and positive in all nine at x1216, in the reference, 999 and 1002. This is a receiving-plane anchor, not the physical leather endpoint. The shadow exit beyond x1219 is steeper in the copies; keep it as a control for now. The proximal edge rise anchor remains near x1203 (see B1/C2 diagnosis).
- (correction) **C2:** test an exit profile between the proximal x1203 anchor and the receiving-plane change at x1213–1216, separate from the inner dark turn. Rebuild only the coverage transition into the skin; do not darken another strip or move the receiving plane or central width. Do not extend into C3. Require a continuous curve and unchanged skin controls before acceptance. F1b (1.10 nominal) and L5c (0.59 nominal), no new effective weights or score.

A5/B1/C2/C3 prepared for the next batch; none executed. These proposals differ from the 1002 patches; their partial results are not counted as new corrections.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/limites_receptor_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/limites_receptor_1002.py)

<a id="salida-b4"></a>

## B4 contact with the footbed · 18:00 Madrid

B4 crop from the three clean registered images. In each vertical section, compare the steepest rise in y339–348 with the subsequent minimum through y350 and recovery through y355. Four stations x1204/1207/1210/1213 × three lateral shifts (−1/0/+1 px) × three scales (σ 0.7/1.0/1.3). These are value transitions relative to the visible footbed plane, not two physical leather edges or a measurement of length.

- The reference remains positively sloped after the main rise in **36/36** probes (subsequent minimum +1.32 to +14.44). In 999 and 1002 there is a reversal in **36/36** (−17.60 to −2.44), followed by another rise at y352–353. The first rise at x1210 falls at y343–344 in the copies versus y346–347 in the reference; these are not homologous leather points. The reference and copies do not have the same sequence of planes. Aligning an isolated maximum or simulating a footbed highlight would therefore not resolve the junction.
- (corrección) **B4:** reshape visible contact at x1204–1213, with one transition into the footbed at y343–350 rather than an intermediate dark lip dividing the surfaces. Use the footbed below y351 and the entrance to the terminal turn before x1204 as controls. Do not move the lower rim, lengthen or shorten B, or fill hidden portions. Check that the added valley disappears at all three scales without a new step in the diagonal, with a 50% overlay and a whole-foot check. P5a (0.40 nominal); effective weight unconfirmed, score unchanged.

This hypothesis changes the contact boundary. It does not repaint the receiving band tried in 1000 or shift the endpoints as in 1001. The item remains open. Five changes are defined for one future pass: A5, B1, B4, C2 and C3. No repaint before reaching the required ten.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/salida_b4_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/salida_b4_1002.py)

<a id="vuelta-c4-d3"></a>

## C4 return and D3 inner face · 19:00 Madrid

The clean crop and 50% overlay were compared. Horizontal probes at three scales (σ 0.7/1.0/1.4) and row offsets of −1/0/+1 px. The positive maximum at the background is used as a contour reference only when it follows the same branch. The inner D3 pairs are value transitions, not a width measurement.

- **C4:** at y205 the background-edge bands agree (reference x1275–1277; 999 and 1002 x1276–1277). By y216 the reference retains its bulge at x1276–1277 while the copies tuck in to x1267–1270. At y218 the separation remains: x1275–1276 versus x1265–1267. This is not a uniform shift; the jump to the lace further down is excluded.
- (corrección) **C4:** reconstruct the visible return contour from y207–219 as one continuous bulge turning into the knot, preserving the entry at y202–205, the knot from y221 and front face C3. Draw a contour for the return face rather than shifting the whole shape or forcing a curve through its endpoints. Check the turn at held-out intermediate heights and in the whole foot. F1b (1.10 nominal).
- **D3:** at y304 the inner trough remains close to its reference position (reference x1275–1276; 999 and 1002 x1274–1275), but the immediate rise into leather is +10.07 to +23.48 in the reference and +1.73 to +8.37 in the copies. The background boundary around x1292–1293 agrees within 1 px at that height. Moving the trough alone does not recover the face.
- (corrección) **D3:** reconstruct the curved leather face to the right of the trough in y301–311, from its exposed surface no farther than x1285. Hold the trough, the skin to its left, the outer edge and sections y298/313 fixed. Do not touch the D5 blur or apply a stripe highlight. Check that the recovery is present across multiple heights and that apparent width does not change. L5c (0.59 nominal); no new effective weights or scores.
- **D1:** no prepared change. At y257 two reference branches alternate (x1280–1288) by scale and height; a single probe locates neither the lace tip nor the leather edge. Do not repeat the shift attempted in 1001.

Eight distinct and compatible proposals: A2, A5, B1, B4, C2, C3, C4 and D3. No repaint below ten.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/vuelta_talon_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/vuelta_talon_1002.py)

<a id="retorno-a3-d4"></a>

## A3 return and D4 seat · 19:30 Madrid

Clean crop and 50% overlay. Probes at σ 0.7/1.0/1.4, with offsets of −1/0/+1 px. For A3, follow the trough and its two flanks horizontally; for D4, measure the rise into the receiving surface vertically without substituting the rim. The values do not measure physical width.

- **A3:** at y346 the reference trough falls at x1067; in 1002 it falls at x1062. The flank that recovers light on the leather side lies at x1068–1069 in the reference and x1065 in 1002. At y334/338/342/350 the trough likewise moves toward the skin in the copy. 1002 strengthens a local highlight without putting the return in place. The crop does not justify moving the whole strap.
- (corrección) **A3:** reconstruct a narrow return curve and its leather-side flank, using both faces as bounds rather than aiming for the trough alone. Work at y331–352 immediately around the turn (x1054–1072); preserve the toe, visible ends, and lower turn A4. Do not deform the skin or brighten the right face again with a patch. F1b (1.10 nominal), L5c (0.59 nominal).
- **D4:** at x1259 and x1264 the rise into the receiving face falls respectively at y329–330 and y328–329 in the reference, with strengths of +10.80 to +16.04 and +13.84 to +17.20. 1002 yields +4.12 to +10.25 and +3.57 to +10.29. The rise is almost lost at x1254 (+0.22 to +3.43 versus +13.01 to +22.89); do not extrapolate at that station without another check.
- (corrección) **D4:** construct the leather seat entry onto the footbed at x1258–1267, y324–335, using a curved boundary connected to the upper face rather than simply brightening the band. Preserve the lower rim, x≥1269 and the D3 inner fold. P5a (0.40 nominal). No new effective weights or score change.

### Selection for the next execution: complete map (no repaint)

Use the same numbered sheet: no ID changes and no added zones. 999 is the technical control consistent with the measurements; 992 is the retained study. The next output is only a study. Join geometry smoothly at its ends without copying reference pixels. Before accepting, check disjoint regions, untouched control pixels, 50% original overlays, crops by ID and the whole foot. No weave, threads or changes to the master.

- [ ] **A1** · Excluded: skin fold and lower arc cannot be separated continuously.
- [ ] (corrección) **A2** · Included: rebuild the crossing crest without measuring width.
- [ ] (corrección) **A3** · Included: shape the narrow return between skin and leather.
- [ ] **A4** · Excluded: the local groove already improved in tone; continuous support is still missing, so do not repeat it.
- [ ] (corrección) **A5** · Included: close the tab against the footbed.
- [ ] (corrección) **B1** · Included: rebuild the visible turn of B beneath A.
- [ ] **B2** · Excluded: preserve measured width and central curve.
- [ ] **B3** · Excluded: shadow and slope change are confounded beyond the short section.
- [ ] (corrección) **B4** · Included: join the terminal turn to the footbed without changing length.
- [ ] **C1** · Excluded: measured upper contour already agrees locally; do not repeat the tonal transition.
- [ ] (corrección) **C2** · Included: reconstruct the exit profile over the skin.
- [ ] (corrección) **C3** · Included: reconstruct the visible front of the knot.
- [ ] (corrección) **C4** · Included: recover the bulge of the return without touching C3.
- [ ] **D1** · Excluded: lace-tip branch is not homologous with the contour.
- [ ] **D2** · Excluded: preserve the lower arc and do not invent the upper junction.
- [ ] (corrección) **D3** · Included: recover the inner leather face along the trough.
- [ ] (corrección) **D4** · Included: construct the heel seat without moving the rim.
- [ ] **D5** · Excluded: retain partial evidence from 1002; no new alternative for the blur and shadow together.

The ten are proposals, not changes already applied. If any fail preflight, do not execute a version with fewer than ten.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/retorno_asiento_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/retorno_asiento_1002.py)

# 1012 · Ten surface junctions 1012

Dec 17, 22:30 Madrid · Ten surface junctions 1012 · 10 comparisons since 1002 was shown at 19:45 (59 since plate 953).

One render, 1,835 pixels from 1011, ten disjoint masks and seven protected controls. Native study tones and a single coverage edge in C4; no reference pixel transfer. Y′ probes at σ1.2.

A1 halo and D5 blur recede in crops, but A3 develops a dark seam and C4 a hard edge. 1012 not adopted; 992 retained, master untouched.

- (corrección) **A1** · 205.7 from 224.4 (ref. 200.9); less halo, a bright rim remains.
- (corrección) **A3** · Darkens skin instead of restoring leather relief; leaves a dark seam.
- (corrección) **A4** · Slope drops 24.7→12.4 (ref. 2.3) without moving the edge.
- (corrección) **A5** · Contact shadow overshoots: 75.4 vs 87.3.
- (corrección) **B1** · Skin falls to 181.5 from 211.4 (ref. 186.8); lip unchanged.
- (corrección) **C2** · Falloff returns at the probe (109.6 vs 111.9); still looks patched in crop.
- (corrección) **C3** · Occlusion partially returns (102.7 vs 97.4); the whole knot still looks flat.
- (corrección) **C4** · Old edge weakens (18.8→5.6), but the new edge overshoots (29.4 vs 16.9).
- (corrección) **D4** · Receiving face reaches 172.6 (ref. 178.7); not enough to define full support.
- (corrección) **D5** · Skin reaches 209.0 (ref. 210.7); contact shadow preserved, a diffuse margin remains.

Before any new render, resolve material ownership at A3 and adjust the full C4 transition, not its peak. No boxes closed. Archive: 5/100 new tests.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1012_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1012_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1012.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_superficies_1012.py)

## Map reviewed before rendering

- (corrección) **A1** · Include: limit excess skin light.
- **A2** · Exclude: both edges not confirmed.
- (corrección) **A3** · Include: restore lower lip shadow.
- (corrección) **A4** · Include: soften boundary, fixed edge.
- (corrección) **A5** · Include: restore contact, preserve rim.
- (corrección) **B1** · Include: shade receiving skin, not leather.
- **B2** · Exclude: retain smoothed 1011 profile.
- **B3** · Exclude: retain local result; further lip ambiguous.
- **B4** · Exclude: support planes not separated.
- **C1** · Exclude: upper edge unconfirmed; no repeat of shift.
- (corrección) **C2** · Include: rebuild lower falloff, preserve upper pocket.
- (corrección) **C3** · Include: restore occlusion between faces.
- (corrección) **C4** · Include: replace leather-background boundary.
- **D1** · Exclude: two loose-end branches unresolved.
- **D2** · Exclude: retain anchors and avoid repeating 1011 shifts.
- **D3** · Exclude: uncertain which material owns the branch.
- (corrección) **D4** · Include: join receiving face, keep exterior rim.
- (corrección) **D5** · Include: restore skin, not contact shadow.

## 23:00 Madrid · Comparison against retained 992, not the last rejected study

Compared the registered original, clean 992 and 1012 at foot scale. 1012 accumulates a dark A3 seam and a hard mark beside the knot absent from 992. **The next batch will start from 992**, not from another rejected study. Local improvements inform targets; do not carry over whole masks or promote changes to master.

Median Y′ (study minus reference), σ1.2. Windows include multiple planes: diagnostic only, not a prescription to darken or lighten the whole area.

| ID | x | y | Δ Y′ 992 | Δ Y′ 1012 |
|---|---:|---:|---:|---:|
| A1 | 1006–1043 | 283–317 | +13.9 | +11.9 |
| A3 | 1047–1083 | 322–370 | −25.5 | −17.6 |
| A4 | 1098–1135 | 347–382 | +16.0 | +12.9 |
| B4 | 1180–1240 | 329–368 | +6.6 | +5.9 |
| C3 | 1225–1255 | 220–249 | +5.9 | +3.9 |
| C4 | 1259–1289 | 200–231 | +6.2 | +4.2 |
| D4 | 1246–1286 | 322–350 | +30.4 | +21.9 |
| D5 | 1251–1265 | 263–284 | −22.2 | −9.1 |

- **A3:** the median improves but the whole foot loses continuity through a dark seam. Reject the mask; separate lip, contact shadow and skin first.
- **C4:** mean horizontal gradient error decreases 7.0→4.7 Y′/px at σ1.2, but the hard edge remains visible. Retain the curve as the target and measure the transition profile separately.
- **D5:** tonal bias improves while vertical gradient error increases 1.7→2.7 Y′/px (also worse at σ0.85/1.65). Retain the tonal objective, not the mask perimeter.
- **D4/B4:** planes remain disconnected even where the median improves. Measure receiving face and rim independently before altering endpoints.

No new test or rubric change. 992 retained, master unchanged, archive 5/100.

## 23:30 Madrid · A3 and C4 measured on clean 992

- **A3:** at y348 (σ1.2), bands x1055–1058 / x1062–1065 / x1067–1070 / x1074–1078 read 220 / 162 / 117 / 152 in the reference and 149 / 127 / 135 / 148 in 992. At y348–356 the skin plane is much darker and the trough brighter than reference, with the same signs at all three scales. Prepare a continuous skin-to-shadow-to-lip turn using both flanks as constraints; do not darken x1062 again or include y332–336 in the same mask.
- **C4:** a robust full-transition fit (median of three rows, x1265–1284) separates position from hardness. At y224, centers are x1272.7 vs x1267.0 in 992, with 10–90% ramps of 4.5 and 4.2 px at σ1.2: move the return without sharpening it. At y212–216, the reference fit has 5–6 Y′ median residual and an apparently broad ramp; the profile contains a competing transition. Do not join both segments with one ramp. Use y204 as the anchor and y224/226 to verify the return.

A3: three-row medians over inclusive x bands. C4: left level + step × logistic, soft-L1 fit, x center and 10–90% ramp at σ0.85/1.2/1.65. Ramp measures tone transition, not leather width. Two candidate edits, no new test; 992 retained, master unchanged, archive 5/100.

## 18 Dec, 00:00 Madrid · Three separate contacts on 992

- **A1 (correction):** restore the turn at the contact over x1024–1032 rather than moving the whole strap. At x1032, y294/303/309: reference 103/202/200, 992 147/141/233. The trough is weak, the exit is late and the foot is too bright. Rebuild the turn as one transition, checking x1024 and leaving x1040 alone.
- **B4 (correction):** restore the receiving face below the end without lengthening B. At x1204, y351/357: 161/153 versus 107/136. Keep it to x1196–1212 and the start of the face; do not extend to the rim or x1220, where y351 already matches (155/157).
- **D4 (correction):** restore the bearing face above the rim. At x1254 y335 and x1266 y332: 183/188 versus 152/155; at x1272 y332 the sign is already reversed (165/172). Keep x1272 as a control and exclude the bright rim from y344 onward from this edit.
- **D5:** the deficit extends beyond the blur: x1260 at y267/275/283 is 206/211/217 versus 171/184/187. Exclude for now: lightening the full span would repeat the mistake of treating a broad difference as an isolated stain. Separate the smooth skin field from the local residue without moving D.

Y′ at σ1.2, median of three neighboring columns; σ0.85 and σ1.65 and equal-scale crops of the registered original and 992 were also checked. A1, B4 and D4 join A3 and C4: five candidates, no repaint. 992 retained, 1012 still the latest comparison, master untouched, archive 5/100.

## 18 Dec, 00:30 Madrid · Four more transitions on 992

- **A5 (correction):** restore the hollow just above the rim, not a darker rim. At x1066, y394/400: reference 94/184, 992 166/159; x1070 confirms both signs. Adjust the hollow and its transition, leaving y403 alone, where the readings come closer again.
- **B1 (correction):** soften the exit into skin at x1116–1120. At x1120, y311→314: 117→133 versus 121→168. Keep the start at y311 and check y320 (207/215); do not darken the whole area.
- **C2 (correction):** restore the turn just below the fold. The reference minimum moves from y232 at x1210 to y235 at x1214; the readings at those points are 117/97 versus 149/162. Follow that diagonal and keep the upper flank at x1210 y229; do not paint a horizontal pocket.
- **C3 (correction):** restore relief just past the crossing. At y237, x1239/1245/1254: 161/94/138 versus 136/131/138. Rebuild the light-to-dark turn without widening the strap, keeping x1254 as a control toward the return.
- **A4:** excluded for now. The dark line in 992 has no stable matching transition: at y363 the differences from the reference are −25 Y′ at x1113 and +34 at x1117, but at y369 they are +1 and +56. Separate the edge from the receiving face before softening the line.

Y′ at σ1.2, median of three columns for A5/B1/C2 and three rows for C3/A4, with sign checks at σ0.85/1.65 and visual comparison. Nine candidate edits in total, none run. Review the full map and add a tenth only with independent evidence. 992 retained, 1012 still the latest comparison, master untouched, archive 5/100.

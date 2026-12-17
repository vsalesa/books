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

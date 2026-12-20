# Dec 20, 19:30 Madrid · Ten interior joins 1038 · 36 comparisons since 1002 was shown at 19:45 (85 since plate 953).

A2 and A3 improve locally. A4 and C4 retain their old turns. Not adopted: 992 retained, master unchanged.

[Mapa A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/../imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1038.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1038.py)

[Preparation](PREPARACION_POS1037.md): one run, 10 disjoint corrections, 1,230 pixels, no RGB clipping, eight controls clear and additional protected areas unchanged. 0/42 closed; archive 31/100. Red compares against 992, not the reference.

At σ1.4, A2 reaches x1104.5 and +6.74 against +18.37 in the reference; A3 moves from x1059.5 to x1063.5 against x1064.5. A4/C4 peaks do not move; C3 retains a negative slope. Lower fitted gradient error does not indicate overall visual improvement. F1b 1.10 (A1/A3/A4/B4/C4/D3), L5c 0.59 (C3/D2/D5), P3c 0.50 (A2): nominal weights, scores unchanged.

- (corrección) A1: the old step weakens without moving.
- (corrección) A2: the insertion regains a visible but weak rise.
- (corrección) A3: the trough approaches the original fold but lacks depth.
- (corrección) A4: the old step weakens without moving the boundary.
- (corrección) B4: the false step softens; the intended fall is still missing.
- (corrección) C3: the light return is missing.
- (corrección) C4: the old edge weakens without moving the turn.
- (corrección) D2: a weak inner rise appears without shifting the contour.
- (corrección) D3: the inner join does not move.
- (corrección) D5: the drop moves toward the shadow but the skin change is subtle.

Next: keep only the local A2/A3 evidence. The fixed rim weakens steps but does not replace the dominant A4/C4 edges. Identify where each face continues before extending anything; do not repeat curvature fitting with only a strength change.

## 20:00 Madrid · Second check: the A3 gain is more robust than A2's

Both extrema must be interior, have the correct sign and a slope magnitude of at least 3, and be within 1 px of their reference counterparts. Scales σ0.7 and σ1.6 differ from the earlier log. This checks continuity in registered crops, not independent overall visual quality or physical width.

- **A3:** 1038 retains both extrema in 15/22 measurements with a valid reference pair; 992 and 1037 score 0/22. Both scales agree from y345 through y350. Keep the evidence of that trace, not the entire patch.
- **A2:** 1038 agrees in 3/10 measurements, all at σ0.7, versus 0/10 for 992 and 5/10 for 1037. It improves the earlier point relative to 992 but is not the best candidate for the entire pair. Do not carry the 1038 adjustment over as if it solved the insertion.

No new drawing. 1038 not adopted, 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/validar_pares_pos1038.py).

## 20:30 Madrid · Colour and luminance edges are not interchangeable

1038 preserves the R−B and R−G differences of 992 exactly across the crop; it does not transport chromatic landmarks. Maxima were measured independently in 34 rows at two scales. These channel differences are diagnostic support, not standalone material segmentation.

- **A4:** in 992 the R−B maximum lies within 1 px of the luminance rise in 32/32 measurements; this happens in 3/32 in the reference. At y342 and σ1.4, 1038 retains the colour maximum at x1112.5 and luminance rise at x1113.5; the reference has its rise at x1119.5 and a weaker colour contrast. Do not drag the colour stripe along with the edge: rebuild both faces and verify whether that stripe belongs to 992 rather than the reference.
- **C4:** at y194 the reference's luminance and R−B drops coincide at x1263.5 at both scales. In 1038 the luminance drop remains at x1261.5 and strongest R−B contrast at x1266.5 has the opposite sign. This supports testing both colour and light on the inner face of the central span without touching the outer edge. Do not extrapolate to the ends, where the pattern changes.

Do not repeat a luminance-only correction at higher strength. No new drawing; 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contrastes_rgb_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/contrastes_rgb_pos1038.py).

## 21:00 Madrid · Which face owns the intermediate strip

Five-row medians from three nonoverlapping windows, compared within each image rather than copying absolute reference values. The recorded signals are luminance and R−B/R−G. The windows are for diagnosis, not painting masks.

- **A4, y342:** in the reference, x1113–1116 belongs to the dark luminance side (−9.97 relative to x1105–1109, −68.75 relative to x1123–1127). In 992 it behaves like skin (+76.72 relative to the dark side); 1038 reduces the discrepancy but still gives +64.51. R−B in that strip matches the light side of 992, not the side it should rejoin. The next change must replace the face rather than weaken the current edge.
- **C4, y194:** x1263–1264 is +50.46 lighter than x1266–1267 in the reference, versus −18.53 in 992 and −4.75 in 1038. 1038 moves the contrast in the right direction without reversing the relationship. Uniformly darkening x1263–1264 would not fix the turn: preserve the strip's relative light and first understand the join to the dark side, which already reaches the x≥1267 guard. Do not shift that guard.

This is not enough evidence to paint the ends or repeat the 1038 method. No new drawing; 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_caras_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_caras_pos1038.py).

## 21:30 Madrid · RGB check: moving the whole transition is not enough

I reused the anchored profile per channel with a shared centre, using colours from the two retained 992 faces only. Ten sections were feasible without clipping, with the endpoints and exterior untouched. This is a profile calculation, not a new drawing.

- **A4:** at y342 and σ1.4, the main rise moves to x1119.5 and target luminance mass approaches the reference (60.30 versus 64.92). But it compresses 4.12 of R−B contrast into the target window, versus 0.54 in the reference. Moving all three channels together would replace the old edge with an excessively strong colour edge. Colour needs to join at a different scale from luminance, with both ends held.
- **C4:** at y194, the fall is at x1263.5 at σ0.8 but x1262.5 at σ1.4. At the second scale, fall mass reaches 31.93 versus 28.91 in 1038 and 49.58 in the reference; R−B is 0.38 versus 2.29. Stronger contrast at a single centre does not prove there is room before x1267.

Do not use these profiles as masks. For A4, check a wider colour transition without carrying the old stripe. For C4, distinguish the turn from the change of face to avoid using protected space. 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/secciones_rgb_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/secciones_rgb_pos1038.py).

## 22:00 Madrid · How much colour contrast fits without changing the anchors

A necessary bound, not a painted profile. Inside the target, use the reference's total R−B or R−G variation; outside it, limit each step to the p90 reference slope of that section. The 992 endpoints are fixed. If the endpoint difference exceeds the available sum, it cannot fit under this rule; a smaller difference still does not prove a smooth join.

- **A4, y342, σ1.4, R−B:** the 992 anchors differ by 5.03; the selected limit permits 3.96. This is the only one of 20 A4 measurements that fails but lies in the central span. Slightly broadening the colour transition does not solve it under the same anchors and cap. Find a stable sample from the dark face rather than moving endpoints for convenience.
- **C4, y194, σ1.4, R−B:** the signed anchor difference is −0.08 and the reference target drop is −2.36. To reproduce it with both ends fixed, another portion has to rise by +2.28. That the total budget allows it does not locate a face that can support the return. Identify where the rise belongs or adjust the target without moving the protected contour.

No new drawing. 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/margen_color_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/margen_color_pos1038.py).

## 22:30 Madrid · D5: the remaining step runs along the heel

Measured top-to-bottom slopes in three strips. Signals are normalized to neighbouring skin at x1249–1254 in each frame; the CSV also retains unnormalized slopes. The protected x1264–1272 strip is identical in 992 and 1038.

- In the approach skin strip (x1260–1263), at y270.5 and σ1.4, the relative slope is +5.36 in 992, +5.09 in 1038 and −0.83 in the reference. At σ0.8 the mismatch persists: +6.02, +5.91 and −2.37. The local transverse peak moves closer in 1038, but the longitudinal sign is still wrong.
- Rebuild the skin join toward y270–272 without brightening into the x≥1264 core or rows y254–262. Test a diagonal skin-to-skin join, not another centred highlight. Require improvement in both directions while preserving the shadow exactly.

1038 does not establish an overall D5 improvement. No new drawing; 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_longitudinal_d5_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_longitudinal_d5_pos1038.py).

## 23:00 Madrid · D5: holding the shadow does not prevent a step beside it

Numerical check of a diagonal transition inside the skin, with bounded strength and zero change for x≥1264. A single strength was fitted across two scales using relative skin values and longitudinal slopes. No new image was generated.

- At y268 and σ1.4, the strip approaches reference luminance: −24.41 in 992, −2.17 in the profile and +5.57 in the reference. At y270.5 it reduces the longitudinal step from +5.36 to +0.38 without altering the shadow, but the reference is −0.83.
- At y270 the drop into the shadow worsens: −4.05 in 992, −9.50 in the profile and −6.54 in the reference. Relative tone improves upstream but the model overcompensates downstream. Holding the core does not suffice if the adjacent skin ends in a steep ramp.

Do not apply this profile. Next: also bound the transverse slope at x1263/1264 and verify that improving y266–269 does not harm y270–272. No new drawing; 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/margen_diagonal_d5_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/margen_diagonal_d5_pos1038.py).

## 23:30 Madrid · Four paths: separate continuity from position

Connected extrema tracked at σ0.7 and σ1.6 with three-line medians. Support requires agreement within 1 px, magnitude above the 3 threshold and an interior peak. A supported track is not necessarily in the right place. The shared tracker reproduces its earlier output exactly on the regression control.

- **A1:** the reference supports 9/11 stations; 1038 retains the old edge from x1020 to x1028. Where both traces are supported, there is still a 4–6 px gap. Rebuild the change of face rather than removing an isolated bump; do not interpolate unsupported x1024–1025 as if measured.
- **B4:** the reference fall curves through 10/11 stations (from y354.5 to y352.5). Neither 992 nor 1038 retains that fall under the dual-scale criterion. Use the supported track as the target and keep deeper contact separate.
- **C3:** with the stricter rule, the bright rise is supported at only 3/7 reference stations, but the fall is supported at 7/7 and in none of 1038. Prioritize joining the fall over y211–217 instead of forcing a continuous highlight without anchors.
- **D3:** both traces are continuous at 5/5 stations, but 1038 is 4–5 px left of the reference. This is not a smoothing problem. Keep y≥287 and leave the D5 shadow untouched before testing any relocation.

No new drawing. 1038 is not adopted, 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/trayectos_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/trayectos_pos1038.py).

## Dec 21, 00:00 Madrid · Which parts of the earlier A5 and D1 gains to keep

Tracked three edges at two scales using the same criterion as the previous check. 1038 did not edit these areas. Reusing an earlier gain does not count as a new correction.

- **A5:** over y365–367, 1037 brings back the shoulder within 1 px of the reference at σ1.6 with dual-scale support, but at roughly 40–43% of its slope. The reference does not support the same track at y373–374; do not extend without checking. Keep the upper-section evidence, not the whole patch.
- **D1:** over y244–247, 1037 regains the inner fall at x1269.5 at both scales. It also strengthens the neighbouring positive edge that is already displaced. At y246, σ1.6, the neighbouring rise stays 7 px left and increases from +20.63 in 992 to +23.19, versus +17.46 in the reference. For the next batch, separate the inner trough from that rise and do not reapply the earlier field wholesale.

No new drawing. 1038 not adopted, 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/aportes_a5_d1_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/aportes_a5_d1_pos1038.py).

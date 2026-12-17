# 1011 · Ten contour edits 1011

Dec 17, 19:30 Madrid · Ten contour edits 1011 · 9 comparisons since 1002 was shown at 19:45 (58 since plate 953).

One render: ten distinct edits after reviewing all 18 points, 2,210 changed pixels from 1010. Disjoint masks and six intact controls. Profiles were moved from the study itself; no reference pixels were copied. Red marks changes, not improvements.

B2, B3 and the D2 arc improve at the probes. A1 develops a halo and C4 a double edge. 1011 not adopted; 992 retained, master untouched.

[A1–D5](REVISION_1010.md#1900-madrid--ten-edit-preflight-no-render)

- (corrección) **A1** · The exit moves y303→298 (reference y298), but leaves a visible bright halo.
- (corrección) **B1** · Shadow does not attach to the lip; peak y309→304 (reference y307).
- (corrección) **B2** · At x1156 slope falls 19.0→14.3 (reference 13.6) without moving the edge.
- (corrección) **B3** · At x1140, y322→325 versus y326; local improvement, not confirmation of the whole lip.
- (corrección) **C1** · Junction still kinks; y203→202 at x1144 versus y209.
- (corrección) **C4** · A soft outer band appears; the peak at y216 remains x1269 instead of x1277.
- (corrección) **D1** · Rise at x1273 increases; the x1266 branch is missing and the loose end remains merged.
- (corrección) **D2a** · At y266, x1288→1291 matches reference; still somewhat soft.
- (corrección) **D2b** · At y318, x1290→1285 matches reference; a secondary transition remains.
- (corrección) **D3** · At y321 the branch stays at x1265 versus x1267 and grows weaker.

Do not repeat these transports as patches. Next: identify which planes must be reconstructed together without forcing isolated peaks. No checklist or rubric change. Archive: 4/100 new tests.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1011_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1011_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1011.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1011.py)

## 20:00 Madrid · Why A1 and C4 fail despite position changes

- **A1:** the position probe improves, but at x1018/1024/1027, y304 sits 20–35 Y′ levels above the reference depending on section and scale. At σ1.2 it reads 225/224/227 versus 196/201/200. The halo is not just a misplaced edge: the light plane spreads too far. Do not shift the profile again. Separate contact shadow and skin using nearby native skin values; check y299, y304 and y308 and the lateral join.
- **C4:** at y216, 1011 has two rises: x1269 (18.8) and x1277 (13.2 Y′/px at σ1.2). Reference values are 8.0 and 16.9; the 1011 ordering persists across all three scales. At y224 the new branch does not carry through: x1267 versus x1273. Do not layer another edge over the old one. Reconstruct leather coverage and background as a single join, preserve y208 as anchor and check y224 for continuity outside the old mask.

Registered cuts, Y′ and σ0.85/1.2/1.65 as in 1010. No repaint. 1011 not adopted, 992 retained, master unchanged, archive 4/100.

# 1031 · Dec 19, 22:00 Madrid · Ten joins 1031 · 29 comparisons since 1002 was shown at 19:45 (78 since plate 953).

A1 largely loses the second edge and A5 no longer shows an isolated patch. A4 produces a blunt ledge and C2 still reads as pasted. Not adopted: retained 992, master unchanged.

[Plan A1–D5](PLAN_1031.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/UNIONES_1031_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/UNIONES_1031_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_uniones_1031.py)

One execution: 2,168 pixels, ten non-overlapping footprints, controls unchanged. The new edge wins 6/7, 7/7 and 7/7 at A1 and 7/7 at all scales at A4 (σ 0.6/1/1.4). A better slope does not validate the silhouette. No checklist closure; archive 24/100.

- (corrección) A1: second edge nearly gone; dark shadow above remains.
- (corrección) A2: narrower crossing, face still not continuous.
- (corrección) A4: blunt ledge toward the skin.
- (corrección) A5: contact reads continuously without the isolated patch.
- (corrección) B3: clearer contact, tip still detached.
- (corrección) B4: earlier light, short transition.
- (corrección) C2: the strap exit still looks cut out.
- (corrección) C4: inner fold clearer, outer contour unchanged.
- (corrección) D2: valley visible without moving the contour.
- (corrección) D5: softer correction, core shadow protected.

## Two failures the slope gate missed · Dec 19, 22:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/uniones_pos1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_uniones_pos1031.py)

- **A4 (corrección):** the new edge wins inside its window but stays too sharp at the exit. At y350 trial 1031 retains a level-180 crossing at x1120.29 absent from the reference, with a rise of +9.33 vs +3.18. At y344 the rise is too weak (+22.51 vs +32.15). Keep contrast where the curve is supported and taper y347–351 rather than moving the whole contour.
- **C2 (corrección):** the exit toward the knot fails along the strap. At y237 the largest rise occurs at x1225.5 (+10.89) instead of x1230.5 (+30.30 in the reference). At y243 an early drop appears at x1227.5 (−17.68 vs a minimum of −2.85 in the same window). Suppress that early drop and steer the face toward contact without painting over the knot.

Add a check for continuity beyond the join, not only slope inside the target window. No new drawing. Retained 992, master unchanged, archive 24/100.

## Two new anchors outside the 1031 edits · Dec 19, 23:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_c4_d4_pos1031.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_anclajes_c4_d4_pos1031.py)

- **C4 (corrección):** the inner drop at the upper entry to the turn, y189–198, needs to move right. At y192 the drop is at x1263.5 (−37.2), not x1261.5 (−24.4); y195 still differs by 2 px. Rebuild the inner fold and taper to the y201 anchor without moving the outside edge. This is separate from the lower y235–237 fold.
- **D4 (corrección):** the support begins farther forward at x1234–1246. At x1242 the reference rises at y334.5 (+25.1) then falls at y343.5 (−21.3), whereas 992 concentrates the rise at y348.5. Rebuild a single section through the drop, not another strip below it. Do not repeat the x1254–1270 heel patch or extend into the background.

Four measured corrections including A4 and C2. No new drawing. Retained 992, master unchanged, archive 24/100.

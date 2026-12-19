# 1029 · Ten curve corrections

**Dec 19, 15:00 Madrid · Ten curve edits 1029 · 27 comparisons since 1002 was shown at 19:45 (76 since plate 953).**

D4 loses part of the double edge and A3 reads more continuously. A1 leaves a second curve above the old edge and A4 still reads as cut off. Not adopted: 992 retained, master untouched.

Ten edits together from 992, with two rebuilt profiles and eight local changes. 2,879 changed pixels; 30/30 edit-area probes move toward the reference but do not establish global improvement. Significant footprints are disjoint; the D5 shadow, D1 outer edge and lower D4 sole remain untouched. Archive: 22/100.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1029_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1029_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1029_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/curvas_1029.csv) · [Control A1/D4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_curvas_1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1029.py) · [A1–D5](TANDA_TRAS_1028.md)

- **A1 (corrección):** A new curve appears but the old edge remains visible.
- **A3 (corrección):** Inner lip reads more continuously; faces still need separation.
- **A4 (corrección):** The face gains tone but the outer cut remains.
- **B2 (corrección):** Exit is slightly clearer; relief remains weak.
- **B3 (corrección):** Weakens the false shadow without touching the lower one.
- **C1 (corrección):** Crossing recovery is more legible without touching the upper segment.
- **C3 (corrección):** The fold appears next to the knot without moving the cord.
- **D1 (corrección):** The inside face gains contrast; outer contour untouched.
- **D3 (corrección):** Shadow recovery is more visible but still weak.
- **D4 (corrección):** The late edge is weaker; local support reads more continuously.

Control beyond edit-area probes: at x1262 the first D4 rise moves from y330.5/+3.93 to y329.5/+9.53 (reference y328.5/+20.44). Its late slope drops from +19.07 to +9.05. At A1/x1022 the strong rise is still at y302.5 (reference y298.5): softening from +42.77 to +26.36 did not move it. Next, separate and actually reposition the material boundary before repainting A1/A4.

## A1 and A4: the new edge does not yet dominate · 19 Dec, 15:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/auditar_bordes_pos1029.py)

I measured the target and old-edge slope corridors separately at seven stations and three smoothing scales per zone. In the reference the target wins 21/21 readings in both A1 and A4. The old corridor still wins every reading in 992 and in 1029, although the gap is smaller.

- **A1, x1022:** the new rise appears at the correct y298.5 (+11.84), but the old y302.5 rise remains stronger (+26.36). The reference gives +20.61/+5.87 in those windows.
- **A4, y342:** 1029 reaches +11.38 at x1120.5, near the reference x1119.5, but the x1113.5 rise still dominates (+24.19). The reference gives +32.06 in the target corridor and +0.25 in the old one.

For the next method, require that the target wins at most stations across all three scales, the double edge disappears in the full-foot view, and the outer joins remain intact. Measure both slopes, not just the rise that improved. This rules out simply repeating the 1029 transfer: the material boundary must be rebuilt as one transition. No new drawing; 992 retained, master untouched, archive 22/100.

## A1/A4: how much support an edge move needs · 19 Dec, 16:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/soporte_geometrico_pos1029.csv)

Calculated local warp support from 14 measured positions without repainting. For a maximum normal displacement d tapered to zero on each side with a cubic smoothstep, the maximum slope change is 1.5·|d|/r, where r is the distance to the fixed anchor. To keep the slope between 0.5 and 1.5 for this proposed approach, r must be at least 3·|d|. This is a bound for one method, not a rubric tolerance.

- **A1:** at x1028, d = +6 px in the inverse map; that condition requires y279.5 to y315.5. The previous y283.5–308.5 support does not contain those anchors.
- **A4:** at y339, d = −8 px; the corridor would span x1095.5 to x1143.5. A whole-strip warp there would move the foot as well as the edge, which is not the goal.

Do not simply widen the mask: use two separate material faces, preserve the skin outside the boundary, and compose one edge along the measured path. A full-area warp is only justified where both anchors belong to the same material. Compare the result against the two published gradient windows before adoption. No drawing or new trials: 992 retained, master untouched, archive 22/100.

## A1/A4: which material a shifted edge exposes · 19 Dec, 16:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/planos_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/muestrear_planos_pos1029.py)

I sampled four lanes per section: 2–5 and 7–10 pixels to either side of the edge (12 samples per lane). These are positional lanes: the near side before A1 includes occlusion shadow, not only leather.

- **A1:** moving the edge up reveals skin. At x1028 the reference’s near/far skin lanes read 196.40/213.59; in 992 they read 223.81/223.85. Extend skin from its own face but retain the local darkening from occlusion. Do not trade the double edge for a flat bright strip. The reference also changes sharply before the boundary (85.80/172.92); do not mistake that gap for the leather face.
- **A4:** moving the edge out covers the old lane with leather. Anchor the reconstruction at y344–345; the near and far leather lanes closely agree there (at y345, 116.92/137.84 versus 116.16/137.91). Do not use the same pair further up: at y339 the near lane is 166.99 in the reference and 124.37 in 992. Blend into the anchor by station without washing out skin on the right.

These are opposite occlusion operations, not two versions of one filter. Use 992’s own material and the reference as a guide to form and light; nothing was rendered. 992 retained, master untouched, archive 22/100.

## B4 and D2: two edits outside the earlier patches · 19 Dec, 17:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/apoyos_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_apoyos_pos1029.py)

- **B4 (corrección):** recover the advance of the lit sole beneath B at x1210–1216. At x1212/y346.5 the reference rises +25.37 while 992 falls −15.27. At y352.5 the reference falls −25.14 while 992 rises +13.92. Reorder these transitions without repainting x1199–1202; from x1218 two different rises appear.
- **D2 (corrección):** restore the small valley inside the leather at y312–320. At y318 the reference drops at x1278.5 (−12.37) and recovers at x1284.5 (+17.01); 992 rises at x1282.5 (+13.89) without that dip. Limit to x1275–1287, preserving the outline from x1288 and D4. Do not extrapolate below y320, where the edge structure changes.

Four measured edits including A1 and A4. Not rerendered: 992 retained, master untouched, archive 22/100.

## A2 and C4: separate planes at the crossing and turn · Dec 19, 17:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/entradas_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_entradas_pos1029.py)

- **A2 (corrección):** the exposed face of B under A lacks its rise, not just height. At x1104/y296.5 the reference rises +21.49 and 992 falls −5.82 (σ=1 px); at x1107/y302.5 the reference rises +17.53, much stronger than 992. At x1131/y296.5 the sign reverses (+10.78 vs −9.60). Protect A's upper lip and reconstruct B's face locally rather than shifting the whole crossing. All three smoothing scales confirm the contrast at x1104.
- **C4 (corrección):** restore the small inner fold at the exit of the turn, separate from the previous y203–221 edit. At y230 and y233 the reference falls at x1260.5 by −26.50 and −21.16 (σ=1 px); the strongest drops in the same window are weaker and displaced in 992. At y230 recover the rise at x1263.5 (+20.06 in the reference), without extending that highlight to y233 or moving the outer edge (x≥1267).

Six bounded changes for the next execution: A1, A2, A4, B4, C4 and D2. No new trial. Retained 992, master unchanged, archive 22/100.

## A5 and C2: sole contact and exit toward the knot · Dec 19, 18:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_remates_pos1029.py)

- **A5 (corrección):** reconstruct the sole face just beyond the previously studied contact, x1130–1142, without revisiting x1117–1123. At x1133 the reference rises at y370.5 (+12.81) and falls at y382.5 (−23.80); 992 falls where it should rise and cuts off earlier (y377.5, −14.24). The rise is also missing at x1136 across three smoothing scales. Keep the contact anchored rather than thickening the full sole.
- **C2 (corrección):** recover the leather face's lower edge before the knot, x1218–1227, without revisiting x1191–1210. At x1218/y235.5 the reference falls −19.38 while 992 rises; at x1227/y236.5 position agrees but contrast does not (−14.49 vs −5.42). Blend from positional to contrast correction and protect the knot from x1230 onward.

Eight measured changes: A1, A2, A4, A5, B4, C2, C4 and D2. No new drawing. Retained 992, master unchanged, archive 22/100.

## B3 and D5: ten measured corrections, no new drawing · 19 Dec, 18:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contacto_b3_d5_pos1029.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_contacto_b3_d5.py) · [Trial 1030 plan](PLAN_1030.md)

B3: the contact rise is late and weak, and the following drop barely reads. D5: the upper veil darkens skin and flattens its exit, separate from the real shadow.

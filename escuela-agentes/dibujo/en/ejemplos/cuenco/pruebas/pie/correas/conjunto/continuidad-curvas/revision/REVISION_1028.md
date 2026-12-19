# 1028 · Ten anchored corrections

**Dec 19, 12:00 Madrid · Ten anchored edits 1028 · 26 comparisons since 1002 was shown at 19:45 (75 since plate 953).**

B1 connects better and the D5 smear is reduced. The A1 join is still straight and D4 still reads as separate from the sole. Not adopted: 992 retained, master untouched.

Ten edits applied together from 992 using smoothed tone profiles, without copying reference texture. 2,532 changed pixels; 30/30 edit-area probes move toward the reference, but are not independent and do not establish visual acceptance. Significant footprints do not overlap. The C4 outer silhouette, D5 side shadow, D2 and the lower D4 sole were protected. Archive: 21/100.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAJES_1028_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAJES_1028_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAJES_1028_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_anclajes_1028.py) · [A1–D5](TANDA_TRAS_1027.md)

- **A1 (corrección):** The hard edge softens; the join still looks straight.
- **A2 (corrección):** Partial inner relief restored without shifting B.
- **A5 (corrección):** Sole transition is lighter without moving A.
- **B1 (corrección):** More gradual recovery, without stopping at x1130.
- **B2 (corrección):** Entry gains contrast without retouching the terminal valley.
- **B4 (corrección):** The double edge is reduced, but visible.
- **C2 (corrección):** The pre-edge valley appears, without full continuity.
- **C4 (corrección):** Smoother inner turn with the outline kept intact.
- **D4 (corrección):** Contact shadow blends slightly but still reads as separate.
- **D5 (corrección):** Smear median 190.91→194.63 (reference 205.28), shadow protected.

Do not rerun this same transfer. For A1, distinguish the real gap under the strap from light on the foot and measure its curve first. D4 at y328/x1262 is almost unchanged (138.2→138.3, reference 125.5): test the start of contact, not just the middle of the edit.

## Why A1 and D4 still fail · 19 Dec, 12:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/uniones_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/control_uniones_pos1028.py)

- **A1:** Across all seven x1016–1034 sections (smoothing 0.9), 1028 does not shift the bright recovery: it remains 2 to 6 px below the reference. At x1028 its slope drops from +45.14 to +36.94, but it stays at y303.5 versus y297.5. The earlier drop appears at y290.5, at −6.04 versus −30.93. The next profile should anchor both sides of the gap rather than dimming the existing edge.
- **D4:** At x1262 the first rise grows from +3.93 to +8.20, but remains at y330.5 (reference: y328.5/+20.44). The late rise at y341.5 even grows (+19.07→+20.32). Measure both peaks in the same section and require that the late rise no longer dominates; do not merely increase general contrast or shift the lower sole.

216 readings at three smoothing scales. Positions are local gradient extrema within windows, not confirmed physical edges. No rerender or scoring change: 992 retained, master untouched, archive 21/100.

## A3 and B3: two edits distinct from the earlier terminal corrections · 19 Dec, 13:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/oclusiones_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_oclusiones_pos1028.py)

- **A3 (corrección):** recover the inner leather lip over the foot at y329–357 instead of repeating 1027’s lower return at y363–376. At y333 the reference has a pair at x1061.5/1065.5 (−22.97/+27.89); at y345 it continues at x1064.5/1068.5 (−24.76/+28.95). The retained image drops earlier, at x1055.5/1059.5, with weaker contrast. Separate the foot’s cast shadow from the leather face; do not broaden all of A to force the peaks.
- **B3 (corrección):** remove the small false fold preceding the contact shadow, instead of darkening the lower shade again at x1165–1176. At x1157 and x1160, 992 drops −17.40/−18.22 at y338.5 and recovers +11.89/+15.42 shortly after. The reference does not show that pair; its stronger drop comes lower at y353.5/y352.5. Limit to x1154–1163 without overwriting B1’s valley or the lower contact.

Two pending edits, not a render. Check controls outside the edited area so better readings cannot hide a seam. 992 retained, master untouched, archive 21/100.

## C3 and D3: recover continuity without repeating the terminal edits · 19 Dec, 13:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/nudo_talon_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_nudo_talon_pos1028.py)

- **C3 (corrección):** restore the bright fold to the left of the knot at y228–240 without repeating the central ridge at y219–225. At y232 the reference rises +33.48 at x1232.5 and falls −31.40 at x1237.5; 992 rises only +3.81 at x1232.5 and its next rise is delayed to x1242.5. At y240, two slopes already agree in position and sign (x1234.5 and x1237.5). End the correction at that anchor without redrawing the cord.
- **D3 (corrección):** restore the inner leather face at y293–310 while preserving its shadow. At y298 the initial drop agrees in position at x1275.5 (−19.53/−24.89), but at x1280.5 the reference rises +17.18 while 992 still falls −4.38. Anchor the existing drop and restore only the adjacent face; do not move the D2 silhouette or repeat the lower shoulder at y329–337.

Two distinct edits to add to A3 and B3. No pixels changed. 992 retained, master untouched, archive 21/100.

## A4 and C1: target different segments · 19 Dec, 14:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_pos1028.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_empalmes_pos1028.py)

- **A4 (corrección):** isolate the middle segment rather than repeating the y350–354 fix. At y342 the rise into the foot is x1119.5 in the reference and x1113.5 in 992 (+32.06/+38.53); at y345, x1119.5/x1114.5 (+26.88/+42.76). This is a placement difference, not just contrast. Join the measured curve to the lower exit without shifting the whole edge. Do not extrapolate above y339: y333–336 show competing edge candidates.
- **C1 (corrección):** fix the entry beneath the ankle strap at x1133–1141, before the x1144–1164 segment of 1027. At x1137 the reference drops at y201.5 (−27.32) and rises at y204.5 (+26.49). 992 has a premature rise at y198.5 (+26.76) and only +7.25 at y203.5. Replace the premature ridge with the shadow and recovery without changing the upper crossing or repeating the earlier edit.

Eight supported edits so far, counting new approaches to A1 and D4 rather than repeating 1028. Not rendered: 992 retained, master untouched, archive 21/100.

[Combined A1–D5 plan: ten measured corrections, not rendered yet](TANDA_TRAS_1028.md).

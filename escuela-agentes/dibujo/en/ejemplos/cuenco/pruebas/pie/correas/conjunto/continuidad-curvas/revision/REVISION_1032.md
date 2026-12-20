# 1032 · Dec 20, 00:30 Madrid · Ten sections 1032 · 30 comparisons since 1002 was shown at 19:45 (79 since plate 953).

C1 and D3 gain local continuity. A4 no longer cuts at y350, but still has a ledge above; D4 retains a second strip. Not adopted: retained 992, master unchanged.

[Plan A1–D5](PLAN_1032.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAMOS_1032_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAMOS_1032_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/uniones_1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_tramos_1032.py)

One execution: 1,439 pixels, ten non-overlapping footprints, controls unchanged. D4 x1242: the early rise improves from +7.38 to +10.57 but occurs at y332.5, not y334.5; the late rise at y348.5 worsens from +17.08 to +23.59 (reference +7.91). C2 still misses the rise at x1230.5/y237. None of the 42 checks closed. Archive: 25/100.

- (corrección) A3: inner face more visible, narrow transition.
- (corrección) A4: y350 softens, upper ledge remains.
- (corrección) B1: end valley more legible, join still flat.
- (corrección) B2: local relief appears on ramp.
- (corrección) C1: better local continuity under the instep.
- (corrección) C2: exit still does not reach knot.
- (corrección) C4: upper fold clearer, exterior unchanged.
- (corrección) D1: inner shadow more legible.
- (corrección) D3: false rise attenuated.
- (corrección) D4: early rise improves locally but the late strip gets stronger.

## Why two terminations still look pasted · Dec 20, 01:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_pos1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_remates_pos1032.py)

- **A4 (corrección):** the longitudinal rebound is now the issue, not y350 alone. At x1120 through y344–351 the reference loses 11.60 luminance but 1032 gains 56.79; its false peak is +17.10 at y348.5. At x1118 there should be a rise, but at y345.5 rather than y348.5. Taper along the leather/skin boundary instead of applying the same fade to every column.
- **D4 (corrección):** at x1242/y346–351 net light gain grows from +36.04 in retained 992 to +55.71 in 1032; the reference gains only +11.72. At x1240 the reference falls −7.51 instead of rising +65.92. Clipping at y350 does not remove the rebound. Fit the full section with both anchors and check the accumulated change, not another isolated dark strip.

These signal checks distinguish the two hypotheses. No new drawing or trial: retained 992, master unchanged, archive 25/100.

## Anchors on both sides of the join · 20 Dec, 01:30 Madrid

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_pos1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_anclas_pos1032.py)

- **C2 (corrección):** at y237 the net rise over x1229–1231 is +65.61 in the reference and +2.86 in 1032. Beyond it, x1232–1236 falls −28.43 in the reference and rises +43.10 in the study. A one-pixel edge move is insufficient. Measure and adjust the shoulder and knot face together; do not fix x1232–1236 as the anchor. At y243 the sign before the joint reverses (+14.40 reference vs −39.52): the ramp needs to turn.
- **D4 (corrección):** there is no shared distal anchor. Over y351–355, the original is nearly flat at x1242 (+2.45) and falls at x1246 (−30.27); the fall at x1242 arrives over y355–360 (−49.01). In 1032 that last span still rises +14.47. Before extending the edit, locate the fabric boundary per column and separate the true descent from the support shadow.

Readings at σ=0.6 px; the CSV also records σ=1 and 1.4. No new drawing: 992 retained, master untouched, archive 25/100.

## Plan 1033 · 20 Dec, 02:00 Madrid

Ten compatible corrections to run together from 992. [Numbered map](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_pos1032.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_caras_pos1032.py). Paired strip medians assess tonal form, not physical width.

- A1 (corrección): recover the turn above the edge; x1030 +30.64 reference vs −27.00.
- A2 (corrección): reverse the upper entry at y286 and restore the turn at y292 (−14.74→+24.95 vs +6.22→+3.36); leave y302 alone.
- A3: out; no new evidence for lower occlusion.
- A4 (corrección): terminate by column, following the contour, not a horizontal fade.
- A5 (corrección): extend the face beyond x1145; +20.49 there to −51.36 at x1157, vs starting at −30.21. Do not retry x1127–1144.
- B1: out; no new measurement of the end.
- B2: out; keep the latest ramp boundary.
- B3 (corrección): shade upper face x1158–1172/y342–351, not the lower end; x1166 −15.08 vs +15.39.
- B4 (corrección): extend light to x1219–1227 and taper at the turn; x1222 +44.78 vs −6.39.
- C1: out; keep the local gain.
- C2 (corrección): resolve shoulder and knot face together, including x1232–1236; protect the opposite edge.
- C3 (corrección): turn the face before y235; y232 −36.26 vs +34.75. Keep clear of C2 from y235.
- C4: out; protect outer edge until the inner step can be separated from real shadow.
- D1 (corrección): restore the opposite transition x1275–1287/y243–251; y246 +83.89 vs +6.29. Do not repeat x1268–1272.
- D2: out; aligned anchors, no shift.
- D3: out; keep improvement separate from D4.
- D4 (corrección): address the rebound without a horizontal cutoff; find the distal boundary by column first and separate it from support shadow.
- D5 (corrección): remove the lateral blur remnant at x1253–1262/y270–283; y270 +14.14 vs −6.07. Protect x1264–1272 and true shadow.

Pending validation: profiles, 50% overlay by ID, disjoint edit masks, full crop and comparable foot scale. Not yet rendered: 992 retained, master untouched, archive 25/100.

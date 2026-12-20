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

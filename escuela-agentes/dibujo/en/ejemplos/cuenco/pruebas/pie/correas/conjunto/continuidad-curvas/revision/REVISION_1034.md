# Dec 20, 04:00 Madrid · Ten corridors 1034 · 32 comparisons since 1002 was shown at 19:45 (81 since plate 953).

A3 and C4 move their edges toward the reference, but C2 bends the cord and D4 looks like a detached patch. Not adopted: retained 992, master unchanged.

[A1–D5](PLAN_1034.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CORREDORES_1034_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CORREDORES_1034_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_corredores_1034.py)

One rendering, 1748 pixels, ten disjoint masks, 0/42 closed checks; archive 27/100. A3/y348 moves x1059.5→1064.5 as in the reference, but contrast remains −8.79 vs −26.30. C4/y210 moves x1265.5→1262.5 while preserving the outer edge. D4/x1240 reaches y355.5 but falls only −6.55 vs −11.36 and lacks material continuity.

- (corrección) A1: the ridge does not return at x1028.
- (corrección) A3: lower boundary moves closer; contrast remains weak.
- (corrección) A4: a ledge appears at the unedited span.
- (corrección) B1: longer transition leaves a tooth at the end.
- (corrección) C1: exit turns but adds a step.
- (corrección) C2: improved probe location, distorted cord.
- (corrección) C4: inner fold improves; outer edge protected.
- (corrección) D2: exit turns, but the end looks cut out.
- (corrección) D3: slight recovery of the inner curve.
- (corrección) D4: fall moves into place but looks detached.

Next: only move edges that can move without deforming an adjacent part. Measure both sides of C2 as a coupled pair, and check whether the base supports D4 without another patch.

## Two checks against local patching · 20 Dec, 04:30 Madrid

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_pares_pos1034.py). C2: four contrast ridges per cross-section, not four physical boundaries. D4: connectivity of dark pixels to the upper sole strip at four thresholds, not a material segmentation.

- **C2 (corrección):** at y249 the second strip spans 5 px between ridges in the reference, 8 px in 992 and 4 px in 1034. The first strip simultaneously loses a detectable ridge in 1034. Moving one edge improved its coordinate at the expense of the two cord legs. For the next change, measure each leg's axis between the knot and y257–265; retain both continuity and spacing. Do not invent a ridge where none was detected.
- **D4 (corrección):** over x1228–1256/y355–357 at threshold 180, the reference has 87/87 dark pixels connected to the upper strip; 992 and 1034 have 0/87. Even at 195 the new patch barely connects: the distal surround of 992 is lighter, not an equivalent sole shifted by a few pixels. Restrict changes to the verified contact line; do not make the pale background match dark fabric in the reference or compensate by changing the silhouette.

No new drawing. 992 retained, master unchanged, archive 27/100.

## Anchors that must stay fixed · 20 Dec, 05:00 Madrid

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclaje_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_anclaje_pos1034.py). Contrasts relative to the axis or contact line, at three smoothing scales.

- **C2 (corrección):** the two 992 axes are 8 px apart at both y251 and y258 (σ=1). The 1034 keeps that spacing but shifts their midpoint +5 px at y251 and 0 px at y258. The failure is longitudinal, not just width. At y258 the reference axes are 7–8 px apart and the midpoint is 1.5–2 px left; at y251 the first axis touches the search boundary, so it is not a target. Do not shift the cord row by row: protect the lower span and solve both legs together.
- **D4 (corrección):** at x1240 the 992 contact edge stays at y348.5 at all three scales and is unchanged in 1034, but the patch reverses distal contrast from −4.79 to +12.29. In the first 3–4 px beside contact, the relative step is −50.94 for 992 vs −43.71 in the reference, although their absolute positions differ. Any next correction should soften the join next to the retained contact line. Leave the distal background and silhouette alone, rather than chasing the reference coordinate.

No new drawing: 992 retained, master untouched, archive 27/100.

## Joins before and after each span · 20 Dec, 05:30 Madrid

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_empalmes_pos1034.py). Mean edge slope over three stations before and after each point. Results use σ=1 px.

- **B1 (corrección):** at x1147 the 1034 turns from −0.33 to +0.33 after a reversal; the reference flattens from +1.00 to 0. The trial adds a tooth, not the reference shape. Join at a continuous exit tangent and use x1147–1153 as a control.
- **C1 (corrección):** the true exit advances +0.33 px per column on both sides of x1209. The 1034 is flat there and turns upward at x1210–1211 (−0.67). Anchor outside the crop; do not force a return to the old edge at x1209.
- **A4:** at y351 the reference already reverses (−1.00→+0.67); the trial changes 0→+1. Before moving it, verify the true edge at y349–353 and preserve the incoming tangent.
- **D2:** with a wider search, at y320 the tracker follows x1297.5, not x1283.5 from the narrow window. These are competing features, not a valid silhouette offset. Do not retry the move: identify the two boundaries visually and fix the outer one first.

No new drawing: 992 retained, master untouched, archive 27/100.

## Plan 1035 · 20 Dec, 06:00 Madrid

[Numbered map A1–D5](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/vecinos_pos1034.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_vecinos_pos1034.py). Eleven changes, one pass from 992. Use relative strip contrast to shape volume; do not copy absolute values or move edges based on ambiguous peaks.

- A1: out; keep the outline without retrying the ridge.
- A2 (corrección): recover the narrow lower turn, y305–319; at y309 −42.29 vs +3.12. Leave the upper entry alone.
- A3: out; maintain the baseline control.
- A4: out; the correct edge at the exit is unresolved.
- A5: out; no new face measurement.
- B1 (corrección): join ramp with a continuous tangent, no tooth at x1145–1153.
- B2 (corrección): remove the earlier dark jump, x1181–1198. At x1191 −35.72 vs −0.28. No edge move.
- B3 (corrección): restore the upper wedge, not the lower face. At x1156 −35.00 vs +20.38; it falls again at x1164.
- B4 (corrección): shape the upper valley, y323–338; at x1222 −2.72 vs −32.01, preserving the light at x1214.
- C1 (corrección): carry the tangent to x1217 before tapering, preserve entry.
- C2 (corrección): move both legs smoothly together; preserve y258–265 and do not impose the uncertain y251 target.
- C3 (corrección): soften the knot's lateral ridge, x1243–1253/y214–228. At y222 −56.79 vs −8.31; preserve the later fall.
- C4: out; keep outer edge fixed.
- D1 (corrección): soften the heel edge below the previous threshold; at y262 +67.29 vs +4.89. Keep position.
- D2: out; competing edges, no shift.
- D3: out; no additional turn established.
- D4 (corrección): soften the step next to the retained contact (x1240 −50.94 vs −43.71). Do not darken the distal background.
- D5 (corrección): restore the entry gradient above the blur (y242–253, x1253–1262); at y248 −12.29 vs −50.09. Protect true shadow from x1264.

Pending validation: two scales and overlay, checking tangents, axes and silhouette. Not yet rendered: 992 retained, master untouched, archive 27/100.

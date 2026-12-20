# Dec 20, 02:30 Madrid · Eleven faces and joins 1033 · 31 comparisons since 1002 was shown at 19:45 (80 since plate 953).

B4 and C3 gain local relief. D4 exaggerates the distal band and A1 leaves a light patch. Not adopted: retained 992, master unchanged.

[A1–D5](PLAN_1033.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1033_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1033_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_1033.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1033.py)

One rendering, 2466 pixels, eleven disjoint masks, 0/42 checks closed; archive 26/100. D4 x1242/y355–360: 992 +14.10; 1033 +52.20; reference −47.76. C2 y237/x1229–1231: −0.24→+29.53; reference +63.61. CSV entries are local probes, not rubric scores.

- (corrección) A1: contrast turns, but a light patch appears.
- (corrección) A2: entry reverses; still soft.
- (corrección) A4: rebound reduces at x1120; x1118 remains nearly flat.
- (corrección) A5: contrast changes lengthwise; transition remains diffuse.
- (corrección) B3: shaded face returns.
- (corrección) B4: relief extends beyond x1218.
- (corrección) C2: shoulder improves; knot face still fails to fall on the right.
- (corrección) C3: the turn reads better, not yet as full as the reference.
- (corrección) D1: the interior boundary returns in the upper section.
- (corrección) D4: middle improves, distal fall worsens.
- (corrección) D5: lateral smear fades; true shadow protected.

Next: separate the true distal fall in D4 from the rectangular mark; check A1 light in a curved corridor rather than matching isolated strips.

## Continuous A1 and D4 paths · 20 Dec, 03:00 Madrid

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_pos1033.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_corredores_pos1033.py). One path per sign, never more than 2 px between columns. Figures below use σ=1 px; the CSV also contains 0.6 and 1.4. These are light changes, not physical widths.

- **A1 (corrección):** at x1024 the true rise is y288.5 (+16.74); in 1033 it moves to y294.5 (+4.10). At x1028 the reference rises at y286.5 (+21.44), while 1033 has no connected rise there. Median strength improves from +3.07 to +7.24 but follows the wrong path. Next correction: guide a single ridge along the measured path rather than imposing two horizontal strips.
- **D4 (corrección):** from x1236 to x1244, the reference fall moves from y356.5 to y354.5; median −14.64. The 1033 fails to recover it (−0.50) and adds a +12.48 rise at y354.5–356.5. The reference rises farther down, at y361.5–362.5. Preserve the order of the two opposite changes; do not extend a rectangular patch.

No new drawing. 992 retained, master untouched, archive 26/100.

## Plan 1034 · 20 Dec, 03:30 Madrid

[Numbered map A1–D5](https://github.com/vsalesa/books/blob/7bb8b427c3da1fc7e4274afc64cc6980e0d8e868/escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/oclusiones_pos1033.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_oclusiones_pos1033.py). Ten changes for one rendering. The coordinates are contrast ridges at σ=1 px, not direct widths.

- A1 (corrección): follow a single curved ridge at y283.5–289.5, not two strips.
- A2: out; protect the checked upper entry.
- A3 (corrección): follow lower occlusion y333–352. At y348: x1059.5→x1064.5, −4.97→−26.30 in the reference.
- A4 (corrección): curve and soften the later exit, not the y344–351 rebound. At y357: reference x1119.5/+11.25 vs x1115.5/+30.35.
- A5: out; do not retry the same contrast strips.
- B1 (corrección): extend ramp x1136–1147 and reduce excess contrast: at x1145, y325.5/+26.30 vs reference y329.5/+8.89.
- B2: out; reference reverses sign at y312–315, so one fall cannot describe it.
- B3: out; local gain, no further measurement.
- B4: out; preserve the face without repeating it.
- C1 (corrección): adjust exit x1190–1209; at x1205 the reference shifts from y230.5 to y233.5 and +20.46 to +17.24.
- C2 (corrección): align below the knot, y245–255. At y249 the true rise is x1237.5, not x1231.5. Do not remake the y237 shoulder.
- C3: out; preserve local gain.
- C4 (corrección): darken the inner fold only at y207–213. At y210: x1262.5/−17.76 vs x1265.5/−3.07; protect x≥1267 and the reversal from y216.
- D1: out; no evidence for extending the heel threshold.
- D2 (corrección): curve the last span y311–322 without shifting the upper anchor. At y320 reference reaches x1283.5; 1033 stays at x1289.5.
- D3 (corrección): restore the lower turn y293–303 without reworking the upper one. At y303: x1276.5/−25.84 vs x1275.5/−16.03.
- D4 (corrección): restore oblique fall at y353.5–356.5 and preserve later rebound at y361.5–362.5.
- D5: out; do not repeat lateral brightening; preserve real shadow.

Validate at two scales and with an overlay; a better probe does not justify keeping a pasted-looking joint. Not yet rendered: 992 retained, master untouched, archive 26/100.

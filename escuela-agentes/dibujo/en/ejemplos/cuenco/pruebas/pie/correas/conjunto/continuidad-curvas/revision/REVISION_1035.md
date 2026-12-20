# Dec 20, 06:30 Madrid · Eleven anchors 1035 · 33 comparisons since 1002 was shown at 19:45 (82 since plate 953).

C1 joins more smoothly and D4 softens the contact without a distal patch. C2 still bends and D5 leaves a strip. Not adopted: retained 992, master unchanged.

[A1–D5](PLAN_1035.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_1035_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_1035_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_1035.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_anclas_1035.py)

One rendering, 2067 pixels, eleven disjoint masks, 0/42 closed checks; archive 28/100. D4/x1240 stays at y348.5 and changes from −50.94 to −43.94 (reference −43.71 relative to its own edge). C2/y258 keeps both axes x1230/1238; y251 still bends. D5/y248 improves on the contrast probe, not in definition.

- (corrección) A2: smaller step, upper entry unchanged.
- (corrección) B1: longer transition; join still lacks definition.
- (corrección) B2: dark band weakens without moving.
- (corrección) B3: light wedge appears, edit margin still visible.
- (corrección) B4: valley partly restored.
- (corrección) C1: more continuous turn, without the hard step of 1034.
- (corrección) C2: lower anchor intact; local bow remains.
- (corrección) C3: excess contrast falls without fully restoring the turn.
- (corrección) D1: edge softens; relief remains flat.
- (corrección) D4: unchanged edge, milder contact without darkening distal background.
- (corrección) D5: stronger entry gradient leaves a blurred strip.

Next: keep D4 as a local finding, not a reason to edit the background. For C2 and D5, check both legs and distinguish a true gradient from a blurred band.

## What the layered montage can actually edit · 20 Dec, 07:00 Madrid

[ORA audit](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/capas_pos1035.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/auditar_capas_ora.py). Read the three layered study montages without re-exporting them or changing the master.

- **D4:** in the sepia montage, x1240/y348 is still on the foot layer (alpha 219/255). At y356 the foot has alpha 0, with only weak contact (21) and diffuse shadow (15) over the surroundings. This explains why shading y356 paints the background. The 1035 adjustment next to the edge is worth retaining as a local finding.
- **C2 and D5:** foot and sandal are a single opaque layer at both samples. No independent cord or strap can be moved without isolating it first.
- **Source:** 992 is an RGB composite of trials 990/991. The sepia ORA cannot substitute for it: only 52.13% of crop pixels match exactly. Use its layers to identify materials, not to transplant pixels or impose an exact mask on 992.

To move beyond patching, separate the visible surfaces in 992 (leather, skin, cord and contact), keep anchors fixed and composite once ten corrections are justified. Do not reopen D4's distal background. No new drawing, master unchanged, archive 28/100.

## Where edit footprints landed, not just where they began · 20 Dec, 07:30 Madrid

[Counts](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/propiedad_pos1035.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/mapa_propiedad_pos1035.py). Cross-checked against the existing 992 material tracings and, for D4 only, the approximate sepia ORA alpha. These are ownership checks; unmapped areas are not assumed to be background.

- **D4:** in x1235–1264/y329–362, 1033 changed 121 pixels outside the foot layer; 1034 changed 72 out of 72 there. The 1035 changed 0 out of 57. Do not retry the distal patch.
- **A3:** in 1034, 212/356 edited pixels lie in the strip where skin and leather are not reliably separated; only 132 are in leather. Do not move an edge from a single probe. Delimit the band first and protect skin and leather independently.
- **C3/C4:** although 1035 had no dedicated C4 edit, another footprint reached 10 pixels attributed to C4 leather (x1254–1255, y211–217). Disjoint editing masks did not protect neighboring materials. Block that strip before compositing C3 in the next test.

No new drawing. 992 retained, master unchanged, archive 28/100.

## Controls before retaining a candidate · 20 Dec, 08:00 Madrid

[Checker](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/verificar_controles_pos1035.py) · [Results](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_pos1035.csv). Automatic checks on the 992 framing: C4 neighbor strip and outer edge, C2 lower anchors, D4 distal surround and D5 shadow core. Strict mode exits 2 if a fixed control changes. Cord curvature is separately flagged for review at three scales.

Tested against unchanged 992 (exit 0) and the existing 1033–1035 images, without drawing them again. It rejects the distal edits in 1033 and 1034, flags artificial C2 curvature in 1034 and finds 14 pixels in the rectangular C4 protection in 1035. The previous count of ten required those pixels to fall within the leather polygon; this control adds a margin.

It does not replace visual comparison: it does not by itself detect the blurred D5 strip in 1035. No new drawing, 992 retained, master unchanged, archive 28/100.

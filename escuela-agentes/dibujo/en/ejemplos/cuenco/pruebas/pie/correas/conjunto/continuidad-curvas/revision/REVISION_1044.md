# 1044 · Dec 22, 01:00 Madrid · Eleven outline and relief corrections 1044 · 42 comparisons since plate 1002 (91 since 953).

Not adopted. B3 connects better at the exit and D2 softens the exterior, but A4 bulges and D5 remains blurred. 992 retained, master untouched, archive 37/100.

One render from 992, two outline edits and nine relief edits without overlap: 1,797 pixels and 14 intact controls. All eleven crops, the whole foot and the 50% overlay were reviewed. Red shows changes from 992. Passing pixel guards does not validate shape.

[Whole-foot comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1044_PIE.jpg) · [Eleven numbered crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1044_RECORTES.jpg) · [Pre-render map and plan](REVISION_1043.md#preparing-the-next-batch)

- (corrección) A2: 3/7 inner falls versus 1/7 in 992 at σ1.15; the edge was kept.
- (corrección) A3: the valley darkens without another bright stripe, but full relief does not return.
- (corrección) A4: the central edge moves closer, but the exit visibly bulges. This blocks adoption.
- (corrección) B3: exit fall improves from 6/12 to 11/12 at σ1.15; the entry reaches only 3/11.
- (corrección) B4: local relief gains contrast; the reliable lower fall is still missing.
- (corrección) C1: light appears as a local mark; the intended continuous return is missing.
- (corrección) C3: the early fall is avoided without restoring the full fold.
- (corrección) C4: the light return shifts locally without moving the contour; continuity is still missing.
- (corrección) D2: the exterior moves closer across the middle span; fixed exit stays in place.
- (corrección) D4: the shoulder changes, but continuity does not improve across scales.
- (corrección) D5: contrast decreases versus 992, but the blur remains and 1043 gave better local contrast.

Next: keep the evidence only. For A4, reconstruct the exit tangent with continuous anchors rather than pushing the middle again. Preserve evidence of B3’s partial continuity without extending a blot into its entry. Do not edit the master or start the threads.

[Script and inputs](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_conjunto_1044.py) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/campos_1044.csv) · [Data and controls](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1044.csv). From scripts: `OPENBLAS_NUM_THREADS=1 python lote_conjunto_1044.py ORIGINAL.png 992.png SALIDA`.

## Follow-up diagnosis: where the A4 exit breaks

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TANGENTE_A4_POS1044.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/tangente_a4_pos1044.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/tangente_a4_pos1044.py). From scripts: `python tangente_a4_pos1044.py ORIGINAL.png 992.png 1044.png OUTPUT.csv PLATE.jpg`. Gold: measured edge. Cyan: mathematical path, no paint applied. Both outputs reproduced byte for byte.

- **A4:** the edge in 1044 reverses near y343: −0.43/−0.33/−0.18 px per row across three scales. In 992 it keeps moving outward there. At σ1.15, position error drops from 10.76 to 7.27 px on odd rows not used for fitting, but the turn makes the bulge visible. A lower average error does not validate the curve.
- With a fixed exit at x1114.51 at y345, a non-reversing curve cannot pass through the reference edge at x1119.94 at y338. The gap is at least **5.43 px** even before constraining the tangent. The test curve does not reverse, but it flattens out and retains 6.97 px error on odd rows. Do not use it as another drawing variant: first distinguish the true outer edge from the lower join and determine whether they can be connected without dragging skin. If that join remains unclear, keep A4 out of the next render.
- **D2, retain as local evidence:** when the [outer-edge tracker](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_c4_d2_pos1043.py) is rerun with 1044, median deviation at y259–275 drops from 3 to 1 px at all three scales; at y289–292 it stays at 0. Do not warp this span again to pad the next batch. This does not imply adopting 1044.

F1b (1.10 nominal), with no double penalty. No new render or score change. 992 retained, archive 37/100.

### D5: separate skin light from the leather shadow

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/HOMBRO_PIEL_POS1044.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombro_piel_pos1044.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/hombro_piel_pos1044.py). From scripts: `python hombro_piel_pos1044.py ORIGINAL.png 992.png 1043.png 1044.png OUTPUT.csv PLATE.jpg`. Red: entry fall; gold: light return; orange: skin fall; cyan: shadow. Both outputs reproduced byte for byte. The protected shadow core is identical in 992, 1043 and 1044.

- **y270–274:** at σ1.15 the reference return has median x1257.5, 5/5 rows and strength 5.4. 1043 finds it at x1257.5 and strength 5.7, but introduces a preceding drop in 5/5 rows, strength 4.7 versus 2.8 across 4/5 in the reference. 1044 avoids that premature drop, but puts the return 3 px closer to the shadow (x1260.5), at strength 2.9 in 4/5 rows; it disappears at σ1.65. The main shadow is still at median x1268.5: that is not the return to correct.
- **Next correction:** do not repeat the lightening at x1260–1263. Model a continuous skin shoulder at y270–274, with a rise around x1257–1258 and a gentler fall around x1261–1262. Anchor the incoming skin so that 1043's dark stripe does not reappear, and require the rise to remain at two scales. Keep the cord and x1264+ shadow core outside the intervention. This is an L5c correction (0.59 nominal), not a silhouette edit or a second penalty on the same signal.

Diagnosis, not a new trial: 1044 unadopted, 992 retained, archive 37/100.

### B3 and C1: paired accents fail the control

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/perfiles_acoplados_pos1044.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/perfiles_acoplados_pos1044.py). From scripts: `OPENBLAS_NUM_THREADS=1 python perfiles_acoplados_pos1044.py ORIGINAL.png 992.png 1044.png OUTPUT.csv`. Numerical fit for two accents around a fixed edge, with even columns at two fitting scales, odd columns at three separate scales, and a null control. No reference pixels were copied and no image was generated. The CSV reproduced byte for byte.

- **B3, entry x1130–1141:** at σ1.15 the odd-column error drops from 10.15 to 8.80 versus 1044 and falls rise from 3/6 to 6/6. But four rises also appear before the valley where the reference profile has none above threshold. The fit reaches the allowed positive amplitude cap. **Reject** this pair: lower error and more falls, but it would create another light edge. Retain the improved 1044 exit as evidence and study an entry join using only a fall and sign limits, without reopening the fixed edge.
- **C1, x1196–1206:** with the edge fixed, only 1/5 pairs return at σ1.15 (reference 5/5); none at σ1.65. Relative-height error is worse than 1044 at all three scales not used for fitting. **Reject** the paired accents. Next hypothesis: rebuild the leather plane and its return against the edge as a continuous longitudinal band, rather than adding another stripe or increasing amplitude.

F1b (1.10) and L5c (0.59) nominal, with no double penalty. Neither numerical trial counts as a ready correction or a drawing. 992 retained, archive 37/100.

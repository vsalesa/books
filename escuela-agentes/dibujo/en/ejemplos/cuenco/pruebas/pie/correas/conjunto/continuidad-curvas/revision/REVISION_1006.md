# Ten material boundaries 1006

**Dec 17, 04:00 Madrid · Ten material boundaries 1006 · 4 comparisons since 1002 shown at 19:45 (53 since plate 953).** 3545 px vs 999. C4 regains a continuous return and A4 softens the rim. A2 leaves a halo and C3 loses relief. 1006 rejected; 992 retained, master untouched.

[![1006](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MATERIALES_1006_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MATERIALES_1006_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MATERIALES_1006_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1005.md#remates-a4-a5-c2-c3) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1006.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_mascaras_1006.py) · [A2/A3/C4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_largos_1006.csv) · [B1/B4/D4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorridos_b1_b4_d4_1006.csv) · [A4/A5/C2/C3/D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1006.csv)

**Method.** All 18 markers were checked before the single saved output. Independent boundaries were rebuilt with same-side samples from study 999, without copying reference pigments or warping the crop. Red marks changed pixels versus 999. The lower B1 boundary, the outer cord next to C3, and D5 were protected. The initial A2 mask lacked sample support across the arc, so the interpolator radius was extended before saving any image. The three 1005 probe sets were run on the new output, relabeled 1006 in the CSVs.

- (corrección) **A2:** at x1045 the crest lands at y243 as in the reference, but only −2.53 versus −15.68; a halo shows on the background. Failed.
- (corrección) **A3:** the boundary at y343/347/351 improves to x1064, but at y355 it stays on the x1055 branch, and the contact is too soft. Partial.
- (corrección) **A4:** rim gradient drops from +33.84 to +26.88 at y352 (reference +13.50); still too dark and hard. Partial.
- (corrección) **A5:** at x1069 the seat transition moves y398→396 (reference y395), but the tab rounds off and wipes grain next to the footbed. Do not retain.
- (corrección) **B1:** the entry path improves at x1113/1123/1128/1133, but the drop weakens from −19.78 to −9.34 at x1113 (reference −60.57). The crossing is not restored.
- (corrección) **B4:** at x1193 and x1203 the receiver begins at y350/348 as in the reference, but the transition disappears towards x1213. Partial.
- (corrección) **C2:** at x1210 the maximum moves y227→228, but the measured span has the wrong sign (+3.50 versus −46.00). Failed.
- (corrección) **C3:** the face moves to x1228 at y253 (reference x1229) but flattens: +3.89 versus +52.30. Failed.
- (corrección) **C4:** the edge matches at all six center probes y215–229 at σ1 without offset and has no 1005 step. Contrast still overshoots (+41.53 vs +19.42 at y215); partial evidence only.
- (corrección) **D4:** x1264/x1269 move to y329/y329 (reference y328/y329), but value changes are weak and the seat does not separate from the rim. Partial.

**Do not adopt.** Separating geometry and material fixed some positions, but donor identity cannot be inferred only from distance to the old edge: A2 mixed skin and background, and C3 averaged two cords. Next hypothesis: rebuild only from verified material regions (not copied reference pigment), testing layer ownership and contrast before joining them. Keep C4 as evidence rather than redoing its outline. No master or weave changes.

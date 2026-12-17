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

<a id="donantes-a2-a3-b1-c3"></a>

### Separated material samples · Dec 17, 04:30 Madrid

1006's seed samples were audited against registered reference and 999 windows. These are relative contrast checks; we neither copy values nor identify materials by tone alone.

- (corrección) **A2:** separate background, skin and leather before filling the arc. At x1050/y247 the 1006 donor estimates are 181.1 outside and 171.2 inside; at x1060/y247 the gap falls to 4.4. The old seed window x1042–1063/y260–271 includes values up to 225 (p90), close to skin (median 223). The continuous A leather at x1072–1082/y284–294 has median 154. Use that face as a separate sample and cloth x1035–1048/y230–238 as an outer control; lock the skin x1080–1100/y250–265. Do not extend the sampling radius across mixed surfaces again.
- (corrección) **A3:** keep the improved boundary at y343–351, but separate the trough from the leather face beyond it. The 1006 trough at x1064–1066/y341–353 rises to p10 125.8 (999: 114.6; reference: 100.4), though the farther leather face holds. Scope the trough below the edge, with independent skin x1050–1055 and leather x1072–1077 donors. Do not reopen skin or redo the already improved position; check y355 without widening the dark area.
- (corrección) **B1:** keep the aligned path but restore occlusion shadow as a separate plane from the upper face. In windows x1122–1131/y301–305 and x1124–1130/y312–315, 1006 medians are 136.5 and 113.0 (gap 23.5); reference medians are 166.5 and 115.5 (gap 51.0). Most of the gap is missing on the upper face. Separate leather, shadow and skin samples; protect the lower boundary rather than adding a line or moving the crossing.
- (corrección) **C3:** separate the lit front cord from the dark return. At x1233/y247 the 1006 layers are estimated at 155.9 and 147.1, a gap of only 8.8. In 999, material controls give median 162.5 for the front at x1232–1234/y256–263, 105.5 for right shade at x1237–1238/y256–263, and 187 for skin at x1242–1245/y245–251. Do not average those three faces. Extend the front backward from the untouched distal span without moving the right cord; check rise and fall at y247/250/253.

Keep the 1006 C4 outline as evidence only; do not count another correction until a distinct adjustment is justified. No rubric change.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/donantes_1006.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/donantes_1006.py)

<a id="seis-transiciones-de-material"></a>

### Six material transitions · Dec 17, 05:00 Madrid

- **A4:** at y367, leather-to-seat step is +1.79…+18.77 in the reference versus +77.60…+94.95 in 1006. The rim persists. Replace the artificial trough with a turn of the leather face (sample x1107–1110/y351–365), while protecting the receiver x1120–1124 and the seat from y374. Do not shift the contour axis. L5c (0.59 nominal).
- **A5:** at x1069, y392 to y398, 1006 restores the sign (+30.74…+41.75 versus +71.50…+81.45), but rounds the tab and flattens grain in the fill. Preserve the footbed from y398 and rebuild only the tab shadow from the root; retain the improved contact location. P5a (0.40 nominal).
- **B4:** at x1206, 1006's rise is closer to reference (+44.30…+58.51 versus +51.99…+71.84). At x1213 it disappears (−0.19…+6.87 versus +59.35…+81.90). Keep x1206 as a landmark and rebuild the x1208–1215 exit with leather above and an independent footbed sample below. Do not extend the strap or move the rim. P5a (0.40 nominal).
- **C2:** at x1210 the y229–233 lip falls −46.59…−30.52 in the reference, while 1006 brightens +21.19…+33.84. Do not drag skin below the line; build the dark edge from leather and leave a distinct recovery onto the receiving surface. Protect y≥237 and knot C3. L5c (0.59 nominal).
- **C4:** keep the 1006 silhouette; this is a material change only. At y215, step x1274→1280 is +127.45…+137.72 versus +71.35…+80.81. At y225 the intervals already overlap partly. Lift the inner flank at y213–221 without moving the external curve; keep y225 as a control and do not graft the silhouette again. L5c (0.59 nominal).
- **D4:** at x1264, y325 to y331, 1006 rises only +6.02…+8.20 versus +54.59…+70.12. The gap persists at x1269. Separate entry shadow and visible seat while protecting the lower rim; also test x1259 and x1274 so the repair does not turn into a local mark. P5a (0.40 nominal).

Registered reference and study; fixed pairs at three scales and ±1 px. These checks cover material transitions, not widths. A2, A3, B1 and C3 from the preceding audit complete a single execution.

- **A1** · Out: cannot separate the lower edge and fold.
- (corrección) **A2** · Separate cloth, skin and leather to remove the halo.
- (corrección) **A3** · Restore trough without shifting the useful contour.
- (corrección) **A4** · Replace the dark rim with the A face's turn.
- (corrección) **A5** · Preserve the footbed and let the tab end on its own plane.
- (corrección) **B1** · Separate upper face and occlusion shadow without moving the crossing.
- **B2** · Out: preserve the verified curve and width.
- **B3** · Out: do not force separation of rim and shadow.
- (corrección) **B4** · Build the B termination on its own receiving plane.
- **C1** · Out: protect the aligned upper edge.
- (corrección) **C2** · Separate the lip drop from the recovery toward skin.
- (corrección) **C3** · Separate front cord, dark return and skin.
- (corrección) **C4** · Reduce inner return contrast without changing its silhouette.
- **D1** · Out: the tab still switches branches.
- **D2** · Out: preserve lower arc rather than inferring the upper.
- **D3** · Out: no new visible face justifies another retouch.
- (corrección) **D4** · Separate heel contact shadow and receiving platform.
- **D5** · Out: remaining blur has no other reliable boundary; protect it.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/gradientes_material_1006.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/gradientes_material_1006.py)

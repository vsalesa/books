# 1009 · Ten separate planes

Dec 17, 13:00 Madrid · Ten separate planes 1009 · 7 comparisons since 1002 was shown at 19:45 (56 since plate 953).

One output, ten distinct changes, 1453 pixels from 1008. Continuous face profiles and local skin interpolation for D5; no shifting or copying reference pixels. Preflight: ten disjoint masks; no edits to the D5 core, C3 return, C4 exterior rim, or A5 rim and B diagonal controls. Red pixels are compared to 1008.

All ten selected probes improve, but the full foot still lacks convincing contact at B4/D4 and volume in the knot. 1009 not adopted; 992 retained, master untouched.

[A1–D5](REVISION_1008.md#review-of-all-18-points)

- (corrección) **A1** · Local contrast returns; the full arch still reads flat.
- (corrección) **A3** · The right flank rises, but the surfaces remain weakly separated.
- (corrección) **A4** · The end rim weakens; the dark curve still dominates.
- (corrección) **A5** · The tab separates better in the crop; the contact still reads short.
- (corrección) **B4** · The central probe matches more closely, but not the complete contact.
- (corrección) **C2** · The slope now has the correct sign but not the reference strength.
- (corrección) **C3** · Part of the light front face returns; the full knot remains soft.
- (corrección) **C4** · The inner plane rises; the silhouette was not moved.
- (corrección) **D4** · The slope into the rim reads better in the crop, not in the full foot.
- (corrección) **D5** · The skin bump is reduced without editing the shadow core.

The targeted Y′ probes are checks, not a score or ten repeat tests. No checklist items close. Next: inspect the full planar joins rather than repeating the same contrast edits. Archive: 2/100 new trials.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1009_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1009_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1009.csv) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1009.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1009.py) · [Medición / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cotejo_1009.py)


## Continuity at the B4 and D4 contacts

17 dic / Dec 17 · 13:30 Madrid. 34 stations on the current registration, Y′ smoothed at σ=1.1 px. The CSV keeps boundary hits so they can be excluded, not treated as physical contours. P5a (contact, nominal weight 0.40) and L5c (tonal edge, 0.59); no score increase. Two new candidates, no repaint or master edit. 992 retained, 1009 not adopted, archive 2/100.

- **B4 (corrección):** at x1206 and x1208 the peak is still at y352, matching the reference. Do not shift it or raise it again. The fall towards the receiving plane does not follow: −20/−18 levels in 1009 versus −39/−44. Separate the receiving plane at those stations. At x1210–1218 the study windows hit a limit, so there is no homologous anchor for extending this change or shortening the diagonal.
- **D4 (corrección):** at x1261–1269 the peaks are inside the window and at most 1 px from the reference. Yet the fall to the receiving plane is only −4 to −11 levels in 1009 versus −30 to −58. Scope a distal receiving face without shifting the rim; retain x1257–1259 as an unchanged control. Clipped peaks at the entrance do not establish a second edge.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_b4_d4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_corredores_b4_d4.py)


## C3 front-face join and entry to C4

17 dic / Dec 17 · 14:00 Madrid. 16 sections per image, Y′ smoothed at σ=0.8 on the same registration. These are signal paths, not a physical edge pair for width. F1b (curve, nominal 1.10), P3c (occlusion, 0.50), L5c (tonal edge, 0.59); no score increase. 992 retained, 1009 not adopted, master and archive unchanged (2/100).

- **C3 (corrección):** at y234–238 the two peaks are separated by 7/7/6 px in the reference and 9/7/7 px in 1009. The front peak sits inward by 1/2/1 px; the return arrives 3/2/2 px late. Bring both paths together towards the y240 control, where the return aligns at x1239. Do not repeat 1009's local brightening or interpolate through y242 to y244, as the valley at y242 hits a boundary.
- **C4 (corrección):** the turn changes which half carries most of the rise. Between x1258 and x1260 the reference's second rise grows from +21 to +34 levels, whereas the study jumps from −1 to +39. Improve continuity at that entrance rather than repeating the inner x1264–1266 correction. Keep x1268–1272 excluded as a control and do not touch the exterior rim.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalme_c3_c4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_empalme_c3_c4.py)


## A1 and A3 entrances

17 dic / Dec 17 · 14:30 Madrid. Y′ smoothed at σ=0.8 on the same registration. These are tonal minima and rises, not physical borders or widths. F1b (curve, nominal 1.10) and L5c (tonal edge, 0.59); no score increase. 992 retained, 1009 not adopted, master and archive unchanged (2/100).

- **A1 (corrección):** at x952, x955, and x960 the contact gradient aligns at y311/309/307, but the shadow floor is 68–71 levels brighter and its minimum lies 2–4 px lower. Prepare the shadow mass before x968 without dragging the contact or toe plane. x962 shifts branch and x965 hits the limit; do not use them to shift the arch.
- **A3 (corrección):** at y330/333/336, upstream of the 1009 mask, the right face rises only 1/7/12 levels from the valley, versus 61/72/59 in the reference. The valley sits 3/2/1 px to the left. Rebuild the upper entrance as two surfaces with a progressive join towards y339; do not repeat the lower highlight or force row y327, where the study probe hits the limit.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/entradas_a1_a3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_entradas_a1_a3.py)


## A4 entry turn and A5 lateral ramp

17 dic / Dec 17 · 15:00 Madrid. 21 sections per image, Y′ luminance smoothed at σ=1.05 on the current registration. Samples quantify surfaces, not leather width. F1b (curve, nominal 1.10), P5a (contact, 0.40), and L5c (tonal edge, 0.59); no score increase. 992 retained, 1009 not adopted, master and archive unchanged (2/100).

- **A4 (corrección):** at y356–362, upstream of the lower edit, the 1009 valley sits 5–6 px to the right and its following rise is +63 to +71 levels versus +14 to +17. The valley path alone does not establish a leather edge. Rebuild the broad transition between faces at the entrance without shifting the whole strap or using y354, where the valley hits a limit. Keep the y373 terminal check separate.
- **A5 (corrección):** at x1058–1062 all three ridges align at y400. The upstream ramp rises +0 to +12 levels in 1009 versus +55 to +63 in the reference; the outer fall already has the correct sign. Rebuild the lateral face leading into the rim without shifting the ridge or repeating the x1066–1070 shadow edit. Exclude x1078–1080: detected ridges hit a window limit.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/giro_a4_rampa_a5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_giro_a4_rampa_a5.py)

# 1042 · Dec 21, 15:30 Madrid · Ten outline and light corrections 1042 · 40 comparisons since plate 1002 (89 since 953).

Not adopted. A1 and A4a highlights recede, but A4b retains the transverse seam and D1 creates an isolated mark. Retained 992 and master unchanged; archive 35/100.

One render of ten changes (438 pixels). Twelve controls passed; red marks changes from 1041 alone. A4a (skin) and A4b (leather) have disjoint edit supports; their crops overlap to show their relationship. The whole-foot sheet includes 992 and the 50% original overlay.

[Full foot comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_PIE.jpg) · [Ten numbered crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1042_RECORTES.jpg)

- **(corrección)** A1: bright notch is fainter, not gone.
- **(corrección)** A3: distal fall improves without moving its neighbor.
- **(corrección)** A4a: less lateral skin glare.
- **(corrección)** A4b: transverse leather join still visible.
- **(corrección)** A5: upper shoulder appears without touching support.
- **(corrección)** B4: local light recovered before the fall.
- **(corrección)** C1: clearer valley with a dark entry mark.
- **(corrección)** D1: both slopes are clearer, but read as an isolated mark.
- **(corrección)** D2: more continuous inner return, still faint.
- **(corrección)** D4: clearer upper face; distal contact unchanged.

Next: keep local evidence, not the entire 1042 study. Isolate D1's patch and extend the A4b transition; do not replay fields or start thread texture.

## Follow-up diagnostic: continuity across the surface

[700% plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_CARAS_POS1042.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_caras_pos1042.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_caras_pos1042.py). No new drawing. Relative luma subtracts the local smoothed background (σ 2.25 px); it is neither physical width nor a standalone acceptance criterion.

- **A4b (F1b 1.10; L5c 0.59):** at x=1114–1120, peak relative luma rises from ~0 to 43 between y=349 and 350, compared with 7→44 in the original. But at y=352–353, 1042 still peaks at 36 and 39 versus 18 and 4. Lowering one critical pixel won't fix this join: the same plane needs to roll off across adjacent rows. Before revisiting the protected y≥350 boundary, separate leather from skin and confirm both anchors.
- **C1 (F1b 1.10; L5c 0.59):** relative-luma RMSE falls from 21.96 to 13.38. At x=1195, y=221–227, even the peak is −1 versus +29 in the original. The trough improves but its bright lip stops at the patch exit. Trace that lip instead of darkening the entry again.
- **D1 (F1b 1.10; L5c 0.59):** RMSE falls from 23.24 to 14.15 at y=250–254, but peak relative luma at y=255–259 is only 0–6 (original: 38–48, x=1266–1276). The light alongside the fold lacks longitudinal continuity. Confirm the surface at both ends before changing the field; do not broaden the mark or touch the D5 shadow.

Weights are nominal, not cumulative deductions. Reproduce from the scripts directory with `python continuidad_caras_pos1042.py ORIGINAL.png 992.png 1041.png 1042.png OUTPUT`, using the registration from `lote_planos_1015.py`. The two diagnostic runs produced byte-identical plates and CSVs. Only draw the next batch if an A1–D5 review yields at least ten independent, measured, compatible corrections.

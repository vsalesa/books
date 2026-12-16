# A5 and C3 face ordering · 11:30 Madrid

No repaint. At A5, 1001 restores the tab’s tonal order in three lanes, but only the middle separates cleanly. At C3 the upper front is still darker than the return; the transplant fails to restore the turn. Prepare A5 as a continuous face; C3 needs two visible boundaries. 1001 rejected, 999 previous candidate, 992 retained, 982 base, master 452 untouched; 48 comparisons.

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_POR_ORDEN_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_por_orden_999.csv) · [Differences](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/relaciones_caras_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_por_orden_999.py)

Twelve separate test boxes, located on registered crops, not paint masks. Compare median and quartiles; ordering is well separated only if the interquartile intervals do not touch. A5 footbed minus tab (left/middle/right): original +49/+93.5/+89.5; 999 −30/−18.5/−17.5; 1001 +19/+23/+5.5. Toe and footbed medians are unchanged, not pixel identical. C3 upper front minus upper return +20 in original (overlapping quartiles), −37.5 in 999, −32.5 in 1001; do not use +20 as a tonal target or infer width. F1b (1.10 nominal), P3c (0.50 nominal), P5a (0.40 nominal); no score or closed items.

- [ ] (corrección) **A1** · the fixed-endpoint shift increases the interior kink.
- [ ] (corrección) **A2** · still no homologous branch at the crest of the crossing.
- [ ] (corrección) **A3** · retain the partial evidence; do not fill detection gaps.
- [ ] (corrección) **A4** · do not touch the bulge until support and exit are separated.
- [ ] (corrección) **A5** · prepare tab, turn and footbed as separate faces; require the tonal order to return in all three lanes and preserve toe/footbed controls.
- [ ] (corrección) **B1** · protect the aligned run beneath A.
- [ ] (corrección) **B2** · retain the middle; no widening.
- [ ] (corrección) **B3** · do not bridge missing sections by interpolation.
- [ ] (corrección) **B4** · do not shift a peak again without controlling the contact curve.
- [ ] (corrección) **C1** · protect the middle; do not extrapolate around the ends.
- [ ] (corrección) **C2** · retain middle sections within one pixel.
- [ ] (corrección) **C3** · the lower donor does not add enough contrast to the front face; reconstruct its visible face before painting, without changing the rear return.
- [ ] (corrección) **C4** · do not push the turn; fixed endpoints fail to prevent the kink.
- [ ] (corrección) **D1** · retain partial readings; do not repeat the same warp.
- [ ] (corrección) **D2** · protect the lower outer arc.
- [ ] (corrección) **D3** · retain partial readings; do not repeat the same warp.
- [ ] (corrección) **D4** · the upper branch nearly aligns in two pairs; do not move the lower rim.
- [ ] (corrección) **D5** · the smear still needs separating from the contact shadow.

Next: A5 is a proposal for the next batch, not a render. Use the three-lane test to check the rebuilt face without copying reference pixels. C3 needs two clearly visible boundaries of the front run without interpolating under the knot. Keep the minimum of ten distinct edits together.

`python caras_por_orden_999.py original.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png output` (Python 3, Pillow, NumPy; `lote_perfiles_1001.py`).

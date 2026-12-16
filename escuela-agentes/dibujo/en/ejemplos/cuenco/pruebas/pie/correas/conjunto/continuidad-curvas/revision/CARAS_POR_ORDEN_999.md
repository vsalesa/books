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


<a id="c3-front"></a>

## Continuous C3 front face · 12:30 Madrid

Clean crops were checked at the same scale. The visible front slopes down to the left; the return is a distinct branch. Windows follow a registered reference guide from y=228 to 240, extended as controls to y=225–227 and 241–242. In each row, the median of three central pixels is compared to two three-pixel bands (3–5 px from the centre). A row passes if both differences are ≥20 greyscale levels. The tolerant reading allows up to 2 px of lateral shift; it is not a width measurement or an edge trace. The threshold is diagnostic, not a rubric acceptance criterion.

| Image | Fixed (of 13) | With tolerance (of 13) |
| --- | ---: | ---: |
| Reference | 13 | 13 |
| 999 | 1 | 1 |
| 1001 | 0 | 5 |

(correction) C3: reconstruct one visible front face over y=228–237, following both flanks where seen in the reference, and connect it to the lower front without encroaching on the return (y=238–240 control). Leave the return, background and hidden side untouched. Verify continuity of both flanks, not just a lighter face; examine the junction and the whole foot. Do not copy reference pixels. F1b (1.10 nominal) and, to check occlusion order at the crossing, P3c (0.50 nominal); no score and no second correction counted for the occlusion check.

A5 remains prepared. Exclude A1, B4 and C4 due to held-out turns; A2 and B1 lack corresponding branches near the overlap; A3 and A4 lack continuous anchors; protect the central runs of B2 and C2; B3 lacks a sufficiently continuous run; C1 has no new anchor; D1 and D3 have partial gains not counted again; D2 has no new visible join; D4 conflates rim and contact; this check does not separate D5 residue from the shadow. No render and no recounting of 1001 changes.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/frente_visible_c3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/frente_visible_c3.py)

# Held-out turn check · 12:00 Madrid

No repaint. A1, B4 and C4 meet the turn limit when all sections are used to fit, but fail on turns touching held-out sections. Better position error is not enough. This approach adds no correction to the batch; A5 stays prepared. 1001 rejected, 999 previous candidate, 992 retained, 982 base, master 452 untouched; 48 comparisons.

[Summary CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/resumen_giros_999.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/limitar_giros_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/limitar_giros_999.py)

Reuse already measured sections. The model fixes value, tangent and curvature at both ends, with analytical shift bounded at 6 px and additional angular error capped at 8° on known turns. Five splits hold out every fifth section. If a secant endpoint or its center is held out, that turn is excluded from fitting constraints and evaluated separately. All three exceed the 12° warning on a held-out turn; these calculations apply no pixels and are not quality grades. F1b (1.10 nominal), no score or closed items.

- [ ] (corrección) **A1** · 3.49→0.75 px on held-out sections, but up to 22.1° more error; do not execute.
- [ ] (corrección) **A2** · still no homologous branch at the crest of the crossing.
- [ ] (corrección) **A3** · keep the partial evidence without bridging gaps.
- [ ] (corrección) **A4** · do not touch the bulge until support and exit are separated.
- [ ] (corrección) **A5** · retain the continuous tab proposal with three contrast lanes.
- [ ] (corrección) **B1** · protect the aligned run beneath A.
- [ ] (corrección) **B2** · retain the middle; no widening.
- [ ] (corrección) **B3** · do not bridge missing sections by interpolation.
- [ ] (corrección) **B4** · 2.92→1.15 px, but up to 43.5° more error on held-out turns; abandon the peak shift.
- [ ] (corrección) **C1** · protect the middle; do not extrapolate around the ends.
- [ ] (corrección) **C2** · retain middle sections within one pixel.
- [ ] (corrección) **C3** · separate the front and rear boundaries before painting; do not retry the transplant.
- [ ] (corrección) **C4** · 3.75→2.28 px, but up to 33.9° more error on held-out turns; do not execute.
- [ ] (corrección) **D1** · retain partial readings; do not repeat the same warp.
- [ ] (corrección) **D2** · protect the lower outer arc.
- [ ] (corrección) **D3** · retain partial readings; do not repeat the same warp.
- [ ] (corrección) **D4** · the upper branch nearly aligns in two pairs; do not move the lower rim.
- [ ] (corrección) **D5** · the smear still needs separating from the contact shadow.

Next: stop this family of peak shifts. Build visible faces with boundaries and tangents of their own; keep A5 and look for independent proposals at the A2/B1 crossing and C3 knot, with no hidden segments filled in. Draw only once ten distinct, supported edits are ready.

`python limitar_giros_999.py tangentes_1001.csv output` (Python 3, NumPy, SciPy).

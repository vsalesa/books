# Curved normals across seven sections · 09:00 Madrid

All 18 markers reviewed, with 124 oriented sections across seven spans. B3 adds a fifth local proposal; D4 looks continuous but follows different surfaces. No repaint with five proposals: the minimum is ten distinct changes together. 1000 rejected, 999 candidate, 992 retained, 982 base, master 452 untouched; 47 comparisons.

[Comparison plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_NORMALES_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_normales_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_normales_999.py) · [Prior preparation](PREPARACION_LOTE_PERFILES.md)

Probe the normal to a local curved guide, using three neighboring probes and 0.5 px steps. Reject oblique, weak, competing or scale-unstable peaks; 53 tonal pairs survive. A run requires a jump ≤2.25 px in each image and no rejected intervening station. Guide and peaks are not material edges or width measurements. The original at 50% and clean views distinguish branches, as in D4. F1b (1.10 nominal), P3c (0.50 nominal), no new score or closed items.

- [ ] (corrección) **A1** · 0/28. The skin fold still competes with the arc.
- [ ] (corrección) **A2** · still no homologous branch at the crest of the crossing.
- [ ] (corrección) **A3** · retain the proposed window and protect the lower tip.
- [ ] (corrección) **A4** · 12/17; −3 to −3.75 px at y340–346. Interrupted at y350/352: identify the receiver plane before extending the turn.
- [ ] (corrección) **A5** · 4/15 in two groups of opposite sign; do not join the three pieces from these points.
- [ ] (corrección) **B1** · protect the aligned run beneath A.
- [ ] (corrección) **B2** · retain the middle; no widening.
- [ ] (corrección) **B3** · 8/14. Additional proposal: fit only x1141–1145, −1 to −3 px; the other two islands do not establish continuity along the whole strap.
- [ ] (corrección) **B4** · 11/16; four pairs near +1 px and four near +3/+4 px. They are not two boundaries of the same plane.
- [ ] (corrección) **C1** · protect the middle; no new evidence for either end.
- [ ] (corrección) **C2** · retain middle sections within one pixel.
- [ ] (corrección) **C3** · 8/15. The upper branch matches (y220/222); the lower one reads +7.5…+8.5 px and crosses to the other visible side of the cord. Do not shift the whole knot.
- [ ] (corrección) **C4** · retain the proposal to change coverage around the turn without moving the knot.
- [ ] (corrección) **D1** · retain the proposal only on the edge against the background below the loose end.
- [ ] (corrección) **D2** · protect the lower outer arc.
- [ ] (corrección) **D3** · retain the proposal only on the inner face before the contact.
- [ ] (corrección) **D4** · 10/19 connected, +13.5→+6.75 px. On the plate the original follows the upper footbed and 999 follows the lower rim: different boundaries, not a displacement to apply.
- [ ] (corrección) **D5** · the smear still needs separating from the contact shadow.

Next: retain the four prior windows plus short B3; validate masks before painting. At C3 establish branch order on the clean original; at D4 separate the footbed face from the sole silhouette instead of moving the rim. Keep the minimum of ten distinct, compatible edits.

`python continuidad_normales_999.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).

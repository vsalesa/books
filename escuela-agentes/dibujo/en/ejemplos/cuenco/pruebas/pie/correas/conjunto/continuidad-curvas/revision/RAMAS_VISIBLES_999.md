# Separating visible branches · 09:30 Madrid

All 18 markers reviewed; 66 probes in six zones, 29 pairs. Three bounded proposals added (A1, B4, C3): eight accumulated, none executed here. No new drawing below ten changes. 1000 rejected, 999 candidate, 992 retained, 982 base, master 452 untouched; 47 comparisons.

[Comparison plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RAMAS_VISIBLES_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/ramas_visibles_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/ramas_visibles_999.py) · [Prior comparison](CONTINUIDAD_NORMALES_999.md)

Each branch has its own corridor on the registered grid, identical in original and 999. Take the median of three neighboring profiles and check the peak at three scales, magnitude ≥4.25 levels per pixel, rival below 80%, and drift ≤2 px. Separate branches and a 50% original overlay keep the rim highlight apart from the footbed and prevent moving the whole knot from a single peak. Corridors are hypotheses checked against the images, not physical borders or width measures. F1b (1.10 nominal), P3c (0.50 nominal), P5a (0.40 nominal); no new score or closed items.

- [ ] (corrección) **A1** · new proposal at x925–940 beneath the leather lip (4–6 px too low). Do not shift x945–950 or treat the back edge as a width measure.
- [ ] (corrección) **A2** · still no homologous branch at the crest of the crossing.
- [ ] (corrección) **A3** · retain the proposed window and protect the lower tip.
- [ ] (corrección) **A4** · separate the receiver plane at y350/352 before moving the turn.
- [ ] (corrección) **A5** · both profiles change sign near x1058–1062; no three-plane vertex is established.
- [ ] (corrección) **B1** · protect the aligned run beneath A.
- [ ] (corrección) **B2** · retain the middle; no widening.
- [ ] (corrección) **B3** · retain the short x1141–1145 proposal; do not connect the other islands.
- [ ] (corrección) **B4** · new proposal: rebuild only the upper geometric transition at x1193–1198 (+4/+5 px), leaving the near-aligned x1178–1188 run and lower rim untouched. Do not retry tonal fill.
- [ ] (corrección) **C1** · protect the middle; do not propagate shifts at either end.
- [ ] (corrección) **C2** · retain middle sections within one pixel.
- [ ] (corrección) **C3** · new proposal: restore the visible front face at y228–236. The original shows two sides at y228/232/236; 999 never gives the opposite side and the entry side reappears at y236. Preserve the rear return and do not invent a hidden segment.
- [ ] (corrección) **C4** · retain the proposal to change coverage around the turn without moving the knot.
- [ ] (corrección) **D1** · retain the proposal only on the edge against the background below the loose end.
- [ ] (corrección) **D2** · protect the lower outer arc.
- [ ] (corrección) **D3** · retain the proposal only on the inner face before the contact.
- [ ] (corrección) **D4** · the upper branch has only two reliable pairs (x1269/1274, +1 px); do not move the lower rim or retry lightening.
- [ ] (corrección) **D5** · only y274 pairs at the same x; below it the probes measure D’s shadow. Do not paint the smear from that branch.

Next: retain the eight proposals and prepare separate masks before rendering. Prioritize the A4 junction with its receiver and the three-piece A5 tip to expand the batch; if they overlap, reconcile geometry without promoting them separately. D4 does not need a global shift; do not repeat value tests.

`python ramas_visibles_999.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).

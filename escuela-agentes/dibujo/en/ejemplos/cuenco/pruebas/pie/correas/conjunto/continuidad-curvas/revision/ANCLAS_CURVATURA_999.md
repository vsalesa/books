# A1–D5 profile screen · 07:30 Madrid

252 sections, 123 same-sign peak pairs. A3 has a local displacement beside the toe; C4 changes sign along the turn. The middle B2/C2 runs are protected. No new drawing: rejected 1000 remains displayed; 999 candidate, 992 retained, 982 base, master 452 untouched. 47 comparisons.

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_CURVATURA_999.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_curvatura_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_curvatura_999.py)

Three scales (0.8/1.15/1.55 px), median of three neighboring sections; winning peak ≥4.5 levels per pixel, rival below 77%, consistent sign and position within ≤2 px across scales. Windows are hypotheses, not measurements. Yellow/cyan peaks on registered images; 50% overlay locates them. A pair does not establish physical homology or measure width. Displacements are study minus original along the section axis. F1b (1.10 nominal), no score or closed items.

- [ ] (corrección) **A1** · 0/19. Do not move: the skin fold competes with the leather arc.
- [ ] (corrección) **A2** · 6/20. Do not move: jumps from −13 to +21 px, without a common branch.
- [ ] (corrección) **A3** · 7/17. Priority: four stations at y330–351 show −3…−6 px; y354 jumps to −9. Separate skin and leather boundaries; protect the lower tip.
- [ ] (corrección) **A4** · 8/15. A recess persists at several sections; do not move the edge without separating the support.
- [ ] (corrección) **A5** · 2/11. Two peaks at −6 px, without a reliable three-plane junction.
- [ ] (corrección) **B1** · 6/9. Protect: candidates within ±1 px; not evidence of occlusion.
- [ ] (corrección) **B2** · 12/15. Protect the middle arc: eleven of twelve within ±1 px; no width change.
- [ ] (corrección) **B3** · 8/17. Check the distal turn: −2/−4 px at the last two pairs, disconnected from the run beyond the crossing.
- [ ] (corrección) **B4** · 7/14. Only a single peak is detected; do not rebuild the receiving plane from it.
- [ ] (corrección) **C1** · 10/15. Protect the middle; the signs change toward the ends.
- [ ] (corrección) **C2** · 16/22. Protect: all 16 pairs are between −1 and 0 px.
- [ ] (corrección) **C3** · 2/11. Do not interpolate: y222 aligns, y228 jumps by +10 px and may be another knot branch.
- [ ] (corrección) **C4** · 6/9. Priority: +1 near y201/204, −3/−6/−7 at y210/213/216. Separate the middle turn from the lower tip before changing coverage.
- [ ] (corrección) **D1** · 9/15. Verify where the loose end branches from leather; the outer edge does not identify which piece ends.
- [ ] (corrección) **D2** · 12/12. Protect the lower arc: 10/12 within ±1 px.
- [ ] (corrección) **D3** · 9/10. Deviation of 0 to −2 px; separate the inner edge and fold first.
- [ ] (corrección) **D4** · 2/13. Isolated peaks at +13/+9 px; not a pair of contact boundaries.
- [ ] (corrección) **D5** · 1/8. One peak does not identify the smear. Do not repeat lightening or touch the short shadow.

Next: separate and rebuild the shared A3 boundary using donor skin and the C4 turn as full pieces, in the same output as other supported edits. At B3 protect the aligned run and check distal continuity. Do not repeat B4/D4; C3 stays open until a visible branch is identified.

`python anclas_curvatura_999.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).

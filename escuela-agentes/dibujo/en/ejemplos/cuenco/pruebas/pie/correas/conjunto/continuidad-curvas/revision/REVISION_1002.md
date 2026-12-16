# Ten face corrections together 1002

Ten distinct changes in one output, 1,101 pixels from 999, no overlap. D5 reduces the shallow blur without moving its core; A5 separates the tab more clearly. C2 is too dark and C3 still lacks a continuous face. 1002 rejected; 999 previous candidate, 992 retained, 982 base, master 452 untouched. 49 comparisons.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1002_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1002_RECORTES.jpg) · [Plan CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/plan_1002.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1002.csv) · [C3 CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_c3_1002.csv) · [D5 CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_d5_1002.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1002.py)

All 18 points were reviewed before execution; the plan records scope and inclusion. **A1** adds an intervention distinct from the 1001 displacement: at x925–950, five reference stations above the lip (x925–945) had a dark wall 4–9 px from the local peak; at x930–940 the band mean was ≈103–108 in the reference and 149–165 in 999. Recover part of the dark face without moving the lip again or treating the peak as the edge. Red is relative only to 999. No second variant was repainted.

### Result by point

- [ ] (correction) **A1** · The wall gains volume; the contour still differs from the reference. Partial.
- [ ] (correction) **A2** · Excluded: the bright wedge crosses both bands and the materials are not separated.
- [ ] (correction) **A3** · The face recovers light but overshoots at x1067/y347 (142→167 versus 88); do not retain.
- [ ] (correction) **A4** · Groove is attenuated (95→115 versus 122 at y358); still check for a visible band.
- [ ] (correction) **A5** · The tab reads more clearly but remains too light in the centre (178→153 versus 85).
- [ ] (correction) **B1** · The contact darkens; it overshoots in all three probes and reads as a patch.
- [ ] (correction) **B2** · Excluded: central arc and width remain controls.
- [ ] (correction) **B3** · Excluded: homologous run is too short; preserve the flank next to B1.
- [ ] (correction) **B4** · Excluded: unmatched endpoint and failed held-out turns.
- [ ] (correction) **C1** · The ankle transition softens locally; check for a new halo.
- [ ] (correction) **C2** · The turn is too dark; at x1209 it falls from 118 to 83 versus 152. Do not retain.
- [ ] (correction) **C3** · Light increases at three points, but just 1/13 rows has enough contrast on both sides, unchanged from 999 (reference 13/13). Front not recovered.
- [ ] (correction) **C4** · Excluded: held-out turns fail, preserve the visible return.
- [ ] (correction) **D1** · Excluded: earlier partial result; no homologous anchor for the loose end.
- [ ] (correction) **D2** · Excluded: lower arc is a control and the upper join is unanchored.
- [ ] (correction) **D3** · Excluded: the skin fold cannot be separated from leather along the entire junction yet.
- [ ] (correction) **D4** · Local supporting face reads better (146→165 versus 173 at x1259), not proof of full rim alignment.
- [ ] (correction) **D5** · Reach falls from 11–13 to 6–10 px (reference 7–8), same six troughs as 999. Partial; too short at two heights.

The A5 footbed (y≥398 in its window), C3 return (x≥1241), vicinity of B3, and D5 trough/leather side (x≥1270) were preserved pixel for pixel in their check windows. C3 and D5 were measured with their diagnostic scripts; their historical output label is updated to 1002 in the CSVs. Other readings are 3 × 3 medians, not edge positions, global likeness or acceptance. Nominal rubric: F1b (1.10) for A1; L5c (0.59) for A3/A4/C1/C2/D5; P5a (0.40) for A5/D4; P3c (0.50) for B1/C3. No score updates.

**Decision:** retain local evidence, not 1002 as a base, and do not integrate. The next approach must separate C3's front geometry from tonal control and avoid darkening turn bands with a single recipe. Do not recount these ten completed attempts.

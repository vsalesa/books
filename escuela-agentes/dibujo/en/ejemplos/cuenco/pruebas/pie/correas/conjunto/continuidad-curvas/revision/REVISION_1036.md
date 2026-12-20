# Dec 20, 09:00 Madrid · Ten volume sections 1036 · 34 comparisons since 1002 was shown at 19:45 (83 since plate 953).

B2 and C2 regain local volume without shifting their edges. A1 and D5 leave light patches that do not follow the form. Not adopted: retained 992, master unchanged.

[A1–D5](PLAN_1036.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/VOLUMEN_1036_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/volumen_1036.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1036.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_volumen_1036.py)

One rendering, 1900 pixels, ten disjoint masks, 0/42 closed checks; archive 29/100. Strict exit 0, eight clear controls. B2/x1186: −3.29→−21.14 (reference −27.46); C2/y237: +1.23→−14.78 (reference −21.93). D5/y259: +1.20→+19.35, but the full-foot reading does not improve.

- (corrección) A1: ridge appears as an isolated patch.
- (corrección) A3: leather is more convex; skin untouched.
- (corrección) A5: rebound decreases, hollow still incomplete.
- (corrección) B2: valley reads better without moving the ramp.
- (corrección) B4: shoulder appears, but contact separates.
- (corrección) C1: upper plane brightens; still too uniform.
- (corrección) C2: inner valley returns without shifting cord.
- (corrección) C3: local relief rises; C4 protection intact.
- (corrección) C4: inner fold darkens without moving outline, still far at y187.
- (corrección) D5: measured convexity rises, leaving a light patch.

Next: keep B2/C2 as local evidence. Do not retry a centered D5 highlight; the skin needs a transition connected to surrounding values, not an isolated ridge.

## 20 Dec, 09:30 Madrid · Tonal continuity (no new drawing)

24 successive differences per station, median of three lines and two smoothing scales (σ 0.8 and 1.4). A new reversal requires opposing reference and candidate slopes of magnitude ≥3 levels/pixel, not present at that threshold in 992. These are neither independent samples nor width measurements.

- **A1**: 4 new reversals at σ 0.8 and 1 at σ 1.4. At x1000, y286→287, the reference rises by +4.55 while the edit goes from −2.67 to −4.20. The highlight does not continue in the direction of the face.
- **D5**: no new reversals at the threshold, but the fall starts too early and concentrates. At y259, σ 0.8, the largest fall from x1257 to x1263 is at x1259→1260 (−8.48) in 1036, versus x1261→1262 (−18.67) in the reference. At x1262→1263, 1036 falls just −1.38 against −11.19. Do not shift the brightness peak: the transition into the leather shadow is the problem, and that shadow remains protected.
- **B2/C2**: B2 adds no reversals at either scale. C2 adds one at σ 0.8 in y237, none at 1.4; both remain local clues, not acceptance.

Reproduce from scripts/ with `python diagnostico_continuidad_pos1036.py ORIGINAL RETAINED CANDIDATE OUTPUT.csv`. 992 against itself: zero new reversals. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_pos1036.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_continuidad_pos1036.py). Not a new trial; 29/100, 992 retained, master untouched.

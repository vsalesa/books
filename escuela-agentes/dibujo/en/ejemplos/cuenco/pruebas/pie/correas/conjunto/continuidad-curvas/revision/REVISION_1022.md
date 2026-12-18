# 1022 · Joins and contact planes

**Dec 18, 19:00 Madrid · Ten joins and planes 1022 · 20 comparisons since 1002 was shown at 19:45 (69 since plate 953).**

C3 recovers some relief and D5 loses some blur; C4 retains a step and D4 leaves two separate bands. Not adopted: 992 retained, master untouched.

One render, ten edits from 992, 3,899 changed pixels, seven intact control points and no overlap between significant footprints. 26/32 pixel probes improve, five stay the same and one worsens. Archive: 15/100. Point probes are not equivalent to the three-sample medians in the plan.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTACTOS_1022_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTACTOS_1022_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTACTOS_1022_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contactos_1022.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_contactos_1022.py) · [18-ID plan](TANDA_TRAS_1021.md)

- [ ] **A2 (corrección):** The inner turn reads more clearly without moving the edge.
- [ ] **A3 (corrección):** Separates skin from the lower trough, but relief is still soft.
- [ ] **A5 (corrección):** Restores alternating highlights and shadows; left end remains too bright.
- [ ] **B1 (corrección):** Brings out the front plane without moving the lip; contrast remains weak.
- [ ] **B2 (corrección):** Smooths the local middle; endpoints stay fixed.
- [ ] **B3 (corrección):** Reduces brightness in the receiving skin; join remains soft.
- [ ] **C3 (corrección):** Separates two knot planes without adding a strand.
- [ ] **C4 (corrección):** Edge improves at three probes but retains a visible step.
- [ ] **D4 (corrección):** Cloth darkens, but the old ridge does not join it and a detached band remains.
- [ ] **D5 (corrección):** Weakens the lower blur without moving leather or contact shadow.

Current nominal rubric: F1b (1.10) B2/C4; L5c (0.59) A2/C3/D5; P3c (0.50) A3/B1/B3; P5a (0.40) A5/D4. Effective weights are not calculated and scores are unchanged. Detection combines assisted sampling and visual review at two scales.

Next: measure a continuous cross-section from the sole face to the cloth at D4, without two independent patches; separate the C4 step from the shadow of the turn. Do not repeat D5 brightening without new evidence.

Command: `python lote_contactos_1022.py original.png ENCAJES_992_ESTUDIO.png salida_1022`.

## Follow-up check · 19:30 Madrid

No new drawing. Fourteen sections three pixels wide, tangential median and σ=0.8 px smoothing; identical stations in the original, 992 and 1022. Coordinates are in the registered foot crop. These sections are not normal-width measurements.

- **D4 (P5a · nominal 0.40).** At x1257, the reference drops to 83.0 at y358 and then rises by up to +22.1 per pixel on exit (y363). In 1022 the strongest later drop is −5.5 at y361: darkening the cloth did not restore the continuous trough. The early rise at y353 stays at +9.9, unchanged from 992. At x1242 the old slope at y349 even increases from +21.1 to +23.6, versus +8.7. Next test: replace the complete profile from face to cloth as one section, with anchors outside the join. Do not add a third band or move the entire contour.
- **C4 (F1b · 1.10 and L5c · 0.59 nominal).** At y229/y232 the outer rise is already aligned at x1275/x1276, but its slopes are +28.9/+37.3 versus +24.6/+23.9. At y232 the inner trough sits at x1266 (122.4), versus x1263 (66.8) in the original. Do not shift both edges together: anchor the outer exit and reconstruct the inner turn separately, without adding a parallel outline.

No edits adopted or scores changed. 992 retained, master untouched, archive 15/100. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/secciones_1022.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/secciones_1022.py). Reproduce with `python secciones_1022.py original.png ENCAJES_992_ESTUDIO.png CONTACTOS_1022_ESTUDIO.png > secciones_1022.csv`.

## Side anchors · 20:00 Madrid

No new drawing. Sixteen sections using the method above, in zones untouched by 1022. Tonal ridges serve as contrast anchors, not proof of width.

- **A4 (corrección, L5c · nominal 0.59):** at y348/352 the rise is within 1 px of the reference but is 2.5–2.8 times steeper (+46.5/+50.2 vs +18.4/+17.7). Soften only that transition without moving the arc. Do not extrapolate to y344/356, where the peaks are not like-for-like.
- **C1 (corrección, L5c · nominal 0.59):** at the distal exit x1172–1184, the trough precedes the edge in both drawings; at x1180 its minimum is aligned at y220 but measures 110.9 vs 89.0. Reconstruct the trough and soften the exit from that anchor; do not repeat the edge shift in 1021.
- **D2 (corrección, L5c · nominal 0.59):** at y290/294 the outer rise aligns at x1295, but is 9.5–9.9 levels per pixel steeper. Soften the ramp without moving the profile; do not confuse it with the D3 inner turn.
- **B4, pending:** at x1219–1228, the strongest rise shifts 8–10 px between reference and study. This does not show that the strap should move: its end still needs to be separated from the sole ridge. Not counted toward the batch.

Five edits delimited, including C4 and D4 from the previous review. Five more distinct edits and the full A1–D5 pass are needed before painting. No new scores or effective weights; 992 retained, master untouched, archive 15/100. [Section CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclas_laterales_1022.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclas_laterales_1022.py); same three arguments as the section script.

**20:30 Madrid:** [Batch after 1022: ten edits, full map reviewed](TANDA_TRAS_1022.md). No render.

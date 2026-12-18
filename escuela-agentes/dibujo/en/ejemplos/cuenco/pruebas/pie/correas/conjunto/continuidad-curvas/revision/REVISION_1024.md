# 1024 · Finishing edits without D4

**Dec 18, 23:00 Madrid · Ten finishing edits 1024 · 22 comparisons since 1002 was shown at 19:45 (71 since plate 953).**

B3 and D5 improve in crop, but A1/A3 leave marks and B2 hardens the entrance. Not adopted: 992 retained, master untouched.

One render, ten edits from 992, 1,995 changed pixels, seven intact control points and no overlap between significant footprints. 28/30 pixel probes improve. D4 is untouched across the entire control rectangle. Archive: 17/100. Point probes are not equivalent to the planning medians.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/REMATES_1024_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1024.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_remates_1024.py) · [18-ID plan](TANDA_TRAS_1023.md)

- [ ] **A1 (corrección):** Contrast improves, but the exit leaves a light seam.
- [ ] **A3 (corrección):** Relief appears, but the turn reads as a new stripe.
- [ ] **A5 (corrección):** Left plane improves; the join still lacks continuity.
- [ ] **B1 (corrección):** The front plane is clearer against the trough without shifting the lip.
- [ ] **B2 (corrección):** Distal trough returns, but x1192/y306 darkens too much.
- [ ] **B3 (corrección):** Reduces the skin highlight while preserving the trough center.
- [ ] **C2 (corrección):** Light emerges at x1229; x1225 becomes too bright.
- [ ] **C3 (corrección):** Lower channel separates in part without adding a strand.
- [ ] **D1 (corrección):** Darkens the inner plane without moving the silhouette.
- [ ] **D5 (corrección):** Reduces upper blur while preserving contact; lower reach untouched.

Current nominal rubric: F1b (1.10) B2; L5c (0.59) A3/B3/C2/C3/D1/D5; P3c (0.50) A1/B1; P5a (0.40) A5. Effective weights are not calculated and scores are unchanged. Assisted detection and visual review at two scales.

Next: check whether the old contact line and new ramp in A1 read as two surfaces. At A3, check the full turn before painting the flank again. Do not retry D4 until sole, shadow and cloth can be distinguished.

Command: `python lote_remates_1024.py original.png ENCAJES_992_ESTUDIO.png salida_1024`.

## Follow-up check · 23:30 Madrid

No new drawing. Twelve sections, two fixed bands per section, slopes in both directions. Compare position and strength of each change, not isolated pixel values. Three-sample tangential median and σ=0.8 px; slope is not a width measurement.

- **A1 (P3c · nominal 0.50).** At x1031 a weak rise appears at y297 (+10.5), near the reference y298 (+22.1), but the old edge at y304 still dominates (+37.3 versus +44.6 in 992). At x1035 the same occurs (+8.7 at y299, +49.1 at y305). If the contact is edited, replace the old edge in the same profile rather than adding a ramp. Reject it if the old ridge still dominates the central sections.
- **A3 (L5c · nominal 0.59).** At y329 the positive exit moves closer (x1064 +10.7 versus reference x1065 +31.2), but the old drop stays at x1055 (−12.0, previously −12.4), far from x1061 (−21.8). The 6 px displacement recurs at y333. This matches the visible stripe: the face was lifted without replacing the trough. Test only a paired drop-and-rise profile with fixed endpoints, not an isolated highlight.
- **B2 (F1b · nominal 1.10).** At x1192 the early drop changes from −16.7 to −20.4 at y304, versus −18.3 at y303 in the reference. The later drop improves at x1196 but does not offset the hard entrance. Keep x1188 as a control and do not extend the edit toward it.

No score or effective weight change. Keep 992; master untouched, archive 17/100. D4 remains paused. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/lectura_bordes_1024.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lectura_bordes_1024.py).

## Held-out reaches · Dec 19, 00:00 Madrid

Sixteen cuts outside the 1024 edits; 992 and 1024 match in all of them. Three-sample tangential median and σ=0.8 px. The crops were checked before interpreting a rise as an edge.

- **A4 (corrección, F1b · nominal 1.10):** in the upper reach at y331–343, the detected exit from leather to skin is 4–10 px farther left in 992. At y335 x1116/1110, at y339 x1116/1112. Rebuild only the upper curve between anchors; do not repeat the y348/352 tonal transition or move the entire strap. There is only one supported edge, not a width.
- **B4 (corrección, P5a · nominal 0.40):** at x1198 and x1202, a local rise from the trough before the sole is visible. The rise is y349 in both reference cuts and y353 in both 992 cuts. Limit the edit to the visible end of the join: near x1206 the dominant ridge jumps to the sole and no longer measures the same edge. Do not extrapolate.
- **C4 (corrección, F1b/L5c · nominal 1.10/0.59):** at y200–212, the upper profile closes too early. External offsets 992–original are +2, +1, −4, −6 px, with exit slopes +50 to +57 versus +31 to +34. The sign change rules out a uniform shift. Try one upper curve anchored at y200/204 and correct the turn toward y208/212, without repeating the lower join edit.
- **D2 (corrección, L5c · nominal 0.59):** in the lower reach y305–313 the outside exit aligns within 1 px, but rises 14–18 levels per pixel faster in 992. Soften it without moving the contour. At y317 a different edge interferes, so leave that section out.

Seven edits delimited including A1, A3 and B2 from the previous check. Three more distinct edits and the full map review are needed before rendering. D4 remains paused. No new trial, scores or effective weights: 992 retained, master untouched, archive 17/100. [Section CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reservas_1024.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/reservas_1024.py).

**Dec 19, 00:30 Madrid:** [Batch after 1024: ten edits, full map reviewed](TANDA_TRAS_1024.md). No render; D4 excluded.

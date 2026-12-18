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

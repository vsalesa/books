# 1023 · Anchored transitions

**Dec 18, 21:00 Madrid · Ten transitions 1023 · 21 comparisons since 1002 was shown at 19:45 (70 since plate 953).**

C1 and D3 regain local contrast, but D4 reads as a blotch below the heel. Not adopted: 992 retained, master untouched.

One render, ten edits from 992, 3,418 changed pixels, seven intact control points and no overlap between significant footprints. 28/32 pixel probes improve. Archive: 16/100. Point probes are not equivalent to the planning medians.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/transiciones_1023.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_transiciones_1023.py) · [18-ID plan](TANDA_TRAS_1022.md)

- [ ] **A1 (corrección):** Darker trough, still too soft in the full view.
- [ ] **A3 (corrección):** Some flank relief returns; x1071/y359 gets too bright.
- [ ] **A4 (corrección):** Softens part of the transition, but x1115/y348 moves farther from the reference.
- [ ] **A5 (corrección):** Separates contact without shortening the strap; x1085/y390 overshoots.
- [ ] **C1 (corrección):** Distal exit regains contrast without moving its edge.
- [ ] **C2 (corrección):** The trough is somewhat clearer, but still too broad.
- [ ] **C4 (corrección):** Darker interior, but the join still lacks the reference turn.
- [ ] **D2 (corrección):** Two outer probes improve; x1294/y290 gets too bright.
- [ ] **D3 (corrección):** Clearer leather trough without altering the outside edge.
- [ ] **D4 (corrección):** All four probes improve, but a rectangular shadow blotch is visible at final scale.

Current nominal rubric: F1b (1.10) C4; L5c (0.59) A3/A4/C1/C2/C4/D2/D3; P3c (0.50) A1; P5a (0.40) A5/D4. Effective weights are not calculated and scores are unchanged. Assisted detection and visual review at two scales.

D4: upper and lower anchors are not enough if the profile crosses cloth outside the contact. Pause this area until the connected sole mask can be separated from a narrower shadow with verified tangential limits. Do not repeat darkening or use 1023 as a base.

Command: `python lote_transiciones_1023.py original.png ENCAJES_992_ESTUDIO.png salida_1023`.

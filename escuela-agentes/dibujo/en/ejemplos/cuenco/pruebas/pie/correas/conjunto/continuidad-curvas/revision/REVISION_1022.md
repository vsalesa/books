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

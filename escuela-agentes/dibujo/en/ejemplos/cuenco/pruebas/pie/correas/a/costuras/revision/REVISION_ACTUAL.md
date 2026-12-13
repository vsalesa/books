# Strap A · Edge and material review checklist

**Status: OPEN · 1/7 checks verified.** Active after comparisons 497–499 from the 15:00 Madrid session. Completing a trial does not approve the strap. [Back to the board](../../../../../../TABLERO_DE_PROGRESO.md).

- [x] **Instep coverage, no regression** · **Verified**. The outline of base 452 is preserved; the script checks that skin and sole remain outside the modified area. [Comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_COSTURAS_POR_CANTO_COTEJO.jpg).
- [ ] **Toe-facing edge: thread origin and path** · **Candidate not accepted**. After row 470, holes 473 and thread arc 474 were tried; the arc is barely visible at the scale of the foot. [Evidence](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_ANCLAJES_HILO_COTEJO.jpg).
- [ ] **Outer edge: visible segments and disappearance around the turn** · **Candidate not accepted**. Trial 471 disappears when reduced. Distinguish the stitching from the edge highlight; do not fill in hidden segments.
- [ ] **Frayed fibers near the contact point** · **Candidate not accepted**. Trial 475 does not make the contact read more clearly. Leave the check open and do not strengthen the thread before correcting the leather's tonal masses.
- [ ] **Leather: broad gradient, broken highlight and wear** · **Candidates not accepted**. Trials 497–499 do not match at delivery scale. Keep 452. [Comparison details](#face-light-and-scuffing-497499).
- [ ] **Leather–sole junction without a double edge or gap** · **Pending**. Compare the cross-section and contact shadow with the fibers turned off on the control.
- [ ] **Overall readability at delivery scale** · **Pending**. Materials and stitching must read together, without touching C or advancing a trial that only works enlarged.

[Observations by edge](OBSERVACION_COSTURAS_A.md) · [Reproducible code](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_costuras_por_canto.py). The diagnosis of stitching on both edges is assisted; it is not evidence of autonomous detection.

[Comparison 473–475](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_ANCLAJES_HILO_COTEJO.jpg) · [Anchor code](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_anclajes_hilo.py).

## Turn and wear 476–478

13 Dec. 2026, 11:30 Madrid session. Control 452; comparison with the anchored original, crop, 50% blend used only for diagnosis, and view at the scale of the foot. [Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_MASAS_DESGASTE_COTEJO.jpg) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_masas_desgaste.py).

- **Outline and skin** · **Verified unchanged**. All three proposals change only the interior of A and preserve its coverage. Stitching, sole and the rest of the foot are protected.
- **Turn** · **476 rejected**. A broad transition lightens the near face but does not break up the smooth, continuous dark edge. Contact does not read better when reduced. L2d (0.67 nominal), L5c (0.59).
- **Scuffing** · **477 rejected**. The irregular clusters can just be made out when enlarged; at the scale of the foot they are too weak to distinguish changes in surface. M4a (0.50), M3b (0.80).
- **Compatibility of turn and scuffing** · **478 rejected**. Combining them softens the patch but leaves a uniform plane and does not change how it sits. L2d and M4a are not counted twice.
- **Stitching, sole and other straps** · **Pending, not edited**. The checks and evidence from the [combined control](../../../conjunto/revision/CONTROL_CORREAS.md) remain in place.

No effective weight set, no new score, and no modification to the master. The original shows small adjacent changes of plane and broken values along the edge; 452 still reads as a smooth wedge. Instead of strengthening the same mark or adding pores, try another area of the foot under the rotation rule, then return to A with an independent map of value clusters from the original.

## Face light and scuffing 497–499

**13 Dec., 15:00 Madrid session.** [50% original overlay, control and full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_LUZ_ROCE_CLAROS_COTEJO.jpg) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_luz_roce_claros.py). Run `python path/to/estudio_correa_a_luz_roce_claros.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared with `pie-correas` at `200572afcc9b255b90bd368a3217a0c1ff8c1b88`.

The RAG package confirmed control 452, 1/7 checks for A and 1/30 for the group. It retrieved the rule for separating leather reflection, thread shine and edge light; the original and control determined the visual decision. In the reference, the glints are short and break within the same relief; in 452 the face is too smooth. No thread is changed and no reference pixels are copied.

- [x] **Protected areas:** no differences outside the interior mask. Skin, sole, seams, strap paths and C intact.
- [ ] **497, turn without detail:** a wider light area appears but remains too soft and even in the full foot. L2d (0.67 nominal).
- [ ] **498, clustered wear:** small variations appear in the crop but do not read as leather wear at delivery scale. M4a (0.50 nominal).
- [ ] **499, turn, scuffs and paired microglints and shadows:** visible contrast in the foot, but the face looks polished rather than worn. M3b (0.80 nominal); do not count the same fault again under L2d.
- [ ] **Next:** test roughness at two scales and reduce the broad highlight before returning to stitching. Preserve A’s path; both seams remain pending.

Effective weights not set. Keep 452; scores and master unchanged.

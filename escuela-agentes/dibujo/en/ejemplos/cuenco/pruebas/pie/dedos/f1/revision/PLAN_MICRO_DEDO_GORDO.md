# Microstudy · the big toe next to the sandal strap

**Crop observed before editing:** original x1290–1490 / y450–569; study x966–1043 / y327–400. These are context crops, not anatomical measurements: the two illustrations use different projections. Use the neighboring toe, strap and sole edge as anchors.

| Variable | What the original shows and what fails in the study |
|---|---|
| F1 · shape | The toe arches from the instep and its tip tucks back under the top surface. The tip retains a small rounded plane, not a sphere. In the study the tip is wider, rounder and protrudes more than in the reference. |
| F2 · junction | The groove next to the neighboring toe darkens where the toes meet below and fades higher up. In the study it looks like a long curved line. Keep the neighboring toe as an anchor. |
| L2 · phalanx | The change of plane reads through a narrow halftone and short folds at the bend. Do not draw bands around the toe or extend the shadow to the instep. |
| M1/L2 · nail | The nail is small and asymmetrical, shifted toward the edge facing the neighboring toe. It has its own highlight and a short edge in shadow, not a shiny oval with a complete outline. |

**Order:** first retract and curve only this toe; compare with the previous version. Only then, on a second logical layer, add the darkness at the junction, two short phalanx marks and a slight nail contrast. Keep the strap, instep, neighboring toe and sole edge. Do not apply the same measurements to the other toes. Reuse the [visual review loop](../../../../../../../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md), F1/F2 before L2 and M1.

**Microtrial result:** shape A makes the tip look more retracted but leaves an artificial light rim next to the sole. B defines the nail better but does not fix that rim. The retouch is not adopted. For the next trial, explicitly rebuild the combined toe–sole outline instead of deforming the existing light patch; repeat the three small marks only once the shape is resolved. Do not carry this flaw over to the other toes. In A, 1,493 pixels in the area change; in B, 859 relative to A. The composite's alpha and every pixel outside the designated area remain unchanged. No layer is integrated.

Regenerate from the sepia composite pinned at `3c08de5f1df80d54031f039529b3152bcd3b2790`: `python estudio_un_dedo.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. Uses the earlier trials `estudio_nudo_y_dedos.py` and `estudio_cuerda_pie_sepia.py`.

## Paper reserves in F1 524–526

13 Dec., 20:30 Madrid session. The reference alternates tiny paper reserves and uneven graphite deposits, without a continuous white rim. Control 452 smooths that transition. The 50% overlay locates the area but does not register the outline with pixel accuracy. Only the lateral halftone was tried with mean tone held constant; proportions, nail and straps were untouched.

[Paper reserves in F1 524–526](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/imagenes/PIE_F1_SOMBRA_RESERVAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/scripts/estudio_f1_reservas_papel.py).

- [x] **Verified:** 481, 543 and 619 pixels change respectively; all pixels outside the mask are identical to the control.
- [ ] **524, rejected:** reserves imperceptible at foot scale.
- [ ] **525, rejected:** grain in the crop without flank improvement in the full foot.
- [ ] **526, rejected:** reads as bright stippling rather than paper between marks.
- [ ] **Open:** orient graphite deposits with the plane, not as an oval. Nail and support still open.

Rubric v2: M1c (0.80 nominal), distribution; M1d (0.80), grain versus staining; L2g (0.45), coherence of light through the turn, without penalizing distribution again. No effective weight calculated. F1 remains 1/4. Comparison supported by pinned FTS5, crop, overlay and full foot; QMD not needed.

Prepare the pie-correas group in an empty external directory, pinned to ad48444951c448430374dd6e0b4a3008cdb1bcdc.

    python /path/to/estudio_f1_reservas_papel.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Graphite following the turn of F1 527–529

13 Dec., 21:00 Madrid session. Control 452 was kept intact and only the lateral halftone was edited: an open strip protected next to the nail, with grain oriented tangent to equal-value lines in the study. Its mean luminance was preserved, and the original was only used as anchored 50% diagnosis, never as painting input.

[Graphite following the turn of F1 527–529](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/imagenes/PIE_F1_GRAFITO_DIRECCION_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/papel-y-grafito/scripts/estudio_f1_grafito_direccion.py).

- [x] **Verified:** 392, 431 and 449 pixels change, with no changes outside the mask.
- [ ] **527, rejected:** the short weave does not change the reading of the flank in the full foot.
- [ ] **528, rejected:** the localized highlight stretches into a scratch over a still-smooth halftone.
- [ ] **529, rejected:** elongated highlights compete with the curve and disappear when reduced.
- [ ] **Open:** rebuild the tonal transition before repeating the texture. Support and nail remain open.

Rubric v2: M1c (0.80 nominal), distribution; M1d (0.80), paper versus pigment; L2g (0.45), coherence with the plane without double-penalizing. No effective weight calculated; F1 remains 1/4. FTS5 on the pinned review; no QMD.

Prepare the pie-correas group in an empty external directory, pinned to a0f888ee2c183fb78094975dc9b594f83f3bf051.

    python /path/to/estudio_f1_grafito_direccion.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## F1 nail plate 572–574

**14 Dec., 05:00 Madrid session.** F1’s nail is a little clearer in the crop, particularly with the short edge, but still merges with a skin highlight in the full foot. No variant adopted; retain 452.

[F1 nail plate 572–574](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/imagenes/PIE_F1_PLANO_UNA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/scripts/estudio_f1_plano_una.py).

- [x] **Verified:** 197, 210 and 202 pixels changed within the mask. Toe outline, neighbor, sole and straps remain untouched.
- [ ] **572, rejected:** the plate highlight still reads as skin shine.
- [ ] **573, rejected:** the short free edge is visible in the crop but disappears when reduced.
- [ ] **574, rejected:** the flank helps in the crop, but the center still reads as a bright oval.
- [ ] **Pending:** test the nail boundary toward the neighboring toe and let the opposite edge merge into skin, keeping the central highlight lower.

Rubric v2: L2g (0.45 nominal), coherent micro-relief planes; L5c (0.59), firm, soft or lost edge. No double penalty, effective weight calculation or changes to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `3a3b80f83f3128a94666d427d4bff7ee45613166`.

    python /path/to/estudio_f1_plano_una.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Lateral edge of the F1 nail 575–577

**14 Dec., 05:30 Madrid session.** The nail’s lateral edge is clearer in the crop, but merges with the toe crease in the full foot. No variant adopted; retain 452.

[Lateral edge of the F1 nail 575–577](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/imagenes/PIE_F1_BORDE_PERDIDO_UNA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f1/una/scripts/estudio_f1_borde_perdido_una.py).

- [x] **Verified:** 155, 151 and 167 pixels changed within the inner mask. Toe outline, neighboring toe, sole and straps remain untouched.
- [ ] **575, rejected:** the interrupted edge is too faint when reduced.
- [ ] **576, rejected:** the lateral shadow and plane read in the crop, but the nail is no clearer in the full foot.
- [ ] **577, rejected:** the short dark turn reads more as a crease than as the nail boundary.
- [ ] **Pending:** keep F1 open after two hypotheses without improvement in the full foot. Do not strengthen the edge without reviewing its position relative to the nail base and side.

Rubric v2: L5c (0.59 nominal), firm, soft or lost edge; L2g (0.45), coherent micro-relief, without double penalty. Effective weights not calculated; no changes to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `e72f86e8052612d66e39c482f40e25ced196cddf`.

    python /path/to/estudio_f1_borde_perdido_una.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

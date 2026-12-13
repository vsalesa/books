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

# C2a · from the disc to the face of the rim

The original has a recognisable vertical rim: the upper plane ends in a broken highlight and the rim darkens towards the rope. In the sepia study the two merge. Test values, not the silhouette: recover the transition while keeping the disc, rope and body fixed. On the first pass the mask began too high and added a second edge. It was corrected to follow the existing rim, and the rope was protected with its own mask.

[Original/before/A/B comparison](../../../../../../../common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CUENCO_CANTO_C2A_COMPARATIVA.jpg). A, the stronger version, changes 3,650 pixels (x559–722/y208–264); the softer B changes 3,556 (x559–722/y209–264). Both preserve alpha and the rest of the scene. The rim is easier to distinguish and does not darken the rope. Its thickness still does not read: the original disc is less regular, and its front does not carry a continuous shine. **C2a stays at 2/4; do not integrate yet.** The disc outline was not scored because it was not changed.

[Script](../../../../../../../common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/prueba_canto_c2a.py). Sepia base `3c08de5f1df80d54031f039529b3152bcd3b2790`; run `python prueba_canto_c2a.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. The original is used only in the comparison sheet.

# Single A face, B overlap and Achilles skin 998

All 18 markers reviewed. A4, B1 and D5 together in one output: 2,554 pixels from 992, including 60 at D5. The 997 double rim is gone, B enters beneath A more continuously and the smear is reduced. The overlap and shadow still do not match the original. 998 candidate, not adopted; 992 retained, 982 base, master 452 untouched. 45 comparisons since plate 953.

B is composited first. A uses a continuous monotone map of the visible face that replaces the edge and overlaps B; working regions intersect at 183 discrete positions, versus zero overlapping changed pixels in 997 (not measurements of physical contact). At D5 existing skin is interpolated along the contact diagonal without lightening the whole area; x≥1271 is identical although a 3×3 control crossing x1270 changes by one level. No original pixels are transferred. Clean, red and 50% overlay comparisons. F1b (1.10 nominal), P3c (0.50), L5c (0.59); rubric at 61cc4fd. Assisted diagnosis, no new effective weight or score.

[Whole foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/JUNTA_998_PIE.jpg) · [A4/B1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/JUNTA_998_AB.jpg) · [D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/JUNTA_998_D5.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/junta_998.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_junta_d5_998.py)

- [ ] (corrección) **A1** · Not tested: partial in 994; do not repeat or import that arch into this study.
- [ ] (corrección) **A2** · Signal falls on different branches: the original crest does not correspond to the 992 boundary. Do not shift it by the y difference.
- [ ] (corrección) **A3** · Not tested: the edge cannot be separated from the band beside the skin.
- [ ] (corrección) **A4** · Partial: y342 improves from 7 to 3 px, leaving one edge in the clean view; upper y309 is still 10 px off.
- [ ] (corrección) **A5** · Not tested: contact between the three shapes remains unconfirmed.
- [ ] (corrección) **B1** · Partial: continues beneath A and x1124 goes from 3 to 2 px; the junction still looks blunt.
- [ ] (corrección) **B2** · Not tested: partial in 994; leave the edge as a control.
- [ ] (corrección) **B3** · Not tested: partial in 994; do not reopen the change in slope.
- [ ] (corrección) **B4** · Not tested: the footbed cannot be followed continuously to the tip.
- [ ] (corrección) **C1** · Partial in 996, no new change.
- [ ] (corrección) **C2** · Partial in 996, no new change.
- [ ] (corrección) **C3** · Knot branches change sign in both images. No single junction was identified.
- [ ] (corrección) **C4** · The upward branch toward the return crosses signals of opposite sign in the original and 992. Do not move the outer contour to compensate.
- [ ] (corrección) **D1** · The outer edge has signal on both sides of the 992 notch; its loose-end branch reverses sign and cannot be distinguished as a separate branch in the original. Do not interpolate that separation.
- [ ] (corrección) **D2** · Not tested: the lower arc is already within ±1 px; upper anchors are missing.
- [ ] (corrección) **D3** · Not tested: 9/10 pairs, almost all ≤2 px apart; the inner skin fold still needs to be distinguished from leather.
- [ ] (corrección) **D4** · Not tested: the footbed and contact line still do not read separately.
- [ ] (corrección) **D5** · Partial: at (1266,269), median 148→164, reference 165; a diffuse trace remains on the left without altering the strap edge.

Do not repeat the A4/B1 shift or another local lightening at D5. Keep 998 as comparison and look for junction evidence at other map points; combine independently established gains without rerunning them.


<a id="hombro-d5"></a>

## Outer shoulder of the D5 shadow · 13:30 Madrid

Clean registered crops and the 50% overlay were compared. Use three-row medians and σ=0.8 px smoothing; approximate local skin tone in each row by the median of x=1253–1259. Measure the reach toward the skin from the local trough near D at 20%, 50%, and 80% of its own depth. Omit rows whose trough falls at the search boundary, lacks recovery toward the leather, or is shallower than 24 greyscale levels. This is neither strap width nor a measurement of the physical shadow boundary. L5c (0.59 nominal), assisted evidence, no effective weight or score update.

At y=265–270, the connected 20% reach is 7–8 px in the reference and 11–13 in 999 and 1001. None of the six rows has a second detached trough on the skin that exceeds this threshold. Do not generalize the correction below: at y=272–278 the reach in 999 is already about 5 px, shorter than the reference's 7–8 px. Compare relative to each shadow core; do not copy the absolute position or reference contrast (its shadows are deeper).

(correction) **D5:** retract only the faint shoulder spilling onto the skin at y=265–270; reconstruct the skin slope between adjacent anchors and join it continuously to the attached shadow. No repeat spot brightening: protect the core and its leather pixels, the loose end, and the lower segment (control from y=272). Use relative reach as a check and inspect at foot scale for any new stripe or halo. The local difference does not justify correcting D1 or D3, or moving D.

A5/B1/C3/D5 prepared, not executed. A1/B4/C4 fail held-out turns; A2 lacks material separation; A3/A4 lack continuous anchors; protect the central runs of B2/C2; B3 lacks a long enough run; C1 lacks a new anchor; D1/D3 are not counted again; D2 lacks a visible upper join and D4 still conflates rim and contact. Only four of ten; no repaint.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombro_sombra_d5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/hombro_sombra_d5.py)

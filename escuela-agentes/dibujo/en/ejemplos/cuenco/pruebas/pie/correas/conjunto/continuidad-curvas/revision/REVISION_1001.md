# Ten corrections together 1001

Ten distinct changes in one output, 2,387 pixels from 999, no overlap. Of 26 comparable readings, 25 move closer and one stays put; the full foot shows kinks again at A1/A4, B4 and C4. Do not adopt 1001. 999 previous candidate, 992 retained, 982 base, master 452 untouched. 48 comparisons.

[Whole foot and overlay](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_PIE.jpg) · [Red crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1001_ESTUDIO.png) · [Plan](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/plan_1001.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1001.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_perfiles_1001.py)

## Review before drawing
- [ ] (corrección) **A1** · include. Lower lip at x925–940, four readings offset by 4–6 px; protect x945+.
- [ ] (corrección) **A2** · exclude. Two nonhomologous candidate paths in the upper crossing.
- [ ] (corrección) **A3** · include. Shared skin/leather edge at y330–351; four anchors, excluding the y354 jump and tip.
- [ ] (corrección) **A4** · include. Rebuild the receiver at the lower turn y356–364 without stretching the previously tested upper crest: −4/−3.75 at y356/358 and −2.5 px at y362.
- [ ] (corrección) **A5** · include. Close visible tab: original is dark at x1062–1070 at y391–394 with a light footbed at y398; study lacks the face. Use donor pixels only from A.
- [ ] (corrección) **B1** · exclude. Protect aligned entry; do not duplicate the previous adjustment.
- [ ] (corrección) **B2** · exclude. Protect middle arc; no widening.
- [ ] (corrección) **B3** · include. Fit the lower edge only at x1141–1145, without bridging the islands.
- [ ] (corrección) **B4** · include. Reposition only upper geometric contact at x1193–1198, without repeating tonal fill.
- [ ] (corrección) **C1** · exclude. Protect stable center; endpoints lack clear anchors.
- [ ] (corrección) **C2** · exclude. Retain sixteen sections within one pixel.
- [ ] (corrección) **C3** · include. Restore the visible front turn at y228–236 and protect the rear return. Donor from the same cord only.
- [ ] (corrección) **C4** · include. Correct outer turn with opposite offset signs above and below; protect the knot.
- [ ] (corrección) **D1** · include. Move only the edge against the background at y260–269; do not continue under the loose end.
- [ ] (corrección) **D2** · exclude. Retain lower arc within one pixel at ten of twelve sections.
- [ ] (corrección) **D3** · include. Move inner face at y306–318 while leaving skin, outer edge and contact outside the patch.
- [ ] (corrección) **D4** · exclude. Two upper-branch pairs are +1 px; do not move the lower rim.
- [ ] (corrección) **D5** · exclude. Lower peak belongs to attached shadow; no reliable smear mask.

## Review of the same output
- [ ] (corrección) **A1** · 1–3 px error versus 4–6; a shoulder appears at the end of the edit.
- [ ] (corrección) **A3** · All four readings move closer; the transition is still wide.
- [ ] (corrección) **A4** · Closer at y356/362; a local bulge appears before contact.
- [ ] (corrección) **A5** · Median 185→137 versus 89. Control footbed intact; tab remains soft.
- [ ] (corrección) **B3** · Two valid readings improve and x1145 has no homologous point. Entry remains flat.
- [ ] (corrección) **B4** · Errors 4/5→1/2 px; the contact shadow gets a step.
- [ ] (corrección) **C3** · Front face 104→108 versus 158, control intact; the turn remains unresolved.
- [ ] (corrección) **C4** · y210 matches, y216 is 3 px off; a kink appears at the outer edge.
- [ ] (corrección) **D1** · Four sections end within 1 px, without extending the edge into the loose end.
- [ ] (corrección) **D3** · Three sections match and one is within 1 px; that does not establish a good whole curve.

Red shows difference from 999, not proof of quality. The reference is used for measurement and comparison, not as a donor. F1b (1.10 nominal), P3c (0.50 nominal), P5a (0.40 nominal); no new score. No items closed.

Next: retain D1/D3 as evidence and review A3; do not repeat the four pushes that introduced kinks. At A5 separate tab and footbed using continuous coverage; at C3 build an entire front face rather than intensifying the same resampling. D4, D5, lengths and weave untouched.

`python lote_perfiles_1001.py original.png SELECCION_999_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy).


<a id="juntas-a3-a4"></a>

## Contrast on both sides of A3 and A4 · 14:30 Madrid

Clean registered crops and overlay were compared. Each horizontal profile is a three-row median smoothed at σ=0.7 px. A corridor bounds the local trough; compare bands 4–6 px away on both sides. A trough at the corridor boundary is marked invalid. The trough does not locate the physical edge and its position is not a target. Assisted comparison, L5c (0.59 nominal), no new effective weight or score.

- **A3:** over six inner rows from y=336 to 351, the right (leather) side recovers 35.67–72.19 greyscale levels above the trough in the reference, versus 4.69–14.87 in 999. In 1001 one search reaches the boundary (y342), and the five valid rows recover at most +13.01, with one negative. Skin and leather separate in tone in the reference even where the copy fades broadly. Do not anchor to y330 or to the previously unstable y354.
- (correction) **A3:** recover the leather face just past the junction (y=336–351), preserving the leather's own tones and continuity across both ends. Do not add a dark line, move the profile again, or drag the toe. Verify light recovery on the leather side without doubling the junction.
- **A4:** at y=358, 362 and 366, receiving-plane contrast above the trough is 19.83 / 48.41 / 17.17 in the reference, 66.61 / 81.62 / 100.00 in 999, and 66.24 / 76.90 / 100.95 in 1001. The difference remains visible at whole-foot scale; shifting the receiving plane did not remove the dark line and added a bulge.
- (correction) **A4:** integrate the excessive trough into the leather face at y=358–366 with one transition, preserving the outer edge and receiving skin. Do not shift the contour, redo the entire bend, or use the trough x as a target. Ensure the line loses weight without a new band or bulge.

A3/A4/A5/B1/C3/D4/D5 prepared, not executed. A1/B4/C4 fail the turn check or lack a new junction; A2 lacks material separation; keep B2/C2 as controls; B3 lacks a sufficient run; C1 lacks a new anchor; D1/D3 are not counted again; D2 lacks an upper join. No repaint with seven.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/juntas_a3_a4_999.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/juntas_a3_a4_999.py)

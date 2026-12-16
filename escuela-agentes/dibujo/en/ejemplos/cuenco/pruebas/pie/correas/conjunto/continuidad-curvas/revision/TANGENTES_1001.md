# Profile continuity check · 10:30 Madrid

No repaint. 185 sections yield 156 peak trios and 68 comparable turns. C4 adds up to 31.4° of turn error and B4 up to 15.2° despite better positions. 1001 remains rejected; 999 previous candidate, 992 retained, 982 base, master 452 untouched; 48 comparisons.

[Comparison plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TANGENTES_1001.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/tangentes_1001.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/tangentes_1001.py) · [Original batch](REVISION_1001.md)

Track the same tonal peak in original, 999 and 1001, at two scales without a close rival. Turn is the signed angle between two four-pixel secants, only if all nine stations are accepted; gaps are not filled. Excess is the increase in absolute angular error against the original from 999 to 1001. The 12° warning only locates regressions, not certifying homology or approving anything below it. Check the clean crop, 50% overlay and full foot. F1b (1.10 nominal), no new score or closed items.

- [ ] (corrección) **A1** · 19 comparable turns. Anchor the exit near x942: up to 11.6° additional error despite better lip position.
- [ ] (corrección) **A2** · still no homologous branch at the crest of the crossing.
- [ ] (corrección) **A3** · only one comparable turn. Retain the gain as evidence; do not approve the curve.
- [ ] (corrección) **A4** · 14 common sections with no valid nine-station sequence; the visible bulge takes precedence.
- [ ] (corrección) **A5** · partial tab contrast; do not measure a turn from a band without an established base.
- [ ] (corrección) **B1** · protect the aligned run beneath A.
- [ ] (corrección) **B2** · retain the middle; no widening.
- [ ] (corrección) **B3** · 12 common sections with no verifiable turn. Do not interpolate a join across ambiguous sections.
- [ ] (corrección) **B4** · x1191 adds 15.2° of error; adjust support and tip as a shared curve, not by retouching its shadow.
- [ ] (corrección) **C1** · protect the middle; do not extrapolate around the ends.
- [ ] (corrección) **C2** · retain middle sections within one pixel.
- [ ] (corrección) **C3** · the donor does not restore the turn; build the front loop face as one piece.
- [ ] (corrección) **C4** · y210 gains position but adds 31.4° of error; three points exceed 12°. Reject the 1001 turn.
- [ ] (corrección) **D1** · 11 comparable turns, maximum increase 9.4°; partial local gain, not a finished plane.
- [ ] (corrección) **D2** · protect the lower outer arc.
- [ ] (corrección) **D3** · 14 comparable turns, maximum increase 7.4°; retain as partial evidence before contact.
- [ ] (corrección) **D4** · the upper branch nearly aligns in two pairs; do not move the lower rim.
- [ ] (corrección) **D5** · the smear still needs separating from the contact shadow.

Next: prepare transitions that match position and tangent to intact segments on both sides of C4 and B4. Do not push the center and leave the rectangular mask to handle the end. Do not smooth the original or close detection gaps; D1/D3 are partial controls. Keep the minimum of ten distinct changes before the next render.

`python tangentes_1001.py original.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png output` (Python 3, Pillow, NumPy, SciPy; `lote_perfiles_1001.py`).

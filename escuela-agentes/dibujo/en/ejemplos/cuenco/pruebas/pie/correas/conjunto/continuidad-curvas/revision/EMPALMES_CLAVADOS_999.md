# Fixed-endpoint joins · 11:00 Madrid

No repaint. Six spans checked: three have gaps, and the other three improve in simulated position but worsen in angle. Matching the mask endpoints is not enough. None qualifies for the next batch on this recipe. 1001 rejected, 999 previous candidate, 992 retained, 982 base, master 452 untouched; 48 comparisons.

[Summary CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/resumen_empalmes_999.csv) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_clavados_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/empalmes_clavados_999.py) · [Prior check](TANGENTES_1001.md)

Reuse the 10:30 sections. The analytical fit adds a displacement with zero value, first derivative and second derivative at both ends. Two terms fit the original peaks with a curvature penalty. Positions are tested by holding out every third section; maximum angle is checked on the full fitted curve with the 10:30 12° warning. The curve is not rasterized. A missing endpoint is trimmed inward by at most three stations, never lengthened; abstain if three or more consecutive sections have no pair. F1b (1.10 nominal), no new score or closed items.

- [ ] (corrección) **A1** · simulated fit reduces held-out error 3.49→1.21 px but adds up to 26.5° of error. Do not execute.
- [ ] (corrección) **A2** · still no homologous branch at the crest of the crossing.
- [ ] (corrección) **A3** · 21 pairs; gaps of three or more sections. Do not join by interpolation.
- [ ] (corrección) **A4** · 14 pairs; no entrance/exit anchors without long gaps.
- [ ] (corrección) **A5** · the tab and support still need separating with a complete face.
- [ ] (corrección) **B1** · protect the aligned run beneath A.
- [ ] (corrección) **B2** · retain the middle; no widening.
- [ ] (corrección) **B3** · 12 pairs with a gap between x1145–1147. Do not extend the join.
- [ ] (corrección) **B4** · 2.92→2.18 px on held-out points, but up to 31.3° additional error. Do not push the center.
- [ ] (corrección) **C1** · protect the middle; do not extrapolate around the ends.
- [ ] (corrección) **C2** · retain middle sections within one pixel.
- [ ] (corrección) **C3** · the donor does not restore the turn; design a front face before trying another change.
- [ ] (corrección) **C4** · 3.76→2.93 px on held-out points, but up to 35.9° additional error. Fixed endpoints are not enough.
- [ ] (corrección) **D1** · retain partial readings; do not repeat the same warp.
- [ ] (corrección) **D2** · protect the lower outer arc.
- [ ] (corrección) **D3** · retain partial readings; do not repeat the same warp.
- [ ] (corrección) **D4** · the upper branch nearly aligns in two pairs; do not move the lower rim.
- [ ] (corrección) **D5** · the smear still needs separating from the contact shadow.

Next: constrain turns throughout the fit, not just smooth the ends. Where the plane changes or a gap remains, reconstruct the visible face using its own anchors instead of pushing peaks, beginning with A5/C3. Assemble ten distinct edits before drawing; do not repeat this fit.

`python empalmes_clavados_999.py tangentes_1001.csv output` (Python 3, NumPy).

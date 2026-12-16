# Tracked paths and three edges 996

18 markers reviewed; three corrections A4/C1/C2 together in one output, 1,065 pixels from 992, with no shortening, added weave, or changes to D5 or the knot. 996 is a separate study from 992 and does not include 995 edits. Local readings are closer, but no clear whole-foot improvement is visible. Do not adopt 996. 992 retained study, 982 base, master 452 untouched. 43 comparisons since plate 953.

Tone transitions tracked on the registered original and clean 992: 96 stations, 56 stable pairs across four smoothing and jump-penalty settings. Gaps are preserved; the points do not independently identify material or measure width. Three masks separate edge coverage from skin texture; the original contributes no pixels. Red shows changes, not gains. F1b (1.10 nominal; rubric at b897a27), assisted diagnosis, no new effective weight or score.

[Whole foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_PIE.jpg) · [Tracked paths](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAYECTORIAS_992.jpg) · [A4](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_A4.jpg) · [C1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_C1.jpg) · [C2](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/RECEPTORES_996_C2.jpg) · [CSV 992](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/trayectorias_992.csv) · [CSV 996](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/receptores_996.csv) · [Script 992](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seguir_bordes_992.py) · [Script 996](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_receptores_996.py)

- [ ] (corrección) **A1** · Not tested: partial in 994; do not repeat or import that arch into this study.
- [ ] (corrección) **A2** · Not tested: 0/20 pairs; do not mistake a texture change for the crossing crest.
- [ ] (corrección) **A3** · Not tested: the edge cannot be separated from the band beside the skin.
- [ ] (corrección) **A4** · Partial: y341 goes from 7 to 4 px against the reference transition; a dark rim remains in the turn.
- [ ] (corrección) **A5** · Not tested: contact between the three shapes remains unconfirmed.
- [ ] (corrección) **B1** · Not tested: the step overlaps the shadow beneath A.
- [ ] (corrección) **B2** · Not tested: partial in 994; leave the edge as a control.
- [ ] (corrección) **B3** · Not tested: partial in 994; do not reopen the change in slope.
- [ ] (corrección) **B4** · Not tested: the footbed cannot be followed continuously to the tip.
- [ ] (corrección) **C1** · Partial: x1146 and x1170 gain 1 px with x1158 fixed; the complete arch remains unresolved.
- [ ] (corrección) **C2** · Partial: x1202 gains 1 px, but the drop toward the knot still looks the same.
- [ ] (corrección) **C3** · Not tested: the knot hides the entry of both edges.
- [ ] (corrección) **C4** · Not tested: 995 already tested the return; do not repeat the outer mask.
- [ ] (corrección) **D1** · Not tested: the two edge series are separated by a gap at y251–257; do not connect them in paint.
- [ ] (corrección) **D2** · Not tested: the lower arc is already within ±1 px; upper anchors are missing.
- [ ] (corrección) **D3** · Not tested: 9/10 pairs, almost all ≤2 px apart; the inner skin fold still needs to be distinguished from leather.
- [ ] (corrección) **D4** · Not tested: the footbed and contact line still do not read separately.
- [ ] (corrección) **D5** · Not tested: no validated mask preserves the natural shadow.


<a id="caras-c1-c2"></a>

## Inner and outer faces at C1/C2 · 15:00 Madrid

Clean registered areas and the 50% overlay were compared. Use five-column medians, three scales (σ 0.85 / 1.3 / 1.7 px), and one window per band. Reject boundary maxima or insufficient adjacent skin/face. Compare slope as the peak divided by the step between far medians (when the step exceeds 8 levels). For the leather side compare the near median minus the far median. These are tonal transitions, not physical widths. L5c (0.59 nominal), assisted evidence, no new effective weight or score.

- **C1:** at x=1146–1164 and σ=1.3, the slope divided by the step is 0.148–0.213 in the reference and 0.215–0.260 in 999 and 1001. The middle skin in the copy lacks the tonal descent into contact observed in several reference sections. Do not turn each profile into a new edge.
- (correction) **C1:** recover the ankle turn toward C with a transition attached to the skin, interpolated between existing anchors; preserve contour, leather face, and outer light. At x=1146–1164, check that the concentrated slope falls without a halo or apparent widening. Do not extend the shadow to sectors where it is not seen.
- **C2:** at x=1203, 1206, 1209 and 1212, the band near the leather edge lies −48.5, −40.5, −50.5 and −31.5 levels below the inner band in the reference, versus −9, +6.5, +28 and +18.5 in 999 and 1001. The bulge reads flat before descending into the knot. The transition position is less reliable toward the knot as its peak weakens. Do not extrapolate to x≥1218.
- (correction) **C2:** recover the interior leather turn on the descent at x=1203–1212 and blend it into the preceding run without painting a new stripe or stretching the edge. Preserve neighbouring skin, the upper edge, and C3's entry into the knot. Inspect the turn at whole-foot scale.

A3/A4/A5/B1/C1/C2/C3/D4/D5 prepared for the same batch. Exclude A1/B4/C4 for lack of a verifiable approach after held-out turns; A2 still lacks material separation; B2 remains a control and B3 lacks a continuous run; D1/D3 are not counted again; D2 lacks an upper join. No repaint with nine.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_c1_c2_999.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_c1_c2_999.py)

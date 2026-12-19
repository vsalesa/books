# 1025 · Bounded profiles

**Dec 19, 01:00 Madrid · Ten profiles 1025 · 23 comparisons since 1002 was shown at 19:45 (72 since plate 953).**

A3 and D3 regain local relief, but C4 distorts the contour and A4 leaves a mark. Not adopted: 992 retained, master untouched.

One execution from 992, ten edits and 1,707 changed pixels. Probes: 26 closer, one unchanged and three further (not shape measures). No significant overlap, nine controls unchanged and no edit in D4. Archive: 18/100.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1025_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1025_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PERFILES_1025_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/perfiles_1025.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_perfiles_1025.py) · [Plan A1–D5](TANDA_TRAS_1024.md)

- **A1 (corrección):** Old ridge weaker, but the transition still shows.
- **A2 (corrección):** Interior fold darker; texture still lacking.
- **A3 (corrección):** Valley moved and recovered; full-scale relief still weak.
- **A4 (corrección):** Ramp closer, but the splice shows.
- **B2 (corrección):** Distal trough restored, entry unchanged.
- **B4 (corrección):** Contact more visible, not continuous.
- **C1 (corrección):** Light/shadow pair returns; localized transition.
- **C4 (corrección):** Displacement creates a bulge.
- **D2 (corrección):** Ramp softer without moving edge in measured section.
- **D3 (corrección):** Inner bend reads more clearly in crop.

At A1 x1032, the y303→304 jump falls from +56.4 to +13.4; y296→297 reaches +21.0 vs +30.2 in the original. At A3 y331, the valley slope moves to x1060–1061 but reaches −17.0 vs −37.0 at x1061→1062 in the original. C4: do not repeat a local boundary shift without aligning the join along the full arc. D4 remains on hold.

## Join comparison · Dec 19, 01:30 Madrid

No new render. [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1025.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_empalmes_1025.py)

- **C4:** At y208–212 the 1025 ridge falls at x1277 like the reference in the outer window; at y214 it returns to x1273 and at y216 to x1268. The original is still at x1277 and x1274 at those stations. Widening the window recovers the 992 ridge at y216–224 but picks up the original's inner edge at y210–212. Next design: trace both ridges separately and extend measurement until both endpoints are located; do not shift only the middle.
- **A4:** At x1111, y329→330, the original rises +33.8 and 992 barely changes (+0.2); 1025 falls −38.8. Across y332–342, the local maximum of the new ramp remains at the same x as in 992. Lowering contrast on the old edge is not enough: locate the contour across the whole entry and check its tangential slope before testing another profile.

These are luminance peaks and slopes, not physical width or quality scores. 992 retained. D4 remains on hold. Archive: 18/100.

## Two continuous boundary traces · Dec 19, 02:00 Madrid

[81 lines: header and 80 sections](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/arcos_1025.csv) · [Tracer](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seguimiento_arcos_1025.py)

- **C4:** Following the same outer ridge along the arc, reference−992 differences at y197/203/209/215/218/224/236 are −4/−1/+4/+9/+10/+6/+4 px. The error changes sign and does not close at the end of the 1025 patch. Do not patch or translate uniformly. Extend measurement below the window until a verified join, while protecting the inner ridge.
- **A4:** At y323/329/335/343/350, reference−992 differences are +13/+12/+9/+6/+1 px. Error begins before the edited window. The outer reference ridge weakens at y335–338, where an unconstrained maximum can jump onto a different structure. Do not darken the existing edge again; check physical correspondence from the entry first.

Corridor- and continuity-guided trace, not automatic segmentation or physical width. This uses 43 C4 sections and 37 A4 sections at 992 scale, with no render or score change. Next: verify anchors outside both windows and review the rest of the map before a batch of at least ten independent edits.

## Reserve zones · Dec 19, 02:30 Madrid

[30 sections, 540 samples](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reservas_pos1025.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_reservas_1025.py)

- **B1:** Proximal entry x1096–1102. At x1099 the reference is 68–69 levels lighter at y302–304; do not repeat the distal x1111 edit. Separate lip and crossing shadow before moving the y310 transition.
- **B3:** Distal face x1158–1164. At x1158/y335 the reference is 56 levels darker; at x1164/y345 it is 68 darker. Follow the oblique band rather than extending the x1147 highlight.
- **C2:** Proximal shoulder x1177–1189. At x1177/y220 the rising ridge matches in position (+35 reference, +61 retained), but lacks the prior drop (−43 reference vs −5 retained, at their minima). Isolate the pair before attempting to move the boundary.
- **D1:** Exit y259–265. At y262/x1287 the reference is 85 levels darker; at y265 the strongest rise shifts from x1287 to x1290. Bound the join above y268; protect D5 and D4.
- **A5 and C3:** Held without an edit recipe. Two ridges still cross around A5 x1095–1107. C3 changes sign at y219 versus y207–216; check for the fold return before extending a shadow.

No render. These observations do not measure width or change 992, the master or the archive count (18/100). Do not execute without ten compatible evidence-backed corrections.

[Plan tras 1025 / Plan after 1025](TANDA_TRAS_1025.md)

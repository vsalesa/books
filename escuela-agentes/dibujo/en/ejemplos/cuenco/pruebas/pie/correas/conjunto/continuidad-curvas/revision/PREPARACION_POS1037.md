# Preparing the next batch after 1037

[Numbered A1–D5 map][mapa] · [Measurements and comparison][revision]. Baseline: **992 retained**. Candidate: **1037 not adopted**. Master unchanged.

Ten new corrections with verified joins are not ready. Do not execute the well-supported areas separately or count partial gains already tested as new changes. The list separates preparation from preservation.

| ID | Next batch: candidate or excluded, with reason |
|---|---|
| A1 | Conditional: replace the old edge without adding light. Verify the longitudinal exit to the dark leather face. |
| A2 | Conditional: insertion face over y301–306; check the split. |
| A3 | Conditional: replace the fold edge over y343–353, keeping the neighbouring descent separate. |
| A4 | Conditional: rebuild the complete boundary. y339–346 is supported, y350–353 is preserved; both joins remain unsupported. |
| A5 | Not new: 1037 has a local gain. Keep the evidence, not the recipe; do not integrate blindly. |
| B1 | Not new: the earlier 1035 field was already isolated. Keep as evidence; do not count twice. |
| B2 | Not new: partial recovery of the trough in 1036 was measured. Do not repeat the depression. |
| B3 | Excluded: the false step weakened, but the join did not close. Find the actual contact boundary independently. |
| B4 | Conditional: rebuild the rise/fall pair across x1207–1215 and verify its exit toward x1217. Keep deep drop and contact separate. |
| C1 | Not new: local 1032 evidence exists. Do not repeat or accept outside the comparison. |
| C2 | Not new: 1036 improved the plane before the cord. Keep the cord and lower strip protected. |
| C3 | Conditional: restore the continuous light-dark pair over y211–217 without touching x≥1254; do not reuse the 1036 patch. |
| C4 | Conditional: restore the inner turn over y185–199; preserve the outer contour and ambiguous y207–217. |
| D1 | Not new: the 1037 local fall was measured. Do not extend it to other rows by analogy. |
| D2 | Conditional: restore the inner turn over y272–284, leaving silhouette and D3 untouched. |
| D3 | Conditional: rebuild the turn near y287–291; verify joins on both faces without projecting it toward y285. |
| D4 | Not new: 1035 local contact evidence at x1240/y348.5. Preserve the distal section; do not add a second sole. |
| D5 | Conditional: restore skin continuity over y266–270. Protect x≥1264, the cord and real shadow, including the original shadow's reach at y254–262. |

**Next checks to unlock the batch:** measure continuous evidence in A2, A3 and B3 in parallel; check both ends of B4, C3 and D5 with the original overlay. Do not infer edges unsupported at both scales. A1, A4, C4 and D3 require continuous material boundaries; a sectional profile alone does not justify rasterizing them.

When ten distinct compatible corrections are supported, apply them together once. Compare by ID and at foot scale, with original overlay and red changes relative to 992; tag executed changes `(corrección)`. No new drawing; archive 30/100.

[mapa]: ../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg
[revision]: REVISION_1037.md

## 17:30 Madrid · A2, A3 and B3 comparison

47 sections measured at two scales and inspected with a 50% overlay. Extrema were listed separately: neighbouring peaks were not assumed to be connected.

- **A2 becomes conditional.** The rise and fall can be traced over y301–306. At y304 the reference and 1037 rise already agree at x1104.5 at both scales, but at σ1.4 it is +18.37 in the reference and +3.98 in 1037. Rebuild the insertion as one continuous face instead of moving or brightening a point. Inspect the split outside that span.
- **A3 becomes conditional.** The trough at x1063.5–1064.5 and return at x1068.5–1069.5 persist over y343–353. At y345 the reference fall stays at x1064.5 at both scales, but 1037 leaves the main edge at x1060.5. Replace the edge between faces, distinguishing it from the nearby descent that is also present in the reference.
- **B3 stays excluded.** The drop near y352.5 is traceable, but it is deeper than the step at y338.5 that was being corrected. At x1158, 1037 only weakens that step (−12.69 → −9.30 at σ1.4); it does not recover the deeper fall. There is no demonstrated correspondence allowing the old step to be shifted toward the sole.

Nine conditional candidates, not nine cleared changes. No drawing edits were rasterized.

[Overlay](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/recorridos_a2_a3_b3_pos1037.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorridos_a2_a3_b3_pos1037.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/recorridos_a2_a3_b3_pos1037.py).

## 18:00 Madrid · D2: an inner plane independent of the silhouette

D2 becomes conditional, not as a silhouette shift like the earlier trials. The registered overlay shows that the almost flat inner face loses a turn. We measured 27 rows at two scales with separate windows for the inner rise, the return and the contour. At y276 and σ1.4, the original inner rise is +11.89 at x1280.5 versus −0.62 at the best position in 992, while its silhouette still has a strong jump (+22.99). The same holds at y284 (+11.25 versus +0.11). 1037 does not fix it.

Prepare an interior plane change only (y272–284, without reaching x≥1290), with both ends guided by adjacent leather. At y280 the narrow return also disappears in the original at σ1.4; do not draw a dark line to fill the gap. Keep the silhouette and y≥287, where the D3 corridor starts, outside the edit. Confirm joins before drawing.

Ten candidates identified, not ten cleared changes. Next, check joins and overlap for all ten corridors before one combined execution. No new drawing; 992 retained, archive 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/planos_d2_pos1037.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/planos_d2_pos1037.py).

## 18:30 Madrid · All ten corridors fit, but not with a uniform margin

45 corridor pairs and 80 corridor/protection combinations were checked without changing the drawing. The ten base envelopes are disjoint if D3 starts on **y287**. Starting D3 on y286 touches two pixels of D5's protected shadow.

- **D2/D3:** the nearest pixels are 3 px apart. A 1 px expansion on each side leaves no empty intervening row; expanding both by 2 px produces 22 shared pixels. Keep D2 at y≤284 and D3 at y≥287. Do not expand one toward the other to force a join.
- **A4/C3/C4/D2/D5:** only 1 px to their nearby controls. A 1 px margin touches all five controls. Taper inside each envelope; clipping a completed ramp can cause a hard seam.
- **A1/A2/A3/B4:** a 2 px lateral margin avoids these controls and the other corridors. That does not prove a continuous longitudinal join.

The geometry supports preparing one batch. At short ends, measure the permissible amplitude or place the anchors within the same face; do not extend envelopes or run partial variants. Check actual ends in all ten masks before counting a drawing study. 992 retained, archive 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/corredores_pos1037.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/verificar_corredores_pos1037.py).

## 19:00 Madrid · Ten join fields prepared, no drawing generated

The fields fit transition curvature from the registered reference, not its pixel values. A two-pixel rim of 992 remains fixed. A longitudinal slope limit is checked inside each envelope; the fitted ramp is not clipped afterward. A synthetic plane remains flat, and the ten fields respect the controls without overlapping.

All ten zones retain a nonzero signal. Nine required smaller amplitude to avoid forcing their ends. For example, A4's peak correction drops from 36.78 to 15.06 and D3's from 17.66 to 7.69; D5 needs no reduction. Core transverse slope RMS drops in all ten zones (A4: 19.56 → 15.53), but it uses the same reference as the fit: **this is not independent evidence of visual improvement** or a width measurement.

Next: apply all ten fields to 992 once without copying the reference RGB channels, then check for channel clipping, visible seams and altered controls. Overlay the original, compare by ID and at foot scale, and discard if the overall result worsens. 992 retained, archive 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_pos1037.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparar_empalmes_pos1037.py).

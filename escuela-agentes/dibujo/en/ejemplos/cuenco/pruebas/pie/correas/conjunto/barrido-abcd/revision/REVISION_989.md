# A to D profiles 989

989 is a study: all 18 points reviewed before painting, nine new corrections and one rollback in a single output (4,345 pixels vs 988). D3 and D5 preserved; 982 and master 452 unchanged. All 18 boxes still open.

[Whole foot/red](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_PIE.jpg) · [A](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_A.jpg) · [B](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_B.jpg) · [C](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_C.jpg) · [D](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/imagenes/CORREAS_989_D.jpg) · [Readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/datos/medidas_989.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/barrido-abcd/scripts/lote_curvas_989.py)

[Numbered map A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg)

## Before painting

- **A1 · test**: visible arch over toes: follow dark-to-light transition at x959–986 on the skin side; leave the foot fixed.
- **A2 · hold**: crest blends with grain; no comparable peak across three stations.
- **A3 · test**: restore continuity next to F1 at y326–351; leave the lower end alone.
- **A4 · test**: trace the visible outside turn at y337–369; preserve both joins.
- **A5 · hold**: leather end, opening and sole overlap; bright transitions jump across x1058–1078.
- **B1 · rollback**: revert only the 28 pixels rejected in 988; T-junction remains open.
- **B2 · keep**: retain the partial upper curve from 987; do not repeat the local tweak.
- **B3 · test**: trace the lower rail at x1135–1151 at the transition from shadow to skin.
- **B4 · test**: sharpen the contact turn at x1192–1207 without changing strap length; leave the contact corner fixed.
- **C1 · test**: negative upper edge is comparable at x1162–1202.
- **C2 · test**: follow lower lip at x1172–1202 in a separate mask from C1.
- **C3 · hold**: edge and return alternate at the knot; no two matching rails.
- **C4 · test**: adjust the visible return at x1263–1273, do not extend behind knot.
- **D1 · hold**: no unequivocal junction between loose end and leather.
- **D2 · test**: adjust outer arc with fixed tangents over a longer interval than 985.
- **D3 · keep**: retain the inner turn tested in 988; do not move it again.
- **D4 · hold**: peak at x1275 alternates between skin, leather and rim; isolate contact before moving the sole.
- **D5 · hold**: remaining halo requires separating skin from contact shadow; do not lighten it again.

## Result in a single output

- [ ] (corrección) **A1**. Partial: the arch moves up; the shadow separating it from the toes still needs work.
- [ ] (corrección) **A3**. Not accepted: the peak is closer, but the edge is still blurred and skin moves.
- [ ] (corrección) **A4**. Partial: the outer turn improves; the dark rim remains.
- [ ] (corrección) **B1**. Reverted 28 pixels: restored the 987 entry; the junction remains unresolved.
- [ ] (corrección) **B3**. Partial: slightly reduces the doubled edge along the diagonal; still looks flat.
- [ ] (corrección) **B4**. Not accepted: the outer bright transition moves closer, but the end still looks pasted on.
- [ ] (corrección) **C1**. Partial: the upper path improves; the knot is unresolved.
- [ ] (corrección) **C2**. Partial: the lower edge is smoother; continuity toward the knot is still missing.
- [ ] (corrección) **C4**. Not accepted: no valid reading at x1268; the return still looks too straight.
- [ ] (corrección) **D2**. Partial: smoother outer turn; at y279 error drops from 5 to 2 px and at y286 from 4 to 1 px. The upper end still needs review.

Do not repeat local warps at A3, B4 or C4. Separate the skin, leather and footbed planes and check continuity at visible junctions. Keep the full preflight for the next run.

Rubric: F1b (1.10 nominal) for curves; P3c (0.50) for junction B1; P5a (0.40) for seat B4. No new scores. CSV: candidate edge peaks, not the two boundaries needed for width; blanks indicate abstention. Reproduce with script, original and exports 987 and 988; no reference pixels copied.

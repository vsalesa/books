# Trial 1014 · Ten separate flanks on 992

**Dec 18, 03:30 Madrid · Ten separate flanks 1014 · 12 comparisons since 1002 was shown at 19:45 (61 since plate 953).** A3 and C3 gain relief in crops, but C4 and D1 leave halos and A1 does not close the arc. 1014 not adopted; 992 retained, master untouched.

[Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FLANCOS_1014_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FLANCOS_1014_RECORTES.jpg) · [Study](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/FLANCOS_1014_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/flancos_1014.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_flanques_1014.py)

[Numbered A1–D5 map](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg)

Ten changes in a single output, 2,387 pixels from 992, no overlap and all six held-out crops unchanged. Cubic luminance profiles, transport within 992 at B3/D2, and local softening at C1. No reference pixels copied. Same-scale views and 50% overlay; red marks changes from 992.

Tenth correction, **C3**: at y231/x1237 the crest reads 161 in the reference and 109 in 992; at y234/x1235, 180/110. Median of three rows at σ1.2, signs checked at σ0.85/1.65. This edit targets the lead-in to the crest at y228–235, not the exit edited in 1013. The other nine edits are justified in the [preceding review](REVISION_1013.md).

## Review of all 18 points before execution

- **A1 · Included.** Start of the contact shadow at x992–1007; preserve the exit.
- **A2 · Out.** No second matching flank; do not repeat the pasted-on shape.
- **A3 · Included.** Upper toe-side entry at y330–342, not the old y348 mask.
- **A4 · Out.** The ridge still lacks a matching receiving face.
- **A5 · Out.** No new hypothesis for the hollow; do not repeat 1013.
- **B1 · Included.** Arm of the T before the exit gradient.
- **B2 · Out.** Do not bring the partial results of 1013 forward into 992.
- **B3 · Included.** First lower join at x1136–1154, leave the x1160 branch out.
- **B4 · Out.** Receiving face reads as a different material; do not repeat a light patch.
- **C1 · Included.** Upper edge sharpness before x1172; leave the lower edge.
- **C2 · Out.** The discrepancy at x1222 does not identify the edge.
- **C3 · Included.** Crest entering the knot at y228–235, before the tested exit.
- **C4 · Included.** Missing visible outline above the return; preserve the lower return.
- **D1 · Included.** Face between the loose end and heel start at y241–252.
- **D2 · Included.** Upper outer shoulder at y263–286, no extrapolation into the closure.
- **D3 · Included.** Inner flank at y299–309, keep the second flank.
- **D4 · Out.** No matching bright rim point; do not expand into the shared plane.
- **D5 · Out.** Blur visible; slope removal did not isolate a dark trough.

## Result by point

- (correction) **A1** · The shadow is closer in level but cuts off in the middle of the arc.
- (correction) **A3** · The face lightens without repeating the dark seam; the whole flank does not connect.
- (correction) **B1** · The arm of the T is more visible, but overshoots x1111/y309.
- (correction) **B3** · First segment softer; the complete outline remains unresolved.
- (correction) **C1** · Upper edge softens only slightly; the x1156 probe worsens.
- (correction) **C3** · Crossing crest reads better in the crop.
- (correction) **C4** · No continuous leather outline; a halo forms by the return.
- (correction) **D1** · The strip darkens but forms a patch detached from the loose end.
- (correction) **D2** · All three probes improve and the shoulder curves better, but the edge is not clean enough.
- (correction) **D3** · One side of the first flank sharpens without restoring the whole profile.

Keep the C3 crest as local evidence (x1237/y231: 109.2→156.3, reference 160.5). For C4/D1, assign the surfaces and rebuild the edge with separate leather and background. Another masked luminance shift would repeat the halo. 992 retained study, 982 paint base, master 452 unchanged. Archive: 7/100.

## 18 Dec, 04:00 Madrid · The previous edge is still there

- **C4 (candidate correction):** at y215/y218, 1014 keeps an edge at x1268/x1266 (23.4/23.1 Y′/px) and adds x1277/x1276 (11.5/10.6). The reference has the dominant exit at x1277/x1275 (17.8/18.7), with only a weaker inner transition at y215. Replace the premature boundary with the leather plane up to its exit rather than adding a second strip. Hold out y212 to check the join and protect the return at y224.
- **D1 (candidate correction):** at y244, the reference has two transitions of similar strength at x1273/x1281 (16.6/16.8), but 1014 leaves the inner one dominant and a weak exit shifted to x1283 (19.0/9.7). The loss of outer-edge dominance recurs at y247–250. Rebuild the two boundaries and their planes separately, anchoring the loose end before y241 and holding out y253. Do not extend into D2.
- **A1:** the shadow in 1014 moves the minimum closer (y296 versus y295 in the reference over x998–1006), but at x1002 the exit remains at y302 while the reference shows y297 and y306. The leather exit and skin fold do not align; do not darken it further or count an edit until their continuity is identified.

Luminance profiles: median of three rows or columns, positive derivative peaks at σ1.2 with checks at σ0.85/1.65; these do not measure width. Two candidate edits based on separate material planes, no repaint. 1014 latest comparison, 992 retained, master untouched, archive 7/100.

## 18 Dec, 04:30 Madrid · Three joins bounded on both sides

- **A1 (candidate correction):** at x996, x1000 and x1004 the reference drop starts at y290, at −23.4/−23.0/−14.9 Y′/px. In 992 it starts at y296 and is much weaker (−6.6/−7.0/−6.3). The lead-in to the contact is missing, not just the dark minimum. Rebuild from that lead-in to the upper contact exit at y300–303, without following the lower rise at y305–308 as if it were the same edge: that is skin relief. Use x1012 as a nearby control, where the exit comes together.
- **A3 (candidate correction):** the groove has two continuous sides. At y334/346/352 the reference falls at x1061/1064/1064 and rises at x1066/1069/1069. In 992 the dominant fall is 3–5 px left and the rise on the correct side is only 1.0/3.5/3.2 Y′/px. Replace the leftward transition and build both sides as one continuous section rather than lightening a separate patch. Check y340 and y358 for a continuous join.
- **B1 (candidate correction):** at x1111/x1115 both exits are at y312/y313, but in 992 they are sharper (27.6/25.9 versus 15.5/16.7). The preceding fall is also weaker (−5.8/−5.6 versus −17.6/−17.8). Keep the exit in place, restore the lip before it and reduce the jump. Do not repaint the arm of the T at x1103–1107. Check x1119 before approaching B3.

Y′: median of three parallel lines and signed derivative at σ1.2, checked at σ0.85/1.65. These positions delimit transitions, not widths. Five candidates including C4/D1, none executed. 1014 latest comparison, 992 retained, master untouched, archive 7/100.

## 18 Dec, 05:00 Madrid · Four profiles without moving the rim

- **A5 (correction):** rebuild the ramp just above the rim instead of deepening the hollow with another patch. At x1064 the reference's main rise is at y396 (21.2 Y′/px); the strong rise in 992 is earlier at y390 (21.2), with only 3.4 left at y399. The early rise recurs at x1068. Rebuild the y389–398 exit while protecting the fall at y401–403.
- **B4 (correction):** the receiving face, not the strap end, shows an earlier arc in the reference. At x1196/1202 it rises at y350/349 and falls at y360/358; 992 rises at y353/352 and falls at y364/363. Replace that short section with both flanks, leaving the other sole rises alone and stopping before x1214, where the branches compete.
- **D4 (correction):** recover the upper bearing flank before the bright line of the rim. At x1252/1258/1264 the reference rises at y331/330/328 with 14.1/12.2/14.5; 992 barely rises at y330/332/331 with 2.0/3.9/3.6. Its strong rise lies lower at y345/344/340 and is a different boundary. Preserve it; do not combine both flanks in a patch or expand into the entire sole outline.
- **D5 (correction):** at y274/278 the lateral dark flank lies within 1 px, but is too diffuse (−7.8/−9.4 in 992 against −15.3/−14.2). Concentrate the transition while keeping its ends and center, rather than brightening the whole blur. Do not extend to y266 or y282, where there is no reliable correspondence. Check that the natural contact does not become a hard line.

Y′/px, signed derivative and position at σ1.2 with checks at σ0.85/1.65 on three-line profiles. These are tonal flanks, not widths. Nine candidate edits, none executed. 1014 latest comparison, 992 retained, master untouched, archive 7/100.

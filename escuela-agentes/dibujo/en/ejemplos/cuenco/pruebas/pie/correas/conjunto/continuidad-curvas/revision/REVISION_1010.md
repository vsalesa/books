# 1010 · Ten bounded joins

Dec 17, 16:00 Madrid · Ten bounded joins 1010 · 8 comparisons since 1002 was shown at 19:45 (57 since plate 953).

One output, ten distinct changes, 1617 pixels from 1009. Local face planes; B4 and D4 sample their own surfaces, and C3 moves only the low-frequency signal of its two visible faces. No reference pixels copied. Preflight: ten disjoint masks and all eight protected controls unchanged. Red is relative to 1009.

All ten selected probes improve, but A3 and C2 introduce marks and the contact remains unclear at final scale. 1010 not adopted; 992 retained, master untouched.

[A1–D5](REVISION_1009.md#review-of-all-18-points)

- (corrección) **A1** · The toe shadow reads more clearly; the full arch is not confirmed.
- (corrección) **A3** · The probe rises, but an isolated light stripe appears.
- (corrección) **A4** · Excess contrast falls; the entrance still looks patched.
- (corrección) **A5** · Part of the ramp returns without shifting the crest.
- (corrección) **B4** · The fall improves slightly; the full contact is still unclear.
- (corrección) **C2** · The slope sign returns, but a visible dark pocket remains.
- (corrección) **C3** · The path approaches the reference at the probe; the knot still does not resolve.
- (corrección) **C4** · The inner entry rises without modifying the outer rim.
- (corrección) **D4** · The distal fall returns without shifting the rim; insufficient at final scale.
- (corrección) **D5** · The diffuse shoulder is reduced; the plane still falls short before contact shadow.

The targeted Y′ probes are not a score. No checklist items close. Do not retry these joins as patches: identify complete surface boundaries before another local edit. Archive: 3/100 new trials.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1010_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1010_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1010.csv) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1010.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1010.py) · [Medición / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cotejo_1010.py)

## 16:30 Madrid · Continuous B3 and D3 tracing, no repaint

- **B3:** the lower lip shares an anchor at x1132 (y319–320). At x1140 the reference peak is 2–4 px lower and softer than 1010 at all three scales. At x1148 separation varies from 3 to 8 px with smoothing; from x1156 onward, mottling, lip and footbed transition compete. Prepare only the departure from the anchor; infer neither width nor movement of the B4 endpoint.
- **D3:** the inner branch from y294 to y314 matches within 2 px. At y322 the reference has competing branches; the inner one remains 2–4 px apart and the 1010 gradient is 5–7 luma levels/px weaker. Keep y294–314 as a control. Before correcting the transition to D4, separate contact shadow from the lip and use intermediate sections to ensure the trace does not jump to the outer branch.

Compared the 1010 PNG with the registered reference using `registered` (1009 script): Y′ 0.2126 R + 0.7152 G + 0.0722 B, Gaussian σ 0.85/1.2/1.65 px, central derivative. B3: vertical sections, y302–362, positive gradient; D3: horizontal, x1249–1292, negative. These are tonal transitions, not width measurements. No new render or master change; 992 retained, archive 3/100.

## 17:00 Madrid · Outer B2 and D2 edges

- **B2:** preserve x1132–1180 (peaks within 1 px). At x1140–1172, the 1010 edge slope exceeds the reference by 2.5–10.7 Y′ levels/px at all three scales. Prepare localized, continuous softening without edge movement, narrowing B or touching B3.
- **D2:** preserve y296–310 (within 1 px). At y260–272, the 1010 edge is 3–4 px inward; y254 matches within 1 px, so keep the D1 loose end. At y314–324, the leather edge remains 2–7 px outward; from y322 the strongest reference peak belongs to the sole. Prepare entry and return on either side of the anchor; do not extend onto the sole or touch D3/D5.

Same scales and registration. B2: negative vertical derivative at y266–326; D2: positive horizontal derivative at x1276–1309, branches traced at 3×. Transition positions, not widths. No new test; 992 retained, master unchanged, archive 3/100.

## 17:30 Madrid · Exit from beneath A and the leading C junction

- **B1:** at x1112 and x1116 the exit into skin matches within 0–1 px at all three scales. Before that exit, the reference has a dark falloff at y306/307; 1010 places it 2 px lower and much weaker (at σ1.2: 18.5/17.3 vs 5.7/5.9 Y′/px). Prepare shadow attached to the visible lip without moving the exit, touching B3 or extending it beneath A: x1092–1104 mixes occlusions. Protect x1132.
- **C1:** the lower lip is 5–6 px higher at x1140/1144 and within 2 px by x1148/1152. The upper lip near x1140 leaves the usable frame; do not use the lower transition to shift the whole strap or infer a width. Prepare only the lower junction, retaining the segment from x1152 and avoiding C2.

Same registration and scales as above; vertical cuts, B1 y293–325, C1 y176–233. Visible transitions, not widths. No new render; 992 retained, master unchanged, archive 3/100.

## 18:00 Madrid · Distal A exit and D1 loose-end separation

- **A1, distal segment (x1016–1032, outside 1010):** the transition into the toe plane is 3–7 px lower than the reference at all three scales. In the reference, the fall into shadow consistently precedes it at y289/291/292; the weaker preceding peak in 1010 does not follow that branch. Prepare one broad shadow-to-skin transition anchored to the arc, without adding a bright stripe or shifting A2. Stop before x1040, where branches compete.
- **A2:** do not shift the upper face. Across x1048–1080 the occluded plane and gradient peaks vary with scale; no new measurement fixes both strap edges.
- **D1:** across y246–250 at σ1.2 the reference retains two inner rises (x1266–67 and x1273–74) before the background edge at x1281–82. 1010 leaves one dominant ramp at x1275–77 and loses the second inner rise; σ0.85 and 1.65 confirm the split. Prepare tonal separation between loose end and leather only inside the edge. Protect y254 (D2 anchor) and do not extend into D5.

Vertical A cuts y243–308 and horizontal D cuts x1248–1295, same registration and scales as above. No width inferred. No new render; 992 retained, master unchanged, archive 3/100.

## 18:30 Madrid · Outer C4 turn and D4 support control

- **C4:** the edge against the background at y200–208 matches within 1 px. From the turn at y212 to y220, 1010 sits 4–8 px inward at all three scales. Prepare one exterior curve joined to the y200–208 anchor, not another stripe inside the knot. The falloff at x1259–1260 at y220/224 matches at σ1.2 and serves as a control, not the leather endpoint.
- **D4:** do not use the sole edge as an extension of D. At x1278/1282/1286, the reference rim has a continuous falloff at y336/333/331; in 1010 it is weak, late or not homologous. This does not justify moving the D endpoint. Keep sole-thickness reconstruction out of this batch.

Same registration and scales. C4: positive horizontal derivative at x1253–1289. D4: negative vertical derivative at y314–353. No width measurement. No new render; 992 retained, master unchanged, archive 3/100.

**Next batch:** nine candidate zones: A1, B1, B2, B3, C1, C4, D1, D2 and D3. D2 has two opposite-direction segments separated by the retained arc: y260–272 entry and y314–324 return. Count them as two edits only if their masks are disjoint, preserve the anchor and each has a separate check. Verify the D3 transition stays on the leather rather than jumping to the rim before treating it as ready. Review all A1–D5 points; do not render if fewer than ten valid edits remain.

## 19:00 Madrid · Ten-edit preflight (no render)

D3: one-pixel cuts at y314–325, all three scales. At y320–322 the inner reference branch moves x1268–69 → x1266–67; 1010 tracks x1266 → x1263–64 and loses contrast. The other reference branch is 8–10 px farther right; reject it even when stronger at y321 and σ0.85. In 1010 the inner branch is unreliable from y323 at σ1.65: stop at y322. D2b ends at y321 to avoid following the sole peak.

Inclusive upper bounds, not final paint masks. Ten independent domains, zero overlap; D2's y254/y296–310 anchors and D5 are excluded. D2a moves outward and D2b inward, with separate checks and an unchanged common anchor.

| ID | x | y |
|---|---:|---:|
| A1 | 1013–1036 | 283–307 |
| B1 | 1109–1129 | 300–318 |
| B2 | 1136–1177 | 273–298 |
| B3 | 1134–1146 | 317–331 |
| C1 | 1138–1150 | 195–216 |
| C4 | 1262–1285 | 209–223 |
| D1 | 1259–1274 | 240–253 |
| D2a | 1277–1297 | 258–276 |
| D2b | 1281–1294 | 312–321 |
| D3 | 1261–1277 | 315–322 |

### A1–D5 map review
- (corrección) **A1** · Include distal shadow-to-toe ramp, no repeat of the 1010 crop.
- **A2** · Exclude: occlusions obscure both edges.
- **A3** · Exclude: no second bright stripe without identifying its plane.
- **A4** · Exclude: patched edge does not warrant another local blot.
- **A5** · Exclude: separate the lip and rim before adjusting the recovered ridge.
- (corrección) **B1** · Include attached shadow, fixed exit.
- (corrección) **B2** · Include softer slope, fixed edge.
- (corrección) **B3** · Include departure from x1132 while the homogeneous lip can be traced.
- **B4** · Exclude: local falloff does not verify support or justify shortening.
- (corrección) **C1** · Include lower-lip junction; preserve x1152 onward.
- **C2** · Exclude: another patch will not solve the dark pocket.
- **C3** · Exclude: two local tracks cannot reconstruct the whole knot.
- (corrección) **C4** · Include exterior turn, not its inner approach.
- (corrección) **D1** · Include loose-end and leather separation inside the edge.
- (corrección) **D2** · Include opposing entry and return changes with separate domains and controls.
- (corrección) **D3** · Include inner branch through y322, not its outer neighbor.
- **D4** · Exclude: sole rim is not the leather support.
- **D5** · Exclude: preserve skin and contact while repairing the outer arc.

At render: combine all ten fields once, no pixels copied from the reference; check actual masks, anchors, each zone and whole foot before adoption. No new test yet; 992 retained, master unchanged, archive 3/100.

# 1011 · Ten contour edits 1011

Dec 17, 19:30 Madrid · Ten contour edits 1011 · 9 comparisons since 1002 was shown at 19:45 (58 since plate 953).

One render: ten distinct edits after reviewing all 18 points, 2,210 changed pixels from 1010. Disjoint masks and six intact controls. Profiles were moved from the study itself; no reference pixels were copied. Red marks changes, not improvements.

B2, B3 and the D2 arc improve at the probes. A1 develops a halo and C4 a double edge. 1011 not adopted; 992 retained, master untouched.

[A1–D5](REVISION_1010.md#1900-madrid--ten-edit-preflight-no-render)

- (corrección) **A1** · The exit moves y303→298 (reference y298), but leaves a visible bright halo.
- (corrección) **B1** · Shadow does not attach to the lip; peak y309→304 (reference y307).
- (corrección) **B2** · At x1156 slope falls 19.0→14.3 (reference 13.6) without moving the edge.
- (corrección) **B3** · At x1140, y322→325 versus y326; local improvement, not confirmation of the whole lip.
- (corrección) **C1** · Junction still kinks; y203→202 at x1144 versus y209.
- (corrección) **C4** · A soft outer band appears; the peak at y216 remains x1269 instead of x1277.
- (corrección) **D1** · Rise at x1273 increases; the x1266 branch is missing and the loose end remains merged.
- (corrección) **D2a** · At y266, x1288→1291 matches reference; still somewhat soft.
- (corrección) **D2b** · At y318, x1290→1285 matches reference; a secondary transition remains.
- (corrección) **D3** · At y321 the branch stays at x1265 versus x1267 and grows weaker.

Do not repeat these transports as patches. Next: identify which planes must be reconstructed together without forcing isolated peaks. No checklist or rubric change. Archive: 4/100 new tests.

[Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1011_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CURVAS_1011_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1011.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1011.py)

## 20:00 Madrid · Why A1 and C4 fail despite position changes

- **A1:** the position probe improves, but at x1018/1024/1027, y304 sits 20–35 Y′ levels above the reference depending on section and scale. At σ1.2 it reads 225/224/227 versus 196/201/200. The halo is not just a misplaced edge: the light plane spreads too far. Do not shift the profile again. Separate contact shadow and skin using nearby native skin values; check y299, y304 and y308 and the lateral join.
- **C4:** at y216, 1011 has two rises: x1269 (18.8) and x1277 (13.2 Y′/px at σ1.2). Reference values are 8.0 and 16.9; the 1011 ordering persists across all three scales. At y224 the new branch does not carry through: x1267 versus x1273. Do not layer another edge over the old one. Reconstruct leather coverage and background as a single join, preserve y208 as anchor and check y224 for continuity outside the old mask.

Registered cuts, Y′ and σ0.85/1.2/1.65 as in 1010. No repaint. 1011 not adopted, 992 retained, master unchanged, archive 4/100.

## 20:30 Madrid · A5 and B4 contacts: separate leather, footbed and rim

- **A5:** at x1064/1068, the footbed rim rise stays within 1–2 px of the reference (y396–398, σ1.2). Before the rim, y394 contact shadow is too light: 138/115 versus 99/87 Y′ levels. At x1072 it no longer has the same sign. Prepare only a continuous x1064–1068 contact while preserving the rim; do not extend through x1072 or mistake the sole edge for A's endpoint.
- **B4:** at x1212, y349→365 reads 160→129 in the reference versus 107→208 in 1011. At x1216 it reads 167→115 versus 131→216. The shadow that seems to close B in 1011 does not meet a footbed with the same structure as the reference; the largest gradient jumps planes. Do not shift or shorten the diagonal. First delineate the receiving plane and rim separately, with a control outside the endpoint.

Registered vertical cuts, Y′ at σ1.2; contrast checked at 3×. These are not width measurements. No repaint: 1011 not adopted, 992 retained, master unchanged, archive 4/100.

## 21:00 Madrid · Two faces of A, not two streaks

- **A3:** preserve y332–336: the main rise is within 0–1 px of the reference. At y344/348, the skin-to-shadow falloff is near x1063–64 in both, but 1011 loses relief (σ1.2: 9.9/7.8 versus 18.2/22.8 Y′/px). Both other scales show the loss. Prepare a continuous dark junction in the lower segment, not a bright stripe or a shift of the whole strap. Use y332/336 as controls and check the end before A5.
- **A4:** at y366 the main edge is within 1–2 px but rises 16.5–33.0 versus 4.0–7.0 Y′/px across scales. At y358–362 a competing branch near x1126–27 should not be joined to the edge just because it is stronger. Prepare the lower leather-to-skin transition without moving the contour or treating the second branch as the same plane.

Registered horizontal cuts, A3 x1050–1084 and A4 x1096–1134; checked at 3×. Not width readings. No repaint or rubric change; 992 retained, master unchanged, archive 4/100.

## 21:30 Madrid · Missing planes below C2, inside C3 and by D5

- **C2:** at x1210/1214, y228→234 changes from 146→112 and 129→98 in the reference to 142→142 and 125→136 in 1011 (Y′ at σ1.2). Preserve the y228 plane and rebuild the continuous lower falloff; do not revisit the upper x1202 pocket or extend this shadow into the knot.
- **C3:** highlights alone are insufficient. At y237/241, beyond the x1240 face, the x1244–1248 trough is 25–43 Y′ levels too light at σ1.2. It stays distinct from both faces across all scales. Prioritize the occlusion trough, retaining the front and its lower join; do not shift the whole knot or paint a third loop.
- **D5:** a lit skin plane is missing, not just a single blur spot. Left of the contact shadow, x1258–1262 at y273–277 sits 19–23 Y′ levels too dark at σ1.2. At x1266, y269 matches and is protected; x1270 reverses sign between y269 and y277. Prepare only the inner skin plane with a continuous fade into the untouched area; do not correct contact shadow under the same mask.

Registered reference and 1011; vertical cuts for C2 and horizontal cuts for C3/D5 at σ0.85/1.2/1.65, with the planes checked at 3×. No new test; 992 retained, master unchanged, archive 4/100.

## 22:00 Madrid · B1 and D4: correct the plane receiving the shadow

- **B1:** the 1011 lip edit leaves the receiving skin unresolved. At y316 for x1112/1116/1120, 1011 reads 218/211/189 versus reference 183/187/162 (σ1.2). The difference persists across smoothing scales. Prepare a penumbra that falls from the lip into the skin, not another dark band on the leather or a shift at the A junction. Preserve x1128–1132 and the y308–312 lip.
- **D4:** at y335 and x1254/1260/1266, the receiving footbed face is 21/11/27 levels darker (σ1.2); x1272 matches at 157 and serves as a control. Prepare continuity on that face without moving the exterior edge or chasing the large plane change near y339 toward x1272.
- **Candidate batch:** A1, A3, A4, A5, B1, C2, C3, C4, D4 and D5. Keep B4 out: the footbed rim is not the strap endpoint. Before rendering, review all 18 points, validate disjoint masks and 10 real edits, and inspect the whole foot with an overlay. A test base can preserve B2/B3 and D2 partials from 1011 without promoting it to master.

Registered vertical cuts, Y′ at σ0.85/1.2/1.65, planes inspected at 3×. No new test; 992 retained, master unchanged, archive 4/100.

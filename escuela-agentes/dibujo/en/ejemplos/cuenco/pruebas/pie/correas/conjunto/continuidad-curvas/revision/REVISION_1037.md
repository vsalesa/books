# Dec 20, 12:30 Madrid · Ten rebuilt faces 1037 · 35 comparisons since 1002 was shown at 19:45 (84 since plate 953).

A5 connects better and D1 regains local shadow. A4 leaves a halo and C4 does not move the turn. Not adopted: 992 retained, master untouched.

[A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1037_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CARAS_1037_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_1037.csv) · [Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1037.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_reconstruccion_1037.py)

Preparation: [all 18 IDs](REVISION_1036.md#20-dec-1200-madrid--plan-1037-rebuild-material-planes). One execution, 10 disjoint footprints, 1898 pixels, eight checks clear, and upper C4 outer edge protected. 0/42 checks closed; archive 30/100. At σ 1.4: A5 +1.98→+2.90 (ref +6.77), D1 −2.76→−5.27 (ref −7.39); C4 remains x1259.5 versus x1262.5. Red denotes differences from 992, not from the reference.

Nominal rubric: F1b 1.10 (A1/A3/A4/A5/C4/D3), L5c 0.59 (B3/B4/D1), P3c 0.50 (A2). Gradient-assisted comparison and visual review; neither width nor score changes, and effective weights were not estimated.

Next: stop layering ramps over the old edge, which still dominates. Keep local evidence for A5/D1; leave the D5 shadow alone.

- (corrección) A1: reduces the obsolete edge contrast but does not displace it.
- (corrección) A2: the insertion stays weak; the paired signals do not reappear.
- (corrección) A3: fold remains too faint; the old edge dominates.
- (corrección) A4: halo over the skin; the old peak remains.
- (corrección) A5: part of the oblique shoulder returns, still weak.
- (corrección) B3: reduces the false contact jump without closing the join.
- (corrección) B4: shoulder contrast improves; position unchanged.
- (corrección) C4: background fixed, inner turn remains misplaced.
- (corrección) D1: restores part of the inner fall without shifting the silhouette.
- (corrección) D3: weakens the old edge without reaching the turn.

## 20 Dec, 13:00 Madrid · How much of the transition stays at the old edge

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/masa_transicion_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/masa_transicion_pos1037.py). Three-line medians at two scales. Measure net contrast between faces and sum of the expected-sign slope in two fixed windows: old edge and target. Opposite slope between anchors flags reversals; the reference can have them too, so zero is not required. This is not a width measurement.

At σ 1.4 in central sections:
- **A4/y342:** net contrast is already comparable (992 +70.51, reference +66.56). 1037 transfers part of the rise (target +2.90→+42.04), but leaves +37.79 at the old site (reference +1.38) and increases reverse mass from 20.49 to 28.75 (reference 13.63). Replace the entire transition between faces here without boosting contrast or layering another ramp.
- **A1/x1022:** face-to-face contrast +61.15 in 992 versus +91.26 in the reference. The target reaches +17.70 versus +66.07. Do not copy the reference step with fixed endpoints: first identify adjacent darker leather, without brightening the ridge.
- **C4/y187 and D3/y289:** the old edge weakens, but little returns at the new location (target 1.46 and 2.83 versus 43.30 and 43.95). Their net contrasts are also low (51.79 and 32.57 versus 68.99 and 89.06). Before redrawing the turn, separate displacement from the missing dark-face contrast without reopening the silhouette.

Reproduce from scripts/: `python masa_transicion_pos1037.py ORIGINAL RETAINED PNG_1037 OUTPUT.csv`. No new drawing. 992 retained, 30/100.

## 20 Dec, 13:30 Madrid · A4: replace a complete profile instead of adding a ramp

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/seccion_completa_a4_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seccion_completa_a4_pos1037.py). Numeric test of six luminance sections, with no image rendered. Keep x1106 and x1126 in 992 fixed, along with incoming/outgoing slopes. Forcing monotonicity end to end fails in all six rows: the neighboring faces do not have those slopes. The alternative keeps 3 px joining collars and enforces monotonicity only in the core; it does not copy values from the reference.

- **y342, σ 1.4:** old-edge mass 37.79 (1037) → 0.79 (test profile); at the target, 42.04 → 60.30 (reference 64.92). The peak is at x1119.5; endpoints untouched.
- **y339–346:** in all five measured rows the peak matches at both scales and reverse mass falls. At **y337** the windows approach each other and the target shifts: use it as a transition zone, not as proof the old edge is gone.
- **y333–335 and y348–350:** no replacement anchors. Before rasterizing, check the longitudinal join there and keep the profile from snapping back to its old edge. Do not smooth beyond the strip.

Synthetic control: displaces the peak by 6 px without changing the exterior and rejects a target intruding on the join. Reproduce: `python seccion_completa_a4_pos1037.py ORIGINAL RETAINED PNG_1037 OUTPUT.csv`. No new drawing or confirmed visual improvement; 992 retained, 30/100.

## 20 Dec, 14:00 Madrid · Extending anchored profiles: A1, C4 and D3

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/extender_perfil_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/extender_perfil_pos1037.py). Same core and collars as A4, parameterized by axis, sign and bounds. 15 sections checked at two scales; no image created. The shared core reproduces the previous A4 CSV exactly.

- **A1**: numerical position improves in 10/12 measurements versus 1037. At x1022, 1037 left the peak at y302.5; the profile places it at y298.5 at both scales. Target mass at σ 1.4 rises from 17.70 to 45.04, still below 66.07. Protect the ridge and leather density; do not brighten to match that mass.
- **C4**: position improves in 12/12 measurements and x≥1267 remains fixed. At y187 and σ 1.4, old mass 43.37→13.27 and target 1.46→24.46 (reference 43.30). There is room to correct the inner turn without moving the silhouette, not to promise equal contrast.
- **D3**: position improves in 4/6 measurements. At y289 the peak moves from x1272.5 to x1276.5 at σ 1.4; target mass is 14.27 versus 43.95. Do not compensate with a dark line, extend toward y285 or enter D5.

Results depend on chosen anchors and windows, not independent visual tests. Longitudinal joins and receiving surfaces remain to be checked. From scripts/: `python extender_perfil_pos1037.py ORIGINAL RETAINED PNG_1037 OUTPUT.csv`. 992 retained, 30/100.

## 20 Dec, 14:30 Madrid · These profiles do not fit a short fade

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/margen_empalme_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/margen_empalme_pos1037.py). Numerical check of longitudinal ends: p95 of the section edit and p90 of the reference's longitudinal slope in the adjacent strip. Using that p90 as a design limit (not a perceptual threshold), compute a change/slope bound and a guide length for a fixed-amplitude cosine fade. Nothing was rasterized.

- **A4:** just 4 px at either end; at least 10 are needed at the start and 7 at the end under that limit (15 and 11 with cosine). Do not extend the earlier ramp or clip at y350: that creates steps.
- **A1:** 10 px available at entry, versus about 8 with cosine. The exit needs 16 and only 12 have been checked. Protect the region beyond.
- **C4:** 4 and 2 px with current anchors; cosine requires an estimated 6 at both ends. Preserve the outer silhouette; do not pull the whole turn toward the background.
- **D3:** 1 and 3 px are available, versus indicated minima of 5 and 7; do not paint the lower part in isolated pieces. Keep D5 and the rest of D protected.

Only one of eight ends meets the cosine criterion. Do not use these four profiles as patches. Next: trace a continuous material boundary from anchor to anchor (starting with A4) and rebuild the two faces together. If the real corridor offers no extra room, reduce the local intervention instead of forcing the join. Reproduce: `python margen_empalme_pos1037.py ORIGINAL RETAINED PNG_1037 OUTPUT.csv`. 992 retained, 30/100.

## 20 Dec, 15:00 Madrid · A4: locate the boundary before joining it

[Tracks on all three sheets](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/frontera_a4_pos1037.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/frontera_a4_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/seguir_frontera_a4_pos1037.py). Positive-slope tracking over 34 rows, at two scales with a jump penalty. Cyan means supported at both scales within the window; orange means unconfirmed. This is a tonal guide, not a mask or width measurement.

- **y339–346:** confirmed central span, x1118.5–1120.5 in the reference versus x1111.5–1114.5 in 992. The 1037 track barely moves; the halo did not replace the edge.
- **y350–353:** the two tracks are already 1 px apart at x1116.5 and x1115.5. Preserve this segment; do not extend the central shift into the sole.
- **y334–338 and y347–348:** the path is not supported at both scales. A regularized track alone cannot anchor the join. Above y334, the reference relief and 992 edge have not been shown to correspond. Before painting, establish which face owns each signal at these joins.

There is not enough evidence for a mask joining both ends; do not fill it from the orange line. Reproduce: `python seguir_frontera_a4_pos1037.py ORIGINAL RETAINED PNG_1037 OUTPUT_PREFIX`. No new drawing; 992 retained, 30/100.

## 20 Dec, 15:30 Madrid · D5: darkened skin is not the true shadow

[Strip overlay](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/separar_piel_sombra_d5_pos1037.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_piel_sombra_d5_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_piel_sombra_d5_pos1037.py). Medians relative to nearby skin x1249–1254, not direct matching of absolute levels. Inner skin x1255–1259, near-contact skin x1260–1263 and protected strip x1264–1272 are kept separate. The protected pixels in y255–286 are identical in 992, 1036 and 1037.

- **y254–262:** the reference fall extends into x1260–1263 (e.g. −35.11 relative to adjacent skin at y258). Do not brighten that entire span as if it were the smear. At y258, 1036 lifts the inner skin from −8.00 to +8.86 while leaving the near-contact strip at −21.58: an isolated highlight.
- **y266–270:** a useful inner skin corridor emerges. At y268, x1260–1263 sits −26.47 below neighboring skin in 992 versus +5.88 in the reference; the sharp reference fall has moved to x1269.5, inside the protected strip. At y270, near-contact skin still reads −17.97 in 992 versus −0.76 in the reference.
- **y272–276:** the inner deficit decreases and the shadow remains shifted toward leather. Do not turn the previous difference into a uniform vertical streak.

Next for D5: reduce only the broad skin dip at y266–270 using the adjacent plane, join diagonally, and leave x≥1264, the cord and contact core untouched. The join remains to be verified; no edit applied. Reproduce: `python separar_piel_sombra_d5_pos1037.py ORIGINAL RETAINED PNG_1036 PNG_1037 OUTPUT_PREFIX`. No new drawing; 992 retained, 30/100.

### B4: the raised shoulder does not turn as a continuous pair

21 sections, three-column medians and two scales. At x1207, 1037 puts the fall at y354.5 at both scales, matching the reference location but not its contrast. At x1211 the rise remains 3–4 px too high and the fall 6 px too high at both scales. At x1215 the reference still falls at y351.5; 1037 shows no fall (the best candidate even has a positive slope). Brightening the ridge or moving the fall toward the sole would not solve this.

Next B4: reconstruct the rise and fall as a paired profile over x1207–1215 and check continuity toward x1217; measure the deep fall separately. Peak spacing is tonal, not strap width. No new drawing; 992 retained, archive 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/hombro_b4_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/hombro_b4_pos1037.py).

### C3: the light return disappears after y213

Nine sections measured at two scales and checked against the registered crop. At y213, 1036 recovers a light-dark pair but puts both transitions 2 px left of the reference at both scales. At y215 none of the studies retains a positive rise in the x1244.5–1248.5 window; the reference rises at x1248.5 and falls at x1252.5. At y217 a pair returns in the studies but is also shifted left. The local gain in 1036 does not justify reusing the whole patch.

Next C3: form the rise and its fall as one continuous relief from y211 to y217, staying at x<1254. Check the join without changing the adjacent outer edge. No new drawing; 992 retained, archive 30/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/relieve_c3_pos1037.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/relieve_c3_pos1037.py).

# Ten separated-material corrections 1007

**Dec 17, 05:30 Madrid · Ten separated-material corrections 1007 · 5 comparisons since 1002 shown at 19:45 (54 since plate 953).** 3725 px vs 999. B1, B4 and C3 recover contrast in crops; C4 holds its curve. A2 still looks pasted on, so the study is not adopted. 992 retained, master untouched.

[![1007](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DONANTES_1007_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1006.md#seis-transiciones-de-material) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1007.csv) · [Paleta / Palette](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/paleta_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_donantes_1007.py) · [Gradientes / Gradients](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/gradientes_material_1007.csv) · [Sondas / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_fijo_1007.csv)

**Method.** One saved output after checking all 18 markers. Explicit samples from each material were separated by contact curves. Only partial geometry from 1006 was carried into A3/A5/B4/C4; that carryover was not counted as a change. Red compares against 999; 1006 is a technical comparison, not adopted. D5, sole rim outside the receivers, lengths and weave were held fixed. No reference pixels were copied as pigment.

- (corrección) **A2:** recovers part of the drop at x1045/y243 (−2.53→−7.34; reference −15.68), but the arc still looks like leather pasted onto the cloth in the whole foot. Failed.
- (corrección) **A3:** skin-to-leather edge at x1064/y347 drops −10.56 versus −5.59 previously (reference −24.55). Relief improves but the end remains stiff.
- (corrección) **A4:** the y367 step decreases from above +77 in 1006 to +39.88 (reference +8.81, σ1). The rim still stands out. Partial.
- (corrección) **A5:** at x1069 the tab exits at +43.64 versus +77.51 in the reference, with y≥398 untouched. Partial.
- (corrección) **B1:** face to shadow at x1123 goes +14.04→+29.73 (reference +40.53). Better in crop, not yet equivalent in the whole crossing.
- (corrección) **B4:** at x1213 the rise goes from about zero to +47.76 (reference +75.20), while the x1206 control holds. The exit still has to blend with the footbed plane.
- (corrección) **C2:** at x1210 the lip regains the right sign (−8.99 versus −37.25 in the reference), but loses strength toward the exit. Partial.
- (corrección) **C3:** front to shadow at y247 recovers +48.89 (1006 +5.83; reference +47.64). Relief returns, but the complete turn is still open.
- (corrección) **C4:** at y215 the span falls from above +127 in 1006 probes to +76.02 (reference +76.50, σ1). The curve barely moves: four of six peaks hold, and the other two move 1 px. Partial evidence, not integrated.
- (corrección) **D4:** at x1264 the rise onto the seat reaches +29.26 (reference +62.79); the seat still looks too smooth. Partial.

**Do not adopt the plate.** The dominant failure remains A2; its edge cannot read as a separate cutout against the arc over the instep. Next, check registration and anchors across the full A shape separately from its shadows before repainting. Do not repeat the same fill. Keep B1/B4/C3/C4 as partial evidence. Scores and master are unchanged.

## Full A registration

**17 dic. / Dec 17 · 06:00 Madrid.**

The pasted-looking A2 crest might reflect global registration or incorrectly assigned shapes. To distinguish these, I compared 999 and 1007 with the registered reference without moving any image. Ten 21×21 px windows: four controls outside A, a held-out toe pad, and five regions spanning A from the toes to the seat. I compared band-pass tonal patterns with normalized correlation and integer shifts of ±10 px. A probe was accepted only with correlation ≥0.55, margin ≥0.10 over the best peak at least 4 px away, and no contact with the search limit.

- **Registration:** 0/4 external controls accepted in either study. The held-out toe pad reaches 0.813 but has a margin of just 0.017. No evidence supports shifting A (nor does this prove the existing registration is exact).
- **A2:** the crest peaks at 0.361 in 999 and 0.367 in 1007, both at the search limit. The new lobe does not identify an edge; do not use it as an anchor.
- **A3 and seat:** A3's fixed local score rises from 0.092 to 0.663, but the free maximum is ambiguous. Only the seat passes in both studies, with different shifts (−7, −6 and +3, −2 px). Its window includes the sole, so those shifts are not leather displacement.

Next: trace visible skin–leather and cloth–background contacts as separate guides. Confirm edges by continuity with the neighboring section rather than an isolated tonal peak. A2, A3 and A5 remain open; no changes supported by this measurement and no new drawing. 1007 rejected, 992 retained, master untouched. No weights or scores change.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/registro_a_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/registrar_a_1007.py)

Reproduce from any directory with Python, Pillow, NumPy and SciPy:

```sh
python registrar_a_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > registro_a_1007.csv
```

## Visible A1 contact

**06:30 Madrid.**

Where A passes over the toes, there is a visible dark leather-to-skin contact distinct from A2's upper turn against the cloth. Without forcing a shift of A, I sampled eight stations across that contact, using three columns per station (−2/0/+2 px) and two scales (σ1 and 1.8). Reject a rising peak below 2.8 levels/px, or with a competitor ≥4 px away and at least 80% as strong. A station needs 5 of 6 probes and a spread ≤4 px. The vertical reading describes where the visible tonal transition sits, not width or perpendicular displacement.

- x950 and x960: preserve the start (313/307 in both studies versus 312/307).
- x970–980: the transition is lower (306.5/304 versus 303/302). This is one continuity candidate, not two changes. Verify its join to the shadow under the leather before finalizing a guide.
- x990–1000: ambiguous reference (3/6 at x990; 8 px spread at x1000). Do not interpolate or paint leather over that skin.
- x1010–1020: transitions sit at 301.5/302 versus 300.5/298.5. The second stretch changes slope on entry to the turn; verify the visible branch before grouping it with A1. Do not count another change.
- A2 does not inherit these anchors: its crest meets cloth, skin, and background, not the toe pad defining this series. Do not repaint the lobe or extrapolate A1's contact to that crest.

**Status:** A1 is a candidate to refine and confirm, not executed. Criteria F1b (1.10 nominal) and P3c (0.50 nominal), no double-counting; score unchanged. 1007 not adopted, 992 retained, master untouched. Next: verify a visible join between A1 and A3 or leave them separate where occluded, and check the remaining IDs before painting.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorrido_a1_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/recorrido_a1_1007.py)

```sh
python recorrido_a1_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > recorrido_a1_1007.csv
```

## Join between A1 and A3

**07:00 Madrid.**

Nine fixed normals turn from vertical to horizontal (skin toward leather), with three tangential offsets (−2/0/+2) and two scales (σ1/1.8). The initial tonal drop and a rise 2–11 px later are detected separately, with the same strength, uniqueness, and spread filters as before. The distance between two responses is not strap width.

- **A1, start of the turn:** at x1028/y301 the drop changes from −2.5 to +3 px between study and original, and the return is 4 versus 7 px away. x1036 confirms a 5 px offset of the first transition. This supports the A1 candidate without adding another change.
- **No bridge:** x1043, x1050, and x1055 do not yield a stable pair in the original. Shadow continuity does not justify drawing a leather line there. Do not join A1 and A3 by interpolation.
- **A3, inner turn:** at y331/339/347, 1007's first transition is +0.5/+1/−1 px from the original (999: −5.5/−3/−4), but neither study has a reliable return on any of the three normals. The original does, at 4.5/6/5 px. Prepare **(correction) A3**, recover the return's relief without shifting the first drop, enlarging the patch into the unmeasurable stretch, or darkening the entire skin area. Reuse 1007 as local evidence, never as an approved base.

A1 and A3 are two distinct interventions in preparation; ten have not been validated and no drawing was made. F1b (1.10 nominal), L5c (0.59), and P3c (0.50), no double-counting, score unchanged. 1007 rejected, 992 retained, master untouched. Next: use the same edge/shadow separation at an independent B or D join before accumulating more A changes.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bisagra_a_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/bisagra_a_1007.py)

```sh
python bisagra_a_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > bisagra_a_1007.csv
```

## B1 contact and D4 seat

**07:30 Madrid.**

I measured position and tonal rise separately on five normals for B1 and five for D4. Each normal uses three tangential offsets (−2/0/+2) at two scales (σ1/1.8). Weak peaks (<2.8 levels/px) and ambiguous peaks (competitor ≥4 px away with ≥80% of its strength) are rejected. At least 5 of 6 probes and ≤4 px spread are required. Rise uses samples ±3 px from the peak; it is not strap width or the full face contrast.

- **B1:** the only common stable point, x1116/y309, stays at +5 px along the normal in all three images. The rise increases to 94.70 in 1007 versus 89.67 in 999 and 80.02 in the original. Preserve position and do not increase contrast here; the new peak at x1132 has no accepted counterpart. Do not count B1 in the next group without another anchor.
- **(correction) D4:** 1007 recovers five stable positions within 1 px of the original (999 has one of five). Rise there is 15.48–28.13 versus 39.96–70.88 in the original. Prepare to recover that light transition without moving the sole edge or extending the ramp onto D5. The bright distal plateau in 1007/999 does not justify lightening the full platform. Local evidence only: the full study remains rejected.

**Preparation:** A1, A3, and D4 are three distinct corrections; there are not yet ten verified for drawing. Rubric L5c (0.59 nominal), P3c (0.50), and P5a (0.40), no double-counting, score unchanged. 992 retained, master untouched. Next: check the B4 seat and C3 front face with neighboring controls protected. The initial archive stays closed at 1007: this diagnostic adds no trial.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_contactos_b1_d4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_contactos_b1_d4.py)

```sh
python separar_contactos_b1_d4.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > separar_contactos_b1_d4.csv
```

## B4 exit and C3 front face

**08:00 Madrid.**

Twelve fixed normals, six per zone. The same tangential offsets, scales, and filters as B1/D4 separate position, contrast rise at ±3 px, and neighboring plateaus. A window without a stable transition is left blank; the probe is not adjusted to obtain a result.

- **(correction) B4:** at x1193–1213, 1007 keeps five positions within 2 px of the reference (999: 2.5 to 5 px off at the three comparable stations; two others unstable). 1007 still lacks 13.7 to 29.4 levels of rise on those same normals, depending on station. Keep its path as a geometric guide and rebuild only the tonal transition onto the footbed in a new preparation, without lengthening the strap or lightening the full face. Protect x1218: no distal anchor in the reference.
- **C3:** 1007’s jump at y247 came from one fixed section, not a trajectory. In these normals 1007 has no stable station. In 999, y252–255 peaks are +1/+2.5 against −3/−3 in the reference; the first transition is 4 to 5.5 px toward the light side. Do not fill or extend y247: the reference does not resolve the same branch at y246–249. Distinguish the lower turn from the center face before approving any correction.

**Preparation:** four distinct changes under diagnosis (A1, A3, B4, D4). No repaint and no trial added to the archive counter since 1007. C3 remains open, no whole-foot improvement credited; 992 retained, master untouched. Rubric F1b (1.10 nominal), L5c (0.59), P3c (0.50), and P5a (0.40), no double-counting, score unchanged. Next: identify the part of C3 that does not share the knot branch, and check C2 and the D5 blur separately.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_contactos_b4_c3.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_contactos_b4_c3.py)

```sh
python separar_contactos_b4_c3.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > separar_contactos_b4_c3.csv
```

## C2 lip and D5 blur flank

**08:30 Madrid.**

I measured luminance differences between neighboring samples using three-pixel crosswise medians, both raw and at σ1.15. I compared the registered original, 999, 1005, and 1007. Red is not an edge, and these differences are not width measurements.

- **(correction) C2:** the original drops from y229 to y233 all across x1206–1214 (−20.98/−36.72/−41.81/−37.51/−16.01 at σ1.15). That whole band rises in 999. In 1007, x1210–1212 regains a little of the drop, but x1206–1208 still rises. Bound the lip to x1206–1214 and preserve its ends: x1202 should still rise and x1216 should be almost flat. The neighboring control from y221 to y225 does not show the same signal. Do not add another dark patch or extend into C3.
- **(correction) D5:** separate the skin haze from the contact shadow attached to D without changing the contour. At y273–275, the x1262−x1254 difference rises in the original (+8.09/+6.79/+3.15 smoothed) and falls in 999/1007 (−4.61/−4.12/−4.53). 1005 restores the sign (+1.67/+4.78/+3.63) without changing the raw independent control x1270−x1266. Use this only as evidence for rebuilding the skin plane at y273–275; protect x≥1267, y≤272, and the exit at y≥277. At y276, the original no longer rises. Do not remove the whole halo again or touch D3.

**Preparation:** six distinct corrections (A1, A3, B4, C2, D4, and D5), not yet executed. Rubric C2 L5c/P3c; D5 L5c/P5a (nominal 0.59/0.50/0.40, no double-counting of one defect), score unchanged. C3 still needs a verifiable branch. No increase to the archive counter; 992 retained, master untouched. Next: document the A4/A5 termination against the rim and check C3 and C4's outer turn without disturbing verified curves.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/labio_y_borron_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/labio_y_borron_1007.py)

```sh
python labio_y_borron_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png SUPERFICIES_1005_ESTUDIO.png DONANTES_1007_ESTUDIO.png > labio_y_borron_1007.csv
```

## A4 rim and A5 seat

**09:00 Madrid.**

I sampled twelve heights in A4 and eight sections in A5, raw and at σ1.15, using medians in fixed bands. Each primary reading has a neighboring reading and a protected control. For A4 the bands are x1107–1110, 1114–1117, 1120–1124, and 1126–1129. For A5 they are y382–384, 388–390, 391–393, 398–400, and 401–403. These are tonal differences, not width measurements.

- **(correction) A4:** reduce only the lower rim at y366–372. In the original the primary reading goes from +20.98 to −19.12; 1007 stays between +60.96 and +74.67. At y354–362 the original needs more contrast than 1007 instead, so do not smooth the whole of A4 or move the contour. Recover the leather transition in the adjacent receiving plane without copying or painting over x1126–1129.
- **(correction) A5:** recover separation between the tab and the footbed at x1068–1070. Rise from y391–393 to y398–400 is +88.69/+90.79 in the reference, −15.12/−26.85 in 999, and +45.04/+42.18 in 1007. Prepare the leather side (y<398), protecting the sole band: y401–403 versus y398–400 stays close to the original at those two stations. Do not extrapolate to x1072–1076, where the sole control changes or the reading drops.

**Preparation:** eight distinct corrections (A1, A3, A4, A5, B4, C2, D4, and D5). No repaint or archive counter change. Rubric A4 L5c/P3c; A5 P5a/L5c (nominal 0.59/0.50/0.40, no double-counting). 1007 rejected, 992 retained, master and score untouched. Next: resolve C3 and C4 only with continuous anchors, or find other independent changes, and review all 18 IDs before drawing.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_a4_a5_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/remates_a4_a5_1007.py)

```sh
python remates_a4_a5_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > remates_a4_a5_1007.csv
```

## C3 crest and inner C4 turn

**09:30 Madrid.**

I measured luminance bands and inspected the shapes in the registered original, 999, and 1007. Three-pixel medians are read raw and at σ1.15. Each face is compared with its flank without treating the flank as a material boundary.

- **(correction) C3:** 1007’s y247 peak belongs to the hanging end, not the knot crest. The missing face is at x1236–1240/y229–235. Against the x1243–1246 flank, the original reads +18.10 to +35.81 (smoothed), whereas 999 and 1007 have the opposite sign at every one of the four stations. At y229/231, the left flank also supports the crest, +81.00/+55.92 versus +3.83/+7.33 in 1007. Rebuild that relief using both flanks without copying reference pixels. Protect y≥238 and the loose end’s branch; do not extend the previous patch.
- **(correction) C4:** the inner turn spreads the light rise over y214–216→220–222 and y220–222→225–227. At x1264/1266 the reference gives +17.79/+36.23 and +16.10/+19.97; 1007 moves the rise earlier (+45.22/+6.78 and +38.87/+13.55). Redistribute the rise across the inner face; do not repeat the y215 outer-edge treatment. Lock the edge at x≥1273 and check the later change at y232–234. Do not apply a uniform gradient through x1268: the reference stops rising there.

**Combined plan:** ten distinct changes before painting. Keep the existing A1–D5 map. Before drawing, verify that none of the masks crosses another region's face, shadow, or control; if one fails, do not draw under the minimum of ten. No change to the archive counter. Rubric F1b (1.10 nominal), L5c (0.59), and P3c (0.50); probe results do not raise the score. 992 retained, 1007 rejected, master untouched.

### Review of all 18 points

- (correction) **A1:** Yes: correct the short contact at x970–980; do not connect ambiguous branches.
- **A2:** No: the lobe in 1007 has no corresponding edge.
- (correction) **A3:** Yes: recover the shadow return at y331–347, preserving the edge.
- (correction) **A4:** Yes: soften just the lower termination at y366–372.
- (correction) **A5:** Yes: separate the tab from the footbed at x1068–1070; protect the sole.
- **B1:** No: x1116 already aligns; there is no second anchor.
- **B2:** No: preserve the comparable width and arc.
- **B3:** No: the exit is hidden in the reference; do not extend the diagonal.
- (correction) **B4:** Yes: restore contrast along x1193–1213; protect the endpoint.
- **C1:** No: the root cannot be separated from its neighboring plane.
- (correction) **C2:** Yes: recover the lip drop at x1206–1214.
- (correction) **C3:** Yes: rebuild the upper relief at x1236–1240/y229–235 without touching the loose end.
- (correction) **C4:** Yes: redistribute contrast onto the inner transition at x1264–1266 without moving the contour.
- **D1:** No: no stable corresponding anchor at the start.
- **D2:** No: do not repeat the shift that introduced a step.
- **D3:** No: protect the inner turn and keep it separate from D5.
- (correction) **D4:** Yes: strengthen the light transition without moving the measured seat.
- (correction) **D5:** Yes: y273–275 in skin, without encroaching on the contact or D3.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/caras_c3_c4_1007.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/caras_c3_c4_1007.py)

```sh
python caras_c3_c4_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png > caras_c3_c4_1007.csv
```

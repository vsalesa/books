# Ten skin and leather joins 1005

**Dec 17, 02:00 Madrid · Ten skin and leather joins 1005 · 3 comparisons since 1002 shown at 19:45 (52 since plate 953).** 1760 px vs 999. One run from 999. B1, C2 and the D5 blur improve in crops, but contrast overshoots at A2 and C4 gains an outer step. 1005 rejected; 992 retained, master untouched.

[![1005](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1005_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1005_PIE.jpg)

[Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SUPERFICIES_1005_RECORTES.jpg) · [Mapa previo / Prior map](REVISION_1004.md#flanco-inferior-d5) · [Máscaras / Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1005.csv) · [Sondas / Probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_caras_1005.py) · [Cotejo / Measurements Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/cotejar_caras_1005.py)

**Method.** Ten connected spans cover the transitions between materials. Curves interpolate between stations and the existing study supplies the pigments. Interior contrast is replaced while keeping fine grain. No reference pixels were used as paint. C4 carries parts of the 1004 outer edge; D5 holds that trial's upper edit pixel for pixel and applies the new change to the lower flank. Red is a difference from 999, not an improvement map. No length, weave or width rules changed.

- (corrección) **A2:** attached crest to root, but created an isolated mark: contrast 5.89→28.92 versus reference 5.70.
- (corrección) **A3:** 1004's secondary rise disappears (21.56→0.00 at y346; reference 3.23); the trough now looks like a detached dark mark.
- (corrección) **A5:** more shading toward the tab end (−35.43→−18.40; reference +38.26); the join still looks disconnected.
- (corrección) **B1:** leather entry gains separation (15.09→33.42; reference 46.63); partial.
- (corrección) **B4:** footbed transition is smoother in the probe (1.72→1.99; reference 2.95), but the rim still lacks definition at full-foot scale.
- (corrección) **C2:** lip contrast recovers (12.63→28.28; reference 30.63), but its end is square. Partial.
- (corrección) **C3:** crest x1233→1231 at y247 (reference x1230); right drop 7.43→50.98 (reference 41.98), but the join leaves a visible cut.
- (corrección) **C4:** internal seam falls (43.43→1.15; reference 10.99), but the exterior now steps. Silhouette failure.
- (corrección) **D4:** entry −15.56→+15.14 (reference +19.80); a dark spot interrupts the footbed.
- (corrección) **D5:** lower skin flank goes from −4.04 to +6.22 at y274 (reference +10.13). Shadow core and 1004 upper improvement are intact; blur not resolved at full-foot scale.

**Do not adopt.** Local measurements cannot offset C4's step and the A2/A3/D4 spots. Do not retry these short joins or increase contrast again. Next hypothesis: register only measurable geometric boundaries of full faces, with multiple anchors and occlusions; validate continuous shapes and material order at final scale before coloring with study pigments. Defer thread texture. No change to rubric or master.

<a id="perfiles-largos-a2-a3-c4"></a>

### Three continuous profiles · Dec 17, 02:30 Madrid

- (corrección) **A2:** recover the leather silhouette against the background rather than darkening x1049–1059 again. At x1045 the upper reference edge falls at y243 in all nine probes (−20.3 to −10.6); 999 and 1005 jump between y240–247 with −6.1 to −0.7. At x1055, 1005 falls at y244–245 versus reference y241–243. Trace the full visible face between x1040 and x1075 with upper crest landmarks at y245–247, y243, y239–241, y241–243, y249–251 and y256–258 along the arc. Do not select the lower drop as the upper edge; preserve the lower occlusion pending identification.
- (corrección) **A3:** rebuild a continuous skin-to-leather boundary, not a local shadow. Reference: x1060–1061 at y331, x1064–1065 at y347, x1065–1066 at y359. The 1005 boundary stays at x1055–1056 at y347 and x1054 at y359 despite removing the secondary rise. Anchor across y331–359 and validate held-out stations; y339 switches peaks so reserve it for a two-branch check rather than anchoring to the highest peak. Preserve A4 contact.
- (corrección) **C4:** build the whole visible return profile instead of grafting its center. At y215/y219/y225/y229 the reference gives x1276–1278 / 1274–1276 / 1273–1274 / 1274–1275. In 1005 the transition seems aligned at y219, but moves inward to x1269–1271 at y215 and back to x1268–1269 at y229. Join both ends before applying pigment. At y231 the elbow mixes branches; reserve that area for a cord arrival check and do not extrapolate the return onto the knot.

Axis-oriented transects on registered images at three scales with ±1 px offsets. Peaks locate visible branches but do not establish leather width. Next: scope the rest of the map and validate the surfaces at held-out stations. No render before ten new changes.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_largos_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/bordes_largos_1005.py)

<a id="recorridos-b1-b4-d4"></a>

### B1 crossing and B4/D4 support · Dec 17, 03:00 Madrid

- (corrección) **B1:** carry the upper leather junction to x1133 without moving the lower boundary against the skin or narrowing the strap. At x1113, 1005 brings the drop to y307 (reference y306), but at x1128 it stays at y306 in all nine transects (reference y309–312) and nearly loses its contrast at x1133. Follow x1113/y306 → x1123/y309 → x1133/y313–314; use x1118 to check branch identity rather than as a single anchor. The lower boundary at x1118 already matches at y314–315 and is protected. P3c (0.50 nominal).
- (corrección) **B4:** rebuild the continuous receiving surface between x1193 and x1213. The reference footbed transition runs at y350 → 348–349 → 346–347 (x1193/1203/1213). 1005 swings through y353–354, y346–347 and y352–353: the middle overshoots without joining the ends. Do not follow the branch switch at x1218 or move the sole rim. P5a (0.40 nominal).
- (corrección) **D4:** follow the entire heel seat rather than darkening the entry. At x1264 the reference rises to the receiving face at y328–329, +49.0 to +59.9 between the two samples; 1005 gives y331 and only +9.0 to +12.4. Anchors x1249/y332–334, x1259/y329–330, x1269/y328–329 and x1274/y327–328; hold the outer rim and check x1254 and x1264 to prevent another dark spot. P5a (0.40 nominal).

Registered reference checked against 999/1005 with lateral offsets of 1 px and three scales. These maxima show material transitions, not widths. Six ready: A2, A3, B1, B4, C4, and D4. Next: scope A5, C2, C3, and the remaining D5 blur without undoing useful partial results.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/recorridos_b1_b4_d4_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/recorridos_b1_b4_d4_1005.py)

<a id="remates-a4-a5-c2-c3"></a>

### A4/A5/C2/C3 terminations · Dec 17, 03:30 Madrid

- **A4:** at y352 the edge almost matches (x1116–1117 in reference, x1117 in 999 and 1005), but the rise is +7.6 to +21.9 versus +24.7 to +42.3. At y368 the reference drops to +3.0…+6.5 while 1005 stays at +23.2…+36.4. Use one wider transition from y352 into the seat at y372, not another dark line or a shift of both edges. At y356–360, reference peaks switch branches; use them to check tone, not as anchors. L5c (0.59 nominal).
- **A5:** at x1066 and x1069, the reference seat brightens again at y395–398, with rises of +18.2…+27.5. 1005 reaches only +4.1…+8.5 and +2.5…+7.8 respectively. Continue the tab into the seat rather than stopping at y394; protect the long footbed rim and y≥399. P5a (0.40 nominal).
- **C2:** at x1210 the y231–232 drop is still missing: reference −51.3 to −33.9 versus only −2.4 to +1.7 at 1005’s y227 peak. Trace the lower edge from x1195 to x1210 and meet the C3 turn without painting it. Check the exit at x1215 without switching branches. L5c (0.59 nominal).
- **C3:** 1005 aligns the crest at y247 but splits between x1228 and x1233 at y250 (reference x1230) and goes back to x1233 at y253 (reference x1229). Make one front face from y241 to y256, with y250 a holdout. Do not paint the branch at x≥1241. P3c (0.50 nominal).
- **D5:** at y274 the 1005 interval overlaps the reference, and all three intervals already overlap at y279. Differences remain at y282 but do not define another reliable edge. Exclude rather than repainting the same blur twice.

Full review for a single execution. Do not repaint markers separately. No new drawing; 1005 rejected, 992 retained, master untouched.

- **A1** · Out: cannot separate the lower edge and fold.
- (corrección) **A2** · Draw the missing crest silhouette against the background without a spot.
- (corrección) **A3** · Rebuild the full skin-to-leather contact, checking held-out stations.
- (corrección) **A4** · Replace the dark rim across the return with a material transition.
- (corrección) **A5** · Join the tab to its actual seat without extending it onto the rim.
- (corrección) **B1** · Continue the leather edge to x1133 without moving the lower boundary.
- **B2** · Out: preserve measured width and curve.
- **B3** · Out: cannot force separation of ambiguous rim and shadow.
- (corrección) **B4** · Rebuild the continuous receiving surface through x1213.
- **C1** · Out: preserve the upper edge already aligned.
- (corrección) **C2** · Rebuild the full lip through x1210 instead of cutting it off.
- (corrección) **C3** · Continue the front face of the cord between y241 and y256.
- (corrección) **C4** · Rebuild the full return before coloring rather than grafting its center.
- **D1** · Out: the tab still switches branches.
- **D2** · Out: preserve the lower arc; do not infer the upper.
- **D3** · Out: no newly supported face to justify another retouch.
- (corrección) **D4** · Join the heel seat continuously without moving the rim.
- **D5** · Out: local improvement measured; no other reliable blur boundary and no shadow edit.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/remates_1005.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/remates_1005.py)

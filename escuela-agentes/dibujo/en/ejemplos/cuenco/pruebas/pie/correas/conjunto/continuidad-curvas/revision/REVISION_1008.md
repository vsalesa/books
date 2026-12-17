# Ten bounded planes 1008

**Dec 17, 10:00 Madrid · Ten bounded planes 1008 · 6 comparisons since 1002 was shown at 19:45 (55 since plate 953).** A1 regains position but loses contrast; C3 is flat and A5 too dark. 1008 rejected. 992 retained, master untouched.

[![1008](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1008_PIE.jpg)](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1008_PIE.jpg)

[Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1008_RECORTES.jpg) · [Prior map: 18 points](REVISION_1007.md#review-of-all-18-points) · [Masks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/zonas_1008.csv) · [Fixed probes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cotejo_1008.csv) · [A1 path](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/a1_1008.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_curvas_1008.py)

All ten corrections were executed once in one output over 999. The full map was reviewed before drawing. The preflight verified ten non-overlapping masks and protected the A5 sole, D5 shadow, C3 loose end, and C4 rim. Local paths are moved by smooth interpolation and adjacent planes rebalanced without sampling pigment from the original. 3,157 pixels changed. Red is versus 999, not versus the original. A2, strap lengths, and thread texture remain untouched.

- (correction) **A1:** Contact at x970 y306.5→303.5 (ref. 303); at x980 y304→302 (ref. 302), x960 unchanged. Contrast is lost: +51.21→+10.37 (ref. +43.70).
- (correction) **A3:** The turn moves locally without drawing a new rim; x1064→1072 rises from +5.98 to +9.60 (ref. +7.63). Still soft.
- (correction) **A4:** Lower rim +74.79→+51.34 (ref. +9.80); a bright band remains.
- (correction) **A5:** Seat separation changes sign: −21.50→+12.78 (ref. +77.41); the tab looks too dark in the crop.
- (correction) **B4:** The seat stops falling (−20.52→+0.03; ref. +85.11). The exit does not join the footbed.
- (correction) **C2:** The lip drops from +51.27 to +12.70, but the original has a negative slope (−35.45). Unresolved.
- (correction) **C3:** The front improves from −46.57 to −16.42 without recovering both flanks or the reference sign (+13.78). Its center reads flat.
- (correction) **C4:** The inner turn moves from −28.51 to −7.40 (ref. +20.10); the external edge is preserved, but the turn is incomplete.
- (correction) **D4:** The light transition increases from +6.06 to +30.09 (ref. +66.94), though the seat still looks detached.
- (correction) **D5:** Skin flank −4.27→+1.94 (ref. +5.52); contact shadow untouched. Local improvement.

**Do not adopt.** At whole-foot size there is no convincing global improvement. A1 matches the path but blurs its transition; do not repeat the localized shadow warp. Keep its new path as evidence, not its paint. C3 needs distinct overlapping faces rather than a dark center. A5 and D4 should be tested as independent contacts with protected receiving planes. D5 improves on three skin rows without moving the contact. No score increase or integration. First new trial since the initial archive: **1/100** toward the next archive.

```sh
python lote_curvas_1008.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png out --plan
python lote_curvas_1008.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png out
python recorrido_a1_1007.py C08_CUENCO_PRUEBA_V1.png SELECCION_999_ESTUDIO.png out/PLANOS_1008_ESTUDIO.png | sed 's/^1007,/1008,/' > out/a1_1008.csv
```


## Separate planes in C3 and B4

17 dic / Dec 17 · 10:30 Madrid. Y′ smoothed at σ=0.8 px on the same registration. These are tonal peaks and control samples, not physical borders or widths. 992 retained, 1008 rejected, master untouched. Two candidates out of at least ten; archive remains at 1/100.

- **C3 (corrección):** at y232–236, the first light peak sits 2–3 px too far right and rises only 12–16 levels above the valley, versus 46–77 in the reference. The second peak already exceeds reference contrast in two of those three rows; darkening the entire valley would also add contrast to the plane that does not need it. Rebuild the front face as a continuous independent shape, preserving the return from y238; do not shift the whole knot or touch the hanging cord.
- **B4 (corrección):** at x1190–1205, the band's peak stands 19–34 levels above the lower plane at y363–365 in 1008, versus 41–64 in the reference. At x1205 both peaks already align at y352: separate the planes there without moving the peak. The sign reverses at x1210–1215; do not extend the intervention without confirming that the lower sample still belongs to the same material.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/planos_c3_b4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_planos_c3_b4.py)


## A5 seating and D4 lower turn

17 dic / Dec 17 · 11:00 Madrid. Y′ with σ=0.8 smoothing on the current registration. Windows measure tonal relationships, not widths or physical thickness. Rubric P5a (contact, nominal weight 0.40) and L5c (tonal edge, 0.59) are checks, not duplicate scores for the same junction. Existing map and IDs stay unchanged. 992 retained, 1008 rejected, master and archive unchanged (1/100).

- **A5 (corrección):** at x1064–1070 the valley rises 14–35 levels to the rim peak, versus 100–114 in the reference. At x1068 both peaks are at y400, but the peak is 23 levels lower and the valley 53 levels brighter. Do not darken the entire strap: rebuild only the contact shadow at x1064–1070, tapering towards x1072, and separate the rim without shifting its path. Keep x1074–1076 as a transition control, not an extension of the shadow.
- **D4 (corrección):** the valley differs by about 1 px at x1245–1257, but at x1249/1253 it is 44/31 levels brighter. The lower peak differs much less (7/16 levels). Prioritize continuity at the foot of the upper plane rather than adding another bright band. At x1257 both peaks align at y334; use this as a placement control. Do not extrapolate to x1265 or touch D5.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/apoyos_a5_d4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_apoyos_a5_d4.py)


## A1 contact and C2 lip

17 dic / Dec 17 · 11:30 Madrid. Y′ with σ=0.8 smoothing on the current registration. Fixed samples quantify contrast and do not identify a physical profile. Rubric P5a (contact, nominal weight 0.40) and L5c (tonal edge, 0.59); no score increase. Same map. 992 retained, 1008 rejected, master and archive unchanged (1/100).

- **A1 (corrección):** at x975 and x980 the shadow sample is about 37 and 43 levels brighter than the reference; the receiving sample is 16 levels brighter at x975 and almost unchanged at x980. Restore contrast across two planes without dragging skin or shifting the path already recovered in 1008. Keep x970 as a transition control: its rise does not have the same deficit. x990 does not justify extending the intervention.
- **C2 (corrección):** contrast from y228 to y233 at x1206–1212 is positive in 1008 and negative in the reference. At x1208 the reference is about −46 levels and 1008 about +29; the mismatch is primarily at the upper sample (y228), not the entire center. Recover the crest with variable width and check the lower flank separately. Keep x1214–1216 as the transition control and avoid a uniform stripe.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contacto_a1_labio_c2.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_contacto_a1_labio_c2.py)


## A3 flank exit and C4 turn

17 dic / Dec 17 · 12:00 Madrid. Y′ with σ=0.8 smoothing on the current registration. Samples quantify contrast, not width. F1b (curve, nominal 1.10) and L5c (tonal edge, 0.59); no score increase. Same map. 992 retained, 1008 rejected, master and archive unchanged (1/100).

- **A3 (corrección):** at y344–348 both valleys lie close to the same segment, but are 2 px apart and the right rise falls from 45–65 to 10–17 levels. Rebuild a continuous leather face only as it emerges from shadow, keeping a separate left control and without adding a second border. Do not shift the entire contour or extend this hypothesis to the upper section.
- **C4 (corrección):** at x1264–1266 the study concentrates the rise at the start of the turn, whereas it continues from y221 to y226 in the reference (+49/+21 levels versus +4/−9). Rebuild the transition as an inner turning face; do not modify the silhouette. At x1268–1274 bright features are not homologous and remain outside the mask.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/flanco_a3_vuelta_c4.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_flanco_a3_vuelta_c4.py)


## A4 rim and D5 skin shoulder

17 dic / Dec 17 · 12:30 Madrid. Y′ with σ=0.8 smoothing on the same registration. A4 compares regions, not widths; D5 measures a bump relative to interpolation and does not identify materials by brightness. L5c (tonal edge, nominal 0.59) and P5a (contact, 0.40); no score increase. Reuse the numbered map. Before drawing, check disjoint masks, protected endpoints, and reference probes against the execution base. 992 retained, 1008 rejected, master and archive unchanged (1/100).

- **A4 (corrección):** the right plane retains too much contrast near the bottom (y371–375: +16 to +40 levels versus −20 to +1). Integrate the lower end into the receiving plane while keeping the upper turn; do not add another rim or darken the entire strap.
- **D5 (corrección):** on the skin shoulder at x1260–1264 the previous correction leaves an isolated bump at y274 between y270 and y278 (+9 to +13 levels versus +1 to +6). Replace the bump with a skin transition, not another spot brightening. Retain the shadow core next to the leather and protect x≥1267. Do not reinterpret D5 as D3.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/ribete_a4_hombro_d5.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_ribete_a4_hombro_d5.py)

### Review of all 18 points

- **A1** · Include · toe contact without shifting the recovered path.
- **A2** · Exclude · no shared anchors distinguish crest from skin.
- **A3** · Include · right flank as it emerges from shadow.
- **A4** · Include · suppress the lower rim without changing the upper turn.
- **A5** · Include · localized contact under A with rim path preserved.
- **B1** · Exclude · x1116 control already has excess contrast.
- **B2** · Exclude · preserve proportional width in the central section.
- **B3** · Exclude · no new verification of both join tangents.
- **B4** · Include · measurable contact at x1190–1205 without length change.
- **C1** · Exclude · no new homologous pair for the ankle turn.
- **C2** · Include · visible crest without widening.
- **C3** · Include · upper front face separated from the return.
- **C4** · Include · inner turn x1264–1266 with protected silhouette.
- **D1** · Exclude · shared crossing needs leather and loose end separated first.
- **D2** · Exclude · lower curve already agrees at valid stations.
- **D3** · Exclude · do not interpret a skin feature as a leather border.
- **D4** · Include · continuity at the foot of the upper plane.
- **D5** · Include · skin-shoulder transition, shadow core protected.

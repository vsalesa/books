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

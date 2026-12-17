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

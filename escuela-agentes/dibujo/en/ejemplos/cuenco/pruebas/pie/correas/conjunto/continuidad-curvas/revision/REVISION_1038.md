# Dec 20, 19:30 Madrid · Ten interior joins 1038 · 36 comparisons since 1002 was shown at 19:45 (85 since plate 953).

A2 and A3 improve locally. A4 and C4 retain their old turns. Not adopted: 992 retained, master unchanged.

[Mapa A1–D5](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/../imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1038_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1038.csv) · [Controles / Checks](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/controles_1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1038.py)

[Preparation](PREPARACION_POS1037.md): one run, 10 disjoint corrections, 1,230 pixels, no RGB clipping, eight controls clear and additional protected areas unchanged. 0/42 closed; archive 31/100. Red compares against 992, not the reference.

At σ1.4, A2 reaches x1104.5 and +6.74 against +18.37 in the reference; A3 moves from x1059.5 to x1063.5 against x1064.5. A4/C4 peaks do not move; C3 retains a negative slope. Lower fitted gradient error does not indicate overall visual improvement. F1b 1.10 (A1/A3/A4/B4/C4/D3), L5c 0.59 (C3/D2/D5), P3c 0.50 (A2): nominal weights, scores unchanged.

- (corrección) A1: the old step weakens without moving.
- (corrección) A2: the insertion regains a visible but weak rise.
- (corrección) A3: the trough approaches the original fold but lacks depth.
- (corrección) A4: the old step weakens without moving the boundary.
- (corrección) B4: the false step softens; the intended fall is still missing.
- (corrección) C3: the light return is missing.
- (corrección) C4: the old edge weakens without moving the turn.
- (corrección) D2: a weak inner rise appears without shifting the contour.
- (corrección) D3: the inner join does not move.
- (corrección) D5: the drop moves toward the shadow but the skin change is subtle.

Next: keep only the local A2/A3 evidence. The fixed rim weakens steps but does not replace the dominant A4/C4 edges. Identify where each face continues before extending anything; do not repeat curvature fitting with only a strength change.

## 20:00 Madrid · Second check: the A3 gain is more robust than A2's

Both extrema must be interior, have the correct sign and a slope magnitude of at least 3, and be within 1 px of their reference counterparts. Scales σ0.7 and σ1.6 differ from the earlier log. This checks continuity in registered crops, not independent overall visual quality or physical width.

- **A3:** 1038 retains both extrema in 15/22 measurements with a valid reference pair; 992 and 1037 score 0/22. Both scales agree from y345 through y350. Keep the evidence of that trace, not the entire patch.
- **A2:** 1038 agrees in 3/10 measurements, all at σ0.7, versus 0/10 for 992 and 5/10 for 1037. It improves the earlier point relative to 992 but is not the best candidate for the entire pair. Do not carry the 1038 adjustment over as if it solved the insertion.

No new drawing. 1038 not adopted, 992 retained, archive 31/100.

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/pares_pos1038.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/validar_pares_pos1038.py).

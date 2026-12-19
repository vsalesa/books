# 1030 · Dec 19, 19:00 Madrid · Ten plane edits 1030 · 28 comparisons since 1002 was shown at 19:45 (77 since plate 953).

A4 improves in the crop, but A1 retains a double edge and A5 gets an isolated dark patch. Not adopted: retained 992, master unchanged.

[Plan A1–D5](PLAN_1030.md) · [Pie / Foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1030_PIE.jpg) · [Recortes / Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/PLANOS_1030_RECORTES.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/bordes_1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_planos_1030.py)

One execution with ten corrections: 3,156 pixels, no overlap or control changes. The reference was used only for measurements and review. New edge wins at A1: 2/7, 6/7, 7/7 stations (σ .6, 1, 1.4); A4: 5/7, 7/7, 7/7. A better measured slope is not a clean join. D4 was untouched; none of 42 checks closed. Archive: 23/100.

- (corrección) A1: remaining double edge and darkening above it.
- (corrección) A2: patch rather than a continuous crossing.
- (corrección) A4: edge shifts but leaves a shaded strip.
- (corrección) A5: isolated dark patch at the contact.
- (corrección) B3: darker contact still reads separately.
- (corrección) B4: short band instead of a continuous transition.
- (corrección) C2: exit looks cut out.
- (corrección) C4: inner fold clearer; full turn not corrected.
- (corrección) D2: local valley reads, contour preserved.
- (corrección) D5: veil lightens but reads as a patch.

## Why a double edge and patch survived · Dec 19, 19:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/residuo_1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_residuo_1030.py)

- **A1/A4:** 992's high-frequency detail carried the old boundary, not just grain. At A1 x1022, σ=0.6, the trial's old peak is +29.48; the retained residual alone contributes +26.65 at the same coordinate. Subtracting it for measurement reduces the old window peak to +5.11, with the new edge winning at 7/7 stations instead of 2/7. At A4 y342 the old +18.12 drops to +0.25, which does not yet validate the shape. Replace residual only at the obsolete boundary with grain from each material; do not blur the entire area.
- **A5:** the patch has a different cause. At y369 its lateral edge starts earlier and is stronger (x1127.5, −26.49 vs x1128.5, −12.03 in the original). Removing the residual makes it stronger still, −28.79. Fix tangential continuity and the sole-face anchor rather than applying the A1 remedy.

These are scalar diagnostics, not new drawings or trials. Retained 992, master unchanged, archive 23/100.

## Grain sources that do not carry another edge · Dec 19, 20:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/grano_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_grano_pos1030.py)

I selected small material-interior donors from 992. At σ=0.8, the 95th percentile of the residual's normal gradient is **51.77** at A1's obsolete edge and **34.56** at A4. The clean donors measure:

- **A1:** leather x1029–1037/y278–282 (3.02); skin x1033–1041/y311–315 (3.48).
- **A4:** leather x1101–1107/y337–346 (2.48); skin x1126–1130/y340–346 (3.17).

Broader skin bands reach 13.25 and 15.09 and are not clean donors. Transfer only centered residual, not the skin brightness or a repeatedly tiled raster. Preserve reconstructed tone and use the original to check the transition, not as a donor. Require both the quantitative edge gate and one visually readable edge.

No new drawing or trial. Retained 992, master unchanged, archive 23/100.

## A5: the contact changes direction, the patch does not · Dec 19, 20:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costura_a5_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_costura_a5_pos1030.py)

The strongest drop in x1124–1135 moves **x1132.5 → x1134.5 → x1131.5 → x1127.5** at y364/366/368/370 (σ=1). In 1030 it stays at x1127.5–1128.5 and is roughly twice as steep at y366–370 (−21 vs −10 to −12). At y372 the original already rises at x1131.5 (+13.68); the trial rises only +1.80 nearby.

**A5 (corrección):** reconstruct a transition that follows the contact rather than retouching the same rectangular strip. Bound the drop at each row to the reference range and verify the y372 rise becomes dominant. Keep x1117–1123 as a seam control. No new drawing or trial: retained 992, master unchanged, archive 23/100.

## Two joins the patch does not follow: A2 and D5 · Dec 19, 21:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/costuras_a2_d5_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_costuras_a2_d5_pos1030.py)

- **A2 (corrección):** at y302 the exposed face of B rises at x1103.5 (+18.57) and falls at x1107.5 (−18.15), σ=1. Trial 1030 leaves the rise at x1100.5 (+8.91) and misses the drop. Anchor the separation to that pair rather than extending the straight rise from y297; protect A's lip outside the pair.
- **D5 (corrección):** 1030 creates a fixed vertical drop at x1263.5. The reference drop lies at x1265.5 at y263–265 and x1267.5 at y267. On the skin side x≤1263, reduce the artificial edge toward y267; do not move, brighten, or rebuild the true x1264–1272 shadow. The patch seam at x1263.5 should no longer dominate.

Five measured changes of approach: A1/A4 without old-edge residual, curved A5 contact, paired A2 edges, and a seamless D5 skin-side transition. Not yet ten; no repeat drawing. Retained 992, master unchanged, archive 23/100.

## Trial 1031: ten edits in one execution · 19 Dec, 21:30 Madrid

[Plan 1031](PLAN_1031.md) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cinco_pos1030.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/medir_cinco_pos1030.py)

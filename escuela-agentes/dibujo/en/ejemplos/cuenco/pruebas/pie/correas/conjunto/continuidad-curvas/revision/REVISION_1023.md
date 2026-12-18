# 1023 · Anchored transitions

**Dec 18, 21:00 Madrid · Ten transitions 1023 · 21 comparisons since 1002 was shown at 19:45 (70 since plate 953).**

C1 and D3 regain local contrast, but D4 reads as a blotch below the heel. Not adopted: 992 retained, master untouched.

One render, ten edits from 992, 3,418 changed pixels, seven intact control points and no overlap between significant footprints. 28/32 pixel probes improve. Archive: 16/100. Point probes are not equivalent to the planning medians.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRANSICIONES_1023_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/transiciones_1023.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_transiciones_1023.py) · [18-ID plan](TANDA_TRAS_1022.md)

- [ ] **A1 (corrección):** Darker trough, still too soft in the full view.
- [ ] **A3 (corrección):** Some flank relief returns; x1071/y359 gets too bright.
- [ ] **A4 (corrección):** Softens part of the transition, but x1115/y348 moves farther from the reference.
- [ ] **A5 (corrección):** Separates contact without shortening the strap; x1085/y390 overshoots.
- [ ] **C1 (corrección):** Distal exit regains contrast without moving its edge.
- [ ] **C2 (corrección):** The trough is somewhat clearer, but still too broad.
- [ ] **C4 (corrección):** Darker interior, but the join still lacks the reference turn.
- [ ] **D2 (corrección):** Two outer probes improve; x1294/y290 gets too bright.
- [ ] **D3 (corrección):** Clearer leather trough without altering the outside edge.
- [ ] **D4 (corrección):** All four probes improve, but a rectangular shadow blotch is visible at final scale.

Current nominal rubric: F1b (1.10) C4; L5c (0.59) A3/A4/C1/C2/C4/D2/D3; P3c (0.50) A1; P5a (0.40) A5/D4. Effective weights are not calculated and scores are unchanged. Assisted detection and visual review at two scales.

D4: upper and lower anchors are not enough if the profile crosses cloth outside the contact. Pause this area until the connected sole mask can be separated from a narrower shadow with verified tangential limits. Do not repeat darkening or use 1023 as a base.

Command: `python lote_transiciones_1023.py original.png ENCAJES_992_ESTUDIO.png salida_1023`.

## Follow-up check · 21:30 Madrid

No new drawing. Nine normal profiles from the lower exit, not the upper ridge. Three tangential samples per point; σ=0.65 px. Positive offset is toward the cloth. The trough nearest the contact varies from −8 to −2 px and the strongest rise from −3 to +4 px: do not use one width or a universal shadow edge.

At x1240–1270, 1023 darkens the cloth 4 px beyond the exit by 29.7–42.7 levels against 992, but only 0.9–2.2 at +10. This is **an added band** on almost flat base cloth, not a continuation of the lighting on the reference cloth. Example at x1258: original/992/1023 = 158.3/234.7/192.0 at +4 and 196.7/234.7/232.6 at +10. Both probes stay lighter than the original: the visible blotch does not show excess absolute darkness. At x1246 the reference cloth itself drops from 200.7 to 144.1 between +6 and +10; some outer signal comes from a crease or texture, not the edge of the sole.

**D4 decision (P5a · nominal 0.40):** do not darken it again or define a mask with a luminance threshold. Keep D4 out of the next render until the physical edge, contact shadow and features following the cloth direction can be separated. Use an outer control strip before touching the contact. 992 retained, master untouched, archive 16/100. [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/limites_d4_1023.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/limites_d4_1023.py).

## Reaches unchanged in 1023 · 22:00 Madrid

Twenty registered sections at equal scale, four per zone. 992 and 1023 are identical there. Transitions were also checked in crops; a tonal peak alone does not determine width.

- **B1 (corrección, P3c · nominal 0.50):** reconstruct the front transition into the trough at x1111–1115, not the right-hand x1125 patch from 1022. At x1111, y303 measures 161.3/117.1 (original/992) and y306 measures 106.5/124.5. The sign flips; do not brighten the whole reach or move the lip.
- **B2 (corrección, F1b · nominal 1.10):** recover the distal turn at x1192–1196 without revisiting the tested middle. At x1196 the descent aligns at y306 but measures −28.2/−7.7; the reference trough y310 measures 107.8/172.6. Keep the outside edge and continue the inner turn without inferring width.
- **C3 (corrección, L5c · nominal 0.59):** restore the dark channel below the knot at y250–253, not the two upper faces of 1022. At y250, x1235 measures 85.0/152.7 and x1237 measures 127.6/118.5. Do not draw another strand.
- **D1 (corrección, L5c · nominal 0.59):** separate the inner trough from the visible plane at y254, without moving the contour again. Original/992: x1274 = 118.8/166.9 and x1280 = 154.6/204.3. The structure changes at y258; x1274 is already aligned there, so fade out the edit approaching that control.
- **A2, pending:** between y252 and 261, peak direction changes and the crop mixes light skin and leather. No continuous like-for-like edge justifies a shift.

Four edits delimited. D4 remains excluded. Six more independent edits and a full map review are needed before rendering. No new scores or effective weights; 992 retained, master untouched, archive 16/100. [Section CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/perfiles_libres_1023.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/perfiles_libres_1023.py).

**22:30 Madrid:** [Batch after 1023: ten edits, full map reviewed](TANDA_TRAS_1023.md). No render; D4 excluded.

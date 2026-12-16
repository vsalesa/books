# Preparing one batch · 08:30 Madrid

All 18 markers reviewed. A3, C4, D1 and D3 have separate windows and tonal support on both sides. These are four bounded proposals, not four completed corrections. The required minimum is ten distinct changes in one output; no new drawing. 1000 remains rejected, 999 candidate, 992 retained, 982 base, master 452 untouched; 47 comparisons.

[Numbered map](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/imagenes/MAPA_CORRECCIONES_CURVATURA_986.jpg) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/preflight_perfiles_999.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/preparar_lote_perfiles.py)

Existing 999 sections are reused; the screen is not rerun. On either side of each registered peak, take a 3 × 5 px median at 5–9 px from the peak. The sign must match and contrast must be at least 10 levels; original/999 minima: A3 15/29, C4 88/106, D1 68/79, D3 23/45. Neither contrast nor a box establishes material by itself. A planning box is not a paint mask. Check that the four boxes do not overlap one another or any of eight protected windows. F1b (1.10 nominal), no new score or closed items.

- [ ] (corrección) **A1** · the skin fold still competes with the leather arc.
- [ ] (corrección) **A2** · identify a single visible branch before moving the crossing.
- [ ] (corrección) **A3** · reserve the shared skin/leather edge and rebuild donor skin separately; exclude y354 and protect the entire lower tip.
- [ ] (corrección) **A4** · separate the edge from support at y350; do not repeat the extension that leaves a double rim.
- [ ] (corrección) **A5** · the leather, skin and footbed junction is still unestablished.
- [ ] (corrección) **B1** · protect the run within ±1 px; occlusion under A remains open.
- [ ] (corrección) **B2** · protect the middle arc; do not derive width from one edge.
- [ ] (corrección) **B3** · reserve the distal turn only once continuity between x1140 and 1158 is visible.
- [ ] (corrección) **B4** · the footbed outline still does not lead to the tip; do not repeat value edits.
- [ ] (corrección) **C1** · protect the middle and do not shift the entire run because of its ends.
- [ ] (corrección) **C2** · retain all 16 sections between −1 and 0 px.
- [ ] (corrección) **C3** · separate the turn and front loop; do not continue an edge beneath the knot.
- [ ] (corrección) **C4** · reconstruct coverage for the whole turn, with opposite displacement signs above and below; protect the knot.
- [ ] (corrección) **D1** · reserve only the leather/background edge at y260–269, without crossing into the loose end or interpolating above.
- [ ] (corrección) **D2** · preserve the lower arc; do not extend D1 to the whole heel.
- [ ] (corrección) **D3** · reserve a gradual shift only on the inner face at y306–318, without dragging skin or extending into D4.
- [ ] (corrección) **D4** · the footbed outline and rim still need separating; do not repeat lightening.
- [ ] (corrección) **D5** · no mask reliably separates the smear from the shadow touching the leather.

Next: retain these four windows, check their masks, and expand the batch with independent visible boundaries. Priority: the C3 branch, B3 bridge (x1140–1158), and A5 junction; do not treat B4/D4 peaks as leather boundaries again. Apply together only once there are at least ten distinct, compatible changes.

`python preparar_lote_perfiles.py anclas_curvatura_999.csv original.png SELECCION_999_ESTUDIO.png SALIDA.csv` (Python 3, Pillow, NumPy, SciPy).

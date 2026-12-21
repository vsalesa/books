# 1043 · Dec 21, 20:00 Madrid · Ten lighting bands 1043 · 41 comparisons since plate 1002 (90 since 953).

Not retained. A5 and D4 recover some local relief; A3 leaves a bright stripe and B3 still reads as an isolated mark. 992 retained, master untouched, archive 36/100.

One run from 1042: 955 pixels across ten supports and twelve protected controls intact. The ten crops and whole foot were checked against the original, retained 992 and the 50% overlay. Red marks changes against 1042.

[Full foot comparison](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1043_PIE.jpg) · [Ten numbered crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONJUNTO_1043_RECORTES.jpg) · [Pre-render map](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MAPA_BANDAS_1043.jpg) · [Previous plan](REVISION_1042.md#1043-plan--ten-edits-for-a-single-render)

- (corrección) A5: clearer transition, still faint.
- (corrección) B3: the trough appears but reads as an isolated mark.
- (corrección) C2: better relief before the knot; the cord did not move.
- (corrección) D4: clearer upper edge; contact preserved.
- (corrección) A1i: faint shadow restored; profile not resolved.
- (corrección) C1l: the light remains weak at the join.
- (corrección) D3l: the light return reads slightly better.
- (corrección) A3l: bright stripe remains across the surface.
- (corrección) B2l: subtle change without moving the diagonal.
- (corrección) D5p: lower local contrast, blur still visible.

Next: keep local evidence only. Do not repeat the same bands: distinguish A3’s continuous surface from an isolated stripe, and find the longitudinal join of the B3 trough. Do not start stitching or touch the master.

[Script and inputs](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/../scripts/lote_conjunto_1043.py) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/../datos/controles_1043.csv). From scripts: `OPENBLAS_NUM_THREADS=1 python lote_conjunto_1043.py ORIGINAL.png 992.png 1042.png SALIDA`.

## Why these two marks improved the metric but not the drawing

[Reproducible longitudinal diagnostic](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_longitudinal_pos1043.py). From scripts, run `python continuidad_longitudinal_pos1043.py ORIGINAL.png 1042.png 1043.png OUTPUT.csv`. 57 normals on the common grid, three scales and two identical CSVs. Compare both flanks and the core beyond each correction crop.

- **A3:** at σ1.15, the flank-to-flank contrast improves from 4.63 to 10.08 (original: 27.60), but the core changes from −0.22 to **+3.87** relative to the flanks, whereas the original is **−11.00**. The wrong sign recurs at all three scales. The light needed to open onto the leather face beyond the trough, not on top of it. The entry also fails to join: −3.56 between flanks versus +31.60 in the original. Do not repeat another ridge or just alter its endpoint; first distinguish the face and trough and verify those anchors.
- **B3:** the local core approaches the reference trough (−17.23→−21.99 versus −22.77), but the flank-to-flank slope remains reversed (+22.28 versus −48.85), and the exit is too dark relative to its flanks (−26.03 versus −10.20). All three scales agree on direction. The numbers do not establish the cause: the lower flank may cross into skin in the candidate. Trace both fold boundaries within leather before adding depth again; do not widen B or darken the entire exit.

Keep L5c (nominal 0.59) and F1b (1.10) as distinct light and continuity checks without double counting. A slope improvement is not enough if it flips relief. No new version, score or archive change.

### Trough anchors before correcting A3 and B3

[Plate marked with both slopes](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/ANCLAS_MATERIAL_POS1043.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_material_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/anclajes_material_pos1043.py). From scripts, run `python anclajes_material_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv PLATE.jpg`. Yellow: falling slope; red: rising slope. Only interior peaks above 4 slope units at σ1.15 are marked. This screen alone does not establish material ownership. Repeating the diagnostic reproduced the CSV and plate byte for byte.

- **A3:** the two slopes are just 4 px apart by median in the original (8/10 stations with a pair), versus 9 px in 1043 (5/10) at σ1.15. In 992 the fall is present but no reliable rise appears at this scale. The 1043 stripe creates the rise too far inward rather than closing the trough beside the existing edge. Target a return 3–5 px from the corresponding fall (range of original medians across scales), not a new highlight deep in the face; check that it stays out of skin.
- **B3:** the original shows a fall before the rise at 8/10 stations, along separate trajectories. Retained 992 has a sharp rise, median 19.93 versus 10.64 in the original, but no reliable fall at those ten stations. The 1043 study adds only three falls and does not reduce the rise. Next, trace the fall within leather and check the neighboring flank without counting the skin boundary as part of the trough. Do not infer width or darken the end from those three stations.

F1b (nominal 1.10) and L5c (nominal 0.59), without double counting. The diagnostic is not an applied correction. 1043 not retained, 992 retained, archive 36/100.

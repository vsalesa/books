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

### B3: the valley loses continuity before the lower edge

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/TRAYECTORIA_B3_POS1043.jpg) · [Data](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/trayectoria_b3_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/trayectoria_b3_pos1043.py). From scripts: `python trayectoria_b3_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv PLATE.jpg`. There are 23 columns per image at three scales. Cyan: lower light transition; yellow: fall at least 4 and at most 10 px above it. Both outputs were reproduced byte for byte.

- **Entry (x1130–1140):** at σ1.15 the original has 11/11 falls, 992 has 0/11 and 1043 has 6/11. All six 1043 falls disappear at σ1.65; 11/11 remain in the original. The new mark does not restore the relief at both scales.
- **Exit (x1141–1152):** at σ1.15 the reference fall continues downwards, but in both copies the existing signal appears in just 6/12 columns and is nearly horizontal. Do not join the 1043 mark to that signal by simply extending it.
- **Next correction:** reconstruct a descending track from 992, with the fall inside the leather and the copy's edge as the intervention limit. The cyan in the original jumps between transition signals at the exit: it is neither a homologous silhouette nor a width target. Require continuity at σ1.65 as well and check the overlaid profile without moving the edge.

F1b (1.10 nominal) and L5c (0.59 nominal), with no double penalty. No new drawing or score; 1043 remains unadopted and 992 is retained. Archive: 36/100.

### A4: separate the outer edge from the leather relief

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/DOBLE_BORDE_A4_POS1043.jpg) · [Data](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/doble_borde_a4_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/doble_borde_a4_pos1043.py). From scripts: `python doble_borde_a4_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv PLATE.jpg`. Cyan: comparable peaks 3–7 px apart. Gold: strongest peak if unpaired. The filter locates light transitions but does not establish material ownership on its own. Both outputs were reproduced byte for byte.

- **y336–338, σ1.15:** the reference outer edge continues at x1119.5 while its inner relief runs through x1114.5–1115.5. In 1043 the detectable pair at these rows is x1109.5–1110.5 and x1114.5–1115.5: it looks like a double edge, but the outer continuation is missing. At y339 the 1043 pair does reach x1119.5. Do not select the strongest peak as the contour: at y337 that would place the outer edge on the inner relief.
- **y346–348:** a second split appears close to the lower join, also visible in the original; keep it outside this intervention. Do not remove all secondary peaks.
- **Next correction:** rebuild a continuous exit towards x1119–1120 before y339, starting from 992's clean edge, without dragging skin or connecting the two splits. Check the outer track on the overlay and the leather at final scale. F1b (1.10 nominal) and P3c (0.50 nominal), with no double penalty.

Diagnosis, not another trial: 1043 unadopted, 992 retained, archive 36/100.

### D5: confine the blur to the span supported by both anchors

[Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/presupuesto_piel_d5_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/presupuesto_piel_d5_pos1043.py). From scripts: `python presupuesto_piel_d5_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv`. Compares skin x1260–1263 with neighboring skin x1252–1255 and, separately, with the onset of shadow x1264–1267. The protected region x1264–1272/y255–286 is identical in both copies. The CSV reproduced byte for byte.

- At y268 and σ1.4, luminance is short by **12.7** units relative to skin and **13.2** relative to the onset of shadow. At y272–274, both references put the difference at **5.6–6.9**. They also agree within 1 unit across anchors at σ0.8 on these rows. These are contrast targets, not brush amplitudes.
- At y263–266 the references disagree by **11.5–32.5** units at σ1.4. Do not extend the edit upwards to match the reference shadow: the geometry is not equivalent there. R−B does not isolate the defect as clearly; at y268 the relative difference is +0.57 in the original and +1.78 in 1043.
- **Next correction:** rebuild the skin transition inside x1260–1263 (1043 only reached x1261), centered on y268–274 and anchored above and below; protect x≤1251, x≥1264 and the cord. Do not add a stripe, copy the reference color or flatten the whole plane. Verify both contrasts and inspect the blur at final scale. L5c (0.59 nominal), with no double penalty.

No new drawing or score; 1043 unadopted, 992 retained, archive 36/100.

## Preparing the next batch

[Pre-render map: reference and 992, whole foot and crops at matched scale](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/MAPA_PREVIO_POS1043.jpg) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/mapa_previo_pos1043.py). From scripts: `python mapa_previo_pos1043.py ORIGINAL.png 992.png PLATE.jpg`. Red locates the observation; it is not an edit mask or an applied change.

**11 proposals with localized support.** Before rendering, confirm that masks do not overlap and that protected areas stay untouched. Whole-foot comparison and A1–D5 map review:

| ID | Preliminary decision |
|---|---|
| A1 | Hold: no homologous exit to replace the double edge without another notch. |
| A2 | (corrección) Rebuild the inner fall at x1122–1128 without moving the crossing. |
| A3 | (corrección) Rebuild the return 3–5 px from the homologous fall; retain the fall and skin. |
| A4 | (corrección) Restore outer continuity before y339; exclude the lower split. |
| A5 | Hold: do not repeat 1043's accent or move the support diagonal. |
| B1 | Hold: locate an independent exit; do not count B3's fold again. |
| B2 | Hold: two homologous edges not yet established; do not widen. |
| B3 | (corrección) Rebuild the continuous fall inside the leather with the lower silhouette fixed. |
| B4 | (corrección) Rebuild the rise and fall beneath B without repeating isolated darkening. |
| C1 | (corrección) Rebuild the inner light at x1196–1206 without moving the lower edge. |
| C2 | Hold: do not repeat the accent before the knot; protect both cord branches. |
| C3 | (corrección) Fit the fold fall at y218–220, not 1043’s premature mark. |
| C4 | (corrección) Reconnect the light return at y208–212 inward; keep the silhouette and cord fixed. |
| D1 | Hold: the highlight overlaps D5's protected shadow. |
| D2 | (corrección) Curve only the exterior at y259–288, with a tapered entry and fixed join at y289–292. |
| D3 | Hold: do not repeat the light return in 1043; separate shoulder and edge. |
| D4 | (corrección) Recover inner relief at y342–346 without moving contact or adding a second edge. |
| D5 | (corrección) Rebuild the skin transition at x1260–1263/y268–274; exclude shadow and cord. |

Next: prepare batch 1044 from 992. Adjust A4 and D2 as outer geometry only; use the other nine supports for inner relief only. Check geometry and values separately, without changing both in the same area. Preserve the diagonal, weave and threads. With ten compatible supports, update the map before a single combined render. Compare by ID, whole foot and 50% overlay; numerical improvement does not authorize adoption. 992 retained, master untouched, archive 36/100.

### C4 and D2: correct distinct movements, not width

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_C4_D2_POS1043.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_c4_d2_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/continuidad_c4_d2_pos1043.py). From scripts: `python continuidad_c4_d2_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv PLATE.jpg`. Both outputs reproduced byte for byte; the peaks were checked against the crop, not used to measure width.

- **C4** (F1b 1.10 and L5c 0.59 nominal): y200–205 already matches within ±1 px; retain that entry. At y208–212 the light return on both copies sits 3–4 px farther out at σ1.15; the median shift remains 3–4 px at the two other scales where evidence is available. Reconnect the inner light, not another band at y200–207. Keep the outer contour, protect x1254–1255 from y211 and protect the cord; check that no new ridge appears.
- **D2** (F1b 1.10 nominal): the 992 edge sits 3 px farther in at y259–275 by median at all three scales, and 2–3 px at y276–288. Median edges coincide at y289–292. At y251–258 signals compete and the magnitude changes with scale: do not move that entry. Prepare a single transition with a tapered entry, fixed exit and support only on the outside; check tangents in the overlay.

The map adds two proposals; no new trial or score change.

### C1, C3 and D4: three relief features that must not move edges

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SEPARAR_RELIEVE_POS1043.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_relieve_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_relieve_pos1043.py). From scripts: `python separar_relieve_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv PLATE.jpg`. Both outputs reproduced byte for byte; the peaks were checked against same-scale crops.

- **C1** (L5c 0.59 and F1b 1.10 nominal): at x1196–1206 the inner return appears in 11/11 reference columns at σ1.15, none on either copy. The candidate retains all eleven exterior edges and adds only two inner peaks at the finest scale. Rebuild a continuous return 6–10 px above the retained edge, not another isolated accent. Keep the skin edge fixed.
- **C3** (F1b 1.10 and P3c 0.50 nominal): across these four columns, 1043 leaves four premature falls near y215 even at σ1.65; the reference has none there at that scale. The reference fold falls near y219 in 4/4 columns. Use 992 and confine the change to the leather flank at x1248–1251/y218–220, not the cord crossing or the C4 return above it.
- **D4** (L5c 0.59 and P5a 0.40 nominal): at x1239–1248, the median inner fall is at y343.5 in the reference and y345.5 in both copies at σ1.15. At σ1.65 it remains in 10/10 reference columns and none in the copies. Recover a continuous shoulder around y343 but preserve the visible contact from y347 downwards. This area differs from the upper edge treated in 1043.

No new drawing or score. Nine localized proposals; more are needed before a single render.

### A2 and B4: complete the map before rendering

[Plate](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/SEPARAR_ANCLAJE_B4_POS1043.jpg) · [Measurements](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/separar_anclaje_b4_pos1043.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/separar_anclaje_b4_pos1043.py). From scripts: `python separar_anclaje_b4_pos1043.py ORIGINAL.png 992.png 1043.png OUTPUT.csv PLATE.jpg`. Both outputs reproduced byte for byte; the peaks were checked against same-scale crops.

- **A2** (F1b 1.10 and P3c 0.50 nominal): at x1122–1128 the reference holds the inner fall in 7/7 columns at three scales. At σ1.15 it remains in 1/7 on both copies. Restore the fall near y308–309 inside the leather without moving the lower edge of 992. This corridor ends at x1128 and does not count the B3 fold, which begins at x1130.
- **B4** (L5c 0.59 and P5a 0.40 nominal): at x1207–1215 the reference holds the rise and fall (9/9 each at σ1.15 and σ1.65). Both copies retain only 2/9 rises in the window and no falls. Rebuild both slopes in one intervention centered between y346 and y354 without moving contact at or below y356. Do not repeat a single-flank adjustment.

Eleven proposals, not eleven applied changes. The masks still need to be checked against the controls before evaluating one combined render. No new drawing or score; archive 36/100.

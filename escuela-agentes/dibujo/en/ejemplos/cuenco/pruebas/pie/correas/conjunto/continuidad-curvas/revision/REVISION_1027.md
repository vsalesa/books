# 1027 · Face and shadow continuity

**Dec 19, 07:00 Madrid · Ten corrections 1027 · 25 comparisons since 1002 was shown at 19:45 (74 since plate 953).**

C1 joins better and D1 regains its measured dip, but D1 distorts the contour and B1 leaves a light patch. Not adopted: 992 retained, master untouched.

One execution from 992, ten edits and 1,711 changed pixels. Probes: 25 closer, one unchanged and four further. No significant overlap; D5 unchanged and D4 contact region protected, excluding only the bounded D3 interior before saving the study. Archive: 20/100. Probes do not measure width or overall quality.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_1027.csv) · [Control C1/D1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_continuidad_1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_continuidad_1027.py) · [Plan A1–D5](TANDA_TRAS_1026.md)

- **A1 (corrección):** Exit contrast improves, but the material splice is still visible.
- **A3 (corrección):** Lower return reads more clearly; relief continuity still weak.
- **B1 (corrección):** New drop leaves a light patch on the face.
- **B2 (corrección):** Valley end reads more clearly, but the join is not closed.
- **B3 (corrección):** Shadow under the strap gains local depth.
- **C1 (corrección):** Neither join worsens; correction is more continuous.
- **C2 (corrección):** Short light-dark pair recovers without resolving texture.
- **C3 (corrección):** Central ridge slightly clearer.
- **D1 (corrección):** Dip and exit have correct signs, but the exterior contour is wavy.
- **D3 (corrección):** Interior highlight visible without editing the sole join.

C1 median entry/exit errors 7.45→6.95 and 9.30→9.05, maxima 10.3/14.6 unchanged. D1: correct signs in all five dips and exits; median dip error 116.5→2.7 and exit 33.3→14.4. Visual check fails: lateral edge advances and retreats; fix the silhouette before rebuilding just the relief inside it. B1: check tangential continuity of lip and face instead of strengthening the patch. C4 and D4 remain on hold.

## Contour and patch check · Dec 19, 07:30 Madrid

[142 reproducible readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contorno_1027.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_contorno_1027.py)

- **D1:** As a bright-side indicator, trace the rightmost upward luma crossing at 218, separately from the strongest slope. At y257/258 the 1027 entry jumps x1282→1287 while the reference goes x1287→1288. At y268/269 it returns x1292→1289, while the reference stays at x1292. Between those ends, the study does get closer. Do not equate the 992 edge with the reference or terminate another edit at y258/269. Find both real joins before moving the full contour. This is a local luminance indicator, not a physical silhouette.
- **B1:** The light patch cuts across the face. At y308, x1129→1130, reference +12.5, 992 −3.7, 1027 −42.7. At y307 the sign reverses again (+8.2 / +3.7 / −32.3). Preserve continuity across x1130 before editing normal contrast; do not darken the entire patch to hide its edge.

No new drawing. C1's local improvement is recorded in the rejected study, not integrated. 992 and master unchanged, 20/100.

## Extending the join search beyond the patch · Dec 19, 08:00 Madrid

[336 readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/anclajes_pos1027.csv) · [Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_anclajes_1027.py)

- **D1:** Extended to y297 at four luma levels: 200, 211, 218 and 226. At y249 the offset is still 5–8 px; there is no verified upper closure, and the 226 trace can jump to another structure at y246. Below, offsets converge to 0–1 px at y294–297 (0/0/0/+1 at y297). Lower anchor plausible; no matching upper anchor. Hold any D1 translation until the connection to C4 is located; do not repeat a rectangular cutoff. These crossings do not measure width.
- **B1:** The reference remains brighter beyond x1130 at y305–311. At x1137 and y305/307/309/311, reference−992 is +50/+34/+51/+80 levels. At y314 it even changes sign between x1132 (−7) and x1136 (+58). Do not close the patch at x1130: follow the diagonal face to a real anchor and treat the lip transition separately.

No render or score change. Next: seek upper crossing anchors and advance other IDs independently of D1/B1. 992 and master unchanged, 20/100.

## D2: outer edge and contact transition · 19 Dec, 08:30 Madrid

[135 lecturas / readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/d2_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_d2_pos1027.py)

- **D2, y294–310:** all four 190–220 luma crossings are unique in both images and differ by at most 0.92 px across 17 rows. Do not shift this segment wholesale or mistake the 230 crossing for the silhouette.
- **D2/D4, starting at y311:** the strongest right-edge slope begins to diverge (y311: x1288.5 reference / x1289.5 retained; y317: x1285.5 / x1289.5). At the same time the brighter crossings jump to a different transition. The crop shows the leather edge beginning to mix with the background and contact surface. Do not read these offsets as width or extend a D2 edit into D4. First isolate the leather lip and identify where it meets the sole.

Diagnostic only. 992 retained, master unchanged, archive 20/100.

## A2: an anchor on the exposed edge of B · 19 Dec, 09:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/cruce_a2_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_cruce_a2_pos1027.py)

In the overlay, I separated B’s edge against the background from the diagonal lip of A in front of it. I measured 50 columns per image, averaging three adjacent profiles per column so individual pores would not drive the edge reading. At x1098/1101/1104/1107/1110/1113 the exposed edge of B is 2/2/1/2/2/3 px lower in 992. At x1131/1134/1137 it aligns. At x1128 the reference has two nearby drops (y275.5 and y277.5): do not interpret the strongest peak as an offset if it breaks the traced edge.

For the next batch, anchor B on the right and measure A’s overlapping lip separately. This narrows the join, but does not justify moving all of B, changing its width, or extending an A2 correction before separating both materials. No new drawing: 992 retained, master unchanged, archive 20/100.

## A2: diagonal lip measured separately from B’s edge · 19 Dec, 09:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/canto_a2_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_canto_a2_pos1027.py)

I followed nine sections of A’s lip, using three smoothing scales per section. At scale 0.9 and y295 the reference rises at x1100 (+11.66) and drops at x1103 (−16.61); 992 barely rises (+3.76) and does not reproduce the drop (−0.18). At y304 the pair is +27.56/−15.44 versus +0.57/−0.23. The positive peaks in those cropped windows follow the same lip, not B’s edge against the background. At y286 the second slope is positive in the reference; that segment does not support the same slope pair.

**Pending A2 (corrección):** restore the continuous lip relief where both slopes are supported (y289–304), without dragging B, extending the edit into y286, or treating the peaks as width. Use the diagonal endpoints and check both faces meet before fixing the profile. This is different from the rejected edge shift. Queued for a combined batch, not drawn. 992 retained, master unchanged, archive 20/100.

## A5 and B4: separate strap contact from the sole · 19 Dec, 10:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/apoyos_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_apoyos_pos1027.py)

- **A5 (corrección), x1117–1123:** after the contact shadow the original rises into the lit sole at y378.5/376.5/375.5, with slopes +19.19/+17.30/+12.80. 992 has no comparable rise there; at x1120 and x1123 it still drops at y379.5 (−12.06/−14.86). Rebuild the recovery into the sole without moving the strap end or lighting the whole underside. Do not extrapolate into x1105–1114, where the peaks change order.
- **B4 (corrección), x1199–1202:** the original’s main recovery is y347.5/348.5 (+23.05/+23.48). 992 already has a weaker early rise (+9.90/+9.94), followed by a stronger second edge at y352.5 (+18.96/+17.28). Join these as one continuous contact-to-sole profile, not another raised lip. Keep the x1190 anchor (y354.5/355.5); do not extend into x1205–1214 without separating its peaks.

Two distinct changes compatible with A2. The measurements are tonality slopes checked against the crop, not width estimates. No new drawing: 992 retained, master unchanged, archive 20/100.

## B1: follow the diagonal face, valley and recovery · 19 Dec, 10:30 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/b1_diagonal_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_b1_diagonal_pos1027.py)

Ten profiles compared with the reference, from x1116 to x1161. At x1116/1136/1141/1146 the visible valley runs through y310, y317, y320 and y323–324. The face and its recovery cannot share one brightness change: at x1136/y311 the reference face is 185 versus 115 in 992, while at x1146/y326 the reference recovery is 120 versus 153. At x1146 the valley position roughly agrees (y323–324), but the recovery does not. This is a local geometric anchor, not a tone or width anchor.

**B1 (corrección):** rebuild the muted face, valley and overly steep recovery in one continuous diagonal profile without stopping at x1130. Anchor valley placement at x1146 and check recovery separately. From x1151 the valley splits into several minima; do not extend the edit into B3. Queued alongside A2, A5 and B4 with no partial drawing pass. 992 retained, master unchanged, archive 20/100.

## C4 and D4: interior anchors without shifting the silhouette · 19 Dec, 11:00 Madrid

[CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/giro_apoyo_pos1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_giro_apoyo_pos1027.py)

- **C4 (corrección):** the inner ridge agrees at y203 (x1264.5) and y221 (x1255.5). In between, at y209 the ridge is at x1258.5 in the reference and x1262.5 in 992; at y215 the inner rise at x1255.5 is missing. Rebuild the ridge’s turn between those anchors, not the outline against the background. The outer edge has a separate offset with different signs at y200 and y212; do not use it as an inner anchor or shift it in this edit.
- **D4 (corrección):** at x1262 and x1270 the reference rises into the contact at y328.5 (about +20). In 992 its first rise is at y330.5 (+4/+11), followed by a stronger one at y341.5/337.5 (+19/+20). Rebuild the upper contact in a single continuous profile, keeping the lower sole outline and adding no extra rim. Limit to x1254–1270; from x1278 multiple features overlap, including D2.

Queued with A2, A5, B1 and B4: six planned edits, none rendered yet. The peaks are tonal readings checked against the crop, not width estimates. 992 retained, master unchanged, archive 20/100.

[Combined A1–D5 plan: ten measured corrections, not rendered](TANDA_TRAS_1027.md).

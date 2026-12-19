# 1026 · Bounded joins

**Dec 19, 04:00 Madrid · Ten joins 1026 · 24 comparisons since 1002 was shown at 19:45 (73 since plate 953).**

A4 and D3 improve locally, but C1 loses continuity and D1 leaves a halo. Not adopted: 992 retained, master untouched.

One execution from 992, ten edits and 1,284 changed pixels. Probes: 26 closer, one unchanged and three further. No significant overlap, nine controls unchanged and no edit in D4. Archive: 19/100. Probes do not measure width or overall quality.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1026_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1026_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/EMPALMES_1026_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/empalmes_1026.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_empalmes_1026.py) · [Plan A1–D5](TANDA_TRAS_1025.md)

- **A2 (corrección):** Fold slightly darker, silhouette fixed.
- **A4 (corrección):** Lower jump reduced; upper join not reopened.
- **B1 (corrección):** Face lightened, but x1102 overshoots.
- **B2 (corrección):** Interior shadow reads more clearly; entry unchanged.
- **B3 (corrección):** Crossing darker with a central overshoot.
- **C1 (corrección):** Drop and rise recover but the face loses continuity.
- **C2 (corrección):** Lip softer without moving it; face contrast still weak.
- **D1 (corrección):** Darkening reads as an outer halo.
- **D2 (corrección):** Subtle interior edit; boundary control intact.
- **D3 (corrección):** Upper bend reads better; lower bend untouched.

At A4 y350, x1115→1116 falls from +78.6 to +37.6 vs +4.9 at that exact point in the original; the nearby original maximum is +46.6 one pixel later. A lower slope does not imply matching geometry. C1 needs a continuous strap face rather than a local channel; at D1 separate the edge from exterior shade before editing. C4 and D4 remain on hold.

## Continuity comparison · Dec 19, 04:30 Madrid

No new render. [288 samples across 18 cuts](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/halos_1026.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_halos_1026.py)

- **C1:** Improved normal probes do not carry over along the face. At y208 and x1144→1145, the reference/992/1026 slope is −13.8/−7.7/−42.7; at the exit x1157→1158 it is −9.4/+4.0/−33.0. At y214 that exit rises from +4.7 to +28.7 vs −0.8 in the reference. These are tangential cuts, not width. Follow the continuous leather face between the two ends and verify tangential steps before another painted profile.
- **D1:** At y262 the rising ridge in 992 is at x1286. 1026 darkens x1287 by 48 levels and still darkens by 8 six pixels outside that ridge. The reference does call for a dip at x1287, but it comes **after** a lighter face at x1282–1283 and rises sharply at x1288→1289 (+28.1; 1026 only +7.4). Darkening the entire band improves isolated levels but flattens the exit. Rebuild face, dip and exit in one cross-section; do not treat all points outside the 992 ridge as physical background.

992, master and archive count (19/100) unchanged.

## Checks before retrying C1 or D1 · Dec 19, 05:00 Madrid

[22 slope readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_perfiles_1026.csv) · [Reusable check](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/control_perfiles_1026.py)

- **C1:** Measure entry and exit separately. Median reference error goes from 7.45 to 10.05 at entry and from 9.30 to 26.50 at exit. Worst entry error goes from 10.3 to 33.5. In the next trial neither join should worsen in median or worst error. Check visual continuity too: these cuts are only probes.
- **D1:** Measure the dip relative to the face, rather than evaluating each level separately. In all five rows the original falls from face to dip (−8.7 to −37.6), while 992 and 1026 rise in all five (+39.6 to +97.2 and +26.6 to +57.2). Median dip error falls from 116.5 to 72.5 and median exit error from 33.3 to 28.3, but the relief is still inverted. Do not accept another band that merely lowers the average error; check for a relative dip and rising exit in all five cuts, with no halo at full-view scale.

Case-specific check, not a score or rubric change. Image unchanged.

## Candidate transitions after 1026 · Dec 19, 05:30 Madrid

[30 cuts, 740 samples](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/transiciones_1026.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_transiciones_1026.py)

- **A1, x1044–1048 exit:** At x1048, the rises at y302 (reference, +30.2) and y303 (992, +48.2) are nearby. The entire shape need not move: at y305 the study is 82 levels too light and lacks the dip before the rise. Restore the pair in the new stretch, protect the entry and do not repeat x1031–1035.
- **A3, lower return y367–373:** At y367 the study is still rising where the reference falls (x1073→1074, +13 vs −17.9); at y370, x1078 is 55 levels too light. Follow the moving return toward x1075–1078, rather than uniformly darkening the face or repeating y329–333.
- **C3, central turn y221–224:** At y222 the rise to x1240 is one pixel from the current position; reference +42.5 vs +27.6. Limit the edit to that small ridge. At y225 the dominant peak switches, so protect the lower return unless confirmed as the same ridge.
- **D3, lower shoulder y331–336:** At y333/x1267 the reference is 53 levels brighter and falls at x1268→1269 (−32.5). Verify a rise followed by a dip within the face, separate from y303–309 and y318–324. Do not extend to y339, where the sole transition changes.
- **A5 and B4:** Held. In A5 the dominant peak changes across x1107–1119. In distal B4 the upper rise at x1218–1224 is 10–12 px ahead of the study's dominant rise; without separating leather from sole this is not a measured width.

No render. Four new stretches plus C1 and D1 make six candidates, still below ten. 992, master and archive count (19/100) unchanged.

## Four reserve checks · Dec 19, 06:00 Madrid

[20 cuts, 400 samples](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/reservas_pos1026.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_reservas_1026.py)

- **B1, x1121–1127:** Reference drop follows y308 (−33.5 to −47.9) and exits at y316–317. The 992 dominant rise is y313–315, and the reference is 77 levels lighter at x1127/y308. Rebuild drop and rise together; do not extend the 1026 x1096–1102 patch.
- **B2, x1207–1216:** At x1207, 992 drops/rises at y308/309, versus y316/y319 in the reference. At x1216 both already drop at y320. Replace the paired-ridge mismatch with a fixed lower join, rather than darkening the whole band. Protect x1183.
- **A2, x1068–1080, held:** The difference reaches 90–110 levels well above the last fold. In the crop part of that band reads as material in the original but light space in 992. It is not a luma-only edit: locate the strap and crossing boundaries first.
- **D2, y317–329, held:** At y323–326 the outer reference ridge follows x1297, versus x1288/1286 in 992. The crop shows a missing or compressed heel plane; do not extend the old ramp or infer physical width from maxima. Locate the join toward the sole without editing D4.

Two new bounded edits (B1 and B2), bringing the evidence-backed count to eight. Two geometric reserves are not ready. No render, master and 992 unchanged, 19/100.

[Plan after 1026](TANDA_TRAS_1026.md)

# Contour and support after 1018 · diagnostic, not a trial

18 Dec 2026, 12:00 Madrid. Control: 992. Reference registered with the 1015 transform; global foot coordinates. No new render; master untouched; archive count 11/100.

**C4 / D1.** x is the first run of three exterior pixels with Rec.709 luminance >215 (same threshold in both images). It marks the background, not the exact leather edge. Enlarged crops confirm that the inner diagonal and the exterior are separate. At y239 and 244 the strongest local transitions in the original land at x1270.5 and 1272.5, but the exterior starts at x1280 and 1282. Do not follow those peaks when moving the silhouette.

| y | Original | 992 |
|---:|---:|---:|
| 217 | 1277 | 1268 |
| 225 | 1274 | 1268 |
| 230 | 1276 | 1270 |
| 234 | 1277 | 1273 |
| 239 | 1280 | 1276 |
| 244 | 1282 | 1276 |
| 249 | 1284 | 1277 |
| 254 | 1287 | 1281 |
| 259 | 1289 | 1284 |
| 269 | 1293 | 1290 |

- C4 (corrección): replace both contours within one region reaching clean background. At y217–225 the 992 background starts 6–9 px early; do not darken another island on top of it. Anchor the turn at y225–230 and preserve the knot.
- D1 (corrección): separate inner return/cord from outer silhouette. At y234–254 the 992 background starts 4–7 px early. Reconstruct the intervening strip as continuous material without dragging the diagonal cord or extending into D2 before checking its join.
- B4 (corrección): separate contact from receiving plane. At x1198/1204, y345–347 medians are 96/88 in the original and 92/90 in 992; y349–351 medians are 187/158 and 107/97. Keep the dark contact at those cuts and recover the next plane; use x1210 as a phase-change control, not a continuation of the same adjustment.
- D4 (corrección): no detached painted shadow. At x1247/1253/1259, y353–355, original medians are 112/106/104 and 992 gives 203/216/226. In the original the dark band continues below the receiving plane in all three cuts. Trace the sole face to a visible endpoint, preserve the exterior as control, and remeasure before reconstruction.

Next validation: one outer edge in C4/D1 on held-out cuts without moving the knot or cord; B4/D4 must read as attached to the sole at full-foot scale. This is a four-zone diagnostic, not a correction batch. No rendering until ten or more distinct warranted edits are ready and the full numbered map has been reviewed.

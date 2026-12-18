# Why edge and support failed in 1019

18 Dec 2026, 14:00 Madrid. Diagnostic of the registered original, 992 and 1019. No repaint or new trial counted. 992 retained, master untouched, archive count 12/100.

## C4 and D1: the error is at the displacement joins

First exterior run of three pixels above 215 after a three-row vertical median; this marks background, not leather width. x is on the global grid.

| y | Original | 992 | 1019 |
|---:|---:|---:|---:|
| 198 | 1275 | 1279 | 1279 |
| 204 | 1277 | 1277 | 1277 |
| 212 | 1279 | 1273 | 1279 |
| 220 | 1275 | 1266 | 1276 |
| 249 | 1284 | 1277 | 1284 |
| 254 | 1287 | 1281 | 1287 |
| 256 | 1288 | 1282 | 1288 |
| 258 | 1289 | 1284 | 1286 |
| 260 | 1290 | 1285 | 1285 |
| 268 | 1293 | 1290 | 1290 |

- **C4 (corrección):** from y198 to 204, 1019 goes from x1279 to 1277 where the original goes from 1275 to 1277. The center improves, but the upper join reverses direction. Look for an anchor before y198 with a compatible tangent; do not add another interior knot to chase the threshold.
- **D1 (corrección):** from y256 to 260, 1019 moves back 3 px while the original advances 2 px. Resampling reverts too soon to 992, which itself advances by 3 px there. Reject a slope reversal in this section. Measure the whole D1–D2 join and protect the diagonally running cord as its inner boundary. D2 is not a separate correction without more evidence.

## D4: the continuous face is missing, not just a shadow

Five-column median and 1.35 px smoothing. y is the pixel before the strongest local luma change. Each sample identifies an upper fall and lower rise in the original.

| x | Original: upper fall / lower rise | 992: early rise | 1019: early rise / added fall |
|---:|---|---:|---|
| 1245 | 343 / 361 | 348 | 341 / 345 |
| 1251 | 342 / 362 | 345 | 344 / 349 |
| 1257 | 343 / 362 | 343 | 343 / 347 |
| 1263 | 338 / 359 | 340 | 340 / 344 |
| 1269 | 336 / 357 | 337 | 337 / unchanged |

- **D4 (corrección):** 1019 preserves the early rise and then darkens a separate lower section, leaving a visible gap. Before choosing another donor, reconstruct one continuous band between the upper fall and lower rise, using anchors outside x1245–1269. Use x1263–1269 to verify continuity into the heel turn instead of faking a join by fading out before x1269. Separate the cast shadow on the cloth afterwards. If leather and cloth cannot be distinguished at both ends, do not render another stain.

These three findings are preparation, not a repeat of the previous trial. Justify the remaining compatible edits and review the full numbered map before one new output.

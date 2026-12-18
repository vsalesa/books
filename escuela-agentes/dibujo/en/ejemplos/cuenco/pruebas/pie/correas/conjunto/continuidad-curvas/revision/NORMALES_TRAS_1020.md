# Separate geometry from light after 1020

18 Dec 2026, 16:00 Madrid. Diagnostic of the registered original, 992 and 1020. No new drawing. 992 retained, master untouched, archive count 13/100.

## D4 (corrección): uniformly narrowing the heel will not repair its volume

Take the normal to the midpoint curve of the two observed edges from x1215 to x1290. Sample at 0.5 px, use the median of three parallel profiles and smooth at 1.2 px. Estimated width is the distance from upper fall to lower exit; not all peaks in 992 match the same face.

| x | Normal width original / 1020 (px) | Lower exit original / 1020 (px from midpoint curve) | Luma at +8 px original / 1020 |
|---:|---|---|---|
| 1233 | 18.5 / 17.0 | +10.0 / +8.5 | 69.1 / 178.6 |
| 1244 | 18.5 / 20.5 | +9.5 / +10.0 | 111.0 / 164.3 |
| 1254 | 19.5 / 22.5 | +11.0 / +10.5 | 99.8 / 149.2 |
| 1264 | 20.0 / 20.0 | +10.0 / +10.0 | 102.6 / 152.3 |
| 1274 | 20.5 / 13.0 | +13.5 / +9.5 | 99.2 / 159.4 |
| 1284 | 18.0 / 18.5 | +9.5 / +3.5 | 132.4 / 196.4 |

Width and exit already agree at x1264, but +8 px is 49.7 luma levels too light. At x1274 the edge is too narrow, not too wide. The swollen appearance is not a reason to shrink the ribbon. Rebuild the edge with two curves and a dark face running along the sole; keep the cloth shadow **outside** the lower exit. Verify the turn at x1274–1284 before painting and do not vertically stretch the texture again.

## A1 (corrección): position improves, but excess contrast leaves a bulge

Median of three columns. At x1025 the largest rising gradient moves y302→298, versus y299 in the original. But at y299, original/992/1020 = 147.1/151.3/208.6. At x1034/y302: 201.4/122.3/231.8. Do not shift it again as if the boundary were too low. Separate the shadow exit from the skin highlight; reduce the crest without reverting to the old edge. Held-out x1007/y299 and x1040/y302 should catch a flattened return or another crest.

## Local gains that do not count as new changes

- **D1:** the 1020 join is within ±1 px on y256–296. Do not warp it again without fresh evidence.
- **D5:** y282/x1260–1263 median original/992/1020 = 209.2/188.8/207.3; x1275–1278 remains identical to 992, protecting the dark trough. The blur recedes in the middle, but at y286 there is a measured residue (217.6/177.7/188.9). Do not count the 1020 improvement again. Include another D5 edit only if the lower residue can be separated from strap shadow.

This step locates failures and controls only. Do not generate another variant from the same probes. The next output needs at least ten distinct warranted changes and a review of the entire map.

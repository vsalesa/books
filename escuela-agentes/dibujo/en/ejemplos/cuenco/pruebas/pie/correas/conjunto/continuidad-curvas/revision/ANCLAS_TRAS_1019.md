# Join anchors and heel blur after 1019

18 Dec 2026, 14:30 Madrid. Registered original and 992; 1019 did not touch D5 skin. No repaint. 992 retained, master untouched, archive count 12/100.

- **C4 (corrección):** at y182/185/188/191/194/197, exterior x is 1265/1270/1273/1275/1275/1275 in the original and 1267/1272/1274/1277/1279/1279 in 992. The turn diverges before y198; do not pin that point or y194 as the immutable start. Find a shared tangent near y185–188 and transition gradually to the y191–197 plateau. Do not freeze the inner-face x coordinate.
- **D1–D2 (corrección):** the useful join is lower, not at y259. At y260/266/272/278/284/290/296/302, original x is 1290/1292/1294/1295/1296/1296/1295/1294; 992 is 1285/1289/1291/1293/1294/1295/1295/1294. Continue one smooth curve until both coincide, then keep y296–302 fixed. Do not count D2 as another change merely for sharing the join.
- **D5 (corrección):** at x1255–1258 and x1260–1263, taking the vertical 3-pixel and horizontal 4-pixel medians, original y274 shows 208.8/213.2 versus 992 at 186.2/185.7; y282 shows 216.9/212.0 versus 190.8/190.3. This skin strip between cord and leather is a candidate for blur removal. The real trough lies further right: x1275–1278 gives 108.8 and 97.3 in the same rows. Protect x≥1267 and the cord edge, and do not erase the trough. Use y302 as the lower control: x1260–1263 gives 202.0/200.3, which needs no lightening.
- **D4 (corrección):** the sole face spans 16–23 px in these vertical sections, not its normal width. The shadow on the cloth follows the lower exit. Original falling then rising peaks, 5-column median, 1.35 px smoothing, bounded to the visible face:

| x | y superior / upper | y inferior / lower | Δy |
|---:|---:|---:|---:|
| 1215 | 351 | 370 | 19 |
| 1223 | 352 | 368 | 16 |
| 1231 | 346 | 365 | 19 |
| 1240 | 344 | 363 | 19 |
| 1250 | 342 | 361 | 19 |
| 1260 | 339 | 362 | 23 |
| 1270 | 335 | 357 | 22 |
| 1280 | 334 | 353 | 19 |
| 1290 | 327 | 347 | 20 |

The ribbon must join the existing face on the left and close at the heel turn on the right. x1290 is a weak rising anchor (5.8 luma levels per pixel versus 12.6 at x1280); do not extrapolate its slope. The region extends outside the x1241–1269 rectangle used in 1019. Use x1215–1223 for the B4/D4 face merge and protect the upper B4 contact as a separate control.

The contour markers use the first exterior run of three pixels above 215 after a three-row vertical median. None proves visual quality in isolation. Before another output, complete ten genuinely different edits, review the entire map and compare the full foot.

# Microstudy of the weave under the sole

**Before painting.** Use point 7 of the [prior analysis](../../../../../documentacion/ANALISIS_PREVIO_CUENCO.md) and the [technique plan](../../../../../../../skills/copiar-por-observacion/PLAN_TECNICAS.md) filter. The aim is not to remake the folds but to replace an overly regular pattern in a small patch of blanket. In the original under the sole, compact sections alternate with barely visible threads; markings on the rising face curve and fan out. In the base, the repeating pattern looks like a zipper even where light or the turn of the surface should break it. On the [Met wool piece 90.5.159](https://www.metmuseum.org/art/collection/search/443645), two directions are visible and thread visibility varies locally. It is a flat piece: it tells us nothing about our relief, period, lighting or motifs. No source pixels are traced.

**Technique to borrow:** two families of short strokes that follow the turn, with non-repeating gaps; compress their spacing and lower contrast where the cloth dips. First reduce only the density of the inherited hatching. Compare at the same width and also look at thumbnail size. Broad lighting, the outline, transparency, the sole, stones, cord, fringes and the entire ground remain fixed. Gravel is reviewed separately: scale and grouping first, then contact shadows, without copying the blanket pattern.

## Result

The first pass removed the repetition but left a soft blotch. Definition was restored with fewer strokes, some longer and darker, without strengthening the valley or dulling the highlight. The second pass shows broken fibers and less of a zipper effect in the crop; the marks still read as loose fibers rather than interwoven threads. The original weave forms groups that bend together along the crest: the next problem to solve, not resolved here. Not integrated into the master.

Verification: 20,285 visible pixels changed between x942–1215 and y378–527; 95th-percentile difference 19/255; at broad value scale (sigma 6 px smoothing), maximum deviation 0.71/255. Identical alpha. Reproduce with Python, Pillow, NumPy and SciPy: `python pruebas/pie/suela/canto-y-capas/scripts/estudio_trama_bajo_suela.py base.ora --reference original.png --out trama`, from the composite pinned at `30e1717b7d28f7c264270852b6bb8d246e3332ad`. Crop the equivalent area in the original and the trial and scale without stretching. The secondary reference was only observed; no source is included in the render.

## Status of the other passes

The folds are retained as an art trial, not as a faithful copy or an edit to the book. Gravel is covered in points 8–10 of the prior analysis: the composite already has a first trial; size and density grouping around the edge and stone contact still need work before adding more grain. Review this in a separate pass with the blanket frozen.

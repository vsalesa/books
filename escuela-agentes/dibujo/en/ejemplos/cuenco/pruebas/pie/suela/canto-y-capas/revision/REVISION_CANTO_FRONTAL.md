# Front edge of the sole: review

## Thickness and fibers 491–493

**13 Dec., 14:00 Madrid session.** [50% original overlay, control and full foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_ESPESOR_FIBRAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_espesor_fibras.py). Run `python path/to/estudio_suela_espesor_fibras.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared with `pie-correas` at `4f57b0b1adb2705c058fe21d83fca9f68dc51c63`.

The RAG retrieved two earlier studies in which the same highlight ran all along the edge. The crop of control 452 confirms two bands of regular thickness and a dominant white seam. The reference alternates compressed passages, notches and long fibers; the bright line disappears in several sections. This trial changes only the face below the stitching. It does not incorporate reference pixels.

- [x] **Untouched areas:** zero pixels changed outside the mask. Stitching, toes, straps and outer contour unchanged.
- [ ] **491, planes of different thickness:** local value separation, but a band still runs parallel to the stitching at full-foot scale. L5c (0.59 nominal).
- [ ] **492, intermittent wear:** variation shows in the crop without changing how the shape of the edge reads. M4a (0.50 nominal).
- [ ] **493, grouped fibers:** some strands show in the crop, but the white trim still dominates on reduction. M1c (0.80 nominal).
- [ ] **Next:** first test two well-anchored interruptions in seam highlights, alternating stitch root and visible thread. Keep the stitch count and do not add more fibers until the relief reads at full-foot scale.

Effective weights not set. Keep 452; scores, master and straps unchanged.

## Stitch highlights 494–496

**13 Dec., 14:30 Madrid session.** [50% original overlay, control and full foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_PESPUNTE_TRAMOS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_pespunte_por_tramos.py). Run `python path/to/estudio_pespunte_por_tramos.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared with `pie-correas` at `984a9a9dcdd9f83bd09dfdc5eacd1120f2a1b92e`.

The RAG retrieved the pending test and its current review. The original and control show that the thread is not the only issue: a continuous highlight in the leather connects the stitches. This trial protects the contour and stitch positions. It only reduces highlights in two sections without layering in reference material.

- [x] **Protected areas:** no differences outside the mask. Toes, straps and outer contour unchanged.
- [ ] **494, reduce peak highlights:** some lights are dimmer, but the line beneath the stitches still connects the front edge. L5c (0.59 nominal).
- [ ] **495, alternate glints and roots:** the difference disappears on reduction; the thread does not gain convincing thickness. L2g (0.45 nominal).
- [ ] **496, soften thread and adjacent line in the same sections:** more visible change in the crop, insufficient in the full foot. M2d (0.80 nominal), without double counting L5c.
- [ ] **Next:** after two sessions without an improvement at full-foot scale, leave the edge open and return to one area of A's leather. Do not change the path or reopen C.

Effective weights not set. Keep 452; scores and master unchanged. Comparison 491–493 was shared on request at 14:06 Madrid.

## Grain below the sole stitching 512–514

**13 Dec., 18:30 Madrid session.** [Crop, overlay and full foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_GRANO_CONTACTO_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_grano_canto_suela.py). Run from prepared pie-correas staging with the same inputs as 491–493.

Grouped pores with short lit lips gave texture in the crop, but the original has elongated, interlocking relief. At full-foot scale the tentative grain either vanishes or reads as dark stains; the bands and stitching still dominate. Retain 452.

- [x] **Protected:** no changes outside the test mask. Stitching, outline, toes and straps remain untouched.
- [ ] **512:** pores alone read only in the crop. M1c (0.80 nominal).
- [ ] **513:** small clusters add relief but the lit lips disappear when reduced. L2g (0.45 nominal).
- [ ] **514:** stronger clusters look like dark stains rather than compressed leather. M4a (0.50 nominal); no double penalty.

Next: test a few oblique groups of compressed fibers with quieter intervals, instead of increasing pore contrast. B and the other straps remain unchanged. No effective weights assigned. Scores and master unchanged.

## Compressed fibers at the front edge 515–517

**13 Dec., 19:00 Madrid session.** [Crop, overlay and full foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_FIBRAS_COMPRIMIDAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_fibras_comprimidas_suela.py). Run from prepared pie-correas staging with the same inputs as 491–493.

The oblique fiber clusters avoid the dark spots of 514. Even the strongest test still reads as regular parallel bands at full-foot scale, not as the broken, layered edge of the reference. Keep 452.

- [x] **Protected:** zero changes outside the mask; stitches, sole outline, toes and straps untouched.
- [ ] **515:** isolated fiber relief is too slight at full-foot scale. M1c (0.80 nominal).
- [ ] **516:** compression adds readable short breaks in the crop, not in the full foot. L2g (0.45 nominal).
- [ ] **517:** wider relief reinforces regular bands instead of breaking their continuity. L5c (0.59 nominal); no double penalty.

After two approaches without a full-foot gain, leave the sole open and rotate to one visible stitch segment on strap A. Keep its leather silhouette and C untouched. No effective weights assigned. Scores and master unchanged.

## Offset layers on the front edge 560–562

**14 Dec., 03:00 Madrid session.** Offsetting the layers breaks their parallel appearance in the crop, but the band still looks uniform in the full foot. In 560 and 562, resampling also drags highlights beneath the stitching. Retain 452.

[Offset layers on the front edge 560–562](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_CAPAS_DESFASADAS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_capas_desfasadas.py).

- [x] **Verified:** 1,026, 937 and 1,333 pixels changed within the inner mask. The stitch line and outer outline did not move.
- [ ] **560, rejected:** the upper layer drags highlights beneath the stitches and reads as wavy piping.
- [ ] **561, rejected:** lower-layer variation does not change the full-foot read.
- [ ] **562, rejected:** offsetting both layers retains the banding and drags the piping.
- [ ] **Pending:** keep the lower-layer gaps separate from the stitching in the sampling area as well as in the output mask.

Rubric v2: L5c (0.59 nominal), where edges are firm, soft or lost; M4a (0.50), wear placed according to its cause. No double penalty, effective weights, or changes to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `1759b928d653696117aa530c56f79a05c228507f`.

    python /path/to/estudio_suela_capas_desfasadas.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Lost edges in the lower layer 563–565

**14 Dec., 03:30 Madrid session.** The lost edges no longer drag stitch highlights, but barely break the bands in the full foot. No variant adopted; retain 452.

[Lost edges in the lower layer 563–565](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/imagenes/PIE_SUELA_BORDES_PERDIDOS_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/scripts/estudio_suela_bordes_perdidos.py).

- [x] **Verified:** 299, 430 and 454 pixels changed within the lower layer. Both sampling and output exclude stitching; the outline remains intact.
- [ ] **563, rejected:** the two lost edges are almost imperceptible when reduced.
- [ ] **564, rejected:** the third interruption does not break the continuous band.
- [ ] **565, rejected:** stronger softening affects the edge in the crop without recovering the irregular appearance of the reference.
- [ ] **Pending:** leave the edge open; do not keep increasing blur over the same bands.

Rubric v2: L5c (0.59 nominal), firm, soft or lost edge; M4a (0.50), wear consistent with its cause. No double penalty, effective weight calculation or changes to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `d3429077f9bd7c660ab6ea4fd2443cf39ff05a66`.

    python /path/to/estudio_suela_bordes_perdidos.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

# Instep, heel and sole 587–589

**14 Dec., manual review started at 06:39 Madrid.** 589 breaks up part of the shine on A, partly separates heel leather, and makes the sole edge less uniform. At foot scale the heel and sole still appear banded; the wear on A does not read as natural leather. Retain 452; 585 remains the volume control.

[Instep, heel and sole 587–589](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_COTEJO.jpg) · [Separate view: changes in red against 585](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_CAMBIOS.png) · [Microcrops](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_MICRORRECORTES.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_cuero_suela.py).

1. **587 · Instep:** wear shadows and highlights interrupt part of the reflection. They still read as soft marks on a smooth face.
2. **588 · Heel and sole:** I restored a plane on the rear strap, separating it from the footbed. On the sole I varied values below the topstitching. At final scale the heel still has a bright strip and the sole remains banded below.
3. **589 · All three together:** the instep change is visible in the whole foot, but no zone matches the finish of the reference. Not adopted.

- [x] **Verified:** disjoint masks and fixed geometry. In 589, 1,881 pixels change on A, 288 on the heel leather, 198 next to the contact point and 728 on the lower sole edge. Red changes are measured against 585, not against 452 or the reference.
- [ ] **A:** surface planes and texture; stitching and fibers assessed separately.
- [ ] **D:** distinguish leather, footbed, and contact without outlining the hidden portion.
- [ ] **Sole:** distinguish layers, texture, thickness, and topstitching.
- [ ] **Overall readability:** no variant is accepted.

**Next:** Reduce the bright heel line, turn the marks on A into irregular surface planes, and break up the sole edge without repainting the topstitching. Thread and the other straps remain pending.

Rubric v2: A, L2d (0.67 nominal), M3b (0.80); D, L5c (0.59), P5a (0.40); sole, M1b/M2c (0.80 each). No overlap penalties, effective weights not calculated and scores unchanged. Pinned FTS5; the criterion missing because of the budget was read directly in the rubric. Reviewed the reference and the sheet with 50% overlays; no QMD.

Prepare `pie-correas` in an empty external directory (`d97c366ccc8bf524d24527daa15c1f2c71b1815b`).

    python /path/to/estudio_conjunto_cuero_suela.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py

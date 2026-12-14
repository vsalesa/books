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

## Interrupted edges on instep, heel and sole 590–592

**14 Dec., 07:00 Madrid session.** In 591 the instep highlight is broken up, but the shadows read as blotches. Reducing the heel line and breaking up the sole edge are noticeable enlarged, not in the full foot. No variant adopted; 452 remains the retained base.

[Interrupted edges on instep, heel and sole 590–592](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_COTEJO.jpg) · [Separate view: changes in red against 589](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_CAMBIOS.png) · [Microcrops](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_MICRORRECORTES.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_bordes_material.py).

- [x] **Verified:** disjoint masks; no edits to stitching on A, outline, skin, or outside the three areas. Against 589, 591 changes 1,828 pixels on A, 361 on the heel, and 818 on the sole.
- [ ] **590:** interrupts some of D’s highlight and rebuilds sections below the topstitching. Separation does not improve at whole-foot scale.
- [ ] **591:** adds A’s planes to both other areas. Highlights are less uniform, but the blotches on A do not describe the shape; not accepted.
- [ ] **592:** strengthening the heel and sole correction does not remove banding in context; finer interruptions still disappear.
- [ ] **Pending:** remap surfaces against the reference before adding more accents.

**Next:** Change method: before painting, map the visible D–footbed junction and both full sole layers; on A, distinguish wear from form shadow without intensifying the blotches. Keep the stitching protected.

Rubric v2: A, L2d (0.67 nominal), M3b (0.80); D, L5c (0.59), P5a (0.40); sole, M1b/M2c (0.80 each). No effective weighting or double penalty; no change to score or master. Pinned FTS5; verified sources the profile could not deliver directly, the reference, the 50% overlay and the full foot. No QMD.

Prepare `pie-correas` in an empty external directory (`1695318f68926da58727295d84ee1310eeebff84`).

    python /path/to/estudio_conjunto_bordes_material.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py

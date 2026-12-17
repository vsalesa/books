# Instep, heel and sole 587–589

**14 Dec., manual review started at 06:39 Madrid.** 589 breaks up part of the shine on A, partly separates heel leather, and makes the sole edge less uniform. At foot scale the heel and sole still appear banded; the wear on A does not read as natural leather. Retain 452; 585 remains the volume control.

[Instep, heel and sole 587–589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_COTEJO.jpg`) · [Separate view: changes in red against 585 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_CAMBIOS.png`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TRES_ZONAS_MATERIALES_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_cuero_suela.py`).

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

[Interrupted edges on instep, heel and sole 590–592 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_COTEJO.jpg`) · [Separate view: changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_CAMBIOS.png`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_BORDES_MATERIAL_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_bordes_material.py`).

- [x] **Verified:** disjoint masks; no edits to stitching on A, outline, skin, or outside the three areas. Against 589, 591 changes 1,828 pixels on A, 361 on the heel, and 818 on the sole.
- [ ] **590:** interrupts some of D’s highlight and rebuilds sections below the topstitching. Separation does not improve at whole-foot scale.
- [ ] **591:** adds A’s planes to both other areas. Highlights are less uniform, but the blotches on A do not describe the shape; not accepted.
- [ ] **592:** strengthening the heel and sole correction does not remove banding in context; finer interruptions still disappear.
- [ ] **Pending:** remap surfaces against the reference before adding more accents.

**Next:** Change method: before painting, map the visible D–footbed junction and both full sole layers; on A, distinguish wear from form shadow without intensifying the blotches. Keep the stitching protected.

Rubric v2: A, L2d (0.67 nominal), M3b (0.80); D, L5c (0.59), P5a (0.40); sole, M1b/M2c (0.80 each). No effective weighting or double penalty; no change to score or master. Pinned FTS5; verified sources the profile could not deliver directly, the reference, the 50% overlay and the full foot. No QMD.

Prepare `pie-correas` in an empty external directory (`1695318f68926da58727295d84ee1310eeebff84`).

    python /path/to/estudio_conjunto_bordes_material.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py

## Contact planes at heel and sole 593–595

**14 Dec., 07:30 Madrid session.** The new map separates heel and sole wall. In 594 the separation shows at whole-foot scale, but the D shadow still reads as a drawn seam and the front wall as a light band; fibres do not resolve that. 452 remains the retained base.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANOS_CONTACTO_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_planos_de_contacto.py`).

- [x] **Technical check verified:** the reference map guides but does not enter the painting; masks are disjoint, A and both its stitched edges are intact, and no pixels change outside D contact and front wall. In 594 they change by 233 and 1,416 pixels respectively versus 589. The red mask shows change, not improvement.
- [ ] **593 · Values without fibre:** establishes darker D contact and a sole wall thickness plane. The shadow is too continuous and the receiving plane does not read better.
- [ ] **594 · Values and directional fibre:** the accent between layers is visible at whole-foot size, but as a band. Fibre differentiates a few segments on enlargement and disappears when reduced. It is the crop example, not a candidate for integration.
- [ ] **595 · Stronger plane separation:** deepening contact and lightening the thickness plane accentuate the seam and the band effect.
- [ ] **Correspondence with the reference:** the reference has a light footbed above the stitching and a rough wall without such a dominant new stripe. The 50% overlay shows approximate heel registration: contact anchors, not just sole tip anchors, are needed. All three are study only. Other areas keep their status.

Rubric v2: D L5c (0.59 nominal), P5a (0.40); sole M1b and M2c (0.80 nominal each). No effective weighting calculated or duplicate penalty, no score changes. Pinned FTS5, anchored crop, diagnostic 50% overlay and full foot checked; no QMD.

**Next:** On D, correct the local registration and restore the light-receiving surface before deepening the contact. On the sole, rebuild the toe-bearing top and wall as separate planes rather than working only below the stitching. Instep A and its stitching were untouched and remain open.

Prepare `pie-correas` in an empty external directory (`dfef425106deb43e2ca13a0327bb51a47e8b48e4`).

    python /path/to/estudio_conjunto_planos_de_contacto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py

## Receiving planes beneath heel and toes 596–598

**14 Dec., 08:00 Madrid session.** 597 separates footbed from sidewall in the enlargement, but the light area sits too low relative to the toe contact. At the heel it almost disappears at full-foot size and does not anchor the strap as in the reference. No variant replaces 452.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PLANTILLA_CONTACTO_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_plantilla_contacto.py`).

- [x] **Technical checks:** heel, front footbed and sidewall are separate. In 597, 163, 600 and 1,227 pixels change respectively versus 589. Red flags changes, not improvements. Skin, strap A, both stitched edges and C remain untouched; the original is used only as reference.
- [ ] **596 · Receiving planes only:** the light area shows on enlargement but reads as piping above the stitch. At reduced scale it does not give the toes weight.
- [ ] **597 · Plane plus sidewall:** the intermittent treatment avoids 594’s new dark furrow, but still misses the original sole’s roughness and the heel support.
- [ ] **598 · Stronger wall and heel contrast:** barely gains legibility at full-foot size. The 50% overlay shows that the original light area has more depth between toes and stitch, not just more white. No integration.

Rubric v2: L5c (0.59 nominal), P5a (0.40), M1b and M2c (0.80 each). Pinned FTS5, checked crops and whole-foot view; no QMD. No effective weight calculated or duplicate penalty, scores unchanged.

**Next:** After two approaches without a whole-foot gain on D and the sole, move to B’s exit and A’s stitching on separate layers. D and the sole stay open: identify actual contact points before extending highlights. Keep A and C’s shapes.

Prepare `pie-correas` in an empty external directory (`30b63214f2a52c0ce899565317ba0eba27a8d7e3`).

    python /path/to/estudio_conjunto_plantilla_contacto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py

## A stitch anchors and B overlap 599–601

**14 Dec., 08:30 Madrid session.** 600 separates thread entry points on both edges of A, but they read as holes rather than stitches holding the leather together. Darkening B produces a wedge at the overlap; A’s light edge remains visible at whole-foot size. No variant replaces 452.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_COSTURA_SOLAPE_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_COSTURA_SOLAPE_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_COSTURA_SOLAPE_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_costura_y_solape.py`).

- [x] **Technical checks:** separate masks for B and both edges of A. In 600, 854 pixels change on B, 207 on A’s inner edge and 175 on its outer edge, versus 589. A’s face, C, D, skin, sole and contours are untouched; red indicates changes, not improvements.
- [ ] **599 · Paired anchors and B shadow:** both edges can be distinguished on enlargement, but the dark stitch ends dominate the exposed thread.
- [ ] **600 · Stronger stitch relief and less B shadow:** the crop example. The holes read more clearly, but the thread still does not join the leather; not integrated.
- [ ] **601 · Deeper shadow on B:** the shadow makes a more obvious wedge. The 50% overlay shows that the points at which B passes under A do not align with the reference. Darkening B alone does not correct the overlap.

Rubric v2: A, M2c and M2d (0.80 nominal each); B, P3a (0.50), L2d (0.67) as a turning diagnostic. Pinned FTS5; B’s evidence and controls, omitted by the profile’s budget, were opened directly. No QMD, effective weighting or duplicate penalty; scores unchanged.

**Next:** On A, draw the short bridge of thread joining two holes and its contact shadow first. On B, register the T-junctions on both sides of the overlap before distributing values across the two faces; do not deepen the wedge. The sole and D stay open.

Prepare `pie-correas` in an empty external directory (`5793e23fd3db5b98ef79f3444c6ffd6d83cae0ba`).

    python /path/to/estudio_conjunto_costura_y_solape.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py

## Thread bridges and overlap anchors 602–604

**14 Dec., 09:00 Madrid session.** In 603 the thread reads as a span between anchors on enlargement, but disappears at whole-foot size. The overlap avoids the earlier dark wedge, although a bright line remains between the straps. No variant replaces 452.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PUENTES_CRUCE_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PUENTES_CRUCE_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_PUENTES_CRUCE_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_puentes_y_cruce.py`).

- [x] **Technical checks:** in 603 versus 589, 225 and 179 pixels change on the edges of A, 108 on its edge near the overlap and 738 on B; masks are separate. C, D, skin, sole and contours are untouched; red marks changes. Local reference registration uses two approximate anchors and is for comparison only.
- [ ] **602 · Bridges with no extra fibres:** the exposed thread is more continuous than in 600 when enlarged, but does not read at foot size.
- [ ] **603 · Bridges and short fibres:** the extra fibres blend into the edge when reduced. It is the crop example, not a candidate for integration. Lightening B’s face avoids 601’s wedge, but the bright edge between the masks keeps displacing the overlap.
- [ ] **604 · Stronger values on both planes:** reinforces A’s edge without recovering the observed volume at the overlap. No hidden section is repainted and the variation is not integrated.

Rubric v2: A, M2b and M2d (0.80 nominal each); A–B overlap, P3a (0.50), L5c (0.59). Pinned FTS5; B’s controls and comparisons omitted by the budget were checked directly. No QMD, effective weighting or duplicate penalty; scores unchanged.

**Next:** Keep stitching and overlap open: study the leather across A’s whole visible face and B’s distal half, without repeating lines or dots. Separate wear from form contrast and check it on the whole foot before returning to stitching. D and sole remain open.

Prepare `pie-correas` in an empty external directory (`1be26596a9e25a4c67cc64c7e41914ce79a505c1`).

    python /path/to/estudio_conjunto_puentes_y_cruce.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_costura_y_solape.py

## Wear in the visible faces of A and B 605–607

**14 Dec., 09:30 Madrid session.** For the first time on these two faces the finish change is clear at reduced size, but A looks like a dark patch and B looks speckled. The reference spreads wear through the turn and leaves quieter areas. No variant replaces 452.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CARAS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CARAS_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CARAS_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_desgaste_caras.py`).

- [x] **Technical checks:** in 606, 2,062 pixels change on A and 1,063 on B versus 589. No hidden B face or tip is invented; stitching, contours, skin, C, D and sole are untouched. Crop, 50% overlay and full foot checked. Red marks changes, not improvements.
- [ ] **605 · Value and grain without creases:** identifies the worked surface, but A is already too clearly delimited by the mask edge.
- [ ] **606 · Abrasion with small directional creases:** removes the uniform finish, but A’s relief reads as an added patch. B loses some of its smooth gloss at the cost of speckle that does not read as part of the turn.
- [ ] **607 · More texture, less modelling:** grain stands out even more than volume. None of the studies is integrated.

Rubric v2: A, M1b and M3b (0.80 nominal each); B, L2d (0.67) and M2b (0.80). Pinned FTS5; B’s controls and comparisons omitted by the budget were checked directly. No QMD, effective weighting or duplicate penalty; scores unchanged.

**Next:** Work on the extent of wear first: map shoulder, turn and seat on A and B using patches of light that do not track the mask edge. Then try medium-sized marks that explain abrasion, with fine grain only as a finishing layer. Keep stitching and C, and the open checks for D and sole.

Prepare `pie-correas` in an empty external directory (`f2bef7d965d32d249f3840de2d03e525c0cf9f4c`).

    python /path/to/estudio_conjunto_desgaste_caras.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_costura_y_solape.py

## Wear following the turn of A and B 608–610

**14 Dec., 10:00 Madrid session.** 609 removes the dark patch from the earlier studies, but replaces it with a continuous highlight that looks like polished leather. B’s highlight also runs too far. Whole-foot correspondence with the reference does not improve, and 452 is retained.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CURVATURA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CURVATURA_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_DESGASTE_CURVATURA_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_desgaste_curvatura.py`).

- [x] **Technical checks:** in 609 versus 589, 2,203 pixels change on A and 1,182 on B. The masks do not cross; stitched edges, skin, C, D and sole remain protected. Red flags changes, not improvements.
- [ ] **608 · Wear with no grain:** medium-sized marks do not break the long highlight; at a distance the material looks smoother.
- [ ] **609 · Wear with restrained grain:** removes 606’s patch on A and speckles on B. A light band still dominates the turn in the crop, with no better reading when reduced.
- [ ] **610 · More restrained values:** lowers intensity but does not break the continuous highlight. The 50% overlay shows short areas of light separated by matte leather in the reference, not a lengthwise highlight. No trial is integrated.

Rubric v2: A, M1b and M3b (0.80 nominal each); B, L2d (0.67) and M2b (0.80). Pinned FTS5; B’s controls and comparisons omitted by the budget were checked directly. No QMD, effective weighting or duplicate penalty; scores unchanged.

**Next:** After two approaches to the faces, rotate to sole and heel without adding stripes or noise: locate real light and dark contacts in three cross-sections first. Keep short, muted highlights on A and B open and retain strap paths and stitching.

Prepare `pie-correas` in an empty external directory (`eccbd8b8c44019a251b3a55b139ef70076aa97b3`).

    python /path/to/estudio_conjunto_desgaste_curvatura.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_costura_y_solape.py /path/to/estudio_conjunto_desgaste_caras.py

## Cane-like sole, worn leather and crossed stitches 611–613

**14 Dec., live review from 10:27 Madrid.** I started from 589, which Víctor pointed out. In 612 I lift the broad shadows on the instep and heel, draw curved stitches that cross, and replace some of the sole bands with fibres. The sole wall is less flat, but its fibres still run too long and the leather lacks the wear in the reference. 452 remains the retained base.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CANA_CUERO_COSTURA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CANA_CUERO_COSTURA_MICRORRECORTES.png`) · [Changes in red against 589 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CANA_CUERO_COSTURA_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_cana_cuero_y_costura.py`).

- [x] **Technical checks:** in 612 versus 589, 2,657 pixels change on A’s face, 378 in its stitching zones, 1,457 on the front sole wall and 314 on the heel leather. Skin, contours, C and sole stitching are preserved. Red flags changes, not improvements.
- [ ] **611:** lifts A and adds front fibre relief; the heel is unchanged.
- [ ] **612:** lifts heel values without lightening skin. The crossings on A are visible in detail but still do not read as thread entering and exiting the leather. Sole texture can be seen at whole-foot size, but fibre thickness and direction are still too uniform.
- [ ] **613:** further lightening the leather and heel does not clarify where it rests. There is still no replacement for 452.

Rubric v2: A, L2d (0.67 nominal), M3b and M2d (0.80 each); fibre, M1b and M2b (0.80 each); D, L5c (0.59). Pinned FTS5; control and pending checks opened directly to complete the context. No QMD, effective weighting or duplicate penalty, score and master unchanged.

**Next:** On the sole, build short cane-like fibre bundles with ends, breaks and fibres lost in shadow, not more lengthwise streaks. On A, separate crossing stitches from the face texture and anchor their ends in the leather; transfer the finish to the other straps using their own lights and darks.

Prepare `pie-correas` in an empty external directory (`a960adbba9aff7ac33a3fa40d9bb31a4d913017a`).

    python /path/to/estudio_conjunto_cana_cuero_y_costura.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py

## Short fibre bundles and stitch anchors 614–616

**14 Dec., 11:00 Madrid session.** In 615, 612’s continuous streaks are gone: short bundles show at whole-foot size, but their dark ends read as oversized notches. A’s stitch anchors are clearer on enlargement and still do not read as thread at final size. 452 is retained.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_HACES_PUNTADAS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_HACES_PUNTADAS_MICRORRECORTES.png`) · [Changes in red against 612 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_HACES_PUNTADAS_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_conjunto_haces_y_puntadas.py`).

- [x] **Technical checks:** in 615 versus 612, 393 pixels change on A’s two stitched edges and 1,345 on the sole. A’s face, heel, other straps, skin and sole stitching remain untouched. Crop, 50% overlay and full foot checked; red marks changes, not improvements.
- [ ] **614 · Bundles with low-contrast stitches:** removes the single long grain on the front, but breaks stand out more than cane-like fibres.
- [ ] **615 · Anchors and crossings:** entry points begin to show in the crop, not in the whole foot. Bundles look cut into the wall rather than compressed together.
- [ ] **616 · Stronger endpoints and darker sole:** loses fibre detail at reduced size and moves further from the requested lighter value. No study is integrated.

Rubric v2: A, M2c and M2d (0.80 nominal each); sole, M1b and M2b (0.80 each). Repository checks and reference verified directly. No QMD, effective weighting or duplicate penalty, score and master unchanged.

**Next:** On the sole, reduce endpoint contrast and size, group several bundles under a common plane and restore the top ledge without touching the stitching. On A, partly hide some crossings behind the leather and vary their light instead of darkening all anchors. Heel and B remain open.

Prepare `pie-correas` in an empty external directory (`82d6ba8d33c399d9a7a2d035c3dd6d3b36d105d3`).

    python /path/to/estudio_conjunto_haces_y_puntadas.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py /path/to/estudio_conjunto_cana_cuero_y_costura.py

## Full sole wall from toe to heel 617–619

**14 Dec., live review from 11:10 Madrid.** Víctor saw the dark band and asked to extend the weave along the whole sole. In 618 I lightened the visible wall from toe to heel and extended short bundles through the middle and rear turn. The change shows at whole-foot size, not only in the crop. The heel still reads too evenly; not integrated, 452 remains the retained base.

[Full-foot and 50% comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANTO_COMPLETO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANTO_COMPLETO_MICRORRECORTES.png`) · [Changes in red against 612 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANTO_COMPLETO_CAMBIOS.png`) · [Reproducible script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_suela_canto_completo.py`).

- [x] **Technical checks:** 618 changes 4,056 pixels versus 612 inside the mapped wall. The initial limits were corrected with cross-sections of the contact area. Straps are kept and the unseen underside is not painted. Crops show the toe, middle and heel at matching scales within each comparison.
- [ ] **617 · Moderate lift:** helps the weave read along the wall, but the darker area beneath still carries more weight.
- [ ] **618 · Stronger lift:** selected to distinguish the value change from local texture. Continues through the toe and middle; the rear still reads sharper and more uniform than desired.
- [ ] **619 · More relief, less lift:** strands show on enlargement but some of the band Víctor wanted to remove returns.

Rubric v2: L5c (0.59 nominal), P5a (0.40), M1b, M2b and M2c (0.80 each). Repository checks and reference verified directly. No effective weighting calculated or duplicate penalty, score and master unchanged.

**Next:** Break up the continuous heel highlight and restore bundles of varying thickness and direction without darkening the whole sole again. Separate the woven plane from contact shadow. Leather and stitching on the straps are still open and were untouched in this review.

Prepare `pie-correas` in an empty external directory (`a2ac590778168762fe4fd8f7d90210cce8b7ba58`).

    python /path/to/estudio_suela_canto_completo.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py /path/to/estudio_a_masas_tonales.py /path/to/estudio_conjunto_cuero_suela.py /path/to/estudio_conjunto_bordes_material.py /path/to/estudio_conjunto_planos_de_contacto.py /path/to/estudio_conjunto_cana_cuero_y_costura.py /path/to/estudio_conjunto_haces_y_puntadas.py

## Sole fibers and contact 620–622

**14 Dec., 11:30 Madrid session.** Shorter bundles show in the midsole and heel at crop scale, but the continuous rim and parallel line under the stitching persist in the whole foot. The silhouette is unchanged, and the sole wall was not darkened again. Keep 618 as the sole control and 452 as the working baseline. Next: map the woven face separately from actual ground contact instead of adding another layer of grain to the rim.

[Comparison and 50% overlay · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_FIBRA_Y_APOYO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_FIBRA_Y_APOYO_MICRORRECORTES.png`) · [Red changes against 618 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_FIBRA_Y_APOYO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_suela_fibra_y_apoyo.py`).

- [x] **Technical checks:** 944 / 3,750 / 3,837 pixels change against 618 for 620 / 621 / 622, always within the visible sole wall below the stitching. No reference pixels were used as paint. Red indicates changes against 618, not against the original.
- [ ] **620 · Heel:** locally separates fiber and reduces some highlights. The continuous line holds in the whole foot.
- [ ] **621 · Midsole and heel:** shorter bundles with alternating shadows. Visible when enlarged, but read as two bands at smaller scale.
- [ ] **622 · Transition:** extends the change toward the toe without removing the 618 weave. Still reads as a rim in the whole foot; not adopted.
- [ ] **Pending:** rebuild the distinction between contact and sole wall; strap leather and stitching were not edited.

Rubric v2: tonal edge L5c (0.59); orientation, compression and continuity M2b/M2c/M2d (0.80 each); P5a (0.40) and L3g (0.40) are contact checks, with no double penalty for the same issue. Nominal weights, effective weights not computed, no score changes.

Prepare the `pie-correas` group in an empty external directory. Add the eight named scripts from the same commit or this review commit, and run there:

```bash
python estudio_suela_fibra_y_apoyo.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png estudio_a_cara_y_anclaje.py estudio_a_masas_tonales.py estudio_conjunto_cuero_suela.py estudio_conjunto_bordes_material.py estudio_conjunto_planos_de_contacto.py estudio_conjunto_cana_cuero_y_costura.py estudio_conjunto_haces_y_puntadas.py estudio_suela_canto_completo.py
```

## Light sole and midtone straps 623–631

**14 Dec., live review from 11:49 Madrid.** The woven side from toe to heel and the visible platform under the toes and heel are lightened separately. The four visible leather faces are lighter but stay below both sole planes in value. 631 is a value study, not a finished piece: the leather is still too smooth, and broken wear highlights and crossed threads are missing. Keep 452 and leave the master untouched; next, recover those cues without darkening the masses again.

[Comparison and 50% overlay · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_MICRORRECORTES.png`) · [Red changes against 618 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_CAMBIOS.png`) · [Nine trials · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_JERARQUIA_TONAL_VARIANTES.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_jerarquia_tonal.py`).

- [x] **Technical check:** nine inspected trials; 26,604 pixels differ between 618 and 631 inside the traced masks. The 50% reference overlay is for diagnosis only.
- [x] **Trial value hierarchy:** median luminance in masks (0–255), side 158→178 and platform 137→172; leather A 134→161, B 140→161, ankle 142→159, and heel 112→153. This does not establish texture correspondence.
- [ ] **623–624:** wall only, then wall and platform. The first leaves a dark mass above the wall.
- [ ] **625–627:** isolate A, combine A/B, and look at the heel and ankle separately. Changes are visible, but treating only one group leaves darkness in the other.
- [ ] **628–631:** joint 628–629 flatten the leather; 630 preserves relief better, but the platform stays darker than A. 631 restores the hierarchy without moving outlines. Retain as a value study only.
- [ ] **Pending:** worn leather with broken highlights, crossed stitches, and the weave through the heel turn. Not approved or integrated.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M2b/M2d and M3b (0.80 each); P5a (0.40) is a contact check, not counted twice. Effective weights not computed and scores unchanged.

Prepare the `pie-correas` group in an empty external directory. Add the eight named scripts from the same commit or this review commit, and run there:

```bash
python estudio_sandalia_jerarquia_tonal.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png estudio_a_cara_y_anclaje.py estudio_a_masas_tonales.py estudio_conjunto_cuero_suela.py estudio_conjunto_bordes_material.py estudio_conjunto_planos_de_contacto.py estudio_conjunto_cana_cuero_y_costura.py estudio_conjunto_haces_y_puntadas.py estudio_suela_canto_completo.py
```

## Strap wear and crossings 632–642

**14 Dec., 12:00 Madrid session and live follow-up.** Scuff marks show on the instep, crossing and heel without darkening the straps or touching the sole. In the full foot several read as scratches, and the crossings still do not read as stitching. Retain 631 as the value control, 452 as working baseline and the master unchanged. Next: test broad patches of matte wear instead of more strokes, and rebuild a few crossings from two holes with contact shadow.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_DESGASTE_Y_CRUCES_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_DESGASTE_Y_CRUCES_MICRORRECORTES.png`) · [Red changes against 631 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_DESGASTE_Y_CRUCES_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_desgaste_y_cruces.py`).

- [x] **Checks:** 11 variants judged against reference, 631 and full foot; 642 changes 6,561 pixels within leather masks. Mean luminance did not decrease in any strap. The sole was not edited. The reference from the previous comparison is only used for diagnosis and overlay; alignment does not validate outline changes.
- [ ] **632–634:** scuffs and crossing tests. Varying contrast improves the crop, not the overall weave read.
- [ ] **635–637:** face-wear trials on A, then B/D, then combined. More visible, but their edges are too linear.
- [ ] **638–642:** isolate stitching on A and B/D before adding it to the wear tests. 642 keeps the lighter leather, but stitches are too faint on B and D is dominated by the previous line.
- [ ] **Next:** rebuild one small matte face and a raised crossing in two zones. Do not add scratches or brighten thread uniformly.

Rubric v2: L2g (0.45 nominal), M2d and M3b (0.80 each); no effective weights estimated or scores changed. Pinned FTS5; the overall control that exceeded the retrieval budget was opened directly.

Run in a temporary directory with the 631 PNG, comparison sheet and mask script:

```bash
python estudio_sandalia_desgaste_y_cruces.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py
```

## Thread anchoring and matte wear 643–650

**14 Dec., 12:30 Madrid session.** Three trial crossings on A now start at defined holes; the lower thread is interrupted at the actual intersection. Matte wear on B and D reads better in the crop; at full-foot scale it still looks like a band, and the stitches on A do not read as a seam. Retain 631 as the value control, 452 as working baseline and the master unchanged. Next: rebuild two continuous seam runs from the reference rhythm and break up the wear band by redistributing its masses before adding grain.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HILO_CONTINUO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HILO_CONTINUO_MICRORRECORTES.png`) · [Red changes against 631 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HILO_CONTINUO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_hilo_continuo.py`).

- [x] **Checks:** 8 variants inspected against the reference, 631 and full foot; 650 changes 2,256 pixels only on A, B and D. C and the sole are untouched. The 50% overlay is diagnostic; no reference pixels were used in painting.
- [ ] **643–645, thread on A:** compare crossings with and without lower-thread occlusion; review three pairs of bridges. The interruption is now at the right geometric point, but the thread still does not read as a sequence at final scale.
- [ ] **646–648, leather B/D:** test the matte patches separately and together. Lights better explain the turn in the crop, but become a band at full scale.
- [ ] **649–650, integration:** neither variant is adopted. The 631 value hierarchy is retained.
- [ ] **Next:** rebuild stitching rhythm on two visible runs and vary width, edge and orientation of the matte masses. C, sole, toes, blanket and gravel remain open.

Rubric v2: M2d (0.80 nominal) for continuity and occlusion; L2g (0.45) for relief lighting; M3b (0.80) and L5c (0.59) for reflection and edges, without double counting. Effective weights were not estimated and scores are unchanged. FTS5 was pinned; the missing whole-foot control was opened directly.

Run from a temporary directory with the 631 PNG, its comparison sheet and the mask script:

```bash
python estudio_sandalia_hilo_continuo.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py
```

## Stitch rhythm and directional grain 651–657

**14 Dec., 13:00 Madrid session.** 657 replaces the smooth leather on A, B and the heel with small highlights and shadows that follow the turn, visible at full-foot scale too. It retains a lighter sole and adds uneven seam runs on both edges of A and on B/D. The texture begins to read as wear, but the seams still need definition and D retains overly round highlights. 631 remains the value control, 452 the baseline and the master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RITMO_COSTURA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RITMO_COSTURA_MICRORRECORTES.png`) · [Red changes against 631 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RITMO_COSTURA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_ritmo_de_costura.py`).

- [x] **Checks:** 7 variants inspected against the reference, 631 and full foot. Masks for A, B and D were verified; C and the sole were unchanged. The 50% overlay is diagnostic, with no reference pixels used in painting.
- [ ] **651–653, stitching:** separate A from B/D and then combine the seam routes with crossings and stitches that fade into shadow. Rhythm is better, but the relief is still weak at full-foot scale.
- [ ] **654–656, material:** the difference is visible in the full foot, but stronger texture makes the reflection look like watercolour mottling.
- [ ] **657, study candidate:** short, directional light/dark creases and less diffuse mottling than 656. Not integrated or scored.
- [ ] **Next:** integrate thread and leather without thickening the cord: define individual exits and break up the round heel highlights; check again in the crop and full foot. C, sole, toes, blanket and gravel remain open.

Rubric v2: M2d (0.80 nominal) for continuity and occlusion; L2g (0.45) for relief lighting; M3b (0.80) and L5c (0.59) for reflection and edges, without double counting. Effective weights were not estimated and scores are unchanged. FTS5 was pinned; the missing whole-foot control was opened directly.

Run from a temporary directory with the 631 PNG, its comparison sheet and the mask script:

```bash
python estudio_sandalia_ritmo_de_costura.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py
```

## Stitch roots and heel highlights 658–663

**14 Dec., 13:30 Madrid session.** The A and B stitch roots are dark with short strands in the crop. Round points on D were reduced without erasing the edge. At full-foot scale the change is insufficient: some points on D still read as beads, and on B the stitches are hard to distinguish from the grain. 657 remains the texture candidate; scores, baseline 452 and the master are unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RAICES_PUNTADA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RAICES_PUNTADA_MICRORRECORTES.png`) · [Red changes against 657 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_RAICES_PUNTADA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_raices_de_puntada.py`).

- [x] Six trials, the reference, 657 and a 50% overlay were inspected. Only A, B and D are modified; C and the sole are unchanged.
- [ ] 658–659: attenuate small highlights on D without extending a dark band.
- [ ] 660–661: distinguish perforation, shadow and strand on A/B; the change is visible in the crop but uneven in the full foot.
- [ ] 662–663: combine conditions and replace some highlights on D with short strands. No new baseline is adopted.
- [ ] Next: treat the sewn edge on D as a strip of leather turning in space with gaps for the thread; on B, separate grain from the join before repainting the seam. Keep all other checks open.

Rubric v2: M2d (0.80 nominal), L2g (0.45), M3b (0.80) and L5c (0.59); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the two earlier scripts:

```bash
python estudio_sandalia_raices_de_puntada.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py
```

## Rebuilt edge and heel stitching 664–672

**14 Dec., 14:00 Madrid session.** On the 672 heel, the row of white dots no longer dominates: I first corrected its location on the map, then repainted the leather across that stretch before stitching. On B I separated the edge from the face without touching the sole or A. The change is visible in the whole foot, but the thread on B is still faint. 672 is a trial; retain 657 as texture control, 631 as value control, 452 as working baseline and the master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_CANTOS_COSIDO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_CANTOS_COSIDO_MICRORRECORTES.png`) · [Red changes against 657 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_CANTOS_COSIDO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_cantos_y_cosido.py`).

- [x] Nine variants inspected against the reference, 657 and a 50% overlay. Only B and D were modified, with no reference pixels and no changes to skin, sole or outline.
- [ ] 664–666: repaint the B and D edges without thread, first separately and then together. The first band on D is 5 to 10 pixels from the row it was meant to remove.
- [ ] 667–669: test strands over the new planes. A parallel line remains and this geometry is not adopted.
- [ ] 670–672: return to the 700% crop to locate the old highlights on the study; cover them with reconstructed leather and redraw the quieter seam. Keep 672 as study evidence only.
- [ ] Next: on B move the entry points to the actual join and test greater value separation between face and edge without creating a double stripe. Keep all other checks open.

Rubric v2: L2d (0.67 nominal), L2g (0.45), L5c (0.59), M2d and M3b (0.80 each); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the two earlier scripts:

```bash
python estudio_sandalia_cantos_y_cosido.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py
```

## Perforations along the leather edge 673–678

**14 Dec., 14:30 Madrid session.** The B slits were placed next to the observed edge; shadow, short thread and crossings were tested separately. D retains the repainted leather with only local accents. The perforations read in the crop, but the B thread still does not read convincingly at full-foot scale. Retain 672 for B/D, 657 as texture control, 631 as value control, 452 as working baseline and the master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_PERFORACIONES_CANTO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_PERFORACIONES_CANTO_MICRORRECORTES.png`) · [Red changes against 672 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_PERFORACIONES_CANTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_perforaciones_de_canto.py`).

- [x] Six variants inspected against the reference, 672 and a 50% overlay. Only B and D were modified, with no reference pixels and no changes to skin, sole or outline.
- [ ] 673–675: irregular holes on B without thread, with a strand, and with a second thread passing underneath at selected crossings. The points of contact read better enlarged, but not at final scale.
- [ ] 676: discreet thread entries and exits in D without repainting the heel again.
- [ ] 677–678: combined comparison; the stitches on B still do not read as a seam at final scale, so 672 is retained.
- [ ] Next: stop strengthening isolated dots on B; draw a longer strand through two or three actual joins using the turn of the strap as a guide. If a stripe reappears, switch to A while keeping the open checks.

Rubric v2: L2g (0.45 nominal), L5c (0.59), M2d (0.80) and M3b (0.80); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the three earlier scripts:

```bash
python estudio_sandalia_perforaciones_de_canto.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py
```

## Thread spans between leather joins 679–684

**14 Dec., 15:00 Madrid session.** Longer arcs were tested between perforations on A and B, allowing thread to vanish behind the leather and reappear. The strands connect better in the crop, but blend into the strap tone at full-foot scale. Retain 672 for B/D, 657 as texture control, 631 as value control, 452 as working baseline and the master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HEBRAS_ENCADENADAS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HEBRAS_ENCADENADAS_MICRORRECORTES.png`) · [Red changes against 672 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_CORREAS_HEBRAS_ENCADENADAS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_hebras_encadenadas.py`).

- [x] Six variants inspected against the reference, 672 and a 50% overlay. 683 changes 356 pixels only on A/B; D, C, skin and sole remain untouched.
- [ ] 679–681: isolate the arch on A, a plain thread on B, then the crossing on B interrupted at the intersection.
- [ ] 682–684: inspect two groups of strands over the leather, with width and contrast changes. The crop gains continuity, but no new baseline is adopted.
- [ ] Next: switch to leather volume on A and the cane weave on the bright edge of the sole. Keep stitching open; stop testing isolated dots or lines on B until its supporting plane reads more clearly.

Rubric v2: L2g (0.45 nominal), L5c (0.59) and M2d (0.80); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the three earlier scripts:

```bash
python estudio_sandalia_hebras_encadenadas.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py
```

## Instep volume and cane weave 685–690

**14 Dec., 15:30 Madrid session.** 690 makes the crossing weave visible in the bright wall of the sole, particularly from toe to midsole, and gives the turn in strap A more volume without adding another line. Both are visible in the crop and full foot. The crossings are still too regular and lose definition at the heel. The sole is kept lighter, with B/D from 672, 657 as texture control, 631 as value control, 452 as working baseline and the master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_TRAMA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_TRAMA_MICRORRECORTES.png`) · [Red changes against 672 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_TRAMA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_planos_y_trama.py`).

- [x] Six variants inspected against the reference, 672 and a 50% overlay. 690 changes 10,296 pixels, 3,406 on the sole wall. Median values of 181 on the wall and 165 on A retain the hierarchy; the platform and contact shadow were not modified.
- [ ] 685–686: compare two broad distributions of light and shade on A before treating texture. The turn reads more clearly; stitching was not changed.
- [ ] 687–688: compare two strengths of alternating bundles on the wall without editing leather. The weave reads better but remains regular.
- [ ] 689–690: integrate both signals. Keep 690 as a study; do not modify the master or raise the score.
- [ ] Next: break up the grid with broad and narrow bundles, recessed ends and cane groups following the toe and heel curves. Strap stitching remains open.

Rubric v2: L2d (0.67 nominal), L2g (0.45), L5c (0.59) and M2d (0.80); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the four earlier scripts:

```bash
python estudio_sandalia_planos_y_trama.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py
```

## Cane bundles at toe and heel 691–696

**14 Dec., 16:00 Madrid session.** Unequal widths and different turns were tried at the toe and heel, without touching the middle of the sole or the leather. The grid breaks up somewhat in the crop, but the whole foot still shows a regular edging rather than the layered cane of the reference. Retain 690 as the study; the master is unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_HACES_IRREGULARES_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_HACES_IRREGULARES_MICRORRECORTES.png`) · [Red changes against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_HACES_IRREGULARES_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_haces_irregulares.py`).

- [x] Six variants inspected against the reference, 690 and a 50% overlay. 696 changes 1,972 pixels confined to the terminal sections of the sole wall. Median values: toe 179, heel 182, complete wall 181; contact shadow and platform untouched.
- [ ] 691: isolate the toe; the weave turns, but it still looks regular.
- [ ] 692–693: vary end depth and strength on the heel. The weave reads in the crop but still disappears at full-foot scale.
- [ ] 694–696: combine the ends without moving the middle. Retain 690; none replaces the control.
- [ ] Next: abandon the grid for stacked longitudinal bundles with short binding crosses and split ends, particularly at the heel turn. Keep the sole light and stitching open.

Rubric v2: L2g (0.45 nominal), L5c (0.59) and M2d (0.80); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the five earlier scripts:

```bash
python estudio_sandalia_haces_irregulares.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```

## Stacked cane and bindings 697–702

**14 Dec., 16:30 Madrid session.** Longitudinal bundles and short bindings were tested separately at toe and heel. The layers show in the crop, but removing the weave at the ends leaves the toe too smooth and does not improve the heel at full-foot scale. Retain 690, without changing scores or the master.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANA_APILADA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANA_APILADA_MICRORRECORTES.png`) · [Red changes against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SUELA_CANA_APILADA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_cana_apilada.py`).

- [x] Six variants inspected against the reference, 690 and a 50% overlay. 702 changes 2,262 pixels at the two ends of the sole wall. Median values for toe, heel and wall remain around 179, 182 and 181; the light sole, platform and contact are intact.
- [ ] 697–699: build layered bundles separately at toe and heel, then combine without bindings.
- [ ] 700–702: add short binding crossings and compare. Longitudinal direction reads better in the detail, but the join does not read at final scale.
- [ ] Next: retain some of the 690 weave and add split fibres in two groups at each end. Place bindings at layer transitions, not over a smooth stretch. Keep stitching and the other checks open.

Rubric v2: L2g (0.45 nominal), L5c (0.59) and M2d (0.80); no double counting, effective weights not estimated and scores unchanged. FTS5 was pinned and the full-foot control opened directly.

Run from a temporary directory with the 631 PNG, the comparison sheet, and the five earlier scripts:

```bash
python estudio_sandalia_cana_apilada.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```


## Split cane fibers and hidden ties 703–708

**14 Dec., 17:00 Madrid session.** Split ends and partially hidden ties were tested over the 690 weave. At full-foot scale the edge still looks too even and the ties do not read as connections; retain 690. The sole stays lighter than the straps, and neither scores nor the master change.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/imagenes/PIE_SUELA_FIBRAS_PARTIDAS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/imagenes/PIE_SUELA_FIBRAS_PARTIDAS_MICRORRECORTES.png`) · [Red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/imagenes/PIE_SUELA_FIBRAS_PARTIDAS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/materiales/scripts/estudio_sandalia_fibras_partidas.py`).

- [x] Compared six distinct trials against the reference and 690, including the 50% overlay. 708 changes 523 pixels, only 5 outside the wall in the platform junction strip. Median values: wall 181, toe 180, heel 182, strap A 165. Skin, straps, silhouette and support shadow are unchanged.
- [ ] 703–705: test split ends separately at the toe and heel, then combine. Local differences are visible in closeup, not at full-foot scale.
- [ ] 706–708: partly hide the ties and combine them with fibers. The marks do not connect the two planes visibly at final scale.
- [ ] Next: switch to B to separate the thread relief from the turned leather edge. Leave the heel weave open; do not repeat small additions to the same grid.

Rubric v2: L2g (0.45 nominal), L5c (0.59) and M2d (0.80). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit.

From a temporary directory, pass the 631 PNG, the comparison image and the scripts from the prior series:

```bash
python estudio_sandalia_fibras_partidas.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```


## Light planes on sole and straps 709–716

**14 Dec., 17:30 Madrid session.** 716 gives the sole more thickness at full-foot scale, but the front highlight still looks like a continuous rim and the turns on straps B and D are too smooth. Keep 690; use 716 only as a lighting study. No change to scores or master.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_DE_ASIENTO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_DE_ASIENTO_MICRORRECORTES.png`) · [Red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_PLANOS_DE_ASIENTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_planos_de_asiento.py`).

- [x] Observed before painting: the original has a broken shelf highlight, a short shadow just below it and a wider face turning beneath it. B and D change with the leather's turn rather than reflecting uniformly.
- [x] Checked eight distinct trials against the reference and 690, including the 50% overlay. 716 changes 13,427 pixels. Median values (0–255): shelf 183, wall 176, A 165, B 168, D 160. Skin, outline, contact shadow, A and C unchanged. No new grain or thread.
- [ ] 709–712: isolate the shelf, sole side, B and D. The solo passes leave the material's planes disconnected.
- [ ] 713–716: combine value planes. 714 brings the wall too close to B in value; 715 lifts the wall but flattens it. 716 shows the toe's thickness and retains the tonal hierarchy; the joins are not irregular enough to be convincing at viewing size.
- [ ] Next: join the lit and turned faces with a broken, uneven boundary and a short local shadow, independently at the toe and heel. On B, repaint a definite fold where it bears against the sole before trying stitching again.

Rubric v2: L2d (0.67 nominal), L5c (0.59) and M2d (0.80). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit.

Replay from a temporary directory with the 631 inputs and five prior scripts:
    
```bash
python estudio_sandalia_planos_de_asiento.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_y_trama.py
```


## Interrupted material boundaries 717–722

**14 Dec., 18:00 Madrid session.** 721 breaks the bright rim at the toe and adds a fold on B, but the new light bands obscure the cane and the dark patches look painted on. Keep 690; trial 719 isolates the direction of the B fold for reference. Scores and master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_BORDES_ENTRE_PLANOS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_BORDES_ENTRE_PLANOS_MICRORRECORTES.png`) · [Red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_BORDES_ENTRE_PLANOS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_bordes_entre_planos.py`).

- [x] Observed before painting: at the toe, the reference's light face breaks into overlapping groups; at the heel the returns shorten and some edges disappear under the upper sole. B has a diagonal fold at the attachment.
- [x] Checked six distinct trials against the reference and 690, including the 50% overlay. 721 changes 13,253 pixels. Median values (0–255): platform 183, wall 172, A 165, B 169, D 158. No change to skin, silhouette, cast shadow, A or C; the wall is brighter than B but with little separation.
- [ ] 717–719: isolate toe, heel and B. The B diagonal reads better as form, but not yet as sewn leather.
- [ ] 720–722: combine manually traced short faces and returns. 721 interrupts the toe highlight without the heavier patches of 722, but the edge loses much of the cane at whole-foot scale.
- [ ] Next: preserve the 690 weave under any larger value changes. Redraw side and platform as distinct strokes with a shared shadow at their actual junction; compare an isolated B fold for continuity before adding thread.

Rubric v2: L2d (0.67 nominal), L5c (0.59) and M2d (0.80). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit.

Replay from a temporary directory with the 631 inputs and all six prior scripts in the same folder (the light-plane script calls the 690 script by name):

```bash
python estudio_sandalia_bordes_entre_planos.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py
```


## Sole joins from the original 723–728

**14 Dec., 18:30 Madrid session.** 728 keeps the light weave while adding oblique short joins at toe and heel. Fine changes are visible enlarged, but the strap B fold is still too narrow and the joints do not clearly connect the planes at full-foot scale. Keep 690; scores and master unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNIONES_OBSERVADAS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNIONES_OBSERVADAS_MICRORRECORTES.png`) · [Red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNIONES_OBSERVADAS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_uniones_observadas.py`).

- [x] Reopened the original from the manifest at 1820×864. Registered the foot by affine transform against the old crop (luma correlation 0.998). The registered original is for diagnostics only. The original shows oblique stitches with short shaded returns; their underlying fibers run lengthwise rather than following a dotted rim.
- [x] Six distinct trials checked against the reference and 690, with a 50% overlay. 728 changes 2,803 pixels. Median values (0–255): shelf 171, wall 181, A 165, B 167, D 157. No changes to skin, silhouette, cast shadow, A, C or D.
- [ ] 723–725: isolate toe, heel and B. The lighter ends remain distinct, but the B fold needs more than a narrow accent.
- [ ] 726–728: combine joins with short contact shadows while retaining the bright base weave. Check at full-foot scale: the horizon of the sole still looks too even.
- [ ] Next: use the native crop to measure the visible depth of the joined faces; test a single structural transition with a genuinely different shape, and move to D if that still does not read. Avoid another row of small highlights.

Rubric v2: L2g (0.45 nominal), L2d (0.67) and M2d (0.80). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit.

Run in a temporary directory with the 631 inputs, six prior scripts in the same folder and original.png from the pie-correas manifest:

```bash
python estudio_sandalia_uniones_observadas.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```


## Turn and seat of straps B and D 729–736

**14 Dec., 19:00 Madrid session.** 736 separates the faces and adds depth at the heel, but the B highlight is still too long and D still looks too smooth. Keep 690; 736 only verifies the value structure. The sole wall, scores and master are unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_GIRO_CUERO_BD_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_GIRO_CUERO_BD_MICRORRECORTES.png`) · [Red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_GIRO_CUERO_BD_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_giro_cuero_bd.py`).

- [x] Diagnosed two native crops before painting. B turns down at its seating point over a dark wedge. D has a fine light inner lip with a dark channel toward the skin and a broader face farther out. These are separate from thread.
- [x] Eight distinct trials checked against the reference and 690, with a 50% overlay. 736 changes 3,896 pixels. Median values (0–255): shelf 171, wall 182, A 165, B 168, D 161. The only non-leather change is a small seat shadow on the platform. No changes to skin, silhouette, cast shadow below the sole, A or C.
- [ ] 729–731: isolate the B and D faces, and test the B seating shadow.
- [ ] 732–734: combine variable face widths. The bright marks become too long.
- [ ] 735–736: subdue the D face, break the inner-edge light and deepen the B return. The thickness reads better, not yet as worn stitched leather.
- [ ] Next: preserve the stronger cast and turning shadows while testing broad matte wear zones and short attached thread highlights separately. Do not blanket the two pieces with the same texture.

Rubric v2: L2d (0.67 nominal), L5c (0.59) and P5a (0.40). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit.

Replay in a temporary directory with the 631 inputs, six prior scripts in the same folder and original.png from the pie-correas manifest:

```bash
python estudio_sandalia_giro_cuero_bd.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```


## Matte wear and short stitches on B and D 737–744

**14 Dec., 19:30 Madrid session.** 744 interrupts some glossy sections and gives the threads near B and D endpoints, but they still look like scratches when reduced. Keep 690; 736 remains the lighting control. No change to sole, scores or master.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_MICRORRECORTES.png`) · [Red vs. 736 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_desgaste_y_costura_bd.py`).

- [x] Observed in the registered original: leather wear crosses the lit face, while thread is narrower and ends in holes along the seam. The two signals were rendered separately.
- [x] Inspected eight trials against native reference and 736, including the 50% overlay. 744 changes 1,843 pixels from 736. Median values (0–255): shelf 171, wall 182, A 165, B 164, D 157. The intervention is limited to B and D.
- [ ] 737–740: isolate matte wear on each strap and test short stitches without wear.
- [ ] 741–744: combine wear and thread, then test longer directional marks with their own dark faces and varied spacing. Punctures and wear do not separate reliably at full-foot size.
- [ ] Next: diagnose the width and position of the seam against the leather turn at native scale before any further stitching. If the geometry does not support a clear stitch, test on another strap rather than increasing contrast.

Rubric v2: L2g (0.45 nominal), M2d (0.80) and M3b (0.80). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit.

Replay in a temporary directory with the 631 inputs, seven prior scripts in the same folder and original.png from the pie-correas manifest:

```bash
python estudio_sandalia_desgaste_y_costura_bd.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_giro_cuero_bd.py original.png
```


## Measured face widths on straps A and B 745–750

**14 Dec., 20:00 Madrid session.** 749 narrows the dark section on A and tests a distinct B overlap shadow, but A still reads as a polished band at full-foot scale. Keep 690; 749 is only a plane-width study. No change to sole, scores or master.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_ANCHO_TONAL_AB_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_ANCHO_TONAL_AB_MICRORRECORTES.png`) · [Red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_ANCHO_TONAL_AB_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_ancho_tonal_ab.py`).

- [x] Read two cuts in the registered native image before painting. At y330, the inner edge-to-face transition appears between x1062 and x1068, and at y360 between x1070 and x1076, in working-image coordinates. In 631 the broad dark rim uses about 12–13 px rather than about 6. These are local observations, not a license to move the outlines. B has a continuous oblique shadow under A.
- [x] Inspected six variants against the native reference and 690, including the 50% overlay. 749 changes 4,228 pixels from 690: 3,541 in A and 687 in B. Median values (0–255): shelf 171, wall 182, A 167, B 161, D 157. Only A and B are edited; skin, outline, C and D are unchanged.
- [ ] 745–747: isolate A rim width and B overlap.
- [ ] 748–750: combine face and rim values at the measured widths. The strip narrows, but the light still does not look like worn leather.
- [ ] Next: preserve the narrow rim and divide the face into irregular dark, middle and light patches according to observed wear, rather than adding a broad highlight to the same axis. Compare both visible edges independently.

Rubric v2: L2d (0.67 nominal), L5c (0.59) and M2d (0.80). No double penalty or score change; effective weights not calculated. FTS5 pinned to the starting commit; opened the full strap checklist directly to supplement the retrieved context.

Replay in a temporary directory with the 631 inputs, six prior scripts in the same folder and original.png from the pie-correas manifest:

```bash
python estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Asymmetric masses and turn shadow on straps A and B 751–756

**14 Dec., 20:30 Madrid session.** 755 breaks up the highlight on A with a wide matte zone and a lower dark wedge; on B it tests a short shadow under the overlap. At whole-foot size they still look like smooth straps, not stitched leather. 755 remains a study; 690 stays as the overall control. Sole, C/D, scores and master are unchanged. Next: compare B’s returning edge and where its face disappears behind A; the painted occlusion may leave a mark without explaining the volume. If it does not improve, rotate to separating the platform from the cane sidewall at the heel.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_MASAS_AB_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_MASAS_AB_MICRORRECORTES.png`) · [Red changes from 749 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_MASAS_AB_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_masas_ab.py`).

- [x] The native reference and 690 were compared at whole-foot and crop scale, plus a 50% overlay. In the reference A does not have a continuous central highlight: there are slanted highlights above, a broad matte face and a darker lower return. B tucks under A with an angled dark edge, not a parallel line running end to end.
- [x] 751 isolated the matte mass; 752 isolated A’s dark wedge; 753 isolated B’s short occlusion. 754 combined five zones on A; 755 combined them with B; 756 tested a stronger tonal range. All six were inspected. 756 muddies the return and 755 separates the values better, but B still looks like a curved strip without a convincing edge plane and A still does not look like stitched leather at reduced scale.
- [x] 755 changes 4,068 pixels from 749 (3,413 on A, 655 on B). Medians on a 0–255 scale: platform 171.2, sidewall 181.8, A 164.2, B 161.6, D 157.1. No reference pixels were painted in, and the diff does not affect C/D, skin, sole or silhouette.
- [ ] The B/A join and the material as a whole remain open. Do not add stitches or grain to hide a volume problem.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M2d (0.80), M3b (0.80). No double penalty, score change or effective weight calculation. FTS5 synced to the initial commit and the strap-control sheet was read directly to cover missing context.

To reproduce, use the same files as test 749 in a temporary directory, passing the 749 script before its arguments.

```bash
python estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## B join and heel planes 757–762

**14 Dec., 21:00 Madrid session.** In 761, B’s shadow follows its lower edge rather than crossing the middle of its face; the heel planes separate in close-up, but the whole foot still shows a trim-like band. 761 is a study, 690 remains the control and the master was not touched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNION_B_TALON_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNION_B_TALON_MICRORRECORTES.png`) · [Red changes from 755 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_UNION_B_TALON_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_sandalia_union_b_talon.py`).

- [x] Checked the whole foot, isolated B, the heel and a 50% overlay. In the reference B’s lower edge has visible relief and meets A; the study’s arch leaves a different gap. The reference sole edge reads as layers; the study’s light band is continuous.
- [x] 757 tested face and edge relative to B’s actual shape; 758 added local contact with A. 759 isolated the platform and shadow; 760 added bundles to the heel face. 761 combined both zones and 762 tested higher contrast: it hardens the trim, not restoring the weave.
- [x] 761 changes 2,716 pixels from 755: B 1,506, platform 709 and sidewall 501. The platform and sidewall medians (171.9 and 181.2) remain above A/B/D (164.2 / 162.5 / 157.1). A, C/D, skin, toe and master are intact.
- [ ] Pending: distinguish overlap gaps caused by contact from gaps caused by different geometry. Tone alone does not close that gap. At the heel, test bundles as units with endpoints and turns, rather than adding contrast to a continuous band.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M2d (0.80) and P5a (0.40). No double penalty, new score or estimated effective weights. FTS5 was pinned to the starting commit and both the checklist and the strap-control sheet were opened directly.

To reproduce, use the same files as 755 in a temporary directory, passing both prior scripts in the order shown.

```bash
python estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Heel bundles and B overlap map 763–768

**14 Dec., 21:30 Madrid session.** 766 separates several bundles in the heel crop, but the trim still dominates in the whole foot. The B map shows that the lower edge and support converge in the reference; in the study they cross before reaching the return. The strap was not repainted. 766 remains a study, 690 stays as the control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_MICRORRECORTES.png`) · [Red changes from 761 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_CAMBIOS.png`) · [B contact map · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_HACES_TALON_MAPA_SOLAPE.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_suela_haces_talon.py`).

- [x] The enlarged native reference was inspected before painting. The light on the heel alternates with short edges and some ends that cross onto the upper plane; 761 has a continuous light below it. On B, two matching anchors were marked independently (tucks under A and return), tracing the lower edge and support without warping or copying onto the painting. The diagram is an approximate reading, not a distance measurement.
- [x] Compared 763 (four bundle faces), 764 (+ shaded side planes), 765 (+ short fibres and ends), 766 (+ one transition at the toe), 767 (greater range, which again looks repetitive), and 768 (moderate relief without the toe). In 766 the ends look distinct when enlarged but fail to break the trim at whole-foot size. The toe test darkens the stitching without making the sole look thicker.
- [x] 766 changes 1,062 pixels from 761 (462 on the platform and 600 on the sidewall). Medians: 172.2 / 181.0 (platform / sidewall), 164.2 / 162.5 / 157.1 (A/B/D). No changes to the straps, skin, outline, score or master.
- [ ] Pending: replace a stretch of continuous light instead of overlaying more fibres. Compare the overly wide bright plane by the heel too. The gap below B will not be fixed by another interior shadow; distinguish its geometry from the small valid tonal join.

Rubric v2: L2g (0.45 nominal), L5c (0.59), M2d (0.80), P5a (0.40). No double penalty, new score or estimated effective weights. FTS5 was pinned to the starting commit; the checklist and strap controls were consulted.

Reproduce in a temporary directory with the same files as 761 and this script, passing the three prior scripts in the order shown.

```bash
python estudio_suela_haces_talon.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Heel sidewall reconstruction 769–774

**14 Dec., 22:00 Madrid session.** 773 replaced part of the sidewall with local values and tested a broader shadow on the platform. The brightest line sat outside that replacement: the trim still dominates in the whole foot. 773 remains a study and 690 the overall control. The straps and master are unchanged.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_RECONSTRUIR_CANTO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_RECONSTRUIR_CANTO_MICRORRECORTES.png`) · [Red changes from 761 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_RECONSTRUIR_CANTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/scripts/estudio_suela_reconstruir_canto.py`).

- [x] Compared the whole foot, heel crop and 50% overlay. In the reference, the upper light breaks as material turns and is tied; 761 has a continuous highlight and an almost parallel dark seam. The study platform also looks flat by the heel.
- [x] 769/770 replaced a band using adjacent tonal values from 761’s sidewall (no reference pixels). 771 tested four new sections in that band; 772 isolated the platform shadow; 773 combined both zones and 774 increased the range. All six were inspected. Both 773 zones are visible on enlargement, but the actual light ridge is still above the replaced band; pushing 774 harder does not break it and darkens the platform.
- [x] Compared with 761 there are 1,895 changed pixels: 1,440 on the platform and 455 on the sidewall. Medians 170.0 and 182.0 versus A/B/D 164.2 / 162.5 / 157.1. Skin, toe, outline and straps unchanged.
- [ ] Pending: locate the tonal ridge separately from the stitching and verify that the next mask covers the cause, not the neighbouring area. Rotate to D before trying the same band again.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M2d (0.80). No double penalty, new score or estimated effective weights. FTS5 pinned to the starting commit and checked against the case sheets.

Reproduce in a temporary directory with the same files as 761 and the new script, passing the three prior scripts in the order shown.

```bash
python estudio_suela_reconstruir_canto.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Strap D turn and heel seat 775–780

**14 Dec., 22:30 Madrid session.** 779 interrupts part of D’s highlight and places a short shadow beneath its contact. The change reads in close-up, but at whole-foot size D still looks like a smooth curve without the leather edge in the reference. 779 remains a study and 690 the overall control; the master was not touched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/imagenes/PIE_CORREA_D_ASIENTO_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/imagenes/PIE_CORREA_D_ASIENTO_MICRORRECORTES.png`) · [Red changes from 761 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/imagenes/PIE_CORREA_D_ASIENTO_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/material-y-asiento/scripts/estudio_correa_d_asiento.py`).

- [x] Compared the whole foot, the upper turn of D, its seat, and a 50% overlay. In the reference, the narrow inner edge darkens as it turns towards the heel and parts of the lit face are broad. In 761 the face and seat highlights merge into one smooth curve.
- [x] 775 tested the matte face; 776 separated the turn facets; 777 isolated the contact shadow. 778 combined turn and shadow; 779 added short bounce light on the footbed; 780 increased the range and made the edge hard again. All six were inspected. 779 separates face and seat in the crop without recovering the leather’s character on the whole foot.
- [x] 779 changes 1,630 pixels from 761 (1,295 on D and 335 on the footbed). Medians: 171.5 and 181.2 (platform/sidewall) versus 164.2 / 162.5 / 158.1 (A/B/D). A/B/C, skin, outline and cane sidewall were preserved. No reference pixels were used.
- [ ] Pending: locate and measure the strip of inner edge independently on several cuts across the turn. Do not add stitching over the remaining regular highlight.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M3b (0.80) and P5a (0.40). No double penalty, new score or estimated effective weights. FTS5 pinned to the starting commit and checked against the case sheets.

Reproduce in a temporary directory with the same files as 761 and the new script, passing the three prior scripts in the order shown.

```bash
python estudio_correa_d_asiento.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Light cross-sections on D and heel 781–786

**14 Dec., 23:00 Madrid session.** The heel cuts find peaks on both sides of the join: there is no single ridge to remove in one pass. 785 breaks some sections, but the whole foot still shows a trim-like band. D still differs in profile, not just shading. 785 is a study; 690 remains the overall control; the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_MICRORRECORTES.png`) · [Red changes from 779 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_CAMBIOS.png`) · [Cross-section map · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_SANDALIA_CORTES_D_SUELA_MAPA.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_cortes_d_y_suela.py`).

- [x] Compared three cross-sections of D (upper, middle and return) on the reference, 761 and 779. The first two reach the light background in the study while crossing leather on the reference. The same canvas position is not the same place on the part. On D only the inner shadow where material already existed was tested.
- [x] Took six vertical cuts around the seam of 779. The local peak is +4, −2, +4, −3, −3 and +4 px from the platform edge, left to right (x1198/1213/1228/1243/1258/1273). The red dots are peaks, not the stitching line; they should not be joined into a single ridge.
- [x] Inspected 781/782 (narrow replacement of study values), 783 (short light patches), 784 (D only), 785 (both zones) and 786 (stronger changes). 785 changes 979 px from 779: 385 on D and 594 at the sole join. Platform/sidewall medians 171.5/181.2; A/B/D 164.2/162.5/156.5. A/B/C and the master were protected. No reference pixels were incorporated.
- [ ] Pending: separate peaks of the upper lip and side face in the diagnosis. Do not try to offset D’s retained outline with further shading.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M2d (0.80). No double penalty, new score or estimated effective weights. FTS5 pinned to the starting commit and checked against the case sheets.

Reproduce in a temporary directory with the same files as 779 and the new script, passing the four prior scripts in the order shown.

```bash
python estudio_cortes_d_y_suela.py estudio_correa_d_asiento.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Upper lip and toe plane 787–792

**14 Dec., 23:30 Madrid session.** 791 breaks a section of the heel’s upper highlight without touching the lateral peak, but the whole foot still reads as having a trim. At the toe it darkens a plane of the cane without giving it the reference’s thickness. 791 remains a study and 690 the overall control; the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_LABIO_Y_PUNTA_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_LABIO_Y_PUNTA_MICRORRECORTES.png`) · [Red changes from 779 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/imagenes/PIE_SANDALIA_LABIO_Y_PUNTA_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/reconstruccion-canto/scripts/estudio_suela_labio_y_punta.py`).

- [x] Used the 781–786 cuts to distinguish two signals, not interpolate between them. At x1243 and x1258 the mask covers the upper lip peaks at −3 px; all three +4 px samples and all of x1228 have zero coverage. The toe was tested separately as two asymmetric faces with no added fibres.
- [x] Inspected 787/788, reduced upper highlight; 789, reduction with a short lit end; 790, isolated toe planes; 791, both tests; and 792, stronger version. Checked crop, whole foot and 50% overlay. The lateral trim survives the lip change, and the toe test does not increase apparent thickness.
- [x] 791 changes 502 px from 779 (123 at the heel and 379 at the toe). Platform/sidewall medians 171.4/180.9 versus A/B/D 164.2/162.5/158.1. No straps were repainted and no source pixels were used.
- [ ] Pending: set aside trim corrections and study other foot areas. If returning to the sole, reconstruct its thickness and contact relationship rather than retouching the same line.

Rubric v2: L2d (0.67 nominal), L5c (0.59), M2d (0.80). No double penalty, new score or estimated effective weights. FTS5 pinned to the starting commit and checked against the case sheets.

Reproduce in a temporary directory with the same files as 779 and the new script, passing the four prior scripts in the order shown.

```bash
python estudio_suela_labio_y_punta.py estudio_correa_d_asiento.py estudio_sandalia_union_b_talon.py estudio_sandalia_masas_ab.py estudio_sandalia_ancho_tonal_ab.py PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg estudio_sandalia_jerarquia_tonal.py estudio_sandalia_ritmo_de_costura.py estudio_sandalia_cantos_y_cosido.py estudio_suela_canto_completo.py estudio_sandalia_planos_de_asiento.py original.png
```

## Shading and flexion on F1 and F2 793–798

**15 Dec., 00:00 Madrid session.** 797 tests a shaded turn on the big toe and a short flexion mark on the second toe. At whole-foot size the shadow still reads as a patch and the second toe keeps its rounded end. 797 remains a study and 690 the overall control; the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_CONTACTOS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_CONTACTOS_MICRORRECORTES.png`) · [Red changes from 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_CONTACTOS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_f1_f2_contactos.py`).

- [x] Checked the order against the five-toe plan: F1 is the broad toe next to strap A on the right of the crop; F2 is immediately adjacent. In the reference F1’s lower shadow disappears into the light, and the folds on F2 fan out rather than running parallel. The 690 study still has a more rounded F2 and straight marks.
- [x] Inspected 793 (F1 shadow), 794 (short bounce), 795 (F2 flexion), 796 (both zones without grain), 797 (paper gaps within the shadow) and 798 (higher contrast), including the whole foot and 50% overlay. 797 changes 673 px from 690: 501 on F1 and 172 on F2; nails, outline, straps, sole and master were not edited.
- [ ] Pending: the F1 mask leaves a tonal end that reads as a patch. Distinguish form shadow from cast shadow under the tip before adding texture; check the step between F2 and F3 separately rather than painting more folds onto the same dome.

Rubric v2: L2d (0.67 nominal), L2g (0.45), L5c (0.59). No double penalty, new score or estimated effective weights. FTS5 pinned to the starting commit and checked against the anatomy plan and checklist.

Run in a temporary directory with the conjunto/materiales tree (631 scripts and images) and original.png from the manifest.

```bash
python estudio_f1_f2_contactos.py /path/to/conjunto/materiales/scripts original.png
```

## F1 contact and F2 and F3 planes 799–804

**15 Dec., 00:30 Madrid session.** 803 tests the cast shadow on the footbed and the transition between toes separately. The shadow is still detached from the tip along part of its path and F2 does not gain the original’s profile. 803 remains a study and 690 the overall control; the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_APOYO_Y_PLANOS_COTEJO.jpg`) · [Microcrops · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_APOYO_Y_PLANOS_MICRORRECORTES.png`) · [Red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_APOYO_Y_PLANOS_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_apoyo_f1_transicion_f2_f3.py`)

- [x] Diagnostic comparison: registered reference, 690, six variants and a 50% overlay. F1 is on the right, with F2 and F3 to its left.
- [ ] F1 contact: 799 narrows the cast shadow; 800 widens it. The light strip between tip and shadow still reads as a gap. The sole edge is unchanged.
- [ ] F2/F3 step: 801 adjusts the side plane; 802 adds a short reflected light. No folds were added; the outline discrepancy is still visible in the overlay.
- [ ] Integration: 803 combines the short falloff with the plane change: 1,093 pixels against 690 (274 on the footbed, 819 on F2/F3). 804 widens the shadow and reads more clearly as a band. Neither is sufficient at whole-foot size; the sole, straps and 452 are intact.
- [ ] Next: mark the actual F1–F3 contact points and measure the offset of the lower edge before touching shadows or grain. If the profile differs, resolve geometry first on a separate study copy without changing the master.

Current rubric at `1c0efe6380917857dc59ad1d864de15cda7e2bc2`: P5a 0.40 (contact), L3e 0.55 (penumbra), L3g 0.40 (continuity), L2d 0.67 (turn). Nominal weights; effective weights not calculated. Continuity does not penalize the same contact defect twice. No score increase.

Reproduce from the working directory with the diagnostic reference and the 690 dependencies: `python /ruta/scripts/estudio_apoyo_f1_transicion_f2_f3.py /ruta/materiales/scripts original.png 803`.

## F1 to F3 profile landmarks 805–810

**15 Dec., 01:00 Madrid session.** 809 brings the big toe’s lower edge closer to the original, but stretches it instead of rebuilding its arc. At whole-foot size the toe still lacks contact. 809 remains a study and 690 the overall control; the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_PERFIL_DISTAL_COTEJO.jpg`) · [Landmarks, clean crop and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_PERFIL_DISTAL_ANCLAS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_perfil_distal_f1_f3.py`)

- [x] Eight visible landmarks compared in the registered panel: two on F3, four on F2 and two on F1. Points were marked by hand, not taken from an exact segmentation. Against 690, F1 marks 7–8 are about 3–4 px left and 4 px down; F2 marks 4–5 are 1–2 px up. A single offset cannot align them all.
- [ ] 805 tests F1 height only and 806 adds lateral motion; both also move the existing light value. 807 shortens F2’s tip while retaining the side joins; 808 also adjusts the step with F3, but the transition still looks soft at whole-foot size.
- [ ] 809 combines all three areas (2,277 pixels against 690); 810 exaggerates the vertical adjustment (2,364 pixels) and stretches F1’s edge further. No reference pixels were imported, no shadows or grain were added and the straps were not modified. Red records changes, not successful matches.
- [ ] Next: stop warping the raster. Try clean independent silhouettes for F1/F2 on a study copy, with the footbed on a separate plane and no new shading until both arcs are verified. If that rebuild is blocked, return to footbed and cane sidewall, and the turn of the leather on B/D.

Rubric at input commit `91fde2b360f96b23668d4e9ed361c21c0b8b1010`: F1a, F1b and F1d (1.10 nominal each). P5a (0.40) remains open as a contact dependency; it does not penalize the same offset twice. Effective weights not calculated; no score increase.

Reproduce from the working directory with the diagnostic reference and the 690 dependencies: `python /ruta/scripts/estudio_perfil_distal_f1_f3.py /ruta/materiales/scripts original.png 809`.

## Two contact arcs for F1 and F2 811–814

**15 Dec., 02:00 Madrid session.** 813 separates the two arcs from the footbed plane, but the drawing still keeps its previous profile. This is a construction map, not a corrected painting. 690 remains the control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_COTEJO.jpg`) · [Independent planes · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_PLANOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_arcos_f1_f2.py`)

- [x] Four maps checked against the original, 690 and the 50% overlay. Curves mark the visible section only; the straight top cut is the limit of the map, not part of the toe.
- [ ] 811 substitutes the F1 arc but keeps F2; 812 does the reverse. In both, the entry points do not coincide (x1003 and x1005). Do not carry over one arc as if the join were solved.
- [ ] 813 brings both together at (1003,387) and separates the receiving plane with another mask color. 814 lowers the join one pixel and flattens F2 further. 813 better retains the unequal curvature; neither is yet a visible correction on the clean whole foot. The raster was not repainted or distorted, and no reference pixels were incorporated.
- [ ] Next: set the toes aside and return to the heel: separate the footbed, cane sidewall, and the turn of B/D. When resuming the toes, test 813’s join on a painted study copy, not a line over the old values.

Rubric at `0713e77905174a368df8f50596116b04bcaf7da5`: F1a, F1b, F1d and F1e (1.10 nominal each). P5a (0.40) remains open: joining curves on a map does not prove contact. Effective weights not calculated; no score increase.

Reproduce from the working directory with the 690 dependencies and the diagnostic reference: `python /ruta/scripts/estudio_arcos_f1_f2.py /ruta/materiales/scripts original.png`.

## Heel footbed sidewall and turn 815–819

**15 Dec., 02:30 Madrid session.** 818 lightens the footbed and separates three heel masses, but the dark edge still runs continuously and the leather on D loses character at reduced size. Archived as a study; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PLANOS_INDEPENDIENTES_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PLANOS_INDEPENDIENTES_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_talon_planos_independientes.py`)

- [x] Heel checked directly and at 50%: plane transitions break in the reference; on 690 the dark trim crosses the area almost continuously. D also follows a different route toward the seat.
- [ ] 815 paints a broader footbed face; 816 alters the sidewall faces separately; 817 tests the turn of D. The stitching was not redrawn.
- [ ] 818 combines the three layers (4,774 pixels against 690), 819 reduces the footbed gain. Local medians for 818 above mask weight 0.50: 180.4 footbed, 182.9 sidewall and 158.9 D. The value difference is intact, but at whole-foot size the line remains continuous and D looks smoother. Not integrated.
- [ ] Next: red shows a narrow untouched line between the footbed and sidewall masks. Mark where that edge disappears in the reference; try a shared mask covering those specific sections rather than darkening the entire base. Do not repair D’s route with texture if the mismatch is geometric.

Input-commit criteria: L2d 0.67 (turn), L5c 0.59 (tonal edges), M2d 0.80 (break or occlusion at joins), M3b 0.80 (highlight profile); nominal weights, effective weights not calculated. No score increase.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_talon_planos_independientes.py /ruta/scripts/estudio_f1_f2_contactos.py original.png 818`.

## Heel seam transitions 820–824

**15 Dec., 03:00 Madrid session.** 823 breaks the heel line in two spots, but the soft gaps isolate the dark segments, which still look like trim. The seat of D still does not match the path in the reference. 690 remains the control; the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PASOS_DE_JUNTA_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_PASOS_DE_JUNTA_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_talon_pasos_de_junta.py`)

- [x] Reference, 690, five studies and the 50% overlay compared. On 690 the seam’s local-minimum guide passes through y347.44 / 345.80 / 334.59 / 330.39 at x1205 / 1215 / 1255 / 1265. These are study coordinates, not anatomical landmarks in the reference.
- [ ] 820 tests x1198–1222; 821 tests x1249–1271. Each mask crosses the joint and derives its values from both planes in 690. Two soft gaps appear in close-up, not a convincing cane edge at whole-foot size.
- [ ] 822 tests only the seat of D: it lowers the bottom highlight without changing its path. 823 combines the two transitions and the seat (939 pixels against 690: 183, 159 and 597 respectively); 824 varies their relative intensity. The line is no longer continuous but still reads as segmented trim. Red marks changes, not successful matches.
- [ ] Next: stop breaking up the same trim. Crop the heel in the reference and mark the sidewall profile separately from the point where leather covers it. If the geometry does not match, draw the overlap first on a study copy without copying the raster or changing the master. If that overlap cannot be resolved, return to the F1/F2 arcs on a painted study copy.

Rubric at `b8688724a267ddb4cbbe83ef3dbf85e0cae3aab5`: L5c 0.59 (tonal edges), M2d 0.80 (break or occlusion), L2d 0.67 (turn). Nominal weights, effective weights not calculated. No score increase.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_talon_pasos_de_junta.py /ruta/scripts/estudio_f1_f2_contactos.py original.png 823`.

## Heel overlap and thickness 825–828

**15 Dec., 03:30 Madrid session.** Six cross-sections show that the reference sidewall is wider and D reaches its seat on a different path. 827 adjusts the painted seat without changing its geometry, but does not resolve the overlap. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_SOLAPE_Y_ESPESOR_COTEJO.jpg`) · [Profiles and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/imagenes/PIE_TALON_SOLAPE_Y_ESPESOR_PERFILES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/scripts/estudio_talon_solape_y_espesor.py`)

- [x] Six vertical cuts at x1195, 1210, 1225, 1240, 1255 and 1270. Approximate visible widths on the registered crop: reference 13/15/15/14/16/15 px; 690 12/11/12/13/13/12 px. These mark visible edges, not physical thickness or automatic measurements.
- [ ] The gold mark for D ends near (1257,324) in the reference and (1234,320) on 690. The difference is not just tonal. Part of the observed path falls outside D’s current mask; a value correction will not reach the adjoining skin edge.
- [ ] 825 tests losing the inner edge without rebuilding it; 826 tests the turn and a short light seat; 827 combines both and changes 1,074 pixels against 690 (766 on D, 308 on the footbed); 828 broadens the seat. The original dark stripe persists at whole-foot size. None were integrated. No painting outside the intended masks and no change to A/B/C.
- [ ] Next: leave this overlap aside instead of modifying more values. Return to F1/F2 on a painted study copy using the 813 join, with an independent receiving plane; check skin against the footbed before shading. On returning to the heel, resolve its shape in a contour study before adding fiber to the sidewall.

Rubric at `079fb876ddc61a68a213fc15a304df62f237e301`: F1a 1.10 (landmarks), F2b 0.80 (width by section), M2d 0.80 (occlusion), P5a 0.40 (contact as a dependency, no double penalty). Nominal weights, effective weights not calculated. No score increase.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_talon_solape_y_espesor.py /ruta/scripts/estudio_f1_f2_contactos.py original.png 827`.

## Painted arcs for F1 and F2 829–833

**15 Dec., 04:00 Madrid session.** 832 repaints skin and footbed separately without warping 690 and brings the F1 distal profile closer in close-up. The central joint is still too light and the change does not hold up at whole-foot size. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_PINTADOS_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F2_ARCOS_PINTADOS_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_aplicar_arcos_f1_f2.py`)

- [x] Five distinct studies compared with the reference and 690 in a 1:1 crop, enlargement and whole-foot view. 50% overlay for 832; no reference pixels used in the repaint.
- [ ] 829 paints F1; 830 paints F2. Neither arc resolves the central join on its own. 831 combines both with little shadow. 832 strengthens the contact (925 pixels against 690, 580 from x1003 onwards and 345 to the left). 833 keeps the 690 silhouette with the same shadow as 832; its edge is more visible but the big toe still sits too high.
- [ ] Darkening two arcs does not produce the reference’s dark wedge between the toes where they meet the footbed. Draw it from their mutual occlusion, lose one edge and check that it does not become another line under the foot. Do not spread the dark across the skin or change nails, straps or heel.

Rubric at `e7761cfbdbae2105b9030d2077fb732edb86787c`: F1a/b/d/e 1.10 each (landmarks, curve, tips and recesses, edge); P5a 0.40 (contact); L3e 0.55 and L3g 0.40 (penumbra and continuity). Nominal weights, effective weights not calculated. Do not penalise the same gap twice. No score increase.

Reproduce from the working directory with the 690 and 813 dependencies: `python /ruta/scripts/estudio_aplicar_arcos_f1_f2.py /ruta/conjunto/materiales/scripts original.png`.

## Contact wedges from F1 to F3 834–838

**15 Dec., 04:30 Madrid session.** 837 connects the shadows between the toes to the footbed at two gaps without darkening the whole base. Both contacts read better in close-up, but volume is still unresolved at whole-foot size. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_HUECOS_DE_APOYO_COTEJO.jpg`) · [Microcrops and red against 832 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/imagenes/PIE_F1_F3_HUECOS_DE_APOYO_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/uniones-entre-dedos/scripts/estudio_huecos_apoyo_f1_f3.py`)

- [x] Five distinct trials compared with the reference, 690 and 832 at whole-foot size, in a 1:1 crop and enlarged. 50% overlay on 837. Reference highlights were not transferred to the study.
- [ ] 834 paints the F1/F2 gap only; 835 paints F2/F3. 836 combines both pairs of masks. 837 adds two short turns under F2 and F1 (819 pixels changed against 832: 338 left of x985 and 481 from x985 onwards). 838 keeps the receiving shadows without darkening the walls between toes. The boundaries separate better in close-up with both layers, but the skin planes still lack contrast at whole-foot size.
- [ ] Pending: skin volume, graphite and sandal shadows. Do not strengthen these wedges again. Rotate to mapping both stitched edges and the broad face of A without changing its shape; check the whole foot before adding texture again.

Rubric at `594d0edbb8bf37a9b066ba63d7e572681a671133`: P5a/b/c/d 0.40 each (anchor, initial width, minimum and lateral falloff); L3e 0.55 and L3g 0.40 (penumbra and continuity). Nominal weights, effective weights not calculated; do not penalise the same joint again under light and support. No score increase.

Reproduce from the working directory with the 832 dependencies: `python /ruta/scripts/estudio_huecos_apoyo_f1_f3.py /ruta/conjunto/materiales/scripts original.png`.

## A channels and B seat 839–844

**15 Dec., 05:00 Madrid session.** 843 deepens the underside of A’s arch and separates B’s dark seat. The light edge over the instep still looks like a long stripe, and B does not read as stitched leather in the whole foot. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CANALES_AB_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CANALES_AB_MICRORRECORTES.png`) · [Study 843 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CANALES_AB_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/scripts/estudio_canales_ab.py`)

- [x] Compared the reference, 690, the prior 755 panel, all six studies and the 50% overlay. In the reference, the dark face under the arch touches skin and disappears beneath A; the copy separates the turn from B’s seat with a lighter gap. No attempt was made to fix that overlap difference by painting over skin.
- [ ] 839 tests the turn under A’s arch; 840, both instep edges; 841, A’s face; 842, the seat under B. 843 combines the four layers (8,707 pixels against 690, 6,810 in A and 1,897 in B); 844 reduces the edges. 843’s dark arch reads, but the long light on A still looks like trim and B’s seat does not follow the path in the reference.
- [x] No changes outside the A/B masks. 843 medians: A 160.20, B 163.20; the unchanged 690 footbed and sidewall (171.2 and 181.8) are both lighter.
- [ ] Next: compare where A’s edge stops showing across the instep. Try a truly broken highlight that disappears and returns at a different width and direction, not another gradient in the same position. Stitching on each edge and B’s overlap remain open. Leave C, D and the sole untouched in that test.

Rubric at `8823db6e59217e39291aa9fd451503cb211aa5fb`: L2d 0.67 (turn), L5c 0.59 (tonal edges), M2d 0.80 (overlap), M3b 0.80 (highlight width). Nominal weights; effective weights not calculated and scores unchanged. FTS5 pinned to the starting commit; the evidence budget omitted the other straps’ record, which was read directly.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_canales_ab.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Lost highlights in A and support for B 845–850

**15 Dec., 05:30 Madrid session.** 849 interrupts the long instep highlight in three sections and darkens the start of B under A. The crop shows more changes of direction, but A still looks polished at whole-foot size and B keeps an overly regular seat. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CLAROS_PERDIDOS_AB_COTEJO.jpg`) · [Microcrops and red against 843 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CLAROS_PERDIDOS_AB_MICRORRECORTES.png`) · [Study 849 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/imagenes/PIE_CLAROS_PERDIDOS_AB_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/cantos-y-asiento/scripts/estudio_claros_perdidos_ab.py`)

- [x] Compared the reference, 690, 843, six variants and a 50% overlay on 849. The reference has highlights of different widths that disappear into the face; B contacts A under an edge that is displaced in the study. Skin was not repainted to simulate that contact.
- [ ] 845 dampens three highlight segments using values from 690; 846 adds short planes with differing directions; 847 tests four masses on B; 848 combines both A changes; 849 combines all three layers (3,466 pixels against 843: 2,221 A and 1,245 B); 850 reduces their strength. The whole foot still shows two smooth straps, although the continuous stripe is less apparent.
- [x] Preserved the dark beneath the arch, the A/B shapes and everything outside their masks. 849 medians: A 161.35, B 163.20; the footbed and sidewall remain lighter. No new stitches.
- [ ] Next: set aside the A/B bands and return to heel geometry. Use the six sidewall cross-sections and the D path from studies 825–828, changing D’s visible overlap on a copy before painting more value or fiber. Keep A/B stitching, edges and support on the list.

Rubric at `87d0070f82523d29cd1c9c9dfd28230d05a19bee`: L5c 0.59 (lost edges), M3b 0.80 (highlight width), L2d 0.67 (turn), M2d 0.80 (overlap). Nominal weights, effective weights not calculated and no score increase. The other straps’ context omitted by the retrieval budget was checked in their record.

Reproduce from the working directory with the 690 and 843 dependencies: `python /ruta/scripts/estudio_claros_perdidos_ab.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png /ruta/imagenes/PIE_CANALES_AB_ESTUDIO.png`.

## Rebuilding the overlap of D 851–855

**15 Dec., 06:00 Madrid session.** 854 removes the dark tail extending into the skin and tests a new seat for D over the footbed. The new profile is not defined: the skin cools and a patch is visible at whole-foot size. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_RECONSTRUCCION_D_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_RECONSTRUCCION_D_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/scripts/estudio_reconstruccion_solape_d.py`)

- [x] Compared the reference, 690 and five trials at whole-foot size, in a 1:1 crop, enlarged and with a 50% overlay on 854. In the reference, the visible edge continues into the footbed rather than ending in 690’s dark tail. The marks from 825–828 are visual guides, not a mask to copy.
- [ ] 851 recovers some skin over the old shadow; 852 adds the new D edge; 853 tests the receiving surface without that edge. 854 combines both and adds the turn (2516 pixels against 690: 1429 within the old D mask and 1087 within the marked neighbouring planes). 855 reduces the amplitude. No reference pixels were painted in, and the outer silhouette and A/B/C were preserved.
- [ ] Extrapolating each channel introduces a cool cast in the skin and flattens the turn. Replace it with a luminance ramp and sepia chromaticity bounded by 690’s neighbouring skin. Shrink the skin mask to the removed trace and test D’s edge and its receiving shadow with distinct edges; do not darken the whole base.

Rubric at `772c4bd820b3e5b1f523d8383f727565203f7ff4`: F1a 1.10 (landmarks), F2b 0.80 (apparent width), M2d 0.80 (overlap), P5a 0.40 (contact). Nominal weights, effective weights not calculated and no score increase. Do not penalise the same contact defect twice.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_reconstruccion_solape_d.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Local sepia at the heel of D 856–860

**15 Dec., 06:30 Madrid session.** 859 avoids the cool patch of the previous trial by confining the repaint to the trace. The leather edge still looks like a curve laid over the footbed rather than a convincing contact at whole-foot size. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_D_SEPIA_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/imagenes/PIE_TALON_D_SEPIA_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/solape-y-asiento/scripts/estudio_solape_d_sepia.py`)

- [x] Compared the reference, 690, the 854 crop and five trials 856–860 at whole-foot size, 1:1 and enlarged. 50% overlay on 859. The new skin estimates luminance from two strips in 690 and uses a median RGB-minus-luminance chromatic offset of (+7.52, −1.48, −7.48), with no separate channel extrapolation or reference pixels.
- [ ] 856 repaints the trace only; 857 adds D’s edge and 858 tests the receiving shadow without the edge. 859 combines them (1,041 pixels against 690: 667 inside the former D mask and 374 outside); 860 reduces intensity. The adjacent sepia is preserved, but the new curve still does not sit naturally at reduced size. The sole and A/B/C were not repainted.
- [ ] Next: leave the heel aside after two overlap reconstructions. Review whether the cane rows in the toe and middle read as planes turning and meeting; start with edges and contact shadows before adding fiber. Keep the sole lighter than the leather.

Rubric at `a5b06b8abb74cef40e3a8aef0b01cd3e685bca47`: C2a 0.40 (relative temperature), C5e 0.20 (sepia), L5c 0.59 (tonal edges), M2d 0.80 (overlap), P5a 0.40 (contact). Nominal weights, effective weights not calculated and no score increase. Do not penalise the same contact defect twice.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_solape_d_sepia.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Turning cane bundles from toe to middle 861–865

**15 Dec., 07:00 Madrid session.** 864 varies the width and direction of the cane bundles at the toe and middle. The change is visible in the crop, but the whole foot still shows a regular strip. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_HACES_EN_GIRO_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_HACES_EN_GIRO_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/scripts/estudio_haces_punta_centro.py`)

- [x] Compared the reference, 690 and five trials at whole-foot size and in crops, with a 50% overlay on 864. The reference shows short asymmetric highlights crossing the footbed-to-sidewall transition; in 690 the highlight and weave follow separate bands.
- [ ] 861 tests bundles at the toe; 862, at the middle; 863 is the value control without new bundles. 864 combines both groups and reduces the repeating pattern underneath (3901 pixels against 690: 2396 before x1020 and 1505 from x1020 onwards); 865 increases relief. These are form studies, not finished weave.
- [x] 864 medians: sidewall 181.2, footbed 171.2, both lighter than the straps. Only pixels within the cane and footbed masks change. No edits to skin or leather.
- [ ] Next: measure where the reference lip’s highlights cross onto the sidewall and where the boundary breaks instead of adding more bundles inside the wall. If the junction is displaced, test its boundary on a copy first; do not change the outer silhouette or darken the whole base.

Rubric at `02784b83b6782120cb95ef96ae4cf19b77b5a95f`: M1b 0.80 (structure and detail), M2b 0.80 (weave direction), M2d 0.80 (overlap), L5c 0.59 (edges). Nominal weights, effective weights not calculated and no score increase.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_haces_punta_centro.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Cane junction at toe and middle 866–870

**15 Dec., 07:30 Madrid session.** 869 allows painting across the footbed-to-sidewall junction. The old dark line is softened in two stretches, but the new crests still look like additions and do not resolve the cane at whole-foot size. Study only; 690 remains the overall control and the master is intact.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_JUNTA_PUNTA_CENTRO_COTEJO.jpg`) · [Microcrops and red against 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/imagenes/PIE_SUELA_JUNTA_PUNTA_CENTRO_MICRORRECORTES.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/suela/cana-y-espesor/scripts/estudio_junta_cana_punta_centro.py`)

- [x] Compared the reference, 690, the red mask from 864, five trials and the 50% overlay on 869. Reviewed 14 registered vertical sections. Examples: at x932 the reference crest is near y401 versus the mask boundary at y403.2; at x1061 it is near y399 versus y394.9; at x1100 it is near y387 versus y381.5. These are crest and mask marks, not thickness measurements or a direct pixel transfer.
- [ ] 866 tests the toe; 867, the middle; 868 removes some of the old trace without adding crests. 869 combines both stretches (1744 pixels against 690: 879 toe, 865 middle, including 200 pixels between the former masks); 870 increases the effect. The edit now reaches the junction, but the cane still does not bend around the edge convincingly. The former mask protection was not the only issue.
- [x] 869 medians: sidewall 180.06, footbed 171.91, both lighter than the straps. No changes to skin, leather or external profile.
- [ ] Next: leave this edge aside instead of adding another round of highlights. Move to a toe tip not tested in 829–838. Separate sketch, turning shadow and hard-pencil grain; validate form and the whole view before adding texture.

Rubric at `5dc2ccfb6203353f07743f636c671f4479d53179`: L5c 0.59 (edges), L2d 0.67 (turn), M2d 0.80 (overlap), M2b 0.80 (direction). Nominal weights, effective weights not calculated and no score increase.

Reproduce from the working directory with the 690 dependencies: `python /ruta/scripts/estudio_junta_cana_punta_centro.py /ruta/scripts/estudio_f1_f2_contactos.py /ruta/conjunto/materiales/scripts original.png`.

## Integrated leather, seating and cane reconstruction 871–874

874 repaints leather, support and sole together; B and D test seated ends rather than another line over the edge. The change reads at whole-foot scale, but leather still has soft blotches and the seats do not merge naturally with the footbed. Unintegrated study; 690 remains the overall control; master untouched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_COTEJO.jpg`) · [Micro-crops and red vs. 690 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_MICRORRECORTES.png`) · [Clean study 874 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/imagenes/PIE_RECONSTRUCCION_INTEGRADA_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/reconstruccion-integrada/scripts/estudio_apoyos_cuero_cana.py`)

### Observation record before repainting
- **Toe and middle:** compared the whole sole before zooming in. On the registered reference, x935/x1060/x1100 place the lip at about y402/398/389; the control gives y403/395/382. These are not anatomical measurements. The upper light is wider than a stitch, and the thread turns at intervals. The sidewall does not carry that light across its full breadth. Preserve overall silhouette and toe skin; review the border shadow and the sole-to-leather value hierarchy.
- **A/B and heel:** A occludes B; a rim must not reappear inside the crossing. Followed B toward x1190 and D to the heel: descending leather needs a receiving plane, not another strip. Hidden detail cannot be verified. Preserve A's path, C's return and the tie. Only skin beside B/D contact receives trial adjustments. The wider crop shows whether a local shadow belongs to skin, footbed or ground.

### Result and checks
- [x] **871 and 872:** integrated sections versus continuous treatment. Both change the value reading but smooth fibers too much and leave the leather flat. This is an execution failure, not evidence that the whole sole should be dark again.
- [x] **873 and 874:** 873 changes graphite cues and seat shadows; 874 reconstructs two ends and confines their shadows to a receiving plane. In 874, 22,993 pixels change vs. 690, including 3,415 sidewall and 5,979 footbed pixels by the control masks. Median screen-RGB Y values: 161.56/178.27 and 159.48/159.48/157.38 for A/B/D. They show extent and hierarchy, not a score. Checked layer separation, whole foot and overlay. The reconstruction does not pass.
- [ ] **Cane and stitches:** at whole-foot scale there are scattered lights rather than bundles that coherently wrap the lip. Do not reinstate a grid. Repaint marks guided by the bundle cross sections and remove lights with no visible origin.
- [ ] **Leather and support:** A still looks blotchy rather than like leather in crop. B's end looks added on and D is not naturally seated. Correct width, turning plane, shadow and texture continuity in one new version; B passes only if the patch is no longer apparent next to the heel.
- [ ] **Final validation:** keep 690 as control and 452 unchanged, with no new score. Toes, C band, knot and skin outside local shadows were not repainted.

Rubric v2: L2d 0.67 (turn), L5c 0.59 (edges), P5a 0.40 (contact), M1b 0.80 (scales), M2c/M2d 0.80 each (foreshortening and joins), M3b 0.80 (sheen). Nominal weights, no effective weights calculated and no duplicate penalty. The integrated diagnosis in chat informed the trial; it was not blind.

**Replay:** pin inputs to `919f01047948d3b22a965bdd3afbfd7f8ca88857`, prepare the pie-correas group and use the original from 30e1717b. From an external working directory:

    python estudio_apoyos_cuero_cana.py <estudio_f1_f2_contactos.py> <conjunto/materiales/scripts> <original.png> <directorio-de-salida>

## Strap B from crossing to seat 875–880

880 extends and widens B from the crossing under A to the footbed. Its end gains a contact shadow in the crop, but the whole foot still shows an overly wide emergence from A and a soft transition into the footbed. Study not integrated; 690 is the overall control; master untouched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/imagenes/PIE_B_CRUCE_Y_ASIENTO_COTEJO.jpg`) · [Micro-crops and red vs. 874 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/imagenes/PIE_B_CRUCE_Y_ASIENTO_MICRORRECORTES.png`) · [Clean study 880 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/imagenes/PIE_B_CRUCE_Y_ASIENTO_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-continuo/scripts/estudio_b_de_cruce_a_asiento.py`)

**P-02 · Plan:** the piece must emerge from underneath A with thickness and sit on the footbed without a halo. Before painting, I compared the area and its neighbors. At x1140 the registered reference's edges are roughly y281 and y319, and the turn near x1180 spans y308–346. These are drawing anchors, not a constant-width target. The portion of B behind A cannot be verified. A, C, D and the overall silhouette are mask-protected.

| Level | Control 874 → target → 880 | Status and correction |
|---|---|---|
| 1 · Feature | 874 ends in a thin tip; target is a turn with face, edge and stitching. 880 adds a face, local variation and turning shadow. 5,348 pixels changed, 4,294 in the new plane and 785 in the platform mask, with overlap between counts. B's median Y is 162.48, not a score. | Partial: clearer stitch anchors and more defined edge highlights are still missing. |
| 2 · Join | The end of 874 looks added. 875–878 show an abrupt emergence under A; 879 and 880 soften it and work the finishing edge, but the end still blends too softly. | Deviation: compare two registered sections shared by B and the footbed and reconstruct them together. |
| 3 · Whole foot | The change reads more clearly than 874, but B is too prominent under A and does not convey the reference's weight. | Fails: slim the emergence and model the turn into the footbed; do not increase noise. |
| 4 · Scene | Not measured for this version. | Open; do not check off or close. |

Rubric v2: F2b 0.80 (section widths); L2d 0.67 (turn); L5c 0.59 (edges); P5a 0.40 (contact); M2d and M3b 0.80 each (continuity and sheen). Do not recalculate effective weights or raise scores. Next check: from x1100 to the contact point, center the volume on B's plane and keep A and the footbed in view; recheck the foot, then the scene. FTS5 pinned to the starting commit and visual comparison completed.

    python estudio_b_de_cruce_a_asiento.py <estudio_f1_f2_contactos.py> <conjunto/materiales/scripts> <original.png> <estudio-874.png> <output>

## Linked crossing and B and D seat sections 881–884

884 narrows B as it emerges from under A and tests a shorter seat at D’s heel. B stitching is slightly clearer in a crop, but the emergence still steps abruptly and D’s end still looks like trim. Unintegrated study; 690 remains the overall control; master untouched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_COTEJO.jpg`) · [Micro-crops and red vs. 880 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_MICRORRECORTES.png`) · [Observation sections · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_SECCIONES.png`) · [Clean study 884 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/imagenes/PIE_SECCIONES_B_D_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/secciones-b-d/scripts/estudio_secciones_receptor_b_d.py`)

**Prior observation.** The wide crossing view reveals the face before its seat; it is not a strap of constant width. I marked edge pairs near x1092 (y277/309), x1148 (286/322), x1172 (301/341) and x1187 (310/347) for B; the image was not warped. On D, the end should turn over the upper sole face and cast onto that receiving face: I marked x1245 to x1285 in a view including the heel. The face hidden by A and the hidden part of D's terminal are not inferred. Both sides of each join were reopened; A, C and silhouette remain protected.

| Action | Before → target → result in 884 | Status and next test |
|---|---|---|
| P-02 · Feature | 880 had a bump as B emerged. A narrower face with a turn and anchored stitches was the goal. 884 reduces some of the bump and reveals some stitches enlarged. | Partial: the leather edge still does not consistently read separately from thread. |
| P-02 · Join / whole foot | The plane was rebuilt from crossing to footbed, but a visible break remains between A and B, and the seat is diffuse at whole-foot size. | Does not pass. The new mark follows the control geometry more than it rebuilds occlusion. |
| P-03 · Feature / join / whole foot | 880 made D look pasted to the heel. 882–884 shorten contact and paint a receiving plane, short shadow and stitches. Two faces separate in crop, but the lower edge reads as light trim at foot scale. | Feature partial, join/foot fail. Do not strengthen the strip; recover plane relief and fiber thickness. |
| P-02/P-03 · Scene | Not measured in this version. | Open. |

881 is a local B control; 882–884 test both receiving surfaces with silhouette unchanged. In 884, 5,891 pixels differ from 880 (5,167 in B's area, 724 in D's area; 103 of those are inside the sidewall mask). Median footbed Y 178.20 is a value check, not a score. Rubric v2: F2b 0.80, L2d 0.67, L5c 0.59, P5a 0.40, M2d/M3b 0.80 each (nominal; effective weights not recalculated). FTS5 pinned to the starting revision; visually checked at two scales and with a 50% overlay; no QMD. No score increases. Since B still has the same defect, do not run another pass of lighting B: move to P-04 for the contours, support and lighting of two outer toes, while P-02/P-03 remain open.

    python estudio_secciones_receptor_b_d.py <estudio_b_de_cruce_a_asiento.py> <estudio_f1_f2_contactos.py> <conjunto/materiales/scripts> <original.png> <estudio-874.png> <estudio-880.png> <output>

## Outer toes and material-specific values 885–890

889 lowers midtones in leather and the cane face without darkening the entire sandal. 890 retains that value adjustment and preserves the nails while working on outer-toe contact; the toes still do not seat naturally. 889 is a tonal study control, not an approval. 690 is still the overall control and the master remains untouched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_COTEJO.jpg`) · [Micro-crops and red vs. 884 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_MICRORRECORTES.png`) · [Tonal control 889 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_CONTROL_VALOR.png`) · [Study 890 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/imagenes/PIE_DEDOS_EXTERIORES_Y_VALOR_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-dedos-y-valor/scripts/estudio_dedos_exteriores_y_valor.py`)

**Observation before repainting.** In image coordinates, the outer toe emerges behind its neighbor: a short front face, a partial oblique nail and a contact shadow, not a border around both toes. The second toe forms a more forward wedge and separates from the next toe underneath. I inspected the group, native crops, footbed and sole at whole-foot scale. Following Víctor's feedback, sampled matching material patches rather than averaging the foot. The median is screen-RGB Y value; R−B is relative warmth, not physical pigment. The dark D and cane faces do not register to a pixel; their large differences indicate a need for more observation, not an order to match their values.

| Area | Median 884 → original → 890 | R−B 884 / original / 890 | Verdict |
|---|---:|---:|---|
| A face | 177.3 → 156.5 → 158.3 | 15 / 14 / 15 | Closer in local value; preserve texture. |
| B face | 167.3 → 157.3 → 156.3 | 15 / 15 / 15 | Closer; does not solve crossing or contact. |
| D turn | 154.5 → 107.3 → 145.2 | 14 / 12 / 14 | Partial; check position and receiving face before lowering more. |
| Ankle skin | 212.8 → 203.1 → 212.8 | 9 / 13 / 9 | Unchanged; distinguish turn from strap shadow. |
| Toe skin | 195.1 → 192.2 → 191.1 | 13 / 12 / 13 | Local value closer; shape and contact still fail. |
| Footbed | 181.5 → 177.3 → 181.5 | 15 / 15 / 15 | Unchanged to protect the upper plane's light. |
| Cane face at toe | 152.3 → 95.8 → 136.5 | 15 / 10 / 15 | Darker midtones with highest lights retained. Structure is unresolved. |

**Multilevel log.** P-04: 885–888 rebuild both profiles but wash out the nails and merge the forms; 889 isolates value and 890 tests contact and graphite while preserving the original study's cuts. Feature partial (nails are clearer than in 888), junction fails (a halo still surrounds F5), whole foot fails, scene not assessed. P-01–P-03: tonal control 889, correcting values does not move the crossing or fix heel seating; nothing is signed off. 890 changes 13,432 pixels vs 884 (2,864 in the toe area and 10,568 in tonal areas). Sample values and pixel counts are not ratings. Next: sketch the outer F5/F4 negative space and supporting skin before tackling the edge; use 889 only for tonal comparison, not as an unverified replacement for 690. Ankle remains open.

Rubric v2: F1d/e 1.10 each (notches/silhouette), F2b 0.80 (width), L2d 0.67 (turn), L3e 0.55 (penumbra), P5a 0.40 (contact), M2d 0.80 (join). Nominal weights: do not recalculate effective weights or double-count. Pinned FTS5 and direct visual source checks.

    python estudio_dedos_exteriores_y_valor.py <estudio-884.png> <original.png> <output>

## F5 and F4 negative spaces and receiving plane 891–896

896 tests two independent edges and a short shadow on the footbed. The outer nail reads as a lighter plane in the crop, but F5 still appears haloed and the whole foot does not seat more naturally. Unintegrated; 889 remains a tonal study control, 690 the overall control, and the master untouched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_COTEJO.jpg`) · [Micro-crops and red vs. 889 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_MICRORRECORTES.png`) · [Negative-space sketch · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_BOCETO.png`) · [Study 896 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/imagenes/PIE_CONTRAFORMAS_F5_F4_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/contraforma-y-apoyo/scripts/estudio_contraformas_f5_f4.py`)

**P-04, observation and method.** Two tips were anchored in the native crop: F5 emerges higher behind the adjacent toe and ends near (901,365); F4 reaches forward and ends near (927,379) in the registered sketch. These are not anatomical measurements or warp anchors. The crop was widened to include the upper footbed and lip: contact is not one continuous diagonal under every toe. Nail anchors were reassessed after the first comparison: F5 had been marked too high and outward; 895–896 lower the plate into the observed turn. F3 and the outer rim are protected. Leather, sole and the value adjustments in 889 are unchanged.

| Level | Control 889 → goal → 896 | Status |
|---|---|---|
| Feature | The old rim obscures F5's small turn. The sketch separates negative space and 896 draws individual nail plates and short shade for each toe. F4’s nail cut is softer than the reference. | Partial. |
| Join | The receiving surface is repainted where the old rim sat; 480 pixels change in the defined contact area. The dark is localized but a narrow light still surrounds the smaller toe. | Fails; match its edge to the footbed plane. |
| Whole foot | 3,277 pixels change vs. 889; weight does not read clearly enough upon reducing. | Fails. Extent is not quality. |
| Scene | Not measured for this study. | Pending. |

891–894 test substrate and paint fill; 895 moves the nail onto its observed plane; 896 preserves more dorsal detail and rechecks the fit. FTS5 pinned to the starting revision; the five-toe sheet and rubric were reread. Rubric v2: F1d/e 1.10 (arcs/silhouette), F2b 0.80 (local width), P5a 0.40 (contact), L2d 0.67 (turn), L3e 0.55 (penumbra), L5c 0.59 (edges). These are nominal weights; no rating increase. **Change mechanism:** full fill and local cleanup both failed. Do not add a further shadow to F5. Rotate to P-03 and study D, footbed and sidewall with three sections by face and a separate color reading; keep P-04 open.

    python estudio_contraformas_f5_f4.py <control-889.png> <estudio-890.png> <original.png> <output>

## Homologous faces and heel support at D 897–901

901 removes much of the old dark tail from the skin and separates three heel faces. D’s turn reads more clearly, but it does not yet seat naturally in the footbed, and the adjacent ground still reads too light. Unintegrated study; 889 remains the tonal control, 690 the overall control, and the master untouched.

[Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_COTEJO.jpg`) · [Micro-crops and red vs. 889 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_MICRORRECORTES.png`) · [Sample map · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_SECCIONES.png`) · [Study 901 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/imagenes/PIE_TALON_CARAS_HOMOLOGAS_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/d/tres-caras-receptor/scripts/estudio_talon_caras_homologas.py`)

**P-03, observation first.** In the wider crop, the old dark extends into skin in front of D; it is not another leather face. I compared three visible D sections: upper, turn and end. The right edge of 889 is narrower than the registered reference, so no reference silhouette or pixels were imported. The upper face is not washed out; the turn partly is. Isolated clean skin, the old mark, footbed, sidewall and ground. 901 protects A/B/C, toes, silhouette and ground outside the bounded edit.

| Face | Median Y 889 → original → 901 | R−B, same order | Local verdict |
|---|---:|---:|---|
| D upper | 157.5 → 162.8 → 156.3 | 15 / 14 / 14 | Do not darken under a global rule. |
| D turn | 175.3 → 127.4 → 169.3 | 14 / 12 / 14 | Some of the old sample box now falls on a different face; diagnostic difference, not a pigment target. |
| D lower | 154.5 → 135.1 → 138.3 | 15 / 13 / 14 | Closer in the sample, not the whole leather face. |
| Clean skin | 189.6 → 213.3 → 189.6 | 11 / 12 / 11 | Untouched control. |
| Old mark on skin | 145.5 → 193.6 → 198.3 | 14 / 13 / 14 | Spurious dark removed; do not broaden the new light. |
| Footbed | 166.5 → 168.2 → 155.6 | 15 / 15 / 14 | Slightly too dark and cool; recalibrate lighting and edge. |
| Cane sidewall | 160.5 → 137.1 → 152.3 | 15 / 12 / 14 | Partial; texture needs thickness and bindings. |
| Ground | 231.4 → 201.6 → 231.4 | 7 / 11 / 7 | Not repainted. Recheck the cast shadow when contact is solved. |

**Multilevel test.** 897–900 vary face width, shadow and receiver; 901 removes the remaining dark tail and shifts the value transition onto the side face. Feature partial: dark tail disappears in crop but stitching does not read clearly. Junction fails: a soft dark transition sits beside the footbed. Whole foot partial: skin is separated but the leather still looks applied; scene not measured. 3,161 pixels change vs. 889, including 987 on D’s face and 798 in the receiver by masks. Rubric v2: F2b .80, L2d .67, L5c .59, P5a .40, M2d/M3b .80; nominal, effective weights not calculated, no score changes. FTS5 pinned at start and sources opened; QMD not used. **Next:** do not darken the entire heel. Open P-05 to check both faces of C and the knot’s cast shadow, preserving the return; D remains open and needs a rebuilt receiving plane rather than more uniform value.


    python estudio_talon_caras_homologas.py <control-889.png> <original.png> <output>


### Fastening overlap and ankle contact 902–906

**Before painting.** C wraps the ankle and disappears under the knot. The front turn covers the root of the tail and the back turn re-emerges to its right. The visible tail runs from roughly (1236,229) to (1235,317) in the case coordinates; two longitudinal values and a short shadow separate it from skin. The back of the knot is hidden. In 901 two hollow U shapes stood in for volume and the long one ended near y=285.

**P-05.** 906 replaces hollow outlines with a turned knot and a longer tail with two visible faces. The change reads in the whole foot, but the knot highlight remains even, traces of the old loop survive, and the band leather is still regular. 906 remains an unintegrated study; 901 is the heel study; 889, tonal control; 690, general control; master untouched.

- [ ] **N1, feature · partial (L2d 0.67; L2g 0.45; M3b 0.80).** 902–905 still read as a tube; 906 separates two faces. Medians in registered local windows, 901 → reference → 906 (8-bit Y′): knot 84.8 → 134.6 → 133.1; tail 187.9 → 142.2 → 138.8 (901 sampled skin because the tail was missing); band 78.6 → 108.1 → 97.6. These are not grades.
- [ ] **N2, junction · fails (P3a 0.50; P5a 0.40; M2d 0.80; L3e 0.55).** The front turn reads in front of the tail, but part of the old outline remains by the right turn. The shadow still does not lock the band → knot → skin transition into place.
- [ ] **N3, whole foot · partial.** The tie now has weight at native size. 4,279 pixels differ (3,495 with maximum RGB difference ≥ 6); the count does not measure quality. The sole and lower D support were protected; wear and stitching on C and integration with D remain open.
- [ ] **N4, scene · unmeasured.** Nothing was integrated into the composition or changed in the master. No grade increase. Nominal rubric v2 weights; effective weights not calculated.

Next: inspect the A/B crossing and its support. Keep C open: check where the light changes direction from band to turn without tracing the perimeter.

[Comparison and 50% overlay · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_COTEJO.jpg`) · [Crops and red vs 901 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_MICRORRECORTES.png`) · [Inspected series · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_SERIE.jpg`) · [Study 906 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/imagenes/PIE_AMARRE_C_ESTUDIO.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/c/amarre-y-contacto/scripts/estudio_amarre_c.py`)

**Replay from the series root:** python scripts/estudio_amarre_c.py /path/base901.png /path/original.png imagenes. The reference is registered for comparison and sampling, never used as paint pixels.


### Profile and width of strap C 907–911

**Before painting.** Both edges and the centerline were measured on seven normals to the visible reference centerline (x1152,1166,1180,1194,1208,1222,1228). The upper left edge is cropped and the right edge occluded by the knot; neither was extrapolated. The bright stroke in 906 is not the edge: the boundary is leather → skin. In the reference, the band sits lower and both edges curve continuously.

**P-05.** 911 lowers and narrows the visible ankle band while preserving the knot, return and heel. The middle section is closer to the reference, but the knot entry is still too wide and the leather lacks the original changes in value and natural stitching. The mid-face ended too dark in one section and remains too light in others. Unintegrated study, no grade change; retain 906 as tie control, 690 as general control, and leave the master untouched.

- [ ] **N1, profile · partial (F1a/F1b 1.10 each; F2b 0.80).** Drawn widths 906 → reference → 911 in px: 27.9→23.3→22.0; 28.8→22.3→22.3; 28.8→21.0→19.9; 27.8→22.4→21.6; 28.2→21.6→20.7; 29.3→24.0→24.2; 30.3→23.2→28.1. Mean absolute centerline offset falls from 11.5 to 1.1 px in those visual traces; this is not automated segmentation or a grade.
- [ ] **N2, junction and material · fails (L2d 0.67; L3e 0.55; M2d 0.80; P3a 0.50).** At x1228 there is about 4.9 px of excess width and a skin step at the upper edge. Homologous mid-face Y′ (906→ref→911): x1166 162.5→124.7→157.4; x1194 150.2→146.3→123.1; x1222 134.1→111.1→130.2. Redistribute value rather than darkening or lifting the entire band.
- [ ] **N3, whole foot · partial.** Profile changes read at native size; 4,875 pixels differ (4,139 with max RGB Δ ≥6). These counts are not a score. Skin still feels flat and leather texture lacks direction.
- [ ] **N4, scene · unmeasured.** No integration or master changes. Nominal rubric v2 weights; effective weights not calculated.

Next: inspect only the knot entry in a wider crop, separate the end of the band from the start of the skin, and rebuild the contact shadow before returning to A/B. Protect the six closer sections and the existing knot.

[Comparison and 50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_COTEJO.jpg) · [Crops and red vs 906](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_MICRORRECORTES.png) · [Seven sections](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_SECCIONES.png) · [Inspected series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_SERIE.jpg) · [Study 911](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/imagenes/PIE_PERFIL_CORREA_C_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-y-anchura/scripts/estudio_perfil_c.py)

Replay from the series folder: python scripts/estudio_perfil_c.py /path/base906.png /path/original.png imagenes. The reference is used for measurements and comparison, not for painting.


### Seating strap C into the knot 912–917

**Before painting.** The wide view of x1220–1233 reveals three signals: the leather end, a tight shadow where it goes under the turn, and a short widening wedge over skin. They are not one outline. The front of the knot covers the end. 911 had a high tooth, a swollen leather junction and nearly uniform skin underneath. Only the visible section was rebuilt; the tail was protected and no hidden return was invented.

**P-05.** 917 removes part of the step by the knot and adds a shadow wedge beneath the band. It seats better in the crop, but the knot still looks tubular and the outer turn does not separate clearly from D in the whole foot. 917 stays unintegrated; retain 911 as profile control, 906 as knot control, 690 as general control; master untouched.

- [ ] **N1, profile and value · partial (F1b 1.10; F2b 0.80; L2d 0.67).** The upper edge flows into the knot better in the crop. Three normals at x1226/1228/1230 suggest a target of ≈22 px; these are design traces, not verified widths in the finished paint or comparable directly to 911 figures in the earlier session (the trace changed). Local Y′ for mid-face, 911→reference→917: 125.4→144.2→136.1.
- [ ] **N2, contact · partial and fails (P3a 0.50; P5a 0.40; M2d 0.80; L3e 0.55).** Y′ at the dark entrance 123.4→98.0→99.1, but on skin underneath 193.0→86.5→122.0 and above the step 189.2→171.8→203.3. The cast shadow has a clearer root, but the upper skin remains too light. Turn core and tail held unchanged.
- [ ] **N3, whole foot · partial.** The change is clearer in the crop than in the foot. 2,038 pixels differ (1,057 with max RGB Δ ≥6); this is not a quality measure. Outer turn still visually merges with D.
- [ ] **N4, scene · unmeasured.** No integration or master changes. No grade change; rubric v2 nominal weights, effective weights not calculated.

Next: rotate to the A/B crossing. Revisit C only with a different approach to the turn (two faces, stitching and relation to D), not by darkening the same wedge again.

[Comparison and 50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_COTEJO.jpg) · [Crops and red vs 911](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_MICRORRECORTES.png) · [Inspected series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_SERIE.jpg) · [Study 917](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/imagenes/PIE_ENCAJE_CORREA_C_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/encaje-nudo/scripts/estudio_encaje_nudo_c.py)

Replay from the series folder: python scripts/estudio_encaje_nudo_c.py /path/base911.png /path/original.png imagenes. The reference is used for measurements and comparison, not for painting.


### Visible profile and support of strap B 918–923

**Before painting.** The origin of B is hidden under A. The visible upper edge turns gently after the crossing; below is a shaded face turning towards the footbed, with a short dark wedge separate from the sole highlight. 917 had a light edge coming out from A and an end cut off before the reference seat. Rebuilt the visible profile, occlusion, worn leather values and receiver shadow in a copy without painting behind A.

**Independent export check.** The five normals were fixed along the visible reference centerline before painting: (1117,293), (1134,300), (1151,306), (1168,317), (1185,327). Approximate positions in px along each normal, read from the clean exports and their strip profiles, with a visual tolerance of ±2–3 px. First value is high edge, second lower edge, not the painting guides. “?” = edge uncertain because leather and shadow merge. Do not average widths using incomplete rows.

| Station | Reference | 917 clean | 923 clean |
| --- | --- | --- | --- |
| S1 | −19 / +18 | −9 / +19 | −20 / +19 |
| S2 | −22 / +17 | −15 / +17 | −21 / +19 |
| S3 | −23 / ? | −17 / +18 | −20 / +19 |
| S4 | −25 / ? | −16 / +17 | −23 / +19 |
| S5 | −25 / ? | ≈−15 / ? | ≈−22 / ? |

**P-02.** 923 adjusts the emergence under A and takes the face of B to the footbed. Its upper curve moves closer to the reference in five normals read from the clean export. A little light gap survives at the crossing and the end still reads as a stuck-on rectangle in the whole foot; stitching is not legible. 923 stays unintegrated, no grade change; retain 917 for C/D and 690 as general control; master untouched.

- [ ] **N1, profile/material · partial (F2b 0.80; L2d 0.67; L5c 0.59).** The upper edge is closer, but width towards the seat is not validated. Registered Y′ windows 917→reference→923: upper 179.6→163.8→159.4; face 151.5→145.5→141.4; turn 97.5→124.3→114.4. A window where material shifted is not an average of equivalent leather.
- [ ] **N2, junction · fails (P3a 0.50; P5a 0.40; M2d 0.80; L3e 0.55).** Wedge on receiver 167.5→83.4→124.5; still light, with a light rim remaining beyond the face. A light slit remains at the crossing by A.
- [ ] **N3, foot · partial.** Visible change in course and mass, but the end still appears pasted on. 6,658 differing pixels (5,799 with max RGB Δ ≥6) do not measure quality; C/D and A's path were protected.
- [ ] **N4, scene · unmeasured.** The whole-foot crop is not the scene; no integration, grade, or master changes. Rubric v2 nominal weights; effective weights not calculated.

Next: compare the end of B, its almost lost edge as it turns, and the adjoining dark wedge. Measure separately from the footbed highlight; another rim or a wider face will not solve the problem. Preserve the upper profile and the path of A.

[Comparison and 50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_COTEJO.jpg) · [Crops and red vs 917](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_MICRORRECORTES.png) · [Strips along normals](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_NORMALES.png) · [Station positions](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_ESTACIONES.jpg) · [Inspected series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_SERIE.jpg) · [Study 923](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/scripts/estudio_b_perfil_y_apoyo.py)

Replay from the series folder: python scripts/estudio_b_perfil_y_apoyo.py /path/base917.png /path/original.png imagenes. The reference is used for measurements and comparison, not for painting.

## Turn and seat of strap B 924–929

**P-02.** 929 is a study, not integrated. 923 remains the B-profile control, 690 the general control, and 452 is unchanged.

- **Prior observation.** In the reference, the turned edge disappears into a diagonal dark wedge; the short highlight on the leather is not the bright line of the sole. In 923 they read as a double piping around a flat end. The lower edge at S3–S5 cannot be reliably separated from the shadow. The hidden attachment is not inferred.
- [x] **Checked, not approved:** six exports 924–929 inspected at crop and full-foot scales; 50% comparison and five fixed normals from 923, upper edge protected and paint masks not used as measurements. All pixels outside x1137–1224/y316–374 are unchanged. 2,935 pixels changed, 1,755 with max ΔRGB ≥6.
- [ ] **N1 · Feature, partial.** Receiver 124.5 → 83.4 → 79.8; turn 114.4 → 124.3 → 127.1; end 104.4 → 91.6 → 84.8 (median Y′, 923 → original → 929). 925/926 clog the wedge; 929 places values better but still does not convey a sewn edge. No visible shift in upper S1–S4; no discernible upper-edge shift at S5, only the shadow near the base changes. F2b 0.80; L2d 0.67; L2g 0.45.
- [ ] **N2 · Junction, fail.** The contact shadow improves somewhat; the footbed remains flat and the highlight on the receiving edge still separates the end from the sole. Closer values do not prove support. The slit under A remains. M2d 0.80; P5a 0.40; L3e 0.55; L3g 0.40.
- [ ] **N3 · Whole foot, partial.** 923’s profile and the lighter sole are preserved; the reference reads as continuous relief, the study still reads as separate pieces. [ ] **N4 · Scene:** not measured; a whole-foot crop is not the scene.
- **Next:** rotate to P-01, footbed/sidewall, and trace the origin of the highlight separating leather and sole before repainting B again. Split the platform into top, turn and woven sidewall; combine volume, contact shadow, cane and highlights. Check continuity by A and B without reopening their profile. Current nominal rubric weights; effective weights are not assigned.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_COTEJO.jpg) · [Crops and red vs 923](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_MICRORRECORTES.png) · [Fixed normals](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_NORMALES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_SERIE_PIE.jpg) · [Study 929](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/scripts/estudio_asiento_b.py)

From the drawing root with the separate original and Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/scripts/estudio_asiento_b.py common/ejemplos/cuenco/pruebas/pie/correas/b/perfil-y-apoyo/imagenes/PIE_B_PERFIL_Y_APOYO_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes
```

## Cane sidewall and footbed support 930–935

**P-01.** 935 is a study, not integrated. Controls: 929 for B seating, 923 for the B profile, and 690 overall. 452 is unchanged.

- **Prior observation.** In the reference, broken highlights and ties cross the lip into the dark sidewall, which has layered bundles, gaps and recesses. In 929 a continuous bright stripe divides the smooth footbed and sidewall. The crop covers the latter toe section, under A and under B; it does not reach the entire heel. Script curves define paint bounds, not measurements of the original profile.
- [x] **Checked, not approved:** six exports 930–935 at crop and full-foot scales. 935 combines three fibre directions/layers, bundle shadows and short ties over the turn; skin, strap routes, silhouette, and contact wedge are preserved. 5,805 pixels changed, 4,927 with max ΔRGB ≥6. The overlay is diagnostic, not a source of pixels for the study.
- [ ] **N1 · Feature partial.** Bundles are distinguishable instead of pure piping; ties are still small and do not cross the lip with the reference’s relief. Y′ 929 → reference → 935: front 133.5 → 106.2 → 126.4; middle 165.5 → 175.6 → 144.4 (regression); below B 146.1 → 115.0 → 119.4; wedge 79.8 → 83.4 → 79.8. Coordinates in the script. These are registered samples, not proof of like-for-like plane equality. L2d 0.67, L2g 0.45, L5c 0.59, no effective weight assigned.
- [ ] **N2 · Junction fails.** The middle loses too much of the bright upper face; the new sidewall looks attached as a separate piece, and the ties do not connect the upper light to their shadow below. P-02 under B remains open; M2d 0.80, L3e 0.55.
- [ ] **N3 · Whole foot partial.** Weave is visible at full-foot scale; toe and heel do not yet continue seamlessly from this segment. [ ] **N4 · Scene not measured.**
- **Next:** reconstruct the turn and contact under A with toe side and sidewall in the same crop; restore the bright central upper face without reinstating the uniform stripe. Give ties visible entrances, exits and shadows as they cross the lip. Protect accepted shapes and do not add more generic texture along the entire sidewall. If the junction remains unresolved, keep P-01 open and move to F1/F2 support.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_COTEJO.jpg) · [Crops and red vs 929](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_MICRORRECORTES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_SERIE_PIE.jpg) · [Study 935](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/scripts/estudio_cana_plantilla.py)

From the drawing root with the separate original and Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/scripts/estudio_cana_plantilla.py common/ejemplos/cuenco/pruebas/pie/correas/b/asiento-y-remate/imagenes/PIE_B_ASIENTO_Y_REMATE_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes
```

## Footbed lip and ties 936–941

**P-01.** 941 remains a study; immediate base 935, B contact control 929, B profile control 923, and overall control 690. 452 unchanged.

- **Prior observation.** In the reference crop, the pale footbed turns into a dark sidewall at an uneven lip; the pale loops have openings and shadows. Under A, the contact extends lower than in 935. Pointwise comparisons cannot be used where the two images show different planes: a sole pixel can fall on leather in the reference.
- [x] **Checked, not approved:** six exports 936–941 compared in crop and whole foot; 50% comparison of 941. Paint confined to the edge of the footbed and upper sidewall, protecting skin and the route of A. 3,693 pixels changed, 2,494 with max ΔRGB ≥6. Reference pixels are only used in diagnostic panels.
- [ ] **N1 · Feature partial.** Front lip (985,403) Y′ 153.1 → 191.4 → 168.1; middle (1064,399) 144.4 → 175.6 → 160.2 (935 → reference → 941), a local recovery from 935. Registered regional samples, not proof of thickness. (1066,388) and (1080,391) are not treated as equivalent because A occludes part of the reference; these samples cannot justify a tone change. 938 and 939 arch the tie but barely interrupt the sidewall face. L2d 0.67, L2g 0.45, L5c 0.59.
- [ ] **N2 · Junction fails.** The light-dark division makes the turn clearer; ties still do not enter through plausible occlusion and A has too much clearance at the seat. M2d 0.80, L3e 0.55, P5a 0.40; nominal, not effective, weights.
- [ ] **N3 · Whole foot partial.** Cane and lip are visible but do not fix unsupported toes. B’s wedge is protected: (1179,352) unchanged. [ ] **N4 · Scene not measured.**
- **Next:** rotate to F1/F2 (P-04). Separate self-shadow, short contact shadow and projected shadow on the footbed, recording the nail, fold and side plane without widening the toe. Before touching leather or the lip, use the overlay to check which original contours or contacts have a different neighbour in the study. Keep P-01/P-02 open.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_COTEJO.jpg) · [Crops and red vs 935](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_MICRORRECORTES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_SERIE_PIE.jpg) · [Study 941](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/scripts/estudio_labio_atados.py)

From the drawing root with the separate original and Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/scripts/estudio_labio_atados.py common/ejemplos/cuenco/pruebas/pie/suela/cana-y-plantilla/imagenes/PIE_CANA_Y_PLANTILLA_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes
```

## Contact and turn of F1 and F2 942–947

**P-04.** 947 remains a study; immediate base 941, overall control 690, 452 unchanged.

- **Prior observation.** F1 is the visible toe beside A; F2 is just left of it. The reference has a staggered lower edge, a narrow gap and a broken nail rim; shadow is broader near the gap and disappears under the toe. In 941, two thin divider lines drop abruptly to a fairly straight base. Observed landmarks: central gap about x1006/y389 in the reference; the study line falls near x1006/y387. At x1024 frontal contact is about y392 (reference), y384–386 (941), and y392 (947); image readings with 2–3 px visual tolerance. Misalignment between planes means contact samples cannot be taken as skin reflectance measurements.
- [x] **Checked, not approved:** six exports 942–947 observed in crop and whole foot, with a 50% comparison for 947. 3,419 pixels changed, 2,667 with max ΔRGB ≥6. A, other straps and sole lip preserved. Reference pixels are only used in diagnostic panels.
- [ ] **N1 · Feature partial.** 942–946 have dirty grain and little form; 947 reduces the noise and restores a lighter plane, nail rim, and folds, but the nails look too similar and F1’s pad remains round. Sample row Y′ 941 → reference → 947: F1 front 168.1 → 181.5 → 167.4; F1 contact region 178.7 → 139.0 → 151.4; F2 region 177.5 → 143.1 → 148.9. These are points on the registered junction, not pigment measurements. F1b (1.10), L2d (0.67), L2g (0.45).
- [ ] **N2 · Junction fails.** The gap shadow reads, but a continuous bright lower edge prevents both shadows from looking like contact. Reopen the receiving footbed too. P5a 0.40; L3e 0.55; L5c 0.59, nominal weights; effective weights not calculated.
- [ ] **N3 · Whole foot partial.** Lower local contour and visible nails, but the foot does not carry weight convincingly. [ ] **N4 · Scene not measured.**
- **Next:** reconstruct F1/F2’s edge with the receiving surface, not by adding another stripe. Establish whether the highlight belongs to skin or footbed; connect shadow to load points and preserve a soft side shadow. If the halo persists, rotate to C and tackle width and profile together. P-01, P-02, P-04 open.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_COTEJO.jpg) · [Crops and red vs 941](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_MICRORRECORTES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_SERIE_PIE.jpg) · [Study 947](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/scripts/estudio_apoyos_f1_f2.py)

From the drawing root with the separate original and Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/scripts/estudio_apoyos_f1_f2.py common/ejemplos/cuenco/pruebas/pie/suela/labio-y-atados/imagenes/PIE_LABIO_Y_ATADOS_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes
```

## Continuous profile of strap C 948–953

**P-05.** 953 remains a study; immediate base 947, 906 was Víctor’s chosen comparison, 690 remains the overall control, and 452 is unchanged. 953 was shown in chat at the user’s request, after 47 comparisons since 906.

- **Prior observation.** Víctor confirmed the 50% original-on-906 plate. 947 still has an upper-edge step in the middle and a sudden widening at the knot. In the reference both edges change direction more continuously and disappear below the knot. Width is read perpendicular to the reference axis, not vertically.
- [x] **Checked, not approved:** six exports 948–953 compared, with seven fixed normals on clean images. At x1194, approximate visible (upper, lower) edges in px: reference (−14,+12), 947 (−16,+6), 953 (−11,+12); at x1166 about (−13,+11), (−14,+6), (−11,+11). Visual tolerance 2–3 px; apparent width remains short and is not the paint mask width. One edge near the knot cannot reliably be separated from folded leather; no hidden width is inferred. 3,642 px changed, 2,645 with max ΔRGB ≥6. Knot and rest of foot protected. Reference used only for diagnostics.
- [ ] **N1 · Feature partial.** The most visible step is gone; the leather runs more continuously, but its entry is too pale. Y′ 947 → reference → 953: midface x1194 123.4 → 135.6 → 134.1; entry x1222 116.1 → 121.1 → 132.4. F1b (1.10), F2b (0.80), L2d (0.67).
- [ ] **N2 · Junction fails.** The knot junction resembles a pale rounded turn; stitches are not legible. M2d (0.80), L2g (0.45), L5c (0.59); nominal not effective weights. [ ] **N3 · Whole foot partial.** Profile change reads at full-foot scale; the junction does not. [ ] **N4 · Scene not measured.**
- **Next:** reconstruct the entry plane at the knot and its short shadow; hold both edges and distinguish leather highlights from stitch points. Do not widen the entire run. Keep P-01, P-02, and P-04 open.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_COTEJO.jpg) · [Crops and red vs 947](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_MICRORRECORTES.png) · [Fixed normals](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_NORMALES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_SERIE_PIE.jpg) · [Study 953](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/scripts/estudio_perfil_continuo_c.py)

From the drawing root with the separate original and Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/scripts/estudio_perfil_continuo_c.py common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/dos-apoyos-f1-f2/imagenes/PIE_F1_F2_DOS_APOYOS_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes
```

## Strap C knot entry and stitches 954–958

**P-05.** 958 restores the shadow under the fold without shifting the 953 profile; the knot still reads as round, and the stitching is lost at full-foot scale. Local study, not integrated; 452 is unchanged and so is the score.

- **Before painting.** Separate the oblique leather face, the dark area under the turn, the broken cord highlight, and short contact shadow. The reference has no uniform bright line: the exposed fibers emerge from small dark entry points, and the cord interrupts the profile. The occluded edge is not measurable.
- [x] **Test run, not approved:** 954 emphasizes the plane, 955 contact, 956 wear and stitches, 957 balances all three, and 958 adds two planes to the knot's visible turn. All five exports were inspected in the crop and at full-foot scale; 958 is retained as evidence. 1,072 pixels changed (671 with max ΔRGB ≥6). Exact equality outside the local area. The reference was only used in comparisons.
- [ ] **N1 · Feature partial.** Median Y′ across 5×5 samples, 953 → reference → 958: front 132.4 → 116.0 → 120.3; under the fold 125.4 → 86.5 → 84.1; turn face 149.0 → 138.1 → 143.0; contact 151.0 → 133.9 → 132.1. These are registered samples, not width measurements or proof of occlusion. L2d (0.67), L3e (0.55).
- [ ] **N2 · Junction fails.** The dark patch reads as an entry, but the turn is still tubular and marks do not look like anchored threads. M2d (0.80), L2g (0.45), L5c (0.59); nominal weights, effective weights not assigned. The five farther normals preserve the apparent profile, and the hidden edge on both entry normals remains uncertain.
- [ ] **N3 · Whole foot partial.** Localized darkening is visible, but the knot and stitches do not read as resolved.
- [ ] **N4 · Scene not measured.** No full temporary composition was made.
- **Next:** leave P-05 and its junction open and rotate to F1/F2. Rebuild contact, lit front, and self-shadow together without turning the halo into a rim. Keep P-01, P-02, and P-03 open.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_COTEJO.jpg) · [Crops and red vs 953](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_MICRORRECORTES.png) · [Fixed normals](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_NORMALES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_SERIE_PIE.jpg) · [Study 958](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/scripts/estudio_entrada_cosido.py)

From the drawing root with Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/scripts/estudio_entrada_cosido.py common/ejemplos/cuenco/pruebas/pie/correas/c/perfil-continuo/imagenes/PIE_C_PERFIL_CONTINUO_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes
```

## C position without widening 983

Sweep of 114 clean sections on the same interpolated normals: 11 centers retain both edges in both images on three consecutive sections (B: 5, C: 3, D: 3, A: 0). B/D gains and the unconfirmed diagonal were protected. The three C sections are neighbors, not independent evidence for the entire strap.

**(correction) C, middle section:** measured center moves from +0.2 to +3.1 px along the same normal, versus +3.1 reference; width holds (23.5 → 23.6 px; reference 23.5). The rendered result introduces a double pale edge and a ripple at the end of the correction. Numeric local agreement does not justify retaining this as a visual gain.

**Status:** 983 is a 336-pixel test, unintegrated, no grade change. The instep and unresolved diagonal are untouched; 982 remains the study baseline, 452 the unchanged master. Partial N1 for C; N2/N3 not accepted, N4 not measured.

F1b (1.10) and F2b (0.80), nominal rubric v2 weights; no effective weights or new grade.

**Next:** reconstruct the receiving plane exposed by a two-edge shift instead of repeating the same displacement or changing width. Keep the diagonal frozen until the intended segment is identified.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_C_CENTRO_SIN_ENSANCHE_PIE.jpg) · [Strap C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_C_CENTRO_SIN_ENSANCHE_C.jpg) · [Measurements](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medida_983.csv) · [Sweep](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/barrido_982.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_983.py) · [Station detector](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/buscar_tramos_medibles.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_983.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png /path/output
```

## B width and D position 982

**Status:** both corrections on one output, 607 pixels change. The improvement is verified at the measured stations, not along the whole straps or in the full foot. Study 982, unintegrated, no grade change; master 452 unchanged. N1 partial, N2/N3 do not close the issue, N4 not measured.

1. (correction) B2: width moves from 36.1 to 40.5 px; 41.6 in the registered reference. The measured center holds. The width deficit is reduced, but the join with A retains its rim.
2. (correction) D4: center moves from −4.3 to −1.4 px along the normal, versus −1.2 in the registered reference. Width is preserved: 18.2 → 18.3 px. The inner edge still reads as a dark line, so contact remains open.

**Plan and control:** proportional B2 width target (B2–D4 centers) ≈40.6 px at the 981 scale; expand both edges without moving the axis. Reposition D4 within the existing registration without widening it, then rebuild only the newly exposed receiving plane separately. Red shows changes; all measurements use clean exports, same detector and normals. D3 measured edges are unchanged from 981, but there is no reliable reference width there. B1/B3–B5 and D1/D2/D5 remain unresolved. F1b (1.10) and F2b (0.80), nominal rubric v2 weights; effective weights not calculated.

**Next:** do not widen B2 more or shift D4 based on the local result. Find a second measurable edge checkpoint on each strap to assess continuity, without reading shadows as boundaries.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_PIE.jpg) · [Strap B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_B.jpg) · [Strap D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_D.jpg) · [Study 982](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png) · [Measurements](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_982.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_982.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_982.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_ESTUDIO.png /path/original.png /path/output
```

## Widths of all four straps 981

Plan: address only width and position of visible A/B/C/D edges; no uniform widening or estimation of occluded material. 50% overlay and comparable normal strips.

**Status:** four profiles and their segments checked on the same 981 output. Five normals per strap were frozen; the clean export is evidence, not the warp guide. No new texture or stitching. Unintegrated study, no verified overall gain, master 452 unchanged. 16,226 pixels change. N1/N2/N3 partial; N4 not measured.

1. A: midsection width and position come closer, but adjacent skin distorts; do not retain the raster displacement.
2. B: station 2 already had comparable width; the edit adds waves elsewhere along the edge. Do not retain as a width correction.
3. C: the center widens and is closer, but the upper edge gains a kink before the knot.
4. D: the midsection gains width along the outside edge. The lower end still does not sit correctly.

**Approximate readings on clean output, original → 980 → 981; ±2–3 px per edge:** A3, edges −19/+34 → −32/+18 → −29/+25: width near reference, center still offset. B2, −21/+17 → −20/+17 → −21/+16: no resolvable change. C3, −12/+14 → −8/+14 → −11/+17: width closer, center still to the right of reference. D3, −8/+13 → −9/+4 → −9/+7: outer extent approaches, still too narrow. A4/A5 contact-side, lower B4/B5 and C entry left uncertain due to blending or occlusion. F1b (1.10) and F2b (0.80), nominal rubric v2 weights; no new score.

**Next:** rebuild the leather edges separately from the receiving skin, without distorting neighbors. Keep B segments whose width is already close and address only a measurable edge. Reuse the same normals to check regressions.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_PIE.jpg) · [Strap A](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_A.jpg) · [Strap B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_B.jpg) · [Strap C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_C.jpg) · [Strap D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_D.jpg) · [Normals A](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_A_NORMALES.jpg) · [Normals B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_B_NORMALES.jpg) · [Normals C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_C_NORMALES.jpg) · [Normals D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_D_NORMALES.jpg) · [Study 981](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_981.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/lote_anchos_981.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_ESTUDIO.png /path/original.png /path/output
```

## Fourteen fit changes in one run 980

Plan: address F4/F5 gap and heel shadow alongside twelve other shape, occlusion or support changes. Clean and 50% overlay comparisons, in crops and whole foot.

**Status:** 14 changes from 979 in one run, reviewed in parallel on a single output. 3,644 pixels change. No verified overall gain; 980 is a study, not integrated and no score increase. N1/N2/N3 partial, N4 not measured, master 452 unchanged.

1. (correction) F4/F5 gap: patch contrast is lower but the gap is still soft.
2. (correction) Heel: shadow still detaches; do not retain.
3. Fifth toe outer side: added volume bulges too far.
4. F2/F3 gap: the line still dominates over actual separation.
5. F1 side plane: slightly better turn close up.
6. A opening: another step shows; unresolved.
7. B distal fold: more localized face in close-up.
8. B end: more legible but not convincingly seated.
9. C knot face: more local volume, still too smooth.
10. Short C end: trim barely visible.
11. Outer D edge: change barely visible.
12. Footbed in front of D: the separation still looks like a line.
13. Front cane face: darker but still too uniform.
14. Footbed edge before A: more localized highlight, no clear overall gain.

**Rubric v2:** F1b (1.10), F1c (1.10), F1d (1.10), P4a (0.60), P5a (0.40), P5e (0.40); nominal weights, no effective weights or double penalty.

**Next:** discard the external heel halo and reconstruct support from the visible silhouette and contact points, not another shadow curve. Do not retain the fifth-toe bulge. Batch with other zones in one output.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_PIE.jpg) · [Instep](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_EMPEINE.jpg) · [Cord](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_CORDON.jpg) · [Heel](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_TALON.jpg) · [Toe end](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_PUNTA.jpg) · [Study 980](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_980.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_980.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_ESTUDIO.png /path/original.png /path/output
```

## Twelve fit changes in one run 979

Plan: rebuild the knot turn and D boundary without a pale stripe, plus ten distinct edge, occlusion and contact changes. Clean and 50% overlay comparisons, in close-up and full foot.

**Status:** 12 changes composed in one run and reviewed in parallel by zone on 979, with no variants. 3,096 pixels changed from 978. Two local defects were corrected, with no verified overall gain. 979 is unintegrated, no score increase; 452 unchanged. N1/N2/N3 partial; N4 not measured.

1. (correction) C knot: restored the cut return; it still reads as round.
2. (correction) D strap: removed the pale stripe; fit is still unconvincing.
3. Lower B edge: clearer in close-up.
4. Shadow under B: more localized but does not yet ground the strap.
5. Short C end: bevel barely visible.
6. Opening behind C: separates somewhat better from the leather close up.
7. Rear C contour: too slight to judge in the full foot.
8. Heel rim: still blends into the footbed.
9. Fifth toe: slightly rounder tip.
10. Gap between fourth and fifth toes: too dark.
11. Skin below A: step still present along the opening.
12. Heel shadow: detached from the sole.

**Rubric v2:** F1b (1.10), F1c (1.10), P4a (0.60), P5a (0.40), P5e (0.40); nominal weights, no effective weights or double penalty. Contacts remain open.

**Next:** reconstruct the F4/F5 negative space from visible geometry and check what part of the heel shadow actually touches the rim before painting it. Batch these with other zones in one output; do not just retune the same effect.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_PIE.jpg) · [Instep](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_EMPEINE.jpg) · [Cord](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_CORDON.jpg) · [Heel](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_TALON.jpg) · [Toe end](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_PUNTA.jpg) · [Study 979](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DOCE_ENCAJES_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_979.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_encaje_979.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_ESTUDIO.png /path/original.png /path/output
```

## Ten fit changes in one run 978

**Status:** 978 is a 10-change study from one run, with 2,411 pixels changed from 973. No verified overall gain, no integration or score increase; master 452 unchanged. N1/N2/N3 partial, N4 not measured. The four close-up sheets were reviewed in parallel, all derived from the same 978.

1. A/B exit: the step remains.
2. B upper arc: more continuous close up.
3. B end: the spur is lower but still visible.
4. C knot entry: not narrower.
5. C knot: too much of the turn was removed.
6. Hanging loop: closes but reads flat.
7. D inner edge: the kink remains.
8. Skin inside D: a pale stripe appeared.
9. Fourth toe: barely visibly rounder.
10. Toe end of sole: curvature is closer, but there is a dark edge.

**Earlier controls, not carried forward:** 974, flat patch in A/F1; 975, F3 outline did not improve in the full foot; 976, heel rim lost definition; 977, internal front-rim change reads as a band. These predate the clarification and are not the current method.

**Rubric v2:** F1b (1.10), F1c (1.10), F1d (1.10), P4a (0.60), P5a (0.40); nominal, not effective weights. A better crop does not close a contact issue in the whole.

**Method set by Víctor:** one output for all justified changes, aiming at 10 and preferably 20 or more if compatible. Review all zones in parallel on the same output, then the whole. A failed change does not stop the batch: log it and address it in the next batch with a distinct change, without repeating variants.

**Next:** rebuild the knot opening as separate planes, not another cut strip; recover the D skin-to-leather boundary without a pale band. Batch these fixes with new localized shape changes before executing again.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_PIE.jpg) · [B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_B.jpg) · [C](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_C.jpg) · [D](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_D.jpg) · [Toe end and F4](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_PUNTA.jpg) · [Study 978](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_DIEZ_ENCAJES_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_diez_encajes.py) · [Controls 974–975](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_CUNA_A_PERFIL_F3_PIE.jpg) · [Controls 976–977](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_TALON_Y_PUNTA_PIE.jpg)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/scripts/lote_diez_encajes.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_ESTUDIO.png /path/original.png /path/output
```

## Strap A end, F1 contact and adjacent rim 969–973

**P-01 / P-04.** The two shapes were tested separately and combined. Changes were compared clean and at 50% overlay in close-up and full foot.

**Included in study 973:**

1. A next to F1: 968 → 973. Lowered and tapered the leather end toward the footbed. This is the most visible change in the full foot; a step remains by the toe.
2. Interior break between footbed and cane, on the other side of A: 968 → 973. Moved the internal break without shifting the outer silhouette. The top plane separates more clearly close up; the transition is still soft in the full foot.
3. F1/A contact: 972 → 973. Added a short shadow only in the exposed wedge, not across the whole footbed. The wedge is less overlit close up; this does not establish correct contact.

**Diagnostic variants not adopted:** 969, square strap end; 970, rim drops too far toward the cloth; 971 combines those flaws; 972 controls the outlines but leaves the wedge by F1 too pale. These are not distinct advances in 973.

**N1/N2/N3 partial; N4 not measured.** P-01 and P-04 remain open. 5×5 median Y′, 968 → original → 973: wedge (1048,385) 169.5 → 77.1 → 114.6; strap face (1073,386) 151.9 → 88.8 → 136.3; adjacent plane (1136,378) 122.1 → 176.3 → 143.3. These are not contour measurements and do not validate fit. The segment hidden by A was not measured.

**Control:** 2,250 pixels change (1,506 with max ΔRGB ≥6), with no changes outside verified masks. Rubric v2: F1b (1.10), P4a (0.60), P5a (0.40), P5c (0.40), nominal weights; no effective weights calculated or score changed.

**Pending/not changed:** rim continuity behind A and F1/A occlusion; no stitching or grain added; B/C/D and master 452 unchanged. 973 is a study, not an accepted baseline. Next: find where the footbed highlight really ends below A and check it against the rim continuity, without working on texture.

[A/F1 and red vs 968](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_A_F1.jpg) · [Rim and red vs 968](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_CANTO.jpg) · [Full foot and variants](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_PIE.jpg) · [Study 973](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/imagenes/PIE_ENCAJE_A_Y_CANTO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/scripts/estudio_encaje_y_canto.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/encaje-a-y-canto/scripts/estudio_encaje_y_canto.py common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_ESTUDIO.png /path/original.png /path/output
```

## Separate toe and footbed planes 964–968

**P-04.** 968 recovers footbed values beneath both pads and separates the gap without warping the support again. The step under A remains and the whole foot still does not sit like the reference. Unintegrated study, no new texture or score change; master 452 unchanged.

- **Before:** exact replay of 963 from 958. With shadow disabled, the same warp leaves footbed values of 156.6 (F1) and 163.7 (F2), below the reference values of 169.6 and 166.4. With shadow enabled, they fall to 143.6 and 152.4. Reducing one shadow cannot fix the issue; 964 locks the receiving plane outside the newly exposed or covered slivers.
- [x] **Checked, not approved:** 964–968 inspected in close-up and full foot. 964 changes geometry; 965 removes the bright skin rim; 966 separates the gap and two contacts; 967 extends the turn but makes the gap too dark (104.8); 968 retains the more restrained alternative. 1,255 pixels differ from 958 and 2,504 from 963; 940 have max ΔRGB ≥6 against 963. Strap A and the surrounding area are protected; no reference pixels enter the study.
- [ ] **N1 · Partial silhouette.** The F2 profile holds in the overlay, but the F1 turn below A remains open. Fit was judged visually; no new visible outline was measured. F1b (1.10) and F1d (1.10), nominal rubric v2 weights; effective weights not calculated.
- [ ] **N2 · Partial contact.** 5×5 median Y′, 958 → original → 963 → 968: under F1 179.4 → 169.6 → 143.6 → 173.4; under F2 173.1 → 166.4 → 152.4 → 168.3; gap 149.4 → 111.6 → 132.3 → 108.6. The junction with A still has a step: samples are not a substitute for fit. P4a (0.60), P5a (0.40) and L3d (0.60), nominal v2 weights; no effective weights or double penalty.
- [ ] **N3 · Partial whole foot.** The pale rim is weaker, but the toes still sit on top of the footbed by A. P-04 remains open.
- [ ] **N4 · Scene not measured.** No full composition was generated.

Next: keep 968 as a tonal control, compare the section where A occludes F1, and rebuild the plane at that junction without darkening the whole footbed again. Do not measure the hidden part as an outline.

[50% overlay](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_SUPERPOSICION.jpg) · [Full foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_COTEJO.jpg) · [Red vs 963](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_MICRORRECORTES.png) · [Close-up series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_SERIE_SUPERPOSICION.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_SERIE_COTEJO.jpg) · [Study 968](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_PLANOS_SEPARADOS_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_planos_separados.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_planos_separados.py common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_ESTUDIO.png /path/original.png /path/output
```

## F1 and F2 silhouette and contact 959–963

**P-04.** In 963, the F2 pad is less flat and the gap between the toes moves toward the reference. A step by the strap and a pale rim on an excessively dark footbed remain. No new texture or score change; master 452 unchanged.

- **Before painting:** F1 is the broad toe next to A; F2 lies on its left. Original and 958 registered at matching scale and overlaid at 50%. In 958, the F2 front is flatter, the F1/F2 separation appears displaced toward F2, and the start of A leaves a pale step. The occluded end of F1 is not a measurable edge.
- [x] **Checked, not approved:** 959–963 were compared individually in the crop and at full-foot scale. 959 barely moves the fronts; 960–962 overstate changes in the drop or contact; 963 retains the shape as a study. A local displacement of the existing raster plus a flat contact mass, with no grain, new highlight, or reference pixels. 2,546 pixels changed, 1,041 with max ΔRGB ≥6; unchanged outside the test area.
- [ ] **N1 · Silhouette partial.** Approximate readings on the clean export, tolerance 2–3 px: F2 front at x987, reference y≈393/394, 958 y≈389/391, 963 y≈392/394. The F1 tip did not need the same drop. F1b (1.10), F1d (1.10), nominal weights.
- [ ] **N2 · Contact fails.** A step persists under the strap, the intertoe gap is still soft, and the pale rim remains. 5×5 Y′ medians (958 → reference → 963): gap 149.4 → 111.6 → 132.3; footbed below F1 179.4 → 169.6 → 143.6; below F2 173.1 → 166.4 → 152.4. The value correction overshoots, so it is not evidence of improved contact. L3e (0.55), L3g (0.40), P5a (0.40), nominal.
- [ ] **N3 · Whole foot partial.** Pads gained separation, but the foot still feels poorly planted at the full crop size. A and woven edge are preserved.
- [ ] **N4 · Scene not measured.** No full composition was generated.

Next: reconstruct pad contact and the F1 turn below A with two flat value masses. Do not add grain or redraw nails until fit holds at both scales.

[Before/after overlays at 50%](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_SUPERPOSICION.jpg) · [Whole foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_COTEJO.jpg) · [Red vs 958](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_MICRORRECORTES.png) · [Crop series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_SERIE.jpg) · [Full-foot series](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_SERIE_PIE.jpg) · [Study 963](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes/PIE_F1_F2_SILUETA_ASIENTO_ESTUDIO.png) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_silueta_asiento.py)

From the drawing root with Pillow, NumPy, and SciPy:

```sh
python common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/scripts/estudio_silueta_asiento.py common/ejemplos/cuenco/pruebas/pie/correas/c/entrada-y-cosido/imagenes/PIE_C_ENTRADA_COSIDO_ESTUDIO.png ORIGINAL.png common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/silueta-y-asiento/imagenes
```

## Skin behind strap C 984

**(correction) C:** reconstructed the skin exposed in 983. The extra bright ridge nearly disappears on the three center normals; a trace at the end and the ripple in the whole foot remain.

**Status:** 25 pixels change from 983; no widening or new displacement. 984 is not integrated and there is no grade change. 982 remains the baseline; master 452 and the instep diagonal are unchanged. N1 partial for C; N2/N3 not accepted, N4 not measured.

Five normals support the receiving-plane mask, fitted from clean 982 pixels. The original is used only for review. At 42/44/46 px along the axis, the maximum outer bright gradient (−15 to −9.75 px) drops from 7.21/6.09/9.25 to 0/0.09/0 luminance steps per px; this is not an overall quality metric. Center width 23.60 → 23.65 px (original 23.49). F1b (1.10) and F2b (0.80), nominal v2 weights; no effective weights or new score.

- [x] Verified: outer region edited, leather pixels in the mask retained.
- [ ] Pending: ripple-free outline at whole-foot scale.

**Next:** do not repeat C edits. Check profile continuity at other visible, stable stations without moving the unresolved diagonal area.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/imagenes/PIE_C_RECEPTOR_RECONSTRUIDO_PIE.jpg) · [C detail](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/imagenes/PIE_C_RECEPTOR_RECONSTRUIDO_C.jpg) · [Measurements](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/datos/medida_984.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/scripts/reparar_receptor_c.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/c/receptor-expuesto/scripts/reparar_receptor_c.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_C_CENTRO_SIN_ENSANCHE_ESTUDIO.png /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/barrido_982.csv /path/output
```

## Local outer outline of D 985

**(correction) D, outer outline:** moves the measurable midsection closer to the reference, but creates a bulge with a visible step at whole-foot scale. Reject the local patch as a solution.

**Status:** 197 pixels change from 982; anchor D4, C and the instep diagonal are unchanged. Width is not measured where the inner edge is missing. 985 is a rejected study with no new score; 982 remains the study baseline, 452 the unchanged master. N1 partial for D; N2/N3 not accepted, N4 not measured.

Ten stations on the outer rail; no inner edge is projected. The outer position is interpolated at the same height; a mask joins existing leather and background without copying reference pixels. At station 32, outer error: 5.41 → 0.41 px; station 24 still has 5.32 px error. The top join does not follow the heel curve. D4 retains both readings (−10.61 and +7.74 px). F1b (1.10) and F2b (0.80), nominal v2 weights; no effective weights or new score.

- [x] Verified: D4 and areas outside the mask unchanged.
- [ ] Pending: continuous outline and joins of D.

**Next:** do not repeat the local expansion or vary its taper. Locate the visible joins with the ankle and support as anchors for a continuous outline before touching D again. Keep the unresolved diagonal untouched.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/PIE_D_PERFIL_EXTERIOR_PIE.jpg) · [D detail](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/PIE_D_PERFIL_EXTERIOR_D.jpg) · [Measurements](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/datos/medida_985.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/scripts/estudio_perfil_exterior_d.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/scripts/estudio_perfil_exterior_d.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/bordes_982.csv /path/output
```

## D outline continuity after 985

At 44 fixed heights 2 px apart, each clean image was measured without projecting hidden edges. Slope is calculated only with three neighboring readings; a detected point can belong to another material. No new drawing was generated.

- **Upper cut on 985:** at y=274 and 276, 982 retains an outer transition while the study no longer passes detection. The middle measurement does get closer around y=278–284, but it does not compensate for the break.
- **Upper join:** the reference has no reliable edge at y=262–276; its lone mark at y=260 is on leather, not the silhouette. There is no upper anchor to justify joining the curve with another taper.
- **Visible lower segment:** y=304–316 gives seven comparable readings. The outlines almost coincide at y=310 (0.01 px; below the local floor), then differ by 2.38 px at y=316. Farther down the reference jumps to the sole rim at y=324 and beyond, not to another reading of D.
- **Decision:** retain control 982. The lower segment is a continuity check, not proof of where the leather meets the support. Strap C and the instep diagonal were untouched; no new rubric score or change to the master.

[Heel outline continuity](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/CONTINUIDAD_PERFIL_D.jpg) · [Readings](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/datos/continuidad_d.csv)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/scripts/diagnosticar_continuidad_d.py /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/d/perfil-exterior/imagenes/PIE_D_PERFIL_EXTERIOR_ESTUDIO.png /path/output
```

## F1 skin next to A 986

**(correction) A/F1:** rolled back only the pixel drag introduced in 981 on the skin by the toe. The blurred band weakens, but a triangular joint remains and the connection still looks unnatural at whole-foot scale.

**Status:** 282 pixels change from 982, all inherited from 981 within the mask. This is not a width adjustment: there are no two homologous edges. 986 is not integrated; 982 remains the study baseline, master 452 unchanged, instep diagonal untouched. N1 partial, N2/N3 not accepted, N4 not measured, no score change.

The mask is limited to the receiver across a 34-pixel vertical span; only 981 pixels carried unchanged into 982 are restored. No change at x≥1063 or outside the mask. The transition at y=369 is detected again at x=1052.62 as in 980; no homologous reference edge is detected there. Readings that jumped to x≈1063.4 at y=371–375 now abstain; this is not a width correction. F1b (1.10) and F2b (0.80), nominal v2 weights; no effective weights or new score.

- [x] Verified: 981 pixel provenance and edits limited to the receiver.
- [ ] Pending: A/F1/footbed join and two homologous edges.

**Next:** do not repeat the pixel rollback. Before painting, separate the lower end of A, the F1 skin and the footbed opening into three observable shapes.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/imagenes/PIE_A_REVERSION_PIEL_F1_PIE.jpg) · [A/F1 detail](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/imagenes/PIE_A_REVERSION_PIEL_F1_A.jpg) · [Readings](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/datos/medida_986.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/scripts/recuperar_piel_a_f1.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/a/union-f1/scripts/recuperar_piel_a_f1.py common/ejemplos/cuenco/pruebas/pie/conjunto/materiales/lote-diez-encajes/imagenes/PIE_LOTE_CATORCE_ENCAJES_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_CORREAS_ESTUDIO.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png /path/output
```

## B upper curve and Achilles smear 987

- (correction) **B2:** the local kink on the upper edge is softened without touching the opposite edge or diagonal; the whole arc is not resolved.
- (correction) **D5:** the darkest detached streak is removed; a diffuse trace remains next to the leather. The contact shadow is not repainted.

**Status:** 272 pixels change from 982 in one output, 144 in B2 and 128 in D5. Both are partial gains; no integration or new score. 982 remains the baseline, master 452 unchanged, diagonal untouched. N1/N2 partial, N3 not accepted, N4 not measured.

B2: 11 homologous cuts. At station 32, upper-edge error 2.47 → 0.13 px; endpoints 22 and 42 unchanged. Do not measure width without a pair. D5: at x1263, y273/276/279, Y′ 108/122/110 → 187/191/190; reference 213/204/218. Neighboring skin x1254 and contact x1270 at y276 stay unchanged. Skin is reconstructed from adjacent skin in the study, not from reference pixels. F1b (1.10) and F2b (0.80), nominal v2 outline/proportion weights; no effective weight or new score and no double penalty for gray.

**Next:** do not repeat the local B2 adjustment or brighten D5 again. Look for measurable joins and support for B1/B4 and anchor D1/D3 to visible leather before separating the remainder of D5.

[Whole foot/red](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_PIE.jpg) · [B2](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_B2.jpg) · [D5](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/imagenes/PIE_CURVAS_B2_D5_D5.jpg) · [Readings](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/datos/medida_987.csv) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/scripts/lote_curvas_987.py)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/curvas-b2-d5/scripts/lote_curvas_987.py common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/bordes_982.csv /path/output
```

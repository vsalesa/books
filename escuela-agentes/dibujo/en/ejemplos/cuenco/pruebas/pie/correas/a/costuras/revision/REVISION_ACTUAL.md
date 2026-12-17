# Strap A · Edge and material review checklist

**Status: OPEN · 1/7 checks verified.** Last A session 06:39 Madrid, 587–589. [Back to the board](../../../../../../TABLERO_DE_PROGRESO.md).

- [x] **Instep coverage, no regression** · **Verified**. The outline of base 452 is preserved; the script checks that skin and sole remain outside the modified area. [Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_COSTURAS_POR_CANTO_COTEJO.jpg`).
- [ ] **Toe-facing edge: thread origin and path** · **Candidates not accepted**. Trials 566–568 soften the entry but do not make the join legible at full-foot scale. [Compression around strap A thread entries 566–568](#compression-around-strap-a-thread-entries-566568). [Leather plane beneath strap A stitching 569–571](#leather-plane-beneath-strap-a-stitching-569571). The tested leather plane looks like piping and does not resolve anchoring.
- [ ] **Outer edge: visible segments and disappearance around the turn** · **Candidate not accepted**. Trial 471 disappears when reduced. Distinguish the stitching from the edge highlight; do not fill in hidden segments.
- [ ] **Frayed fibers near the contact point** · **Candidate not accepted**. Trial 475 does not make the contact read more clearly. Leave the check open and do not strengthen the thread before correcting the leather's tonal masses.
- [ ] **Leather: broad gradient, broken highlight and wear** · **Candidates not accepted**. The reference has irregular relief integrated across the entire face. The short marks look detached in the crop and still read as scratches on a smooth face in the full foot. Keep 452 and rotate to F3 contact with the sandal held fixed. [Details](#strap-a-compression-creases-545547).
- [ ] **Leather–sole junction without a double edge or gap** · **Pending**. Compare the cross-section and contact shadow with the fibers turned off on the control.
- [ ] **Overall readability at delivery scale** · **Pending**. Materials and stitching must read together, without touching C or advancing a trial that only works enlarged.

[Observations by edge · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/correas/a/costuras/revision/OBSERVACION_COSTURAS_A.md`) · [Reproducible code · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_costuras_por_canto.py`). The diagnosis of stitching on both edges is assisted; it is not evidence of autonomous detection.

[Comparison 473–475 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_ANCLAJES_HILO_COTEJO.jpg`) · [Anchor code · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_anclajes_hilo.py`).

## Turn and wear 476–478

13 Dec. 2026, 11:30 Madrid session. Control 452; comparison with the anchored original, crop, 50% blend used only for diagnosis, and view at the scale of the foot. [Plate · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_MASAS_DESGASTE_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_masas_desgaste.py`).

- **Outline and skin** · **Verified unchanged**. All three proposals change only the interior of A and preserve its coverage. Stitching, sole and the rest of the foot are protected.
- **Turn** · **476 rejected**. A broad transition lightens the near face but does not break up the smooth, continuous dark edge. Contact does not read better when reduced. L2d (0.67 nominal), L5c (0.59).
- **Scuffing** · **477 rejected**. The irregular clusters can just be made out when enlarged; at the scale of the foot they are too weak to distinguish changes in surface. M4a (0.50), M3b (0.80).
- **Compatibility of turn and scuffing** · **478 rejected**. Combining them softens the patch but leaves a uniform plane and does not change how it sits. L2d and M4a are not counted twice.
- **Stitching, sole and other straps** · **Pending, not edited**. The checks and evidence from the [combined control](../../../conjunto/revision/CONTROL_CORREAS.md) remain in place.

No effective weight set, no new score, and no modification to the master. The original shows small adjacent changes of plane and broken values along the edge; 452 still reads as a smooth wedge. Instead of strengthening the same mark or adding pores, try another area of the foot under the rotation rule, then return to A with an independent map of value clusters from the original.

## Face light and scuffing 497–499

**13 Dec., 15:00 Madrid session.** [50% original overlay, control and full foot · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_LUZ_ROCE_CLAROS_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_luz_roce_claros.py`). Run `python path/to/estudio_correa_a_luz_roce_claros.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared with `pie-correas` at `200572afcc9b255b90bd368a3217a0c1ff8c1b88`.

The RAG package confirmed control 452, 1/7 checks for A and 1/30 for the group. It retrieved the rule for separating leather reflection, thread shine and edge light; the original and control determined the visual decision. In the reference, the glints are short and break within the same relief; in 452 the face is too smooth. No thread is changed and no reference pixels are copied.

- [x] **Protected areas:** no differences outside the interior mask. Skin, sole, seams, strap paths and C intact.
- [ ] **497, turn without detail:** a wider light area appears but remains too soft and even in the full foot. L2d (0.67 nominal).
- [ ] **498, clustered wear:** small variations appear in the crop but do not read as leather wear at delivery scale. M4a (0.50 nominal).
- [ ] **499, turn, scuffs and paired microglints and shadows:** visible contrast in the foot, but the face looks polished rather than worn. M3b (0.80 nominal); do not count the same fault again under L2d.
- [ ] **Next:** test roughness at two scales and reduce the broad highlight before returning to stitching. Preserve A’s path; both seams remain pending.

Effective weights not set. Keep 452; scores and master unchanged.

## Roughness at two scales 500–502

**13 Dec., 15:30 Madrid session.** [50% original overlay, control and full foot · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_ASPEREZA_DOS_ESCALAS_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_correa_a_aspereza_dos_escalas.py`). Run `python path/to/estudio_correa_a_aspereza_dos_escalas.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared with `pie-correas` at `78f3c5e5cb0f2783487074645fa715f37cf1bd2d`.

The RAG package confirmed control 452, 1/7 checks for A and 1/30 for the group. Comparison with the reference shows broken broad relief and small particles that follow the turn. This test reduces the broad highlight from the previous test and draws mid-scale and fine relief on the same face. No texture from the reference is used.

- [x] **Protected areas:** no differences outside the interior mask. Skin, sole, seams, strap path and C intact.
- [ ] **500, mid-scale relief:** softens the surface, but it still reads as smooth on reduction. M3b (0.80 nominal).
- [ ] **501, mid-scale relief and fine grain:** grain remains visible in the full foot but reads as a vertically oriented patch. M2b (0.80 nominal).
- [ ] **502, stronger relief:** emphasizes the patch without recreating the breaks or wear that follows the turn. L2g (0.45 nominal).
- [ ] **Next:** after two sessions without an improvement in the whole foot, leave A open and study only the visible stretch of B as it emerges behind A. Do not change A’s path or reopen C.

Effective weights not set. Keep 452; scores and master unchanged.

## Relief of toe-side stitches 518–520

**13 Dec., 19:30 Madrid session.** [Crop, overlay and full foot · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_RELIEVE_HILO_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_relieve_hilo_a.py`). Run from pie-correas staging with the inputs used for 473–475.

The three short bridges have more volume in the crop, but in the full foot they still read as isolated dots on the leather rather than stitching attached to its edge. Keep 452.

- [x] **Protected:** zero changes outside the stitch mask; shape, neighbouring skin, sole, B and C untouched.
- [ ] **518:** short bridges are not legible at full-foot scale. M2d (0.80 nominal).
- [ ] **519:** stronger shadows separate the thread from the leather locally but not from the surrounding edge at scale. L2g (0.45 nominal).
- [ ] **520:** the wider highlights read as isolated dots. L5c (0.59 nominal); no double penalty.

Next: check the direction of thread entering and leaving the leather against the visible edge. Test variations in spacing and how the thread disappears, rather than adding brightness. No effective weights assigned. Scores and master unchanged.

## Thread following the edge 521–523

**13 Dec., 20:00 Madrid session.** [Crop, overlay and full foot · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_GIRO_HILO_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_giro_hilo_a.py`). Run from pie-correas staging with the inputs used for 518–520.

The interrupted thread now follows the edge in the crop and is visible in the full foot. It still starts abruptly and looks applied to the leather rather than disappearing into it. No trial adopted; retain 452.

- [x] **Protected:** zero changes outside the stitch mask. Shape, skin, stitching on the sole and other straps unchanged.
- [ ] **521:** thread follows the curve, but its start reads as a cut in the leather. M2d (0.80 nominal).
- [ ] **522:** moving toward the edge does not resolve where the thread emerges. M2d remains open, no second penalty.
- [ ] **523:** longer bridges merge into a dark line. L5c (0.59 nominal); leave L2g (0.45 nominal) open without new scoring.

The two stitch studies leave the attachment unresolved. Rotate to the big toe: test variable graphite grain on the existing shadow without altering shape or nail. No effective weights assigned. Scores and master unchanged.

## Face reflection separate from strap A stitching 542–544

14 Dec., 00:00 Madrid session. The reference shows uneven highlights on the leather face and smaller, localized stitch highlights. The control's horizontal sheen was first reduced; then separate wear masses were tried inside the face. Stitching, edges, arch opening, sole and skin were held fixed.

[Face reflection separate from strap A stitching 542–544 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_REFLEJO_CARA_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_a_reflejo_cara.py`).

- [x] **Verified:** 1,087, 1,485 and 1,521 pixels change, all inside the interior mask.
- [ ] **542, rejected:** the stripe is attenuated but leaves an even smoother face.
- [ ] **543, rejected:** the islands show in the crop without recovering the material at full-foot scale.
- [ ] **544, rejected:** grain breaks up the highlights slightly, but they still read as vertical patches.
- [ ] **Open:** observe where the leather folds and try interrupted compression creases with light and shadow faces. Keep the thread fixed.

Rubric v2: M3b (0.80 nominal), reflection size and sharpness; M4a (0.50), wear corresponding to use; L2d (0.67) checks the turn without penalizing the same patch twice. No effective weight calculated or score changed. Pinned FTS5 packet, aligned crop, diagnostic 50% overlay and full foot; no QMD.

Prepare the pie-correas group in an empty external directory, pinned to b6cfc5e62bd9279f20a9b1cb9e1ee8454ca936f3.

    python /path/to/estudio_a_reflejo_cara.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Strap A compression creases 545–547

The reference has irregular relief integrated across the entire face. The short marks look detached in the crop and still read as scratches on a smooth face in the full foot. Keep 452 and rotate to F3 contact with the sandal held fixed.

[Strap A compression creases 545–547 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/imagenes/PIE_CORREA_A_PLIEGUES_COMPRESION_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/material-y-luz/scripts/estudio_a_pliegues_compresion.py`).

- [x] **Verified:** 87, 166 and 252 pixels changed within the inner mask; edges and stitching untouched.
- [ ] **545, rejected:** the short mark does not convey volume at smaller scale.
- [ ] **546, rejected:** two light-and-shadow paths read as isolated grooves.
- [ ] **547, rejected:** soft ends fail to integrate the leather grain.
- [ ] **Pending:** leave A open; on return, test how relief follows the plane before drawing isolated marks.

Rubric v2: L2g (0.45 nominal), coherent micro-relief lighting and shadow; M4a (0.50), wear consistent with use; L2d (0.67) as a turn check without double penalty. Effective weights not calculated; no changes to scores or master. Highlight/stitch diagnosis was assisted; crease placement was tested without additional input.

Prepare the pie-correas group in an empty external directory, pinning `f232a8158a94795b9b99c93a9923d68175f96d36`.

    python /path/to/estudio_a_pliegues_compresion.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Compression around strap A thread entries 566–568

**14 Dec., 04:00 Madrid session.** The thread entries no longer look sharply cut in the crop, but the stitches disappear in the full foot. No variant adopted; retain 452.

[Compression around strap A thread entries 566–568 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_COMPRESION_HILO_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_hilo_a_compresion.py`).

- [x] **Verified:** 98, 151 and 150 pixels changed within the stitching mask. Outline, skin, sole and other straps are untouched.
- [ ] **566, rejected:** three groups leave faint highlights without reading as thread when reduced.
- [ ] **567, rejected:** the partly sunk stitch reads in the crop but its path disappears in the full foot.
- [ ] **568, rejected:** stronger highlights reveal isolated accents without showing where the thread is held.
- [ ] **Pending:** first test the small strip of leather compressed beside the edge; add thread only where needed.

Rubric v2: M2d (0.80 nominal), continuity of the join; L2g (0.45), coherent micro-relief, without double penalty. Effective weights not calculated; no changes to scores or master. Stitching diagnosis was assisted; depression position and extent were tested without further guidance.

Prepare the pie-correas group in an empty external directory, pinning `9645c849082ee5dc21c2ea434532da387484aba2`.

    python /path/to/estudio_hilo_a_compresion.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Leather plane beneath strap A stitching 569–571

**14 Dec., 04:30 Madrid session.** The leather highlight beside the stitching is visible in the crop, but looks like smooth added piping in the full foot. No variant adopted; retain 452.

[Leather plane beneath strap A stitching 569–571 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_CUERO_BAJO_COSTURA_COTEJO.jpg`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_a_cuero_bajo_costura.py`).

- [x] **Verified:** 410, 466 and 479 pixels changed within the inner mask. No stitches were added; outline, sole and C were untouched.
- [ ] **569, rejected:** a broad highlight creates a soft, nearly vertical stripe.
- [ ] **570, rejected:** the second turn is visible in the crop but extends the stripe when reduced.
- [ ] **571, rejected:** stronger contrast emphasizes piping rather than compressed leather.
- [ ] **Pending:** leave the edge of A open; two consecutive hypotheses did not resolve the join.

Rubric v2: L2d (0.67 nominal), continuity of the turn; L5c (0.59), distribution of tonal edges, without double penalty. M2d (0.80) remains open: no thread was painted. Effective weights not calculated; no changes to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `dab83a106105eebda5ccd64e8ba465707ca5c0a5`.

    python /path/to/estudio_a_cuero_bajo_costura.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Strap A leather face and stitch anchoring 581–583

**14 Dec., 06:30 Madrid session.** The central gradient is visible at foot scale, but still looks like a smooth highlight. Stitching is visible in the crop, not in the full foot. No variant adopted; retain 452. Each layer was reviewed separately and then combined, without incorporating pixels from the reference. The reference has a gradual turn and uneven material; 452 retains the shape, but lacks variation on the leather face and neither stitched edge reads clearly.

[Strap A leather face and stitch anchoring 581–583 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_CARA_Y_ANCLAJE_COTEJO.jpg`) · [Separate view: changes in red against 452 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_CARA_Y_ANCLAJE_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_a_cara_y_anclaje.py`).

- [x] **Verified:** disjoint masks; outline, skin, sole and C unchanged.
- [ ] **581, not adopted:** 1,679 pixels on the face; the highlight turns, but remains smooth and too concentrated.
- [ ] **582, not adopted:** 301 pixels (183 on the inner edge, 118 on the outer edge); entries and two local fibers are visible enlarged, but the stitches do not read in the full foot.
- [ ] **583, not adopted:** 1,980 pixels across both layers; combining them does not make the finish read.
- [ ] **Next:** Break up the shine into wear planes with interrupted edges and verify stitch relief before applying the finish to the other straps and the sole.

Rubric v2: L2d (0.67 nominal), turn; M3b (0.80), highlight size and sharpness; M2d (0.80), stitching attachment; L2g (0.45), micro-relief. No effective weight was estimated or score counted twice. Assisted stitching diagnosis; pinned FTS5, checked sources and reference, 50% overlay and full foot. Red = changed pixel against 452, not improvement or paint.

Prepare the pie-correas group in an empty external directory, pinned to `c7fa381a6bd0e5edf21cd2441133ca673f10765e`.

    python /path/to/estudio_a_cara_y_anclaje.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Strap A leather tonal masses 584–586

**14 Dec., manual session started at 06:34 Madrid.** 585 gives more volume than 583 at foot scale without moving the outline. The light and dark areas are still too continuous to read as worn leather. Keep 585 as a volume candidate; it does not replace 452.

[Strap A leather tonal masses 584–586 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_MASAS_TONALES_COTEJO.jpg`) · [Separate view: changes in red against 583 · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_MASAS_TONALES_CAMBIOS.png`) · [Script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_a_masas_tonales.py`) · [581–583 dependency · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/a/costuras/scripts/estudio_a_cara_y_anclaje.py`).

- [x] **Verified:** increasing light–shadow separation does not alter either stitched edge, the outline, skin or sole.
- [ ] **584, not adopted:** 2,406 pixels change from 583; the side shadow is too dark and looks like an added band.
- [ ] **585, candidate:** 2,394 pixels; a broader midtone makes the curve more legible in the full foot, but the reflection is still too continuous.
- [ ] **586, not adopted:** 2,367 pixels; bringing the dark into the contact point emphasizes a wedge at the base rather than explaining the leather.
- [ ] **Next:** Use 585 as the volume control and break the light band into two or three wear planes with a more localized contact shadow. Stitching on both edges, loose fibers, the other straps and the sole are still pending.

A three-value map covers the visible lower face: broad light, turning midtone and dark side, with the 583 stitching left unchanged. Rubric v2: L2d (0.67 nominal), turn; L5c (0.59), tonal-edge distribution; M3b (0.80), highlight size and sharpness. M2d remains open. No effective weight computed or double penalty, no score changes. Pinned FTS5, 50% overlay and full foot. Red = changed from 583, not part of the artwork.

Use an empty external directory prepared with `pie-correas` (`7f27ddf1e868bd8f9953f14512da2a4043481075`):

    python /path/to/estudio_a_masas_tonales.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png /path/to/estudio_a_cara_y_anclaje.py

[Instep, heel and sole 587–589](../../../../../../pruebas/pie/conjunto/materiales/revision/REVISION_TRES_ZONAS.md): 589 breaks up part of the shine on A, partly separates heel leather, and makes the sole edge less uniform. At foot scale the heel and sole still appear banded; the wear on A does not read as natural leather. Retain 452; 585 remains the volume control. Reduce the bright heel line, turn the marks on A into irregular surface planes, and break up the sole edge without repainting the topstitching. Thread and the other straps remain pending.

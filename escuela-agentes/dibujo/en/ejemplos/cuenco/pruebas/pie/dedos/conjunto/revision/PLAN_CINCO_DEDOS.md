# Five close-up crops, from the little toe to the big toe

**Orientation correction, 6 Dec.** Víctor identified the crop labeled F1 in the shape and contact trial as the little toe (F5). Do not use that comparison, its mask or its coordinates to paint the big toe. Before reusing the earlier maps, identify both anatomical ends in the original and align them with the composite at the same scale. Correcting a label does not change the scores.


Anchors: sole line, strap and gap between toes. The crops overlap to show points of contact, but each edit is limited to its own toe. Anatomical numbering runs from 1 (big toe) to 5 (little toe). These values are observations of a drawn projection, not anatomical measurements; when a mark is barely visible, do not fill in what you cannot see.

| Toe | Shape and position | Junction and phalanx | Nail and grain | Specific test |
|---|---|---|---|---|
| 5 · little | In the original it peeks out high and short behind the fourth; in the study it disappears into an elongated light area. | A short junction, with no line rising to the instep. The angle makes the bend hard to see. | A short light edge is visible on the nail; do not fill it in as a white oval. | Retract the tip and restore a small point of contact without making the whole shadow larger. |
| 4 | In the original the tip is more compact than the third and sits further back; in the study the tips look too similar. | Opens toward the top and separates from the third underneath. Leave a short fold where it is visible. | Small nail with a slight corner; the center is less shiny than the middle nails. | Narrow the tip and check that the junction does not turn into a drawn line. |
| 3 | Oblique underside and a tip beginning to extend forward; less circular than the current rounded cap. | Put the shadow in the lower gap and at the change of plane, not across the whole phalanx. | Oblique visible nail plate, with a partial edge and a restrained strip of light. | Distinguish it from 4 by length and from 2 by size and height. |
| 2 | In the reference it extends forward and shows a broad plane at the contact; the study looks like a nearly round dome. | The junction with the big toe has a short shadow below the point of contact. Two fine marks fan out rather than running perfectly parallel. | Nail wider than on 3, with a bevel and a soft edge. | Flatten the contact and add an asymmetrical mark without increasing the instep shadow. |
| 1 · big | In the original it starts wider under the strap, turns toward its neighbor and ends in a small rounded plane. Study: too round and protruding too far. | The gap with 2 is darker underneath and fades upward. The bend has very short curved marks. | The nail sits nearer the neighboring toe; make it a shape, not an isolated highlight. | Retract the contact while retaining the sole. Do not repeat the light halo from the first trial. |

**Local order:** look at the whole original, enlarge the distal phalanx and the gap, compare anchors, correct one shape, compare again, and only then adjust shadow and nail. After each toe, look at its neighbor again to check for regressions. Judge the full view at the end alongside the crops, not instead of them.

**Results of the trials, one per toe:** the deformation is small and verifiable (5: 446 pixels, 4: 608, 3: 648, 2: 733, 1: 932). The shadows remain at the tips and junctions, not on the instep. The new nail plate can be seen, especially on 3 and 4, but all five are still smoother than the original. Toe 5 still blends into the neighboring skin; 2 needs a flatter tip, and 1 still has a rim that should not be hidden with shadow. The crop reveals a limitation: distorting the old cap preserves its blotchy look; the toe–leather edge needs to be rebuilt first. The trial is not integrated into the master.

Regenerate from the sepia base pinned at `3c08de5f1df80d54031f039529b3152bcd3b2790`: `python estudio_cinco_dedos.py CUENCO_MONTAJE_SEPIA.ora --reference original.png --out prueba`. The rule changes from area to area; do not copy one toe five times.

[Rebuilding the big toe and its contact](PLAN_RECONSTRUCCION_DEDO.md). Test the surface it rests on before reusing local deformation. Not incorporated.


## Second reading: planes and contact

Reference on the left; the new trial is compared with the sepia composite without any contrast adjustments. [Reproducible A/B](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_PLANOS_DISTALES_COMPARATIVA.jpg) · [code](../../../../../../../../common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/prueba_planos_distales.py).

| Toe | Visible difference in the original compared with the study | Action in this session |
|---|---|---|
| F1 | The tip turns and has a short area of contact. Its nail is small and off-center, not the large light cap. | B retracts the tip and adds a partial nail; the contact becomes layered. Do not retain. |
| F2 | The contact plane is oblique and broad; in the study it looks too much like F1. | Shorten the contact and separate nail from bend; the groove with F3 does not change. |
| F3 | The slanted axis and transition to F2 define the step; in the study it falls into a regular oval. | Frozen as a control; redesign the axis before repainting the nail. |
| F4 | Shorter and partially hidden; the study gives it almost as much relief as F3. | Frozen; correct how it projects in the group before adding shadow. |
| F5 | Peeks out high behind F4; the nail is small and does not need a closed outline. | B tries a partial bevel, but does not restore enough overlap. |

**Result:** B is not integrated. The loss of correspondence comes from the shared axis across the row and the contact at each tip, not just from the value of the shadows. Next time, isolate the silhouettes and the surface beneath them first. If a rebuilt edge looks like an added horizontal seam, reject it instead of darkening it.


## Contact map F1–F5

[Original, control and masks](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_MAPA_APOYOS_COMPARATIVA.jpg) · [reproduction](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/scripts/mapa_apoyos_dedos.py). The original is used only as a visual reference. Panel A tests different axes with the lower contacts spread farther apart; B retracts each tip separately and preserves its root.

Lesson from the comparison: do not force the five contact points onto a diagonal with a constant slope. The observed progression puts F1 and F2 at similar heights while F3–F5 recede unevenly. B is a working guide, not approved execution. Before adding nails and grain, hide the diagnostic outlines and require each toe's slope into the leather plane to read without a double edge; check the crop and the whole view. If it fails, do not add contrast to hide it.


## Painted fit over the leather

[Original, before and two painted trials](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/DEDOS_ENCAJE_CUERO_COMPARATIVA.jpg) · [reproduction](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/scripts/prueba_encaje_dedos.py).

Use B to show that the double edge can be removed without drawing another shadow line. Do not use it as the final foot: F3 and F4 still merge into a series of similar volumes; F5 does not overlap enough; F1/F2 gain contact but lose the anatomical turn and the original's texture. A local improvement in an edge does not raise an entire toe score. Next approach: paint the valleys from the planes at the bends, using five distinct forms, and only then recover facets and nails. Do not keep changing only the widths of shadows.


<a id="orientacion-y-apoyo-f1"></a>

## F1 orientation and contact

- [7 December comparison plate](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIE_ORIENTACION_COMPARATIVA.jpg): original on the left and composite on the right, with the same scene window, foot and sole visible, plus a local enlargement. Marker 2 identifies the F5 end Víctor pointed out. Marker 1 is the candidate F1 end, not a confirmation or a paint mask.
- At that end the original shows a nail and a volume overlapping the adjacent toe. The composite shows a short wedge with no nail or clear separation from the edge. That wedge alone is not enough to match the contact footprint confidently across the two images. The strap and stitched edge help locate the crop, not automatically infer anatomy.
- Next trial: isolate and trace the sole edge, candidate tip and its junction with the second toe separately in both images. If both the footprint and the boundary with the sole are clear, test a neutral silhouette first and check it at scene scale; only then add a short contact shadow and the nail plane. If the boundary remains ambiguous, do not paint.
- No changes to the composite, gravel, other toes or book artwork. F1 remains at 1/4. The earlier F1–F5 labels do not validate orientation.

## F2/F3 contact, 479–481

**13 December, 12:00 Madrid session.** Rotated to F2/F3 after two approaches to A that did not improve readability. Original, control 452, anchored crop, 50% overlay and full scene. [Comparison](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/imagenes/PIE_F2_F3_ASIENTO_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/scripts/estudio_asiento_f2_f3.py). The variants do not incorporate source pixels into the drawing. A, C and the master are unchanged.

- [x] **Outer outline, straps and remainder of the foot preserved.** The value mask was limited to the F2/F3 zone and the receiving plane; no pixels outside it changed.
- [ ] **479, lighter receiving plane:** rejected. It reduces the dark band locally, but the surface remains smooth and the toes appear to float. P5a (0.40 nominal).
- [ ] **480, separate contact shadows:** rejected. The separate shadows in the crop do not improve the delivery-scale result, and the junction reads as a continuous strip. P5a (0.40), L5c (0.59); do not penalise the same flaw twice.
- [ ] **481, form values at the tips:** rejected. The enlarged tonal turn reads less uniformly, but F2/F3 do not feel more grounded in the full foot. L2d (0.67).
- [ ] **Next check:** separate the contact edge from each tip's actual value falloff. Do not raise contrast or add grain before understanding the transition.

No effective weights have been set. No candidate selected and no score changed.

## Uneven F2/F3 contact 482–484

**13 December, 12:30 Madrid session.** Tested separate tip turns and two asymmetric, oblique contact roots. [Original, control and comparisons at two scales](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/imagenes/PIE_F2_F3_RAICES_COTEJO.jpg) · [Reproduction script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f2-f3-asiento/scripts/estudio_apoyos_disparejos_f2_f3.py). Outlines, nails, straps and everything outside the mask are preserved.

- [x] **Outline and neighbouring areas preserved.** No differences outside the mask.
- [ ] **482, uneven roots:** rejected. Short contact marks separate the shadows in detail but do not stop the toes appearing to float. P5a (0.40 nominal).
- [ ] **483, independent tip falloffs:** rejected. F2 has a clearer plane, but its turn flattens at delivery scale. L2a (0.79), L2d (0.67).
- [ ] **484, contact and tip turn:** rejected. Together they create a darker shadow arc without grounding the toes; L5c (0.59) and P5a do not penalise that same fault twice.
- [ ] **Next:** after two sessions without an improvement in the whole foot, rotate to the F4 edge and its overlap with F5. Do not extend F2/F3 or change nails, the insole, straps or scores.

Effective weights not assigned. 452 remains the control; no candidate was integrated.

## F4/F5 edge and overlap 485–487

**13 Dec., 13:00 Madrid session.** [Original, control and comparisons](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/imagenes/PIE_F4_F5_BORDE_SOLAPE_COTEJO.jpg) · [Reproducible script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/scripts/estudio_borde_solape_f4_f5.py). Run `python path/to/estudio_borde_solape_f4_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared by the `pie-correas` group of `preparar_prueba.py` pinned to `d0b3a7e8eef8084e57fccc4a96fb06f53c45d8bf`.

Paragraph-level FTS5 retrieved the warning about treating the bright rim as improvement and the earlier fifth-toe finding. Reviewing the plan and the orientation plate confirmed where to work. In the original, shadow collects close to the junction and the underside of each toe turns toward a different point of contact; 452 reads as a nearly continuous soft band. QMD was not needed: the current index and pinned source gave the relevant history; neither judges images on its own.

- [x] **Contour, nails and neighboring areas preserved.** No differences outside the mask.
- [ ] **485, split the cast shadow.** The crop shows a less uniform band, without better contact at whole-foot scale. L3g (0.40 nominal).
- [ ] **486, turn the surface of F5.** More localized shadow in the enlarged side plane; it does not restore overlap or improve the full foot. L2d (0.67 nominal).
- [ ] **487, combine both adjustments.** Planes are a little clearer in the crop, but the edge is still too continuous and the full foot does not sit better. P5a (0.40 nominal); no double counting with L3g.
- [ ] **Next:** study the shape of the valley and the reflected light separating the two toes without repeating an overall shadow adjustment.

Effective weights not set. Keep 452; no variant integrated.

## F4/F5 valley and bounce light 488–490

**13 Dec., 13:30 Madrid session.** [50% original overlay, control and full foot](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/imagenes/PIE_F4_F5_VALLE_REBOTE_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/f4-f5-solape/scripts/estudio_valle_rebote_f4_f5.py). Run `python path/to/estudio_valle_rebote_f4_f5.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png` from the directory prepared with `pie-correas` at `17672e56cb850b0693ae9b520b45fdf829ebf5a8`.

The RAG retrieved the previous outcome and the anatomical position of F5. The pinned plan and visual comparison, not the search, guided the decision: in the reference the valley opens as the skin planes turn in different directions. In 452 the join reads as an almost uniform groove. This trial changes light on the toes rather than adding another shadow to the footbed.

- [x] **Control outside the local area:** zero pixels changed outside the mask. Outer contour, sole and straps unchanged.
- [ ] **488, clearer valley:** the groove shows in the enlargement but reads as a line rather than a change of plane. L5c (0.59 nominal).
- [ ] **489, one-sided bounce light:** a local light area appears but does not read as volume at full-foot scale. L2f (0.51 nominal).
- [ ] **490, softer valley and steeper adjacent falloff:** softer in the crop, without better overlap or grounding in the full foot. L2d (0.67 nominal).
- [ ] **Next:** after two sessions without an improvement in the whole foot, pause F4/F5 and inspect the front edge of the sole. Distinguish the top face, compressed edge and fibers without reopening A or C.

Effective weights not set. No acceptance or change of score.

## Plane and free edge of the F2 nail 530–532

13 Dec., 21:30 Madrid session. The reference nail has a bright oblique face supported by a short edge that fades to one side. The control glint sits lower in the overlay and reads as a stripe. The external F2 outline, adjacent joins and sole were held fixed. The trials compared changing plate light alone, adding a partial edge and varying the turn without copying light from the reference.

[Plane and free edge of the F2 nail 530–532](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/imagenes/PIE_F2_UNA_PLANO_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/scripts/estudio_f2_una_plano.py).

- [x] **Verified:** 73, 103 and 117 pixels change, with no changes outside the mask. Identical rerender.
- [ ] **530, rejected:** the old bright stripe still dominates the crop.
- [ ] **531, rejected:** the partial edge is barely distinct and does not anchor the plane.
- [ ] **532, rejected:** the inner transition changes, but a clearer plate does not read in the full foot.
- [ ] **Open:** remove the distal stripe first and try a facet higher up without outlining the nail or moving the toe.

Rubric v2: L5d (0.49 nominal) for the plane highlight, L5c (0.59) for the distribution of firm and lost edges. L2g (0.45) checked coherence with volume without duplicate penalties. No effective weight calculated; F2 remains 1/4. Pinned FTS5, aligned crop, diagnostic 50% overlay and full foot; QMD not needed.

Prepare the pie-correas group in an empty external directory, pinned to 16daf51ad14f24b56735928f6325fbe484cb5f7f.

    python /path/to/estudio_f2_una_plano.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Facet without the distal stripe on F2 533–535

13 Dec., 22:00 Madrid session. The bright stripe was removed by interpolating between two tones sampled from the study itself. A slightly higher facet was tried on that base, with and without a partial edge, rather than copying the reference's absolute position. The silhouette, support, neighboring toes and straps were all left unchanged.

[Facet without the distal stripe on F2 533–535](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/imagenes/PIE_F2_UNA_SIN_RAYA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f2/una/scripts/estudio_f2_una_sin_raya.py).

- [x] **Verified:** 111, 205 and 205 pixels change. The area outside the mask remains identical.
- [ ] **533, rejected:** the stripe fades, but the plane no longer reads as a nail.
- [ ] **534, rejected:** the proximal facet reads as soft light on skin.
- [ ] **535, rejected:** the partial edge does not distinguish the plate at foot scale.
- [ ] **Open:** when revisiting F2, check how much of the nail plane is visible under that foreshortening before editing highlights.

Rubric v2: L5d (0.49 nominal), plate highlight; L5c (0.59), where its edge fades. L2g (0.45) checks volume only, with no double penalty. No effective weight calculated. F2 remains 1/4. Pinned FTS5 and visual evidence, no QMD.

Prepare the pie-correas group in an empty external directory, pinned to 92b2eaa42e9b0d8c7a79d39cc73b51c9eb5938f6.

    python /path/to/estudio_f2_una_sin_raya.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Penumbra beneath F3 548–550

**14 Dec., 01:00 Madrid session.** The penumbra is visible in the crop but merges with the continuous band already beneath the toes. F3 does not read as better grounded in the full foot. Keep 452.

[Penumbra beneath F3 548–550](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/imagenes/PIE_F3_PENUMBRA_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/scripts/estudio_f3_penumbra.py).

- [x] **Verified:** only 115, 288 and 358 pixels beneath F3 changed. Skin, nails, straps and stitching preserved.
- [ ] **548, rejected:** the short contact shadow disappears at smaller scale.
- [ ] **549, rejected:** the widening penumbra reads in the crop but does not break the continuous band.
- [ ] **550, rejected:** the asymmetric contact does not separate from the adjacent shadow in the full foot.
- [ ] **Next:** rebuild the receiving plane between contact points instead of layering another shadow onto the band; keep nails and silhouette fixed. Compare the light gap between F3 and F2, not just the dark beneath.

Rubric v2: P5a (0.40 nominal), actual contact anchor; L3e (0.55), penumbra growth as a diagnostic, without penalizing the contact defect twice. Effective weights not calculated. Band identified from the comparison; no change to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `76f1e54e37b515df3ef8e6e2f845b398d1845bd1`.

    python /path/to/estudio_f3_penumbra.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

## Receiving plane between F3 and F2 551–553

**14 Dec., 01:30 Madrid session.** The highlight opens a gap in the crop, but reads as a smooth halo rather than a surface that supports the toes. No variant improves the full foot; retain 452.

[Receiving plane between F3 and F2 551–553](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/imagenes/PIE_F3_PLANO_RECEPTOR_COTEJO.jpg) · [Script](../../../../../../../../common/ejemplos/cuenco/pruebas/pie/dedos/f3/apoyo/scripts/estudio_f3_plano_receptor.py).

- [x] **Verified:** 430, 586 and 573 pixels changed within the masked surface; toes, straps and stitched rim are untouched.
- [ ] **551, rejected:** the local highlight disappears at full-foot scale.
- [ ] **552, rejected:** the oblique bounce brightens more of the surface, but flattens the contact.
- [ ] **553, rejected:** the darker contact leaves a soft band without separating F3 from F2.
- [ ] **Pending:** F3 remains open after the last two hypotheses; do not compensate with more contrast.

Rubric v2: P5a (0.40 nominal), actual contact anchor; L2f (0.51), bounce extent and value. No effective weights calculated or double penalty for the same defect. Visual comparison result, with no change to scores or master.

Prepare the pie-correas group in an empty external directory, pinning `9e0c46c03df053d314b14a25151c4215292a1023`.

    python /path/to/estudio_f3_plano_receptor.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png

**15 Dec., 09:00 Madrid session · Outer toes and material-specific values 885–890 · 6 comparisons since study 884.** 889 lowers midtones in leather and the cane face without darkening the entire sandal. 890 retains that value adjustment and preserves the nails while working on outer-toe contact; the toes still do not seat naturally. 889 is a tonal study control, not an approval. 690 is still the overall control and the master remains untouched. [Review notes](../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#outer-toes-and-material-specific-values-885890).

**15 Dec., 09:30 Madrid session · F5 and F4 negative spaces and receiving plane 891–896 · 12 comparisons since study 884.** 896 tests two independent edges and a short shadow on the footbed. The outer nail reads as a lighter plane in the crop, but F5 still appears haloed and the whole foot does not seat more naturally. Unintegrated; 889 remains a tonal study control, 690 the overall control, and the master untouched. [Review notes](../../../conjunto/materiales/revision/REVISION_TRES_ZONAS.md#f5-and-f4-negative-spaces-and-receiving-plane-891896).

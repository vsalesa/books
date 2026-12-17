# Detailed breakdown of the original · bowl, rope, blanket, stones, foot, and path

Reference baseline: the 1820×864 RGB original versus the sepia composite reconstructed for the study. The boxes on the [side-by-side sheet · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`) locate areas; they are not tracing layers. Use them only for observation. Each feature below warrants a pass if it does not yet meet its criterion. If a detail is hidden, mark it "not observable" and do not invent its continuation. Prioritize form and contact, not whichever texture is easiest to draw.

<a name="objetivo-de-calidad-44-por-detalle-aplicable"></a>

## Quality target: 4/4 for each applicable detail

Make a recognizable recreation faithful to the original **in this study**, not a pixel-for-pixel copy. A **4/4 on the [board](../TABLERO_DE_PROGRESO.md)** requires close agreement in form, scale, and position; readable light and contact; and a convincing material where applicable. The improvement must hold up in the crop and at output size, without harming an adjacent area. A 3/4 lets you move to the next dependency if form and contact pass; **it does not meet the final 4/4 target**. No average, additional grain, or numerical similarity can make up for a visible defect. If a feature is unclear, record "not observable" and explain why; do not infer a 4/4.

### Method for reaching 4/4

1. **Fix the baseline evidence.** Open [the original](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png), the [editable composite](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_SEPIA.ora), and the [crop map · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`). Record the baseline commit and board ID. Map three anchors for each microform: origin, turning point, and contact/junction with its neighbor. Align visually using these anchors, not by stretching.
2. **Resolve geometry and weight first.** For each microform, record the cause and an observable criterion. Make A the baseline and B one change only. Test without new grain or color. If the profile improves but contact gets worse, revert before continuing. Only after passing, model each plane by value (separate tonal range from transition distance), then add material and fine detail.
3. **Required checks.** (a) Show original/before/after crops at the same width, with the neighbor visible; (b) view the whole scene at the same output scale and as a thumbnail, without guides; (c) toggle the layer or check exactly what changed and where (digitally, compare alpha/position and the difference bounding box when applicable as invariants); (d) verify that the neighboring area and the shared lighting did not regress. A difference map verifies scope, not fidelity or quality.
4. **Save and decide.** Log each trial as `ID · base/commit · hipótesis · criterio de 4/4 · cambio único · recorte comparativo · vista completa · control del vecino · resultado · nota previa/nueva · siguiente decisión`. Link the evidence in the record and on the board. If the improvement is visible only under magnification, or any safeguard fails, keep the trial but do not raise it above 2/4. After two failures with the same approach, change the hypothesis or rebuild the piece; do not stack cosmetic fixes.
5. **Update the snapshot.** Regenerate the [status SVG](../../../../common/ejemplos/cuenco/ESTADO_PROGRESO_CUENCO.svg) from the board after each saved review, even when the score is unchanged but the evidence has changed. Save the image and board in the same commit. Keep a single path for each and use Git for earlier snapshots. Do not replace the publication original.

### Full-score criteria and available evidence

| IDs | What must pass for **4/4** | Current evidence (not approval) |
|---|---|---|
| C1a–C4c · bowl | The ellipse, rim, and opening retain their relative widths and angles; contact is short and broken; the wood grain curves with each plane and does not form uniform bands. Pass one review without grain and one with it; check the edge with the rope over it. | [Shadow and contact, A/B · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SOMBRA_APOYO_COMPARATIVA.jpg`) · [Grain versus original · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_Y_CUENCO_MATERIA_SEPIA_COMPARATIVA.jpg`) · [Disc and rim detail · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`). |
| R1a–R2b · rope | The knot's entry and crossing make physical sense; the wrap disappears behind the neck and the braid turns along the path. Separate the taut sections from those resting on the blanket without adding an outline. | [Path, knot, and contact · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg`) · [Plan and verdict · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/revision/PLAN_CIERRE_CUERDA_Y_PIE.md`). |
| M1a–M3b · blanket | Ridge profiles and each valley's slope are legible at thumbnail size before weaving is added. Close up, the weave turns, compresses, and continues into fringe roots without looking stamped; the sole still carries weight. | [Fold beneath the rope · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegue-bajo-cuerda/imagenes/MANTA_PLIEGUE_BAJO_CUERDA_COMPARATIVA.jpg`) · [Weave and grain · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/trama-y-grano/imagenes/MANTA_PUNTAS_GRANO_COMPARATIVA.jpg`) · [Fringe and contact · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/flecos/imagenes/MANTA_FLECOS_DETALLE_COMPARATIVA.jpg`). |
| P1a–PG2 · stones and path | The two stones retain distinct forms, planes, and contacts. The ground has different gravel sizes, clusters, and gaps without uniform noise or loss of focus. | [Rear stone in stages · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/piedras-y-suelo/piedra-trasera/imagenes/PIEDRA_POSTERIOR_ETAPAS.jpg`) · [Stony ground · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/piedras-y-suelo/gravilla/imagenes/PEDREGAL_COMPARATIVA.jpg`) · [Area map · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg`). |
| F1–F11 · foot and sandal | Five distinct silhouettes and nails; the big toe draws back at the tip and meets the sole without a halo; the junction darkens at the base and fades toward the instep. Straps, stitching, and contact read without adding shadow over all the skin. | [Five toes, before and trial · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/conjunto/imagenes/CINCO_DEDOS_COMPARATIVA.jpg`) · [Big toe reconstruction · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/f1/imagenes/DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg`) · [Diagnosis and rejection · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md`). |
| IC/IV · whole scene | Comparable sepia temperature on paper and in midtones; consistent lighting order, overlaps, and weight across objects. Pass in the complete composite, not just individual crops. | [Sepia comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/CUENCO_SEPIA_COMPARATIVA.jpg`) · [Sepia composite](../../../../common/ejemplos/cuenco/montajes/CUENCO_MONTAJE_SEPIA.ora). Final reassembly still pending. |

**First review record: F1, big toe.** [Original/before/form/contact · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/dedos/f1/imagenes/DEDO_GORDO_RECONSTRUCCION_COMPARATIVA.jpg`) and [reproducible analysis · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_RECONSTRUCCION_DEDO.md`). The trial partially removed the old cap but left a light band and unconvincing contact. Changes were confined to x989–1032/y353–401; alpha did not change. This verifies scope, not form. **Baseline verdict: 1/4.** To reach 4/4, pass in this order: contour without a lip → junction and two phalanx planes → understated nail and convincing material → checks next to the adjacent toe and in the whole scene. The little and second toes stay fixed during this trial.

## C1–C4 · wooden bowl

| Breakdown item | Reading of the original | Replication plan |
|---|---|---|
| C1a · top disc | Low ellipse, flatter at the back; the front edge has broken highlights, not a halo. | F1/F2: establish width, visible depth, and three anchors; then L2, checking that the bright edge does not circle the entire disc. |
| C1b · rings and grain on the top face | Two directions: short curved marks across the plane and straighter ones through the center. The rings are not perfectly concentric. | M1 only once the disc reads; draw 3 separate families of marks, vary continuity, and leave the lights free of lines. |
| C1c · small breaks in the edge | Short slots that cut from the top face into the rim, uneven in depth and spacing. | M2: use a few; choose where one interrupts the light; do not ring the disc with parallel lines. |
| C2a · vertical rim below the disc | Mid-dark at the front, rising to the top face through a narrow transition. Grain turns more vertical than above. | L1/L2: establish thickness before modeling shade. M1: change direction through the turn so it does not read as one flat surface. |
| C2b · rope-to-wood contact | Narrow band of shadow beneath the wrap; fades away at points farther from contact. | L2: darken just the contact, not the entire neck. Test with and without rope to check occlusion. |
| C3a · left shoulder | Asymmetric slope; light fades halfway down the face, rather than stopping at a vertical edge. | F1: preserve shoulder, endpoint, and point of contact. L1: darker mass on the left without burying the grain in black. |
| C3b · grain on the left | Fine diagonal marks, some branching, some broken. They change direction on the way down to the opening. | M1/M2: curve them in groups of broken lines and fine fibers within a dominant grain line; no uniform hatching. |
| C4a · right shoulder | Broad light high on the turn; the face loses light again to the right. | L2: separate the shoulder's light from a small highlight; keep a turn onto the side rather than flattening the face with one value. |
| C4b · grain and scratches on the right | Long curved grain lines coexist with fine cuts across them; the lower part is not uniformly smooth. | M1/M2: one dominant family and finer crossing wear marks; subdue them on shaded faces without erasing them. |
| C4c · overturned opening and ground | The lower curve quickens at one end. Short dark areas at contact points, lost edges elsewhere; small light fibers cross in front. | F1/L2: build profile and contact as separate steps. Add fibers last, in the study only; do not outline the entire opening in black. |

## R1–R2 · rope

| Item | Reading | Plan |
|---|---|---|
| R1a · section descending from the bowl | Pulls taut as it descends. A short shadow appears in places where it approaches the wool. | F2: distinguish suspended rope from resting rope; L2: do not extend contact shadow into the suspended section. |
| R1b · loop on the blanket | The radius changes and the curve rises with the cloth; the braid is not turning in a single plane. | F2/M1: follow the trajectory before orienting the fibers; check how it crosses the ridge. |
| R1c · loose end | The end opens into fine fibers of unequal lengths. | M2: a few raised, resting, and dark fibers; the highlight must not make the rope look white. |
| R2a · wrap below the rim | Wraps low around the front, disappearing behind the neck at the right. | F2: set overlaps of front/neck/rear section before texture; it fails if the rope appears over the disc. |
| R2b · entry finish | A small crossing relates to cord tension; a second complete turn is not clearly visible. | F2: adjust the size and visible crossing; do not invent the hidden part. Darken the recess, not with a harsh outline. |

## M1–M3 · cloth

| Item | Reading | Plan |
|---|---|---|
| M1a · rear ridges | One higher peak within a chain of low shoulders, not a mountain on its own. | F1 first: shape three uneven shoulders. L2: short light and moderate falloff, with width adjusted by plane. |
| M1b · ridge beneath the loop | The ridge reappears beyond the rope; the light widens at the bend and the valley slopes diagonally. | F2/L2: rebuild continuity and test gradient width without touching the rope; the weave can wait. |
| M1c · upper weave | Visible threads stretch along the crest; they are closer and darker down the slope. | M1/M2: set direction by plane; draw thread crossings and fiber grain at distinct scales. |
| M2a · front ridge | Wide plane toward the bowl, with a valley to one side; highlights are not white stripes. | L2: darken the valley continuously without flattening the midtone; protect the lower weave that already works in the study. |
| M2b · fringe roots | Threads emerge from the woven edge, some overlapping on exit. | F2/M1: connect several crossings in the weave to one root instead of attaching them at the very end. |
| M2c · fibers and shadows | Long, slanted bunches with interrupted lights and splayed tips; denser shadow at their roots. | M2/L2: draw visible groups at two sizes and broken shadows. If it looks like a comb or plastic, reduce uniformity, not detail. |
| M3a · beneath the sole | Cloth compressed just beneath the contact; relief returns farther away. | F2/L2: establish the depression with the foot fixed and add a separate short shadow. |
| M3b · right edge | The edge rises, folds, and disappears beside the stone; it is not a straight band. | F1/L2: outline the rise and its cast shadow on the ground. M1: group threads that follow the turn. |

## P1–P2 and G · stones and ground

| Item | Reading | Plan |
|---|---|---|
| P1a · rear stone | Tilted form with a flattened lower part and an uneven rounded upper face. | F1/F2: establish shoulder, contact, and maximum width without turning it into a symmetrical oval. |
| P1b · rear stone planes | Broad light on top, darker side with broken texture. | L2: separate planes and contact before mark-making. M2: group the grain rather than drawing regular commas. |
| P2a · front stone | Low, bulging, not pointed; the change in light describes its planes. | F1/L2: convey the turn with several connected soft lights, not white lines. |
| P2b · grain and contact | Pores, small mottled marks, and matte faces. Shadow touches underneath and dissolves into the cloth. | M2/L2: check mineral texture and shadow separately. Avoid identical blurred grain across all faces. |
| G1 · medium gravel | Groups with different sizes and silhouettes and gaps between them; not all round. | F1: place masses and gaps before smaller grains. When reduced, gravel does not compete with the bowl. |
| G2 · dust, contact, and transition | Grains become finer and lighter toward the back; each stone has contact underneath, not one uniform ground shadow. | L2/M2: make small contacts, then soften them with distance. Preserve the warm paper white. |

## F1–F2 · foot and sandal

| Item | Reading | Plan |
|---|---|---|
| F1a–e · five toes | Each has its own length, axis, contact, junction, nail, and marks. | Use [the five individual records · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/dedos/conjunto/revision/PLAN_CINCO_DEDOS.md`); do not repeat one silhouette. Do not darken the instep to model these junctions. |
| F1f · instep | Fine skin texture, gentle changes of form, no hair-like lines. | L1/M2: soften long marks while keeping fine pores; do not add a broad shadow. |
| F1g · wide strap and crossing | The strap arches, changes width, and overlaps a second band. Edges and stitching wear unevenly. | F1/F2: refine arch and crossing order before adding leather texture. M2: alternate visible and lost stitches. |
| F1h · sole edge | Two readable planes, short stitches and holes; greater thickness toward the area touching the ground. | F2/L2: separate top face, edge, and cloth contact; stitch last. |
| F2a · heel and gap | The heel turns beneath the band, with a localized dark joint. | F1/L2: distinguish the heel curve from the strap's shape. |
| F2b · ankle tie | Small knot, two visible ends; one hangs shorter and overlaps the leather. | F2: map front/back, tension, and attachment; do not draw two identical curves. |
| F2c · ankle and upper leg | Light fades toward the crop edge; no full section is visible above it. | L2/E1: let the leg leave the frame as in the original; do not infer musculature or extend the leg. |

## Replication order and exit criterion

1. **Form and contact:** bowl disc, opening, and contact; neck with rope; toes and sole; baseline shapes of cloth and stones. One trial per item, with neighboring objects fixed. It must pass at thumbnail size.
2. **Light and occlusion:** wood shadows at the neck and opening, rope entering and leaving, valleys and contact points on cloth and stones, shadows between the toes. Validate at the same width; do not mistake overall darkness for contrast. Retain the measured sepia.
3. **Direction and material:** grain by plane; rope twist; weave by fold; leather, skin, and rock. Only then add fine grain and edge marks.
4. **Integration:** after each item check contact with its neighbor; after each group review the form without magnification; after all groups review the entire scene. Do not integrate a pass if the defect returns or an artificial edge appears.

**Record for each item:** reference/crop → observation → difference → hypothesis → one adjustment → before/after → neighbor → adopt, revert, or leave pending. This plan does not claim that details have been painted or approved. Only the five toe microstudies were painted; the rest of the replication is still pending.

[Permanent progress board](../TABLERO_DE_PROGRESO.md). After the next trial, update the reviewed row, its evidence, and focus; do not raise the score without meeting the visual criterion.

**Progress updates:** send only a short notice linking to the board when a verified visual improvement, a passed criterion, or a score increase is saved to GitHub. Do not send images or previews in chat. Rejected trials and reviews with no progress are logged in the example, without a notice.

### Rotate between areas without losing track

If two approaches addressing the same area fail, record the failure, evidence, and remaining work, then move to an area that does not depend on that correction. Reopen the previous area when there is a new hypothesis; do not wait for confirmation to test independent areas. Do not turn a rejected trial into a score increase. The board keeps track of the next focus and most recent drawing comparison next to the metrics SVG. Replace only the visible link to the latest trial; Git and the records retain earlier ones.

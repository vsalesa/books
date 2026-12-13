# Drawing School examples

[Edición en español](../../es/ejemplos/README.md)

These studies help answer a specific visual question. **They are neither templates nor blind tests.** A new assignment is governed by its own references; do not open school examples when a test calls for working without them. The images, editable files and scripts are shared. Log and review links open the original records, which may be in Spanish.

| Study | What it lets you check | Shared evidence |
|---|---|---|
| Bowl | Break a scene into parts without losing relative scale or contact; distinguish leather, thread, cloth and stone. | [Reference and case material](../../ejemplos/cuenco/README.md) · [Compared crops](../../ejemplos/cuenco/pruebas/composicion/estudio-global/imagenes/MAPA_MICROESCENA_COMPARADO.jpg) · [Live dashboard](../../ejemplos/cuenco/TABLERO_DE_PROGRESO.md). |
| Clay jug | Transfer side lighting and grounding to a new shape, distinguishing clay from wood. | [Image](../../ejemplos/jarra/ESCUELA_DIBUJO_JARRA.jpg) · [Four-layer editable file](../../ejemplos/jarra/ESCUELA_DIBUJO_JARRA.ora) · [Script](../../ejemplos/jarra/estudio_jarra.py). |
| Fruit still life | Design a new arrangement from several references and separate shape, shadow, colour and material. | [Image](../../ejemplos/bodegon-frutas/BODEGON_ESTUDIO.jpg) · [Lemon comparison](../../ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg) · [History and references](../../ejemplos/bodegon-frutas/README.md). |
| Desk still life | Separate leather, wax, brass and glazed ceramic under the same light without tracing compositions. | [Image](../../ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg) · [Block-in, values and materials comparison](../../ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_COTEJO.jpg) · [Audit](../../ejemplos/bodegon-escritorio/AUDITORIA_RUBRICA.md). |

## Bowl: from the crop back to the full scene

Start from the unblended original and set anchors before comparing a crop. Test on separate layers; check material, contact and visibility up close, then at the scale of the foot or full scene. The overlay is diagnostic only and transfers no pixels into the study. The book original is unchanged.

The [dashboard](../../ejemplos/cuenco/TABLERO_DE_PROGRESO.md) and [live checklist](../../ejemplos/cuenco/CHECKLIST_REVISION.md) distinguish trials from accepted results. The latest candidate for a part is not necessarily the best baseline: the [A-strap record](../../ejemplos/cuenco/pruebas/pie/correas/a/ULTIMA_VERSION.md) keeps them separate. Follow the [reproduction guide](../../ejemplos/cuenco/herramientas/README.md) to reconstruct inputs without editing the master.

## Clay jug: side lighting and handle joins

Light enters from the right and the shadow falls left. Pores and short throwing marks distinguish clay from wood. The first handle resembled a stuck-on strip; the second pass lightened its inner rim and darkened its joins. The mouth is still too regular and the paper is too clean. This is practice, not an approved finish or an example-free transfer test.

From the [shared jug directory](../../ejemplos/jarra/), run `python estudio_jarra.py` with Python, Pillow and NumPy. [Original review](../../ejemplos/jarra/README.md).

## Fruit: shape, contact and materials

A green pear, red apple and lemon share one high light on the left. The pear retains a broad curve and local asymmetry at its neck. The apple gains height and its stem hollow is shown with value and colour changes, not a line or a hole painted on top. The lemon combines uneven pores, satin skin and short marks near the join; the stem is painted behind the silhouette so the peel covers its base.

Keep the short contact shadow beneath each fruit distinct from its cast shadow. The weave follows the folds, and matte pewter picks up diffuse reflections without taking on wood grain. The study lets you inspect those effects; it does not certify the finish or replace review at output size.

From the [shared fruit directory](../../ejemplos/bodegon-frutas/), run `python pintar_bodegon.py BODEGON_ESTUDIO.jpg` with Pillow, NumPy and SciPy. Use `BODEGON_SOLO_ENTORNO=1 python pintar_bodegon.py entorno.jpg` to inspect table, wall and cloth without fruit or its shadows.

## Desk: different materials under one light

The extinguished candle sheds no light. The inkwell has pigment beneath its glaze, partially lit edges and darker wells; the book separates its covers, spine and light page block; the candlestick models base, tray and shaft separately. A follow-up pass fixed contact, reduced speckling on the brass and kept edge reflections. The inkwell still has regular edges, the brass has overly soft transitions and the cloth weave is sparse.

From the [shared desk directory](../../ejemplos/bodegon-escritorio/), run `python pintar_escritorio.py BODEGON_ESCRITORIO.jpg valores.jpg --pluma` with Pillow, NumPy and SciPy. [References and original result](../../ejemplos/bodegon-escritorio/README.md) · [Rubric review](../../ejemplos/bodegon-escritorio/REVISION_RUBRICA.md).

[Back to the drawing guide](../README.md) · [Observation skill](../skills/copiar-por-observacion/SKILL.md).

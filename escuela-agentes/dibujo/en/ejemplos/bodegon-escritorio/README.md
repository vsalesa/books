# Desk still life: transfer test


![Leather-bound book, unlit candle and ceramic inkwell](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg)

An original composition made with a script that paints shapes, shadows, layers and marks on a blank canvas. It does not use an image generator or import pixels from the references. This is neither a blind test nor a quality sign-off. It uses no objects from the fruit still life.

## Visual references and observation record

The images were found and inspected before drawing. They informed decisions rather than supplying a scene to reproduce. The viewpoint and the high light from the right were chosen for this composition.

| Region | What was observed and where | What to draw and check |
|---|---|---|
| Candlestick | [Brass, The Met](https://www.metmuseum.org/art/collection/search/1293): stem with varying diameters, an intermediate elliptical tray and a flared foot; short highlights and less even light across the base. | Make the stem, tray and foot read as separate volumes. Put highlights on the right without washing out the patina. The base must not look like wood or appear to rest on a single line. |
| Wax and wick | [Vanitas, NGA](https://www.nga.gov/artworks/164870-vanitas-still-life): use the extinguished candle as a scale reference, not as a source of light. Invent the contour and wax drips for this composition. | A recess at the top, a darker wick and drips with lit and shaded faces. No glow. The candle must not read as rolled paper. |
| Inkwell | [Blue earthenware, The Met](https://www.metmuseum.org/art/collection/search/4424): upper face, central opening, subsidiary wells, low foot and pigment under the glaze. | Invent distinct facets and simple motifs, with partially lit rims and dark wells. The faces should separate in grayscale and the feet should touch the table. |
| Book | [Study and printed volumes, NGA](https://www.nga.gov/research/publications/online-editions/dutch-paintings-seventeenth-century-vanitas-still-life-c-1650): the page edges are lighter than the binding; wear concentrates at the edges and spine. | Separate covers, text block and spine. Page marks follow two edges in perspective. The shadow touches the lower part of the block even without color. |
| Cloth, table and wall | [Cloth folds, The Met](https://www.metmuseum.org/art/collection/search/437989): look at changes in slope and loss of light in the valleys. Infer the specific geometry of the support and backdrop for this scene. | Start with three values, then add a faint weave to the cloth and irregular horizontal grain to the table. Keep the wall subdued. The cloth hides the wooden edge where it drapes. |

## Results and limitations

- The block-in was compared with the support-and-material render. The revision closed the dark gap that made the book float, added physical support and contact shadow to the inkwell, and reduced the brass speckling while defining edge reflections.
- **What does transfer:** the book, candlestick and inkwell retain their volume in grayscale; leather, wax, metal and glaze read differently. The table grain is not reused for the metal.
- **What is not considered resolved:** the inkwell's edges are still too regular; some candlestick transitions are still too soft for brass. The folds read at a distance, but the cloth weave is sparse. This does not imply that another agent will reach the same level by following the skill.
- [Visual control: block-in, values and material crops](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_COTEJO.jpg). This example and its evidence are kept here, separate from the core skill.

Reproduce the current revision (Python with Pillow, NumPy and SciPy): `python pintar_escritorio.py BODEGON_ESCRITORIO.jpg valores.jpg --pluma`. The observations above describe the baseline render.

[Weighted audit, calibration and priority corrections](AUDITORIA_RUBRICA.md).

[Current revision: changes, verification and comparison](REVISION_RUBRICA.md).

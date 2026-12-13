# Still-life revision: first pass after the audit

[Before and after, with crops and the quill on/off test](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_REVISION.jpg) · [Full-size artwork](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg).
[Baseline audit and sample definition](https://github.com/vsalesa/books/blob/2570812174b193323d285f6416c386a62d20871e/escuela-agentes/dibujo/ejemplos/bodegon-escritorio/AUDITORIA_RUBRICA.md).

The rubric determines the correction order: cloth, brass response, earthenware edges, then remaining finishes. Framing, overall lighting, the inkwell's plan shape and the candle's dominant role were retained. No image generator or reference pixels were used. The inkwell was tested with and without a quill. With it, the inkwell's purpose reads from a distance; without it, the ink itself is easier to see. The first is retained for how it reads in the composition; the other is reproducible with the same script.

## Comparing the same leaf checks

**35,1 → 58,2% (+23,0 percentage points)** across the 13 checks selected for corrections and controls, using the same weighting. This is not a new overall score for all 72 leaves or a realism pass. These are visually self-assessed bands, not a blind test; the sample deliberately favors areas that were revised. Effective weights follow the prior audit: cloth is 40% of the Material group and other materials take 60%. The new ceramics criterion is not used in the retrospective comparison.

| Owning ID | Effective weight | Before → now | Evidence and limitation |
| --- | ---: | --- | --- |
| T-M2b | 0,600 | 0 → 50 % | Weave appears in the crop and turns with the main ridge; no individual thread can be followed for the whole descent. |
| T-M1a | 0,536 | 25 → 50 % | One dominant fold tapers near the edge; the support does not yet explain one secondary fold well. |
| N2d | 0,500 | 25 → 50 % | The shared wave pattern is broken, although two directions still read similarly. |
| L4h | 0,420 | 25 → 50 % | The valley and its falloff change from center to edge; the lower turn is still simplified. |
| M3a | 0,480 | 25 → 50 % | The brass foot is no longer uniformly matte; the stem and tray could still respond better to the turn. |
| M3b | 0,480 | 25 → 50 % | A short reflection on the foot replaces part of the diffuse patch; much of the finish is still soft. |
| L5d | 0,490 | 25 → 50 % | The foot's highlight is on the right and falls off unevenly; part of the former long stripe is still present. |
| C4a | 0,500 | 25 → 50 % | The red reflection comes from the book; blue from the earthenware is very faint at output size. |
| N1e | 0,600 | 25 → 50 % | The corners and upper edge form a less regular polygon; the front remains fairly uniform. |
| N3b | 0,400 | 50 → 75 % | Two face transitions were softened without erasing the rim or the change of plane. |
| M4d | 0,300 | 25 → 50 % | Local warm losses distinguish glaze from ceramic body; they remain subtle at output size. |
| C1b | 0,500 | 75 → 75 % | Motifs are less uniform and reds more localized, but the original scope combined two materials; no band change. |
| F4a | 0,600 | 100 → 100 % | Candle, stem and base retain the same axis across both images. |

### Specific changes not counted in that figure

- **Inkwell:** for P3a/P3c (0,50 nominal per leaf), the nib enters the pool and the front lip remains in position. Ink and glaze have separate highlights. For C1b/C3a, uneven pigment deposits break up the pattern under the glaze without blurring the whole piece. For N3b, only selected face transitions are softened. Ceramic finish now has its own CE-M1–M5 profile, and glaze color has C1–C5 checks in the rubric. One highlight does not earn two scores.
- **Book:** N1e 0,60 and N3b 0,40 nominal, assessed locally outside the figure above. Some cover corners are rounded, the edge disappears in places and page strokes are interrupted. The effect is visible in the crop; the whole view still reads as a neat block. Perspective and support are retained.
- **Setting:** M2b 0,80 nominal in the general profile and I2d 0,40 nominal: small wood variations are now visible and the cloth meets the table differently. The test with focal objects turned off is still pending and was not scored.
- **Metal reflection:** C4d 0,50 nominal, not evaluated in the first audit, now has a contribution control. With `ESTUDIO_SIN_LIBRO=1` only the affected reflection on the base changes (5.007 pixels between x529–692, y588–653); with `ESTUDIO_SIN_TINTERO=1`, 2.385 pixels change between x642–737, y599–653. These are lossless PNG render deltas with the same objects, lighting and patina. The switches disable the contributions; they do not physically remove the objects. This documents the painted setup, not a validated optical calculation. The test does not increase the before→after score because the baseline lacks comparable evidence.

**Next priority:** rather than adding more grain again, give the second fold a visible cause and turn the weave as it crosses the table edge. In a separate diagnostic pass, the stem's highlight field needs greater separation between faces. Locally vary the book's page-block section instead of rounding its entire geometry. None of these regions is considered final.

## Reproduction

`python pintar_escritorio.py BODEGON_ESCRITORIO.jpg --pluma`. Without the flag this reproduces the quill-free alternative. To repeat the metal control, export PNG with each of the two previous switches separately, and compare with a normal output. The published file was reproduced byte for byte; the JPEGs were decoded in full. Build the comparison with `python comparar_revision.py anterior.jpg actual.jpg sin_pluma.jpg BODEGON_ESCRITORIO_REVISION.jpg` using the [baseline file](https://raw.githubusercontent.com/vsalesa/books/425d48d976fac45c7d46bc04502f36c422804783/escuela-agentes/dibujo/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg).

## 12 Dec · Pigment, glaze and ink are separate in the inkwell

[Comparison with the light switched on and off](../../../common/ejemplos/bodegon-escritorio/BODEGON_TINTERO_ESMALTE_COTEJO.jpg) · [Material reference: Met inkwell](https://collectionapi.metmuseum.org/api/collection/v1/iiif/4424/45954/main-image).

In the original, heavier blue deposits appear where the faces meet, along with a cream coating and spots where the rim loses glaze. The prior version suggested earthenware through the blue design, but the faces remained matte. In this revision a narrow light on the right follows the turn, breaks and does not outline the whole object. Pigment remains below it: the pooled blue does not disappear when the new highlight is disabled. The dark and the reflection inside the inkwell are preserved; they do not become another glaze highlight.

| v2 leaf | Nominal weight | Prior → current | Evidence |
| --- | ---: | --- | --- |
| CE-M3a · Ceramic finish | 1,60 | 25 → 75 % | Local highlight visible in grayscale as well; the center of the ink stays identical. Finer irregularity is still lacking at detail scale. |
| CE-M3b · Highlight through a turn | 1,30 | 25 → 75 % | The light area shortens next to the mouth and changes width as it turns onto the right face. It does not light the whole front; the reflection cloud is still slightly soft. |
| C1c · Pigment gradient | 0,50 | 50 → 75 % | With the highlight off, the uneven blue deposit remains at the join and the foot. This assesses pigment; the highlight is not scored again. |

This is an internal three-leaf comparison, not a still-life score or independent assessment. The nominal weights come from rubric v2; the inkwell's effective share of Material was not recalibrated. The full reflection was preferred to the 0,65 intensity variant because the turn reads better in the reduced view without merging with the ink. Edge wear and greater local variation in the motifs across faces remain to be done.

Reproduce: `python pintar_escritorio.py BODEGON_ESCRITORIO.jpg --pluma`. Control: `ESTUDIO_FUERZA_ESMALTE=0 python pintar_escritorio.py sin_reflejo.jpg --pluma`. To generate the comparison, pass previous/revision/control to `cotejo_esmalte.py` followed by the output filename. In a lossless render the revision changes 6.032 pixels, all in the inkwell. Turning off only the new light changes 1.477 pixels without touching the center of the ink. No reference pixels were copied.

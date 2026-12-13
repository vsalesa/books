# Desk still-life visual audit: candlestick, inkwell and book

**Result: does not pass the realism gate.** Construction and support are more convincing than material response. Within the diagnostic sample, the path of the cloth weave is the single highest-priority failure; the candlestick has a clear silhouette but does not convincingly read as brass. This audit leaves the render unchanged and awards no final score.

- [Evaluated render, frozen revision](https://raw.githubusercontent.com/vsalesa/books/425d48d976fac45c7d46bc04502f36c422804783/escuela-agentes/dibujo/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO.jpg).
- [Audited crops, identical grayscale conversion](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_RECORTES_AUDITORIA.jpg) · [Study block-in and output control](../../../common/ejemplos/bodegon-escritorio/BODEGON_ESCRITORIO_COTEJO.jpg).
- [Frozen rubric v2](https://github.com/vsalesa/books/blob/a4cb5e30aecebf68de541321c2c948ca93779582/escuela-agentes/dibujo/skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md).
- References examined for traits, not to copy framing: [Met brass candlestick](https://www.metmuseum.org/art/collection/search/1293), [Met glazed earthenware inkwell](https://www.metmuseum.org/art/collection/search/4424) and [cloth in the Met's *Dish of Apples*](https://www.metmuseum.org/art/collection/search/437989). This scene has a high window on the right and an extinguished candle.

## Pilot calibration before scoring the desk still life

Separate control: three pairs of actual versions of the fruit still life. Visual assessment by the same evaluator, without a blind test or human panel. The full view and crop are each compared at equal scale. Version 2 was frozen for the desk scene before assigning its scores. The levels are ordinal (0/25/50/75/100), not pixel-similarity percentages. Unobserved rows are not scored in these crops; do not infer an overall fruit-scene score.

| Case | ID and observation | Before → after | v1 → v2 effect on the 100-point scale, observed leaves only |
| --- | --- | --- | --- |
| [Matte plate: fruit reflections](https://raw.githubusercontent.com/vsalesa/books/ae2375e5ad03b86b7d85c341eecaa6c943311843/escuela-agentes/dibujo/ejemplos/bodegon-frutas/BODEGON_COTEJO_PLATO.jpg) | C4a, C4b and C4c: origin, placement and hue. In the later version, the red beneath the apple and yellow beneath the lemon are distinct; they are soft patches, not mirror silhouettes. Under C4e, the reflections no longer read as one mass. C4d was not credited: the pair adds reflections but does not physically remove a source. | a, b and c: 25→75; e: 50→75 | +0,35 → +0,875 |
| [Apple: crown around the stem](https://raw.githubusercontent.com/vsalesa/books/2f8283965d12a29afe626f30adb85d19ba71215a/escuela-agentes/dibujo/ejemplos/bodegon-frutas/BODEGON_COTEJO_MANZANA.jpg) | C1c: the yellow reaches farther out and joins red better without turning the cavity into a ring. The base of the stem remains dark in both; no additional improvement is automatically credited under L2e. | 50→75 | +0,10 → +0,125 |
| [Lemon: stem behind the outline](https://raw.githubusercontent.com/vsalesa/books/e4c570c68ebfd283e59efd4ad3eacafbf9b75100/escuela-agentes/dibujo/ejemplos/bodegon-frutas/BODEGON_COTEJO_PIEL_FRUTA.jpg) | P3c: the rind covers the stem base with a cleaner overlap. The difference shows when enlarged, with little impact on the full image. F5a was not changed for the same edit: the anchor is practically unchanged. | 50→75 | +0,15 → +0,125 |

**Calibration decision:** keep v2 rather than redistributing again on three controls. It gives more signal to the reflected color change visible in the whole image without turning a local occlusion fix into a jump in the overall score. P3c can still be critical if an attachment reads incorrectly. The weights were not optimized on the desk case. These tests calibrate diagnostic priorities, not inter-rater reproducibility or universal weights.

## Application to the new still life

Observable checks were chosen across all seven groups. **68 out of 72** selected checks were scored; four remain pending and five are recorded diagnostically without double penalties. Only **36,0 of the 100 nominal points** in the full catalog were evaluated: do not extrapolate this sample to the rest. Views are judged by matched traits without overlaying images taken from different viewpoints. The number is a weighted ordinal judgment based on one reading. Its decimal places come from arithmetic, not perceptual precision.

Scene-specific Material weighting was fixed for this reading: 40% cloth (family T), 60% other materials. This does not change the group's 16 points. Each Material leaf is checked on a representative zone; this does not assert that every material of that subfamily gets the same score. The realism profile is calculated from the same rows without adding points to the general assessment. `NE` = evidence missing; `D` = dependency or diagnosis, no effective weight. Points earned = effective weight × level/100. The sample interval runs from points earned to points earned plus pending weight, divided by selected points.

| Group | Leaves with evidence | Weight evaluated / selected | Sample diagnosis |
| --- | ---: | ---: | ---: |
| Shape | 10/10 | 8,00/8,00 | 77,8 % |
| Light and values | 13/13 | 8,31/8,31 | 53,7 % |
| Perspective and support | 9/9 | 4,80/4,80 | 80,2 % |
| Naturalness | 8/8 | 3,90/3,90 | 49,4 % |
| Material | 13/14 | 5,60/6,20 | 31,1–40,8 % |
| Color | 8/9 | 3,40/3,90 | 50,0–62,8 % |
| Integration | 7/9 | 2,00/2,60 | 53,8–76,9 % |
| **Overall** | **68/72** | **36,01/37,71** | **57,7–62,2 %** |

**Candlestick:** 19/20 selected checks in zone B; **52,4–56,9 %** within that scope. This is not a score for all leaves applicable to the object. The base, tray and stem retain their shape; plane values are still too close and the highlight too broad. The Met photo shows more localized breaks in the highlight that respond to the change in metal shape between rings and skirt. Do not copy its reflections because the lighting is different.

### Realism, scored separately

| Axis | Profile weight | Leaves with evidence | Sample diagnosis |
| --- | ---: | ---: | ---: |
| R1 | 12 | 6/6 | 46,9 % |
| R2 | 24 | 11/11 | 56,0 % |
| R3 | 17 | 5/5 | 70,5 % |
| R4 | 18 | 3/4 | 18,7–43,8 % |
| R5 | 21 | 10/11 | 28,5–40,3 % |
| R6 | 8 | 6/7 | 73,4–85,9 % |

**Sample profile: 46,3–54,3 %.** Even awarding maximum credit to everything pending in this selection, axes R4 (reflections) and R5 (surface) fall short of the 80% diagnostic threshold. This result is not caused by treating an unknown test as zero. The failure is not a general “lack of detail”: R6 structure and contact are substantially further along.

## What to fix and how to verify it

| Order | Correction and owning ID | Effective weight and current deficit | Proposed acceptance test |
| ---: | --- | --- | --- |
| 1 | **Cloth: build forces before texture.** T-M1a for fold origin; N2d for repetitive rhythm. Replace the global wave in the study with local ridges and valleys: one trapped by the edge, another that fades over the tabletop and a quiet area. The existing script shares a sinusoidal phase across much of the cloth, explaining the repetition. | T-M1a 0,536 / deficit **0,402**; N2d 0,50 / **0,375**. | With the weave entirely off, three grayscale profiles should have distinct anchors and falloffs, and the edge should react where it crosses the table edge. Inspect the crop, output size and unchanged book. |
| 2 | **Cloth: weave over the volume.** T-M2b, the biggest single deficit, depends on 1. Draw threads that turn and disappear beside the fold rather than stamping a pattern on top. | T-M2b **0,60** / deficit **0,60**. T-M2c stays pending until there is weave to measure. | Follow one thread from the supported plane into the drape, then compare it with two others in grayscale and color. The thread should shorten or disappear where appropriate without turning the entire cloth into noise. |
| 3 | **Candlestick: brass and environmental reflection.** M3a–b (finish) and C4a (source). Retain silhouette and support. Separate short window light, warm midtone and dark plane; test a reddish bounce from the book on the left and a cooler one from the earthenware on the right only if the receiving plane faces them. | M3a/b **0,48** each / deficit **0,36** each. C4a **0,50** / **0,375**. | Two renders with light and patina fixed: move or disable reflection contributors one at a time; only the borrowed color patch should change. Rings and skirt should separate in grayscale; color reflections should be softer than direct highlights. Ray tracing is not required. |
| 4 | **Inkwell: edges and glaze.** N1e for the rim and overly regular corners; M4d for localized glaze-to-body transitions. Preserve the manufactured faceting rather than rounding the whole piece. | N1e **0,60** / deficit **0,45**; M4d **0,30** / **0,225**. | One intact corner and one worn one, with two edge types. The mouth has distinct thickness and occlusion; feet and contact do not regress. |
| 5 | **Review the setting in isolation.** I2d still unverified. | **0,40**, pending and not penalized. | Render the same setting with focal objects turned off: plane depth, board texture and the transition to the wall must hold up without those objects. |

**Regression gates:** preserve perspective and support for book and inkwell; do not paint more grain to disguise a volume problem; compare with identical framing and exposure. The first iteration must resolve fold origins without weave. The brass finish can then be tested with cloth frozen. None of these corrections was performed in this audit.

## Leaf-by-leaf record

G: whole scene; V: original study and grayscale; B: candlestick; T: inkwell; E: book; P: cloth; A: supports. Every row scores the new study, not the fruit retroactively. Five D rows: N4c and T-M1c refer to the cause or rhythm of the same fold; T-M2a is diagnostic of the missing weave owned by T-M2b; C4b/c are symptoms of the unproven source under C4a. Their weights are not added.

| ID | Zone | Nominal weight | Effective | Level | Evidence and rationale |
| --- | --- | ---: | ---: | ---: | --- |
| F1a | V | 1,10 | 1,100 | 75 % | Candle, stem and foot separate in silhouette; the left concavity of the candlestick foot is slightly too long. |
| F1e | V | 1,10 | 1,100 | 100 % | All four objects separate from the dark background and support plane at output size. |
| F2c | B | 0,80 | 0,800 | 75 % | Stem, tray and flared foot retain their hierarchy; the tray reads slightly thin on the stem. |
| F2e | T | 0,80 | 0,800 | 50 % | The five small holes in the inkwell have almost identical apparent diameters and little differentiation from the central opening. |
| F3a | G | 0,80 | 0,800 | 75 % | The tall grouping dominates, and the book balances it on the left without competing in apparent size. |
| F3c | B | 0,80 | 0,800 | 75 % | Ring, tray and foot have different sizes that are plausible for a candlestick; an exact match to the museum specimen is not required. |
| F4a | B | 0,60 | 0,600 | 100 % | Candle center aligns with the stem and with the center of the two visible ellipses. |
| F4d | G | 0,60 | 0,600 | 75 % | The book's mass rests toward the front; its tilt does not appear weightless despite the soft shadow. |
| F5a | B | 0,70 | 0,700 | 75 % | The candle slots into the center of its socket; the right side of the insertion is ill defined. |
| F5d | T | 0,70 | 0,700 | 75 % | The inkwell's small feet emerge below its body, not on its upper faces. |
| L1a | V | 0,88 | 0,880 | 75 % | High right-hand light is recognizable on candle and inkwell; the candlestick base is less directional. |
| L1b | V | 0,88 | 0,880 | 75 % | Light candle, midtone brass, dark table and wall: stable order in grayscale. |
| L1f | B | 0,71 | 0,710 | 50 % | Planes separate across neck, tray and foot; the change of direction is hard to read at the base. |
| L2b | B | 0,73 | 0,730 | 50 % | Broad form shadow down the left of the stem; at the foot it dissolves too early toward the sides. |
| L2d | P | 0,67 | 0,670 | 50 % | Grayscale captures overall cloth relief, but two near-parallel grooves fail to show what makes each ridge turn. |
| L3a | A | 0,70 | 0,700 | 50 % | Cast shadows are low, fairly central patches; a leftward shift appears at the foot and less clearly at the inkwell. |
| L3e | A | 0,55 | 0,550 | 50 % | There is a transition from tighter shadow to penumbra; the very soft falloff looks much the same across several supports. |
| L4a | P | 0,65 | 0,650 | 50 % | The cloth ramps begin and end softly; it is hard to tell where the active ridge turns into a quiet area. |
| L4c | P | 0,65 | 0,650 | 50 % | The two main ridges have similar apparent gradient widths instead of varying with tension. |
| L4h | P | 0,42 | 0,420 | 25 % | Adjacent profiles repeat falloff and direction rather than tapering differently at the edge. |
| L5b | B | 0,60 | 0,600 | 50 % | Rings and stem differ; the base's center and shoulder are too close in value. |
| L5d | B | 0,49 | 0,490 | 25 % | The base highlight spreads as a diffuse band; in the reference the reflection responds to changes in form. |
| L5f | T | 0,38 | 0,380 | 75 % | No dominant halo surrounds the mouth, but the light lip looks very even in thickness. |
| P1a | G | 0,60 | 0,600 | 75 % | The eye level is consistent with the upper planes; the table-to-wall junction is too flat. |
| P1c | E | 0,60 | 0,600 | 75 % | The book cover follows two directions and retains a readable tabletop plane below the block. |
| P2a | B | 0,50 | 0,500 | 75 % | Tray and base read as ellipses, not front-facing discs. |
| P2d | T | 0,50 | 0,500 | 75 % | The mouth and five wells open onto the upper plane; little of the mouth's interior face is visible. |
| P3a | E | 0,50 | 0,500 | 100 % | The red cover hides the page block above and leaves a coherent light edge visible in front. |
| P3c | P | 0,50 | 0,500 | 100 % | The cloth effectively covers the front edge with no wood showing through. |
| P4a | A | 0,60 | 0,600 | 75 % | Book, candlestick and inkwell have visible support; the right side of the base blends slightly with the edge. |
| P4b | A | 0,60 | 0,600 | 75 % | The flat foot, separate small feet and book base read as different kinds of support. |
| P5a | A | 0,40 | 0,400 | 75 % | No white gap is visible under the inkwell feet; contact is less clear at the center of the candlestick. |
| N1b | P | 0,60 | 0,600 | 50 % | The fold bends at the edge, but the major ridges form a repetitive rhythm. |
| N1e | T | 0,60 | 0,600 | 25 % | The inkwell facets meet along uniform edges and read as a digital solid; the reference earthenware shows rounding and localized wear. |
| N2b | V | 0,50 | 0,500 | 75 % | The asymmetric wax opening and worn covers break symmetry for visible reasons. |
| N2d | P | 0,50 | 0,500 | 25 % | The folds retain the same rhythm even approaching the edge; T-M1c remains a dependency. |
| N3b | T | 0,40 | 0,400 | 50 % | The blue motif and some lips soften, but face joins are too sharp and uniform. |
| N4a | B | 0,50 | 0,500 | 75 % | Tray and base have a visible second face; the edge is not just a drawn line. |
| N4c | P | 0,50 | 0,000 | D | No recognizable anchor explains each dominant fold as it comes over the edge. |
| N5a | E | 0,40 | 0,400 | 50 % | Page spacing is as expected, but hardly changes as it turns. |
| N5c | T | 0,40 | 0,400 | 50 % | Blue motifs show some variation, but their distribution and the face outlines are very uniform. |
| M1a | B | 0,80 | 0,480 | 50 % | The silhouette says candlestick; without the gold color it is difficult to distinguish brass from painted wood or clay. |
| M1c | T | 0,80 | 0,480 | 50 % | Ceramic and pigment are suggested; rim surfaces and glaze marks are almost uniform. |
| M2b | E | 0,80 | 0,480 | 50 % | Page lines follow the fore-edge; leather grain barely changes as it reaches the spine. |
| M2e | B | 0,80 | 0,480 | 25 % | Diffuse patina on the foot adds variation, but light and dark areas share a nearly identical finish. |
| M3a | B | 0,80 | 0,480 | 25 % | Ring accents are discernible, but the whole base reads as brownish matte, not satin metal. |
| M3b | B | 0,80 | 0,480 | 25 % | The reflection is too spread out across the skirt; the reference has bands of differing widths and intensities near the edge. |
| M4a | B | 0,50 | 0,300 | 50 % | Patina is present but wear is not concentrated enough at the edge, neck or frequently handled areas. |
| M4d | T | 0,50 | 0,300 | 25 % | Edges and rims are nearly intact and uniform; the reference's isolated transition from glaze to ceramic body is absent. |
| M5b | E | 0,30 | 0,180 | 50 % | The leather is dotted with grain; close up it does not always read differently from surface noise. |
| T-M1a | P | 1,34 | 0,536 | 25 % | The drop over the edge is visible but the origin or tension of each dominant fold is not. |
| T-M1c | P | 1,33 | 0,000 | D | The undulations read as a repeated rhythm; a dominant fold and quiet areas are missing. |
| T-M2a | P | 1,00 | 0,000 | D | No thread system is distinguishable at native scale; mainly fine speckling appears. |
| T-M2b | P | 1,50 | 0,600 | 0 % | No thread can be followed from the supported plane onto the hanging plane; the texture does not describe that turn. |
| T-M2c | P | 1,50 | 0,600 | NE | Without an identifiable weave, its compression under foreshortening cannot be measured. |
| T-M4a | P | 1,25 | 0,500 | 50 % | Soft edge and legible drape; there is no thickness change or hem to anchor the read. |
| T-M5b | P | 0,75 | 0,300 | 50 % | The drape makes the cloth recognizable at output size, but the surface looks like a shaded patch. |
| C1a | B | 0,50 | 0,500 | 75 % | The brass retains ochre in its midtone without relying on pure white. |
| C1b | E | 0,50 | 0,500 | 75 % | Leather has dark reds and local warm lights; the earthenware has light blue and a cool ground. |
| C2a | B | 0,40 | 0,400 | 50 % | Dark and light gold are distinguishable, but the same brown cast runs across more than one plane. |
| C3a | T | 0,40 | 0,400 | 75 % | Cobalt motifs and pale glaze have clear saturation differences. |
| C3e | V | 0,40 | 0,400 | 75 % | Page block, foot and mouth still read in grayscale, but the metal identity holds up less well. |
| C4a | B | 0,50 | 0,500 | 25 % | The scene implies a high window, but no convincing bounce from the book or inkwell can be identified on the base. |
| C4b | B | 0,50 | 0,000 | D | The left face near the book and right face near the earthenware lack distinguishable borrowed-color regions. |
| C4c | B | 0,50 | 0,000 | D | The base patch is ochre on both sides; local and environmental color cannot be verified separately. |
| C4d | B | 0,50 | 0,500 | NE | The published version has no render with/without neighboring objects or other evidence separating patina and reflection. |
| C4e | B | 0,50 | 0,500 | 25 % | The rim and warm band do not distinguish direct light from a diffuse environmental contribution. |
| C5b | G | 0,20 | 0,200 | 75 % | The warm/cool scheme separates opaque red, brass and blue ceramic without dominating the wall. |
| I1a | G | 0,40 | 0,400 | 75 % | Candle and candlestick read first; the high-chroma book competes slightly with the inkwell. |
| I1c | G | 0,40 | 0,400 | 50 % | Soft texture is nearly as understated in the setting as on focal objects; focal sharpness varies little. |
| I2a | G | 0,40 | 0,400 | 75 % | The tall triangle and dark margin work; the cloth enters as a truncated foreground mass. |
| I2d | P | 0,40 | 0,400 | NE | There is no render with focal objects off; the setting's depth is not claimed as independently verified. |
| I3c | A | 0,20 | 0,200 | 75 % | Table edge and cloth respect the same plane; tangency of inkwell and foot near the center makes them hard to separate. |
| I4a | G | 0,20 | 0,200 | 75 % | Forms and their intended reading survive at exported size, but differences between the brass and cloth finishes diminish. |
| I4c | P | 0,20 | 0,200 | 75 % | A native crop supports diagnosis without mistaking enlargement artifacts for detail. |
| I5a | V | 0,20 | 0,200 | 75 % | The block-in/output comparison shows stable framing and improved support; it is not a single-layer comparison. |
| I5d | A | 0,20 | 0,200 | NE | No controls were run after a new correction; this audit leaves the render unchanged. |

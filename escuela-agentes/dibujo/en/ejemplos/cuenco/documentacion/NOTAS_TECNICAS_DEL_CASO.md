# Practice notes archive, not part of the general method

These recipes, images, and measurements belong to this particular scene. Links to previous trials are evidence, not requirements for drawing another scene.

## Scene exercise log

## Exercise 02 · Recreating a complete illustration from a reference

[Generated reference](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png) · [Study drawing](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg) · [eight-layer original](../../../../common/ejemplos/cuenco/montajes/ESCUELA_DIBUJO_CUENCO_COMPLETO.ora) · [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/observacion/scripts/estudio_lamina_cuenco.py`).

Recreation through observation and code-based drawing, without tracing, importing, transforming, or reusing reference pixels. It repeats the horizontal framing and all elements: overturned bowl, cord wrapped around its foot, two stones, blanket and fringe, ground, and Elian's sandal. Regeneration: `python pruebas/cuenco/observacion/scripts/estudio_lamina_cuenco.py` with Python, Pillow, and NumPy. No generator or Actions.

**Lesson:** with several objects together, one uniform shadow will not do. The stones, bowl, and sole need narrow shadows where they actually rest; the rope needs a shadow along its path. Separating textures before unifying contrast keeps skin, wood, and wool from looking alike.

**Differences from the reference:** the new drawing recovers the composition and braided rope. The sandal's toes are too round and the front strap too rigid; the blanket still lacks the reference's deep folds and changes of weave. The original book illustration remains untouched. This exercise does not yet count as passing the exam: Víctor will choose a different scene when he sees fit.

## Practice method: split first, then reassemble

Víctor spotted distortion and limited definition in the foot, inaccurate relative proportions, and an unconvincing cord. Work on **one problem at a time**: study it in isolation, compare at its actual size in the illustration, record the improvement, and only then move on. When combining parts, verify shared scale, viewpoint, and light. Do not replace the book artwork.

### 02a · Foot and sandal, no rope or composite

[Isolated study · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/PIE_SANDALIA_ESTUDIO.jpg`) · [transparent layer positioned in the 1320 × 646 frame · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIE_CAPA_1320x646.png`) · [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`). The isolated view is enlarged to judge definition; the layer retains proportions for a future composite, with a working width of around one-third of the frame, as in the reference. Run `python estudio_pie.py` with Pillow and NumPy.

**Lesson from this pass:** toes lose their natural appearance when painted as five isolated circles. They must come out of one instep, have different widths, and overlap in perspective. A refined sole, its stitching, and the shadows the straps cast on the skin better define the sandal. Stitches and nails are still too regular; the foot was not accepted as final. Neither the rope nor the whole illustration was rebuilt here.

### 02b · Three-strand cord

[Isolated study, path, and detail · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_ESTUDIO.jpg`) · [cord at scale · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_CAPA_1320x646.png`) · [separate shadow · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_SOMBRA_1320x646.png`) · [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`). Reproduce with `python pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py` (Pillow, NumPy, and SciPy). No image imports, generator, or Actions.

The first illustration suggested braiding with lines over a uniform stroke. Here each strand comes to the front, then is partially covered by the next. The twist follows the curve; one end shows loose fibers. Checked at the 1320 × 646 frame size and in a crop at drawing resolution: the body remains recognizable at around 10 pixels wide. Thickness is provisional until the proportions are checked together. The separate shadow lets the composite distinguish the spans resting on the blanket from those wrapped around the foot of the bowl. The foot and complete illustration did not change.

### 02c · Improving the isolated overturned bowl

[Isolated view](../../../../common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_ESTUDIO.jpg) · [bowl at scale · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_CAPA_1320x646.png`) · [separate shadow · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_SOMBRA_1320x646.png`) · [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`). Reproduce with `python pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py` (Pillow and NumPy). Verified transparent layers at 1320 × 646; the bowl has a visible width of 465 px, provisional until the proportions pass.

**Director's priority:** the rope works best, the isolated foot is second, and the bowl needs more work. Do not alter the rope to compensate for another part. **Lesson from this pass:** establish the hemisphere and resting plane first so the bowl does not look like a collection of patches. The shadow's footprint must follow the ellipse that touches the ground; it cannot be a nearby blur. Early periodic wood grain looked printed; it was reduced and replaced with broken marks that run in different directions on the body and foot. Form and contact improved, but the surfaces are still too uniform compared with the rope. Do not combine the layers yet.

## Historical editor and pressure trials · EDITORS.en.md

## Krita

- **References:** [CLI-Anything Krita skill](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-krita/SKILL.md) for its command interface; [official tablet settings and tester](https://docs.krita.org/en/reference_manual/preferences/tablet_settings.html) for physical input.
- **Physical stylus:** open Configure Krita → Tablet Settings → Tablet Tester. Check that the stylus reports multiple pressure values on gentle and firm strokes. The tester observes input; it does not apply the global pressure curve. In the brush editor (F5), duplicate a basic round preset. Start with **42 px** maximum size, a **linear** curve, and pressure mapped **only to size**; set opacity and flow to **100%** for the check. Disable competing sensors. Draw low, high, and ramp strokes with the same trajectory, and repeat with the pressure sensor off. Save the preset, version, PNG, and device evidence before tuning the curve. Repeat on a fresh layer. Physical pressure has not been verified by this document.
- **Verified export:** the [OpenRaster input](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/C08_CUENCO.ora) opened with six layers and produced a KRA plus a 720 × 1080 PNG in this [historical run](https://github.com/vsalesa/books/actions/runs/47624955642). Local Linux command with an available virtual display; do not activate any workflow:

```bash
# From a writable copy of the experiment folder
xvfb-run -a krita --export --export-filename "$PWD/cuenco.kra" "$PWD/C08_CUENCO.ora"
xvfb-run -a krita --export --export-filename "$PWD/cuenco.png" "$PWD/cuenco.kra"
test -s cuenco.kra && test -s cuenco.png
```

- **Experimental API pressure, not verified:** [presion_krita.py](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/presion_krita.py) expects PyQt6, exposed `Node.paintLine`, and a Basic-5 Size preset. Its 760 × 660 test requests 42 px maximum size, low 0,18, high 0,68, and a 0,13→0,94 ramp. These parameters are in the source but [the run failed](https://github.com/vsalesa/books/actions/runs/47627925116). Do not use it as a working production recipe or as proof of tablet input. No output was approved.

## GIMP

- **References:** [CLI-Anything GIMP skill](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-gimp/SKILL.md) for the wrapper; official [input device settings](https://docs.gimp.org/3.0/es/gimp-prefs-input-devices.html) and [paint dynamics](https://docs.gimp.org/3.0/en/gimp-tool-dynamics.html) for tablet behavior. The verified source below runs directly through GIMP 3 / Python-Fu, not through the wrapper.
- **Physical stylus:** enable the pen in Input Devices for the installed version. Duplicate an editable paint dynamics preset. Map **Pressure → Size** with a linear curve. Start with a round brush, 42 px, 100% opacity, 55% hardness, and a fixed dark color. Disable competing inputs. Draw low, high and ramp strokes on the same path, then repeat with dynamics off. Emulated path dynamics do not prove physical pen pressure. Do not adjust brush size between strokes or claim calibration without checking input and image.
- **Verified native brush, digitally varied size:** [pincel_gimp.py](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/pincel_gimp.py), [PNG](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.png), [editable XCF](../../../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.xcf), [successful historical run](https://github.com/vsalesa/books/actions/runs/47627133851). GIMP 3 on Debian 13 with Python-Fu and Xvfb. The 820 × 1000 study uses seed 107, 2.462 strokes and five layers. The stroke helper sets diameter in pixels, opacity on a 0–100 scale, and normalized hardness: **2 px / 70% / 0,55** by default; the first washes use **37–103 px / 2–7% / 0,20**. Dynamics are disabled; the native engine renders the marks but no stylus pressure was demonstrated. A repeat on the currently available runtime was blocked by the lack of a display or Xvfb; historical output remains the evidence. The `stroke` helper divides hardness by 100. Vary only the setting relevant to the defect. The script calls `Gimp.paintbrush_default` with dynamics disabled. The historical test produced and verified the files.

```bash
# From a writable copy of the experiment folder, with GIMP 3 + Python-Fu
export ARTE_OUT="$PWD"
export GIMP3_DIRECTORY="$(mktemp -d)"
xvfb-run -a gimp --new-instance --no-interface \
  --batch-interpreter=python-fu-eval \
  -b 'exec(open("pincel_gimp.py",encoding="utf-8").read())' --quit
test -s PINCEL_GIMP_C08.xcf && test -s PINCEL_GIMP_C08.png
```

## Historical script measurements and settings

Saved examples are available for practice but excluded from the test without examples:

| Code | Values in the source | What to verify |
|---|---|---|
| [Bowl · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`) | 1320 × 646, S=3, NumPy seed 13344, 26° projection for this body. | Volume before grain; separate shadow and object. Do not reuse the 26° by default. |
| [Cord · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`) | 1320 × 646, S=3, seeds 1391 and 631; point-defined path, three strands. | Alternating occlusion and fibers along the axis. The roughly 10 px body in this study is not a general measurement. |
| [Foot · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`) | Local work 450 × 460, S=3, RGBA layers in a 1320 × 646 frame with local origin (870,0); seeds 863 and 13793 plus the [layer continuity state](../../../../common/ejemplos/cuenco/documentacion/datos/pie_semilla_capas.txt). | Change one area without altering leather or sole. The current object PNG **does not** include a separate ground shadow. |

## Reproducible recipes from the initial stage

### Verified recipes that can be rerun

Work in a writable folder outside the manuscript. Copy the script from GitHub with any support files it specifies. The Python scripts use NumPy and Pillow; the cord additionally uses SciPy. They do not require input images.

```bash
python pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py
python pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py
python estudio_pie.py
```

- **Bowl:** [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`), [view](../../../../common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_ESTUDIO.jpg), [object · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_CAPA_1320x646.png`), and [shadow · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/imagenes/CUENCO_VOLCADO_SOMBRA_1320x646.png`). Project the body and wooden foot first, then layer broken strokes that follow the material. Separate the shadow so contact can move without contaminating the drawing.
- **Cord:** [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`), [view · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_ESTUDIO.jpg`), [fibers · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_CAPA_1320x646.png`), and [shadow · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/imagenes/CORDEL_SOMBRA_1320x646.png`). The curve sets the axis. Three strands rotate around it, with their overlaps chosen explicitly. Fibers follow the twist; some splay at the ends. Vary density and spacing rather than hatching a smooth tube. A thickness of around 10 px is provisional for this trial, not universal.
- **Foot:** [source · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`), [seed for the unchanged layers](../../../../common/ejemplos/cuenco/documentacion/datos/pie_semilla_capas.txt), [view · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/correas/conjunto/recorrido-y-forma/imagenes/PIE_SANDALIA_ESTUDIO.jpg`), and [layer · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/pie/conjunto/encaje/imagenes/PIE_CAPA_1320x646.png`). Load the seed from the same directory as the script so the sole, straps, and seams do not regenerate when the toes change. The drawing must read without more contrast across all the skin. To verify a local touch-up, compare matching RGBA PNG frame and position; the difference box must remain inside the declared area.
- **Jug:** [source](../../../../common/ejemplos/jarra/estudio_jarra.py) and [editable file](../../../../common/ejemplos/jarra/ESCUELA_DIBUJO_JARRA.ora). Clay trial: short wheel marks, pores, inner reflection on the handle, and shadow at each joint. Do not reuse wood grain for clay.
- **Krita and GIMP caveats.** Layer editing and export were verified, as was an isolated drawing using a native GIMP brush. Identical exports do not establish stylistic fidelity. Krita's native pressure test was not validated; do not count it as a mastered technique. Do not rerun Actions from this practice or require a large download before drawing. The verified local workflow lets practice continue while another method is blocked.

## Glaze trial summary

**Current test prepared from observations:** [The Met's wool textile 90.5.159](https://www.metmuseum.org/art/collection/search/443645) shows weave direction and irregular spacing near wear, not the fold’s shape or lighting and not period proof. The project reference defines the ridge/valley; the external photo only informs the material reading. Compare a broad glaze plus one selective shadow pass under the sole while holding shape, weave, contact shadow and other objects fixed. Inspect with and without the glaze; do not publish reference pixels as part of the drawing. Track status and metrics in the Spanish practice case.

**Trial outcome:** the broad glaze made the fold turn clearer without painting over the weave or adding white. A first, broad selective shadow looked like a dark patch; narrowing it to the valley improved the shape in the crop, with little gain at output scale. Study only; the working montage is unchanged. [Comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_VELADURA_COMPARATIVA.jpg`).

## Applying the pre-painting plan to the case

<a name="aplicación-antes-de-pintar--cresta-alta-detrás-del-cuenco"></a>

## Before painting · high ridge behind the bowl

**Observation:** the upper area (original, x445–1100 / y85–330 of the 1820 × 864 canvas) shows a ridge that narrows as it rises, with different value transitions on two planes. The silhouette in our study reads as a peak, but the center of the cloth is too uniform: its values do not lead to the tip. Do not mistake the background edge for the inner ridge. Do not keep substituting grain for the turn.

| Risk | What to bring in and why | Check |
|---|---|---|
| Tip without relief | [Volume without lines](../../../skills/copiar-por-observacion/SKILL.md#check-volume-without-linework): build a broad face, a midtone, and a receding face. | Two faces are recognizable on the tip in a reduced image with no guides, before adding grain or lines. |
| Light ends in a halo or band | [Wash and glazing](../../../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md#2-wash-glaze-and-edges--for-luminous-volume): reserve the light at the tip and gradually vary width, value, and falloff with the turn; lose edges the form does not justify. | Same profile: uniform light is the control; tapering the light must improve readability without painting a white stripe. |
| Cartoonish shadow or distracting texture | [Chiaroscuro and grain](../../../skills/copiar-por-observacion/SKILL.md#shrink-the-region-perspective-form-shadows-surface): retain current texture and darken with a local midtone, not a contour or depth-map effect. | Review next to the original at scene scale and 100 %. Revert if it only works on an amplified map. |

**Fixed:** silhouette, base color, weave, cord, bowl, foot, stones, gravel, and cast shadow. This is a value trial within one fold. The relief at other tips, new threads, and fringe are for a later stage. No stylus pressure or external simulator is applied. The guide does not make a form historically authentic or authorize copying pixels. Observation and plan are ready; this note does not yet establish a visual improvement.

## Planning template

Before painting, record: `brief/baseline · crop/anchor · visible risk · named local technique or source section/revision · why it fits · layer and order · one variable/settings · what stays fixed · crop and output-size acceptance checks · deliberately omitted/deferred methods`. Cover shape/perspective, light/shadow/support, and surface only where relevant. Load the targeted section, not all references. Return after each pass; record adopted, reverted, or open, and update the plan if the cause changes. For the upper fabric fold, work on tapering value transitions only: dark and light should describe its narrow peak at equal outline and unchanged weave. Keep the primary reference beside the work.

**Check from this pass:** [comparison without map · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/puntas-y-perfil/imagenes/MANTA_LUZ_PUNTA_COMPARATIVA.jpg`). The faces separate more clearly; this local trial neither resolves nor approves the blanket silhouette. See measurements and recipe in the [bowl case](CASO_CUENCO.md).

## Application · related folds around an object

[Prior plan and results: blanket center · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/revision/PLAN_PLIEGUES_CENTRO.md`). For related folds, plan a dominant ridge and supporting ridges/valleys, keep the outline and texture fixed in the tonal test, and avoid giving all peaks the same brightness or width. Compare the entire scene and matched crops, not an exaggerated difference map.

## Application · breaking up an overly periodic weave

[Observation and trial record beneath the sole · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/pie/suela/canto-y-capas/revision/PLAN_TRAMA_SUELA.md`). Limit the trial to the thread pattern; preserve broad lighting and silhouette. When reducing an overly regular pattern, replace it with coherent, interrupted directions rather than simply blurring it. Compare the thread grouping with the original at the same scale.

[Controlled tonal falloff trial · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/composicion/estudio-global/revision/PLAN_PENDIENTE_GRADIENTE.md`): distinguish value difference from transition distance; compare directly on the cloth with the same range and contour.

[Separating temperature from contrast in the bowl study · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/en/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/revision/PLAN_SEPIA_CUENCO.md`): do not infer grayscale from appearance. Measure paper, midtones, and wood in the source; convert to warm gray with a curve that preserves value, alpha, and layers.

## Sources for observing the practice

## Verified leads for future studies · checked 2026-12-06

| Question | Source and status | What can be studied · what does not transfer |
|---|---|---|
| Leather, sole, and strap system | [Pair of sandals, The Met, 36.3.235a,b](https://www.metmuseum.org/art/collection/search/548949). The record includes an image, download, and Public Domain marking. | Candidate for observing how a piece of leather makes up footwear and looks in a catalog view. Do not use the dimensions as Elian’s shoe size or as direct evidence of period footwear: the record dates it to ca. 1473–1458 BCE. |
| Distinguishing woven wool from mineral grain | [Textile Fragment, The Met, 90.5.159](https://www.metmuseum.org/art/collection/search/443645). Public Domain image; plain-weave wool, 4th–5th centuries. | Look for structural direction and thread scale. Do not adopt decoration, date, or photographic lighting as evidence for the novel’s period. For the drape, also look for fabric shown in perspective. |
| Embedded gravel and dirt | [Gravel road with gravel beaten into dirt, Mateusz Konieczny](https://commons.wikimedia.org/wiki/File:Gravel_road_with_gravel_beaten_into_dirt.jpg), published by the author under CC0. | Observe gravel clusters and particle-to-ground relationships; do not treat a modern road as the setting or transfer its pixels. |
| Useful rejection | [Sole of a Sandal, The Met, 90.5.38a](https://www.metmuseum.org/art/collection/search/443623). It has a description but no image. | Do not treat text as visual evidence of a junction or stitching. |

These are candidate references for the next observation, not materials used in the current illustration or historical proof that the book objects match those specimens.

## Earlier practical case summary

[Reference](../../../../../../ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png) · [rejected full recreation](../../../../common/ejemplos/cuenco/pruebas/cuenco/montaje-y-tono/imagenes/ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg). The bowl was accepted in isolation for volume/support; the braided rope is the director's strongest isolated element. The leg/foot is still open: verify slant and form, then independent calf/ankle shadows, foot/toes, and sandal joins before integration. Maintain a common 1320 × 646 frame. Check shoe width vs. bowl width, rope diameter vs. sole thickness, and visible gap. Remove superseded foot shadows and rework contact/occlusion before assembly.
[Bowl script · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuenco/boca-y-apoyo/scripts/estudio_cuenco_volcado.py`) (Pillow, NumPy; seed 13344, 26° study-specific projection) · [rope · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/cuerda/recorrido-y-nudo/scripts/estudio_cordel.py`) (also SciPy; seeds 1391/631) · [foot · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/estudio_pie.py`) (450 × 460 local, full 1320 × 646 at (870,0), seeds 863/13793, needs [layer seed file](../../../../common/ejemplos/cuenco/documentacion/datos/pie_semilla_capas.txt); isolated PNG does not contain a separate ground shadow). Run each by filename in a writable folder with prerequisites installed. This is not approved composition or a transfer result.

## Applying glaze to the case

## Planned microtrial · bowl blanket, observation complete

Project original: crop B, x1080–1740, y505–831 (1820 × 864), beside our composite. In the original the top light falls gently, the valley by the edge holds a shadow, and weave density changes with the turn; our composite shows overly regular alternating threads. Secondary reference: [wool fragment 90.5.159, Met](https://www.metmuseum.org/art/collection/search/443645), marked Public Domain on the record. The photograph shows two thread families and variable spacing near worn areas. The fragment is laid flat; it does **not** document the drape, the scene lighting, or the book’s period. The project original is the only source for the drape.

**Trial selected before painting:** only a crop beneath the sole. Use one broad glaze and one localized glaze for the valley shadow, reserving the ridge. Keep the existing threadwork, silhouette, contact shadows, gravel, and every object fixed. Compare before/gentle pass/selective pass at output size and as a crop. Criterion: the ridge and valley must separate without a dark stripe, loss of weave, or dirtying the light. Do not transfer pixels from either reference into the layers. If contrast improves but turns into a band, do not promote the pass.


**Microtrial result:** broad glazing separates the ridge from the valley without erasing the weave or requiring added white. The first selective glaze was too wide and left a dark patch. It was rejected and narrowed to the curve of the valley while protecting the ridge. The second version is cleaner, but the gain is small at reduced size and does not resolve the regularity of the weave. Saved as a trial, not approved or applied to the composite. [Original/before/glazes comparison · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_VELADURA_COMPARATIVA.jpg`).

## Worked visual sources in summary

**Worked leads, checked 2026-12-06:** [Met leather sandals](https://www.metmuseum.org/art/collection/search/548949) (image marked Public Domain; construction, not a contemporaneous design for this story); [Met plain-weave wool fragment](https://www.metmuseum.org/art/collection/search/443645) (image marked Public Domain; thread scale and direction, not evidence for the novel's precise period); [gravel embedded in dirt, Mateusz Konieczny](https://commons.wikimedia.org/wiki/File:Gravel_road_with_gravel_beaten_into_dirt.jpg) (author marked CC0; grouping/contact, not a historical location). Reject [this sole record](https://www.metmuseum.org/art/collection/search/443623) as visual evidence because it has no image. These leads have not been used in the current illustration.

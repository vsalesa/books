# Observational illustration manual

[Versión en español](../../../es/skills/copiar-por-observacion/MANUAL.md)

Use this to continue without a prior chat. Begin with [SKILL.md](SKILL.md). Only open scene-specific recipes from the optional example library when relevant.

## 1. What the school does and does not do

This is **progressive scaffolding**, not LLM training or automatic tracing. Preserve examples, reproducible techniques, decisions, comparisons and evidence-backed rules. If a criterion passes on one element, retain it at that scope. The director chooses the transfer scene and the support to remove. Repeating the same object or stating a convincing rule does not establish transfer.

- **Support 1:** a reference and guidance for form, scale and light. Useful when you cannot see why an arrangement works.
- **Support 2:** a technical rule with before/after. Useful when you recognize the problem but don't know how to address it.
- **Support 3:** a tool, script or example layer. Useful when executing the technique is still difficult.
- Remove only one support at a time. Passing with a support is not passing without it.
- If a technique's origin is unknown, describe its visible effect and test ways to reproduce it. Do not invent an author, brush or pressure setting.

## 2. How to observe before using the tool

Complete the [technique pull plan](PLAN_TECNICAS.md#template) alongside the observation sheet. Do not rely on recalling sections halfway through a layer. If a visual question has no answer, consult [finding and synthesizing references](REFERENCIAS_WEB.md) first.

The [close-observation start gate](SKILL.md#start-gate-finish-close-observation-before-painting) is mandatory, not a promise to look more closely later. Prepare the sheet, measurements and questions before drawing. For difficult proportion or placement, use the [observation grid](SKILL.md#observation-grid-and-zoom): locate the same cell in each image; subdivide only where detail warrants it; recheck neighbors; hide guides before export.

Follow [inspection crops and useful detail](SKILL.md#crop-the-reference-to-understand-detail). Keep a crop with context and a tighter one only if it answers a distinct question. Review perspective/relative size, form/overlap, form/contact/cast shadow, then material-specific roughness. Step back to context between passes. Do not close a shadow if the crop omits its receiving plane. A perfect isolated edge may be wrong in the pose or against its support.

1. **Output size.** Open the full reference to locate focus, action and non-competing areas. At thumbnail size, analyze light and shadow masses without detail tools.
2. **Relative scale.** Anchor one dominant measure. Compare proportions, gaps, thickness and overlaps of neighboring forms in the same perspective. Note ranges; pixel counts apply only to that canvas.

3. **Volume and contact.** Mark where forms touch, lift and pass behind. If the element floats in a thumbnail, better texture will not fix it. Establish one common light, distinguish tight contact from softer shadow and preserve the source's breathing room.
4. **Detail.** Observe material, changes of stroke over turns and firm/lost edges. Record a fact first (“this fiber disappears behind another”), then a hypothesis (“model three strands with overlaps”). The hypothesis is a way to reproduce the effect, not a claim about how the source was made.
5. **Convert the diagnosis into a runnable step.** Good: “Draw the toes from one forefoot; darken only where they pass below the leather; leave the sole unchanged.” Poor: “Improve anatomy and realism.” State a test before iterating.

## 3. Use the tools well

Use [tools, settings, color and diagnosis](HERRAMIENTAS_Y_CALIDAD.md) to choose a route, calibrate the brush, alter one variable and validate each drawing's risks.

| Need | Use | Verify |
|---|---|---|
| Size, spacing and silhouette | Fixed canvas, simple forms, boxes or thumbnail; no detail first. | No accidental invasion or relative-scale mismatch. |
| Reproducible piece without image-generator quota | Local script, paper and a transparent layer per contribution; construct form before detail. | Pinned source/dependencies, stable seed and opened outputs. Scripted width is not stylus pressure. |
| Manual edges, drawing or blending without losing work | Open OpenRaster in a layer editor such as Krita; apply an adjustment above the baseline, toggle and save editable plus JPEG/PNG. | Inspect with layer on/off; for pressure, test the same path with low, high and varied pressure before crediting it. |
| Integrate elements that passed alone | Same origin, resolution and light; actual depth order and masks at crossings. | No doubled support shadow; remove the previous shadow if silhouette changes. Do not spread one shadow over everything. |
| Verify whole and detail | Flat JPEG/PNG at target size and a native 100% crop; preserve transparent editable and code if used. | Composition reads at scale; texture does not become repetitive up close. |

### Workflow reproduction

Save actual dependencies, seeds, scope and commands. An integrated or matching file does not establish artistic quality. Export and pressure are separate tests. Before detail run the [line-free volume test](SKILL.md#check-volume-without-linework): hide interior lines, grain and cast shadow to review plane turns. Restore contact to test support, then only detail with a purpose.

### Leg, foot and sandal finish

| Pass | Isolated intervention | What the reviewer must be able to point out |
|---|---|---|
| A · Axes and support | On a disposable guide, join calf center, ankle and heel; mark forefoot direction and the sole plane. Compare angles in the same frame. | Leg continues into ankle without an artificial kink or pinch; heel, instep and toes belong to one foreshortened foot. Read first in silhouette. |
| B · Leg form shadow | Separate the halftone around the calf, the turn into the shin and the ankle-bone turns. Test grayscale first; soften the turn, sharpening only for occlusion or a genuine plane. Protect the contour. | Toggling changes volume, not pose. The shadow agrees with common light and is neither pasted-on line nor whole-leg blackening. Check the plane turn just before the ankle. |
| C · Foot form shadow | Model instep, heel and toes under the same light. Separate skin volume from the short shadows caused by straps. | The foot is not flat, the shade doesn't split toes into five pieces, and foot and leg remain distinct. |
| D · Toes | Start with one forefoot mass. Check visible phalanx overlap, apparent dimensions, folds and nail direction; lose selected edges. | No cloned digits, identical dark grooves, stuck-on nail plates or outlines of hidden parts. |
| E · Sandal joins | Follow each strap to its attachment. Solve top/bottom crossing, insertion into the sole and thickness before stitches, rim light and contact on separate layers. | No strap ends in air or dissolves into skin. Crossings have order; leather retains volume without an all-around dark outline. |
| F · Ground contact | Rebuild tight support shadows on a separate layer and distinguish softer cast shadow. Invalidate previous shadow if posture changed. | No bright band below support or doubled shadow. Edges soften away from immediate contact as the lighting requires. |

#### Toes: resolve form before nails

1. **Detail-free map:** draw one forefoot mass; mark each visible root and axis. Avoid five ovals or an equal/universally decreasing size rule; compare projected dimensions.
2. **Occlusion and articulation:** draw back toes before front toes. Vary width, exposed length, rotation and end shapes. Separations read where toes actually split, narrow toward the roots, and may disappear beneath the leather. Do not blacken entire seams.
3. **Anatomical detail:** place each nail in the phalanx plane, not as a centered plate. Integrate the base, suggest a visible rim and vary exposure with foreshortening. Draw folds only when they explain visible joints. Add contact to weight-bearing parts, not the same dark patch below every tip.
4. **Test and stop:** hide nails, folds and grain: the toes still share one root. Show them at 100%: visible planes, overlaps and real details read. At output size reject five beads or one shapeless band. Compare the changed region and the previous whole. Remove marks that add no anatomical, material or depth information.

Each pass: save before/after in matching framing and scale, toggle the layer, inspect 100% and output size. Never compensate for an ankle-only error by darkening the whole foot. In code freeze framing and seed of unchanged layers; compare RGBA, declare the intended area, and accept only predeclared antialiasing outside it. A moved axis invalidates its shadows, anchors and support. Save editable, flat preview and decision. The checklist is a procedure, not proof.

## 4. Iteration and acceptance

| Level | Compare | Typical failure | Correction |
|---|---|---|---|
| Layer | On/off and previous layer. | Better edge but entire element too contrasted. | Narrow the adjustment, freeze other layers and check RGBA difference. |
| Element | All layers together in crops and at use size. | Repeated marks, interchangeable materials, floating objects. | Return to causal anatomy/light, strand overlap, support or grain. |
| Composition | Unannotated thumbnail and contextual close-up. | Isolated success loses proportion or inherits old placement halo. | Align origins, measure relationships and remove old shadows before retexturing. |
| Exam | Different scene selected by director, one support removed. | Same image again or it only works by repeating supplied code/source. | Don't claim transfer; restore the smallest missing support and retest. |

Save preview, editable or layers, code and dependencies, authorized reference link, actual state and untouched artwork. Use the same paths for iterations; Git tracks prior versions. Retain an imperfect improvement as a trial, not a validated rule. Record the director's exact approval scope: layer, element, composition or exam.

## 5. Handoff to a different agent

This continues **an open study**. For unseen work without history, use the [transfer brief and rubric](PRUEBA_TRANSFERENCIA.md) instead. A handoff with case files is not transfer. The field names below stay aligned with the Spanish edition for cross-language handoff.

```yaml
referencia: pinned path or link
propósito: exercise | transfer
marco: [width, height, anchor unit, origin, view, light direction]
hipótesis: intended effect without asserting the original process
pieza: one object and one variable for this pass
congelado: other parts and layers that remain fixed
paso_previo: identifier and actual state
comparación:
  antes: path or commit
  después: path or commit
  zona_al_100: coordinates or description
  en_miniatura: reading criterion
  resultado: improvement | regression | unchanged | unverified
estado: attempt | accepted at stated scope | transferred
regla_si_pasa: testable instruction and limits
qué_sigue: one next useful change
```

### Antipatterns

- More strokes do not guarantee better anatomy, material or composition.
- A layer graph or technically successful export is not drawing learning.
- Regular modular grain at large scale may look stamped downscaled; vary lengths and orientation according to volume.
- Toes look like beads with identical shapes, highlights and edges; vary visible nail exposure and the shadow where the toe meets the sole.
- Do not assemble merely because PNGs exist. Accept thumbnail placement first, adjust contact and depth second. A simultaneous scale and light change cannot show which one improved the outcome.

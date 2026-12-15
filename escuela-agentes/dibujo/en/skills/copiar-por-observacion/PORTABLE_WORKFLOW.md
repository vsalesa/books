# Portable execution workflow

[Versión en español](../../../es/skills/copiar-por-observacion/PORTABLE_WORKFLOW.md)

<a id="en"></a>


Run the [unassisted review](REVISION_AUTONOMA.md#protocol) on every assignment: inventory visible relationships, freeze the initial diagnosis before feedback and return evidence. Load a [bounded context packet](GESTION_CONTEXTO.md#work-packet) and carry forward the [whole-scene register](CONTROL_COBERTURA.md#carry-unresolved-items-forward), even when editing only one region.

**0 · Verify actual capabilities.** Open a reference, make a small sample with an authorized tool, export it and reopen it. See [Krita/GIMP](EDITORES_Y_PRESION.md) or [drawing by script, settings and diagnosis](HERRAMIENTAS_Y_CALIDAD.md). Generating a picture is not the same as editing one area of that same picture. A text-only platform delivers an analysis, not a painting. Give another agent the whole folder at one commit: if its installer only discovers SKILL.md, install the entry from the tree for the working language. If it cannot follow links, provide the entire folder. No particular editor or paid service is assumed.

**1 · Open the routes that apply before the first mark.**

| Task or symptom | Open | What must exist before painting |
|---|---|---|
| Any scene | [Observation](subskills/observacion/SKILL.md), [technique plan](PLAN_TECNICAS.md#template), [rubric](RUBRICA_CORRESPONDENCIA_VISUAL.md), [coverage](CONTROL_COBERTURA.md) | Frame, camera, light, anchors and inventory of regions including background and supports. One test per critical risk. |
| New scene or insufficient reference | [Object self-description](subskills/observacion/AUTODESCRIPCION.md), [reference search and synthesis](REFERENCIAS_WEB.md) | Find authorized overviews for shape and close-ups for material if needed. Assign one purpose to each source. If search is unavailable, use supplied sources and report uncertainties. |
| Shape, overlaps or artificial geometry | [Sketch and overlay](BOCETO_Y_SUPERPOSICION.md), [rules by symptom](REGLAS_TRANSFERIBLES.md) | Filled silhouette, two or more fixed anchors, support and occlusion order. Identify both justified irregularities and genuinely regular forms. |
| Flat lighting, shadows or gradients | [Tonal diagnosis](RUBRICA_CORRESPONDENCIA_VISUAL.md#light-and-values--22-points), [painting techniques](TECNICAS_PICTORICAS.md) | Value masses and contact map. Three profiles for the difficult transition: start/end, value jump, width, slope and variation across the sides. Separate global contrast from shadow extent, darkness and edge. |
| Fabric, tablecloth, mat or clothing | [Cloth method](MATERIAL_TELA.md), [cloth profile](RUBRICA_CORRESPONDENCIA_VISUAL.md#material-variant-for-cloth) | Map of forces and supports; ridge, valley and fade of each dominant fold. Test weave off, even when cloth is secondary. |
| Uncertain texture or material | [Texture identification](IDENTIFICAR_TEXTURAS.md) | Face, turn and edge of the unblended reference. Two falsifiable hypotheses; report structure and finish independently of the name of the material. |
| Coarse fibers, cordage or frayed edges | [Weave, bundles and frayed edges](MATERIAL_TELA.md#coarse-fibres-cordage-and-frayed-edges) | Compare two material hypotheses in face, turn and edge crops. Identify the construction before choosing texture. |
| Materials, color and realism | [Family profiles](RUBRICA_CORRESPONDENCIA_VISUAL.md#13-object-family-profiles), [realism](RUBRICA_CORRESPONDENCIA_VISUAL.md#cross-cutting-realism-profile), [fine detail and setting](BUCLE_REVISION_VISUAL.md#verifiable-micro-detail-and-complementary-references) | Local color and mixing, temperature, finish, bounced color from nearby objects, roughness and wear. Distinguish stain, relief and reflection. Matte metal can still give softly edged colored reflections. |
| Test with another agent | [Transfer test](PRUEBA_TRANSFERENCIA.md) | Commit, sources, tools and limits; no prior chat or practice assets unless the run is explicitly labeled assisted. |

Before painting, fill in [rule use and gap analysis](PLAN_TECNICAS.md#rule-extraction-and-gap-analysis): extracted, rejected or pending rule, test and first blocking gap. At the end update the record with evidence.

**2 · Paint and stop unproductive loops.**

1. Follow the [review loop](BUCLE_REVISION_VISUAL.md#english-summary). One record per feature: **object/part · source/crop and anchors · defect · observed cause or hypothesis · layer/settings · frozen variables · ID and nominal/effective weight or pending · crop and output-size test · decision and next action**.
2. **One complete area per candidate.** Use [integrated reconstruction by area](BUCLE_REVISION_VISUAL.md#integrated-reconstruction-by-area): move from whole to detail and back, widening the frame if it hides a relationship. Fit, shadows and supports, gradients, color, material and microdetail may live on different layers but are tested together in one version. Preserve what works; do not defer a critical cue to another round.
3. **If the same criterion fails again, change the mechanism.** Changing only the percentage of noise or contrast does not test another cause. Keep one control per region. Example: for flat leather, model the edge and join first; in ceramics, test the reflection's width and edge before adding patina.
4. If the views match, compare side by side and in a diagnostic 50% overlay anchored outside the edited area, without warping the source. In new art compare the trait with its assigned source, not the entire frame. Do not copy pixels. Review native crop, whole object, output size and a thumbnail with guides off. A feature that must read in the final picture does not pass if it is only visible enlarged.

**3 · Record and deliver.** Before closing each checkbox, run the [multilevel quality test for each change](BUCLE_REVISION_VISUAL.md#multilevel-quality-test-for-each-change) and fill the [closure record](CONTROL_COBERTURA.md#per-change-closure-record). Create and update the [per-review checklist](CONTROL_COBERTURA.md#checklist-for-each-review); keep the total open while any applicable check remains unresolved. Complete the [template](../../../common/herramientas/observacion/COBERTURA_PLANTILLA.json) and run the [coverage validator](../../../common/herramientas/observacion/verificar_cobertura.py) if Python is available; otherwise check the same fields manually. Coverage is not quality. Deliver the reopened export, editable or recipe, comparison and limitations. Record learning as **symptom → cause → action → test → limits → evidence** and link it from the route that needs it. Case assets and dashboards do not go into the skill. Store each study under its case at pruebas/element/subpart/, with an extra series folder if it grows. Separate scripts/, imagenes/ and revision/. Use descriptive illustration and script names; filenames do not replace folders. A hypothesis is not a transferred rule until it works on a new scene.

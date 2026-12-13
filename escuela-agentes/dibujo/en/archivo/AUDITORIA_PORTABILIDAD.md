# Drawing skill portability audit · 13 December 2026

[Cross-checking lessons from chat against repository guides](#drawing-lessons-from-chat-to-the-repository).

**Audited baseline:** commit 476e484b642a7ff64254e64d271b7dfbdb2c8d81, 25 original package files. **Trigger:** Víctor reported that a still life made with Muse fell short and that the agent did not use some routes. No Muse trace was provided; this report distinguishes repository findings from causes not yet demonstrated on that platform.

| Before | Change and verification |
|---|---|
| The local files existed, but several critical routes were implicit, buried or one language away. A valid link is not the same thing as an instruction that triggers it. | Both entry points now link in their first block to the [executable workflow](../skills/copiar-por-observacion/PORTABLE_WORKFLOW.md): capability → observation → route by symptom/material → correction → evidence. Local package link destinations and anchors were checked. |
| Cloth was reachable through the Spanish painting techniques guide; the English section essentially gave a summary and pointed to the rubric. | A direct route from both entry points and an English procedure for forces, folds, profiles and weave that deforms with the volume. |
| The self-description listed material features without requiring an alternative that could disprove the first label. A wrong assumption could survive many comparisons. | [Texture identification](../skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md) is linked from new-composition and review routes. Inspect face, turn and edge separately, use two falsifiable explanations, and distinguish observed traits from finish and likely identity. Coarse-fiber techniques stay under cloth; case-specific diagnoses do not enter the skill. |
| Both entry points mixed reference guides and execution. It was not obvious what an agent unable to edit or follow links should do. | Start with a real tool trial, pin the complete package to a commit and state what can be delivered given actual capabilities. The transfer test includes an equivalent English prompt and distinguishes missing routing, missing tools, missing criteria and failure in application. No untested commands were added and pressure support is not claimed. |
| The template and validator were hard to find from the process. A whole-scene field containing only spaces passed the documentary check. | Route to both template and validator. Tests: a complete valid record passes; a blank whole-scene field, a support region without a row, and empty evidence are rejected. Image review remains separate. |
| Changing the intensity of a failing technique could yield many near-identical iterations. | Stop after two comparable trials with the same defect, change cause/mechanism or region, and save a control. The rule does not mistake equivalent crops, versions or gradients for independent evidence. |

| Reading or mentioning a page could be mistaken for applying its knowledge. Contributions from the user, outside references and the skill itself also got mixed together. | The [technique plan](../skills/copiar-por-observacion/PLAN_TECNICAS.md#rule-extraction-and-gap-analysis) records the rule that changed the decision, what was rejected and why, the evidence, and the first gap: routing, knowledge/evidence, tool or execution. Linked before the first stroke in both languages. |

**Validation for this revision:** ES/EN entry routes, local package links/anchors, and positive and negative coverage cases. Rubric unchanged: 185 unique primary IDs, 100 points. External platforms were not tested, and no unobserved cause is attributed to Muse.

**Test still needed:** repeat the same brief and references in a fresh Muse session if it can inspect and produce art, with no preceding conversation or old examples. Provide the full package. Before the first stroke, it should show the routes opened for 1) objects, 2) cloth and setting, 3) light and shade, and 4) texture/material. Then compare the images blind, and only afterward inspect the agent's sheet. If it cannot open routes or inspect the result, record that limitation; do not call it an artistic pass or proven transfer.

## Second pass: unassisted detection

The previous check verified one row per region, but a row could combine a surface, two edges, two seams and reflections without checking each relationship separately. [Unassisted visual review](../skills/copiar-por-observacion/REVISION_AUTONOMA.md) was added: dated diagnosis before feedback, relationship inventory, separate review of shape, light and material, and a test in a new scene with a withheld defect list. Visual quality, autonomy and technical capability are distinct. The optional record check cannot tell whether detection really happened or whether the agent paints well; the external visual test has not yet been run.

## Language parity

Spanish and English skill routes were compared. English sheets that previously supplied only summaries were expanded, including the observation sequence, review stages, painting techniques, tools, validation and transfer. The Spanish entry incorporates useful checks formerly available only in English. Both keep access to the operating workflow and mandatory per-review checklist.

The [English rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) retains all 185 criteria and 100 base points, cloth and ceramic variants, formulas, thresholds and examples. The [weight and ID check](../../common/herramientas/observacion/verificar_paridad_rubrica.py) checks mechanical synchrony, not translation quality or artistic success. Future rule changes must update both editions in the same commit.

## Language parity and duplicate control

### Initial review

Inventory from commit [`bdffab0b`](https://github.com/vsalesa/books/tree/bdffab0bc580aed62ab3897a292746198bfea781/escuela-agentes/dibujo). Filenames do not prove content parity. The skill has **22 source documents and seven EN equivalents as separate files** at this point. The other fifteen may contain English from parallel sections to summaries; that does not count as a complete translation.

| Source document | English edition at the outset |
|---|---|
| [`BOCETO_Y_SUPERPOSICION.md`](../skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | No separate EN file; review and complete |
| [`BUCLE_REVISION_VISUAL.md`](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | No separate EN file; review and complete |
| [`CONTROL_COBERTURA.md`](../skills/copiar-por-observacion/CONTROL_COBERTURA.md) | No separate EN file; review and complete |
| [`EDITORES_Y_PRESION.md`](../skills/copiar-por-observacion/EDITORES_Y_PRESION.md) | [Exists](../skills/copiar-por-observacion/EDITORES_Y_PRESION.md); review content |
| [`GESTION_CONTEXTO.md`](../skills/copiar-por-observacion/GESTION_CONTEXTO.md) | No separate EN file; review and complete |
| [`HERRAMIENTAS_Y_CALIDAD.md`](../skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md) | [Exists](../skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md); review content |
| [`IDENTIFICAR_TEXTURAS.md`](../skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md) | No separate EN file; review and complete |
| [`MANUAL.md`](../skills/copiar-por-observacion/MANUAL.md) | [Exists](../skills/copiar-por-observacion/MANUAL.md); review content |
| [`MATERIAL_TELA.md`](../skills/copiar-por-observacion/MATERIAL_TELA.md) | No separate EN file; review and complete |
| [`PLAN_TECNICAS.md`](../skills/copiar-por-observacion/PLAN_TECNICAS.md) | No separate EN file; review and complete |
| [`PORTABLE_WORKFLOW.md`](../skills/copiar-por-observacion/PORTABLE_WORKFLOW.md) | No separate EN file; review and complete |
| [`PRUEBA_TRANSFERENCIA.md`](../skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md) | No separate EN file; review and complete |
| [`REFERENCIAS_WEB.md`](../skills/copiar-por-observacion/REFERENCIAS_WEB.md) | [Exists](../skills/copiar-por-observacion/REFERENCIAS_WEB.md); review content |
| [`REGLAS_TRANSFERIBLES.md`](../skills/copiar-por-observacion/REGLAS_TRANSFERIBLES.md) | No separate EN file; review and complete |
| [`REVISION_AUTONOMA.md`](../skills/copiar-por-observacion/REVISION_AUTONOMA.md) | No separate EN file; review and complete |
| [`RUBRICA_CORRESPONDENCIA_VISUAL.md`](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) | [Exists](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md); review content |
| [`RUBRICA_LUCES_SOMBRAS_GRADIENTES.md`](../skills/copiar-por-observacion/RUBRICA_LUCES_SOMBRAS_GRADIENTES.md) | No separate EN file; review and complete |
| [`SKILL.md`](../skills/copiar-por-observacion/SKILL.md) | [Exists](../skills/copiar-por-observacion/SKILL.md); review content |
| [`SKILLS_PINTURA_EXTERNAS.md`](../skills/copiar-por-observacion/SKILLS_PINTURA_EXTERNAS.md) | No separate EN file; review and complete |
| [`TECNICAS_PICTORICAS.md`](../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md) | [Exists](../skills/copiar-por-observacion/TECNICAS_PICTORICAS.md); review content |
| [`subskills/observacion/AUTODESCRIPCION.md`](../skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md) | No separate EN file; review and complete |
| [`subskills/observacion/SKILL.md`](../skills/copiar-por-observacion/subskills/observacion/SKILL.md) | No separate EN file; review and complete |

### Structure and verification

- [Spanish wiki](../wiki/INDEX.md) and [English wiki](../wiki/INDEX.md): the same three routes, one complete edition per language. Legacy navigation links open a language selector.
- The skill lives in `es/skills/copiar-por-observacion/` and `en/skills/copiar-por-observacion/`, with identical internal paths, including subskills. Read the guide through the chosen language route. Old paths provide compatibility; search resolves their equivalent sources in the new trees.
- Maintain one copy of executable scripts and images. Documentation and usage references must exist in both languages. Evidence records are linked sources, not separate copies that could diverge.
- For each pair, verify titles and sections, rules, exceptions, examples, references, commands, metrics/IDs/weights, tests and limitations. Equal length, paragraph counts and filenames are not sufficient.
- Change both translations in the same commit. Check links/anchors in both trees and confirm retrieval in both languages returns enough to make the same decision. Label any link to historical evidence in the other language.

### Migration result

- **22 pairs in the skill**, including both Observation pages.
- **3 wiki pairs** and **5 pairs of entry, organization and search guides**.
- Each edition retains its own navigation. Old guide addresses point to the matching language, not a third edition. The coverage, pressure and parity scripts remain shared.
- Validation checked the structure and links in both languages, the 185 base IDs/weights and both 13-criterion profiles, and that search resolves a new route without indexing the old copy. This does not certify Krita/GIMP execution or autonomous learning.
- This scope covers **reusable knowledge**. Individual exercise history, boards and original tests remain linked in their case folders without duplicating scores or current status.


Consolidate reusable content in each topic's canonical guide before creating another. Audits record evidence, scope and decisions; they are not second guides. Add batch notes to the existing record or board and use Git for variant history.

**Consolidate by topic:** review by layer, element and composition belongs in the review loop. The skill entry triggers that step without copying its procedure. The coverage check and command have one home in the coverage guide. Rubric, technique, case status and wiki synthesis serve different purposes; an old link does not create a second active rule.

## Drawing lessons: from chat to the repository

**Cutoff: 13 December 2026. Scope: Drawing School, bowl exercise and still lifes.** Criteria that guided the trials were checked against guides and examples another agent can open on GitHub. This is not an artistic exam or a review of conversations outside the school. The [portability audit](#drawing-skill-portability-audit--13-december-2026) reviews routes and languages; this matrix checks whether each lesson is written down, remains in just one case, or still needs testing.

| Lesson | GitHub location | Verdict |
| --- | --- | --- |
| Analyze before the first stroke, describe the object and look for the missing view | [Object observation](../skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md), [references](../skills/copiar-por-observacion/REFERENCIAS_WEB.md) | **Captured.** Distinguishes observed, inferred, uncertain and hidden. |
| Break down by region and microform; return to the whole; use a grid appropriate to the view | [Breakdown and review loop](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md), [entry](../skills/copiar-por-observacion/SKILL.md) | **Captured.** Passing a crop does not count as passing the scene. |
| Overlay at 50% after drawing; use anchors, uniform scale and an isolated view | [Sketch and overlay](../skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | **Captured.** The exact opacity is a diagnostic control, not a tracing method. |
| Iterate construction, then shadows, then gradients; switch mechanism when there is no improvement | [Executable workflow](../skills/copiar-por-observacion/PORTABLE_WORKFLOW.md) | **Captured.** Changing noise or intensity with the same baseline is not a new hypothesis. |
| Toe by toe: projected length and thickness, nails, phalanges, curvature and side shadow | [Manual](../skills/copiar-por-observacion/MANUAL.md), [sketch](../skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md) | **Captured.** Separate geometry from lighting that can make a toe appear wider. |
| If the geometry looks like a symbol, separate causes and retain broad curves with justified variation | [Rules by symptom](../skills/copiar-por-observacion/REGLAS_TRANSFERIBLES.md) | **Captured.** Vary with weight, growth, wear and compression; do not add waves by default. |
| Form lighting, support and cast shadow; width, slope, value, start/end and branching in gradients | [Lighting rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md#light-and-values--22-points) | **Captured.** Retains checks and weights; neither contrast nor falloff rate alone is a measure of height. |
| Leather, thread and edge have different highlights; loose fibers cannot decide leather versus textile | [Identify textures](../skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md#mixed-materials-on-one-part) | **Gap closed in the guide.** The substrate, join and added element are explicitly separated, with a test to rule out one reading. The finish in the example still needs to pass. |
| Visible straps: measure each piece, continuity, thickness, crossing and occlusion without doubling the strap | [Flexible-parts rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md#repeated-or-crossing-flexible-parts) | **Captured.** A2, 452 and 365 are case controls, not templates for other straps. |
| Check unedited areas as well: do not lose the other straps or the rest of the scene | [Carry unresolved items forward](../skills/copiar-por-observacion/CONTROL_COBERTURA.md#carry-unresolved-items-forward) and [strap checks](../ejemplos/cuenco/pruebas/pie/correas/conjunto/revision/CONTROL_CORREAS.md) | **Gap closed in the guide.** Focus changes; inventory does not shrink. Unobserved regions do not change score. |
| Hard graphite with tiny paper reserves; separate paper grain, material grain and wear | [Microdetail and setting](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | **Captured.** Leave paper visible for lights instead of adding white dots on top. |
| Blanket: origin, ridge, valley, drape, weave following the turn, and clustered fringe | [Cloth method](../skills/copiar-por-observacion/MATERIAL_TELA.md) | **Captured.** Volume must pass without weave before checking the threads. |
| Rounded but faceted rock, broken highlights and non-blurred roughness; gravel clustered with points of contact | [Rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), [visual loop](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | **Captured.** The exact shape of a branching highlight remains in the example. |
| Organic fruit, stem cavities, satin porous skin, stem position and scale | [Self-description](../skills/copiar-por-observacion/subskills/observacion/AUTODESCRIPCION.md), [microdetail](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md#verifiable-micro-detail-and-complementary-references) | **Captured.** Exact lemon/apple geometry and palette stay in their still life. |
| Setting, table, cloth and wall; diffuse color bounce in matte metal and glaze distinct from ceramic body | [Material and color rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), [setting](../skills/copiar-por-observacion/BUCLE_REVISION_VISUAL.md) | **Captured.** Metal variation does not mean random blotches; reflection depends on a source, patina does not. |
| Extract what is useful from sources and techniques without assuming access, payment or editor capability | [Tools](../skills/copiar-por-observacion/HERRAMIENTAS_Y_CALIDAD.md), [sources](../skills/copiar-por-observacion/SKILLS_PINTURA_EXTERNAS.md), [pressure](../skills/copiar-por-observacion/EDITORES_Y_PRESION.md) | **Captured; capability still needs checking by environment.** Pressure, editing and artistic quality are verified separately. |
| Weights, microcriteria, intermediate scores without invented evidence, and an ID for each correction | [Spanish rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md), [English rubric](../skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md) | **Captured.** Do not count a cause twice, or turn an unmeasured value into a score. |
| Detect flaws without the user pointing them out, and separate diagnosis, execution and capability | [Unassisted review](../skills/copiar-por-observacion/REVISION_AUTONOMA.md) and [transfer test](../skills/copiar-por-observacion/PRUEBA_TRANSFERENCIA.md) | **Protocol written; verification pending.** The already discussed strap case cannot prove unassisted detection. A visual test in an unseen scene with another agent is still needed. |
| Delivery, historical updates, minimum count before sharing, and no master overwrite | [School rules](../AGENTS.md), [latest version](../ejemplos/cuenco/pruebas/pie/correas/a/ULTIMA_VERSION.md) | **Deliberately separate.** The paths, delivery counts and approvals for this example are not universal drawing skills. |
| Bounded context, what is summarized and what is only reopened when necessary | [Context management](../skills/copiar-por-observacion/GESTION_CONTEXTO.md) and [batch packet](../ejemplos/cuenco/documentacion/CONTEXTO_DE_TANDA.md) | **Gap closed in documentation.** The packet should make it possible to resume from the repo; that still needs checking in fresh sessions. |

**Conclusion:** the documentary cross-check is complete for this school's workstreams. Today's changes close gaps in carrying unresolved items forward, separating mixed materials and selecting context. They do not prove another agent can paint well or that still-open parts have improved. The next test is visual and unassisted, not a repeat of the same scene.

**Examples:** all 41 Markdown files from the four cases have full pairs with identical relative paths in the language trees. The shared folder holds images, editable files, graphics and scripts, not a third edition of the texts.

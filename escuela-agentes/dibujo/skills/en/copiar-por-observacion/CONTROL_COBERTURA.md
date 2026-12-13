# Visual coverage gate

[Versión en español](../../es/copiar-por-observacion/CONTROL_COBERTURA.md)

1. **Before editing:** walk the whole scene, inventory visible regions and break each material into parts with distinct behavior: for fabric, inspect each face of the major fold, compressed area and edge; for wood, inspect body, rim and neck when visible. Include background, supporting surfaces and secondary objects. Do not use a single “blanket” row if it has a top face, a valley and a lower strip.
2. **After each attempt:** compare the original and the current version at scene scale and with equal-width crops for each region. Write crop, material and direction, illumination/contact, evidence, verdict and next action. Report unresolved areas even when the user has not mentioned them. If a region needs no change, record `preservar` with a reason; if it is outside this iteration, record `fuera_de_alcance` with a reason, not “resolved.”
3. **Automatic gate:** run `python verificar_cobertura.py COBERTURA_PLANTILLA.json` from the directory of the shared validator with a filled-in copy of the template for the task. If a region or required field is missing, do not declare the review finished. Include the whole scene in `whole_view`. The script validates documentation; it neither detects objects nor judges the visual result. Independent reading of the reference is the agent's job, not the user's.

4. If one pattern obscures different materials, return to observable traits: for example, knitted or woven wool may show crossing directional families that change around a fold; visible wood grain follows its own form. Do not approve a material based on just one region.

Use the [drawing review loop](BUCLE_REVISION_VISUAL.md) for sequence, acceptance checks and which stages to reopen when shape changes.

**Working files:** copy [COBERTURA_PLANTILLA.json](../../copiar-por-observacion/COBERTURA_PLANTILLA.json), fill every region plus nonblank whole_view, then run `python verificar_cobertura.py ruta/revision.json` using [the bundled validator](../../copiar-por-observacion/verificar_cobertura.py). A zero exit code means each region was documented; the pending list can still contain visual failures. Without Python, inspect the same fields manually and do not claim a programmatic pass.


## Unassisted trial coverage

Use [feature- and relationship-led review](REVISION_AUTONOMA.md). Add `inspection_before_feedback` at the root and cite the saved initial review. In each applicable row, add `checks`, an object keyed by feature. Each entry has `detection`, `reference`, `criterion`, `before_after`, `output_check`, `origin` (`autonomo` / `usuario` / `fuente_externa`) and `decision` (`corregido` / `preservado` / `pendiente` / `pendiente_critico`). A `fuera_de_alcance` verdict still needs justification and is not a pass.

Run `python verificar_cobertura.py revision.json --autonomo` from the directory of the shared validator to close documentation for an unaided test. It should flag missing data, assisted detection and open items. Running without the flag still supports ordinary reviews. If you independently use an outside reference to check a flaw you already detected, detection remains unassisted. If the source first points out the defect, record `fuente_externa`. Do not claim a finding predates feedback without a contemporaneous record. The tool checks fields and assertions, not their truth, actual granularity or image quality. Use the same keys in both languages.

## Checklist for each review

Before editing, create a review-specific list with one checkbox per testable part, relationship or effect and its initial status. After each attempt update status, test and evidence link. Each item must name **object/subpart · criterion · status · evidence · next action**. Check a box only when the applicable criterion passes and its evidence can be inspected. Provisional, pending, blocked and outside-scope-for-this-pass items leave the total open. A genuinely nonapplicable item needs an upfront reason and does not count as a pass. Total completion requires every applicable item and a whole-scene check at output size. If a changed setting invalidates earlier evidence, reopen the box.

- [ ] **[Subpart]** · [Criterion] · **Pending** · [Evidence] · [Next action].

## Carry unresolved items forward

Keep two lists: a **whole-scene master register** with stable IDs, and the **focus of this review**, a subset. Before starting, compare the current register with the preceding one. Every unresolved region stays **[ ]**, including those outside the focus; carry forward prior evidence, reason and next action. Do not rescore unobserved areas. Change a status only when the region was edited, a dependency invalidated its evidence, or an independent check produced new evidence. “Outside this pass's focus” does not become “not applicable”; the latter needs explicit scope and a documented reason. Before closing, check that no pending ID disappeared and that approval of a part is not being treated as approval of the whole object.

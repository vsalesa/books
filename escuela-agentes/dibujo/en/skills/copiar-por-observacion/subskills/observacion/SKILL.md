---
name: meticulous-observation
description: "Analyze a visual reference before drawing: anchors, proportions, axes, occlusion, shape and microdetail. Return a testable correction map without painting or tracing."
---

# Meticulous visual observation

[Versión en español](../../../../../es/skills/copiar-por-observacion/subskills/observacion/SKILL.md)

Use this subskill before the first stroke, when comparing a revision with its reference, or when a piece still looks wrong after correction. Use the [three execution cycles](../../BUCLE_REVISION_VISUAL.md). The output is an observation record plus a test for each discrepancy, not an illustration or a list of adjectives. Load only relevant crops and resources.

## New compositions: object self-description before painting

When a brief names an object, ask what it really looks like; research its form, parts and material in detail before drawing. Use [Object self-description](AUTODESCRIPCION.md) to turn observations into decisions and tests. When correcting just one area of an existing work, open it only if the object or material is not yet understood.

## Mandatory sequence

1. **Whole view.** Identify focus, framing, point of view and a stable support. Log source, version, native size and output scale. Separate what must be kept from what is being studied. Never stretch a source to fit; if there is already a montage, note framing differences.
2. **Spatial registration.** Pick two or more anchors outside the correction area, e.g. a garment seam and a support edge. Use matching crops at the same scale. State whether measurements use native pixels, working-canvas pixels or normalized units; do not mix them. Apply only translation, rotation or uniform scaling when supported by anchors. Report residual mismatch when alignment is approximate; an overlay does not remove perspective differences.
3. **Divide before interpreting.** Scene → element → parts → smallest visible feature. Identify parts by order and overlap, not inherited masks. Crop each part separately at its start, turn/joint and end, preserving enough context to see what is in front and what bears weight. Add crops when an edge changes cause. Mark each clue as **visible, hidden or uncertain**. Never complete hidden shapes or invent details from enlarged noise.

4. **Reconstruct geometry before material.** Record the axis between visible endpoints, projected length, widths perpendicular to that axis at at least three stations where readable (start/turn/end), length-to-width ratio, taper, turn and support direction. Separate silhouette coordinates, internal overlaps and surface marks. Give small features relative size, shape, an axis, lost edges and a position within the host form (nail within toe, eyelet within seam, curl within hair mass). Do not assume neighboring elements share width, curve, fold count or axis.
5. **Observe light, color and material separately.** Distinguish a physical edge, tonal turn and contact shadow before turning darkness into a line. Record transition direction and width, light/middle/dark values and texture by plane. In a sketch phase keep these as pending observations, not paint concealing geometry defects.
6. **Test the discrepancy.** In a separate control sheet, compare reference, previous attempt and sketch/candidate at matched scales. Overlay after drawing, with transparency, and toggle visibility. Review the same point in detail and at output size. Never put comparison marks into the master. Measure against anchors fixed before drawing, not against the candidate as supposed source truth. Report tolerance rather than false precision. If the sketch passes but the applied work does not, check the mask, resizing and which part of the mark disappears in compositing.

7. **Close the cycle.** Prioritize dependencies: registration/identification → proportions/support → turns/overlaps → features → light and texture. Correct a single cause at a time; regenerate the applied work when requested and compare again. Reject a local improvement that worsens integration. Log the result, remaining defect and next check. A local pass cannot guarantee transfer.

## Micro-detail and phase gates · entire scene

Apply **observation → sketch iteration → shadow iteration → gradient iteration** to all visible elements, not anatomy alone. Review each object before its relationships. A vessel needs coherent axes and ellipses; cloth needs fold direction and anchors; stone needs planes and support; a figure needs proportions and occlusion. Color, grain and highlights are not substitutes.

1. Crop for one question: an edge's approach, turn and exit; or a small surface's perimeter, center and joins. Keep context and a native view. Enlarging above 100% can make a gesture easier to follow but adds no information.
2. Inventory **segments**, not just objects: visible start/end, near/far side, bends, disappearance in light or occlusion, and unknowns. A visible nail does not show its entire rim; measure the observed plane without drawing hidden edges. Track each crossing family of rope before drawing fibers. Distinguish a rock edge from a highlight that fades before it. In a fold, distinguish apparent height from tonal transition width.
3. Compare with the host and a neighbor. For the same station log projected feature width relative to local support width, axis angle and curve direction. Mark uncertain intervals around faint edges; do not measure an occluded feature as though both edges were firm. If all features came out equal, check whether the source really supports that.

4. Verify at three scales: minimum detail for segments, native 100% for false closure lines/collisions/artificial repetition, and output size for readable silhouette, support and placement. Repeat on the corrected painting, not only the guide: a transfer that hides an axis or broadens an edge fails.
5. Keep an observation-only light map during sketch. All relevant elements must pass proportion, contour, support, perspective, joins and occlusion; keep hidden edges explicit and respect any director approval gate. Only then block light/shadow, contact and cast-shadow masses without smoothing. Once they work together, adjust gradient slope, width, direction and edge. Grain and highlights come last. Reopen sketch review wherever a correction changes geometry.

## Minimum handoff sheet

| Part / crop | Anchors and visible axis | Measurement and tolerance | Occlusion or doubt | Specific discrepancy | Action and acceptance test |
|---|---|---|---|---|---|
| Generic shoe toe | Seam axis and ground point | Perpendicular width at three stations; state uncertainty at each edge | Part of the rim disappears behind the ground | Curve ends at a point instead of turning toward support | Redraw the turn without changing length or support; check silhouette at scale, leave texture untouched |

**Exit check:** stable anchors, coverage of every part, measurements with units, explicit uncertainties and a test capable of rejecting each correction. If one is missing, revisit the crop. A full photo with five arrows but no test fails. Link exercise diagrams from their own example folders; do not move them into the general skill.

## Routes and tools

- [Construction sketch and overlay QA](../../BOCETO_Y_SUPERPOSICION.md) applies and verifies the diagnosis.
- [Review loop](../../BUCLE_REVISION_VISUAL.md) decides what to integrate, retry or discard.
- [Tools, quality and parameters](../../HERRAMIENTAS_Y_CALIDAD.md) covers grid, layers, editor and reproducible code. A grid, measurement sheet or script cannot replace visual inspection.

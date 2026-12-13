# Construction sketch and diagnostic overlay

[Versión en español](../../../es/skills/copiar-por-observacion/BOCETO_Y_SUPERPOSICION.md)

Use when an element looks short, wide, flat or repeated, or when color or shading hides a construction problem. Applies to anatomy, folds, joins and props. Keep case coordinates and evidence in the example, not in this guide.

## Method

1. **Fix the frame first.** Preserve aspect ratio, view and crop coordinates. Use at least two unchanged anchors outside the correction area (e.g. support and edge), not the feature being measured. Translate and uniformly scale if warranted, and record any transformation. If perspective/framing still differs, label alignment approximate; don't hide a proportion error with local warping.
2. **Observe form, scale and overlaps per piece.** Record axis, projected length/width, taper, greatest width, turns and disappearing edges. Inventory anatomy in visual order; identify it by overlap, distinguishing joints from shadows. Measure small features relative to their host: nail size, individual shape, axis, foreshortening and visible/hidden edge. Log the start/end, direction, curvature and length of flexion marks. Do not stamp a pair of lines on every unit.
3. **Draw independently.** Draw silhouette and overlaps on one layer, features and short folds on another. Toggle detail to test gesture. Leave hidden edges open. Zooming in does not license invented folds. Never use shading, texture or noise to compensate for shape.

4. **Overlay afterward, only to diagnose.** Keep original, independent sketch, previous version if any, and overlay together in a separate QA file. Color-code contour, feature and fold. Toggle and inspect at 100% and output size, and log the cause in the crop. Remove the reference and revise separately, never above the overlay. Keep comparison layers out of the master, and internal if not requested.
5. **Accept construction separately from finish.** Move to values only when anchors, measurements, occlusion and individual shapes read at both scales. Log the failing variable and one causal test per pass. A zoom-only improvement does not authorize finish, higher score or integration.

## Tool settings and verification

- **Krita/GIMP suggestion, not verified in these apps:** import reference and independent sketch into a separate QA document over an anchor guide. Use Normal with sketch at **60–75%**; toggle, or drop to **40–50%** if the reference edge is hidden. A fine untextured tip suffices for the sketch. Save and reopen KRA/XCF; verify toggling. Test [pressure separately](EDITORES_Y_PRESION.md). This recipe does not prove native pressure or CLI execution.
- **Pillow, reproduced study:** hand-authored cubic curves on separate paper. On a 1320 × 646 working canvas the study used **6×** supersampling, native widths **0.83, 0.62, 0.48 px** for contour, feature and fold, and taper to around **44%** of thickness. Reduce once using Lanczos for QA. Use about **70–76%** alpha for contour and features, lower for anchors. These are not universal settings or physical pressure. Opening and reproducing the export does not prove artistic transfer.
- **Minimum record:** actual editor/version, input mode, canvas/crop/anchors, widths and opacity, editable/script, difference and remaining risk. Label executed, works in this case, and transferred separately. Test a new reference before making a general claim.

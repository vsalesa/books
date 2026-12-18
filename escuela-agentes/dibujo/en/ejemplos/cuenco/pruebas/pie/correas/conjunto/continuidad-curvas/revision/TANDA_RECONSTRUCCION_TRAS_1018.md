# Batch after 1018 · ten measured edits, no render yet

18 Dec 2026, 13:00 Madrid. Clean 992 base, master untouched, archive count 11/100. Diagnostics: [contours and support](PROPIEDAD_CONTORNO_TRAS_1018.md) and [inner contacts](CONTACTOS_TRAS_1018.md). Same A1–D5 map (B in yellow). One integrated render once the reconstruction is ready; no isolated variants.

| ID | Decision |
|---|---|
| A1 | In · (corrección) rebuild toe contact without elongating the shadow. |
| A2 | Out · external controls do not support moving A. |
| A3 | In · (corrección) join skin and leather with one edge. |
| A4 | Out · no anchor separates rib from self-shadow. |
| A5 | In · (corrección) separate the dark tip from the lit support face without changing length. |
| B1 | In · (corrección) rebuild the lit face only to its measured limit. |
| B2 | Out · no repeat of the local edit without new continuity evidence. |
| B3 | Out · prior local improvement does not justify moving the full curve. |
| B4 | In · (corrección) separate contact and receiving sole plane. |
| C1 | Out · preserve stable knot and join as controls. |
| C2 | In · (corrección) rebuild the wedge after the valley, leaving the valley alone. |
| C3 | In · (corrección) rebuild crest and flank as one section. |
| C4 | In · (corrección) replace the silhouette including the old edge. |
| D1 | In · (corrección) rebuild the outer edge while protecting the inner diagonal. |
| D2 | Out · do not join to D1 until light and edge are disambiguated. |
| D3 | Out · the inner kink is not D5; protect as a control. |
| D4 | In · (corrección) connect the contact to the continuous sole face. |
| D5 | Out · the blur remains pending; do not repeat broad brightening. |

**Tenth correction, A5.** Vertical 3-pixel medians at x1068, 1072, 1076 and 1080: at y389–391 original 85.6 / 90.4 / 155.5 / 76.1 versus 992 170.8 / 195.9 / 177.6 / 162.4. At y397–399 original 165.7 / 166.3 / 186.7 / 173.3 versus 992 155.3 / 152.3 / 146.1 / 130.3. The lower face is lighter in all four cuts, while the upper tip is interrupted at x1076. Do not paint a flat dark line. Hold x1076 as a control and preserve the endpoint.

**Reconstruction.** In C4/D1 move the existing transition instead of painting a second silhouette. Resample each strip between fixed interior and exterior controls with a single new edge: monotonic donor coordinate, each end identical to 992, no reference pixel copying. In A1/A3/A5/B1/B4/C2/C3/D4 reconstruct each profile by material face, not by its darkest pixel. Protect cord, background, knot and support controls before combining the ten edits in one output.

**Independent contour check.** PCHIP through y201/207/212/217/225/230 (C4) and y234/239/244/249/254 (D1), using first exterior run of 3 pixels >215. Held-out rows y204/210/215/220/227 and y236/242/247/252/256: original error ≤0.8 px; old-edge estimates on 992 miss by 2 px at y220 and 1.24 px at y256. Use entry gradient and material controls on those rows, not old-edge interpolation alone. The background threshold is not leather width.

**Acceptance.** No pixels change outside the ten footprints. One transition per silhouette on held-out cuts; no residual near the old edge. Whole foot: knot and cord stay put, B4/D4 make contact, no strap length changes. Compare same-scale original/992/study/red/50% overlay. If it fails at full-foot scale, do not replace 992 even when local measurements improve.

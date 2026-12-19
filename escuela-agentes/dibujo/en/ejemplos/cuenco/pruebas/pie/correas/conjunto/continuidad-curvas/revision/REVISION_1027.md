# 1027 · Face and shadow continuity

**Dec 19, 07:00 Madrid · Ten corrections 1027 · 25 comparisons since 1002 was shown at 19:45 (74 since plate 953).**

C1 joins better and D1 regains its measured dip, but D1 distorts the contour and B1 leaves a light patch. Not adopted: 992 retained, master untouched.

One execution from 992, ten edits and 1,711 changed pixels. Probes: 25 closer, one unchanged and four further. No significant overlap; D5 unchanged and D4 contact region protected, excluding only the bounded D3 interior before saving the study. Archive: 20/100. Probes do not measure width or overall quality.

[Full foot](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_PIE.jpg) · [Crops](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_RECORTES.jpg) · [PNG](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/imagenes/CONTINUIDAD_1027_ESTUDIO.png) · [CSV](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/continuidad_1027.csv) · [Control C1/D1](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/control_continuidad_1027.csv) · [Python](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/lote_continuidad_1027.py) · [Plan A1–D5](TANDA_TRAS_1026.md)

- **A1 (corrección):** Exit contrast improves, but the material splice is still visible.
- **A3 (corrección):** Lower return reads more clearly; relief continuity still weak.
- **B1 (corrección):** New drop leaves a light patch on the face.
- **B2 (corrección):** Valley end reads more clearly, but the join is not closed.
- **B3 (corrección):** Shadow under the strap gains local depth.
- **C1 (corrección):** Neither join worsens; correction is more continuous.
- **C2 (corrección):** Short light-dark pair recovers without resolving texture.
- **C3 (corrección):** Central ridge slightly clearer.
- **D1 (corrección):** Dip and exit have correct signs, but the exterior contour is wavy.
- **D3 (corrección):** Interior highlight visible without editing the sole join.

C1 median entry/exit errors 7.45→6.95 and 9.30→9.05, maxima 10.3/14.6 unchanged. D1: correct signs in all five dips and exits; median dip error 116.5→2.7 and exit 33.3→14.4. Visual check fails: lateral edge advances and retreats; fix the silhouette before rebuilding just the relief inside it. B1: check tangential continuity of lip and face instead of strengthening the patch. C4 and D4 remain on hold.

## Contour and patch check · Dec 19, 07:30 Madrid

[142 reproducible readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/datos/contorno_1027.csv) · [Read-only script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/continuidad-curvas/scripts/diagnostico_contorno_1027.py)

- **D1:** As a bright-side indicator, trace the rightmost upward luma crossing at 218, separately from the strongest slope. At y257/258 the 1027 entry jumps x1282→1287 while the reference goes x1287→1288. At y268/269 it returns x1292→1289, while the reference stays at x1292. Between those ends, the study does get closer. Do not equate the 992 edge with the reference or terminate another edit at y258/269. Find both real joins before moving the full contour. This is a local luminance indicator, not a physical silhouette.
- **B1:** The light patch cuts across the face. At y308, x1129→1130, reference +12.5, 992 −3.7, 1027 −42.7. At y307 the sign reverses again (+8.2 / +3.7 / −32.3). Preserve continuity across x1130 before editing normal contrast; do not darken the entire patch to hide its edge.

No new drawing. C1's local improvement is recorded in the rejected study, not integrated. 992 and master unchanged, 20/100.

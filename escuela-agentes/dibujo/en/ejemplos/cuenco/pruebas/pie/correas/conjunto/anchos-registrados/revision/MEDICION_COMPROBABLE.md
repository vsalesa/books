# Reproducible measurements, without using red pixels as edges

Technical inspiration: [Grompone von Gioi and Randall, Canny/Devernay subpixel detector](https://www.ipol.im/pub/art/2017/216/). This reuses the idea of interpolating the gradient maximum, not the full implementation.

- Retain the registered reference and existing 981 normals. A broad search window says where to look but is never a measured result. For a new zone, verify independent homologous landmarks first. Local registration in this case was not recalibrated.
- Measure clean images with five neighboring scans and two smoothing scales. Reject inconsistent, low-contrast, competing or occluded edges. Red shows where to inspect, not the material boundary.
- Report width (right minus left edge), position (midpoint) and separation from another identified element separately. Compare proportions against lengths between homologous landmarks, not absolute positions. The CSV crop-relative ratio uses a fixed case scale, not anatomical length.
- On B2, reference ≈42 px, 980 ≈37 and 981 ≈36. The new reading does not support equal widths. On D4, ≈19, 15 and 18 px: width gets closer, but the 981 midpoint is still offset by ≈3 px along that normal. D4 width divided by B2–D4 center distance rises from 10.1% to 12.5%, versus 12.6% in the reference. The actual gap between cord and D contours is not accepted: its boundary is not resolved. C3 reference is similarly unmeasured due to competing transitions.
- The synthetic test uses 18 edges at known positions, with max error 0.031 px; flat and occluded controls abstain. That validates the estimator in this test, **not** precision in the painting. CSV decimals are diagnostic, not guaranteed accuracy. Measurement does not trace or change the artwork. 981 remains unapproved; master unchanged.

[Script](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/medir_bordes.py) · [Station readings](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_981.csv) · [Landmark proportions](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_981_proporciones.csv) · [Cord/D gap](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/medidas_981_relaciones.csv)

## Visible edges checked separately

The filter is applied separately to each side on the clean images with the same normals; no new coordinates are estimated by eye. It requires detection at three consecutive sections (2 px apart) in both the reference and 982 and a maximum lateral range of 3 px in each image. The sheet marks detections in cyan (negative side of the normal) and yellow (positive); points alone do not prove homologous edges. The local floor in the table sums the two detector floors; it is not a bound on registration error.

- **A:** one stable detection per side, at separate stations (32 and 34 px). The left 982 mark falls on a skin transition and cannot be used to calculate width.
- **B:** at five paired stations in the near section (12–20 px), the measured deficit falls from 4.22 to 0.62 px. It is concentrated on the positive edge and the reading may include the contact shadow; it does not justify widening the whole section again.
- **D:** the outer contour can be tracked from 24 to 36 px along the axis; 982 falls 4.12–6.17 px inward from the registered reference. There is no reliable inner edge in that stretch: it is an outline discrepancy, not a width measurement.
- **C and the diagonal:** untouched. No new render or study number, and no changes to the master or scores.

[Sheet](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/BORDES_UNILATERALES_982.jpg) · [Data](../../../../../../../../../common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/datos/bordes_982.csv)

```sh
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/revisar_bordes_unilaterales.py /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png bordes_982.csv
python common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/scripts/map_bordes.py /path/original.png common/ejemplos/cuenco/pruebas/pie/correas/conjunto/anchos-registrados/imagenes/PIE_ANCHOS_SEPARADOS_ESTUDIO.png bordes_982.csv BORDES_UNILATERALES_982.jpg
```

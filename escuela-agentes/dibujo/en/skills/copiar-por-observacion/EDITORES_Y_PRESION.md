# Krita and GIMP: executable recipes and pressure checks

[Versión en español](../../../es/skills/copiar-por-observacion/EDITORES_Y_PRESION.md)

First decide whether the task needs **physical stylus pressure**, **native brush marks**, or **layered editing/export**. These are separate claims. A thicker line or a successful CLI export does not establish physical pressure or illustration quality.

## Krita and GIMP

Use a multilayer test file relevant to this task. Record version and available controls. Preserve presets, sample outputs and failure notes. Verify opening, saving, export and stylus pressure separately: a scripted size change or a successful export is not stylus-pressure verification.

## Shared check

Use the same dark color, path, brush preset, white or transparent background, stroke length and comparable speed. Make three strokes (low, high and ramp) plus a no-dynamics control. Hold opacity fixed when testing size; hold size fixed when testing deposition. Save an unscaled, lossless PNG and identify whether inputs came from a tablet, an API or a segment-width calculation. Inspect equally sized crops away from stroke ends unless tips are the specific test. A 1.35 ratio is a calibration threshold here, not an artistic score.

[verificar_presion.py](../../../common/herramientas/observacion/verificar_presion.py) needs Python and Pillow. Three synthetic tests verified strong/variable response, rejection of equal strokes, and rejection of an empty baseline. It measures mean darkness over white; **it cannot establish input provenance**. The example uses regions for the 760 × 660 experimental sheet; choose different boxes for any differently laid out sheet:

```bash
python verificar_presion.py lamina.png --ratio 1.35 \
  --low 200 69 510 115 --high 200 135 510 181 \
  --ramp-start 130 201 245 247 --ramp-end 510 201 625 247
```

Record editor, version, OS, preset/curve, diameter, opacity, flow or hardness, pressure source, image, editable, regions, and result. If the tablet signal is missing, fix input before tuning the brush. If the API fails, diagnose its version and export, then use programmed stroke width or a physical tablet if available. Do not relabel what was demonstrated. Never recreate the painting as a pressure test; use the [English diagnostic and color workflow](HERRAMIENTAS_Y_CALIDAD.md) to improve the actual image.

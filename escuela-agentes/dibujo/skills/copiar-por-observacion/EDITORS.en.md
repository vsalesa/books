# Krita and GIMP: executable recipes and pressure checks

First decide whether the task needs **physical stylus pressure**, **native brush marks**, or **layered editing/export**. These are separate claims. A thicker line or a successful CLI export does not establish physical pressure or illustration quality.

## Krita and GIMP

Use a multilayer test file relevant to this task. Record version and available controls. Verify opening, saving, export and stylus pressure separately: a scripted size change or a successful export is not stylus-pressure verification.

## Shared check

Use the same path, brush, color, background (white or transparent), stroke length and comparable speed. Hold opacity fixed when testing size; hold size fixed when testing deposition. Save an unscaled, lossless PNG and identify whether inputs came from a tablet, an API or a segment-width calculation. Inspect equally sized crops away from stroke ends. A 1.35 ratio is a calibration threshold here, not an artistic score.

[verificar_presion.py](verificar_presion.py) needs Python and Pillow. Synthetic positives, identical lines and a blank baseline were tested. It measures mean darkness over white; **it cannot establish input provenance**. The example uses regions for the experimental Krita sheet; choose different boxes for any differently laid out sheet:

```bash
python verificar_presion.py lamina.png --ratio 1.35 \
  --low 200 69 510 115 --high 200 135 510 181 \
  --ramp-start 130 201 245 247 --ramp-end 510 201 625 247
```

Record editor, version, OS, preset/curve, diameter, opacity, flow or hardness, pressure source, image, editable, regions, and result. If the tablet signal is missing, fix input before tuning the brush. If the API is unsupported, use the verified stroke-size route or a physical tablet with separate evidence. Never recreate the painting as a pressure test; use the [English quality workflow](SKILL.en.md#diagnose-and-validate) to improve the actual image.

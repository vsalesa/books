# Krita and GIMP: executable recipes and pressure checks

First decide whether the task needs **physical stylus pressure**, **native brush marks**, or **layered editing/export**. These are separate claims. A thicker line or a successful CLI export does not establish physical pressure or illustration quality.

## Krita

- **References:** [CLI-Anything Krita skill](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-krita/SKILL.md) for its command interface; [official tablet settings and tester](https://docs.krita.org/en/reference_manual/preferences/tablet_settings.html) for physical input.
- **Physical stylus:** open Configure Krita → Tablet Settings → Tablet Tester. Check that the stylus reports multiple pressure values on gentle and firm strokes. The tester observes input; it does not apply the global pressure curve. In the brush editor (F5), duplicate a basic round preset. Start with **42 px** maximum size, a **linear** curve, and pressure mapped **only to size**; set opacity and flow to **100%** for the check. Disable competing sensors. Draw low, high, and ramp strokes with the same trajectory, and repeat with the pressure sensor off. Save the preset, version, PNG, and device evidence before tuning the curve.
- **Verified export:** the [OpenRaster input](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/C08_CUENCO.ora) opened with six layers and produced a KRA plus a 720 × 1080 PNG in this [historical run](https://github.com/vsalesa/books/actions/runs/47624955642). Local Linux command with an available virtual display; do not activate any workflow:

```bash
# From a writable copy of the experiment folder
xvfb-run -a krita --export --export-filename "$PWD/cuenco.kra" "$PWD/C08_CUENCO.ora"
xvfb-run -a krita --export --export-filename "$PWD/cuenco.png" "$PWD/cuenco.kra"
test -s cuenco.kra && test -s cuenco.png
```

- **Experimental API pressure, not verified:** [presion_krita.py](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/presion_krita.py) expects PyQt6, exposed `Node.paintLine`, and a Basic-5 Size preset. Its 760 × 660 test requests 42 px maximum size, low 0.18, high 0.68, and a 0.13→0.94 ramp. These parameters are in the source but [the run failed](https://github.com/vsalesa/books/actions/runs/47627925116). Do not use it as a working production recipe or as proof of tablet input.

## GIMP

- **References:** [CLI-Anything GIMP skill](https://github.com/HKUDS/CLI-Anything/blob/main/skills/cli-anything-gimp/SKILL.md) for the wrapper; official [input device settings](https://docs.gimp.org/3.0/es/gimp-prefs-input-devices.html) and [paint dynamics](https://docs.gimp.org/3.0/en/gimp-tool-dynamics.html) for tablet behavior. The verified source below runs directly through GIMP 3 / Python-Fu, not through the wrapper.
- **Physical stylus:** enable the pen in Input Devices for the installed version. Duplicate an editable paint dynamics preset. Map **Pressure → Size** with a linear curve. Start with a round brush, 42 px, 100% opacity, 55% hardness, and a fixed dark color. Disable competing inputs. Draw low, high and ramp strokes on the same path, then repeat with dynamics off. Emulated path dynamics do not prove physical pen pressure.
- **Verified native brush, digitally varied size:** [pincel_gimp.py](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/pincel_gimp.py), [PNG](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.png), [editable XCF](../../../../ndi-mandino-11/video/reels/pruebas/c08-cuenco/PINCEL_GIMP_C08.xcf), [successful historical run](https://github.com/vsalesa/books/actions/runs/47627133851). GIMP 3 on Debian 13 with Python-Fu and Xvfb. The 820 × 1000 study uses seed 107, 2,462 strokes and five layers. The stroke helper sets diameter in pixels, opacity on a 0–100 scale, and normalized hardness: **2 px / 70% / 0.55** by default; the first washes use **37–103 px / 2–7% / 0.20**. Dynamics are disabled; the native engine renders the marks but no stylus pressure was demonstrated. A repeat on the currently available runtime was blocked by the lack of a display or Xvfb; historical output remains the evidence.

```bash
# From a writable copy of the experiment folder, with GIMP 3 + Python-Fu
export ARTE_OUT="$PWD"
export GIMP3_DIRECTORY="$(mktemp -d)"
xvfb-run -a gimp --new-instance --no-interface \
  --batch-interpreter=python-fu-eval \
  -b 'exec(open("pincel_gimp.py",encoding="utf-8").read())' --quit
test -s PINCEL_GIMP_C08.xcf && test -s PINCEL_GIMP_C08.png
```

## Shared check

Use the same path, brush, color, background (white or transparent), stroke length and comparable speed. Hold opacity fixed when testing size; hold size fixed when testing deposition. Save an unscaled, lossless PNG and identify whether inputs came from a tablet, an API or a segment-width calculation. Inspect equally sized crops away from stroke ends. A 1.35 ratio is a calibration threshold here, not an artistic score.

[verificar_presion.py](verificar_presion.py) needs Python and Pillow. Synthetic positives, identical lines and a blank baseline were tested. It measures mean darkness over white; **it cannot establish input provenance**. The example uses regions for the experimental Krita sheet; choose different boxes for any differently laid out sheet:

```bash
python verificar_presion.py lamina.png --ratio 1.35 \
  --low 200 69 510 115 --high 200 135 510 181 \
  --ramp-start 130 201 245 247 --ramp-end 510 201 625 247
```

Record editor, version, OS, preset/curve, diameter, opacity, flow or hardness, pressure source, image, editable, regions, and result. If the tablet signal is missing, fix input before tuning the brush. If the API is unsupported, use the verified stroke-size route or a physical tablet with separate evidence. Never recreate the painting as a pressure test; use the [English quality workflow](SKILL.en.md#diagnose-and-validate) to improve the actual image.

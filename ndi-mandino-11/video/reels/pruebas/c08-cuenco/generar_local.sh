#!/usr/bin/env bash
# Uso: bash generar_local.sh /ruta/sd-cli /ruta/v1-5-pruned-emaonly.safetensors /ruta/PINCEL_GIMP_C08.png [salida]
# motor de referencia: leejet/stable-diffusion.cpp, master-1202-825c96f; archivo de pesos de SD 1.5 (CreativeML Open RAIL-M).
# El boceto de entrada se puede recuperar de la primera versión verificada: 22a55b8a64fa6d62d46219dd1f2650cdd5406ba9.
set -euo pipefail
cli=${1:?Indica sd-cli}
weights=${2:?Indica el archivo safetensors}
base=${3:?Indica el boceto de pincel}
out=${4:-.}
mkdir -p "$out"
printf '%s  %s\n' 6ce0161689b3853acaa03779ec93eafe75a02f4ced659bee03f50797806fa2fa "$weights" | sha256sum --check
prompt='Close-up hand-drawn book illustration in fine grey graphite and very light watercolor wash on warm textured ivory drawing paper. Ancient Mediterranean dirt road, just as a wooden footed round bowl is tipping on a rumpled woven wool cloth. A thin hemp cord and exactly two small rounded smooth stones lie near the bowl. Realistic wood grain that follows the curvature of the bowl, short irregular pencil crosshatching on folds and pebbles, firm contact shadow, overcast natural light from upper left. Pencil illustration for a literary novel, realistic observational draftsmanship, muted monochrome warm greys, no bold outlines, no text.'
neg='photograph, photorealistic photograph, flat vector graphic, black ink outline, cartoon, CGI, glossy ceramic, digital gradient, bright color, border, letters, watermark, people, hands, extra bowls, motion blur'
"$cli" -m "$weights" -p "$prompt" -n "$neg" -W 512 -H 640 --steps 20 --cfg-scale 6.5 -t 7 -s 18347 -o "$out/C08_LOCAL_DIRECTA.png"
"$cli" -m "$weights" -i "$base" --strength 0.60 -p "$prompt" -n "$neg" -W 512 -H 640 --steps 23 --cfg-scale 6.5 -t 7 -s 18347 -o "$out/C08_LOCAL_PINCEL.png"

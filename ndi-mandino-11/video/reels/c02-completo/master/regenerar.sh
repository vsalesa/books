#!/usr/bin/env bash
# Necesarios: FFmpeg con libass/libx264, Python 3 con numpy/scipy/Pillow, Blender 4.3.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
[[ ! -f originales/INDICE.json ]] || python archivar_originales.py --extraer
[[ -f revela_A_HD.mp4 ]] || python animar_revela.py
python comprobar_escaleta.py > COBERTURA_LOCAL.tmp
mv COBERTURA_LOCAL.tmp COBERTURA_LOCAL.json
for block in 1 2 3 4; do
  python montar_bloque.py "$block"
  python verificar_bloque.py "$block"
done
python montar_capitulo.py
python informe_master.py
if [[ "${1:-}" != --solo-video ]]; then
  blender -b --factory-startup -t 2 --python-exit-code 1 --python proyecto_capitulo.py
fi

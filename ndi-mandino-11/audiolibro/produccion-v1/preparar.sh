#!/usr/bin/env bash
# Ejecutar desde esta carpeta o copiar primero estos scripts, Q16.md y Q17.md al directorio de trabajo.
set -euo pipefail
mkdir -p src model out
root="https://raw.githubusercontent.com/vsalesa/books/20dcd3ba9d1fc2f7fe24d8bfc4052ce467cdc11a/ndi-mandino-11/manuscrito"
while read -r src dest; do curl -fsSL --retry 2 "$root/$src.md" -o "src/$dest.md"; done <<'EOF'
C01_EMOCION_V3 C01
C02_LAS_BOLSAS_V5_2 C02
C03_EMOCION_V3_1 C03
C04_DECISION_V4_1 C04
C05_REFUGIO_V3_1 C05
C06_NOCHE_V4_2 C06
C07_EMOCION_V3_2_1 C07
C08_CONSECUENCIA_V4_1 C08
C09_CONSECUENCIA_V5_1 C09
C10_LA_OFERTA_V4 C10
C11_EMOCION_V4 C11
C12_EMOCION_V3_2 C12
C13_LA_ESPERA_V4 C13
C14_DECISION_V5_4 C14
C15_EMOCION_V5_2 C15
EOF
cp Q16.md Q17.md src/
base=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for model in kokoro-v1.0.onnx voices-v1.0.bin; do
    if [ ! -s "model/$model" ]; then curl -fsSL --retry 2 "$base/$model" -o "model/$model"; fi
done
sha256sum -c MODELOS_SHA256.txt
if [ ! -x .kok/bin/python ]; then python -m venv .kok; .kok/bin/pip install kokoro-onnx==0.6.1; fi

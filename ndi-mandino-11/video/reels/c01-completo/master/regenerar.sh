#!/usr/bin/env bash
# Uso: bash regenerar.sh [MP4 de audio fuente]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v ffmpeg >/dev/null
command -v ffprobe >/dev/null
python3 -c 'import numpy, scipy, PIL'
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
if [ "$#" -gt 1 ]; then echo "Uso: bash regenerar.sh [MP4 de audio fuente]" >&2; exit 2; fi
if [ "$#" -eq 1 ]; then
    entrada="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
else
    entrada="$tmp/C01_AUDIO_REFERENCIA.mp4"
    cat "$HERE/../C01_REEL_COMPLETO_SANTA.mp4.part0"{1,2,3,4} > "$entrada"
    printf '%s  %s\n' 'ce89fdfe73a1394a064ba0ba236c5c5ae4c4b4e48e505b71a542d9d3198e7a49' "$entrada" | sha256sum --check
fi
OPENBLAS_NUM_THREADS=1 python3 "$HERE/montar_master.py" "$entrada"
OPENBLAS_NUM_THREADS=1 python3 "$HERE/validar_master.py" "$HERE/C01_MASTER_1080P_SANTA_A.mp4" "$entrada" "$HERE/PLANOS_SIN_REPETIR.json" | tee "$HERE/CONTROL_MASTER.json"

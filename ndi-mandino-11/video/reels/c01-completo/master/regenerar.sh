#!/usr/bin/env bash
# Uso: bash regenerar.sh [MP4 de audio fuente]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v ffmpeg >/dev/null
command -v ffprobe >/dev/null
command -v python3 >/dev/null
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
python3 "$HERE/montar_master.py" "$entrada"
salida="$HERE/C01_MASTER_1080P_SANTA_A.mp4"
ffmpeg -v error -threads 4 -i "$salida" -f null - 2>"$tmp/decode.log"
if [ -s "$tmp/decode.log" ]; then cat "$tmp/decode.log" >&2; exit 1; fi
a=$(ffmpeg -v error -i "$entrada" -map 0:a:0 -c copy -f hash -)
b=$(ffmpeg -v error -i "$salida" -map 0:a:0 -c copy -f hash -)
test "$a" = "$b"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of json "$salida"
sha256sum "$salida"

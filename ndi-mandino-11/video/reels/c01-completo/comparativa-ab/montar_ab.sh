#!/usr/bin/env bash
# Usage: bash montar_ab.sh ABSOLUTE_DIR_WITH_ORIGINAL ABSOLUTE_DIR_WITH_A_AND_B
# Run from the output directory. FFmpeg with libass.
set -euo pipefail
src="$1"
takes="$2"
cp "$src/subtitulos.ass" ./subtitulos.ass
variant() {
    local label="$1"
    ffmpeg -hide_banner -v error -y -threads 1 -filter_complex_threads 2 \
       -i "$src/sin-rotular.mp4" -i "$takes/${label}_JARRA.mp4" \
       -i "$src/C01_REEL_COMPLETO_DESCARGA.mp4" \
       -filter_complex "[0:v]scale=432:768:flags=lanczos,setsar=1[base];[1:v]scale=432:768:flags=lanczos,setsar=1,setpts=PTS+334.6666666666667/TB[v];[base][v]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,334.6666666)*lt(t,340.1666666)',ass=subtitulos.ass[video]" \
       -map '[video]' -map '2:a:0' -c:a copy -c:v libx264 -threads 3 -preset fast -b:v 45k -maxrate 47k -bufsize 95k -pix_fmt yuv420p -g 96 -movflags +faststart "C01_COMPLETO_${label}.mp4"
}
variant A &
pa=$!
variant B &
pb=$!
wait "$pa"
wait "$pb"

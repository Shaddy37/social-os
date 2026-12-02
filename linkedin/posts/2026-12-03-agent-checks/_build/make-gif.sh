#!/usr/bin/env bash
# linkedin/kit/make-gif.sh <out.gif>: hold the last frame ~2.4 s, then a 12 fps looping GIF with a clean palette.
set -e; OUT=${1:-out.gif}; last=$(ls fr | tail -1)
for k in $(seq 36 64); do cp "fr/$last" "fr/$(printf %03d $k).png"; done
ffmpeg -loglevel error -y -framerate 12 -i fr/%03d.png -vf "split[a][b];[a]palettegen=max_colors=160:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" -loop 0 "$OUT"
echo "GIF $OUT $(du -h "$OUT" | cut -f1)"

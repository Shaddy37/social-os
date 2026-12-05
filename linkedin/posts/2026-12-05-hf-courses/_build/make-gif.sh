#!/usr/bin/env bash
set -e; OUT=${1:-out.gif}; last=$(ls fr | tail -1); n=$(ls fr | wc -l)
for k in $(seq $n $((n+32))); do cp "fr/$last" "fr/$(printf %03d $k).png"; done
ffmpeg -loglevel error -y -framerate 12 -i fr/%03d.png -vf "split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" -loop 0 "$OUT"
echo "GIF $OUT $(du -h "$OUT" | cut -f1)"

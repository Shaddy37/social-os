# Master + mux: bash finish.sh <reel dir>  (needs mix.wav + silent.mp4). Loudness target -16 LUFS, true peak -1.5.
set -e
D=$1
ffmpeg -y -v error -i $D/mix.wav -af "loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 $D/mix_m.wav
ffmpeg -y -v error -i $D/silent.mp4 -i $D/mix_m.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $D/final.mp4
ffprobe -v error -show_entries format=duration -of compact $D/final.mp4

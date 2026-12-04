#!/usr/bin/env bash
# Mission rl11 (Dec 4): Puck VO + Lemo-Opuscar demo clips (CC BY 4.0) for the DIRECTOR reel.
set -u
M=rl11; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl11; rm -rf $D; mkdir -p $D/gh $D/clips $D/posters $D/full
command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1 < /dev/null
command -v ffmpeg >/dev/null && say "ffmpeg ok" || say "NO FFMPEG"
curl -fsSL --max-time 20 "https://github.com/lemomo-ai.png?size=256" -o $D/gh/lemomo-ai.png < /dev/null || say "avatar FAIL"
for s in stained-glass shadow-puppet cel-anime-80s neon-tubes papercut-red blueprint lowpoly-island silent-film art-deco manga-panels ink-wash woodcut; do
  curl -fsSL --max-time 90 "https://lemomo-ai.github.io/lemo-opuscar-films/$s.mp4" -o /tmp/f_$s.mp4 < /dev/null || { say "film FAIL $s"; continue; }
  curl -fsSL --max-time 30 "https://raw.githubusercontent.com/lemomo-ai/lemo-opuscar/main/styles/$s/poster.jpg" -o $D/posters/$s.jpg < /dev/null || say "poster FAIL $s"
  if command -v ffmpeg >/dev/null; then
    d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 /tmp/f_$s.mp4)
    for k in 1 2; do
      ss=$(python3 -c "print(round(float('$d')*(0.22 if $k==1 else 0.58),2))")
      ffmpeg -v error -y -ss $ss -t 8 -i /tmp/f_$s.mp4 -an -vf "scale=960:-2,fps=30" -c:v libx264 -crf 24 -preset veryfast $D/clips/${s}_$k.mp4 < /dev/null || say "cut FAIL $s $k"
    done
    say "clip $s dur=$d"
  else cp /tmp/f_$s.mp4 $D/full/; fi
done
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[0]))'
timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -5 | tee -a "$LOG"
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo $D/clips | tee -a "$LOG"
cd /tmp && zip -qr rl11-assets.zip rl11 && mkdir -p /tmp/up_rl11 && cp rl11-assets.zip /tmp/up_rl11/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl11-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl11 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push

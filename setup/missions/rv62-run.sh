#!/usr/bin/env bash
# Mission rv62 (Nov 19): reel 59 (Anthropic record IPO, Paper Halftone): Puck VO, source page shots, logos. Upload to the Music Inbox task.
set -u
M=rv62; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts
for s in nvidia google microsoft spacex nasdaq anthropic claude; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/$s.svg" -o "/tmp/tts/logo3_$s.svg" && say "GOT logo $s" || say "NO logo $s"; done
curl -fsSL "https://upload.wikimedia.org/wikipedia/commons/4/44/Microsoft_logo.svg" -o /tmp/tts/logo3_microsoft_wm.svg && say "GOT logo microsoft wikimedia"
curl -fsSL "https://upload.wikimedia.org/wikipedia/commons/2/21/Nvidia_logo.svg" -o /tmp/tts/logo3_nvidia_wm.svg && say "GOT logo nvidia wikimedia"
curl -fsSL "https://upload.wikimedia.org/wikipedia/commons/2/2f/Google_2015_logo.svg" -o /tmp/tts/logo3_google_wm.svg && say "GOT logo google wikimedia"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots3.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv62 · $(date -u +%Y-%m-%d) · reel 59 VO + record IPO sources" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots3.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv62: reel 59 VO + sources"
push

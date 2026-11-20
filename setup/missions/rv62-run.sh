#!/usr/bin/env bash
# Mission rv62 (Fri Nov 20): Puck VO for reel 59 (Gemini 4 Neon vs GPT-6.2 Astra) + reel 60 (Linus Torvalds), from jobs/tts.json.
# Plus real logos for r59 corners (simple-icons + GitHub org avatars). Everything goes to the ClickUp inbox task.
set -u
M=rv62; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
for s in googlegemini openai google; do
  for br in develop master; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/$br/icons/$s.svg" -o "/tmp/tts/r59logo_$s.svg" && { say "GOT $s ($br)"; break; }; done
  [ -s "/tmp/tts/r59logo_$s.svg" ] || { rm -f "/tmp/tts/r59logo_$s.svg"; say "MISS $s"; }
done
for o in openai google-gemini google; do curl -fsSL "https://github.com/$o.png?size=400" -o "/tmp/tts/r59avatar_$o.png" && say "GOT avatar $o $(stat -c %s /tmp/tts/r59avatar_$o.png)"; done
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv62 · $(date -u +%Y-%m-%d) · VO r59 + r60, r59 logos" >> setup/missions/DONE.md
git add jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv62: VO r59 + r60"
push

#!/usr/bin/env bash
# Mission rv64 (Fri Nov 20): Puck VO for reel 61 (the 8 Transformer authors) + real company logos (GitHub org avatars, simple-icons). All to the ClickUp inbox task.
set -u
M=rv64; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/tts; mkdir -p /tmp/tts
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
for o in cohere-ai character-ai Essential-AI SakanaAI near openai google inceptive-ai inceptivebio anthropics google-gemini; do
  if curl -fsSL "https://github.com/$o.png?size=400" -o "/tmp/tts/r61av_$o.png"; then say "GOT avatar $o $(stat -c %s /tmp/tts/r61av_$o.png)"; else rm -f "/tmp/tts/r61av_$o.png"; say "MISS avatar $o"; fi
done
for s in google near anthropic claude googlegemini; do
  for br in develop master; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/$br/icons/$s.svg" -o "/tmp/tts/r61si_$s.svg" && { say "GOT si $s"; break; }; done
  [ -s "/tmp/tts/r61si_$s.svg" ] || { rm -f "/tmp/tts/r61si_$s.svg"; say "MISS si $s"; }
done
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv64 · $(date -u +%Y-%m-%d) · VO r61 + logos" >> setup/missions/DONE.md
git add jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv64: VO r61 + logos"
push

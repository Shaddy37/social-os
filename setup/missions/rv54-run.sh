#!/usr/bin/env bash
# Mission rv54 (Nov 16): Puck VO for reel 54 (Craft Anything, Kinetic) + real README images, app icon and repo page shots.
set -u
M=rv54; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts
R=https://raw.githubusercontent.com/storytold/craft-anything/main
for f in docs/images/project-website.png docs/images/make.png docs/images/project-game.png docs/images/workbench.png assets/app-icon/hicolor/256x256/apps/ai.storyteller.craft-anything.png; do
  n=ca_$(basename "$f"); curl -fsSL "$R/$f" -o "/tmp/tts/$n" && say "GOT $n $(stat -c %s /tmp/tts/$n)" || say "MISS $f"
done
curl -fsSL "https://github.com/storytold.png?size=256" -o /tmp/tts/ca_storytold_avatar.png && say "GOT avatar" || say "MISS avatar"
curl -fsSL "https://api.github.com/repos/storytold/craft-anything" | python3 -c "import sys,json;d=json.load(sys.stdin);print('REPO stars',d.get('stargazers_count'),'forks',d.get('forks_count'),'created',d.get('created_at'),'license',(d.get('license') or {}).get('spdx_id'))" | tee -a "$LOG"
ls -la /tmp/tts 2>/dev/null | tee -a "$LOG"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/docshots.mjs jobs/docshots.json /tmp/tts 2>&1 | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv54 · $(date -u +%Y-%m-%d) · VO reel 54 + Craft Anything assets" >> setup/missions/DONE.md
git add jobs/docshots.json jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv54: VO reel 54 + Craft Anything assets"
push

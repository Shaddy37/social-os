#!/usr/bin/env bash
# Mission rv55 (Nov 16): Puck VO for reel 55 (pixelfx, Kinetic) + real README GIFs + real effect renders from the repo's own tools + logos for reel 54.
set -u
M=rv55; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts /tmp/px
R=https://raw.githubusercontent.com/patch-gg/pixelfx/main
for f in docs/readme/montage.gif docs/readme/acts.gif; do n=px_$(basename "$f"); curl -fsSL "$R/$f" -o "/tmp/tts/$n" && say "GOT $n $(stat -c %s /tmp/tts/$n)" || say "MISS $f"; done
curl -fsSL "https://github.com/patch-gg.png?size=256" -o /tmp/tts/px_patch_avatar.png && say "GOT patch avatar" || say "MISS patch avatar"
for s in rust githubcopilot googlegemini github; do curl -fsSL "https://cdn.simpleicons.org/$s" -o "/tmp/tts/logo_$s.svg" && say "GOT logo $s" || say "MISS logo $s"; done
curl -fsSL "https://api.github.com/repos/patch-gg/pixelfx" | python3 -c "import sys,json;d=json.load(sys.stdin);print('REPO stars',d.get('stargazers_count'),'forks',d.get('forks_count'),'created',d.get('created_at'),'license',(d.get('license') or {}).get('spdx_id'))" | tee -a "$LOG"
# real renders made by the repo's own tools
( cd /tmp/px && git clone -q --depth 1 https://github.com/patch-gg/pixelfx . && (npm install --no-audit --no-fund >/dev/null 2>&1 || true)
  ls tools | tr '\n' ' ' ; echo
  for e in fire/campfire ice/frost-nova lightning/lightning-strike pickups/coin-spin explosions/big-explosion arcane/magic-circle-cast; do
    n=$(echo $e | tr '/' '_'); timeout 120 node tools/render.mjs $e --sheet > /tmp/px/log_$n.txt 2>&1 && echo "RENDER OK $e" || { echo "RENDER FAIL $e"; tail -3 /tmp/px/log_$n.txt; }
  done
  timeout 120 node tools/render.mjs fire/torch --sheet --opts '{"palette": ["#102","#215","#43a","#8cf","#cff","#fff"]}' > /tmp/px/log_torch_blue.txt 2>&1 && echo "RENDER OK torch blue" || { echo "RENDER FAIL torch blue"; tail -3 /tmp/px/log_torch_blue.txt; }
  timeout 120 node tools/act.mjs melee/sword-slash --sheet > /tmp/px/log_act.txt 2>&1 && echo "ACT OK sword-slash" || { echo "ACT FAIL"; tail -3 /tmp/px/log_act.txt; }
  find . -path ./node_modules -prune -o \( -name '*.png' -o -name '*.json' -o -name '*.gif' \) -newer package.json -print 2>/dev/null | grep -v -E '^./(docs|gallery|src)/' | head -40
) 2>&1 | tee -a "$LOG"
cd /tmp/px && for f in $(find . -path ./node_modules -prune -o \( -name '*.png' -o -name '*.json' \) -newer package.json -print 2>/dev/null | grep -v -E '^./(docs|gallery|src|tools|skills)/' | head -30); do n=pxr_$(echo "$f" | sed 's#^\./##; s#/#_#g'); cp "$f" "/tmp/tts/$n"; done; cd - >/dev/null
ls -la /tmp/tts 2>/dev/null | tee -a "$LOG"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/docshots.mjs jobs/docshots.json /tmp/tts 2>&1 | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv55 · $(date -u +%Y-%m-%d) · VO reel 55 pixelfx + renders + logos" >> setup/missions/DONE.md
git add jobs/docshots.json jobs/tts.json setup/missions/DONE.md "$LOG"; git commit -qm "mission rv55: VO reel 55 + pixelfx renders"
push

#!/usr/bin/env bash
# Mission 50: the room fade-in left Oracle, Archive, Laws and Atelier washed out in screenshots. Slide only, no fade.
set -u
M=50; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
sed -i 's/@keyframes rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}/@keyframes rise{from{transform:translateY(6px)}to{transform:none}}/' dashboard/index.html
grep -c 'from{transform:translateY(6px)}' dashboard/index.html | sed 's/^/patched: /' | tee -a "$LOG"
(node dashboard/server.mjs > /tmp/srv.log 2>&1 &); sleep 2
mkdir -p /tmp/shots; CH=$(command -v google-chrome || command -v chromium)
shot() { "$CH" --headless=new --no-sandbox --hide-scrollbars --window-size=$2 --virtual-time-budget=8000 --screenshot=/tmp/shots/$1.png "http://localhost:4321/$3" >/dev/null 2>&1 && say "SHOT $1"; }
shot r3-oracle 1500,4300 "#oracle"; shot r4-archive 1500,1700 "#archive"; shot r5-laws 1500,1800 "#laws"; shot r2-atelier 1500,1400 "#atelier"
bash setup/missions/upload_clickup.sh /tmp/shots "$LOG"
echo "50 · $(date -u +%Y-%m-%d) · dashboard: no fade-in" >> setup/missions/DONE.md
git add dashboard/index.html setup/missions/DONE.md; git commit -qm "mission 50: dashboard rooms slide in, no fade"
git add "$LOG"; git commit -qm "mission 50: run log"
push

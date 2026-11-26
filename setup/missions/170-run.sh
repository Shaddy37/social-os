#!/usr/bin/env bash
# Memes are getting reposted without credit. Add a minimal "Shadab Shams" watermark (bottom-right, small, 60% ink)
# to every Facebook group meme on the board. Safe to re-run: marked files are skipped. Adds facebook/engine/watermark.py for new memes.
set -u
M=170; W=wm170; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
if [ "$OK" = 1 ]; then
  python3 -m pip install -q pillow 2>&1 | tail -1 | tee -a "$LOG"
  node $D/collect.cjs 2>&1 | tee -a "$LOG"
  if [ -s /tmp/wm-list.txt ]; then
    tr '\n' '\0' < /tmp/wm-list.txt | xargs -0 python3 facebook/engine/watermark.py > /tmp/wm-out.txt 2>/tmp/wm-err.txt
    say "WM margin $(grep -c '^margin' /tmp/wm-out.txt) | pill $(grep -c '^pill' /tmp/wm-out.txt) | already marked $(grep -c '^skip' /tmp/wm-out.txt) | errors $(grep -c Error /tmp/wm-err.txt)"
    grep -v Deprecation /tmp/wm-err.txt | head -5 | tee -a "$LOG"
    head -8 /tmp/wm-out.txt | sed 's/^/WM /' | tee -a "$LOG"
    echo "$M · $(date -u +%Y-%m-%d) · Shadab Shams watermark on every FB group meme" >> setup/missions/DONE.md
    git add -A dashboard/files facebook/engine/watermark.py facebook/engine/Inter.ttf $D setup/missions/DONE.md; git commit -qm "mission $M: watermark on FB group memes"; say "COMMITTED"
  else say "NOTHING FOUND, NOT COMMITTED"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

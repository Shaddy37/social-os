#!/usr/bin/env bash
# Fix: "All slides folder" links 404'd for every carousel (server refused folders). Patch server.mjs so folders open a gallery page
# with every slide + "Download all (.zip)", then click every carousel file link on the real dashboard and log what fails.
set -u
M=169; W=fix169; LOG=setup/missions/$M-run.log; D=setup/missions/$M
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
  say "--- link test BEFORE the fix"
  timeout 600 node $D/linktest.mjs 2>&1 | grep -v 'today files' | head -12 | tee -a "$LOG"
  cp dashboard/server.mjs /tmp/server.before.mjs
  node $D/patch.cjs 2>&1 | tee -a "$LOG"
  if node --check dashboard/server.mjs 2>>"$LOG"; then
    say "--- link test AFTER the fix"
    timeout 600 node $D/linktest.mjs 2>&1 | tee -a "$LOG"
    if grep -q 'LINKTEST zip 200 application/zip' "$LOG"; then
      echo "$M · $(date -u +%Y-%m-%d) · dashboard: folder links open a slides gallery + Download all zip" >> setup/missions/DONE.md
      git add dashboard/server.mjs $D setup/missions/DONE.md; git commit -qm "mission $M: folder links open a slides gallery + zip"; say "COMMITTED"
    else cp /tmp/server.before.mjs dashboard/server.mjs; say "NOT COMMITTED (zip check failed, server restored)"; fi
  else cp /tmp/server.before.mjs dashboard/server.mjs; say "NOT COMMITTED (syntax check failed, server restored)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

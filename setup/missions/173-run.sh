#!/usr/bin/env bash
# Folder links (All slides folder, MP4 version) now download a .zip on every piece, plus a View link.
# Repo source refs (threads/*.txt) show as text, not broken links. Adds npm run linkcheck and an old-server warning.
set -u
M=173; W=fix173; LOG=setup/missions/$M-run.log; D=setup/missions/$M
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
  cp dashboard/server.mjs /tmp/server.bak; cp dashboard/assets/app.js /tmp/app.bak; cp package.json /tmp/pkg.bak
  node $D/patch.cjs 2>&1 | tee -a "$LOG"; P=${PIPESTATUS[0]}
  node --check dashboard/server.mjs 2>&1 | tee -a "$LOG"; C1=${PIPESTATUS[0]}
  node --check dashboard/assets/app.js 2>&1 | tee -a "$LOG"; C2=${PIPESTATUS[0]}
  timeout 600 node dashboard/linkcheck.mjs 2>&1 | tee -a "$LOG"; L=${PIPESTATUS[0]}
  if [ "$P" = 0 ] && [ "$C1" = 0 ] && [ "$C2" = 0 ] && [ "$L" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · folder links download as zip, npm run linkcheck" >> setup/missions/DONE.md
    git add dashboard/server.mjs dashboard/assets/app.js dashboard/linkcheck.mjs package.json $D setup/missions/DONE.md; git commit -qm "mission $M: folder links download as zip + linkcheck"; say "COMMITTED"
  else cp /tmp/server.bak dashboard/server.mjs; cp /tmp/app.bak dashboard/assets/app.js; cp /tmp/pkg.bak package.json; rm -f dashboard/linkcheck.mjs; say "NOT COMMITTED (patch $P, checks $C1/$C2, linkcheck $L)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

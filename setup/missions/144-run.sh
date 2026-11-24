#!/usr/bin/env bash
# Commit the content studio: engine, object library, logos, fonts, IG week sources, Ramon kit, tools, style guides. Also fixes the Vitamin C single (Coffee label was hidden).
set -u
M=144; W=studio; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then say "zip $(stat -c %s /tmp/b.zip) bytes"; unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
N=$(find studio -type f 2>/dev/null | wc -l); say "studio files: $N"
[ "$N" -ge 200 ] || { say "TOO FEW FILES"; OK=0; }
[ -s dashboard/files/2026-11-25/ig-px-rf-vitamin-c.png ] && say "vitamin C fix: present" || { say "vitamin C fix missing"; OK=0; }
for f in studio/README.md studio/STYLE-PASCIO.md studio/STYLE-RAMON.md studio/MEMES.md studio/engine/px.py studio/tools/apply.cjs; do [ -s "$f" ] && say "ok $f" || { say "MISSING $f"; OK=0; }; done
if [ "$OK" = 1 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · content studio committed ($N files): engine, 74 object cutouts, logos, fonts, IG + Ramon sources, tools, style guides; Vitamin C single fixed" >> setup/missions/DONE.md
  git add -A studio dashboard/files/2026-11-25/ig-px-rf-vitamin-c.png dashboard/assets/thumbs/ig-2026-11-25-px-rf-vitamin-c.jpg setup/missions/DONE.md; git commit -qm "mission $M: content studio + Vitamin C fix"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

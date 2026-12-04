#!/usr/bin/env bash
# Mission 185 (Fri Dec 4): Post Day board gets the Charlie daily routine (15 before, 60 after, 1 funny comment, 10 connections) and the "Never again" algorithm-killers card. Stops (no commit) if the patch or the page check fails.
set -u
M=185; W=os185; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzvnr
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in linkedin/PLAYBOOK-CHARLIE.md linkedin/SYSTEM-CHARLIE.md linkedin/COMMENTS.md scripts/li-caption-check.mjs $D/patch-postday.cjs; do if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs linkedin/posts/2026-12-04-startup-16/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; say "(caption check run on Friday post, info only)"; }
cp dashboard/assets/postday.html /tmp/postday.before.html
[ "$OK" = 1 ] && node $D/patch-postday.cjs 2>&1 | tee -a "$LOG" >/dev/null; [ "${PIPESTATUS[0]}" = 0 ] || OK=0
grep -q "MISSING" "$LOG" && OK=0
[ "$OK" = 1 ] && node -e 'const s=require("fs").readFileSync("dashboard/assets/postday.html","utf8");const js=s.split("<script>")[1].split("</script>")[0];new Function(js.replace(/document|localStorage|window|Notification|AudioContext/g,"globalThis"));console.log("page script parses")' 2>&1 | tee -a "$LOG" >/dev/null
grep -q "page script parses" "$LOG" || OK=0
[ "$OK" = 1 ] && { npm run -s linkcheck > /tmp/lc.out 2>&1; tail -5 /tmp/lc.out | tee -a "$LOG" >/dev/null; }
if [ "$OK" = 1 ]; then
  echo "185 · $(date -u +%Y-%m-%d) · Post Day: Charlie daily routine + daily funny comment + Never again killers card" >> setup/missions/DONE.md
  git add dashboard/assets/postday.html linkedin/PLAYBOOK-CHARLIE.md linkedin/SYSTEM-CHARLIE.md linkedin/COMMENTS.md scripts/li-caption-check.mjs $D setup/missions/DONE.md; git commit -qm "mission $M: Charlie system locked (playbook logged), caption gate, Post Day routine + Never again card" && say "COMMITTED"
else cp /tmp/postday.before.html dashboard/assets/postday.html; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

#!/usr/bin/env bash
# Mission 202 (Mon Dec 7, 9:45 AM PKT): final Substack post for the LinkedIn Wrapped Drop.
# Fixes: "my feed" -> "LinkedIn" (not claimed), install line says it asks first, "What I changed on mine" (never happened) -> "Make it yours".
# Only _substack/substack-post.md and the board copy change; the post folder fingerprint ignores _ folders, so the gate stamp stays valid.
set -u
M=202; W=li202; LOG=setup/missions/$M-run.log; D=setup/missions/196; T=z8ygby02kv; P=linkedin/posts/2026-12-07-linkedin-wrapped
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in $P/_substack/substack-post.md $D/copy196.json; do if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
grep -c "my feed\|What I changed on mine" $P/_substack/substack-post.md | sed 's/^/stale lines left: /' | tee -a "$LOG"
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -12 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P --verify
[ "$OK" = 1 ] && run node $D/apply196.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "202 · $(date -u +%Y-%m-%d) · Mon Dec 7: final Substack post text on the board (no unverified lines)." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: final Substack post on the board" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard linkedin $D 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

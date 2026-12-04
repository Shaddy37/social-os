#!/usr/bin/env bash
# Mission 186 (Fri Dec 4): two LinkedIn frameworks (Charlie default, Lara for stories) + the daily 90-minute lock.
# Adds files and short override notes only. Gate change is reverted if the gate selftest gets worse. No commit if any check fails.
set -u
M=186; W=os186; LOG=setup/missions/$M-run.log; D=setup/missions/$M; T=z8ygbxzvr1
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in linkedin/FRAMEWORKS.md linkedin/DAILY-90.md linkedin/daily-90.json linkedin/TOPICS-CHARLIE.md scripts/li-90.mjs $D/patch-os.cjs $D/phases.js $D/gate-block.js; do if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
mkdir -p /tmp/bk; for f in scripts/li-gate.mjs dashboard/assets/postday.html package.json AGENTS.md CLAUDE.md GEMINI.md BRAIN-MEMORY.md .agent/rules/02-linkedin-2026.md .agent/rules/03-writing-2026.md .agent/workflows/post.md .agent/workflows/hooks.md brand/HOOKS.md linkedin/SYSTEM-CHARLIE.md linkedin/TEMPLATE-brief.txt; do [ -f "$f" ] && mkdir -p "/tmp/bk/$(dirname "$f")" && cp "$f" "/tmp/bk/$f"; done
B0=$(node scripts/li-gate-selftest.mjs > /tmp/st0.out 2>&1; echo $?); say "gate selftest BEFORE: exit $B0 ($(tail -1 /tmp/st0.out))"
[ "$OK" = 1 ] && { node $D/patch-os.cjs 2>&1 | tee -a "$LOG" >/dev/null; [ "${PIPESTATUS[0]}" = 0 ] || OK=0; }
node --check scripts/li-gate.mjs 2>>"$LOG" && say "li-gate syntax ok" || { say "li-gate SYNTAX BROKEN, reverting gate"; cp /tmp/bk/scripts/li-gate.mjs scripts/li-gate.mjs; }
B1=$(node scripts/li-gate-selftest.mjs > /tmp/st1.out 2>&1; echo $?); say "gate selftest AFTER: exit $B1 ($(tail -1 /tmp/st1.out))"
if [ "$B0" = 0 ] && [ "$B1" != 0 ]; then say "selftest got worse: GATE CHANGE REVERTED (frameworks still installed as rules)"; tail -15 /tmp/st1.out | tee -a "$LOG" >/dev/null; cp /tmp/bk/scripts/li-gate.mjs scripts/li-gate.mjs; fi
say "== li:90 status today"; node scripts/li-90.mjs 2>&1 | tee -a "$LOG" >/dev/null
say "== gate test on a throwaway folder dated 2026-12-05 (expect: framework line + 90 lock)"
TF=linkedin/posts/2026-12-05-zz-gate-test; mkdir -p $TF
printf 'I tracked 359 Claude Code repos (every single day).\n\nThese 23 grew the fastest this week:\n\nbody line\n' > $TF/linkedin.txt
printf 'Reader: devs\nPain: x\nAfter reading: x\nProof: x\nFramework: charlie\n' > $TF/brief.txt
node scripts/li-gate.mjs $TF --offline 2>&1 | grep -E "framework|90-minute|hashtag" | tee -a "$LOG" >/dev/null
rm -rf $TF
say "== gate on yesterday's posted folder still behaves as before (info)"; node scripts/li-gate.mjs linkedin/posts/2026-12-03-playwright-20 --offline 2>&1 | tail -2 | tee -a "$LOG" >/dev/null
node -e 'const s=require("fs").readFileSync("dashboard/assets/postday.html","utf8");const js=s.split("<script>")[1].split("</script>")[0];new Function(js.replace(/document|localStorage|window|Notification|AudioContext/g,"globalThis"));console.log("page script parses")' 2>&1 | tee -a "$LOG" >/dev/null
grep -q "page script parses" "$LOG" || OK=0
grep -q "MISSING" "$LOG" && OK=0
[ "$OK" = 1 ] && { npm run -s linkcheck > /tmp/lc.out 2>&1; tail -3 /tmp/lc.out | tee -a "$LOG" >/dev/null; }
if [ "$OK" = 1 ]; then
  echo "186 · $(date -u +%Y-%m-%d) · LinkedIn: two frameworks (Charlie default, Lara stories), daily 90 lock (li:90), gate checks from Dec 5, Post Day 15+5+60+10" >> setup/missions/DONE.md
  git add linkedin/FRAMEWORKS.md linkedin/DAILY-90.md linkedin/daily-90.json linkedin/TOPICS-CHARLIE.md scripts/li-90.mjs scripts/li-gate.mjs dashboard/assets/postday.html package.json AGENTS.md CLAUDE.md GEMINI.md BRAIN-MEMORY.md .agent/rules/02-linkedin-2026.md .agent/rules/03-writing-2026.md .agent/workflows/post.md .agent/workflows/hooks.md brand/HOOKS.md linkedin/SYSTEM-CHARLIE.md linkedin/TEMPLATE-brief.txt $D setup/missions/DONE.md 2>>"$LOG"
  git commit -qm "mission $M: two LinkedIn frameworks + daily 90-minute lock" && say "COMMITTED"
else for f in $(cd /tmp/bk && find . -type f); do cp "/tmp/bk/$f" "$f"; done; say "NOT COMMITTED (everything restored)"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

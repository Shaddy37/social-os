#!/usr/bin/env bash
# Mission 184 (Fri Dec 4): READ ONLY scout. Prints board.json keys, the daily plan, and where the Laws room and Post Day reminders read from, so mission 185 can add the daily comment schedule and the algorithm-killer reminders safely.
set -u
M=184; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M SCOUT, $(date -u +'%Y-%m-%d %H:%M') UTC"
node -e '
const b=JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));
console.log("TOP KEYS:", Object.keys(b).join(", "));
for (const k of Object.keys(b)) { const v=b[k]; const t=Array.isArray(v)?"array("+v.length+")":typeof v; let s=JSON.stringify(v); if(k==="pieces"||k==="items") s=s.slice(0,300); console.log("\n== "+k+" ["+t+"] "+s.length+" chars"); console.log(s.slice(0,1800)); }
' 2>&1 | tee -a "$LOG" >/dev/null
say ""; say "== index.html mentions of laws / rules / reminders / plan (line: text, first 40)"
grep -n -i -E "laws|reminder|dontdo|killers|plan\.|manual" dashboard/index.html | cut -c1-220 | head -40 | tee -a "$LOG" >/dev/null
say ""; say "== assets with laws/postday/checklist in the name"
ls dashboard/assets | grep -i -E "law|postday|check|remind|rule" | tee -a "$LOG" >/dev/null
say ""; say "== postday.html mentions of comments / counters (first 25)"
grep -n -i -E "comment|counter|localStorage" dashboard/assets/postday.html 2>/dev/null | cut -c1-200 | head -25 | tee -a "$LOG" >/dev/null
say ""; say "== top-level docs that look like laws"
ls | tee -a "$LOG" >/dev/null
say "SCOUT DONE (no board changes)"
git add "$LOG"; git commit -qm "mission $M: scout log"; push

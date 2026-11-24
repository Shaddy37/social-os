#!/usr/bin/env bash
# Shadab, Nov 24 3:36 PM: "i need to upload now". Move the plugin store LinkedIn piece (mission 145) from Thu Nov 26 to today.
set -u
M=145b; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase --autostash origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node - <<'JS' 2>&1 | tee -a "$LOG"; R=${PIPESTATUS[0]}
const fs=require('fs');const F='dashboard/board.json';const raw=fs.readFileSync(F,'utf8');
const ind=(raw.match(/^\{\n( +)/)||[,' '])[1].length;const b=JSON.parse(raw);
const p=(b.pieces||[]).find(x=>x.id==='2026-11-24-claude-plugin-store-36-plugins-in-6-fold');
if(!p){console.log('PIECE NOT FOUND');process.exit(1)}
const was=p.due;p.due='2026-11-24';if(was&&was!=='2026-11-24')p.moved_from=was;
fs.writeFileSync(F,JSON.stringify(b,null,ind)+'\n');
console.log('MOVED '+p.id+' due '+was+' -> '+p.due+' | tabs: '+Object.keys(p.status||{}).join(', '));
JS
if [ "$R" = 0 ]; then echo "$M · $(date -u +%Y-%m-%d) · plugin store LinkedIn post moved to today" >> setup/missions/DONE.md; git add dashboard/board.json setup/missions/DONE.md; git commit -qm "mission $M: plugin store post moved to today"; say COMMITTED; else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

#!/usr/bin/env bash
# Mission 51: ticks were stamped in UTC, so 11:20 PM showed as 6:20 PM. Stamp local time and fix tonight's ticks (+5h, PKT).
set -u
M=51; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
sed -i 's/new Date().toISOString().slice(0, 16)/new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 16)/g' dashboard/assets/app.js
say "local stamps: $(grep -c 'getTimezoneOffset() \* 6e4).toISOString().slice(0, 16)' dashboard/assets/app.js)"
node --check dashboard/assets/app.js && say "SYNTAX OK"
python3 - <<'PY' | tee -a "$LOG"
import json, datetime
f='dashboard/board.json'; b=json.load(open(f)); n=0
for p in b['pieces']:
    for k,v in (p.get('posted') or {}).items():
        if v.startswith('2026-11-12T18:'):
            p['posted'][k]=(datetime.datetime.fromisoformat(v)+datetime.timedelta(hours=5)).strftime('%Y-%m-%dT%H:%M'); n+=1
json.dump(b,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
print('shifted', n, 'ticks to Pakistan time')
PY
echo "51 · $(date -u +%Y-%m-%d) · dashboard ticks in local time" >> setup/missions/DONE.md
git add dashboard/assets/app.js dashboard/board.json setup/missions/DONE.md; git commit -qm "mission 51: ticks in local time"
git add "$LOG"; git commit -qm "mission 51: run log"
push

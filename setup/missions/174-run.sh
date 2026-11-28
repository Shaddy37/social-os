#!/usr/bin/env bash
# Save the viral Claude pencil memes as style references for the FB lane.
set -u
M=174; LOG=setup/missions/$M-run.log; OUT=facebook/library/meme-refs/2026-11-claude-pencil
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p "$OUT"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/z8ygbxweyb" -o /tmp/task.json || say "TASK FETCH FAILED"
node -e 'const t=require("/tmp/task.json");const seen={};for(const a of (t.attachments||[]).sort((x,y)=>(+y.date)-(+x.date))){const n=a.title||"";if(/^fbg?-meme-claude-.*[.]png$/.test(n)&&!seen[n]){seen[n]=1;console.log(a.url+" "+n)}}' > /tmp/refs.txt
N=0
while read -r U NAME; do [ -z "$U" ] && continue; if curl -fsSL -o "$OUT/$NAME" "$U" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o "$OUT/$NAME" "$U"; then N=$((N+1)); say "ref saved $NAME"; else say "ref FAILED $NAME"; fi; done < /tmp/refs.txt
say "refs saved: $N"
python3 -c "import ast;ast.parse(open('facebook/engine/meme2panel.py').read())" && say "meme2panel.py syntax ok" || say "meme2panel.py SYNTAX ERROR"
git add -A "$OUT"; git commit -qm "mission $M: Claude pencil meme refs" && say "COMMITTED"
git add "$LOG"; git commit -qm "mission $M: run log"; push

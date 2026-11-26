#!/usr/bin/env bash
# Threads th3 (Nov 26): Shadab rejected the stick-figure memes (same format every day).
# Removes every 'Threads meme:' piece from the board + old meme files, then adds 61 memes built on 24 REAL templates
# (Nov 26 to Jan 25, no template twice in 14 days). Bundle threads-th3.zip: meme JPGs, specs, templates, meme engine v3,
# day files with the new meme blocks, threads/README.md meme rules, threads/plan-th3.tsv.
set -u
M=th3; W=threads-th3; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then say "downloaded"; else say "DOWNLOAD FAILED"; OK=0; fi
[ "$OK" = 1 ] || { say "NOT COMMITTED"; git add "$LOG"; git commit -qm "mission $M: run log"; push; exit 0; }

say "--- remove the stick-figure memes"
node -e '
const fs=require("fs");const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));
const old=b.pieces.filter(p=>p.type==="threads"&&/^Threads meme:/.test(p.title||""));
for(const p of old){if(p.thumb){try{fs.unlinkSync("dashboard/"+p.thumb)}catch{}}}
b.pieces=b.pieces.filter(p=>!old.includes(p));
fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n");console.log("removed "+old.length+" old meme pieces");' 2>&1 | tee -a "$LOG"
git rm -rq --ignore-unmatch threads/memes dashboard/files/threads/memes dashboard/files/threads/2026-11-26/t2-meme-ai-launch-day.png
rm -rf threads/memes dashboard/files/threads/memes
unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }

say "--- gates"
python3 -m pip install --quiet --disable-pip-version-check pillow 2>&1 | tail -1
python3 scripts/threads_meme.py threads/memes/2026-11-26-drake.json /tmp/meme-smoke.jpg 2>&1 | tail -1 | tee -a "$LOG"
node scripts/threads-check.mjs --selftest 2>&1 | tail -1 | tee -a "$LOG"
node scripts/threads-check.mjs 2>&1 | tail -1 | tee -a "$LOG"
node scripts/threads-check.mjs 2>&1 | grep -q ' 0 fail' || { say "THREADS CHECK FAILED"; OK=0; }
python3 - <<'PY' 2>&1 | tee -a "$LOG"
import json,glob
ts=[json.load(open(f))['template'] for f in sorted(glob.glob('threads/memes/*.json'))]
last={};bad=[]
for i,t in enumerate(ts):
    if t in last and i-last[t]<14: bad.append(t)
    last[t]=i
print(f'memes: {len(ts)}, templates: {len(set(ts))}, repeats inside 14 days: {len(bad)}')
PY

say "--- board"
N=0; MISS=0
while IFS=$'\t' read -r kind day title main note texts repo; do
  if [ ! -f "$main" ]; then MISS=$((MISS+1)); say "MISSING $main"; continue; fi
  out=$(node dashboard/add.mjs --type threads --platforms threads --title "$title" --made "$day" --main "$main" --thumb "$main" --texts "$texts" --note "$note" --format threads 2>&1 | tail -1)
  case "$out" in ADDED*|*"already on the board"*) N=$((N+1));; *) say "ADD FAILED $title: $out";; esac
done < threads/plan-th3.tsv
say "new memes on the board: $N/61 (missing image: $MISS)"
timeout 180 node scripts/board-check.mjs 2>&1 | tail -3 | tee -a "$LOG"

if [ "$OK" = 1 ] && [ "$N" = 61 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · Threads: stick-figure memes replaced by 61 real-template memes (24 formats, Nov 26 to Jan 25)" >> setup/missions/DONE.md
  git add -A dashboard/board.json dashboard/assets/thumbs threads scripts/threads_meme.py brand/assets/meme-templates setup/missions/DONE.md
  git add -f dashboard/files/threads
  git commit -qm "mission $M: Threads memes on real templates ($N/61)"; say "COMMITTED"
else say "NOT COMMITTED"; git checkout -q -- dashboard/board.json 2>/dev/null; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

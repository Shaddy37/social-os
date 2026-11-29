#!/usr/bin/env bash
# Mission "reel": render list reels from studio/list-reels/specs on GitHub's computers and put them on the board.
# jobs/mission.json: {"mission": "reel", "specs": ["ship", "brain"], "slots": ["Mon Nov 30, 1:00 PM PKT", "Mon Nov 30, 8:00 PM PKT"]}
set -u
M=reel; LOG=setup/missions/$M-run.log; R=studio/list-reels
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
sudo apt-get install -y -qq libcairo2 ffmpeg > /dev/null 2>&1 < /dev/null; say "ffmpeg $(ffmpeg -version 2>/dev/null | head -1 | cut -c1-30)"
pip install -q -r $R/requirements.txt < /dev/null 2>&1 | tail -2 | tee -a "$LOG"
export REEL_WORK=/tmp/reelwork; rm -rf /tmp/up_reel; mkdir -p /tmp/up_reel "$REEL_WORK"
SPECS=$(node -p 'require("./jobs/mission.json").specs.join(" ")')
declare -A IDS
for S in $SPECS; do
  ID=$(node -e '
    const fs=require("fs"),s=JSON.parse(fs.readFileSync("'$R'/specs/'$S'.json")),b=require("./dashboard/board.json");
    if(s.board_id && !b.pieces.some(p=>p.id===s.board_id)) {console.log(s.board_id);process.exit(0)}
    if(s.board_id && b.pieces.some(p=>p.id===s.board_id)) {console.log(s.board_id+":update");process.exit(0)}
    const n=Math.max(...b.pieces.filter(p=>/^reel-\d+$/.test(p.id)).map(p=>+p.id.slice(5)))+1; s.board_id="reel-"+n;
    fs.writeFileSync("'$R'/specs/'$S'.json",JSON.stringify(s,null,1)); console.log(s.board_id)' < /dev/null)
  IDS[$S]=$ID; ID0=${ID%%:*}; KW=$(node -p 'require("./'$R'/specs/'$S'.json").keyword')
  say "== $S -> $ID"
  timeout 1500 python3 $R/make_reel.py $S all < /dev/null 2>&1 | grep -v "^  " | tee -a "$LOG"
  if [ -f "$REEL_WORK/out/$S.mp4" ]; then cp "$REEL_WORK/out/$S.mp4" "/tmp/up_reel/$ID0-$KW.mp4"; cp "$REEL_WORK/out/cap-$ID0.zip" /tmp/up_reel/; mkdir -p $R/pages; cp "$REEL_WORK/out/$S.reels-entry.ts" $R/pages/; else say "$S RENDER FAILED"; fi
done
bash setup/missions/upload_clickup.sh /tmp/up_reel "$LOG" || say "UPLOAD HAD FAILURES"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
i=0
for S in $SPECS; do
  ID=${IDS[$S]}; ID0=${ID%%:*}; KW=$(node -p 'require("./'$R'/specs/'$S'.json").keyword'); TITLE=$(node -p 'require("./'$R'/specs/'$S'.json").title')
  WORLD=$(node -p 'require("./'$R'/specs/'$S'.json").world'); SLOT=$(node -p '(require("./jobs/mission.json").slots||[])['$i']||""'); i=$((i+1))
  MU=$(url "$ID0-$KW.mp4"); [ -z "$MU" ] && { say "$S no uploaded mp4, skip board"; continue; }
  if [[ "$ID" == *":update" ]]; then node dashboard/add.mjs --id "$ID0" --update yes --main "$MU" --captions "$REEL_WORK/out/$S-c/c" < /dev/null | tee -a "$LOG"
  else node dashboard/add.mjs --type reel --id "$ID0" --title "$TITLE ($KW)" --made "$(date -u +%F)" --main "$MU" --captions "$REEL_WORK/out/$S-c/c" --style "$WORLD" \
        --note "List reel, $WORLD world. Keyword $KW: DM https://gopickstack.com/reels/$S. Post after that page is live." < /dev/null | tee -a "$LOG"; fi
  node $R/tools/board_dm.mjs "$S" "$SLOT" < /dev/null | tee -a "$LOG"
  echo "- $ID0 $KW: $TITLE ($WORLD world)" >> instagram/USED.md
done
bash studio/list-reels/tools/localize.sh 2>&1 | tee -a "$LOG"
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; grep -E "failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard $R/specs $R/pages instagram/USED.md "$LOG"; git commit -qm "mission $M: $SPECS"; say COMMITTED; else say "LINKCHECK not clean"; git checkout -- dashboard; git add "$LOG"; git commit -qm "mission $M: log"; fi
push

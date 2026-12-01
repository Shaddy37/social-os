#!/usr/bin/env bash
# Mission fx1 (Dec 1): reels 100,102-135 had ClickUp attachment links as their main file. ClickUp serves those
# only to a logged-in browser, so the board download saved a login page as .mp4. This copies the real mp4s
# (faststart) into dashboard/files/<made>/<id>.mp4 and points each card at the local file.
set -u
M=fx1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 8; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/fx && mkdir -p /tmp/fx
i=0
for U in "https://search.clickup-sg.com/workspaces/9018822343/files/VPR7Ofa-1Lq0HkyNtnH5_npCleY858bugPL2Uzs_vJ0" "https://search.clickup-sg.com/workspaces/9018822343/files/__TMabQULetVeT-AppJBzDT1-986IPKdzwDAfUFO4zk" "https://search.clickup-sg.com/workspaces/9018822343/files/HZiTd9rpfTQf-sGvv5J8Mg3REmIW0CWRM8S1fU2F28Q"; do
  i=$((i+1)); curl -fsSL --retry 3 --max-time 600 "$U" -o /tmp/fx/p$i.zip < /dev/null && unzip -qo /tmp/fx/p$i.zip -d /tmp/fx/mp4 && say "pack $i ok $(stat -c%s /tmp/fx/p$i.zip)" || say "pack $i FAILED"
done
ok=0; bad=0
for F in /tmp/fx/mp4/reel-*.mp4; do
  ID=$(basename "$F" .mp4)
  if ! head -c 12 "$F" | grep -q ftyp; then say "SKIP $ID not mp4"; bad=$((bad+1)); continue; fi
  MADE=$(node -e 'const b=require("./dashboard/board.json");const p=b.pieces.find(x=>x.id===process.argv[1]);console.log(p?(p.made||"2026-11-28"):"")' "$ID" < /dev/null)
  if [ -z "$MADE" ]; then say "SKIP $ID not on board"; bad=$((bad+1)); continue; fi
  D=dashboard/files/$MADE; mkdir -p "$D"; cp "$F" "$D/$ID.mp4"
  ffmpeg -v error -y -ss 0.3 -i "$D/$ID.mp4" -frames:v 1 -vf scale=540:-2 -q:v 3 "/tmp/thumb-$ID.jpg" < /dev/null
  if node dashboard/add.mjs --id "$ID" --update yes --main "files/$MADE/$ID.mp4" --thumb "/tmp/thumb-$ID.jpg" < /dev/null >> /tmp/add.log 2>&1; then ok=$((ok+1)); else say "UPDATE FAIL $ID: $(tail -1 /tmp/add.log)"; bad=$((bad+1)); fi
done
say "LOCALIZED $ok, problems $bad"
node -e 'const b=require("./dashboard/board.json");const r=b.pieces.filter(p=>p.type==="reel"&&/^https?:/i.test((p.files||{}).main||""));console.log("reels still on remote links: "+r.length+(r.length?" "+r.map(p=>p.id).join(","):""))' < /dev/null | tee -a "$LOG"
printf '%s\n' '' 'Dec 1 rule: every reel main is a local file in dashboard/files/<made>/<id>.mp4. Never point a card at a ClickUp attachment link (it downloads a login page).' >> studio/list-reels/README.md
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio/list-reels "$LOG"; git commit -qm "mission $M: real mp4 files for reels on the board (no more ClickUp login pages)"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

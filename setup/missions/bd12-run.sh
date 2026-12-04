#!/usr/bin/env bash
# Mission bd12 (Dec 4): add reels 141-147 (VISION ROBOT TRADE SLIDES GPU UNLIMITED DIRECTOR) to the board.
# Real mp4 files stored in dashboard/files/2026-12-04 (no ClickUp links), thumb + captions from the packs,
# DM reply + posting slot (Dec 19-22, 1 PM / 8 PM PKT), schedule + USED log. Linkcheck, commit.
set -u
M=bd12; J=jobs/bd12.json; LOG=setup/missions/$M-run.log; MADE=2026-12-04
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/p /tmp/pk*.zip; mkdir -p /tmp/p
k=0
for U in "https://search.clickup-sg.com/workspaces/9018822343/files/psUZvmIkaNrqQyPEWkj32RLecvsoSVfZO2drMCE8tQc" "https://search.clickup-sg.com/workspaces/9018822343/files/8Lm0Q-SBiYrAvXsnQVqhY2ueE0Tos9J3_N4GqqZrWlI" "https://search.clickup-sg.com/workspaces/9018822343/files/5z04MAUra-MCbo41k5LZL9GRiFsMSsrTyMIDNgmXT8A"; do
  k=$((k+1)); curl -fsSL --retry 3 "$U" -o /tmp/pk$k.zip < /dev/null || say "pack $k download FAILED"
  unzip -qo /tmp/pk$k.zip -d /tmp/p && say "pack $k ok $(stat -c%s /tmp/pk$k.zip) bytes"
done
ls /tmp/p | tee -a "$LOG"
D=dashboard/files/$MADE; mkdir -p "$D"
N_ALL=$(node -p "require('./$J').length")
ok=0
for i in $(seq 0 $((N_ALL-1))); do
  g() { node -e 'const d=require("./'$J'")[+process.argv[1]];console.log(d[process.argv[2]])' $i "$1" < /dev/null; }
  ID=$(g id); KEY=$(g key); S=/tmp/p/$ID
  if ! head -c 12 "$S/$ID.mp4" 2>/dev/null | grep -q ftyp; then say "$ID mp4 missing or not a video"; continue; fi
  if [ "$(head -c 2 $S/thumb.jpg | od -An -tx1 | tr -d ' ')" != "ffd8" ]; then say "$ID thumb not JPEG"; continue; fi
  cp "$S/$ID.mp4" "$D/$ID.mp4"
  node dashboard/add.mjs --type reel --id "$ID" --title "$(g title)" --made $MADE --main "files/$MADE/$ID.mp4" --captions "$S/c" --thumb "$S/thumb.jpg" \
    --duration "$(g dur)" --style "$(g style)" --note "$(g note)" < /dev/null 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const d=require("./'$J'")[+process.argv[1]];const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));
    const p=b.pieces.find(x=>x.id===d.id); if(!p){console.log("no piece "+d.id);process.exit(1);}
    const label=`DM reply (when someone comments ${d.key})`; p.copy=p.copy||{};
    for(const plat of ["instagram","tiktok"]){const arr=(p.copy[plat]=p.copy[plat]||[]);const j=arr.findIndex(e=>/^DM reply/.test(e.label));const e={label,text:d.dm};if(j>=0)arr[j]=e;else arr.push(e);}
    p.dm={keyword:d.key,text:d.dm}; p.slot=d.slot; p.note=`POST ${d.slot}. `+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");
    fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n"); console.log("DM + slot "+d.id+" | "+d.slot+" | main "+(p.files||{}).main);' $i < /dev/null 2>&1 | tee -a "$LOG"
  ok=$((ok+1))
done
say "REELS ADDED $ok of $N_ALL"
node -e 'const d=require("./'$J'");console.log("\n## Dec 19 to Dec 22 (added Dec 4)\n"+d.map(x=>`- ${x.slot}: ${x.id} ${x.key} (${x.title.replace(/ \([A-Z0-9]+\)$/,"")})`).join("\n"))' >> instagram/reels/SCHEDULE.md
node -e 'const d=require("./'$J'");console.log("\n## Reels Dec 4\n"+d.map(x=>`- ${x.id} ${x.key}: ${x.title.replace(/ \([A-Z0-9]+\)$/,"")} (world ${x.style})`).join("\n"))' >> instagram/USED.md
printf '%s\n' '- reel-141 VISION snake · reel-142 ROBOT level_map · reel-143 TRADE bookshelf · reel-144 SLIDES rocket · reel-145 GPU keyboard · reel-146 UNLIMITED explainer (story reel, ref-style hook) · reel-147 DIRECTOR director (story reel, Lemo-Opuscar films CC BY 4.0)' >> studio/list-reels/WORLDS.md
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio/list-reels instagram "$LOG"; git commit -qm "mission $M: reels 141-147 on the board as real mp4s with thumbs, captions, DM replies and Dec 19-22 slots"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

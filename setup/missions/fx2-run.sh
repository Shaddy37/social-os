#!/usr/bin/env bash
# Mission fx2 (Dec 1): fx1 copied the real mp4s into dashboard/files but the card update failed (no ffmpeg on runner for thumbs).
# Point each card at its local file (thumb untouched), then audit every remaining remote reel link: does it download a real mp4?
set -u
M=fx2; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 8; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
ok=0; bad=0
for F in dashboard/files/*/reel-1[0-3][0-9].mp4; do
  [ -f "$F" ] || continue
  ID=$(basename "$F" .mp4); REL=${F#dashboard/}
  if node dashboard/add.mjs --id "$ID" --update yes --main "$REL" < /dev/null >> /tmp/add.log 2>&1; then ok=$((ok+1)); else
    node -e 'const fs=require("fs");const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));const p=b.pieces.find(x=>x.id===process.argv[1]);if(!p)process.exit(1);p.files=p.files||{};p.files.main=process.argv[2];fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n");' "$ID" "$REL" < /dev/null && { ok=$((ok+1)); say "direct-set $ID ($(tail -1 /tmp/add.log))"; } || { bad=$((bad+1)); say "FAIL $ID"; }
  fi
done
say "POINTED $ok local, problems $bad"
node -e 'const b=require("./dashboard/board.json");for(const id of ["reel-102","reel-105","reel-116","reel-135"]){const p=b.pieces.find(x=>x.id===id);console.log(id+" main = "+(p&&p.files&&p.files.main))}' < /dev/null | tee -a "$LOG"
say "--- audit of remaining remote reel links (one real download test per host)"
node -e 'const b=require("./dashboard/board.json");const r=b.pieces.filter(p=>p.type==="reel"&&/^https?:/i.test((p.files||{}).main||""));const h={};for(const p of r){const u=new URL(p.files.main);(h[u.host]=h[u.host]||[]).push(p.id+"\t"+p.files.main)}for(const k in h)console.log(k+"\t"+h[k].length+"\t"+h[k][0])' < /dev/null > /tmp/hosts.tsv
while IFS=$'\t' read -r HOST N ID URL; do
  rm -f /tmp/x; curl -sSL --max-time 60 -r 0-2047 "$URL" -o /tmp/x < /dev/null; T=$(head -c 12 /tmp/x | grep -q ftyp && echo REAL_MP4 || echo "NOT_MP4 ($(head -c 30 /tmp/x | tr -dc '[:print:]'))")
  say "$HOST | $N reels | sample $ID | $T"
done < /tmp/hosts.tsv
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard "$LOG"; git commit -qm "mission $M: reels 100-135 play from local mp4s"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

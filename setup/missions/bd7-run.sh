#!/usr/bin/env bash
# Mission bd7 (Nov 29): clean up after bd6 and fix the real cause of the blank reel cards.
# Real cause: reels 108-116 were added without --thumb (older reels all have one). Their mains are ClickUp links like every other reel.
# 1) Undo bd6: files it added under dashboard/files are deleted, files it modified are restored from the commit before it.
# 2) Thumbnails: thumb-reel-1NN.jpg from the Music Inbox task -> add.mjs --thumb for reels 108-116 (JPEG checked).
# 3) Diagnose one main link (headers only) so we know what the board gets. Linkcheck, commit.
set -u
M=bd7; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
C=$(git log --grep "reels playable on the board" -n1 --format=%H)
say "bd6 commit: ${C:-NOT FOUND}"
if [ -n "$C" ]; then
  git diff --name-status "$C^" "$C" -- dashboard/files > /tmp/bd6.txt
  say "bd6 touched: $(grep -c '^A' /tmp/bd6.txt) added, $(grep -c '^M' /tmp/bd6.txt) modified"
  while read -r S P; do
    if [ "$S" = "A" ]; then git rm -q "$P"; elif [ "$S" = "M" ]; then git checkout "$C^" -- "$P"; say "restored $P"; fi
  done < /tmp/bd6.txt
fi
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
ok=0
for N in 108 109 110 111 112 113 114 115 116; do
  ID=reel-$N; U=$(url "thumb-$ID.jpg")
  if [ -z "$U" ]; then say "$ID thumb MISSING on task"; continue; fi
  rm -f /tmp/t.jpg; curl -fsSL "$U" -o /tmp/t.jpg < /dev/null
  if [ "$(head -c 2 /tmp/t.jpg | od -An -tx1 | tr -d ' ')" != "ffd8" ]; then say "$ID thumb download is not a JPEG ($(stat -c%s /tmp/t.jpg 2>/dev/null) bytes)"; continue; fi
  node dashboard/add.mjs --id "$ID" --update yes --thumb /tmp/t.jpg < /dev/null 2>&1 | tee -a "$LOG"; ok=$((ok+1))
done
say "THUMBS SET $ok of 9"
MU=$(node -p 'const p=require("./dashboard/board.json").pieces.find(x=>x.id==="reel-108");(p.files||{}).main||""')
say "reel-108 main host: $(echo "$MU" | cut -d/ -f3)"
say "reel-108 main headers: $(curl -sIL "$MU" < /dev/null | grep -iE '^(HTTP|content-type|content-disposition|content-length)' | tr '\r\n' '  ' | cut -c1-300)"
say "reels >= 99 without thumb: $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel"&&/^reel-\d+$/.test(p.id)&&+p.id.slice(5)>=99&&!p.thumb).map(p=>p.id).join(",")||"none"')"
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK|failing" /tmp/lc.log | head -2 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio/list-reels "$LOG"; git commit -qm "mission $M: thumbnails for reels 108-116, bd6 junk removed"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

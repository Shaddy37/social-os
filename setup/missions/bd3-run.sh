#!/usr/bin/env bash
# Mission bd3 (Nov 28): add reel-108 LEARN, reel-109 COLLEGE, reel-110 DESIGN (Puck VO, CC0 beds, keyword CTA).
# Swap mains on reel-100 and reel-102..107 to the versions with a CC0 music bed. Count reels on the board. Linkcheck, commit.
set -u
M=bd3; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
say "task attachments: $(node -p '(require("/tmp/task.json").attachments||[]).length')"
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
say "reels on board BEFORE: $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel").length')"
added=0
for ROW in \
  "reel-108|reel-108-LEARN.mp4|25 free GitHub repos to learn AI (LEARN)|LEARN|learn|25|47|Level Map" \
  "reel-109|reel-109-COLLEGE.mp4|30 free GitHub repos better than college (COLLEGE)|COLLEGE|college|30|56|Bookshelf" \
  "reel-110|reel-110-DESIGN.mp4|20 free repos that make your app look expensive (DESIGN)|DESIGN|design|20|33|App Upgrade"; do
  IFS='|' read -r ID MP4 TITLE KW ANC N DUR STY <<< "$ROW"
  MU=$(url "$MP4"); ZU=$(url "cap-$ID.zip")
  if [ -z "$MU" ] || [ -z "$ZU" ]; then say "$ID MISSING urls main=$([ -n "$MU" ] && echo y || echo n) zip=$([ -n "$ZU" ] && echo y || echo n)"; continue; fi
  rm -rf /tmp/c3/$ID; mkdir -p /tmp/c3/$ID
  curl -fsSL "$ZU" -o /tmp/c3/$ID/p.zip < /dev/null && (cd /tmp/c3/$ID && unzip -oq p.zip) < /dev/null || { say "$ID CAPTION ZIP FAIL"; continue; }
  timeout 120 node dashboard/add.mjs --type reel --id "$ID" --title "$TITLE" --made 2026-11-28 --main "$MU" --captions /tmp/c3/$ID/c --duration "$DUR" --style "$STY" --note "Winner format (30 plugins style), $STY world. Gemini Puck VO, CC0 bed. Keyword CTA: comment $KW, DM https://gopickstack.com/reels/$ANC ($N links). Post only after that page is live." < /dev/null 2>&1 | tee -a "$LOG"
  added=$((added+1))
done
sw=0
for ID in reel-100 reel-102 reel-103 reel-104 reel-105 reel-106 reel-107; do
  MU=$(url "music-$ID.mp4")
  if [ -z "$MU" ]; then say "$ID MISSING music mp4"; continue; fi
  timeout 120 node dashboard/add.mjs --id "$ID" --update yes --main "$MU" < /dev/null 2>&1 | tee -a "$LOG"
  node -e 'const fs=require("fs");const f="dashboard/board.json";const b=JSON.parse(fs.readFileSync(f,"utf8"));const p=b.pieces.find(x=>x.id===process.argv[1]);if(p&&p.note){p.note=p.note.replace(/ ?(Stand-in voice, )?[Nn]o music: add your own track\.?/g,"").trim()+" Now has a CC0 music bed (Nov 28).";fs.writeFileSync(f,JSON.stringify(b,null,1)+"\n")}' "$ID" < /dev/null
  sw=$((sw+1))
done
say "ADDED $added of 3, MUSIC SWAPPED $sw of 7"
say "reels on board AFTER: $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel").length')"
say "highest reel ids: $(node -p 'require("./dashboard/board.json").pieces.map(p=>p.id).filter(i=>/^reel-\d+$/.test(i)).map(i=>+i.slice(5)).sort((a,b)=>b-a).slice(0,5).join(",")')"
git add "$LOG"; git commit -qm "mission $M: progress log" || true
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK|failing" /tmp/lc.log | head -3 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard "$LOG"; git commit -qm "mission $M: reels 108-110 + music mains"; say COMMITTED; else say "LINKCHECK not clean, board not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git checkout -- dashboard; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

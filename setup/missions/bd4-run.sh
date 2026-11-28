#!/usr/bin/env bash
# Mission bd4 (Nov 28): add reel-111 PYTHON (Snake), reel-112 TERMINAL (Keyboard), reel-113 STACK (Card Binder).
# Log the 6 Nov 28 winner-format topics in instagram/USED.md. Linkcheck, commit.
set -u
M=bd4; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
added=0
for ROW in \
  "reel-111|reel-111-PYTHON.mp4|25 Python libraries that feel like cheating (PYTHON)|PYTHON|python|25|33|Snake Game" \
  "reel-112|reel-112-TERMINAL.mp4|20 terminal tools that make you look like a hacker (TERMINAL)|TERMINAL|terminal|20|28|Keyboard" \
  "reel-113|reel-113-STACK.mp4|25 free repos to build your own AI agent (STACK)|STACK|stack|25|35|Card Binder"; do
  IFS='|' read -r ID MP4 TITLE KW ANC N DUR STY <<< "$ROW"
  MU=$(url "$MP4"); ZU=$(url "cap-$ID.zip")
  if [ -z "$MU" ] || [ -z "$ZU" ]; then say "$ID MISSING urls main=$([ -n "$MU" ] && echo y || echo n) zip=$([ -n "$ZU" ] && echo y || echo n)"; continue; fi
  rm -rf /tmp/c4/$ID; mkdir -p /tmp/c4/$ID
  curl -fsSL "$ZU" -o /tmp/c4/$ID/p.zip < /dev/null && (cd /tmp/c4/$ID && unzip -oq p.zip) < /dev/null || { say "$ID CAPTION ZIP FAIL"; continue; }
  timeout 120 node dashboard/add.mjs --type reel --id "$ID" --title "$TITLE" --made 2026-11-28 --main "$MU" --captions /tmp/c4/$ID/c --duration "$DUR" --style "$STY" --note "Winner format, $STY world. Gemini Puck VO, CC0 bed. Keyword CTA: comment $KW, DM https://gopickstack.com/reels/$ANC ($N links). Post only after that page is live." < /dev/null 2>&1 | tee -a "$LOG"
  added=$((added+1))
done
say "ADDED $added of 3"
say "reels on board: $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel").length')"
cat >> instagram/USED.md <<'EOT'

## Nov 28: winner-format list reels (30 plugins style, one unique world each)
- reel-108 LEARN: 25 free GitHub repos to learn AI, 5 levels (Level Map world)
- reel-109 COLLEGE: 30 free GitHub repos better than college, 6 shelves (Bookshelf world)
- reel-110 DESIGN: 20 free repos that make your app look expensive (App Upgrade world)
- reel-111 PYTHON: 25 Python libraries that feel like cheating (Snake Game world)
- reel-112 TERMINAL: 20 terminal tools that make you look like a hacker (Keyboard world)
- reel-113 STACK: 25 free repos to build your own AI agent (Card Binder world)
- Worlds used, do not reuse back to back: Level Map, Bookshelf, App Upgrade, Snake Game, Keyboard, Card Binder.
EOT
git add "$LOG" instagram/USED.md; git commit -qm "mission $M: progress log + USED.md" || true
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "failing" /tmp/lc.log | head -2 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard "$LOG"; git commit -qm "mission $M: reels 111-113"; say COMMITTED; else say "LINKCHECK not clean, board not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git checkout -- dashboard; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

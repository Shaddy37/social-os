#!/usr/bin/env bash
# Mission bd5 (Nov 28): add reel-114 SHIP (Rocket Launch), reel-115 SECURE (Vault Door), reel-116 BRAIN (Pinboard).
set -u
M=bd5; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
added=0
for ROW in \
  "reel-114|reel-114-SHIP.mp4|20 free repos to ship a SaaS this weekend (SHIP)|SHIP|ship|20|30|Rocket Launch" \
  "reel-115|reel-115-SECURE.mp4|20 free tools that make you very hard to hack (SECURE)|SECURE|secure|20|27|Vault Door" \
  "reel-116|reel-116-BRAIN.mp4|25 free apps to build a second brain (BRAIN)|BRAIN|brain|25|34|Pinboard"; do
  IFS='|' read -r ID MP4 TITLE KW ANC N DUR STY <<< "$ROW"
  MU=$(url "$MP4"); ZU=$(url "cap-$ID.zip")
  if [ -z "$MU" ] || [ -z "$ZU" ]; then say "$ID MISSING urls main=$([ -n "$MU" ] && echo y || echo n) zip=$([ -n "$ZU" ] && echo y || echo n)"; continue; fi
  rm -rf /tmp/c5/$ID; mkdir -p /tmp/c5/$ID
  curl -fsSL "$ZU" -o /tmp/c5/$ID/p.zip < /dev/null && (cd /tmp/c5/$ID && unzip -oq p.zip) < /dev/null || { say "$ID CAPTION ZIP FAIL"; continue; }
  timeout 120 node dashboard/add.mjs --type reel --id "$ID" --title "$TITLE" --made 2026-11-28 --main "$MU" --captions /tmp/c5/$ID/c --duration "$DUR" --style "$STY" --note "Winner format, $STY world. Gemini Puck VO, CC0 bed. Keyword CTA: comment $KW, DM https://gopickstack.com/reels/$ANC ($N links). Post only after that page is live." < /dev/null 2>&1 | tee -a "$LOG"
  added=$((added+1))
done
say "ADDED $added of 3"
say "reels on board: $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel").length')"
cat >> instagram/USED.md <<'EOT'
- reel-114 SHIP: 20 free repos to ship a SaaS this weekend (Rocket Launch world)
- reel-115 SECURE: 20 free tools that make you very hard to hack (Vault Door world)
- reel-116 BRAIN: 25 free apps to build a second brain (Pinboard world)
- Worlds used so far: Level Map, Bookshelf, App Upgrade, Snake Game, Keyboard, Card Binder, Rocket Launch, Vault Door, Pinboard.
EOT
git add "$LOG" instagram/USED.md; git commit -qm "mission $M: progress log + USED.md" || true
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "failing" /tmp/lc.log | head -2 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard "$LOG"; git commit -qm "mission $M: reels 114-116"; say COMMITTED; else say "LINKCHECK not clean, board not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git checkout -- dashboard; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

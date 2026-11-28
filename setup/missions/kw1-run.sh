#!/usr/bin/env bash
# Mission kw1 (Nov 28, retry): reels now end on "Comment KEYWORD" and the DM points to gopickstack.com/reels#{anchor}.
# Updates 7 board pieces in place (new main mp4 + keyword captions), keeps their statuses, adds DM link notes
# to reel-100 (ANIMATE) and reel-101 (STARS). Then linkcheck (with a timeout), commit.
set -u
M=kw1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN (retry), $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
say "task attachments: $(node -p '(require("/tmp/task.json").attachments||[]).length')"
url() { node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title===process.argv[1]);a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' "$1" < /dev/null; }
ok=0
for ROW in \
  "reel-99|30-best-claude-plugins-PLUGINS.mp4|PLUGINS|plugins|30" \
  "reel-102|20-ai-coding-agents-AGENTS.mp4|AGENTS|agents|20" \
  "reel-103|8-free-apps-replace-subscriptions-FREE.mp4|FREE|free|8" \
  "reel-104|8-free-tools-run-ai-offline-OFFLINE.mp4|OFFLINE|offline|8" \
  "reel-105|20-free-ai-creator-tools-CREATOR.mp4|CREATOR|creator|20" \
  "reel-106|8-free-tools-replace-saas-bill-SAAS.mp4|SAAS|saas|8" \
  "reel-107|8-free-mac-apps-MAC.mp4|MAC|mac|8"; do
  IFS='|' read -r ID MP4 KW ANC N <<< "$ROW"
  MU=$(url "$MP4"); ZU=$(url "kw-$ID.zip")
  if [ -z "$MU" ] || [ -z "$ZU" ]; then say "$ID MISSING urls main=$([ -n "$MU" ] && echo y || echo n) zip=$([ -n "$ZU" ] && echo y || echo n)"; continue; fi
  rm -rf /tmp/kw/$ID; mkdir -p /tmp/kw/$ID
  if ! curl -fsSL "$ZU" -o /tmp/kw/$ID/p.zip < /dev/null; then say "$ID ZIP DOWNLOAD FAIL"; continue; fi
  (cd /tmp/kw/$ID && unzip -oq p.zip) < /dev/null || { say "$ID UNZIP FAIL"; continue; }
  timeout 120 node dashboard/add.mjs --id "$ID" --update yes --main "$MU" --captions /tmp/kw/$ID/c --note "Keyword CTA: comment $KW, DM https://gopickstack.com/reels#$ANC ($N links). Stand-in voice, no music: add your own track." < /dev/null 2>&1 | tee -a "$LOG"
  ok=$((ok+1))
done
timeout 120 node dashboard/add.mjs --id reel-101 --update yes --note "Keyword CTA: comment STARS, DM https://gopickstack.com/reels#stars (9 links)." < /dev/null 2>&1 | tee -a "$LOG"
timeout 120 node dashboard/add.mjs --id reel-100 --update yes --note "Keyword CTA: comment ANIMATE, DM https://gopickstack.com/reels#animate (10 prompts). No music: add your own track." < /dev/null 2>&1 | tee -a "$LOG"
say "UPDATED reels with new mp4: $ok of 7"
git add "$LOG"; git commit -qm "mission $M: progress log" || true
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK|failing" /tmp/lc.log | head -3 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard "$LOG"; git commit -qm "mission $M: 7 reels on keyword CTA + DM link notes"; say COMMITTED; git add "$LOG"; git commit -qm "mission $M: run log" || true; else say "LINKCHECK not clean, board not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git checkout -- dashboard; git add "$LOG"; git commit -qm "mission $M: run log" || true; fi
push

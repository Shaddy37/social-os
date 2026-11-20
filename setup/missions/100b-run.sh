#!/usr/bin/env bash
# Mission 100b (Fri Nov 20): 2 FB group memes (Production is down vs Compacting conversation; Claude Code with 1 skill vs all 30)
# via dashboard/add-fb.mjs + X tab (3 posts, 19:00 / 21:00 / 23:00) on the carousel and both singles + FB USED / MEMES rows.
set -u
M=100b; LOG=setup/missions/$M-run.log; D=setup/missions/100b
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m100b.zip "$URL"; then say "zip $(stat -c %s /tmp/m100b.zip) bytes"; unzip -oq /tmp/m100b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
for f in facebook/library/posts/2026-11-20-compacting-panic/card.png facebook/library/posts/2026-11-20-thirty-skills/card.png facebook/library/posts/2026-11-20-compacting-panic/v1.txt facebook/library/posts/2026-11-20-thirty-skills/v3.txt x/X-posts-2026-11-20.txt $D/fb-spec.json $D/x100b.json $D/apply100b.cjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node dashboard/add-fb.mjs $D/fb-spec.json 2>&1 | tee -a "$LOG"
  node $D/apply100b.cjs 2>&1 | tee -a "$LOG"
  for id in fb-2026-11-20-compacting-panic fb-2026-11-20-thirty-skills; do say "FINAL $id on board: $(node -e 'const b=require("./dashboard/board.json");const p=b.pieces.find(q=>q.id===process.argv[1]);console.log(p?("yes | tabs "+Object.keys(p.status).join(",")+" | file "+require("fs").existsSync("dashboard/"+p.files.main.replace(/^\//,""))):"NO")' $id)"; done
  echo "100b · $(date -u +%Y-%m-%d) · Nov 20 FB group memes (compacting panic, thirty skills) + 3 X posts" >> setup/missions/DONE.md
  git add -A dashboard facebook x setup/missions/100b setup/missions/DONE.md; git commit -qm "mission 100b: Nov 20 FB memes + X posts"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 100b: run log"; push

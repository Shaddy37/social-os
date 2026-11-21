#!/usr/bin/env bash
# Mission 102 (Sat Nov 21): 2 FB group memes (Learning to code in 2026 arrow chain; How I read docs over the years)
# via dashboard/add-fb.mjs + FB USED / MEMES rows.
set -u
M=102; LOG=setup/missions/$M-run.log; D=setup/missions/102
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m102.zip "$URL"; then say "zip $(stat -c %s /tmp/m102.zip) bytes"; unzip -oq /tmp/m102.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
for f in facebook/library/posts/2026-11-21-learning-loop/card.png facebook/library/posts/2026-11-21-docs-years/card.png facebook/library/posts/2026-11-21-learning-loop/v1.txt facebook/library/posts/2026-11-21-docs-years/v3.txt $D/fb-spec.json $D/apply102.cjs; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node dashboard/add-fb.mjs $D/fb-spec.json 2>&1 | tee -a "$LOG"
  node $D/apply102.cjs 2>&1 | tee -a "$LOG"
  for id in fb-2026-11-21-learning-loop fb-2026-11-21-docs-years; do say "FINAL $id on board: $(node -e 'const b=require("./dashboard/board.json");const p=b.pieces.find(q=>q.id===process.argv[1]);console.log(p?("yes | tabs "+Object.keys(p.status).join(",")+" | file "+require("fs").existsSync("dashboard/"+p.files.main.replace(/^\//,""))):"NO")' $id)"; done
  echo "102 · $(date -u +%Y-%m-%d) · Nov 21 FB group memes (learning loop, docs over the years)" >> setup/missions/DONE.md
  git add -A dashboard facebook setup/missions/102 setup/missions/DONE.md; git commit -qm "mission 102: Nov 21 FB memes"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 102: run log"; push

#!/usr/bin/env bash
# Mission 106 (Sat Nov 21): 3 extra FB group memes (nine-oh-four, prompts-hour-3, alarm-159) via dashboard/add-fb.mjs + USED/MEMES rows.
set -u
M=106; LOG=setup/missions/$M-run.log; D=setup/missions/106
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m106.zip "$URL"; then say "zip $(stat -c %s /tmp/m106.zip) bytes"; unzip -oq /tmp/m106.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
for s in nine-oh-four prompts-hour-3 alarm-159; do for f in card.png v1.txt v3.txt; do p=facebook/library/posts/2026-11-21-$s/$f; if [ -s "$p" ]; then say "OK $p $(stat -c %s "$p") bytes"; else say "MISSING $p"; OK=0; fi; done; done
for f in $D/fb-spec.json $D/apply106.cjs $D/used.json; do if [ -s "$f" ]; then say "OK $f"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node dashboard/add-fb.mjs $D/fb-spec.json 2>&1 | tee -a "$LOG"
  node $D/apply106.cjs 2>&1 | tee -a "$LOG"
  for id in fb-2026-11-21-nine-oh-four fb-2026-11-21-prompts-hour-3 fb-2026-11-21-alarm-159; do say "FINAL $id on board: $(node -e 'const b=require("./dashboard/board.json");const p=b.pieces.find(q=>q.id===process.argv[1]);console.log(p?("yes | tabs "+Object.keys(p.status).join(",")+" | file "+require("fs").existsSync("dashboard/"+p.files.main.replace(/^\//,""))):"NO")' $id)"; done
  echo "106 · $(date -u +%Y-%m-%d) · 3 extra Nov 21 FB group memes (9:04 AM, prompts hour 3, alarm 1:59)" >> setup/missions/DONE.md
  git add -A dashboard facebook setup/missions/106 setup/missions/DONE.md; git commit -qm "mission 106: 3 extra Nov 21 FB memes"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 106: run log"; push

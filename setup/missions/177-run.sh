#!/usr/bin/env bash
# Re-make the 4 news cards with the sticker headshot and upload them (plus an avatar preview) to the ClickUp task.
set -u
M=177; LOG=setup/missions/$M-run.log; OUT=facebook/posts/2026-11-29-xcards; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 -c "import PIL" 2>/dev/null || pip install -q pillow 2>&1 | tail -1
python3 -c "from PIL import Image; im=Image.open('brand/assets/face.png'); print('face.png', im.size, im.mode)" 2>&1 | tee -a "$LOG"
python3 facebook/engine/xcard/face.py "$OUT" setup/missions/175/cards 2>&1 | tee -a "$LOG"
cp /tmp/avatar-preview.png "$OUT/_avatar-preview.png" 2>/dev/null
for f in "$OUT"/*.png; do curl -s -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment" -o /tmp/r.json; say "$(basename $f) $(node -e 'const r=require("/tmp/r.json");console.log((r.id||"no-id")+" "+(r.url||JSON.stringify(r).slice(0,200)))')"; done
rm -f "$OUT/_avatar-preview.png"
git add -A "$OUT" facebook/engine/xcard; git commit -qm "mission $M: news cards with sticker headshot" && say "COMMITTED"
git add "$LOG"; git commit -qm "mission $M: run log"; push

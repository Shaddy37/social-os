#!/usr/bin/env bash
# Mission 110a (Sun Nov 22): asset kit for the month-ahead IG batch (Nov 23 to Dec 22).
# Zips every logo already in the repo + a fresh simple-icons pack + the profile photo, uploads the zip to the ClickUp Music Inbox task for Brain.
set -u
M=110a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/kit/repo /tmp/kit/si /tmp/kit/photo
cp -r brand/assets/logos/. /tmp/kit/repo/ 2>/dev/null; say "repo logos $(find /tmp/kit/repo -type f | wc -l)"
cp instagram/library/profile/profile-sticker.png /tmp/kit/photo/ 2>/dev/null && say "photo ok"
ok=0; bad=0
for s in $(cat $D/simpleicons.txt); do
  if curl -fsSL -o "/tmp/kit/si/$s.svg" "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then ok=$((ok+1)); else rm -f "/tmp/kit/si/$s.svg"; bad=$((bad+1)); say "SI_FAIL $s"; fi
done
say "SI ok $ok fail $bad"
curl -fsSL -o /tmp/kit/si/_hex.json "https://cdn.jsdelivr.net/npm/simple-icons@latest/_data/simple-icons.json" && say "hex data ok" || say "hex data FAIL"
(cd /tmp/kit && zip -qr /tmp/kit-$M.zip .) && say "zip $(stat -c %s /tmp/kit-$M.zip) bytes"
c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/kit-$M.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
[ "$c" = "200" ] && say "UPLOADED kit-$M.zip $(node -e 'try{console.log(require("/tmp/up.json").url||"")}catch(e){}')" || say "UPLOAD FAIL http $c"
git add "$LOG"; git commit -qm "mission $M: run log"; push

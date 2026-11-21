#!/usr/bin/env bash
# Template for the logos + live stars mission (copy to setup/missions/NNNa-run.sh, put repos.txt in setup/missions/NNNa/).
# Runs on GitHub (internet). Writes REPO {json} lines (live stars, archived flag, renamed full_name) into the log,
# downloads owner avatars + simple-icons SVGs, zips them and uploads the zip to the ClickUp Music Inbox task for Brain.
set -u
M=${M:-NNNa}; LOG=setup/missions/$M-run.log; T=z8ygbxweyb; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/lg/av /tmp/lg/si
while read -r r; do [ -z "$r" ] && continue; o=${r%%/*}
  j=$(curl -fsSL "https://api.github.com/repos/$r" 2>/dev/null)
  if [ -n "$j" ]; then echo "$j" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const j=JSON.parse(s);console.log("REPO "+JSON.stringify({r:j.full_name,stars:j.stargazers_count,archived:j.archived,pushed:j.pushed_at,desc:(j.description||"").slice(0,160)}))})' | tee -a "$LOG"; else say "REPO_FAIL $r"; fi
  [ -f "/tmp/lg/av/$o.png" ] || { curl -fsSL -o "/tmp/lg/av/$o.png" "https://github.com/$o.png?size=240" && say "AV $o" || say "AV_FAIL $o"; }
done < $D/repos.txt
for s in $(cat $D/simpleicons.txt 2>/dev/null); do
  curl -fsSL -o "/tmp/lg/si/$s.svg" "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg" && say "SI $s" || { rm -f "/tmp/lg/si/$s.svg"; say "SI_FAIL $s"; }
done
(cd /tmp/lg && zip -qr /tmp/logos-$M.zip av si) && say "zip $(stat -c %s /tmp/logos-$M.zip) bytes"
c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/logos-$M.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
[ "$c" = "200" ] && say "UPLOADED logos-$M.zip $(node -e 'try{console.log(require("/tmp/up.json").url||"")}catch(e){}')" || say "UPLOAD FAIL http $c"
git add "$LOG"; git commit -qm "mission $M: run log"; push

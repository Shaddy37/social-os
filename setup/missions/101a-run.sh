#!/usr/bin/env bash
# Mission 101a (Fri Nov 20, for Sat Nov 21 carousel): the Brain sandbox has no internet. For every repo in
# setup/missions/101a/repos.txt: live star count + description from the GitHub API (written into the log as JSON lines),
# the owner's GitHub avatar, and simple-icons brand SVGs for the brands whose repo owner is a person. Zip -> ClickUp
# Music Inbox task (z8ygbxweyb) so Brain can load it. Nothing else changes.
set -u
M=101a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb; D=setup/missions/101a
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/lg/av /tmp/lg/si; AUTH=(); [ -n "${GITHUB_TOKEN:-}" ] && AUTH=(-H "Authorization: Bearer $GITHUB_TOKEN")
while read -r r; do [ -z "$r" ] && continue; o=${r%%/*}
  j=$(curl -fsSL "${AUTH[@]}" "https://api.github.com/repos/$r" 2>/dev/null)
  if [ -n "$j" ]; then echo "$j" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const j=JSON.parse(s);console.log("REPO "+JSON.stringify({r:j.full_name,stars:j.stargazers_count,archived:j.archived,pushed:j.pushed_at,desc:(j.description||"").slice(0,160)}))})' | tee -a "$LOG"; else say "REPO_FAIL $r"; fi
  [ -f "/tmp/lg/av/$o.png" ] || { curl -fsSL -o "/tmp/lg/av/$o.png" "https://github.com/$o.png?size=240" && say "AV $o $(stat -c %s /tmp/lg/av/$o.png)" || say "AV_FAIL $o"; }
done < $D/repos.txt
for s in figma slack google gmail googledrive notion github supabase stripe mongodb cloudflare vercel linear sentry playwright googlechrome elevenlabs anthropic claude terraform amazonwebservices diagramsdotnet n8n; do
  if curl -fsSL -o "/tmp/lg/si/$s.svg" "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then say "SI $s $(stat -c %s /tmp/lg/si/$s.svg)"; else rm -f "/tmp/lg/si/$s.svg"; say "SI_FAIL $s"; fi
done
(cd /tmp/lg && zip -qr /tmp/logos-101a.zip av si) && say "zip $(stat -c %s /tmp/logos-101a.zip) bytes"
if [ -z "${CLICKUP_TOKEN:-}" ]; then say "NO CLICKUP_TOKEN"; else
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/logos-101a.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then say "UPLOADED logos-101a.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
fi
git add "$LOG"; git commit -qm "mission 101a: run log"; push

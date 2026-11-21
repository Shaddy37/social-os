#!/usr/bin/env bash
# Mission 104a (Sat Nov 21): fetch real logos (simple-icons SVG + GitHub org avatars as fallback) for the
# "pick your AI dev kit" single, zip, upload to the ClickUp Music Inbox task so Brain can load them.
set -u
M=104a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/k/si /tmp/k/av
for s in googlegemini anthropic claude openai deepseek zedindustries cursor neovim vscodium visualstudiocode firebase neon mongodb supabase cloudflare vercel netlify railway render flydotio githubcopilot windsurf; do
  if curl -fsSL -o "/tmp/k/si/$s.svg" "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then say "SI $s $(stat -c %s /tmp/k/si/$s.svg)"; else rm -f "/tmp/k/si/$s.svg"; say "SI MISS $s"; fi
done
for o in google-gemini zed-industries cursor neovim microsoft firebase neondatabase vercel netlify railwayapp NousResearch sst; do
  if curl -fsSL -o "/tmp/k/av/$o.png" "https://github.com/$o.png?size=240"; then say "AV $o $(stat -c %s /tmp/k/av/$o.png)"; else say "AV MISS $o"; fi
done
for s in googlegemini zedindustries cursor neovim visualstudiocode firebase neon mongodb vercel netlify railway; do
  c=$(curl -fsSL "https://cdn.jsdelivr.net/npm/simple-icons@latest/_data/simple-icons.json" 2>/dev/null | node -e 'let d="";process.stdin.on("data",x=>d+=x).on("end",()=>{try{const j=JSON.parse(d);const a=(j.icons||j);const s=process.argv[1];const f=a.find(i=>(i.slug||"")===s||i.title.toLowerCase().replace(/[^a-z0-9]/g,"")===s);console.log(f?f.hex:"")}catch(e){console.log("")}})' $s); say "HEX $s $c"; break; done
curl -fsSL -o /tmp/k/si-data.json "https://cdn.jsdelivr.net/npm/simple-icons@latest/_data/simple-icons.json" && say "si-data $(stat -c %s /tmp/k/si-data.json)" || say "si-data MISS"
(cd /tmp/k && zip -qr /tmp/kit-104a.zip .) && say "zip $(stat -c %s /tmp/kit-104a.zip) bytes"
if [ -z "${CLICKUP_TOKEN:-}" ]; then say "NO CLICKUP_TOKEN"; else
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/kit-104a.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then say "UPLOADED kit-104a.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
fi
git add "$LOG"; git commit -qm "mission 104a: run log"; push

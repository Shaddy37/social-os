#!/usr/bin/env bash
# Mission 114a (Mon Nov 23): real maker logos (Hugging Face org avatars + simple-icons) for the LinkedIn GIF.
set -u
M=114a; LOG=setup/missions/$M-run.log; T=z8ygbxweyb
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/k/hf /tmp/k/si /tmp/k/gh
for o in thinkingmachines RadixArk sarvamai danish-foundation-models nvidia; do
  u=$(curl -fsSL "https://huggingface.co/api/organizations/$o/avatar" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{console.log(JSON.parse(s).avatarUrl||"")}catch(e){console.log("")}})')
  case "$u" in /*) u="https://huggingface.co$u";; esac
  if [ -n "$u" ] && curl -fsSL -o /tmp/k/hf/$o.img "$u"; then say "HF $o $(stat -c %s /tmp/k/hf/$o.img) $(file -b --mime-type /tmp/k/hf/$o.img) $u"; else say "HF-MISS $o"; fi
done
for g in thinking-machines-lab sarvamai radixark; do curl -fsSL -o /tmp/k/gh/$g.png "https://github.com/$g.png?size=240" && say "GH $g $(stat -c %s /tmp/k/gh/$g.png)" || { rm -f /tmp/k/gh/$g.png; say "GH-MISS $g"; }; done
for s in apple nvidia huggingface llama ollama; do curl -fsSL -o /tmp/k/si/$s.svg "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg" && say "SI $s" || { rm -f /tmp/k/si/$s.svg; say "SI-MISS $s"; }; done
(cd /tmp/k && zip -qr /tmp/kit-114a.zip .) && say "zip $(stat -c %s /tmp/kit-114a.zip) bytes"
c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: ${CLICKUP_TOKEN:-}" -F "attachment=@/tmp/kit-114a.zip" "https://api.clickup.com/api/v2/task/$T/attachment")
if [ "$c" = "200" ]; then say "UPLOADED kit-114a.zip $(node -e 'try{const j=require("/tmp/up.json");console.log(j.url||j.id||"")}catch(e){}')"; else say "UPLOAD FAIL http $c $(head -c 200 /tmp/up.json)"; fi
git add "$LOG"; git commit -qm "mission 114a: run log"; push

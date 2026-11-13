#!/usr/bin/env bash
# Mission 52 (Nov 13): real brand logos for TEMPLATES-VIRAL (T1 to T4). Simple Icons (CC0 data, brand marks belong to their owners).
# Saves brand/assets/logos/si/<slug>.svg (brand colour) and uploads a zip to the ClickUp inbox task for Brain.
set -u
M=52; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=brand/assets/logos/si; mkdir -p $D
for s in claude anthropic openai perplexity googlegemini google elevenlabs framer raycast substack notion figma github githubcopilot vercel supabase cloudflare stripe cursor visualstudiocode windsurf replit lovable bolt v0 canva capcut obsidian linear slack discord docker python nodedotjs typescript react nextdotjs tailwindcss stackoverflow wordpress webflow dreamweaver adobephotoshop youtube instagram tiktok linkedin x meta huggingface ollama mistralai deepseek kaggle minecraft fortnite pubg roblox epicgames steam playstation xbox nintendoswitch angrybirds googleplay appstore apple android windows windowsxp microsoft intel nvidia amd notepadplusplus sublimetext vim gnubash zapier make; do
  if curl -fsSL --max-time 20 -o "$D/$s.svg" "https://cdn.simpleicons.org/$s"; then echo "ok $s" >> /tmp/l.txt; else rm -f "$D/$s.svg"; echo "missing $s" >> /tmp/l.txt; fi
done
say "got $(grep -c '^ok' /tmp/l.txt), missing: $(grep '^missing' /tmp/l.txt | cut -d' ' -f2 | tr '\n' ' ')"
mkdir -p /tmp/m52; (cd $D && zip -q /tmp/m52/logos-si.zip *.svg)
bash setup/missions/upload_clickup.sh /tmp/m52 "$LOG"
echo "52 · $(date -u +%Y-%m-%d) · Simple Icons logos for viral templates" >> setup/missions/DONE.md
git add $D setup/missions/DONE.md; git commit -qm "mission 52: brand logos (Simple Icons)"
git add "$LOG"; git commit -qm "mission 52: run log"
push

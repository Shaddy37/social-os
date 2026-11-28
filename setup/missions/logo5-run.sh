#!/usr/bin/env bash
# Mission logo5: download GitHub org avatars (512 px) + simple-icons brand SVGs for reels 5-7, zip, upload to the ClickUp inbox task.
set -u
M=logo5; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=/tmp/logos; rm -rf $D; mkdir -p $D/gh $D/si
for o in excalidraw Stirling-Tools toeverything vaultwarden dani-garcia penpot jellyfin nextcloud immich-app miroapp adobe makenotion bitwarden figma Netflix google ollama ggml-org open-webui Comfy-Org janhq Mintplex-Labs mudler go-skynet nomic-ai openai anomalyco anthropics google-gemini Aider-AI zed-industries cline continuedev TabbyML Kilo-Org OpenHands aaif-goose SWE-agent stitionai plandex-ai firecrawl onlook-dev dyad-sh stackblitz Nutlope; do
  if curl -fsSL -o "$D/gh/$o.png" "https://github.com/$o.png?size=512"; then echo "gh ok $o $(stat -c%s $D/gh/$o.png)" >> $D/list.txt; else echo "gh FAIL $o" >> $D/list.txt; rm -f "$D/gh/$o.png"; fi
done
for s in miro notion figma netflix googledrive googlephotos adobeacrobatreader adobe bitwarden vaultwarden 1password dropbox plex calendly ollama openai anthropic claude googlegemini zedindustries jellyfin nextcloud immich excalidraw penpot github chatgpt; do
  if curl -fsSL -o "$D/si/$s.svg" "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/$s.svg"; then echo "si ok $s" >> $D/list.txt; else echo "si FAIL $s" >> $D/list.txt; rm -f "$D/si/$s.svg"; fi
done
# repo logos straight from the projects (bigger, cleaner than avatars where they exist)
get() { curl -fsSL -o "$D/repo/$1" "$2" && echo "repo ok $1" >> $D/list.txt || { echo "repo FAIL $1" >> $D/list.txt; rm -f "$D/repo/$1"; }; }
mkdir -p $D/repo
get immich.svg https://raw.githubusercontent.com/immich-app/immich/main/design/immich-logo.svg
get stirling.svg https://raw.githubusercontent.com/Stirling-Tools/Stirling-PDF/main/docs/stirling.svg
get vaultwarden.svg https://raw.githubusercontent.com/dani-garcia/vaultwarden/main/resources/vaultwarden-icon.svg
get jellyfin.svg https://raw.githubusercontent.com/jellyfin/jellyfin-ux/master/branding/SVG/icon-transparent.svg
get comfy.png https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/comfyui_screenshot.png
cat $D/list.txt | tee -a "$LOG"
cd /tmp && zip -qr logo5-logos.zip logos && cd - >/dev/null
mkdir -p /tmp/up && cp /tmp/logo5-logos.zip /tmp/up/
bash setup/missions/upload_clickup.sh /tmp/up "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push

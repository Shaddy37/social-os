#!/usr/bin/env bash
# Mission 53 (Nov 13): mission 52 got only 3 logos (cdn.simpleicons.org). Try jsDelivr sources, colour first.
# Also: new Instagram account shadab.do.ai (watermark stays @shadabdoai, Shadab's call).
set -u
M=53; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=brand/assets/logos/web; mkdir -p $D
get() { # name then candidate URLs
  n=$1; shift
  for u in "$@"; do if curl -fsSL --max-time 20 -o "$D/$n.svg" "$u" && grep -q '<svg' "$D/$n.svg"; then echo "ok $n <- $u" >> /tmp/l.txt; return; fi; done
  rm -f "$D/$n.svg"; echo "missing $n" >> /tmp/l.txt
}
LH=https://cdn.jsdelivr.net/npm/@lobehub/icons-static-svg@latest/icons
SI=https://cdn.jsdelivr.net/npm/simple-icons@latest/icons
DI=https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg
for n in claude openai perplexity gemini notebooklm elevenlabs cursor githubcopilot deepseek mistral huggingface ollama suno gamma bolt lovable v0 replit windsurf grok meta kimi qwen midjourney runway kling higgsfield heygen; do
  get $n "$LH/$n-color.svg" "$LH/$n.svg" "$SI/$n.svg" "$DI/$n.svg"
done
for n in framer raycast substack notion figma github vercel supabase cloudflare stripe visualstudiocode canva capcut obsidian linear slack discord docker python nodedotjs typescript react nextdotjs tailwindcss stackoverflow wordpress webflow adobephotoshop adobedreamweaver youtube instagram tiktok linkedin x minecraft fortnite pubg roblox epicgames steam playstation xbox android apple windows windowsxp windows11 intel nvidia amd notepadplusplus sublimetext vim gnubash zapier googlechrome googledrive gmail spotify netflix whatsapp telegram; do
  get $n "$SI/$n.svg" "$DI/$n.svg" "$LH/$n-color.svg" "$LH/$n.svg"
done
for n in angry-birds subway-surfers fruit-ninja temple-run free-fire clash-of-clans candy-crush screen-studio opal; do get $n "$DI/$n.svg"; done
say "got $(grep -c '^ok' /tmp/l.txt), missing: $(grep '^missing' /tmp/l.txt | cut -d' ' -f2 | tr '\n' ' ')"
cp /tmp/l.txt $D/SOURCES.txt
mkdir -p /tmp/m53; (cd brand/assets/logos && zip -qr /tmp/m53/logos-all.zip . -i '*.svg' '*.png' '*.txt')
bash setup/missions/upload_clickup.sh /tmp/m53 "$LOG"
# new IG account
python3 - <<'PY' | tee -a "$LOG"
import json
f='data/watchlist.json'; w=json.load(open(f)); old=w['me'].get('instagram'); w['me']['instagram']='shadab.do.ai'; w['me']['instagram_old']=old
json.dump(w,open(f,'w'),indent=2,ensure_ascii=False); open(f,'a').write('\n'); print('watchlist me.instagram', old, '->', w['me']['instagram'])
PY
printf '\n## New account (Nov 13, 2026)\nShadab moved to https://www.instagram.com/shadab.do.ai/ because the old account (shadabdoai) still got near-zero views. Watermark stays **@shadabdoai** on every piece (his call). Warm-up week: profile complete, 1 post a day, normal scrolling and comments, then the full daily plan.\n' >> instagram/PROFILE.md
echo "53 · $(date -u +%Y-%m-%d) · logos from jsDelivr + new IG shadab.do.ai" >> setup/missions/DONE.md
git add $D data/watchlist.json instagram/PROFILE.md setup/missions/DONE.md; git commit -qm "mission 53: logos + new IG account"
git add "$LOG"; git commit -qm "mission 53: run log"
push

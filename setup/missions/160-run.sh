#!/usr/bin/env bash
# Save the new IG still-carousel format kit + rules (old object/headline template banned) to studio/still-carousels.
set -u
M=160; W=stillfmt; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("month-'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then
  unzip -oq /tmp/b.zip -d . && say "unzipped $(ls studio/still-carousels/formats | wc -l) format files"
  if [ -f instagram/STYLE.md ] || true; then printf '\n## Still carousels (Nov 25, 2026)\nOld template (objects on top + headline every slide) is BANNED. Every slide unique, rotate formats and audience level (beginner/pro/expert/humor). Rules + kit: studio/still-carousels/FORMATS.md\n' >> instagram/STYLE.md; fi
  echo "$M · $(date -u +%Y-%m-%d) · still carousel format kit + rules, template banned" >> setup/missions/DONE.md
  git add -A studio/still-carousels instagram/STYLE.md setup/missions/DONE.md; git commit -qm "mission $M: still carousel formats"; say COMMITTED
else say "DOWNLOAD FAILED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

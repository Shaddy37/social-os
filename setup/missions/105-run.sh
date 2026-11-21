#!/usr/bin/env bash
# Mission 105 (Sat Nov 21): 2 IG singles (if Claude Code had an App Store page; build your AI dev kit) + X tab,
# USED rows, and the Nov 21 singles rules appended to instagram/SINGLES-STYLE.md and brand/LEARNED.md.
set -u
M=105; LOG=setup/missions/$M-run.log; D=setup/missions/105
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m105.zip "$URL"; then say "zip $(stat -c %s /tmp/m105.zip) bytes"; unzip -oq /tmp/m105.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-21/ig-app-store-reviews.png dashboard/files/2026-11-21/ig-pick-your-kit.png dashboard/assets/thumbs/ig-2026-11-21-app-store-reviews.png dashboard/assets/thumbs/ig-2026-11-21-pick-your-kit.png $D/apply105.cjs $D/pieces105.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply105.cjs 2>&1 | tee -a "$LOG"
  cat >> instagram/SINGLES-STYLE.md <<'EOF'

## Nov 21, 2026 rules (Shadab)
- "why using same template the yesterday was same": never the same skeleton 2 days running. The headline-on-top + one hero card + punch line skeleton was used Nov 20 AND Nov 21 and got rejected. Rotate the family every day (STYLES-iampascio.md families: full-bleed app UI joke, pick-one grid, task-to-tool map, ranking/matrix, chart joke, this vs that).
- "never ever make the real style pic this is not my niche": NO real-photo scenes (the whiteboard photo with a marker chart was rejected). His niche = the AI builder's screen: real app UIs (App Store, terminal, iOS settings, GitHub, chat apps), real logos, white, Inter.
- Approved Nov 21 ("something unique and humor and cool that people like"): ig-2026-11-21-app-store-reviews (the whole canvas is an iOS App Store page for Claude Code with 4 funny reviews) and ig-2026-11-21-pick-your-kit (pick one per row, A1 to E4 real logos, comment your combo).
EOF
  printf '\n## Nov 21 (Shadab): singles never repeat a skeleton 2 days running; NO real-photo scenes ("not my niche"); full-bleed app UI jokes + pick-one grids approved ("unique and humor and cool"). See instagram/SINGLES-STYLE.md.\n' >> brand/LEARNED.md
  say "RULES SINGLES-STYLE $(grep -c 'Nov 21, 2026 rules' instagram/SINGLES-STYLE.md) | LEARNED $(grep -c 'Nov 21 (Shadab): singles' brand/LEARNED.md)"
  echo "105 · $(date -u +%Y-%m-%d) · Nov 21 IG singles (App Store reviews, pick your kit) + singles rules" >> setup/missions/DONE.md
  git add -A dashboard instagram brand setup/missions/105 setup/missions/DONE.md; git commit -qm "mission 105: Nov 21 IG singles + rules"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 105: run log"; push

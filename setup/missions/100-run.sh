#!/usr/bin/env bash
# Mission 100 (Fri Nov 20): 2 IG singles (my screen time honestly, my AI wrapped) + carousel "30 things to install in Claude Code"
# (8 slides, MP4 + still PNG + LinkedIn PDF, Comment AGENT trigger) + USED rows + LEARNED lines + reference note.
set -u
M=100; LOG=setup/missions/$M-run.log; D=setup/missions/100; DAY=2026-11-20; C=dashboard/files/$DAY/carousel-30-things
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m100.zip "$URL"; then say "zip $(stat -c %s /tmp/m100.zip) bytes"; unzip -oq /tmp/m100.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/$DAY/ig-screen-time.png dashboard/files/$DAY/ig-ai-wrapped.png dashboard/assets/thumbs/ig-$DAY-screen-time.png dashboard/assets/thumbs/ig-$DAY-ai-wrapped.png dashboard/assets/thumbs/ig-$DAY-carousel-30-things.png $C/s01.png $C/s08.png $C/mp4/s01.mp4 $C/mp4/s08.mp4 $C/30-things-to-install-in-claude.pdf instagram/carousels/$DAY-30-things/AGENT.txt $D/apply100.cjs $D/pieces100.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply100.cjs 2>&1 | tee -a "$LOG"
  printf '\n## Nov 20 (Shadab): carousels. Rejected: "red flags your app was vibe coded" (UI card per slide), "Claude is one dev. Hire the other 25." (slop hook, letter tiles instead of real logos), then a straight copy of his reference (grid paper, blue highlighter, fuel gauge): "cmon man you litrealittly copy pasted all things use my color and my look". Approved: "30 things to install in Claude Code" in his look (white, Inter, violet to magenta to orange on one phrase, Orbit Dial cover with a full clock-hand turn, real GitHub avatars). RULE: every carousel = MP4 + still PNG + LinkedIn PDF, number-first hook, real logos, and ALWAYS ends on a comment trigger (Comment AGENT, follow first, Shadab DMs the gift file). References give the idea, never the look.\n## Nov 20: singles. Screen time: Terminal swapped for Codex. "stop typing make it better" rejected as looking the same as the list singles; replaced with "my AI wrapped" (3 tilted Wrapped-style story cards).\n' >> brand/LEARNED.md
  echo "100 · $(date -u +%Y-%m-%d) · Nov 20 IG singles (screen time, AI wrapped) + carousel 30 things (MP4/still/LI PDF, Comment AGENT)" >> setup/missions/DONE.md
  git add -A dashboard instagram brand references setup/missions/100 setup/missions/DONE.md; git commit -qm "mission 100: Nov 20 singles + 30 things carousel"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 100: run log"; push

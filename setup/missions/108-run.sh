#!/usr/bin/env bash
# Mission 108 (Sat Nov 21): LinkedIn GIF 'Learn AI in 7 days, every stop is free' (new metro world) + FB profile,
# Substack Note, X, Pinterest tabs, repost-3 sticker for C2, the metro world kit, and the Nov 21 LinkedIn rules.
set -u
M=108; LOG=setup/missions/$M-run.log; D=setup/missions/108
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m108.zip "$URL"; then say "zip $(stat -c %s /tmp/m108.zip) bytes"; unzip -oq /tmp/m108.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-11-21/li-ai-roadmap.gif dashboard/files/2026-11-21/li-ai-roadmap.mp4 dashboard/files/2026-11-21/li-ai-roadmap-poster.png dashboard/files/2026-11-21/li-ai-roadmap-repost.jpg dashboard/assets/thumbs/li-2026-11-21-ai-roadmap.png posts/2026-11-21-ai-roadmap/post.json posts/2026-11-21-ai-roadmap/media/ai-roadmap-7-days.gif worlds/metro/build.py $D/apply108.cjs $D/piece108.json $D/RULES.md; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply108.cjs 2>&1 | tee -a "$LOG"
  cat $D/RULES.md >> brand/LEARNED.md
  if [ -f stickers/COPY.md ]; then printf '\n## Nov 21 (Shadab): LinkedIn C1 = Substack CTA (https://shadabdoai.substack.com). C2 = repost ask + repost-N sticker (last used: repost-3, Nov 21).\n' >> stickers/COPY.md; fi
  sed -i 's/^| | metro | a metro map of a journey | steps | line, network | train | roadmaps |$/| done | metro | a metro map of a journey | steps | line | train | roadmaps (worlds\/metro, Nov 21) |/' worlds/WISHLIST.md
  say "RULES LEARNED $(grep -c 'Nov 21, 2026 LinkedIn rules' brand/LEARNED.md) | WISHLIST metro $(grep -c '| done | metro' worlds/WISHLIST.md)"
  echo "108 · $(date -u +%Y-%m-%d) · LinkedIn AI roadmap GIF (metro world) + FB/Substack/X/Pinterest + LinkedIn rules" >> setup/missions/DONE.md
  git add -A dashboard posts/2026-11-21-ai-roadmap worlds brand stickers/COPY.md linkedin instagram/USED.md $D setup/missions/DONE.md; git commit -qm "mission 108: LinkedIn AI roadmap GIF + rules"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 108: run log"; push

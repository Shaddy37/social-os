#!/usr/bin/env bash
# Mission 101 (made Fri Nov 20, posts Sat Nov 21): MP4 + still carousel "20 MCPs that plug Claude into everything" (Plug & Switch,
# Comment MCP) on the board + the MP4 carousel system in the OS: instagram/carousels/MP4-CAROUSELS.md and scripts/mp4carousel/.
set -u
M=101; LOG=setup/missions/$M-run.log; D=setup/missions/101; DAY=2026-11-21
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
URL=$(tr -d '[:space:]' < $D/url.txt); OK=1
if curl -fsSL -o /tmp/m101.zip "$URL"; then say "zip $(stat -c %s /tmp/m101.zip) bytes"; unzip -oq /tmp/m101.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
C=dashboard/files/$DAY/carousel-20-mcps; L=instagram/carousels/$DAY-20-mcps; E=scripts/mp4carousel
for f in $C/s01.png $C/s07.png $C/mp4/s01.mp4 $C/mp4/s07.mp4 $C/20-mcps-for-claude.pdf dashboard/assets/thumbs/ig-$DAY-carousel-20-mcps.png \
  $L/MCP.txt $L/data.json $L/linkedin/linkedin.txt $L/x.txt instagram/carousels/MP4-CAROUSELS.md \
  $E/README.md $E/plug-switch.py $E/team-list.py $E/rec.cjs $E/pdf.cjs $E/fetch-logos.sh $E/ig.svg.frag $D/apply101.cjs $D/pieces101.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
if [ "$OK" = 1 ]; then
  node $D/apply101.cjs 2>&1 | tee -a "$LOG"
  chmod +x $E/fetch-logos.sh
  printf '\n## MP4 carousels (Nov 20, 2026)\nEvery carousel is now an MP4 carousel + still PNGs + LinkedIn PDF, and ALWAYS ends on a comment trigger (Comment WORD, follow first, DM file in the carousel folder). Rules, motion styles, pipeline, rejections: instagram/carousels/MP4-CAROUSELS.md. Engine: scripts/mp4carousel/ (plug-switch.py, team-list.py, rec.cjs, pdf.cjs, fetch-logos.sh).\n' >> AGENTS.md
  [ -f instagram/README.md ] && printf '\n## MP4 carousels (Nov 20)\nDefault carousel format: instagram/carousels/MP4-CAROUSELS.md (engine in scripts/mp4carousel/).\n' >> instagram/README.md
  printf '\n## Nov 20 (Shadab): carousels\n- "make mp4 carousels like this ... make still version ... i will upload carousels on linkedin too". "use my color and my look" (never the reference look). "always always use comment trigger ... i need them to foloow me". "ADD THIS THING IN OS FOR MP4 CAROUSELS" -> instagram/carousels/MP4-CAROUSELS.md + scripts/mp4carousel/.\n- Rejected: red-flags UI-card carousel, monogram letters instead of logos, riddle hook "Claude is one dev", the copied light-grid blue-highlighter look.\n' >> brand/LEARNED.md
  echo "101 · $(date -u +%Y-%m-%d) · Nov 21 MP4 carousel (20 MCPs, Plug & Switch, Comment MCP) + MP4 carousel engine and guide" >> setup/missions/DONE.md
  say "POINTERS AGENTS.md $(grep -c 'MP4-CAROUSELS.md' AGENTS.md) | LEARNED $(grep -c 'MP4-CAROUSELS.md' brand/LEARNED.md)"
  git add -A dashboard instagram scripts/mp4carousel AGENTS.md brand/LEARNED.md setup/missions/101 setup/missions/DONE.md; git commit -qm "mission 101: Nov 21 MP4 carousel + MP4 carousel engine"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission 101: run log"; push

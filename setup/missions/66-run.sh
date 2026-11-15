#!/usr/bin/env bash
# Mission 66 (Nov 15): LinkedIn GIF "20 animations you can build with Claude Code" on the board with captions under every tab (rule 0).
# The 2 FB x-cards in the bundle are EXCLUDED: owner rejected x-cards ("very very bad"). Only a LEARNED note is written for them.
set -u
M=66; LOG=setup/missions/$M-run.log; SHA=c0c3c036de3812e2ed99ad40244db96903bd3da0dbb0614243f8cd53206a5f1a
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/b66.zip "$(head -1 jobs/m66-url.txt)"
GOT=$(sha256sum /tmp/b66.zip | cut -d' ' -f1)
if [ "$GOT" = "$SHA" ]; then
  say "zip ok"; rm -rf /tmp/b66; mkdir -p /tmp/b66; unzip -oq /tmp/b66.zip -d /tmp/b66
  S=/tmp/b66; D=linkedin/posts/2026-11-15-20-animations; mkdir -p $D dashboard/files/2026-11-15 dashboard/assets/thumbs
  cp -r $S/li/* $D/; cp $S/li/li-20-animations.gif $S/li/li-20-animations.mp4 $S/li/li-20-animations-still.png dashboard/files/2026-11-15/
  cp $S/li/li-20-animations-still.png dashboard/assets/thumbs/li-2026-11-15-20-animations.png
  # pull ONLY the LinkedIn part of the bundle installer (section 2) and run it; FB section 1 is skipped
  awk '/^# 2\. LinkedIn/{f=1} /^# 3\. final check/{f=0} f' $S/install.sh | sed "s#S=/tmp/b66##" > /tmp/li66.sh
  S=$S bash -c "S=$S; $(cat /tmp/li66.sh)" 2>&1 | tee -a "$LOG"
  printf '\n- Nov 15: owner rejected the x-card look for group posts ("very very bad"). Arena is paused too. Ask him for the next group design before making more.\n' >> facebook/LEARNED.md
  node -e '
const fs=require("fs");const b=JSON.parse(fs.readFileSync("dashboard/board.json","utf8"));const id="li-2026-11-15-20-animations";const q=b.pieces.find(x=>x.id===id);
if(!q){console.log("FINAL FAIL missing",id);process.exit(0)}
const keys=Object.keys(q.status);const empty=keys.filter(k=>!(q.copy[k]||[]).length);const m=q.files.main.replace(/^.*?files\//,"dashboard/files/");
console.log("FINAL",id,"| tabs",keys.join(","),"| empty caption tabs:",empty.length?empty.join(","):"none","| file",fs.existsSync(m),"| thumb",fs.existsSync("dashboard/"+q.thumb),"| post chars",(q.copy.linkedin[0]||{text:""}).text.length);
console.log("FINAL no x-cards added:",!b.pieces.some(x=>/2026-11-15-(chatgpt-wallet|youtube-api)/.test(x.id)),"| board pieces",b.pieces.length)' 2>&1 | tee -a "$LOG"
else say "SHA MISMATCH $GOT"; fi
rm -f jobs/m66-url.txt; git rm -q --cached jobs/m66-url.txt 2>/dev/null
echo "66 · $(date -u +%Y-%m-%d) · LinkedIn 20-animations GIF with captions (x-cards excluded)" >> setup/missions/DONE.md
git add -A facebook linkedin dashboard jobs setup/missions/DONE.md; git commit -qm "mission 66: LinkedIn 20-animations GIF installed with captions"
git add "$LOG"; git commit -qm "mission 66: run log"
push

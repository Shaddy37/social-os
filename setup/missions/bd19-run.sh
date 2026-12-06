#!/usr/bin/env bash
# Mission bd19 (Dec 6): add reels 177-181 (PLAN, MERGE, SKILLS, AUDIT, SHORTS) to the board,
# and save their templates (studio/story-reels/SHOWCASE3.md + AGENTS7.md, studio/list-reels worlds, specs, engine files, b6-assets/).
set -u
M=bd19; J=jobs/bd19.json; LOG=setup/missions/$M-run.log; MADE=2026-12-06
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -rf /tmp/p /tmp/pack.zip; mkdir -p /tmp/p
curl -fsSL --retry 3 "https://search.clickup-sg.com/workspaces/9018822343/files/B_Ii1Nyt8teSxCvkfN2oactOgGybtUmIV4LcGb2438I" -o /tmp/pack.zip < /dev/null || say "pack download FAILED"
unzip -qo /tmp/pack.zip -d /tmp/p && say "pack ok $(stat -c%s /tmp/pack.zip) bytes"
if [ -d /tmp/p/templates/studio ]; then mkdir -p studio/list-reels/engine studio/list-reels/worlds studio/list-reels/specs studio/story-reels; cp -r /tmp/p/templates/studio/. studio/; say "templates saved: $(cd /tmp/p/templates && find . -type f | wc -l) files"; else say "NO templates in pack"; fi
if [ -f studio/TEMPLATES.md ] && ! grep -q "SHOWCASE3.md" studio/TEMPLATES.md; then
  printf '\n## Story reels: Showcase countdown + Agent map, spec driven (added Dec 6)\n\n- `studio/story-reels/SHOWCASE3.md`: the Showcase look as a countdown by GitHub stars, with number 1 locked on a rank rail until the end. Spec driven: world `studio/list-reels/worlds/showcase3.py`, one spec per reel in `studio/list-reels/specs/sc_<name>.py`. First used on reels 177 (PLAN), 179 (SKILLS), 181 (SHORTS).\n- `studio/story-reels/AGENTS7.md`: the Agent map look with a progress bar on top and a six-checks payoff. Spec driven: world `studio/list-reels/worlds/agents7.py`, specs `studio/list-reels/specs/mp_<name>.py`. First used on reels 178 (MERGE), 180 (AUDIT).\n- Shared: `studio/list-reels/engine/demokit.py` (27 ready demo scenes) and `studio/list-reels/engine/align.py` (auto-sync from a one-take voice). Assets in `studio/story-reels/b6-assets/`.\n' >> studio/TEMPLATES.md
  say "TEMPLATES.md pointer added"
else say "TEMPLATES.md pointer already there or file missing"; fi
D=dashboard/files/$MADE; mkdir -p "$D"
N_ALL=$(node -p "require('./$J').length")
ok=0
for i in $(seq 0 $((N_ALL-1))); do
  g() { node -e 'const d=require("./'$J'")[+process.argv[1]];console.log(d[process.argv[2]])' $i "$1" < /dev/null; }
  ID=$(g id); KEY=$(g key); S=/tmp/p/$ID
  if ! head -c 12 "$S/$ID.mp4" 2>/dev/null | grep -q ftyp; then say "$ID mp4 missing or not a video"; continue; fi
  if [ "$(head -c 2 $S/thumb.jpg | od -An -tx1 | tr -d ' ')" != "ffd8" ]; then say "$ID thumb not JPEG"; continue; fi
  if grep -lq 'u2800' $S/c/*.txt; then say "$ID captions have a literal u2800, skipped"; continue; fi
  cp "$S/$ID.mp4" "$D/$ID.mp4"
  node dashboard/add.mjs --type reel --id "$ID" --title "$(g title)" --made $MADE --main "files/$MADE/$ID.mp4" --captions "$S/c" --thumb "$S/thumb.jpg" \
    --duration "$(g dur)" --style "$(g style)" --note "$(g note)" < /dev/null 2>&1 | tee -a "$LOG"
  node -e '
    const fs=require("fs");const d=require("./'$J'")[+process.argv[1]];const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B,"utf8"));
    const p=b.pieces.find(x=>x.id===d.id); if(!p){console.log("no piece "+d.id);process.exit(1);}
    const label=`DM reply (when someone comments ${d.key})`; p.copy=p.copy||{};
    for(const plat of ["instagram","tiktok"]){const arr=(p.copy[plat]=p.copy[plat]||[]);const j=arr.findIndex(e=>/^DM reply/.test(e.label));const e={label,text:d.dm};if(j>=0)arr[j]=e;else arr.push(e);}
    p.dm={keyword:d.key,text:d.dm}; p.slot=d.slot; p.note=`POST ${d.slot}. `+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");
    fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n"); console.log("DM + slot "+d.id+" | "+d.slot+" | main "+(p.files||{}).main);' $i < /dev/null 2>&1 | tee -a "$LOG"
  ok=$((ok+1))
done
say "REELS ADDED $ok of $N_ALL"
if [ "$ok" -gt 0 ]; then
  node -e 'const d=require("./'$J'");console.log("\n## Jan 5 to Jan 7 (added Dec 6)\n"+d.map(x=>`- ${x.slot}: ${x.id} ${x.key} (${x.title.replace(/ \([A-Z0-9]+\)$/,"")})`).join("\n"))' >> instagram/reels/SCHEDULE.md
  node -e 'const d=require("./'$J'");console.log("\n## Reels Dec 6 (showcase countdown + agent map, spec driven)\n"+d.map(x=>`- ${x.id} ${x.key}: ${x.title.replace(/ \([A-Z0-9]+\)$/,"")} (style ${x.style})`).join("\n"))' >> instagram/USED.md
fi
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK server|failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add -A dashboard studio instagram "$LOG"; git commit -qm "mission $M: reels 177-181 on the board + showcase3 and agents7 templates"; say COMMITTED; else say "LINKCHECK not clean, not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git reset -q --hard HEAD; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

#!/usr/bin/env bash
# Mission ws1 (Nov 28): install the list-reel factory into studio/list-reels, add the cloud "reel" mission,
# put the DM reply on every keyword reel card, and give the unposted ones a twice-a-day slot (1 PM + 8 PM PKT).
set -u
M=ws1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
T=$(node -p 'require("./jobs/music.json").clickup_task')
curl -s -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json < /dev/null
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>x.title==="list-reels-os.zip");a.sort((p,q)=>Number(q.date)-Number(p.date));console.log(a.length?a[0].url:"")' < /dev/null)
[ -z "$URL" ] && { say "package not found on task"; git add "$LOG"; git commit -qm "mission $M: log"; push; exit 0; }
curl -fsSL "$URL" -o /tmp/lro.zip < /dev/null; say "package $(stat -c%s /tmp/lro.zip) bytes"
rm -rf studio/list-reels; mkdir -p studio; (cd studio && unzip -q /tmp/lro.zip) < /dev/null
say "installed: $(find studio/list-reels -type f | wc -l) files"
cp studio/list-reels/_mission/reel-run.sh setup/missions/reel-run.sh
grep -q "studio/list-reels/work" .gitignore 2>/dev/null || echo "studio/list-reels/work/" >> .gitignore
node -e 'const fs=require("fs"),p=JSON.parse(fs.readFileSync("package.json"));p.scripts=p.scripts||{};p.scripts.reel="python3 studio/list-reels/make_reel.py";fs.writeFileSync("package.json",JSON.stringify(p,null,2)+"\n")' < /dev/null
# 1) the 9 list reels: DM reply + slot
while IFS='|' read -r S SLOT; do
  node studio/list-reels/tools/board_dm.mjs "$S" "$SLOT" < /dev/null | tee -a "$LOG"
done <<'EOT'
learn|Sun Nov 29, 1:00 PM PKT
terminal|Sun Nov 29, 8:00 PM PKT
design|Mon Nov 30, 1:00 PM PKT
ship|Mon Nov 30, 8:00 PM PKT
college|Tue Dec 1, 1:00 PM PKT
secure|Tue Dec 1, 8:00 PM PKT
python|Wed Dec 2, 1:00 PM PKT
brain|Wed Dec 2, 8:00 PM PKT
stack|Thu Dec 3, 1:00 PM PKT
EOT
# 2) older keyword reels: DM reply from legacy_dm.json; unposted ones get the next slots
node -e '
const fs=require("fs");const B="dashboard/board.json";const b=JSON.parse(fs.readFileSync(B));
const L=JSON.parse(fs.readFileSync("studio/list-reels/_mission/legacy_dm.json"));
const slots=["Thu Dec 3, 8:00 PM PKT","Fri Dec 4, 1:00 PM PKT","Fri Dec 4, 8:00 PM PKT","Sat Dec 5, 1:00 PM PKT","Sat Dec 5, 8:00 PM PKT","Sun Dec 6, 1:00 PM PKT","Sun Dec 6, 8:00 PM PKT","Mon Dec 7, 1:00 PM PKT","Mon Dec 7, 8:00 PM PKT","Tue Dec 8, 1:00 PM PKT"];
let si=0;const sched=[];
const reels=b.pieces.filter(p=>p.type==="reel").sort((a,c)=>String(a.id).localeCompare(String(c.id),undefined,{numeric:true}));
for(const [kw,text] of Object.entries(L)){
  const re=new RegExp("reels[/#]"+kw.toLowerCase()+"\\b","i");
  const hits=reels.filter(p=>re.test(String(p.note||""))||re.test(JSON.stringify(p.copy||{})));
  for(const p of hits){
    p.copy=p.copy||{};const label="DM reply (when someone comments "+kw+")";
    for(const plat of ["instagram","tiktok"]){const a=(p.copy[plat]=p.copy[plat]||[]);const i=a.findIndex(e=>/^DM reply/.test(e.label));const e={label,text};if(i>=0)a[i]=e;else a.push(e);}
    p.dm={keyword:kw,text};
    const posted=Object.keys(p.posted||{}).length>0;
    if(!posted && !p.slot && si<slots.length){p.slot=slots[si++];p.note="POST "+p.slot+". "+String(p.note||"").replace(/^POST [^.]*\.\s*/,"");}
    console.log("legacy "+kw+" -> "+p.id+(posted?" (already posted)":"")+(p.slot?" | "+p.slot:""));
  }
  if(!hits.length) console.log("legacy "+kw+": no board card found");
}
fs.writeFileSync(B,JSON.stringify(b,null,1)+"\n");
const rows=b.pieces.filter(p=>p.type==="reel"&&p.slot&&!Object.keys(p.posted||{}).length);
const key=s=>{const m=s.match(/(\w+) (\d+), (\d+):\d+ (AM|PM)/);const mo={Nov:11,Dec:12}[m[1].split(" ").pop()]||0;return 0};
let md="# Reel posting slots (twice a day, 1:00 PM + 8:00 PM PKT)\n\nAuto-written by mission ws1 from dashboard/board.json. Post the reel, then send the DM reply to everyone who comments the keyword.\n\n| slot | reel | keyword | DM link |\n|---|---|---|---|\n";
for(const p of rows){md+="| "+p.slot+" | "+p.id+" "+String(p.title).slice(0,60)+" | "+((p.dm||{}).keyword||"")+" | "+(((p.dm||{}).text||"").match(/https:\/\/\S+/)||[""])[0]+" |\n";}
fs.writeFileSync("instagram/reels/SCHEDULE.md",md);console.log("schedule rows "+rows.length);
' < /dev/null 2>&1 | tee -a "$LOG"
git add studio setup/missions/reel-run.sh .gitignore package.json instagram/reels/SCHEDULE.md "$LOG"; git commit -qm "mission $M: install list-reel factory" || true
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "failing" /tmp/lc.log | head -1 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard "$LOG"; git commit -qm "mission $M: DM replies + posting slots on the board"; say COMMITTED; else say "LINKCHECK not clean, board not committed"; tail -15 /tmp/lc.log | tee -a "$LOG"; git checkout -- dashboard; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

#!/usr/bin/env bash
# Mission bd6 (Nov 29): Shadab: "all of these reels are broken on board, it's downloading and showing nothing".
# Cause: reels 99-116 pointed at remote ClickUp mp4 links (browser downloads them) and had no thumbnail.
# Fix: localize.sh copies each into dashboard/files/<made>/ with faststart + a first-frame thumb.
# Also: clear slots on already-posted PLUGINS (reel-99) + STARS (reel-101), reflow the later slots, sort SCHEDULE.md,
# and make the reel factory mission call localize.sh before linkcheck. Linkcheck, commit.
set -u
M=bd6; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
say "ffmpeg: $(ffmpeg -version 2>/dev/null | head -1 | cut -c1-40)"
if ! command -v ffmpeg >/dev/null; then sudo apt-get update -qq < /dev/null && sudo apt-get install -y -qq ffmpeg < /dev/null >/dev/null 2>&1; fi
git add "$LOG"; git commit -qm "mission $M: started" || true; push
bash studio/list-reels/tools/localize.sh 2>&1 | tee -a "$LOG"
node -e '
const fs=require("fs");const f="dashboard/board.json";const b=JSON.parse(fs.readFileSync(f,"utf8"));
const g=id=>b.pieces.find(p=>p.id===id);
for(const id of ["reel-99","reel-101"]){const p=g(id);if(!p)continue;delete p.slot;p.note=("Already posted (Nov 27-28). "+String(p.note||"").replace(/^POST [^.]*PKT\.\s*/,"").replace(/^Already posted[^.]*\.\s*/,"")).trim();console.log("cleared slot",id);}
const flow=[["reel-100","Thu Dec 3, 8:00 PM PKT"],["reel-102","Fri Dec 4, 1:00 PM PKT"],["reel-103","Fri Dec 4, 8:00 PM PKT"],["reel-104","Sat Dec 5, 1:00 PM PKT"],["reel-105","Sat Dec 5, 8:00 PM PKT"],["reel-106","Sun Dec 6, 1:00 PM PKT"],["reel-107","Sun Dec 6, 8:00 PM PKT"]];
for(const [id,s] of flow){const p=g(id);if(!p)continue;p.slot=s;p.note=("POST "+s+". "+String(p.note||"").replace(/^POST [^.]*PKT\.\s*/,"")).trim();console.log("slot",id,s);}
fs.writeFileSync(f,JSON.stringify(b,null,1)+"\n");
const mon={Nov:10,Dec:11,Jan:0};
const at=s=>{const m=/^\w+ (\w+) (\d+), (\d+):(\d+) (AM|PM)/.exec(s);if(!m)return 9e15;let h=+m[3]%12+(m[5]==="PM"?12:0);return Date.UTC(mon[m[1]]>=10?2026:2027,mon[m[1]],+m[2],h,+m[4]);};
const rows=b.pieces.filter(p=>p.slot).sort((a,c)=>at(a.slot)-at(c.slot));
const kw=p=>((String(p.title).match(/\(([A-Z]+)\)\s*$/)||[])[1])||((String(p.note).match(/comment ([A-Z]+)/)||[])[1])||"";
const md=["# Reel posting schedule (2 a day: 1:00 PM + 8:00 PM PKT)","","Built by the board missions. Each card on the board also carries this slot and its DM reply.","PLUGINS (reel-99) and STARS (reel-101) are already posted, so they have no slot.","","| Slot | Board id | Keyword | Reel |","|---|---|---|---|",...rows.map(p=>"| "+p.slot+" | "+p.id+" | "+kw(p)+" | "+String(p.title).replace(/\|/g,"/")+" |")];
fs.writeFileSync("instagram/reels/SCHEDULE.md",md.join("\n")+"\n");console.log("schedule rows",rows.length);' 2>&1 | tee -a "$LOG"
for RR in setup/missions/reel-run.sh studio/list-reels/_mission/reel-run.sh; do
  if [ -f "$RR" ] && ! grep -q localize.sh "$RR"; then
    N=$(grep -n "npm run linkcheck" "$RR" | head -1 | cut -d: -f1)
    if [ -n "$N" ]; then sed -i "${N}i bash studio/list-reels/tools/localize.sh 2>\&1 | tee -a \"\$LOG\"" "$RR"; say "factory patched: $RR line $N"; else echo 'bash studio/list-reels/tools/localize.sh' >> "$RR"; say "factory patched (appended): $RR"; fi
  fi
done
say "reel mains still remote: $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel"&&/^https?:\/\/[^/]*clickup/i.test((p.files||{}).main||"")).length')"
say "reels without thumb (ids >= 99): $(node -p 'require("./dashboard/board.json").pieces.filter(p=>p.type==="reel"&&/^reel-\d+$/.test(p.id)&&+p.id.slice(5)>=99&&!p.thumb).map(p=>p.id).join(",")||"none"')"
timeout 900 npm run linkcheck > /tmp/lc.log 2>&1 < /dev/null; say "linkcheck exit $?"
grep -E "LINKCHECK|failing" /tmp/lc.log | head -3 | tee -a "$LOG"
if grep -q "failing 0" /tmp/lc.log; then git add dashboard instagram/reels/SCHEDULE.md setup/missions/reel-run.sh studio/list-reels "$LOG"; git commit -qm "mission $M: reels playable on the board (local mp4 + thumbs), slots fixed"; say COMMITTED; else say "LINKCHECK not clean, board not committed"; tail -20 /tmp/lc.log | tee -a "$LOG"; git checkout -- dashboard; fi
git add "$LOG"; git commit -qm "mission $M: run log" || true
push

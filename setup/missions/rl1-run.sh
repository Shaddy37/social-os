#!/usr/bin/env bash
# Mission rl1 (Nov 28): real GitHub owner avatars for 3 new list reels (LEARN, COLLEGE, DESIGN)
# + CC0 music beds (freesound previews + Openverse CC0 search), zipped and uploaded to the Music Inbox task.
set -u
M=rl1; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
D=/tmp/rl1; rm -rf $D; mkdir -p $D/gh $D/music
ok=0; bad=0
for o in Chalarangelo DataTalksClub EbookFoundation NirDiamant Shubhamsaboo The-Cool-Coders TheAlgorithms airbnb animate-css anthropics ashishps1 awesome-selfhosted bradtraversy chiphuyen codecrafters-io dair-ai denysdovhan dip donnemartin dylanaraps emilkowalski feathericons florinpop17 formkit freeCodeCamp goldbergyoni google-gemini heroui-inc huggingface jingyaogong jlevy juliangarnier jwasham karan karpathy kdn251 leonardomso lucide-icons magicuidesign michalsnik microsoft mlabonne motiondivision nilbuild openai ossu patchy631 practical-tutorials public-apis radix-ui rasbt ripienaar rsms ryanmcdermott saadeghi shadcn-ui simple-icons sindresorhus tabler tailwindlabs tldr-pages trimstray unslothai yangshun; do
  if curl -fsSL "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null; then ok=$((ok+1)); else bad=$((bad+1)); say "avatar FAIL $o"; fi
done
say "avatars ok=$ok bad=$bad"
# known CC0 beds already used and approved in earlier reels
get() { curl -fsSL "$2" -o "$D/music/$1.mp3" < /dev/null && say "bed ok $1 ($(stat -c%s $D/music/$1.mp3))" || say "bed FAIL $1"; }
get chillbeat https://cdn.freesound.org/previews/678/678003_13228046-hq.mp3
get hiphopcalm https://cdn.freesound.org/previews/264/264081_4123808-hq.mp3
get cinematic_lofi https://cdn.freesound.org/previews/687/687006_13228046-hq.mp3
# Openverse CC0 search, a few fresh beds with credits
echo '[]' > $D/music/credits.json
for q in "lofi beat" "chill hip hop beat" "upbeat electronic" "future bass" "tech house" "funky groove"; do
  qs=$(node -e 'console.log(encodeURIComponent(process.argv[1]))' "$q")
  curl -fsSL "https://api.openverse.org/v1/audio/?q=$qs&license=cc0&page_size=12" -o /tmp/ov.json < /dev/null || { say "openverse FAIL $q"; continue; }
  node -e '
    const fs=require("fs");const r=require("/tmp/ov.json").results||[];const cred=JSON.parse(fs.readFileSync(process.argv[1]));
    const pick=r.filter(x=>x.url&&x.duration&&x.duration>=30000&&x.duration<=240000&&!/vocal|voice|sing/i.test(x.title+" "+(x.tags||[]).map(t=>t.name).join(" "))).slice(0,3);
    for(const x of pick){cred.push({q:process.argv[2],id:x.id,title:x.title,creator:x.creator,url:x.url,page:x.foreign_landing_url,license:x.license,duration:x.duration,source:x.source});}
    fs.writeFileSync(process.argv[1],JSON.stringify(cred,null,1));' $D/music/credits.json "$q"
  sleep 1
done
node -e 'const c=require(process.argv[1]);c.forEach((x,i)=>console.log(i+"|"+x.url));' $D/music/credits.json | while IFS='|' read -r i u; do
  curl -fsSL "$u" -o "$D/music/ov$i.mp3" < /dev/null && say "ov$i ok $(stat -c%s $D/music/ov$i.mp3)" || say "ov$i FAIL"
done
node -e 'const c=require(process.argv[1]);c.forEach((x,i)=>console.log("ov"+i+": "+x.title+" by "+x.creator+" ("+x.license+", "+x.source+", "+Math.round(x.duration/1000)+"s)"));' $D/music/credits.json | tee -a "$LOG"
cd /tmp && zip -qr rl1-assets.zip rl1 && mkdir -p /tmp/uprl1 && cp rl1-assets.zip /tmp/uprl1/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl1-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/uprl1 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push

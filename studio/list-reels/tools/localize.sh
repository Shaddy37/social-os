#!/usr/bin/env bash
# Make every reel on the board playable (Nov 29 fix).
# A reel whose main is a remote ClickUp link downloads instead of playing and has no thumbnail.
# This copies the mp4 into dashboard/files/<made>/<id>.mp4 (faststart, plays at once), makes a thumb from frame 0.3 s
# (the payoff frame), and points the piece at the local file. Safe to run again: it only touches remote mains.
set -u
node -e '
const b=require("./dashboard/board.json");
const loc=b.pieces.map(p=>(p.files||{}).main||"").find(m=>/files\/.*\.mp4$/i.test(m)&&!/^https?:/i.test(m))||"files/x.mp4";
const pre=loc.slice(0,loc.indexOf("files/"));
for(const p of b.pieces){ if(p.type!=="reel")continue; const m=(p.files||{}).main||"";
  if(/^https?:\/\/[^/]*clickup/i.test(m)) console.log([p.id,p.made||"2026-11-28",m,pre].join("\t")); }' > /tmp/remote.tsv < /dev/null
echo "remote reel mains: $(wc -l < /tmp/remote.tsv)"
while IFS=$'\t' read -r ID MADE URL PRE; do
  D=dashboard/files/$MADE; mkdir -p "$D"; F="$D/$ID.mp4"
  if ! curl -fsSL "$URL" -o /tmp/r.mp4 < /dev/null; then echo "LOCALIZE FAIL download $ID"; continue; fi
  ffmpeg -v error -y -i /tmp/r.mp4 -c copy -movflags +faststart "$F" < /dev/null || cp /tmp/r.mp4 "$F"
  ffmpeg -v error -y -ss 0.3 -i "$F" -frames:v 1 -vf scale=540:-2 -q:v 3 "/tmp/thumb-$ID.jpg" < /dev/null
  node dashboard/add.mjs --id "$ID" --update yes --main "${PRE}files/$MADE/$ID.mp4" --thumb "/tmp/thumb-$ID.jpg" < /dev/null
  echo "LOCALIZED $ID -> ${PRE}files/$MADE/$ID.mp4 ($(stat -c%s "$F") bytes, thumb $([ -f /tmp/thumb-$ID.jpg ] && echo ok || echo MISSING))"
done < /tmp/remote.tsv

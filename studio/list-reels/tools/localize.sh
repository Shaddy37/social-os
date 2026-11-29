#!/usr/bin/env bash
# Optional: copy remote reel mp4s into dashboard/files/<made>/<id>.mp4 so they stream from the board.
# Nov 29 lesson: ClickUp main links can return a non-video page to curl. This version checks the file is a real mp4
# (ftyp box) before copying, and never touches a piece unless both the mp4 and its thumb are valid.
# Usage: bash studio/list-reels/tools/localize.sh [id ...]   (no ids = only reels that have no thumb)
set -u
IDS="$*"
node -e '
const b=require("./dashboard/board.json"); const want=process.argv[1].split(" ").filter(Boolean);
for(const p of b.pieces){ if(p.type!=="reel")continue; const m=(p.files||{}).main||"";
  if(!/^https?:/i.test(m))continue; if(want.length? !want.includes(p.id) : !!p.thumb) continue;
  console.log([p.id,p.made||"2026-11-28",m].join("\t")); }' "$IDS" > /tmp/remote.tsv < /dev/null
echo "candidates: $(wc -l < /tmp/remote.tsv)"
while IFS=$'\t' read -r ID MADE URL; do
  rm -f /tmp/r.mp4
  curl -fsSL -H "Authorization: ${CLICKUP_TOKEN:-}" "$URL" -o /tmp/r.mp4 < /dev/null || { echo "SKIP $ID download failed"; continue; }
  if ! head -c 12 /tmp/r.mp4 | grep -q ftyp; then echo "SKIP $ID not an mp4 ($(stat -c%s /tmp/r.mp4) bytes, starts: $(head -c 40 /tmp/r.mp4 | tr -dc '[:print:]'))"; continue; fi
  D=dashboard/files/$MADE; mkdir -p "$D"; F="$D/$ID.mp4"
  ffmpeg -v error -y -i /tmp/r.mp4 -c copy -movflags +faststart "$F" < /dev/null || { echo "SKIP $ID remux failed"; rm -f "$F"; continue; }
  ffmpeg -v error -y -ss 0.3 -i "$F" -frames:v 1 -vf scale=540:-2 -q:v 3 "/tmp/thumb-$ID.jpg" < /dev/null
  if [ ! -s "/tmp/thumb-$ID.jpg" ]; then echo "SKIP $ID no thumb"; rm -f "$F"; continue; fi
  node dashboard/add.mjs --id "$ID" --update yes --main "files/$MADE/$ID.mp4" --thumb "/tmp/thumb-$ID.jpg" < /dev/null && echo "LOCALIZED $ID"
done < /tmp/remote.tsv

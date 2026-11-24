#!/usr/bin/env bash
set -euo pipefail
# Uploads /tmp/music/<reel>/*.mp3 to the ClickUp Music Inbox task. Needs the CLICKUP_TOKEN repo secret (ClickUp > Settings > Apps).
# Usage: bash setup/missions/upload_music.sh <reel> <log>
R="${1:?missing reel arg}"
LOG="${2:?missing log arg}"
T=$(node -p 'require("./jobs/music.json").clickup_task')
if [ -z "${CLICKUP_TOKEN:-}" ]; then
  echo "FAIL: CLICKUP_TOKEN secret is not set (add it in GitHub > Settings > Secrets > Actions)" | tee -a "$LOG"
  exit 1
fi
fails=0
for f in /tmp/music/"$R"/*.mp3; do
  [ -f "$f" ] || continue
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then
    echo "UPLOADED $(basename "$f")" | tee -a "$LOG"
  else
    echo "UPLOAD FAIL $(basename "$f") http $c $(head -c 200 /tmp/up.json)" | tee -a "$LOG"
    fails=$((fails + 1))
  fi
done
P="music/picks/$R.txt"
if [ -f "$P" ]; then
  cc=$(curl -s -o /tmp/up_c.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -H 'Content-Type: application/json' \
    -d "$(node -e 'const fs=require("fs");console.log(JSON.stringify({comment_text:fs.readFileSync(process.argv[1],"utf8")}))' "$P")" \
    "https://api.clickup.com/api/v2/task/$T/comment")
  if [ "$cc" = "200" ]; then
    echo "CREDITS POSTED" | tee -a "$LOG"
  else
    echo "CREDITS FAIL http $cc $(head -c 200 /tmp/up_c.json)" | tee -a "$LOG"
    fails=$((fails + 1))
  fi
fi
[ "$fails" -eq 0 ] || exit 1

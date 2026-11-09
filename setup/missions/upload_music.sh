#!/usr/bin/env bash
# Uploads /tmp/music/<reel>/*.mp3 to the ClickUp Music Inbox task. Needs the CLICKUP_TOKEN repo secret (ClickUp > Settings > Apps).
# Usage: bash setup/missions/upload_music.sh <reel> <log>
R=$1; LOG=$2; T=$(node -p 'require("./jobs/music.json").clickup_task')
if [ -z "${CLICKUP_TOKEN:-}" ]; then echo "NO CLICKUP_TOKEN secret yet: add it in GitHub > Settings > Secrets > Actions" | tee -a "$LOG"; exit 0; fi
for f in /tmp/music/$R/*.mp3; do
  [ -f "$f" ] || continue
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then echo "UPLOADED $(basename "$f")" | tee -a "$LOG"; else echo "UPLOAD FAIL $(basename "$f") http $c $(head -c 200 /tmp/up.json)" | tee -a "$LOG"; fi
done
P=music/picks/$R.txt
[ -f "$P" ] && curl -s -o /dev/null -X POST -H "Authorization: $CLICKUP_TOKEN" -H 'Content-Type: application/json' \
  -d "$(node -e 'const fs=require("fs");console.log(JSON.stringify({comment_text:fs.readFileSync(process.argv[1],"utf8")}))' "$P")" \
  "https://api.clickup.com/api/v2/task/$T/comment" && echo "CREDITS POSTED" | tee -a "$LOG"

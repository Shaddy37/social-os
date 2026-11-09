#!/usr/bin/env bash
# Uploads every file in a folder to the ClickUp inbox task (jobs/music.json clickup_task). Needs CLICKUP_TOKEN.
# Usage: bash setup/missions/upload_clickup.sh <folder> <log>
D=$1; LOG=$2; T=$(node -p 'require("./jobs/music.json").clickup_task')
if [ -z "${CLICKUP_TOKEN:-}" ]; then echo "NO CLICKUP_TOKEN secret yet" | tee -a "$LOG"; exit 0; fi
for f in "$D"/*; do
  [ -f "$f" ] || continue
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment")
  [ "$c" = "200" ] && echo "UPLOADED $(basename "$f")" | tee -a "$LOG" || echo "UPLOAD FAIL $(basename "$f") http $c $(head -c 200 /tmp/up.json)" | tee -a "$LOG"
done

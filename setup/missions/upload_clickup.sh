#!/usr/bin/env bash
set -euo pipefail
# Uploads every file in a folder to the ClickUp inbox task (jobs/music.json clickup_task). Needs CLICKUP_TOKEN.
# Usage: bash setup/missions/upload_clickup.sh <folder> <log>
D="${1:?missing folder arg}"
LOG="${2:?missing log arg}"
T=$(node -p 'require("./jobs/music.json").clickup_task')
if [ -z "${CLICKUP_TOKEN:-}" ]; then
  echo "FAIL: CLICKUP_TOKEN secret is not set (add it in GitHub > Settings > Secrets > Actions)" | tee -a "$LOG"
  exit 1
fi
fails=0
for f in "$D"/*; do
  [ -f "$f" ] || continue
  c=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@$f" "https://api.clickup.com/api/v2/task/$T/attachment")
  if [ "$c" = "200" ]; then
    echo "UPLOADED $(basename "$f")" | tee -a "$LOG"
  else
    echo "UPLOAD FAIL $(basename "$f") http $c $(head -c 200 /tmp/up.json)" | tee -a "$LOG"
    fails=$((fails + 1))
  fi
done
[ "$fails" -eq 0 ] || exit 1

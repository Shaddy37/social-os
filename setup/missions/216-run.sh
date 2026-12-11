#!/usr/bin/env bash
# Mission 216: Push Sun Dec 13 Free Money for Startups carousel (both Cover A and Cover B options) to the Social OS board.
set -euo pipefail
LOG="setup/missions/216-run.log"
: > "$LOG"
say(){ printf '%s\n' "$*" | tee -a "$LOG"; }

say "MISSION 216 START $(date -u +%FT%TZ)"

test -n "${CLICKUP_TOKEN:-}" || { say "FAIL: CLICKUP_TOKEN missing"; exit 1; }
T="z8ygby0vc4"
say "FETCH attachment list from ClickUp task $T"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" > /tmp/task216.json

ZIP_URL=$(node -e '
  const t = JSON.parse(require("fs").readFileSync("/tmp/task216.json","utf8"));
  const a = (t.attachments || []).find(x => /ig216\.zip/i.test(x.title || x.name || "") || /\.zip/i.test(x.extension || x.title || ""));
  if (!a) process.exit(1);
  console.log(a.url || a.url_w_query || a.url_w_host);
') || { say "FAIL: ig216.zip not found on ClickUp task $T"; exit 1; }

say "DOWNLOAD ig216.zip"
curl -fsSL -L "$ZIP_URL" -o /tmp/ig216.zip
ls -lh /tmp/ig216.zip | tee -a "$LOG"

unzip -o /tmp/ig216.zip -d . >> "$LOG" 2>&1

for f in \
  dashboard/files/2026-12-13/sc-free-startup-money-optA/s01.png \
  dashboard/files/2026-12-13/sc-free-startup-money-optA/s06.png \
  dashboard/files/2026-12-13/sc-free-startup-money-optB/s01.png \
  dashboard/files/2026-12-13/sc-free-startup-money-optB/s06.png \
  dashboard/assets/thumbs/ig-2026-12-13-free-startup-money-optA.jpg \
  dashboard/assets/thumbs/ig-2026-12-13-free-startup-money-optB.jpg \
  setup/missions/216/apply216.cjs \
  setup/missions/216/copy216.json
do
  test -s "$f" || { say "FAIL: missing or empty $f"; exit 1; }
done
say "FILES VERIFIED OK"

cp dashboard/board.json /tmp/board.backup.json
node setup/missions/216/apply216.cjs 2>&1 | tee -a "$LOG"
node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8")); console.log("board.json valid");' | tee -a "$LOG"

say "LINKCHECK"
npm run -s linkcheck 2>&1 | tee -a "$LOG" || {
  say "FAIL: linkcheck failed, restoring board.json"
  cp /tmp/board.backup.json dashboard/board.json
  exit 1
}

git config user.name "brain-bot"
git config user.email "brain-bot@users.noreply.github.com"

printf -- '- Mission 216 (2026-12-11): Pushed Sun Dec 13 Free Money for Startups carousel (Cover A + Cover B options + verified CREDITS DM pack) to dashboard/board.json (existing Dec 13 items preserved).\n' >> setup/missions/DONE.md

git add dashboard instagram/USED.md setup/missions/216 setup/missions/DONE.md
if git diff --cached --quiet; then
  say "NOTHING TO COMMIT"
else
  git commit -m "mission 216: Sun Dec 13 Free Money for Startups carousel (Cover A + B options)" | tee -a "$LOG"
  say "COMMITTED"
fi

say "MISSION 216 DONE $(date -u +%FT%TZ)"
git add "$LOG"
git commit -m "mission 216: run log" || true
git pull --rebase origin main || true
git push origin main

#!/usr/bin/env bash
# Export brand/assets/logos (incl. si) + instagram/library/props as kit-export.zip onto the ClickUp Music Inbox task (Brain sandbox was reset). No board changes.
set -u
M=137; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
rm -f /tmp/kit-export.zip
zip -qr /tmp/kit-export.zip brand/assets/logos instagram/library/props 2>&1 | tail -2 | tee -a "$LOG"
say "zip $(stat -c %s /tmp/kit-export.zip 2>/dev/null) bytes"
say "si files: $(ls brand/assets/logos/si 2>/dev/null | wc -l) | props: $(ls instagram/library/props 2>/dev/null | wc -l)"
ls brand/assets/logos/si | grep -v '\.svg$' | head -20 | tee -a "$LOG"
R=$(curl -s -o /tmp/up.json -w '%{http_code}' -X POST -H "Authorization: $CLICKUP_TOKEN" -F "attachment=@/tmp/kit-export.zip;filename=kit-export.zip" "https://api.clickup.com/api/v2/task/z8ygbxweyb/attachment")
say "upload http $R"; head -c 400 /tmp/up.json | tee -a "$LOG"; echo | tee -a "$LOG"
git add "$LOG"; git commit -qm "mission $M: run log"; push

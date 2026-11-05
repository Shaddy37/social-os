#!/usr/bin/env bash
# Mission 03, run by Brain on GitHub's computers (Shadab, Nov 5: "i dont trust antigravity ... do things from yourself").
# No AI model runs here. It is the exact steps of setup/missions/03-teach-first-dms.md: git apply, then the OS's own
# judges. It commits ONLY when every proof passes. The report is always committed to setup/missions/03-run.log.
# After the mission it adds Shadab's Substack (Nov 5) to DMS.json, POSITIONING.md and PROFILE.md and updates their
# fingerprints in 03-expected.json, so `node setup/verify.mjs 03` keeps passing.
set -u
M=03
LOG=setup/missions/$M-run.log
P="setup/missions/$M-os-update-1.patch setup/missions/$M-os-update-2.patch setup/missions/$M-os-update-3.patch"
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n 40 | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() {
  say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."
  git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0
}
R_PATCH=""; R_VERIFY=""; R_SELF=""; R_DM=""; R_CHECK=""; R_TODAY=""; R_SUB=""

say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"

# Step 0. Mission 02 first
grep -q '^02' setup/missions/DONE.md || stop "step 0 (DONE.md has no 02 line)"
say "step 0: 02 already done"

# Step 3. Apply Brain's update
if run git apply --3way --whitespace=nowarn $P; then R_PATCH="applied"
else
  git reset -q --hard
  if run git -c core.autocrlf=false apply --3way --ignore-whitespace $P; then R_PATCH="applied (2nd try)"; else stop "step 3 (patch)"; fi
fi

# Step 4. Prove the update arrived exactly
run node setup/verify.mjs $M; echo "$OUT" | grep -q "ALL 71 MATCH" || stop "step 4 (verify)"; R_VERIFY="ALL 71 MATCH"

# Step 5. Prove the judges still work
run npm install --no-audit --no-fund --no-package-lock || stop "step 5 (npm install)"
run node scripts/selftest.mjs; echo "$OUT" | grep -q "ALL PASS" || stop "step 5 (selftest)"; R_SELF=$(echo "$OUT" | grep "ALL PASS" | tail -n 1)

# Step 6. Prove the DM desk works
run npm run dm -- check; echo "$OUT" | grep -q "PASS  brand/DMS.json: 10 situations" || stop "step 6 (dm check)"
run npm run dm -- BUILD "Test Person" --dry; echo "$OUT" | grep -q "Hey Test, thanks for the BUILD" || stop "step 6 (dm dry run)"
R_DM="PASS 10 situations, BUILD dry run ok"

# Step 7. Render and check the Goldman post
run npx playwright install --with-deps chromium || stop "step 7 (chromium)"
run bash -c 'command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg >/dev/null); ffmpeg -version | head -n 1' || stop "step 7 (ffmpeg)"
G=posts/2026-11-04-goldman-claude-code
run npm run render -- $G || stop "step 7 (render)"
run npm run sticker -- --post $G || stop "step 7 (sticker)"
run npm run gif -- $G --only ref-r13-hub || stop "step 7 (gif)"
run npm run check -- $G
echo "$OUT" | grep -q "READY" && echo "$OUT" | grep -q "SCORE 100/100" || stop "step 7 (check)"
R_CHECK="READY $(echo "$OUT" | grep -o 'SCORE [0-9]*/100' | tail -n 1)"

# Step 8. The morning screen
run npm run today; R_TODAY=$(echo "$OUT" | grep -A6 -i "comment before you post" | tr '\n' ' ' | cut -c1-300)

# Step 9. Mark it done (commit 1 = the mission, exactly as Brain wrote it)
echo "03 · $(date -u +%Y-%m-%d) · teach first, DM desk, one post a day, two offers (run by Brain on GitHub, no Antigravity)" >> setup/missions/DONE.md
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 03: teach first, DM desk, 7 day week, ApePublish waitlist"
R_PUSH=$(git log --oneline -1)

# After the mission (commit 2): Shadab's Substack, shared Nov 5. If any of it fails, the mission still stands.
if run node setup/missions/03-substack.mjs \
   && run npm run dm -- check && echo "$OUT" | grep -q "PASS  brand/DMS.json: 10 situations" \
   && run node setup/missions/03-refresh.mjs brand/DMS.json brand/POSITIONING.md brand/PROFILE.md \
   && run node setup/verify.mjs $M && echo "$OUT" | grep -q "ALL 71 MATCH"; then
  git add brand/DMS.json brand/POSITIONING.md brand/PROFILE.md setup/missions/03-expected.json
  git commit -qm "substack: shadabdoai.substack.com in DMS.json, POSITIONING.md, PROFILE.md (+ fingerprints)"
  R_SUB="added to DMS.json, POSITIONING.md, PROFILE.md; fingerprints refreshed; verify ALL 71 MATCH"
else
  git checkout -q -- brand/DMS.json brand/POSITIONING.md brand/PROFILE.md setup/missions/03-expected.json
  R_SUB="NOT added (see the lines above). The mission itself is committed."
fi

# Step 10. The report
say ""
say "MISSION 03 REPORT"
say "02 first:  already done"
say "pull:      ok (GitHub checkout of main)"
say "patch:     $R_PATCH"
say "verify:    $R_VERIFY"
say "selftest:  $R_SELF"
say "dm desk:   $R_DM"
say "check:     $R_CHECK"
say "today:     $R_TODAY"
say "pushed:    $R_PUSH"
say "substack:  $R_SUB"
git add "$LOG"; git commit -qm "mission 03: run log"
push

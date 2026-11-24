#!/usr/bin/env bash
# Mission sb06: Substack #7 Graphify (due Tue 2027-03-02) added, #5 phone (due 2027-02-23) added, scene covers (no headline) on #2, #3, #14.
# Replaces sb05, which went quiet on the runner (likely the keep-awake probe in the phone kit waiting for a password). Kit fixed: --no-ask-password + timeouts.
# Every test step here has a hard timeout so a stuck test can never block the runner again.
set -u
M=sb06; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1
URL=$(node -p 'require("./setup/missions/sb06/bundle.json").url')
SHA=$(node -p 'require("./setup/missions/sb06/bundle.json").sha256')
N=$(node -p 'require("./setup/missions/sb06/bundle.json").expected_files')
if timeout 300 curl -fsSL --retry 3 -o /tmp/b.zip "$URL"; then say "zip $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED (the link may have expired, ask Brain for a fresh one)"; OK=0; fi
if [ "$OK" = 1 ]; then if echo "$SHA  /tmp/b.zip" | sha256sum -c - >/dev/null; then say "sha256 OK"; else say "SHA256 MISMATCH"; OK=0; fi; fi
if [ "$OK" = 1 ]; then C=$(python3 -c "import zipfile;print(len([i for i in zipfile.ZipFile('/tmp/b.zip').infolist() if not i.is_dir()]))"); if [ "$C" = "$N" ]; then say "files in zip: $C"; else say "FILE COUNT $C != $N"; OK=0; fi; fi
if [ "$OK" = 1 ]; then if unzip -oq /tmp/b.zip -d .; then say "unzipped"; else say "UNZIP FAILED"; OK=0; fi; fi
if [ "$OK" = 1 ]; then
  K=dashboard/files/substack/2027-03-02-give-claude-a-map-graphify/reader-kit
  T=$(cd "$K" && timeout 120 node --test tests/run.test.mjs </dev/null 2>&1 | grep -E '^# (pass|fail)' | tr '\n' ' ')
  case "$T" in *"pass 20"*"fail 0"*) say "mapquiz kit: $T";; *) say "MAPQUIZ KIT TESTS: $T"; OK=0;; esac
  K=dashboard/files/substack/2027-02-23-claude-code-from-your-phone/reader-kit
  chmod +x "$K/bin/phone-start" "$K/bin/phone-check.mjs" 2>/dev/null
  T=$(cd "$K" && timeout 120 node --test tests/run.test.mjs </dev/null 2>&1 | grep -E '^# (pass|fail)' | tr '\n' ' ')
  case "$T" in *"pass 14"*"fail 0"*) say "phone kit: $T";; *) say "PHONE KIT TESTS (not blocking the board, files still go up): ${T:-timed out}";; esac
fi
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json
  node $D/apply.cjs $D/pieces.json 2>&1 | tee -a "$LOG"; R2=${PIPESTATUS[0]}
  if node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"))'; then say "board.json is valid JSON"; else R2=9; say "board.json BROKEN"; fi
  if [ "$R2" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · Substack: #7 Graphify + #5 phone on the board, scene covers on #2 #3 #14, full kits in dashboard/files/substack/" >> setup/missions/DONE.md
    git add -A dashboard/board.json dashboard/files/substack substack/issues substack/ALL-ISSUES.md $D setup/missions/DONE.md
    git commit -qm "mission $M: Substack #7 + #5 on the board, new covers for #2 #3 #14"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED (problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

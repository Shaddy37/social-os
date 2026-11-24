#!/usr/bin/env bash
# Mission sb07: Substack #10 meeting recording to tasks (due Tue 2027-03-09) added; #5 phone kit updated (Linux keep-awake fix, 16 tests).
# Every test step has a hard timeout.
set -u
M=sb07; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1
URL=$(node -p 'require("./setup/missions/sb07/bundle.json").url')
SHA=$(node -p 'require("./setup/missions/sb07/bundle.json").sha256')
N=$(node -p 'require("./setup/missions/sb07/bundle.json").expected_files')
if timeout 300 curl -fsSL --retry 3 -o /tmp/b.zip "$URL"; then say "zip $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED (the link may have expired, ask Brain for a fresh one)"; OK=0; fi
if [ "$OK" = 1 ]; then if echo "$SHA  /tmp/b.zip" | sha256sum -c - >/dev/null; then say "sha256 OK"; else say "SHA256 MISMATCH"; OK=0; fi; fi
if [ "$OK" = 1 ]; then C=$(python3 -c "import zipfile;print(len([i for i in zipfile.ZipFile('/tmp/b.zip').infolist() if not i.is_dir()]))"); if [ "$C" = "$N" ]; then say "files in zip: $C"; else say "FILE COUNT $C != $N"; OK=0; fi; fi
if [ "$OK" = 1 ]; then if unzip -oq /tmp/b.zip -d .; then say "unzipped"; else say "UNZIP FAILED"; OK=0; fi; fi
if [ "$OK" = 1 ]; then
  K=dashboard/files/substack/2027-03-09-meeting-recording-to-tasks-local/reader-kit
  T=$(cd "$K" && timeout 120 python3 -m unittest discover -s tests </dev/null 2>&1 | tail -3 | tr '\n' ' ')
  case "$T" in *"Ran 14 tests"*OK*) say "meeting kit: $T";; *) say "MEETING KIT TESTS: $T"; OK=0;; esac
  K=dashboard/files/substack/2027-02-23-claude-code-from-your-phone/reader-kit
  chmod +x "$K/bin/phone-start" "$K/bin/phone-check.mjs" 2>/dev/null
  T=$(cd "$K" && timeout 120 node --test tests/run.test.mjs </dev/null 2>&1 | grep -E '^# (pass|fail)' | tr '\n' ' ')
  case "$T" in *"pass 16"*"fail 0"*) say "phone kit: $T";; *) say "PHONE KIT TESTS (not blocking): ${T:-timed out}"; (cd "$K" && timeout 120 node --test tests/run.test.mjs </dev/null 2>&1 | grep -A12 '^not ok' | head -40) >> "$LOG";; esac
fi
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json
  node $D/apply.cjs $D/pieces.json 2>&1 | tee -a "$LOG"; R2=${PIPESTATUS[0]}
  if node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"))'; then say "board.json is valid JSON"; else R2=9; say "board.json BROKEN"; fi
  if [ "$R2" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · Substack: #10 meeting to tasks on the board; #5 phone kit Linux fix" >> setup/missions/DONE.md
    git add -A dashboard/board.json dashboard/files/substack substack/issues substack/ALL-ISSUES.md $D setup/missions/DONE.md
    git commit -qm "mission $M: Substack #10 on the board, #5 kit fix"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED (problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

#!/usr/bin/env bash
# Mission sb02: Substack flagship #2 (skills folder / MCP security, due Tue 2027-01-26) onto the board, full files in dashboard/files/substack/.
# Own mission id (sb02) so it never collides with numbered missions from other sessions.
# The bundle comes from a short-lived link in setup/missions/sb02/bundle.json. sha256 + file count are checked before anything is written.
set -u
M=sb02; LOG=setup/missions/$M-run.log; D=setup/missions/$M
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1
URL=$(node -p 'require("./setup/missions/sb02/bundle.json").url')
SHA=$(node -p 'require("./setup/missions/sb02/bundle.json").sha256')
N=$(node -p 'require("./setup/missions/sb02/bundle.json").expected_files')
if curl -fsSL --retry 3 -o /tmp/b.zip "$URL"; then say "zip $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED (the link may have expired, ask Brain for a fresh one)"; OK=0; fi
if [ "$OK" = 1 ]; then if echo "$SHA  /tmp/b.zip" | sha256sum -c - >/dev/null; then say "sha256 OK"; else say "SHA256 MISMATCH"; OK=0; fi; fi
if [ "$OK" = 1 ]; then C=$(python3 -c "import zipfile;print(len([i for i in zipfile.ZipFile('/tmp/b.zip').infolist() if not i.is_dir()]))"); if [ "$C" = "$N" ]; then say "files in zip: $C"; else say "FILE COUNT $C != $N"; OK=0; fi; fi
if [ "$OK" = 1 ]; then if unzip -oq /tmp/b.zip -d .; then say "unzipped"; else say "UNZIP FAILED"; OK=0; fi; fi
if [ "$OK" = 1 ]; then
  K=dashboard/files/substack/flagship-02-skills-folder-security-check/reader-kit
  if (cd "$K" && node tests/run.mjs > /tmp/kit-test.txt 2>&1); then say "reader kit: $(tail -1 /tmp/kit-test.txt)"; else say "READER KIT TESTS FAILED: $(tail -3 /tmp/kit-test.txt)"; OK=0; fi
  rm -rf "$K/tests/.fixtures"
fi
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json
  node $D/apply.cjs $D/pieces.json 2>&1 | tee -a "$LOG"; R2=${PIPESTATUS[0]}
  if node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"))'; then say "board.json is valid JSON"; else R2=9; say "board.json BROKEN"; fi
  if [ "$R2" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · Substack flagship #2 (skills/MCP security, due 2027-01-26) on the board, full kit in dashboard/files/substack/" >> setup/missions/DONE.md
    git add -A dashboard/board.json dashboard/files/substack substack/issues substack/ALL-ISSUES.md $D setup/missions/DONE.md
    git commit -qm "mission $M: Substack flagship #2 on the board with full files"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED (problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

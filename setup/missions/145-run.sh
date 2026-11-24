#!/usr/bin/env bash
# Claude plugin store LinkedIn post (Thu Nov 26): download the bundle, run the full ship gate ONLINE (li_ship), then put it on the board.
# Nothing goes on the board unless the gate passes. Nothing is removed.
set -u
M=145; D=setup/missions/$M; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; F=$(node -e "console.log(require('./$D/bundle.json').folder)")
URL=$(node -e "console.log(require('./$D/bundle.json').url)"); SHA=$(node -e "console.log(require('./$D/bundle.json').sha256)")
if curl -fsSL -o /tmp/b.zip "$URL"; then GOT=$(sha256sum /tmp/b.zip | cut -d' ' -f1); say "zip $(stat -c %s /tmp/b.zip) bytes, sha ${GOT:0:12}"; [ "$GOT" = "$SHA" ] || { say "SHA MISMATCH (want ${SHA:0:12})"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
if [ "$OK" = 1 ]; then unzip -oq /tmp/b.zip -d . && say "unzipped $(unzip -Z1 /tmp/b.zip | grep -vc '/$') files" || { say "UNZIP FAILED"; OK=0; }; fi
if [ "$OK" = 1 ]; then
  cp dashboard/board.json /tmp/board.before.json
  source setup/missions/lib/li-ship.sh
  li_ship "$F" 2>&1 | tee -a "$LOG"; [ "${PIPESTATUS[0]}" = 0 ] || { say "GATE NOT PASSED"; OK=0; }
fi
if [ "$OK" = 1 ]; then
  (cd "$D" && node apply.cjs) >/dev/null 2>&1; node "$D/apply.cjs" 2>&1 | tee -a "$LOG"; R=${PIPESTATUS[0]}
  if [ "$R" = 0 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · Claude plugin store LinkedIn post (36-plugin roster GIF) on the board for Thu Nov 26, gate passed" >> setup/missions/DONE.md
    git add -A dashboard "$F" setup/missions/DONE.md "$D"; git commit -qm "mission $M: Claude plugin store post on the board"; say "COMMITTED"
  else cp /tmp/board.before.json dashboard/board.json; say "NOT COMMITTED (apply problems above)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

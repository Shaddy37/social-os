#!/usr/bin/env bash
# Mission 58 (Nov 13): zip the Kinetic engine + gold reel (harness_kinetic) + fonts + brand files and upload to the ClickUp Music Inbox,
# so Brain can build the Kinetic version of reel 47 (7 Claude Code shortcuts) in its sandbox.
set -u
M=58; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/kit
FONTS=$(find . -path ./node_modules -prune -o \( -name '*.ttf' -o -name '*.woff2' -o -name '*.otf' \) -print | grep -v node_modules | head -60)
say "fonts found:"; echo "$FONTS" | tee -a "$LOG"
zip -qr /tmp/kit/kinetic-kit.zip instagram/reels/kinetic instagram/reels/library/2026-11-10/harness_kinetic instagram/reels/gstack-light brand/video-brand.js brand/assets/logos/claude.svg brand/assets/logos/anthropic.svg instagram/reels/engine/master.py instagram/reels/engine/check.py instagram/reels/engine/setup.py scripts/new-reel.mjs instagram/reels/PLAYBOOK.md instagram/reels/FORMATS.md $FONTS 2>&1 | tee -a "$LOG"
ls -la /tmp/kit | tee -a "$LOG"
unzip -l /tmp/kit/kinetic-kit.zip | tail -3 | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/kit "$LOG"
echo "58 · $(date -u +%Y-%m-%d) · kinetic kit sent to Brain" >> setup/missions/DONE.md
git add setup/missions/DONE.md "$LOG"; git commit -qm "mission 58: kinetic kit sent"
push

#!/usr/bin/env bash
# Mission rv56 (Nov 16): real brand logos (simple-icons repo) for reel 54 chips.
set -u
M=rv56; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
mkdir -p /tmp/tts
for s in rust githubcopilot github googlegemini; do
  for br in develop master; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/$br/icons/$s.svg" -o "/tmp/tts/logo_$s.svg" && { say "GOT $s ($br) $(stat -c %s /tmp/tts/logo_$s.svg)"; break; }; done
  [ -s "/tmp/tts/logo_$s.svg" ] || say "MISS $s"
done
curl -fsSL "https://github.com/github.png?size=256" -o /tmp/tts/logo_github_org.png && say "GOT github org avatar"
curl -fsSL "https://github.com/rust-lang.png?size=256" -o /tmp/tts/logo_rustlang_org.png && say "GOT rust-lang avatar"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv56 · $(date -u +%Y-%m-%d) · logos for r54" >> setup/missions/DONE.md
git add setup/missions/DONE.md "$LOG"; git commit -qm "mission rv56: logos"
push

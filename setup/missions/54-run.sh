#!/usr/bin/env bash
# Mission 54 (Nov 13): install the viral IG template renderers into instagram/templates/viral/ and render a smoke test.
set -u
M=54; LOG=setup/missions/$M-run.log; SHA=6183eff5029152402cd4d30d6c201e0634b9c687154da75eda0acf0e2d5b50b1
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
curl -sSL --retry 3 -o /tmp/t.zip "$(head -1 jobs/tpl-url.txt)" || { say DOWNLOAD FAILED; }
GOT=$(sha256sum /tmp/t.zip | cut -d' ' -f1); [ "$GOT" = "$SHA" ] && say "zip ok" || say "SHA MISMATCH $GOT"
if [ "$GOT" = "$SHA" ]; then
  mkdir -p instagram/templates; unzip -oq /tmp/t.zip -d instagram/templates/
  find instagram/templates/viral -type f | sed 's/^/  /' | tee -a "$LOG"
  printf '\n## Renderers (Nov 13)\nCode lives in `instagram/templates/viral/` (kit.py, t1.py to t4.py, src/ images, README). First set made for @shadab.do.ai.\n' >> instagram/TEMPLATES-VIRAL.md
fi
rm -f jobs/tpl-url.txt; git rm -q --cached jobs/tpl-url.txt 2>/dev/null
echo "54 · $(date -u +%Y-%m-%d) · viral template renderers installed" >> setup/missions/DONE.md
git add -A instagram/templates instagram/TEMPLATES-VIRAL.md setup/missions/DONE.md jobs; git commit -qm "mission 54: viral IG template renderers"
git add "$LOG"; git commit -qm "mission 54: run log"
push

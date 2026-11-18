#!/usr/bin/env bash
# Mission rv59 (Nov 18): new researched hook VO for reel 56, full VO for reel 57 v2 (new design), robust IPO page shots, face cutout, Glass Fintech audit (read only).
set -u
M=rv59; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
python3 scripts/tts_gemini.py 2>&1 | tee -a "$LOG"
mkdir -p /tmp/tts
for f in brand/assets/face.png $(find . -iname '*profile-sticker*' -not -path './node_modules/*' | head -3); do [ -f "$f" ] && cp "$f" "/tmp/tts/face_$(basename "$f")" && say "GOT face $f $(stat -c%s "$f")"; done
for s in anthropic claude; do curl -fsSL "https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/$s.svg" -o "/tmp/tts/logo2_$s.svg" && say "GOT logo $s"; done
say "--- GLASS FINTECH MENTIONS (file:line) ---"
grep -rn -i -E 'glass fintech|glass-fintech|GLASS-FINTECH|code GLASS|\| GLASS \|' --include='*.md' --include='*.json' --include='*.js' --include='*.mjs' --include='*.html' --include='*.txt' . 2>/dev/null | grep -v node_modules | cut -c1-220 | tee -a "$LOG"
say "--- END MENTIONS ---"
ls instagram/reels/library/2026-11-14/r49_thinking_bill 2>/dev/null | tee -a "$LOG"
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1; npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots2.cjs jobs/docshots2.json /tmp/tts 2>&1 | tee -a "$LOG"
ls -la /tmp/tts | tee -a "$LOG"
bash setup/missions/upload_clickup.sh /tmp/tts "$LOG"
echo "rv59 · $(date -u +%Y-%m-%d) · new hooks VO + IPO sources + glass audit" >> setup/missions/DONE.md
git add jobs/tts.json jobs/docshots2.json scripts/shots2.cjs setup/missions/DONE.md "$LOG"; git commit -qm "mission rv59: new hooks VO + IPO sources"
push

#!/usr/bin/env bash
# Mission 80 (Nov 16): Comment Studio shows every free OpenRouter model (own group at the top) + auto-fallback between free models.
set -u
M=80; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node setup/missions/80/80-patch.mjs 2>&1 | tee -a "$LOG"
node --check dashboard/comment-engine.mjs && say "FINAL engine syntax ok"
sed -i 's/^COMMENT_MODEL=$/# COMMENT_MODEL=free picks the newest free model; or paste any model id\nCOMMENT_MODEL=/' .env.example
(node dashboard/server.mjs > /tmp/srv.log 2>&1 &) ; sleep 3
for u in /assets/comments.html /api/comment/options; do say "GET $u $(curl -s -o /dev/null -w '%{http_code}' http://localhost:4321$u)"; done
curl -s -m 20 http://localhost:4321/api/comment/models > /tmp/models.json
node -e 'const d=require("/tmp/models.json");const f=d.models.filter(m=>m.free);console.log("FINAL free models:",f.length,"| paid:",d.models.length-f.length,"| default:",d.default);console.log("FREE LIST:",f.slice(0,25).map(m=>m.id+" ("+Math.round((m.ctx||0)/1000)+"k)").join(", "))' 2>&1 | tee -a "$LOG"
rmdir dashboard/comment/data 2>/dev/null || true
printf '\nFree models (Nov 16, mission 80): the model picker shows every free OpenRouter model in its own group at the top (models under 16k context are hidden, the prompt is big). If a free model is rate limited or down, it tries up to 3 other free ones and tells you which one wrote the comments. Put `COMMENT_MODEL=free` in .env to start on the newest free model.\n' >> dashboard/README.md
echo "80 · $(date -u +%Y-%m-%d) · Comment Studio: free models + fallback" >> setup/missions/DONE.md
git add -A dashboard .env.example setup/missions/DONE.md; git commit -qm "mission 80: Comment Studio free models + fallback"; say "COMMITTED"
git add "$LOG"; git commit -qm "mission 80: run log"; push

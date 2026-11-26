#!/usr/bin/env bash
# Threads day 1 (Nov 26): put the 4 Threads test posts on the board with their real images.
# Images come from the bundle threads-th1.zip on the inbox task; copy text lives in threads/THREADS-posts-<date>.txt.
set -u
M=th1; W=threads-th1; LOG=setup/missions/$M-run.log; DIR=dashboard/files/threads
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
N=0
add() { # title main note texts
  if [ ! -f "$2" ]; then say "MISSING $2"; return; fi
  out=$(node dashboard/add.mjs --type threads --platforms threads --title "$1" --made "$5" --main "$2" --thumb "$2" --texts "$4" --note "$3" --format "threads" 2>&1); say "$out"
  case "$out" in ADDED*|*"already on the board"*) N=$((N+1));; esac
}
if [ "$OK" = 1 ]; then
  add "Threads oss: rust-anything (Prettier 19x faster)" $DIR/2026-11-26/t1-rust-anything.png "18:00 PKT · oss · WTF... opener" threads/THREADS-posts-2026-11-26.txt 2026-11-26
  add "Threads meme: Every AI launch day in 2026" $DIR/2026-11-26/t2-meme-ai-launch-day.png "20:30 PKT · meme · OpenAI/Claude/DeepSeek lineup" threads/THREADS-posts-2026-11-26.txt 2026-11-26
  add "Threads oss: Yogurt (stop paying for Otter and Granola)" $DIR/2026-11-26/t3-yogurt.png "23:00 PKT · oss · Please man... opener" threads/THREADS-posts-2026-11-26.txt 2026-11-26
  add "Threads free: NeonClipping (OpusClip free twin)" $DIR/2026-11-26/t4-neonclipping.png "Nov 27 18:00 PKT · free · Holy Shit... opener" threads/THREADS-posts-2026-11-27.txt 2026-11-27
  say "--- pieces on the board: $N/4"
  node scripts/threads-check.mjs threads/THREADS-posts-2026-11-26.txt 2>&1 | tail -2 | tee -a "$LOG"
  node scripts/threads-check.mjs --selftest 2>&1 | tail -1 | tee -a "$LOG"
  timeout 120 node scripts/board-check.mjs 2>&1 | tail -5 | tee -a "$LOG"
  if [ "$N" = 4 ]; then
    echo "$M · $(date -u +%Y-%m-%d) · board: Threads day-1 set (rust-anything, AI launch-day meme, Yogurt, NeonClipping)" >> setup/missions/DONE.md
    git add -f dashboard/board.json $DIR dashboard/assets/thumbs setup/missions/DONE.md; git commit -qm "mission $M: Threads day-1 set on the board"; say "COMMITTED"
  else say "NOT COMMITTED ($N/4 added)"; fi
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

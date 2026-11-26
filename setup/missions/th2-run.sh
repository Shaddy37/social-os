#!/usr/bin/env bash
# Threads th2 (Nov 26): 60 memes (Nov 27 to Jan 25) + 27 repo posts (Nov 27 to Dec 10) onto the board.
# Bundle threads-th2.zip (inbox task): meme PNGs, meme specs, 14 day files, USED.md, checker + meme engine v2, 7 real logos,
# threads/plan-th2.tsv (kind, date, title, main, note, texts, repo). Repo images are REAL screenshots taken here with threads:shot.
set -u
M=th2; W=threads-th2; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"
OK=1; T=z8ygbxweyb
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
say "bundle url found: ${URL:+yes}"
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped" || { say "UNZIP FAILED"; OK=0; }; else say "DOWNLOAD FAILED"; OK=0; fi
[ "$OK" = 1 ] || { say "NOT COMMITTED"; git add "$LOG"; git commit -qm "mission $M: run log"; push; exit 0; }

say "--- gates"
node scripts/threads-check.mjs --selftest 2>&1 | tail -1 | tee -a "$LOG"
node scripts/threads-check.mjs 2>&1 | tail -1 | tee -a "$LOG"
node scripts/threads-check.mjs 2>&1 | grep -q ' 0 fail' || { say "THREADS CHECK FAILED"; OK=0; }

say "--- tools"
python3 -m pip install --quiet --disable-pip-version-check pillow cairosvg 2>&1 | tail -1
npm install --no-audit --no-fund --silent >/dev/null 2>&1 && say "npm ok" || say "npm install failed"
npx playwright install --with-deps chromium >/dev/null 2>&1 && say "chromium ok" || say "chromium install failed"
python3 scripts/threads_meme.py threads/memes/2026-11-27-black-friday.json /tmp/meme-smoke.png 2>&1 | tail -1 | tee -a "$LOG"

say "--- real repo screenshots"
SHOT=0; SFAIL=0
while IFS=$'\t' read -r kind day title main note texts repo; do
  [ "$kind" = shot ] || continue
  mkdir -p "$(dirname "$main")"
  if timeout 120 node scripts/threads-shot.mjs "$repo" "$main" >/tmp/shot.log 2>&1 && [ -f "$main" ]; then SHOT=$((SHOT+1)); rm -f "${main%.png}.raw.png"; else SFAIL=$((SFAIL+1)); say "SHOT FAILED $repo: $(tail -2 /tmp/shot.log | tr '\n' ' ')"; fi
done < threads/plan-th2.tsv
say "shots: $SHOT ok, $SFAIL failed"

say "--- board"
N=0; MISS=0
while IFS=$'\t' read -r kind day title main note texts repo; do
  if [ ! -f "$main" ]; then MISS=$((MISS+1)); say "MISSING $main"; continue; fi
  out=$(node dashboard/add.mjs --type threads --platforms threads --title "$title" --made "$day" --main "$main" --thumb "$main" --texts "$texts" --note "$note" --format threads 2>&1 | tail -1)
  case "$out" in ADDED*|*"already on the board"*) N=$((N+1));; *) say "ADD FAILED $title: $out";; esac
done < threads/plan-th2.tsv
say "pieces on the board: $N/87 (missing image: $MISS)"
timeout 180 node scripts/board-check.mjs 2>&1 | tail -3 | tee -a "$LOG"

if [ "$OK" = 1 ] && [ "$N" -gt 0 ]; then
  echo "$M · $(date -u +%Y-%m-%d) · Threads: $N/87 pieces on the board (60 memes Nov 27 to Jan 25, repo posts to Dec 10), shots $SHOT ok / $SFAIL failed" >> setup/missions/DONE.md
  git add -f dashboard/board.json dashboard/files/threads dashboard/assets/thumbs threads scripts/threads-check.mjs scripts/threads_meme.py brand/assets/logos setup/missions/DONE.md
  git commit -qm "mission $M: Threads 2-month set on the board ($N/87)"; say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

#!/usr/bin/env bash
# Mission 19, run by Brain on GitHub (Shadab, Nov 9, 13:03: "we need a post for facbook right now").
# Post 2: claude-coffee-break (fact-card, humor, dark). Render, judge, pack (logs USED + RESULTS), then a public image link in
# facebook/library/SHARE.md so he sees it in ClickUp. Plus: fb:pack now finds a dark render (out/card-dark.png).
set -u
M=19; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
OUT=""
run() { say ""; say "\$ $*"; OUT=$("$@" 2>&1); local c=$?; echo "$OUT" | tail -n ${TAIL:-40} | tee -a "$LOG"; return $c; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
stop() { say ""; say "MISSION $M: STOPPED at $1. Nothing was changed except this log."; git reset -q --hard; git clean -qfd -e "$LOG"
  git add "$LOG"; git commit -qm "mission $M: stopped at $1 (log only)"; push; exit 0; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC, commit $(git rev-parse --short HEAD)"
S=facebook/posts/2026-11-09-claude-coffee-break
have=$(git hash-object facebook/engine/pack.mjs); [ "$have" = "3a1b426c9b2dd5bd888189132677f82ecbf6894d" ] || stop "pack.mjs changed since Brain read it ($have)"
[ -e "$S" ] && stop "$S already exists"
cp -r setup/missions/19/files/. . || stop "copying the files"
python3 - <<'PY' || stop "the pack edit"
f = 'facebook/engine/pack.mjs'; s = open(f, encoding='utf-8').read()
old = "const img = [path.join(dir, 'out/card.png'), "
assert s.count(old) == 1, 'anchor'
open(f, 'w', encoding='utf-8').write(s.replace(old, "const img = [path.join(dir, 'out/card.png'), path.join(dir, 'out/card-dark.png'), "))
print('pack edit done')
PY
node --check facebook/engine/pack.mjs || stop "syntax of pack.mjs"
run npm install --no-audit --no-fund --no-package-lock || stop "npm install"
TAIL=3 run node facebook/engine/selftest.mjs; echo "$OUT" | grep -q "FB SELFTEST: ALL PASS" || stop "fb:selftest"
TAIL=3 run npx playwright install --with-deps chromium || stop "playwright"
TAIL=4 run node facebook/engine/render.mjs $S; echo "$OUT" | grep -q "^FITS" || stop "the render"
cat $S/out/layout.json | tee -a "$LOG"
TAIL=12 run node facebook/engine/check.mjs $S; echo "$OUT" | grep -q "^READY" || stop "the judge"
TAIL=6 run node facebook/engine/pack.mjs $S; echo "$OUT" | grep -q "^PACKED" || stop "the pack"
P=facebook/library/posts/2026-11-09-claude-coffee-break/card.png
mkdir -p facebook/library/drafts; cp "$P" facebook/library/drafts/2026-11-09-claude-coffee-break.png
OUTF=facebook/library/SHARE.md
r=$(curl -s -m 90 -F key=6d207e02198a847aa98d0a2a901485a5 -F action=upload -F format=json -F "source=@$P" https://freeimage.host/api/1/upload)
u=$(echo "$r" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{console.log(JSON.parse(s).image.url||"")}catch{console.log("")}})')
case "$u" in https://*) say "LINK freeimage $P $u"; echo "| $(date -u +%F) | $P | freeimage | $u |" >> "$OUTF" ;; *) say "upload FAIL: ${r:0:120}" ;; esac
echo "19 · $(date -u +%Y-%m-%d) · Facebook post 2 (claude-coffee-break) rendered, packed, public link; fb:pack finds dark renders (run by Brain on GitHub)" >> setup/missions/DONE.md
rm -rf setup/missions/19/files
git add -A -- . ':!node_modules' ':!**/out/**' ':!out/**' ':!'"$LOG"
git commit -qm "mission 19: Facebook post 2 (claude-coffee-break), packed + public link"
say ""; say "MISSION 19 REPORT"; say "pushed: $(git log --oneline -1)"
git add "$LOG"; git commit -qm "mission 19: run log"
push

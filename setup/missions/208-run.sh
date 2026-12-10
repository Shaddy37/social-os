#!/usr/bin/env bash
# Mission 208 (Dec 10): v2 caption + 5 hooks for the Sat Dec 12 Nano Banana 3 post (Shadab rejected v1: "all hooks are bad"). Text only, the GIF stays. Logs the lesson in linkedin/TASTE-LOG.md.
set -u
M=208; LOG=setup/missions/$M-run.log; D=setup/missions/208; P=linkedin/posts/2026-12-12-nano-banana-3
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
for f in $P/linkedin.txt $P/hooks.txt $P/facts.txt $P/review.md $P/c1.txt $P/brief.txt $P/idea.md $P/nano-banana-3.gif $D/apply208.cjs $D/copy208.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
python3 -c "import hashlib,re;p='$P';h=hashlib.sha256(open(p+'/linkedin.txt','rb').read()).hexdigest();r=open(p+'/review.md').read();open(p+'/review.md','w').write(re.sub(r'^post-sha: .*$','post-sha: '+h,r,flags=re.M));print('review stamped',h[:12])" | tee -a "$LOG"
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply208.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  python3 - <<'PY'
p='linkedin/TASTE-LOG.md'; s=open(p).read()
add="""## 2026-12-10
- REJECTED (6:50 PM): the Nano Banana 3 caption and all 5 hooks ("veyr veyr bad... why you bad at writing hooks"). v1 opened on jargon ("I'd skip 1K on Google's new image model"), hid the brand behind "Google's new image model", and had no tension a normal reader feels.
- RULE: write hooks from HIS winners first (data/me/li-analytics-2026-12-04.md): a giant brand + "just" + a plain win or a pain everyone knows ("Anthropic just dropped 13 free AI courses" 72,182). Charlie's patterns come second. Never open on a spec, a price tier or a setting.
- APPROVED v2 hook: "Google just fixed the worst part of AI images." / "Edit ONE object, keep the rest. Plus 5 more tricks:"
- REJECTED (2:27 PM): text-only cheat sheet cards ("make the visusl better"). APPROVED: a live mini demo inside every feature card (layout cheatsheet-demo-cards).

"""
i=s.find('\n## ')
s=s[:i+1]+add+s[i+1:] if i>=0 else s+'\n'+add
open(p,'w').write(s); print('taste log updated')
PY
  echo "208 · $(date -u +%Y-%m-%d) · Sat Dec 12 Nano Banana 3: v2 caption + 5 hooks (v1 rejected), taste log updated." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md; git commit -qm "mission $M: v2 caption + hooks for Sat Dec 12 Nano Banana 3" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout HEAD~1 -- $P/linkedin.txt $P/hooks.txt $P/facts.txt $P/review.md 2>/dev/null; git checkout HEAD -- $P/.gate.json 2>/dev/null; git add -A $P dashboard; git commit -qm "mission $M: rolled back (gate failed)"; say "NOT COMMITTED (old caption restored)"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

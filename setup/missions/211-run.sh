#!/usr/bin/env bash
# Mission 211 (Fri Dec 11): swap in caption v3 (SHADAB-COACH, 49/60) + new GIF with no face, no CTA, no Substack footer (Shadab, Dec 11 9:03 AM). Adds a "byline: off" switch to li-visual-check. Package li211.zip on task z8ygby0r6g.
set -u
M=211; W=li211; LOG=setup/missions/$M-run.log; D=setup/missions/209; T=z8ygby0r6g; P=linkedin/posts/2026-12-11-free-ai-path-2027
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in dashboard/files/2026-12-11/li-free-ai-path-2027.gif dashboard/files/2026-12-11/li-free-ai-path-2027-still.png dashboard/assets/thumbs/li-2026-12-11-free-ai-path-2027.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/alt_text.txt $P/free-ai-path-2027.gif $P/free-ai-path-2027.png $P/_build/v1.html $P/_build/a/face.png $D/apply209.cjs $D/copy209.json; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
python3 - <<'PYX' 2>&1 | tee -a "$LOG"
p='scripts/li-visual-check.mjs';s=open(p).read()
if 'BYLINE_OFF' not in s:
    a="const red = [], ok = [];"
    s=s.replace(a,a+"\n// Dec 11 (Shadab: \"no cta in image no image of me i wanna try something new today\"): brief.txt \"byline: off\" skips the face + Substack footer rule for that post only.\nconst BYLINE_OFF = ['brief.txt', path.join('_build','brief.txt')].map(f => path.join(dir, f)).some(f => fs.existsSync(f) && /^byline:\\s*off\\b/mi.test(fs.readFileSync(f, 'utf8')));\nif (BYLINE_OFF) ok.push('byline off by brief (Shadab call): no face, no Substack footer on this image');",1)
    s=s.replace("if (!/face\\.png/i.test(s))","if (!BYLINE_OFF && !/face\\.png/i.test(s))",1)
    s=s.replace("if (!/substack/i.test(s))","if (!BYLINE_OFF && !/substack/i.test(s))",1)
    open(p,'w').write(s); print('visual check patched:', s.count('BYLINE_OFF'), 'refs')
else: print('visual check already has BYLINE_OFF')
PYX
python3 -c "import hashlib,re;p='$P';h=hashlib.sha256(open(p+'/linkedin.txt','rb').read()).hexdigest();r=open(p+'/review.md').read();open(p+'/review.md','w').write(re.sub(r'^post-sha: .*$','post-sha: '+h,r,flags=re.M));print('review stamped',h[:12])" | tee -a "$LOG"
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -30 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-11 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply209.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "211 · $(date -u +%Y-%m-%d) · Fri Dec 11: caption v3 (SHADAB-COACH) + no-face, no-CTA GIF; byline: off switch in li-visual-check." >> setup/missions/DONE.md
  git add -A linkedin dashboard $D setup/missions/DONE.md scripts/li-visual-check.mjs; git commit -qm "mission $M: Fri Dec 11 caption v3 + no-face no-CTA visual" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard 2>/dev/null; git checkout -- $P dashboard scripts 2>/dev/null; git clean -fdq $P 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

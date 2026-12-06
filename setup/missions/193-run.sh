#!/usr/bin/env bash
# Mission 193 (Sun Dec 6): Lara story post "My AI agents followed a lie for 26 days" (AGENTS.md line 22 said Cloudflare Workers, the site runs on Hostinger).
# Package li193.zip on ClickUp task z8ygby01pp: post folder, board files, apply193.cjs + copy193.json, and the 3 top-creator reference GIFs Shadab sent (references/top-creators-dec6).
# Also: taste log (editor window REJECTED for a story, confession scene APPROVED) and a pointer in linkedin/VISUALS.md to the new visual bar.
set -u
M=193; W=li193; LOG=setup/missions/$M-run.log; D=setup/missions/193; T=z8ygby01pp; P=linkedin/posts/2026-12-06-agents-md-lie
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
python3 -c 'import PIL' 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow 2>/dev/null || pip install -q pillow 2>/dev/null
python3 -c 'import PIL;print("pillow",PIL.__version__)' 2>&1 | tee -a "$LOG"
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
# taste log (VISUALS.md step 0.4), newest first
node -e '
const fs=require("fs");const f="linkedin/TASTE-LOG.md";let s=fs.readFileSync(f,"utf8");
if(!s.includes("## 2026-12-06")){const add="## 2026-12-06\n- REJECTED: an editor-window visual (search panel, diff, status bar) for a personal story: \"This is a personal story... The visuals is telling nothing.\"\n- REJECTED: a flat caption: \"the hook should get tension. The hook should be very very great.\"\n- APPROVED: a personal confession scene for a Lara story: MY MISTAKE tag, a taped AGENTS.md printout with line 22 circled in red marker, Shadab sticker BIG with a speech bubble, a calendar with 26 days crossed out, a sticky note twist (116 days later). Layout confession-desk, frame document. Caption: dated present-tense beats (Jul 15, Aug 10, Dec 4), each worse than the last.\n- BAR: references/top-creators-dec6 (Hamza Khalid, Charlie Hills, Muhammad Ayan): one real object that carries the content, one-line title, content complete from frame 1, real details.\n\n";s=s.replace(/\n## 2026-12-05/,"\n"+add+"## 2026-12-05");fs.writeFileSync(f,s);console.log("taste log updated")}' 2>&1 | tee -a "$LOG"
# visual bar pointer (append once, nothing else in VISUALS.md changes)
node -e '
const fs=require("fs");const f="linkedin/VISUALS.md";let s=fs.readFileSync(f,"utf8");
if(!s.includes("top-creators-dec6")){s=s.replace(/\s*$/,"\n\n## The visual bar and story posts (Shadab, Dec 6, 2026)\n- Before ANY LinkedIn visual, open references/top-creators-dec6/README.md and the 3 GIFs. Beat them: one real object that carries the content, a one-line title, content complete from frame 1, real details.\n- Lara or personal story posts: the visual tells the story by itself. Sticker face.png BIG (300px or more), the real object of the moment (printout, screen, receipt) with red marker, the cost as something countable (crossed-out calendar days), the twist on a sticky note. Never a plain tool screenshot for a story.\n");fs.writeFileSync(f,s);console.log("VISUALS.md pointer added")}' 2>&1 | tee -a "$LOG"
for f in dashboard/files/2026-12-06/li-agents-md-lie.gif dashboard/files/2026-12-06/li-agents-md-lie-still.png dashboard/assets/thumbs/li-2026-12-06-agents-md-lie.png $P/linkedin.txt $P/c1.txt $P/hooks.txt $P/brief.txt $P/facts.txt $P/idea.md $P/review.md $P/agents-md-lie.gif $P/agents-md-lie.png $P/_build/v1.html $P/_build/face.png $D/apply193.cjs $D/copy193.json references/top-creators-dec6/README.md references/top-creators-dec6/r27-hamza-khalid-32-skills.gif references/top-creators-dec6/r28-charlie-hills-27-ai-skills.gif references/top-creators-dec6/r29-muhammad-ayan-25-repos.gif; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
cp dashboard/board.json /tmp/board.before.json
run() { "$@" > /tmp/step.out 2>&1; local r=$?; cat /tmp/step.out | tee -a "$LOG" >/dev/null; tail -25 /tmp/step.out; [ $r = 0 ] || { say "STEP FAILED: $*"; OK=0; }; }
[ "$OK" = 1 ] && { node scripts/li-90.mjs status --for 2026-12-06 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-visual-check.mjs $P
[ "$OK" = 1 ] && { node scripts/li-caption-check.mjs $P/linkedin.txt 2>&1 | tee -a "$LOG" >/dev/null; }
[ "$OK" = 1 ] && run node scripts/li-gate.mjs $P
[ "$OK" = 1 ] && run node $D/apply193.cjs
[ "$OK" = 1 ] && run node -e 'JSON.parse(require("fs").readFileSync("dashboard/board.json","utf8"));console.log("board.json valid")'
[ "$OK" = 1 ] && run npm run -s linkcheck
if [ "$OK" = 1 ]; then
  echo "193 · $(date -u +%Y-%m-%d) · Sun Dec 6: Lara story, my AGENTS.md lied to my AI agents for 26 days (confession GIF) + FB, Substack Note, X, Pinterest tabs; top-creator visual bar saved (references/top-creators-dec6)" >> setup/missions/DONE.md
  git add -A linkedin dashboard references $D setup/missions/DONE.md; git commit -qm "mission $M: Sun Dec 6 AGENTS.md story on the board + visual bar" && say "COMMITTED"
else cp /tmp/board.before.json dashboard/board.json; git checkout -- dashboard/files linkedin/TASTE-LOG.md linkedin/VISUALS.md 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

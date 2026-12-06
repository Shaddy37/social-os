#!/usr/bin/env bash
# Mission 195 (Sun Dec 6): save the Prompt Drop format (Shadab: "this is the moment that would make you perfect").
# li195.zip (ClickUp task z8ygby01pp): linkedin/PROMPT-DROP.md + references/top-creators-dec6/r30-hamza-khalid-prompt-drop-shorts.gif
# Then: one router section appended to linkedin/FRAMEWORKS.md and one row to references/top-creators-dec6/README.md. Nothing else changes.
set -u
M=195; W=li195; LOG=setup/missions/$M-run.log; T=z8ygby01pp
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const a=(t.attachments||[]).filter(x=>(x.title||"").includes("'$W'.zip")).sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in linkedin/PROMPT-DROP.md references/top-creators-dec6/r30-hamza-khalid-prompt-drop-shorts.gif; do if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
[ "$OK" = 1 ] && node -e '
const fs=require("fs");
let f="linkedin/FRAMEWORKS.md",s=fs.readFileSync(f,"utf8");
if(!s.includes("PROMPT-DROP.md")){s=s.replace(/\s*$/,"\n\n## Prompt Drop: the 3rd format (Shadab, Dec 6, 2026)\n- Router: a post that hands the reader ONE full copy-paste prompt for an outcome trending this week (\"Paste this prompt into Claude Code\") uses linkedin/PROMPT-DROP.md, not Charlie, not Lara.\n- It needs Shadab own outputs from that exact prompt (no proof = no post) and the prompt on his Substack, linked in the body.\n- Gate support for \"Framework: prompt\" ships with the first Prompt Drop.\n");fs.writeFileSync(f,s);console.log("FRAMEWORKS.md: Prompt Drop router added")}else console.log("FRAMEWORKS.md already has it");
f="references/top-creators-dec6/README.md";s=fs.readFileSync(f,"utf8");
if(!s.includes("r30-hamza")){s=s.replace("\nShared rules they all follow:","| r30-hamza-khalid-prompt-drop-shorts.gif | Hamza Khalid (Dec 6) | a prompt card: the full copy-paste prompt in 2 columns with marker highlights, a Copy prompt chip, and a proof panel of 4 Shorts he made with it cycling | THE PROMPT DROP (linkedin/PROMPT-DROP.md): trending outcome + full prompt + his own outputs + Substack link to copy it |\n\nShared rules they all follow:");fs.writeFileSync(f,s);console.log("README row added")}' 2>&1 | tee -a "$LOG"
if [ "$OK" = 1 ]; then
  echo "195 · $(date -u +%Y-%m-%d) · Prompt Drop saved as the 3rd LinkedIn format (linkedin/PROMPT-DROP.md, FRAMEWORKS.md router, reference r30)" >> setup/missions/DONE.md
  git add -A linkedin references setup/missions/DONE.md; git commit -qm "mission $M: Prompt Drop format saved" && say "COMMITTED"
else say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

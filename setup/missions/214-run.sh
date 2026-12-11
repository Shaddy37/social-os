#!/usr/bin/env bash
# Mission 214 (Dec 11): install the Donnelly caption coach as the Social OS default. Package os214.zip on task z8ygby0tyy.
# Shadab, Dec 11 12:59 PKT: "push chris doneely system for making posts for caption to os and on default make sure to use it if i ever need the charlie hills verion i will simply say to agent make me charli hills version for this"
set -u
M=214; W=os214; LOG=setup/missions/$M-run.log; T=z8ygby0tyy
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN ($W), $(date -u +'%Y-%m-%d %H:%M') UTC"; OK=1
curl -fsSL -H "Authorization: $CLICKUP_TOKEN" "https://api.clickup.com/api/v2/task/$T" -o /tmp/task.json || say "TASK FETCH FAILED"
URL=$(node -e 'const t=require("/tmp/task.json");const z=(t.attachments||[]).filter(x=>/\.zip$/i.test(x.title||x.url||""));const a=(z.filter(x=>(x.title||"").includes("'$W'.zip"))[0])||z.sort((x,y)=>(+y.date)-(+x.date))[0];console.log(a?a.url:"")')
if [ -n "$URL" ] && { curl -fsSL -o /tmp/b.zip "$URL" || curl -fsSL -H "Authorization: $CLICKUP_TOKEN" -o /tmp/b.zip "$URL"; }; then unzip -oq /tmp/b.zip -d . && say "unzipped $(stat -c %s /tmp/b.zip) bytes"; else say "DOWNLOAD FAILED"; OK=0; fi
for f in linkedin/COACH.md linkedin/TONE-OF-VOICE.md linkedin/coach-source/coach-system-prompt.md linkedin/coach-source/post-structure.md linkedin/coach-source/anti-ai-writing.md linkedin/coach-source/hook-templates.md; do
  if [ -s "$f" ]; then say "OK $f $(stat -c %s "$f") bytes"; else say "MISSING $f"; OK=0; fi; done
python3 - <<'PYX' 2>&1 | tee -a "$LOG"
import os
MARK='<!-- caption-default-dec11 -->'
BLOCK=MARK+'''
## LinkedIn captions: default system (Shadab, Dec 11 2026)
Every LinkedIn caption is written and scored with **linkedin/COACH.md** (Chris Donnelly's coach system, adapted to Shadab's own data) and **linkedin/TONE-OF-VOICE.md**: hook, pain, value, dream picture, one question, one CTA; the merged anti-AI rules; a score out of 60 in a fresh pass (ship at 48+, no part under 7). Post types (drop, charlie, lara) still set the format and the board gate.
Charlie Hills captions **only** when Shadab says "make me charlie hills version": then use linkedin/SYSTEM-CHARLIE.md and the charlie--os post-writer.
'''
for p in ['AGENTS.md','CLAUDE.md','GEMINI.md','BRAIN-MEMORY.md','linkedin/FRAMEWORKS.md']:
    if not os.path.exists(p): print('skip (missing)',p); continue
    s=open(p).read()
    if MARK in s: print('already has block',p); continue
    L=s.split('\n',1)
    s=(L[0]+'\n\n'+BLOCK+'\n'+(L[1] if len(L)>1 else '')) if L[0].startswith('#') else BLOCK+'\n'+s
    open(p,'w').write(s); print('added block',p)
p='linkedin/SYSTEM-CHARLIE.md'
if os.path.exists(p):
    s=open(p).read()
    if MARK not in s:
        note=MARK+'\n> On request only (Dec 11 2026): use this file when Shadab says "make me charlie hills version". The default caption system is linkedin/COACH.md.\n'
        L=s.split('\n',1); s=L[0]+'\n\n'+note+'\n'+(L[1] if len(L)>1 else ''); open(p,'w').write(s); print('added on-request note',p)
PYX
grep -l "caption-default-dec11" AGENTS.md CLAUDE.md GEMINI.md BRAIN-MEMORY.md linkedin/FRAMEWORKS.md linkedin/SYSTEM-CHARLIE.md 2>/dev/null | tee -a "$LOG"
if [ "$OK" = 1 ]; then npm run -s linkcheck 2>&1 | tail -3 | tee -a "$LOG"; fi
if [ "$OK" = 1 ]; then
  echo "214 · $(date -u +%Y-%m-%d) · Donnelly caption coach installed as default (linkedin/COACH.md + TONE-OF-VOICE.md + coach-source); Charlie Hills on request." >> setup/missions/DONE.md
  git add -A linkedin AGENTS.md CLAUDE.md GEMINI.md BRAIN-MEMORY.md setup/missions/DONE.md; git commit -qm "mission $M: Donnelly caption coach is the default caption system" && say "COMMITTED"
else git checkout -- . 2>/dev/null; git clean -fdq linkedin/coach-source 2>/dev/null; say "NOT COMMITTED"; fi
git add "$LOG"; git commit -qm "mission $M: run log"; push

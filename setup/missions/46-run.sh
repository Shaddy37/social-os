#!/usr/bin/env bash
# Mission 46 (Nov 12, 19:30 PKT): wire the Nov 12 OS update into the files Brain did not rewrite whole:
# dashboard board seed, reels LEARNED.md (Cream Cut), AGENTS.md (dashboard, X lane, Cream Cut, handoff), substack PLAYBOOK (CTA rule), package.json (npm run dashboard).
set -u
M=46; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/reels/LEARNED.md <<'X'

## Nov 12, 2026 · CREAM CUT becomes the default voiceover style
- Shadab, 6:38 PM: "make reel like this exclude the avatar the character the animation of this reel make reels aniamtion like these in this reference reel exclude character the cretor below" (reference: a cream-background Claude rant reel with a creator on camera; the creator is excluded).
- Rule: cream canvas, one prop or window card per beat every 1 to 2 s, slide-up entrances, hard cuts, static camera, word-by-word captions with serif italic keywords, foley sound. Real screenshots still required.
- Lives in: instagram/reels/STYLES.md (default), instagram/reels/cream-cut/README.md (rules + pipeline), cream-cut/gold/r45_claude_seo.py (gold).
- Same day: the first Claude SEO reel (gradient Highlight look) was called "needs work"; the Cream Cut v2 replaced it.
X
python3 - <<'PY'
import json
a=open('AGENTS.md').read()
if 'npm run dashboard' not in a:
    a=a.replace("```\n/update          (pulls the newest OS from GitHub: Brain pushes improvements there)\nnpm run today\n```",
"```\n/update          (pulls the newest OS from GitHub: Brain pushes improvements there)\nnpm run today\nnpm run dashboard   (http://localhost:4321: every piece, what is still unposted, the 6-week history)\n```\n\nNewest handoff: `HANDOFF-2026-11-12.md`. Reel default style: **Cream Cut** (`instagram/reels/STYLES.md`, `instagram/reels/cream-cut/README.md`); STYLES.md beats the older look lines in law 28. X lane: `x/README.md` (3 posts a day). Every finished piece goes on the dashboard (`DISTRIBUTION.md` 2).")
    open('AGENTS.md','w').write(a)
p=open('substack/PLAYBOOK.md').read()
if 'LEARNED-2026-11-12' not in p:
    p=p.replace("No default offer/footer, generic \"free AI guides\" ending, AI-detector certificate or personal anecdote requirement.",
"No generic \"free AI guides\" ending, AI-detector certificate or personal anecdote requirement. **CTAs inside the article are required (Nov 12):** subscribe after the intro, share in the middle, a comment question, subscribe again at the end and a P.S. restack ask, each written for that article (`LEARNED-2026-11-12.md`).")
    open('substack/PLAYBOOK.md','w').write(p)
j=json.load(open('package.json')); j['scripts']['dashboard']='node dashboard/server.mjs'; j['scripts']['dashboard:add']='node dashboard/add.mjs'
open('package.json','w').write(json.dumps(j,indent=2)+'\n')
print('EDIT 46 DONE')
PY
python3 dashboard/seed_board.py | tee -a "$LOG"
grep -q "npm run dashboard" AGENTS.md && say "AGENTS.md ok" || say "AGENTS.md anchor NOT found"
grep -q "LEARNED-2026-11-12" substack/PLAYBOOK.md && say "PLAYBOOK ok" || say "PLAYBOOK anchor NOT found"
node -e "JSON.parse(require('fs').readFileSync('dashboard/board.json'))" && say "board.json ok"
node --check dashboard/server.mjs && node --check dashboard/add.mjs && say "dashboard scripts ok"
for f in instagram/reels/cream-cut/*.py instagram/reels/cream-cut/gold/*.py; do python3 -m py_compile "$f" && say "py ok $f" || say "PY FAIL $f"; done
echo "46 · $(date -u +%Y-%m-%d) · Nov 12 OS update wired: Cream Cut default, dashboard, X lane, Substack CTAs (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A dashboard/board.json instagram/reels/LEARNED.md AGENTS.md substack/PLAYBOOK.md package.json setup/missions/DONE.md; git commit -qm "mission 46: wire Nov 12 OS update"
git add "$LOG"; git commit -qm "mission 46: run log"
push

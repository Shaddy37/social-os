#!/usr/bin/env bash
# Mission 37 (Nov 9, 20:10): log gstack-light reels 32-33 + the thumbnail rule in USED.md and LEARNED.md.
set -u
M=37; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 9 · gstack-light batch B (reels 32-33, VO, Puck)
- 32 agent-browser (Vercel Labs): Vercel Labs logo + star chip counting to 48,176, logo into repo card (3,288 forks, Apache-2.0), install terminal (npm install -g agent-browser, agent-browser install), README loop terminal (open example.com, snapshot -i with - link "Learn more" [ref=e1] highlighted, click @e1, get url), README quote card "A click fails, instead of reporting success" + consent banner line, skill terminal (npx skills add vercel-labs/agent-browser, agent-browser mcp), macOS / Windows / Linux cards. Big Vercel triangle corners. CTA: "Save this for the next time your agent says it can't see the page." Bed: Cinematic Lofi Beat (Seth_Makes_Sounds, CC0)
- 33 Lemo Opuscar: scrolling wall of 50 real demo-film frames from docs/cover.jpg (LemoLab, CC BY 4.0, credited in captions) + Claude Code disc, Lemomo lemon avatar into lemomo-ai/lemo-opuscar card (13,937 / 1,667 / MIT), style pills (Watercolor Brush, Ukiyo-e, 16-bit Pixel RPG, 1920s Newsreel), Picture / Music / Voice cards, No video generation + No stock footage pills, install terminal (claude plugin marketplace add lemomo-ai/lemo-opuscar, claude plugin install lemo-opuscar@lemolab), README watercolor coffee-farm prompt typed, make-a-style-your-own quote, 30-60 min fair-warning card, 13,937 hero counter. Big Claude corners. CTA: "Save this before you pay for another video tool." Bed: LoFi Hip Hop Beat (b1l2m3, CC0)
- Thumbnails 30-33: cover 1080x1920 (text inside the 3:4 grid crop) + Pinterest pin 1000x1500 (2:3 crop of the cover).
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 9, 2026 · reels 32-33
- Owner: every reel needs a perfect thumbnail. Make a cover (1080x1920, all text and faces inside the centre 1080x1440 so the 3:4 profile grid never cuts it) and a 1000x1500 pin. Hook text huge, real assets only.
- Gemini TTS once SPOKE the tag "<short pause>" out loud when it opened the final sentence of a body part. Transcribe every voice and cut any spoken tag before mixing; prefer putting <short pause> mid-sentence or at the start of the CTA part.
- Org repos without a person (Vercel Labs, Lemomo): fly the org avatar into the repo card instead of a face.
- A wall of real frames from the README cover image makes a strong frame-0 hook (check the licence: CC BY needs a credit in the caption).
EOF
echo "37 · $(date -u +%Y-%m-%d) · reels 32-33 + thumbnails logged (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 37: reels 32-33 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 37: run log"
push

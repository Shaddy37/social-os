#!/usr/bin/env bash
# Mission 35 (Nov 9, 20:00): log gstack-light reels 30-31 in USED.md and LEARNED.md.
set -u
M=35; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 9 · gstack-light batch A (reels 30-31, VO, Puck)
- 30 Matt Pocock skills: hero star counter 0 > 319,238 at frame 0, Matt's real photo + GitHub bio "TypeScript wizard. Ex-Vercel, Stately.", photo into mattpocock/skills repo card (26,726 forks, MIT), install terminal (claude plugin install mattpocock-skills@claude-plugins-official, /setup-matt-pocock-skills), skills terminal (/grill-me + Pragmatic Programmer quote, /tdd, /improve-codebase-architecture), hosts Claude Code / Codex / Copilot / Gemini CLI, MIT + Free pills. Big Claude corner logos. CTA: "Send this to the dev whose agent never asks a single question." Bed: Retro Style Game Beat (BenDerhover, CC0)
- 31 Impeccable: real README "without" guesthouse page at frame 0 with thin serif + pill buttons boxed, Paul Bakaus real photo ("Created jQuery UI and Google for Creators"), pbakaus/impeccable card 106,589 / 6,336 / Apache-2.0, README before/after push swap, terminal npx impeccable install + /impeccable init, 6 command cards (bolder, quieter, polish, critique, audit, +19 more), npx impeccable detect src/ + No LLM / No API key pills, hosts Claude Code / Cursor / Codex / +16. Big Octocat corner logos. CTA: "Send this to the friend whose landing page looks like everyone else's." Bed: 2019-11-29 2 (Doctor_Dreamchip, CC0)
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 9, 2026 · gstack-light (reels 30-31)
- Owner: reels 25/26 had small browser screenshots and small corner logos. From reel 30 every VO reel is gstack-light (instagram/reels/kinetic/GSTACK-LIGHT.md): real photos, big repo cards, typed real commands, big corner logos, links in every caption, 2 per turn, quality over quantity.
- position:relative on a reel element (.photo, .ba) pushes it into normal flow: force position:absolute.
- SVG logos can't be imported from outside; use the brand's GitHub org avatar PNG (api.github.com/users/<org> > avatar_url).
EOF
echo "35 · $(date -u +%Y-%m-%d) · gstack-light reels 30-31 logged (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 35: reels 30-31 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 35: run log"
push

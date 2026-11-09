#!/usr/bin/env bash
# Mission 33 (Nov 9, 19:10): log batch 1 of the 200-reel sprint (reels 25-29) in USED.md and LEARNED.md.
set -u
M=33; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 9 · sprint batch 1 (reels 25-29, VO, Puck)
- 25 DeepSeek Harness (gstack): deepseek-ai/deepseek-harness page + star box, repo card flap 277,115 / 33,961 forks / MIT, README everything-is-a-plugin + developer preview + COMPATIBILITY-BREAKING line, terminal npx @deepseek-ai/dsh web, port 3080 line, MIT stat card. CTA: "Save this for the weekend you finally try a new agent." Bed: LoFi Hip Hop Beat (b1l2m3, CC0)
- 26 agent-desktop (gstack): vercel-labs/agent-desktop page ("Computer use CLI for AI agents", 20k star box), repo card flap 19,633 / 1,457 / Apache-2.0, terminal Quick start (snapshot Finder, JSON envelope with ref_id @s8f3k2p9:e8 highlighted, click, snapshot), README How it works diagram, npm install -g agent-desktop. CTA: "Send this to the dev still automating with screenshots." Bed: Good Vibe Background Music (Seth_Makes_Sounds, CC0)
- 27 PhotoCraft (highlight): README app shots (The Great Wave + Curves, Girl with a Pearl Earring mask, Starry Night Twirl), README header lines, storytold/photocraft 78.1k star box, 307 / 309 stat card, photocraft-cli run + mcp terminal. CTA: "Send this to the designer still paying for Photoshop." Bed: Cinematic Lofi Beat (Seth_Makes_Sounds, CC0)
- 28 Claude prompt caching (evergreen, highlight): Claude Platform Docs pricing table (Opus 5.5 $4 / $8 / $0.20 boxed), cache_control line, multipliers 1.25x / 0.1x, 0.05x footnote, 0.1x stat card. CTA: "Send this to whoever writes your Claude API calls." Bed: Lofi Beat Loafy (Seth_Makes_Sounds, CC0)
- 29 Claude Code worktrees (evergreen, gstack terminals + highlight): docs section "Run parallel sessions with worktrees", terminal 1 claude --worktree feature-auth, terminal 2 claude --worktree fix-login-bug, "at least one commit first", background agents. CTA: "Save this for the day one agent isn't enough." Bed: soundsfromtheworld (Seth_Makes_Sounds, CC0)
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 9, 2026 · sprint batch 1
- Owner approved TWO formats: highlight (real screenshots) AND gstack (cards with real data, photos, logos, typed real commands). The ban is on fake content, not on designed cards.
- OCR can match the wrong cell in price tables (several "$0.20" on one page): box by row + column x, then check the QA watch.
- The flap counter is big: give the stars tile its own row (gk.css .tile.hi 100%).
- A Puck voice under 40 s fails check.py: hold the end card to 40.2 s.
EOF
echo "33 · $(date -u +%Y-%m-%d) · batch 1 (reels 25-29) logged (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 33: batch 1 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 33: run log"
push

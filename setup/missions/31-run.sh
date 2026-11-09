#!/usr/bin/env bash
# Mission 31 (Nov 9, 17:40): log reels 23 + 24 in instagram/USED.md and the real-assets lesson in brand/LEARNED.md.
set -u
M=31; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 9 · reel 22 MiroFish v5 (real assets) · reel 23 Google EGM · reel 24 Copilot on your GPU (all Kinetic, VO, real screenshots only)
- 22 motifs: OASIS figure (X / Reddit), @slash1sol X post, Tianqiao Chen LinkedIn post (GitHub Trending #1), MiroFish GitHub page + 84,981 flap, upload / personas / agent posts / 120 rounds config / report / chat screens, real .env.example (LLM_API_KEY, ZEP_API_KEY, "under 40 rounds"), WPP Research "worth the cloud bill?", @antpalkin hype post struck, mirofish.co.uk "It is a rehearsal, not a forecast."
- 23 motifs: egm.dev hero "Design with an elephant. Review with a goldfish." + "Thousands of Google engineers", egm.dev workflow (Brainstorm / Draft / Review / drift), README header, google/elephant-goldfish-model page (15.8k, Apache-2.0), egm.dev Elephant "Full context" / Goldfish "Zero context" columns, README How it works table (Goldfish row), egm-review SKILL.md five phases + "Blocker, Major, Nit", MarkTechPost Nov 8 intro ("Markdown file, not in a pull request") + TL;DR (usage limit, heavy token use), README install (Antigravity CLI / Claude Code / Codex CLI, /egm:egm-brainstorm)
- 24 motifs: Microsoft's Copilot model picker (Foundry Local, qwen3.8-27b-cuda-gpu:1), Foundry Blog intro ("rack up costs", "never leave the machine", "keep working offline"), post title, Hugging Face Qwen/Qwen3.8-27B (7,508,158 downloads), benchmark table 73.0 / 61.7 boxed, 4-bit about 18 GB line, "NVIDIA GPU with at least 24 GB of VRAM", PATH on Windows, roadmap "Macs and AMD GPUs", winget / foundry model load boxes, foundry server status Public API, Copilot Add provider dialog, "cloud models remain a strong choice" line
- CTAs used: "Send this to the dev who codes before they plan." / "Send this to the friend with a gaming PC and a Copilot bill."
- Beds used: 23 Lofi Beat Loafy (Seth_Makes_Sounds, CC0) · 24 soundsfromtheworld [lofi beat] (Seth_Makes_Sounds, CC0)
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 9, 2026 · real screenshots only (owner: "never ever make these mistakes again")
- Drawn cards, chips, fake posts and fake UI were called AI slop. Every reel visual is now a real screenshot with highlight / outline / source label only. Rule + capture method: instagram/reels/REAL-ASSETS.md. Camera: instagram/reels/kinetic/shot.js.
- Yellow highlight vanishes on dark pages (multiply blend): use the purple outline box there.
- Trim the voice so the first word lands by 0.15 s and no pause runs past 0.6 s.
EOF
sed -i 's/^- Reel 23 Google EGM.*$/- Reel 23 Google EGM: DONE, PASS 50.4 s, on the board, waiting for the owner to post./' instagram/reels/REAL-ASSETS.md
sed -i 's/^- Reel 24 Copilot on your GPU.*$/- Reel 24 Copilot on your GPU: DONE, PASS 50.9 s, on the board, waiting for the owner to post./' instagram/reels/REAL-ASSETS.md
echo "31 · $(date -u +%Y-%m-%d) · USED + LEARNED rows for reels 22-24 (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md instagram/reels/REAL-ASSETS.md setup/missions/DONE.md
git commit -qm "mission 31: USED + LEARNED rows for reels 22-24"
git add "$LOG"; git commit -qm "mission 31: run log"
push

#!/usr/bin/env bash
# Mission 40 (Nov 9, 22:30): log gstack-light reels 34-35 and the Gemini TTS free-tier cap.
set -u
M=40; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 9 · gstack-light batch C (reels 34-35, VO, Puck)
- 34 magpie (yetone): agent > model pair cards (Claude Code > Kimi, Codex > DeepSeek, real org logos) + "one menu bar" pill, yetone avatar into yetone/magpie card (33,020 / 2,919 / MIT), gateway card 127.0.0.1:3425 + 4 agent logos, install terminal (curl -fsSL https://usemagpie.ai/install.sh | sh, magpie claude deepseek/deepseek-v4-pro), README quota-failover quote, magpie quota terminal, privacy-masking card (sk-... > {{API_KEY_k3v9x2mq}}), macOS / Windows / Linux cards. Big Claude corners. CTA: "Send this to the dev juggling five API keys." Bed: Chill Beat (Seth_Makes_Sounds, CC0)
- 35 Anatomy (wheresryan22): README Raptor engine figure firing > comes apart (crossfade of the two real README images), figure shrinks into the wheresryan22/anatomy card avatar (26,201 / 2,200 / MIT), idea > machine cards (cache key > pin-tumbler lock, from the README), gallery cards (dial-indicator SVG, ripple-tank SVG + WebGL, turning-dial 3D beta) + audit quote, install terminal (npx skills add wheresryan22/anatomy -g, /anatomy token bucket prompt), No API keys / Nothing to npm install pills, hosts Claude Code / Codex / OpenCode / Antigravity. Big Claude Code critter corners. CTA: "Save this for the next time a diagram puts your readers to sleep." Bed: Hip Hop beat Chill, calm (klaudux, CC0)
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 9, 2026 · reels 34-35
- Gemini TTS free tier: gemini-3.8-flash-tts allows 10 requests a day (each voice part is a request, so about 3 reels). After the cap the fallback gemini-3.8-flash-lite-tts runs, and on r35 it silently DROPPED the CTA part. Always transcribe and check every part is present; retake a missing part as its own job and splice it on (0.55 s gap, match loudness).
- Plan voices around the cap: batch the day's scripts early, or add a paid key / second project.
EOF
echo "40 · $(date -u +%Y-%m-%d) · reels 34-35 logged (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 40: reels 34-35 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 40: run log"
push

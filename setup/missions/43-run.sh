#!/usr/bin/env bash
# Mission 43 (Nov 10, 11:00 PKT): log reel 38 (Meta Muse Ember, first reel in the registered Highlight style).
set -u
M=43; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 10 · reel 38 Meta Muse Ember (HIGHLIGHT style, retention v2, VO Puck from Shadab's Gemini Pro)
- 38 Muse Ember: dark hook with two real Artificial Analysis rows (Muse Ember / Claude Haiku 5.5: Intelligence 36 cards boxed, cost cards $0.14 vs $0.41 boxed), gradient "1/3 the price" stamp with shake, open-loop chip "+ the one test Haiku still wins", top progress bar; Meta launch post title with "Muse Ember" + "November 9, 2026" boxed; VentureBeat headline with "at 1/3 the estimated per-task cost" marker sweep; Meta evaluation table AA row (36 / 36 boxed); Meta intelligence-vs-cost chart with $0.14 / $0.41 chips on the dots; AutomationBench row 37.8 vs 13.9 + stamp; THE CATCH FrontierCode row (Haiku 34.9, Ember 27.2, red boxes) + "Haiku codes better" stamp; Meta Model API line zoomed with marker sweeps + "$0.10 / 1M tokens in" stamp; Meta line "the work agents repeat all day" highlighted + cards (coding agent: keep it / repeat jobs: test Ember). Big Meta logo corners. CTA: "Save this before your next AI invoice lands." Bed: Hip Hop beat Chill, calm (klaudux, CC0) 1.08x from 59.5 s + booms, whooshes, ticks.
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 10, 2026 · reel 38: first Highlight reel
- Real pages are captured in the cloud browser at 1080 wide, then cropped and upscaled with an unsharp mask. Text lines (about 17 px on the page) are too small even at 1.1x: zoom the card to about 1.5x and pan to the highlighted words, or crop the single card (36, $0.14) and show it at 1.6x.
- Retention adds that cost nothing: a thin gradient progress bar on top, an open-loop chip in the hook that the reel pays off later ("+ the one test Haiku still wins" closes at THE CATCH), a stamp on every key number.
- Voice tightened from 42.6 s to 36.0 s (gaps to 0.17 s, 1.05x).
EOF
echo "43 · $(date -u +%Y-%m-%d) · reel 38 logged (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 43: reel 38 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 43: run log"
push

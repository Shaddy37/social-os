#!/usr/bin/env bash
# Mission 42 (Nov 10, 10:30 PKT): log reel 37 (Claude Fable 5.2) + the retention lesson.
set -u
M=42; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 10 · reel 37 Claude Fable 5.2 (retention v2, dark hook, VO Puck from Shadab's Gemini Pro)
- 37 Claude Fable 5.2: DARK hook (Claude Fable 5.2 chip, glowing empty-folder outline, swarm of 960 colored dots filling the screen from frame 0 with a counter to 1,000+ SUBAGENTS, giant gradient "8 DAYS" slam with shake), white flash cut to light: Dario Amodei real photo (TechCrunch, CC BY 2.0) with Claude badge flying into the Anthropic post card ("Claude Fable 5.2 and Claude Mythos 5.2", claude-fable-5-2, 1M context), post quote (empty folder, over 1,000 subagents, eight days), 5-row OS checklist ticking (boots on a laptop, drivers, file storage, windows, login screen), FrontierCode 2.0 49.1% counter, leaderboard (Fable 5.2 49.1 / Opus 5.5 45.5 / Gemini 4 Carbon 41.1), Fermat cards (1,000 agents 30 hrs vs Opus 5.5 26% after 18 hrs), 30% faster card ($8 / $40), Claude Code card typing /model (Opus 5.5 daily driver, Fable 5.2 that one hard job). Big Claude spark corners. CTA: "Send this to the dev whose agent gave up on the hard ticket." Bed: Hip Hop beat Chill, calm (klaudux, CC0) at 1.08x from 39 s + synthesized booms, riser, whooshes, ticks.
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 10, 2026 · reel 37: the scroll problem
- Shadab saw people scroll away immediately (Instagram insights, very low views). Cause: slow hooks (the r37 raw voice took 6.8 s to say the hook), still white first frames, sleepy lofi beds. Fix and rule: instagram/reels/RETENTION.md (motion + hook text on frame 0, dark pattern-interrupt opening, payoff slam inside 4 s, voice gaps cut to 0.18 s + 1.06x, punch/shake/hits, punchy bed at 1.08x and less ducking).
- The sandbox gets wiped between days: the engine now lives in instagram/reels/gstack-light/ so nothing is lost again.
- Music generation needs AI credits in the workspace; when out, use the punchiest Music Inbox bed + synthesized hits.
EOF
echo "42 · $(date -u +%Y-%m-%d) · reel 37 + retention rules logged (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 42: reel 37 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 42: run log"
push

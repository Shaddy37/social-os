#!/usr/bin/env bash
# Mission 45 (Nov 12, 19:00 PKT): log reel 45 (Claude SEO, first CREAM-style reel) and reel 46 (rea-video).
set -u
M=45; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
cat >> instagram/USED.md <<'EOF'

### Nov 12 · reel 45 Claude SEO (CREAM style v1, from Shadab's reference reel) + reel 46 rea-video (gradient highlight)
- 45 Claude SEO (AgriciDaniel/claude-seo): invoice card with total ticking $2,000 to $15,000; flying money emoji + falling bills; magnifier circling a yoursite.com window; terracotta Claude tile + plug snapping in; black $0 price tag dropping on a string with bounce; stopwatch with spinning terracotta hand + Claude tile center; real repo screenshot in a window; GitHub tile + 28,456 counter + rising stars; Claude Code window typing https://yoursite.com + cursor clicking Run audit; dark 19-agent rack (real agent names) booting; Running window with 17 parallel bars; lightning, puzzle piece; 404 page tilting with bars falling; ChatGPT window with a yoursite.com citation chip; warning emoji raining into a pile; Fix list window rows re-sorting CRITICAL/HIGH/MEDIUM/LOW; README real results screenshot in a window; dark clicks chart with Claude tile riding the line; terminal typing 3 install commands; /seo audit + return keycap press; fishing hook for ONE CATCH; rack with 5 Opus tiles lit; plan usage window filling to red; paper plane CTA. CTA: "Send this to the friend who still pays an agency for SEO." Bed: nov9b_retro (CC0) + clicks, coins, ticks, whistle.
- 46 rea-video (JuneYaooo/rea-video): dark hook on the repo's real phone vs AI demo with FILMED? / AI? flicker + scan line; scrolling filmstrip + SHOT BY SHOT slam; repo card + 7,318 counter + in 2 weeks chip; Claude Code / Codex tiles + typed install prompt; 5 shots with timecodes + voice/music/sfx waveforms; 3 evidence cards (frame timing, sensor noise, AI tags in the file); FILMED / AI / 3D / CODE stamps on demo crops; README accuracy table with 98.3% boxed + counter; Gemini + VIDEO.md rows with remake prompt tags; ONE RULE card (own footage yes, repost no). CTA: "Send this to the friend who keeps asking... is this AI?" Bed: b4_chillbeat (CC0).
EOF
mkdir -p brand; cat >> brand/LEARNED.md <<'EOF'

## Nov 12, 2026 · reel 45: the CREAM style (Shadab's reference reel, creator excluded)
- Cream background #F4F2EE, terracotta #D97757 accent, dark cards #1C1B1A, white macOS-style window cards with 3 dots and a small title, soft shadows.
- Captions word by word, Inter Bold ~86 px centered at about 59% height; keywords in a serif bold italic.
- One object in the upper middle per beat (emoji prop, logo tile, window card, real screenshot in a window), a new beat every 1 to 2 s, slide-up entrance with a slight overshoot, hard cuts, static camera.
- Sound is foley matched to the action: clicks on buttons, coins, ticks on counters, whistle on drops, typing on terminals, soft whoosh per beat.
EOF
echo "45 · $(date -u +%Y-%m-%d) · reels 45 + 46 logged, cream style learned (run by Brain on GitHub)" >> setup/missions/DONE.md
git add -A instagram/USED.md brand/LEARNED.md setup/missions/DONE.md; git commit -qm "mission 45: reels 45 + 46 USED + LEARNED"
git add "$LOG"; git commit -qm "mission 45: run log"
push

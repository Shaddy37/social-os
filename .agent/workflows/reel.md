---
description: Make Instagram reels for @shadabdoai that beat the last ones (AGENTS.md law 28)
---

# /reel: the day's reels, each one better than the last

1. Run /update. Read `instagram/reels/START-HERE.md` and `instagram/reels/STYLES.md`, then `instagram/reels/PLAYBOOK.md` (section 0 first, section 12 for F11), `instagram/reels/FORMATS.md`, `instagram/reels/LEARNED.md` (newest first), `instagram/reels/RESULTS.csv` and `instagram/USED.md`. Open the newest folder in `instagram/reels/library/`.
2. Sort the ideas: anything that teaches or reports = a voiceover reel. Anything funny = a text-only meme with objects. Never an information reel without a voice. **Every voiceover reel is Kinetic (F11)**, light by default. Classic and the other held styles only when the owner names them (STYLES.md).
3. Research the facts the same day (law 1) for every voiceover reel. Write them in `library/<date>/facts.md` with links and dates.
4. **Plan every reel as a beat sheet:** scene, seconds, the picture, the exact asset file for it and its source (logo file, verified photo, real screenshot or chart). Collect every asset you can. **Anything you cannot find: list it and ask Shadab for it** ("I need: the Hermes logo, a screenshot of X"). Never a stand-in logo, a generated face or a placeholder avatar.
5. Pitch the reels to Shadab, one line each: format, the hook, the main picture, plus the missing-asset list. **STOP: he picks or swaps, and sends the missing assets.**
6. Voiceover reels: write the script with the exact voice prompt (PLAYBOOK 2) into `library/<date>/<slug>_script.txt`. Ask Shadab to have Brain make the voice and transcribe it with tenth-second timestamps. If a line is missing or a name is wrong, re-record. Save it as `work/audio/<slug>.wav`.
7. Line timings: `python instagram/reels/engine/timing.py work/audio/<slug>.wav library/<date>/<slug>_script.txt` (plus the transcript) into the reel's `L = [...]`. F11: the pauses from `silencedetect` into `CAPS` with `word@time` anchors (`kinetic/README.md` step 4).
8. Copy the closest script from the newest library folder (they use the kit: `card` + `put` + `lift`, `pill`, `laptop`, `run_cli`). Kinetic: `node scripts/new-reel.mjs <date> <slug>` (template + engine snapshot + brand), then borrow scenes from `library/2026-11-10/harness_kinetic/`. Change words, data, objects and timing.
9. **Layout judge:** `REELS_AUDIT=1 python library/<date>/<slug>.py audit`, or for F11 `node instagram/reels/kinetic/shot.cjs <folder> audit`. Do exactly each FIX until it prints `LAYOUT PASS`.
10. Stills: `python library/<date>/<slug>.py prev <a time inside every scene>` (F11: `node instagram/reels/kinetic/shot.cjs <folder> prev ...`). Look at every still: one gradient phrase per scene, real logos only, numbers match facts.md, the meme payoff reads in one glance.
11. Render: `python library/<date>/<slug>.py render` (F11: `kinetic/render.cjs`, then the reel's `mix.py` and the mux), then `python instagram/reels/engine/master.py <in> <out> vo|text`.
12. Caption .txt + alt text (PLAYBOOK 10). Judge: `python instagram/reels/engine/check.py <final.mp4> <caption.txt> vo|text`. Do each FIX. Brain watches the final MP4 for caption sync and glitches. Then youtube.txt, tiktok.txt and pinterest.txt per `DISTRIBUTION.md`, all ending with the same reel-only CTA.
13. Show Shadab the MP4s, captions and alt text. **STOP: only his yes makes a reel final.** He posts, you never post.
14. On his yes: add the reels to `library/<date>/README.md` (MP4, voice and prop links), their motifs to `instagram/USED.md`, rows to `RESULTS.csv`, the CTA to the CTA list in USED.md, and a block with one box per platform on the distribution board.
15. Anything he says goes in `instagram/reels/LEARNED.md` the same day. A look, motion or layout note changes the kit (`engine/fx.py`, `engine/eng.py`, or for F11 the gold `reel.js` and `kinetic/`), never only one reel. If a machine can check it, add it to `check.py` or the audit.
16. 48 hours later: views, average watch %, shares, saves, follows into RESULTS.csv. Sunday: one extra slot to the best format, one change to the weakest.

---
description: Make Instagram reels for @shadabdoai that beat the last ones (AGENTS.md law 28)
---

# /reel: the day's reels, each one better than the last

1. Run /update. Read `instagram/reels/PLAYBOOK.md`, `instagram/reels/FORMATS.md`, `instagram/reels/LEARNED.md` (newest first), `instagram/reels/RESULTS.csv` and `instagram/USED.md`. Open the newest folder in `instagram/reels/library/` and look at its README and stills.
2. Plan today's 5: 2 text-only + 3 voiceover, never the same format back to back, light and dark alternating. Give the extra slot to the format with the best numbers in RESULTS.csv.
3. Research the facts the same day (law 1): the company's own post plus one trusted outlet for news, a named source for every stat. Write them in `instagram/reels/library/<date>/facts.md` with links and dates.
4. Pitch the 5 reels to Shadab, one line each: format, hook line, the one picture that tells the topic. **STOP: he picks or swaps.**
5. Voiceover reels: write the script with the exact voice prompt from PLAYBOOK 2 into `library/<date>/<slug>_script.txt` (lines split with [medium pause]). Ask Shadab to have Brain make the voice. Save it as `work/audio/<slug>_vo.wav`. Never another voice.
6. Run `python instagram/reels/engine/timing.py work/audio/<slug>_vo.wav library/<date>/<slug>_script.txt` and paste the rows into the reel's `L = [...]`. Set `DUR` to the printed value.
7. Copy the closest gold script from `library/` into `library/<date>/<slug>.py`. Change words, data and scene times, keep the engine calls (`from fx import *`, `Captions`, `pop`, `wipe`, `BG`). Every scene shows the thing the voice is saying at that moment.
8. Stills: `python library/<date>/<slug>.py prev <a time inside every scene>`. Look at every still in `work/prev/`: nothing outside the safe zone (PLAYBOOK 5), nothing overlapping, one gradient phrase per scene, real logos only, every number matches facts.md. Fix and look again.
9. Render: `python library/<date>/<slug>.py render`, then `python instagram/reels/engine/master.py <in> <out> vo|text`.
10. Write the caption .txt and the alt text (PLAYBOOK 9). Judge: `python instagram/reels/engine/check.py <final.mp4> <caption.txt> vo|text`. Do exactly each FIX and check again. After 5 failed loops, show Shadab the FIX lines.
11. Show Shadab the MP4s, captions and alt text. **STOP: only his yes makes a reel final.** He posts, you never post.
12. On his yes: add the reels to `library/<date>/README.md` (with the MP4 and voice links), add their motifs to `instagram/USED.md`, add rows to `RESULTS.csv`.
13. Anything he says goes in `instagram/reels/LEARNED.md` the same day (his words, the rule, where it lives). A look or motion note changes the default in `engine/fx.py` or `engine/eng.py`, never only one reel. If a machine can check it, add it to `engine/check.py` and run `check.py --selftest`.
14. 48 hours later: ask for views, average watch %, shares, saves and follows, and fill RESULTS.csv. Sunday: move one slot to the best format and change one thing in the weakest.

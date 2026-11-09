# Reels: the faceless reel lane (Shadab, Nov 8, 2026)

Shadab, Nov 8, 09:41: "reels are the only way that get to the non-followers ... carousels go to followers first ... I have only like 67 followers ... so we should focus on the reels too." He has no camera, so every reel is motion graphics: big text, real logos, real-looking UI, and one fixed AI voice.
Shadab, Nov 8, 11:14: "update the os to make reels too with proper workflow and system ... it learn and get better in reels ... each agent make best reels from now on".

**Start here:** `START-HERE.md` (the full map), `STYLES.md` (Kinetic is the default for voiceover), then `PLAYBOOK.md` (the rules), `FORMATS.md` (the approved formats with beat sheets), `LEARNED.md` (every yes and no, newest first), `RESULTS.csv` (what actually got reach), the newest folder in `library/`, then run `/reel` (`.agent/workflows/reel.md`). AGENTS.md law 28.

| file | what |
|---|---|
| `PLAYBOOK.md` | the reel rulebook: daily mix, the voice, length, the clean look, safe zones, captions on video, facts, sound, the post caption |
| `FORMATS.md` | the 5 approved formats (F1 to F5) as beat sheets, plus the idea backlog for each |
| `LEARNED.md` | every lesson from Shadab with his words, the rule, and where the rule now lives |
| `RESULTS.csv` | numbers 48 hours after posting: views, watch %, shares, saves, follows. Decides which formats get more slots |
| `engine/` | the shared kit. `eng.py` (canvas, fonts, logos, captions, sound effects, render), `fx.py` (the clean motion rules), `timing.py` (voice line timings), `master.py` (loudness), `check.py` (the judge), `setup.py` (fonts + logos) |
| `library/<date>/` | every approved reel: the script that renders it, the caption .txt, alt text, and a README with the MP4 and voice links |
| `work/` | scratch: fonts, audio, stills, renders. Gitignored. |

## Setup once (Windows)

```
pip install -r instagram/reels/engine/requirements.txt
winget install Gyan.FFmpeg
python instagram/reels/engine/setup.py
python instagram/reels/engine/check.py --selftest
```

## How every reel gets better than the last one (the loop)

1. **Copy, never start from zero.** A new reel starts as a copy of the closest gold script in `library/`. Change words, data and scenes, keep the engine calls.
2. **Fix the kit, not the reel.** When Shadab says something about the look or the motion ("too much shaking", "captions should be clean"), change the default in `engine/fx.py` or `engine/eng.py` the same day. Every reel after that inherits it. A fix inside one reel only is a bug.
3. **Write it down the same day.** Every yes and no goes in `LEARNED.md`: date, his words, the rule, where it now lives (engine, check.py, PLAYBOOK, FORMATS).
4. **Make the judge stricter.** Anything a machine can check goes into `engine/check.py`, so no agent can repeat the mistake. Run `check.py --selftest` after every change: it must print PASS.
5. **Let the numbers vote.** 48 hours after a reel goes live, Shadab gives the numbers and they go in `RESULTS.csv`. Every Sunday: the format with the best average watch % and shares gets one extra slot next week, the weakest gets one change (new hook, shorter, other scene order) or is swapped.
6. **Gold only on his yes.** A new format becomes gold after Shadab says yes. Then it gets a row in `FORMATS.md` and its folder in `library/`.

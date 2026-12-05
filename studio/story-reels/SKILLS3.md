# Skills reels (Dec 5): "If you are X, use these 3 Claude skills"

Style Shadab asked for on Dec 5 (reference: a "3 Claude skills for finance students" reel) after he liked reel 172 (FIX) and rejected the documentary test. Dark UI world: big captions at the top with gradient highlight boxes and selection handles, a SKILL.md folder that opens into the real GitHub repo card, then a mini demo for EVERY claim in the voiceover. First one: reel-174, keyword TRAFFIC, "3 free Claude skills that turn Claude into a marketing team" (55.5 s).

File: `skills3.py` (runs on the list-reels engine: put it in `studio/list-reels/worlds/`).

```
REEL=traffic REEL_WORK=<work> ASSETS=<assets> python3 skills3.py times                 # scene list with start and end
REEL=traffic ... python3 skills3.py still 0.1,6.0,13.8 out.jpg 0.33 6                  # contact sheet, 6 per row
REEL=traffic ... python3 skills3.py chunk 0 416                                        # render frames a..b (4 chunks in parallel, concat)
REEL=traffic ... python3 skills3.py audio                                              # voice + sound effects -> <work>/traffic_a.wav
```
Needs in `<work>`: `traffic_segs.json` (one {t0, t1, marks} per phrase in `PH`, same order) and `traffic_vo.wav`. Needs in `<assets>`: `fonts/` (Instrument Serif, JetBrains Mono), `logo/` (claude.svg, github.svg), `gh/<owner>.png` (real GitHub avatars). Copies are in `skills3-assets/`.

How it was made:
1. Pick an audience and 3 real skills for it (here: anyone with a website). Read each README. Every line of the script must be a claim the README makes, and stars come from the GitHub API on the day.
2. Script shape, same as the reference: "If you [audience], use these three Claude skills. They turn Claude into [role], and they're completely free." Then per skill: name + author, one number, 2 or 3 things it does. End with "Comment KEYWORD and I'll send you all three links".
3. Voice: Puck, ONE job with 5 parts (hook, skill 1, skill 2, skill 3, CTA). No pause tags. Do NOT re-cut every phrase: keep the take, find the silences, and only insert a little extra silence in the middle of existing pauses where a demo needs time.
4. Captions: `PH` is the script, one string per spoken phrase. " | " splits it into caption chunks (one chunk on screen at a time), [..] makes a gradient highlight box, word{spoken_form} keeps timing right for numbers. `marks` in the segs file pin a word to an exact time when a phrase has a pause inside it. Check word times by cutting short clips and transcribing them.
5. Scenes: one function per phrase or sentence, cut 0.10 s before the phrase. Each skill opens with `s_repo` (folder pops, opens, real repo card, star count ticks up on the star number). Then a demo per claim: chip wall of the real skill names, a page getting fixed, an email timeline, an agent grid, a countdown, a re-sorting fix list, robots.txt, a citability gauge, an llms.txt being typed, an AI answer citing the site. Demo data on screen is an example (your-site.com), never a claim about a real site.
6. Never leave a beat with an empty frame: the first scene is fully on at frame 0, and every scene shows something in its first 0.1 s.
7. Music: ov13 (tech house loop), same quiet ducked mix as list reels, then limit to about -16 LUFS.
8. Page: /reels/traffic has the 3 repos plus the install and first-run commands. It stays LOCKED until Shadab says he posted it (see studio/list-reels/UNLOCK.md).

To make another one: copy skills3.py, replace `PH`, `REPOS` and the demo scenes. Keep the helpers (captions, folder, repo_card, card, window, chip, gbox, tick). Never reuse the same demos for a second reel.

Rejected the same day: the "one minute documentary" test (docu.py, paper + film stills + stamped type). Shadab called it really bad. Do not use that look.

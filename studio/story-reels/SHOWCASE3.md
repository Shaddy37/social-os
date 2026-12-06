# Showcase countdown reels (Dec 6): PLAN, SKILLS, SHORTS (reels 177, 179, 181)

Shadab asked for 5 more reels in the 176 and 175 styles, "with proper structure to keep users till the end". This is the 176 look (photo backdrop, frosted glass cards, big gradient keyword with selection handles, one mini demo per tool, white caption pill) with a retention structure added on top.

## What keeps people watching
1. Hook = the promise plus an open loop: "Number one has over 150,000 stars" or "Number one turns a single topic into a finished video".
2. Countdown by real GitHub stars, lowest first. Every tool gets a #N badge.
3. A rank rail at the bottom fills as you go. Number 1 stays a locked tile until its turn. The hook shows the same locked "number 1" tile next to the others.
4. One sentence per tool. The big keyword lands on the verb, not at the end of the sentence.
5. CTA is the last sentence only: "Comment KEYWORD, and I'll send you all six install commands."

## Files (all copied into the repo by the board mission)
- `studio/list-reels/worlds/showcase3.py`: the world. Spec-driven, so a new reel needs NO new code.
- `studio/list-reels/specs/sc_plan.py`, `sc_skills.py`, `sc_shorts.py`: one spec per reel (KW, SENT, SCENES, MINS, REPL, HOOK, CTA, TOOLS).
- `studio/list-reels/engine/demokit.py`: 27 ready demo scenes, each drawn in a 920x650 box. Pick one per tool by key: doc2list, fanout, tasktable, tree, approve, stepper, codeflag, prompt2video, chart, rules, swatches, pdf2fields, mcp, long2clips, reddit, translate, pipeline, tests, format, secret, deps, review, crawl, dials, a11y, links, report.
- `studio/list-reels/engine/align.py`: auto-sync. Cuts a one-take voice into sentences at the pauses, re-times the gaps so each scene gets its minimum length, writes `<reel>_vo.wav` and `<reel>_segs.json`.
- `studio/story-reels/b6-assets/`: backdrops (`bg/<reel>_bg_src.jpg`, save as `<assets>/bg_src.png`), real GitHub avatars (`gh/`), logos (`logo/`), the final timing files (`segs/`).

## Run it
```
export REEL=plan REEL_WORK=<work> ASSETS=<assets>     # assets: bg_src.png, fonts/, gh/, logo/
python3 engine/align.py ...                            # see the top of align.py: raw voice + spec -> vo.wav + segs.json
python3 worlds/showcase3.py dur                        # frame count
python3 worlds/showcase3.py still 0.5,6,12 out.jpg     # contact sheet
python3 worlds/showcase3.py chunk 0 340                # render frames a..b (run 4 chunks in parallel, concat)
python3 worlds/showcase3.py audio                      # voice + sound effects
```
Then mix a quiet bed under it (loop, loudnorm to -25, duck under the voice, about -16 LUFS).

## Make a new one
1. Pick 5 or 6 real free repos on one theme. Read each README and take stars from the GitHub API that day. Every spoken line must be something the README says.
2. Copy a spec, change KW, SENT (one sentence per tool, lowest stars first), TOOLS (name, owner, stars, keyword, demo key) and HOOK.
3. Voice: Puck, one job, one part per sentence. Join letters with "_" (P_R_D) so the caption shows one word.
4. Generate a NEW backdrop photo (used so far: meadow, lake, snowy ridges, lavender field, beach). Never reuse one, never reuse the same demo set.
5. Captions and the /reels/<keyword> page as usual. The page stays LOCKED until Shadab says he posted it (studio/list-reels/UNLOCK.md).

Demo data on screen is made up (code samples, scores, form fields, the Reddit post). Keep the small "example" labels.

# Showcase reels, second cut (Dec 6): "7 free repos that give Claude Code the powers it's missing"

Shadab asked for one more in the reel 172 (FIX) style, the one he liked most. Same look: dreamy photo backdrop, frosted glass cards, big gradient keywords with selection handles, one mini demo per tool, white caption pill, comment CTA. What changed so it is not a repeat: new backdrop (lake at dusk), seven new tools, seven new demos. First used on reel-176, keyword UPGRADE (39.6 s).

File: `showcase2.py` (runs on the list-reels engine: put it in `studio/list-reels/worlds/`, it needs `engine/ctakw.py` like showcase.py).

```
REEL=upgrade REEL_WORK=<work> ASSETS=<assets> KW=UPGRADE python3 showcase2.py times        # beat list with start and end
REEL=upgrade ... python3 showcase2.py still 0.5,6.2,12.7 out.jpg 0.3 8                     # contact sheet, 8 per row
REEL=upgrade ... python3 showcase2.py chunk 0 297                                          # render frames a..b (4 chunks in parallel, concat)
REEL=upgrade ... python3 showcase2.py audio                                                # voice + sound effects -> <work>/upgrade_a.wav
```
Needs in `<work>`: `upgrade_segs.json` (14 beats: {t0, t1, text}, text = the spoken words) and `upgrade_vo.wav`. Needs in `<assets>`: `bg_src.png` (any 9:16 photo), `gh/<owner>.png` (real GitHub avatars), `logo/claude.png` and `logo/<name>.svg` (simple-icons). Copies are in `showcase2-assets/`.

How it was made:
1. Pick 7 real free repos on one theme. Read each README and check stars on the GitHub API that day. Every spoken line must be something the README says. Here: Playwright MCP, Context7, Claude Code Router, Happy, ccusage, Serena, Vibe Kanban.
2. Script shape: "Seven free repos that [promise]." Then one or two short lines per repo: name + what it does in plain words. End with "Comment KEYWORD, and I'll DM you all seven install commands." Keep it under 40 s.
3. Voice: Puck, ONE job, one part per repo. Spell letters out for the voice ("M C P", "C C usage") and fix the caption with `DISP` ("MCP*3" means one caption word covers 3 spoken words).
4. Keep the take. Find the silences, set t0 and t1 per beat, add a tiny pause only where a demo needs time.
5. One scene function per repo: badge with the real avatar and stars, one big keyword, one demo. Demos used here: browser form being filled and a screenshot (Playwright), old code line swapped for the current one (Context7), request hopping between model cards (Router), phone with a notification (Happy), cost table counting up (ccusage), one function lit across three files (Serena), cards moving across a board (Vibe Kanban). Demo data is an example and the cost table says "sample numbers".
6. Backgrounds rotate: photo, white grid, night version of the photo. Never the same one twice in a row.
7. Music: ov12, quiet ducked mix, about -16 LUFS.
8. Page: /reels/upgrade has the 7 repos and the install and first-run commands. It stays LOCKED until Shadab says he posted it (see studio/list-reels/UNLOCK.md).

To make another one: copy showcase2.py, replace `TILES`, the scene functions and `DISP`, and generate a new backdrop photo. Never reuse the same backdrop or the same demos.

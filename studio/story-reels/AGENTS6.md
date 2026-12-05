# Agent map reels (Dec 5): "Build these N agents once"

Style Shadab asked for on Dec 5 (reference: a "30+ agents to automate your social media" reel). Light dotted-grid system map: an agent pool of pixel bots, a main "Content Manager" node, one card per agent with 5 jobs and progress bars. The camera flies into each card, then a mini demo shows what that agent does, then it flies to the next. Bottom captions, white with a dark outline, highlight words in orange to pink. First one: reel-175, keyword CREW, "Build these six agents once in Claude Code" (46.3 s).

File: `agents6.py` (runs on the list-reels engine: put it in `studio/list-reels/worlds/`).

```
REEL=crew REEL_WORK=<work> ASSETS=<assets> KW=CREW python3 agents6.py times            # phrase list with start and end
REEL=crew ... python3 agents6.py still 0.6,8.4,16.9 out.jpg 0.28 8                     # contact sheet, 8 per row
REEL=crew ... python3 agents6.py chunk 0 347                                           # render frames a..b (4 chunks in parallel, concat)
REEL=crew ... python3 agents6.py audio                                                 # voice + sound effects -> <work>/crew_a.wav
```
Needs in `<work>`: `crew_segs.json` (one {t0, t1, marks} per phrase in `PH`, same order) and `crew_vo.wav`. Needs in `<assets>`: `fonts/JetBrainsMono-wght.ttf`, `logo/<name>.svg` (simple-icons), `gh/<owner>.png` (real GitHub avatars). Copies are in `agents6-assets/`.

How it was made:
1. Pick a pipeline with 5 to 7 jobs and ONE real free tool per job. Read each README: the job must be something the tool really does. Stars come from the GitHub API on the day. Here: last30days, yt-dlp, avoid-ai-writing, HyperFrames, Whisper, Postiz.
2. Script shape: "Build these six agents once, in Claude Code, and your whole content pipeline runs on one approval." Then one or two short sentences per agent (name, what it does). Then "All six run on free tools from GitHub. Comment KEYWORD, and I'll send you the full setup." Teach only: no "I build this for you" pitch.
3. Voice: Puck, ONE job with 7 parts. Keep the take. Find the silences and insert small pauses (0.1 to 0.4 s) in the middle of existing pauses where a card or a demo needs time. Fast agents (one sentence) need a pause after the agent's name so the card can be read.
4. `AG` holds the agents (name, colour, tool, owner, stars, 5 jobs). `PH` is the script, one string per spoken phrase: " | " splits caption chunks, [..] is a highlight, word{spoken_form} fixes timing for numbers and letters. `marks` pin a word to a time.
5. The map is drawn once at 3x (`draw_map`) and `cam()` flies over it using `KEYS`. `dyn()` draws the live parts: bots bobbing, job bars filling while that agent is being talked about, DONE stamps, the Approve button, the schedule ticks. A soft fade at the top and bottom keeps the badge and the captions clean while zoomed in.
6. One demo per agent (`d_research`, `d_watch`, `d_write`, `d_make`, `d_edit`, `d_approve`, `d_publish`), then `d_tools` (real avatars and stars) and `d_cta` (comment box types the keyword, button turns green, link appears). Demo data on screen is an example, never a claim about a real account.
7. Music: chillbeat, same quiet ducked mix as list reels, then limit to about -16 LUFS.
8. Page: /reels/crew has the 6 repos, every install command and one copy-paste prompt that builds the six subagents. It stays LOCKED until Shadab says he posted it (see studio/list-reels/UNLOCK.md).

To make another one: copy agents6.py, replace `AG`, `PH` and the demos. Keep the helpers (map, cam, captions, badge, toolchip, sticker). Never reuse the same demos for a second reel.

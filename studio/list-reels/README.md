# List-reel factory (Social OS)

Makes the winner-format reel (the "30 Claude plugins" one: ~1k IG views, best TikTok) for any list topic:
frame 1 = finished list + live GitHub star total, one card per repo, row titles as on-screen text only, Gemini Puck says
only the names, CC0 music bed ducked under the voice, keyword ending ("Comment SHIP") + DM reply + GoPickStack page.

```
specs/<name>.json   everything about one reel: rows of repos, voice lines, world, music, captions, page text
worlds/<world>.py   the look (9 so far, see WORLDS.md). Never the same world twice in a row.
make_reel.py        the pipeline: stars, avatars, voice, cut, render, music, captions, page, board
engine/             drawing + caption + keyword-ending code shared by every world
fonts/ music/       Inter + 2 fallback fonts, 9 CC0 beds (credits.json)
tools/board_dm.mjs  puts the DM reply (+ posting slot) on a board card
```

## Three ways to trigger it

### 1. Ask Brain (ClickUp)
"Make list reels: <topic 1>, <topic 2>" . Brain picks the repos with live stars, writes the specs, runs the `reel`
mission below, then opens the GoPickStack page PR. You get MP4 + captions + DM reply on the board.

### 2. From GitHub, no AI needed (cloud render)
Commit `jobs/mission.json`:
```json
{"mission": "reel", "specs": ["ship"], "slots": ["Mon Nov 30, 1:00 PM PKT"]}
```
GitHub Actions renders on its own computers (uses the GEMINI_API_KEY + CLICKUP_TOKEN secrets), uploads the MP4 and caption
pack to the Music Inbox task, adds the reel to the board with its DM reply, and writes the page entry to
`studio/list-reels/pages/<name>.reels-entry.ts`. Log: `setup/missions/reel-run.log`. Puck free limit: 10 voices a day.

### 3. In Antigravity (your laptop)
One-time setup (Mac: `brew install cairo ffmpeg`; Windows: use WSL Ubuntu, `sudo apt install libcairo2 ffmpeg python3-pip`):
```
pip install -r studio/list-reels/requirements.txt
export GEMINI_API_KEY=...          # AI Studio key
python3 studio/list-reels/make_reel.py ship all        # re-make an existing reel
python3 studio/list-reels/make_reel.py ship still 0,8,20   # look at frames first
```
Output: `studio/list-reels/work/out/` (<name>.mp4, <name>-captions.txt with IG/TikTok/YT/FB/Pinterest/alt/DM, cap zip,
page entry). Then `node dashboard/add.mjs ...` (make_reel prints the exact line) and
`node studio/list-reels/tools/board_dm.mjs <name> "<slot>"`.

Paste this prompt into Antigravity for a NEW reel:
> Read studio/list-reels/README.md and WORLDS.md. Make a list reel about "<TOPIC>". Pick 20 to 30 real, active
> (not archived) GitHub repos in rows of 5 with outcome labels, using live stars from the GitHub API. Check
> instagram/USED.md so the topic is new. Copy specs/ship.json to specs/<name>.json and fill it (keyword = one word,
> hook like "Twenty free X that Y.", 3 CTA lines ending "Comment <Keyword>, and I'll DM you all N links.", say hints for
> acronyms). Pick a world not used in the last 3 reels (or write a new one with the contract in WORLDS.md). Run
> `make_reel.py <name> stars avatars voice cut`, then `still 0,6,14,24`, fix anything that overlaps, then
> `render music captions page`. Show me the stills and the MP4. Then add it to the board with board_dm.mjs and open a
> PR on Shaddy37/gopickstack that adds work/out/<name>.reels-entry.ts to a new src/lib/reels-*.ts file spread at the
> top of REEL_LISTS (copy how reels-nov28c.ts is wired) and adds a REEL_TOPICS entry. Log the reel in WORLDS.md and USED.md.

## Rules that made the winner work (keep them)
- Topic = outcome promise: "N free <things> that <result>". 20-30 items, rows of 5, row labels are outcomes.
- Frame 1 is the payoff (full list visible). No intro.
- Voice says names only. Row titles are text on screen, never spoken.
- Real repos, real star counts (stars step), no archived repos, notes under ~55 chars, plain English, no long dashes.
- Every reel ends on a different world; the keyword ending + DM link to gopickstack.com/reels/<name> is the constant.
- Post only after the GoPickStack page is live, or the DM link 404s.

## How the cut step works
Puck leaves a pause after every name (the body uses `<short pause>` tags). `cut` picks exactly one pause per name with a
small optimizer that checks each piece's length against its words, then rebuilds the voice with tight even gaps
(0.12 s between names, 0.42 s between rows). If it prints CHECK, look at a still: the caption word must match the card.

Dec 1 rule: every reel main is a local file in dashboard/files/<made>/<id>.mp4. Never point a card at a ClickUp attachment link (it downloads a login page).

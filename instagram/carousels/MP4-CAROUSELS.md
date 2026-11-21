# MP4 carousels (added Nov 20, 2026)

Owner, Nov 20: "make mp4 carousels like this ... make still version for this i will upload carousels on linkedin too", then "cmon man you litrealittly copy pasted all things use my color and my look", then "with carosuels always always use comment trigger thing like comment agent to get the all skills then i will DM him but i need them to foloow me", then "ADD THIS THING IN OS FOR MP4 CAROUSELS".

This is the default carousel format from Nov 20. Every carousel ships in 3 versions from the same slides:
- **MP4 slides** for Instagram and TikTok (Instagram mixes video and image slides in one carousel).
- **Still PNGs** (the finished last frame of each slide) for Pinterest, X and backup.
- **LinkedIn PDF** (same stills, footer says "Muhammad Shadab Shams", no IG glyph or handle).

## The 8 non-negotiables

1. **Number-first hook, plain words.** "30 things to install in Claude Code". "20 MCPs that plug Claude into everything". Never a clever riddle: "Claude is one dev. Hire the other 25" was rejected as slop on Nov 20.
2. **Real logos only.** GitHub owner avatars, or the simple-icons SVG with its brand hex. Never letter monograms when a real logo exists ("ai slop just text instead of logos", Nov 20). The sandbox has no internet, so a runner mission fetches them (see Pipeline).
3. **His look, never the reference's.** White #FFFFFF, Inter only (never italic), ink #0B0B0F, ONE gradient phrase (#6D28D9 to #C026D3 to #EA580C) on the cover only. Group colors come from the same gradient: #6D28D9, #A21CAF, #DB2777, #EA580C. A reference gives the idea and the kind of motion. Never its palette, grid paper, highlighter bars, mascot or layout ("you literally copy pasted", Nov 20).
4. **Motion from frame 0, one motion idea per carousel.** Repeat the same motion on every slide so the eye learns where to look: one row at a time.
5. **Live numbers.** GitHub stars are pulled by the mission on the day, never typed from memory. Drop archived repos. Follow renames (the API returns the new full_name).
6. **Second-to-last slide is the honest catch.** "Don't install all 30. Start with these 3 (or 5)." Picks with one plain reason each.
7. **Last slide is ALWAYS the comment trigger.** "Comment WORD" in huge type, a comment box that types the word, an "I'll DM you" card with 3 ticks, and the line "Follow @shadabdoai first, so my DM lands in your inbox, not in requests." No end card after it (one ask). The DM file must exist before posting: `instagram/carousels/<day>-<slug>/<WORD>.txt` with 2 reply versions and every link.
8. **The trigger is used everywhere the carousel goes.** IG caption last line, TikTok caption, LinkedIn post ending, LinkedIn C1 (follow first), X reply 3 ("Reply WORD"). It only works if Shadab answers every comment, so the DM file is written for copy-paste.

## Canvas and timing

- 1080x1350 (4:5), 7 or 8 slides, 8 s per slide, 30 fps, H.264 yuv420p, `-crf 18 -movflags +faststart`, no audio track.
- Each slide is one HTML file with `frame(t)`. `?t=0..8` = the animation, `?t=99` = the finished still, `&li=1` = the LinkedIn footer.
- Header: eyebrow in the group color (800, 20px, letter-spacing 2.6px), page counter "02 / 07" on the right.
- Footer: IG glyph + @shadabdoai, gradient progress dots, black next-arrow circle.
- Type: title 86px/900, sub 32px/600 grey #5E5E6B, row name 31px/800, row line 21px/500, stars right-aligned with a small "stars" label.

## Motion styles made so far (never repeat one two carousels in a row)

| Style | Made | Cover | Inner slides |
|---|---|---|---|
| Orbit Dial | Nov 20, 30 things to install in Claude Code | A clock hand makes a full 360 turn around the Claude logo while 30 real avatars on 2 orbits light up as it passes, counter 0 to 30 | Team lists: 6 rows, a highlight steps down one row every 1.3 s, stars count up |
| Plug & Switch | Nov 21, 20 MCPs that plug Claude into everything | A Claude core, 20 cables draw down into a 5x4 grid of logo tiles, each tile lights and gets its group dot, counter 0 to 20 connected | A cable draws from a Claude port to each of 5 rows, the row lifts with a group-color border, its toggle flips on |

Next ideas, unused: **Stack Build** (logos drop and stack into a tower that tips over at the catch slide), **Timeline Scrub** (a playhead scrubs across a dated row of releases), **Price Meter** (a bill counts down to $0 as free tools replace paid ones).

## Pipeline (Brain does all of it, Shadab only presses Send)

1. **Pick the list.** Search with the GitHub MCP (`search_repositories ... sort:stars`). 20 to 30 items in 4 or 5 groups, sorted by stars inside each group.
2. **Logos and stars mission** (`setup/missions/NNNa-run.sh`, template: `scripts/mp4carousel/fetch-logos.sh`). Put `repos.txt` next to it. The runner writes `REPO {json}` lines with live stars into the log, downloads `github.com/<owner>.png?size=240` and simple-icons SVGs, zips them and uploads the zip to the ClickUp Music Inbox task (z8ygbxweyb). Brain reads the log for stars and loads the zip.
3. **Brand-color the simple-icons SVGs** (they ship black). Inject `fill="<brand hex>"` on the root `<svg>`.
4. **data.json, then the engine.** `scripts/mp4carousel/plug-switch.py` or `team-list.py` writes `s01.html .. s0N.html`.
5. **Record.** `node scripts/mp4carousel/rec.cjs <dir> s0N 30 8`, then `ffmpeg -framerate 30 -i fr_s0N/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart s0N.mp4`.
6. **Stills and LinkedIn.** Screenshot `?t=99` and `?t=99&li=1`, then `node scripts/mp4carousel/pdf.cjs <dir>` makes the PDF.
7. **QA sheet before showing him.** All stills plus 3 mid-motion frames on one image. Check: nothing touches the edge, no overlap, no dead zone over 40 px, every logo real, every number from the log, trigger slide present, LinkedIn footer swapped.
8. **Copy.** IG caption (keywords first, the full list, "Slide 6 has the 3 I'd start with", trigger line, 5 tags), TikTok, Pinterest title + description, alt text, LinkedIn post (5 number-first hooks, 1.3K to 2K chars, ends on the trigger) + C1 (follow first) + C2 (repost ask), X post (under 280, links only in replies, reply 3 = trigger), DM file.
9. **Board.** One mission, one push: carousel piece with `files.slides`, `files.mp4`, `files.linkedin_pdf`, `trigger {word, gives, file}`, tabs instagram, tiktok, pinterest, linkedin, x, plus a USED.md row.

## Rejected (never again)

- Nov 20, "red flags your app was vibe coded": one UI card per slide. "the carosuels do not use the cards".
- Nov 20, "Claude is one dev. Hire the other 25": monogram letters instead of logos, riddle hook.
- Nov 20, the light-grid, blue-highlighter version: a straight copy of the reference's look.
- Nov 17 to 19 (carousels 08, 09, pick-a-model): text-heavy explainer slides he skipped.

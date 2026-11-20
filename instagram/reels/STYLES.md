# Reel styles: names, defaults, and what is on hold

Owner's words (Shadab, Nov 13, 2026, 1:21 PM): "use kinetic style too i wanna see both version and set default style of this kinetic one". **Kinetic is the default** (gold: reel 47 Kinetic, `library/2026-11-13/r47_kinetic/`). Nov 13, 1:59 PM: "i will choose kinetic reel the creame does not look good to me". **Cream Cut is ON HOLD.**
Nov 15, 9:24 PM: "all reels were amazing especially the sundar pichai so i want you to save these styles not template the way and way better styles with there proper name and make kinetic default as it is". **Four named styles registered (below). Kinetic stays the default.**
Earlier (Nov 12, 6:38 PM): Cream Cut replaced Kinetic as the default. (Nov 9, 9:23 AM): "convert this to gstack reel style and hold this style make it a name ...".

| name | engine | status | when |
|---|---|---|---|
| **Kinetic** (F11, the gstack style: light canvas, corner logos turning, cards rise with blur, gradient keyword captions; list topics get the SHORTCUT n/7 header + dots + a locked #N key) | `kinetic/`, `gstack-light/` (HTML, browser render) | **DEFAULT for every voiceover reel** | Always, unless the owner names another style |
| **Orbit Dial** (owner's favorite, Nov 15: the Sundar reel) | `four-styles/engine/` (HTML, browser render) | **active, named style** | People, companies, "one thing, many parts" topics. Use when the owner names it, or when he asks for a non-Kinetic style. Guide: `four-styles/ORBIT-DIAL.md` |
| **Paper Halftone** | `four-styles/engine/` | **active, named style** | History, origin stories, "he predicted it" topics, studies. Guide: `four-styles/PAPER-HALFTONE.md` |
| **Swiss Editorial** (the AFTER card only, full screen) | `four-styles/engine/` | **active, named style** | Big ideas, new words, manifestos, "a new era" topics. Guide: `four-styles/SWISS-EDITORIAL.md` |
| **Cream Cut** (cream canvas, a new prop or window card every 1 to 2 s, word captions with serif italic keywords, hard cuts, foley) | `cream-cut/` (Python, PIL) | **ON HOLD** (owner: "does not look good", Nov 13) | Only if the owner names it again |
| **Highlight** (live web pages + highlights) | `gstack-light/` or the Nov 12 Python port (reel 46) | active, on request | When the owner says "Highlight". Best for news and launches with a strong source page |
| **Meme** | `engine/` (Python) | active | Every text-only reel (humor, no voice) |
| **Classic** (F1 voiceover explainer, "the harness style") | `engine/` (Python) | **ON HOLD** | Only when the owner says "Classic" or "the harness style" |
| News Frame (F2), Race (F3), Product (F9), Story (F10) | `engine/` (Python) | ON HOLD | Only when the owner names them |

## Retention layer (applies to every style)
One theme from frame 0 (never a dark hook flipping to light), motion on frame 0, open loop in line 1 paid off at the end, numbered n/N header for list topics, Puck voice at tempo 1.0 with every pause cut to 0.30 s max (`four-styles/engine/tighten.py`, owner Nov 14: "too much silence and it feels boring"), music bed quiet under the voice. Person cutouts always show the full face with soft side and bottom fades. Full lesson: `RETENTION-LIST-REEL.md`.

## The four named styles (registered Nov 14, approved as styles Nov 15)
They are STYLES, not templates. A style is a visual language: canvas, type, motion grammar and a menu of signature moves. Every new reel in a style builds NEW scenes for its own topic from that menu, with new props, new numbers and a new order. Copying the scene list, props or layout of r48 to r51 is a repeat (USED.md rule 7) and is not allowed.

| style | code | gold reel | guide |
|---|---|---|---|
| Orbit Dial | ORBIT | r50 Sundar Pichai, 7 products (`library/2026-11-14/r50_sundar/`) | `four-styles/ORBIT-DIAL.md` |
| Paper Halftone | HALFTONE | r48 Turing test 73% (`library/2026-11-14/r48_turing/`) | `four-styles/PAPER-HALFTONE.md` |
| Swiss Editorial | SWISS | r51 Vibe coding (`library/2026-11-14/r51_vibe_coding/`) | `four-styles/SWISS-EDITORIAL.md` |

Pipeline for all four: `four-styles/README.md`.

## Cream Cut (registered Nov 12, 2026, ON HOLD Nov 13)
Gold: reel 45 Claude SEO v2 and reel 47 Cream Cut (`cream-cut/gold/r47_shortcuts.py`). Rules: `cream-cut/README.md`. Its sound mix (`r47_mix.py`, quiet bed) is still reused by Kinetic reels.

## Highlight (registered Nov 10, 2026)
Gold: reel 24 "Copilot on your own GPU". Also reels 27, 28, 38 and 46. The voice reads the story while the REAL source pages carry the picture, the spoken line boxed or highlighted as it is said. Full-width screenshots, real pages only, source named on screen, links in captions.

Rules
1. A voiceover reel is built in Kinetic unless the owner names another style. Cream Cut is on hold. No agent picks a held style on its own.
2. The four named styles (Orbit Dial, Paper Halftone, Swiss Editorial) are used when the owner names one, or when he asks for "one of the new styles". Then pick the style whose topic fit matches, and never use the same named style two reels in a row.
3. Gold references: Kinetic = `library/2026-11-13/r47_kinetic/` (list) and `library/2026-11-10/harness_kinetic/` (explainer). Orbit Dial = r50. Paper Halftone = r48. Swiss Editorial = r51. Cream Cut = reel 45 v2 / reel 47 Cream. Highlight = reel 24. Classic = `library/2026-11-10/harness_explained_vo.py`. Meme = `library/2026-11-09/`.
4. The same topic can exist in two styles. The one the owner approves is the one that ships.
5. New style? It gets a name here, a gold file, a style guide and an owner yes before any agent uses it.

## Nov 15 · second builds
Orbit Dial v2 = r52 Demis Hassabis (age dial, orbit carousel, odometer, nested boards zoom). Paper Halftone v2 = r53 Dartmouth 1956 (flip calendar, sticky-note payoff, rubber stamps, chairs). Library: library/2026-11-15.

## Nov 16 · Kinetic repo reels
r54 Craft Anything + r55 pixelfx = Kinetic applied to GitHub repos: real app crops as cards, numbered steps, counter heroes, real renders in dark tiles. No emoji cards. Library: library/2026-11-16/.

## Nov 18, 2026 changes (owner)
- **Glass Fintech RETIRED** ("remove this fintech design entirely from os"). Guide and r49 gold deleted. Never use glass cards, cursor clicks, Y-flips into cream, receipts or pocket cards again.
- **No Shadab face in reels** ("stop adding myself there"). Frame 0 = a real moment from the story (headline slips, real photo in halftone/cutout/card).
- **Hooks + retention:** every reel follows instagram/reels/REEL-HOOKS.md (1-8 word on-screen hook that is not the voice line, recognition shapes, voice at 0 s, open loop visible until the payoff, re-hook every 8-10 s).
- **Corner logos:** big (about 250-300 px, fixed corners) or none. Tiny 90 px corner logos are banned (owner: "very odd a tiny size").
- Gold for the open loop: library/2026-11-18/r57_anthropic_ipo_halftone (sealed REAL NUMBER card opens at the end).

## Editorial Poster (NEW, Nov 18, r58, approved by Shadab: "push this to dashboard")
Reverse engineered with rea-video from the gozmotion "Vito Corleone" tribute (the playing video only, never the "Comment X" wrapper). Grey poster card + grain, BW photo cutouts with soft shadows, serif setup lines + bold sans punch words, ONE accent = the brand gradient (#6D28D9 > #C026D3 > #EA580C), words appear ghost-grey and blur into ink on their spoken word, a dashed gradient selection box with handles on the first punch word, props pop with a back ease (framed photo cards, drawn UI cards, a tilted newspaper for the payoff), gradient year chip at the top as the re-hook. No italics. Guide + engine: instagram/reels/editorial-poster/ (v2 engine syncs to any VO: engine/v2/timing.py).

## Fight Card (NEW, Nov 20, r59)
For head-to-head model or tool comparisons. White dot-grid canvas, the two real logos face off big with a gradient VS, then shrink into a live scoreboard bar at the top whose scores pop when a round is won. Each round is one white card with gradient bars or price tags (winner in the brand gradient, loser in grey), a gradient round chip as the re-hook, captions in bold sans synced to the spoken word, stamps (TIE, NO TOOL) for pattern breaks, verdict cards + a rule card at the end. Engine: instagram/reels/fight-card/engine/ (fight.py, synced with timing.py).

## Paper Trail (NEW, Nov 20, r61)
For history and "where are they now" stories that start from a real document. Warm paper-grain canvas, the real source page (arXiv PDF, filing, blog post) is the set: the camera pans and zooms across it, a violet to orange highlighter draws over the exact words the voice reads, then props pop off the page (note cards, flip cards that turn a name into a company logo, a deal counter, stamps). A gradient chip is the re-hook (date or n/8 counter). Engine: instagram/reels/paper-trail/engine/ (paper.py + timing.py).

## Kinetic List: one growing file (Nov 20, r62)
Kinetic default for tool breakdowns. White dot grid, 5-segment gradient progress bar, locked #N counter with a short label, the tool's logo spinning slowly in the corner. One hero prop (here a code file) builds line by line across the whole reel, so every tip adds to the same object. Each tip gets one animated UI card plus one real docs crop with the gradient highlighter as proof. Engine: instagram/reels/kinetic-list/engine/ (sub.py + timing.py).

## Paper Halftone: PIL port (Nov 20, r63)
Same Paper Halftone language rebuilt in Python so it renders without a browser: paper with corner crosshairs, octagon halftone cards, key tag + stamps, real paper slips with highlighter, a dark radar room where the beam sweeps a bid disc and logos sit on a ring, chalk drawings (blueprint, clock, X marks), dashed diagram lines with travelling dots, flip card to the ending photo. Engine: instagram/reels/four-styles/engine-pil/ (half.py + timing.py).

## Comment Magnet (NEW, Nov 20, r64 + r65)
No-voice keyword reels that play on mute: the reel shows universal, famous results (styles, tools, repos), the only way to get them is "Follow + comment [KEYWORD]", Shadab DMs the freebie. Formats: Style Index (numbered list + phone card) and Toggle Flip. Light grey dot grid, one phone card, gradient on the number, bar and keyword. Guide: instagram/reels/comment-magnet/COMMENT-MAGNET.md. Freebies: comment-magnet/freebies/.

## Comment Magnet VO (Nov 20, r68)
Voiced Comment Magnet: one subject flies through 10 full-screen universal styles, circle wipes, prompt + follow + comment + DM outro. Guide: comment-magnet/COMMENT-MAGNET.md

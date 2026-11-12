# Reel styles: names, defaults, and what is on hold

Owner's words (Shadab, Nov 12, 2026, 6:38 PM): "make reel like this exclude the avatar the character the animation of this reel make reels aniamtion like these". Cream Cut replaced Kinetic as the default for voiceover reels.
Earlier (Nov 9, 9:23 AM): "convert this to gstack reel style and hold this style make it a name ...".

| name | engine | status | when |
|---|---|---|---|
| **Cream Cut** (cream canvas, a new prop or window card every 1 to 2 s, word captions with serif italic keywords, hard cuts, foley) | `cream-cut/` (Python, PIL) | **DEFAULT for every voiceover reel** (from Nov 12) | Always, unless the owner names another style |
| **Highlight** (live web pages + highlights) | `gstack-light/` or the Nov 12 Python port (reel 46) | active, on request | When the owner says "Highlight". Best for news and launches with a strong source page |
| **Kinetic** (F11, the gstack style; gstack-light from reel 30) | `kinetic/`, `gstack-light/` (HTML, browser render) | active, on request | When the owner says "Kinetic" or "gstack" |
| **Meme** | `engine/` (Python) | active | Every text-only reel (humor, no voice) |
| **Classic** (F1 voiceover explainer, "the harness style") | `engine/` (Python) | **ON HOLD** | Only when the owner says "Classic" or "the harness style" |
| News Frame (F2), Race (F3), Product (F9), Story (F10) | `engine/` (Python) | ON HOLD | Only when the owner names them |

## Cream Cut (registered Nov 12, 2026)
Gold: reel 45 Claude SEO v2 (board: 45_claude_seo_v2.mp4, script `cream-cut/gold/r45_claude_seo.py`). Built from Shadab's reference reel (an Opus 5.5 rant by another creator) with the on-camera creator removed. Full rules and the pipeline: `cream-cut/README.md`. Look lesson notes: `brand/LEARNED.md` (Nov 12).

## Highlight (registered Nov 10, 2026)
Owner's words (Shadab, Nov 10, 10:24 AM): "i like the copilot can run on your gpu reel ... yes register it".
Gold: reel 24 "Copilot on your own GPU". Also reels 27, 28, 38 and 46 (rea-video, Nov 12).
What it is: the voice reads the story while the REAL source pages carry the picture. Each shot is a real screenshot of a live page, and the exact line or number being spoken gets boxed, underlined or marker-highlighted the moment the voice says it.
Rules:
1. Every screenshot fills the frame (a big card, near full width). Never a small browser window with tiny text.
2. Highlight exactly what the voice says, as it says it. One highlight per beat.
3. Real pages only, captured that day, with the source named on screen. Never mock or rebuild a page.
4. Big logo corners and kinetic captions stay, plus every RETENTION.md hook rule (motion on frame 0, payoff in line 1, 38 to 45 s).
5. Captions carry the links to every page shown.

Rules
1. A voiceover reel is built in Cream Cut unless the owner names Highlight, Kinetic or another style. No agent picks a held style on its own.
2. Gold references: Cream Cut = reel 45 v2. Kinetic = `library/2026-11-10/harness_kinetic/`. Highlight = reel 24. Classic = `library/2026-11-10/harness_explained_vo.py`. Meme = `library/2026-11-09/`.
3. The same topic can exist in two styles. The one the owner approves is the one that ships.
4. New style? It gets a name here, a gold file, and an owner yes before any agent uses it.

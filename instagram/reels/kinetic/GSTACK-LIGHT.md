# gstack-light reel format (default from reel 30, Nov 9 2026)

Owner reference: Reel-gstack-light.mp4 (reel 15 gstack v2). Every VO reel now uses this format.

## Rules
- Light gradient theme (bone/white radial bg, purple > magenta > orange gradient labels and numbers).
- Hook = a real asset already moving at frame 0: a live star counter, a real README image, or the creator's real photo.
- Creator's REAL photo (GitHub avatar via numeric URL avatars.githubusercontent.com/u/<id>?v=4, from the GitHub API) flies into the repo card's owner avatar.
- Big repo card: owner/name, real description, stars counting to the GitHub API number, forks, license, read date.
- Real commands from the README typed in a terminal card, one row active at a time, with a one-line description.
- Big corner logos (560px x 0.9-1.1), never small corner badges. Host cards use real logos (GitHub org avatars as PNG when SVG import is blocked).
- NO small browser screenshots (the reel 25/26 flaw). A browser or GitHub view is only allowed big, for stars or commands.
- Never fake posts, fake UI or invented output. Labels, highlight boxes and source lines are fine.
- Captions on every platform carry the repo link and the docs/homepage link.
- 2 reels per turn, quality first.

## Engine
Shared engine eng.js + extra.css (Brain sandbox build): per reel cfg.js (DUR, SCN, STARIMG, CAPS) + reel.js (scenes, R0). CSS gotcha: any element with position:relative (.photo, .ba, .shot) must be forced to position:absolute or it stacks in normal flow and lands in the wrong place.

# Reel templates (read this first, Antigravity or any agent)

What we make: vertical reels for Instagram, TikTok, YouTube Shorts, Facebook profile and Pinterest (never X).
1080x1920, 30 fps, 25-48 s, Gemini Puck voice, quiet CC0 music bed, a sound on every motion, real GitHub logos and
live star counts, no face, no emoji cards. Every reel ends with "Comment KEYWORD" and the DM sends
https://gopickstack.com/reels/<keyword> (a page in Shaddy37/gopickstack: src/lib/reels-*.ts). Post 2 a day,
1 PM and 8 PM PKT. Board: dashboard/board.json via dashboard/add.mjs, real mp4 in dashboard/files/<date>/ (never ClickUp links).

## 1. List reels ("20 free repos to ...")  -> studio/list-reels
Factory: `make_reel.py <name> stars avatars voice cut still render music captions page`.
Spec = specs/<name>.json (rows of tools: name, repo, stars, note, optional say). World = the look.
14 worlds so far, see studio/list-reels/WORLDS.md (table + log). RULES: never the same world twice in a row,
pick the least recently used world, and keep inventing new ones (v2 contract in WORLDS.md, copy worlds/receipt.py).
Topics already used: see instagram/USED.md and REEL_TOPICS in gopickstack src/lib/reels-index.ts. Never repeat one.

## 2. Story reels ("Did you know ...?")  -> studio/story-reels
Explainer formula with a curiosity hook, a live demo, a belief flip, real examples, a twist and a keyword CTA.
Examples: explainer.py (UNLIMITED), director.py (DIRECTOR). Recipe in studio/story-reels/README.md.

## Ideas for the next new worlds (not built yet)
boarding pass gate board · elevator floor panel · vending machine · bingo card · chess board · cassette mixtape ·
arcade high-score table · train ticket stubs · weather radar · stock ticker · recipe card stack · map pins road trip.

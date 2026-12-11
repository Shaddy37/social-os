# Reel templates (read this first, Antigravity or any agent)

What we make: vertical reels for Instagram, TikTok, YouTube Shorts, Facebook profile and Pinterest (never X).
1080x1920, 30 fps, 25-48 s, Gemini Puck voice, quiet CC0 music bed, a sound on every motion, real GitHub logos and
live star counts, no face, no emoji cards. Every reel ends with "Comment KEYWORD" and the DM sends
https://gopickstack.com/reels/<keyword> (a page in Shaddy37/gopickstack: src/lib/reels-*.ts). Post 2 a day,
1 PM and 8 PM PKT. Board: dashboard/board.json via dashboard/add.mjs, real mp4 in dashboard/files/<date>/ (never ClickUp links).

## 1. List reels ("20 free repos to ...")  -> studio/list-reels
Factory: `make_reel.py <name> stars avatars voice cut still render music captions page`.
Spec = specs/<name>.json (rows of tools: name, repo, stars, note, optional say). World = the look.
28 worlds so far, see studio/list-reels/WORLDS.md (table + log). RULES: never the same world twice in a row,
pick the least recently used world, and keep inventing new ones (v2 contract in WORLDS.md, copy worlds/receipt.py).
Topics already used: see instagram/USED.md and REEL_TOPICS in gopickstack src/lib/reels-index.ts. Never repeat one.

## 2. Story reels ("Did you know ...?")  -> studio/story-reels
Explainer formula with a curiosity hook, a live demo, a belief flip, real examples, a twist and a keyword CTA.
Examples: explainer.py (UNLIMITED), director.py (DIRECTOR). Recipe in studio/story-reels/README.md.

## Ideas for the next new worlds (not built yet)
chess board · train ticket stubs · recipe card stack · map pins road trip · vinyl record crate · parking garage levels · pinball table · claw machine · jukebox · aquarium · subway turnstile · museum gallery wall.

## Story reels: Showcase (added Dec 5)

- `studio/story-reels/SHOWCASE.md`: dreamy photo backdrop, glass cards, big gradient keywords, one mini demo per tool, comment CTA. Engine `studio/story-reels/showcase.py`, assets in `studio/story-reels/showcase-assets/`. First used on reel 172 (FIX).

## Story reels: Skills (added Dec 5)

- `studio/story-reels/SKILLS3.md`: dark UI, big top captions with gradient boxes, a SKILL.md folder that opens into the real repo card, one mini demo per claim. Engine `studio/story-reels/skills3.py`, assets in `studio/story-reels/skills3-assets/`. First used on reel 174 (TRAFFIC).

## Story reels: Agent map (added Dec 5)

- `studio/story-reels/AGENTS6.md`: light dotted-grid system map, agent pool of pixel bots, camera flies into each agent card, then a mini demo per agent, bottom outlined captions. Engine `studio/story-reels/agents6.py`, assets in `studio/story-reels/agents6-assets/`. First used on reel 175 (CREW).

## Story reels: Showcase, second cut (added Dec 6)

- `studio/story-reels/SHOWCASE2.md`: same look as Showcase (photo backdrop, glass cards, gradient keywords, one mini demo per tool) with a new lake backdrop and seven new demos. Engine `studio/story-reels/showcase2.py`, assets in `studio/story-reels/showcase2-assets/`. First used on reel 176 (UPGRADE).

## Story reels: Showcase countdown + Agent map, spec driven (added Dec 6)

- `studio/story-reels/SHOWCASE3.md`: the Showcase look as a countdown by GitHub stars, with number 1 locked on a rank rail until the end. Spec driven: world `studio/list-reels/worlds/showcase3.py`, one spec per reel in `studio/list-reels/specs/sc_<name>.py`. First used on reels 177 (PLAN), 179 (SKILLS), 181 (SHORTS).
- `studio/story-reels/AGENTS7.md`: the Agent map look with a progress bar on top and a six-checks payoff. Spec driven: world `studio/list-reels/worlds/agents7.py`, specs `studio/list-reels/specs/mp_<name>.py`. First used on reels 178 (MERGE), 180 (AUDIT).
- Shared: `studio/list-reels/engine/demokit.py` (27 ready demo scenes) and `studio/list-reels/engine/align.py` (auto-sync from a one-take voice). Assets in `studio/story-reels/b6-assets/`.

## Story reel: Spec-method world (added Dec 11)

- `studio/story-reels/SPEC-METHOD.md`: beat-for-beat "If AI does X, I bet you are doing it wrong" method reel in my brand (dreamy glass backdrops, cloud wipe, prompt + keycaps, roast card, orbiting 6 steps, Claude list, node canvas, keyword CTA). Code + assets in `studio/story-reels/spec-method/` (uses `studio/list-reels/engine`). First used on reel 182 (SPEC).

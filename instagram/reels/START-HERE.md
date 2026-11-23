# Reels: START HERE (every agent, every new owner)

## Every reel is made fresh. The library is never a template
The folders in `library/` are finished reels for study only. Never re-post one, never re-skin one with a new title, never reuse its cards, photos, screenshots, numbers, jokes or CTA (check `npm run ig:used -- <motifs>`). What repeats is only the **r47 HTML Kinetic engine** (`kinetic/`), the voice (Gemini 3.8 Puck, `VOICE-GEMINI.md`), the brand (`brand/video-brand.js`), and restyled building blocks.

## Current Contract (Nov 24, 2026)
- **2 reels/day**, HOW-TO tutorials (free/OSS first, never stale news/old models).
- **r47 HTML Kinetic engine only** (plus active named styles in `STYLES.md`: Orbit Dial, Paper Halftone, Swiss/Editorial Poster, Comment Magnet). **NO Cream Cut. NO Glass Fintech.**
- **Faceless: NO Shadab face in reels** (enforced by `npm run reel:check -- --source <dir>`).
- **38-45s target**, payoff first, motion at frame 0, voice at 0s, Puck tempo 1.0, pauses 0.30s, quiet bed (Openverse / Music Inbox).
- **Hooks:** follow `REEL-HOOKS.md` (real moment frame 0, open loop to payoff, 1-8 word text != voice, big corner logos or none, text on animated cards, lots of motion).
- **Watermark:** `@shadabdoai` (IG ONLY, never a website). Unique CTA per reel.

## The map (read in this order)
1. `STYLES.md`: active styles (**r47 HTML Kinetic** default; Cream Cut & Glass Fintech retired).
2. `REEL-HOOKS.md`: frame 0 and retention hook rules.
3. `PLAYBOOK.md` + `VOICE-GEMINI.md`: voice, sound, layout, facts, captions.
4. `../../DISTRIBUTION.md`: routing (Reels -> IG / YT Shorts / TikTok / FB Profile / Pinterest; **NEVER X**).
5. `../USED.md`: repeat guard (`npm run ig:used`).
6. `LEARNED.md`: every yes and no from Shadab, newest first.

## The pipeline (r47 HTML Kinetic, faceless)
| step | do | proof it worked |
|---|---|---|
| 1 Pick | HOW-TO tutorial (free/OSS first, not stale news). Check `npm run ig:used` | owner picks or swaps |
| 2 Facts | every number with source + date read, in `facts.md` | each on-screen number has a source line |
| 3 Plan | 3+ real assets from primary source (repo GIF, product screenshot, docs quote, real logo) | missing asset = STOP and ask |
| 4 Start | `npm run reel:new -- <YYYY-MM-DD> <slug>` | faceless folder with template, engine snapshot, `brand.js`, logos |
| 5 Voice | Gemini 3.8 Puck (`VOICE-GEMINI.md` tags), tempo 1.0, pauses <= 0.30s, transcribe with timestamps | `work/audio/<slug>_vo.wav` + transcript |
| 6 Build | `reel.js`: `DUR` (38-45s), `SCN`, real animated cards, `CAPS` with `word@time`, unique CTA, NO face | `npm run reel:check -- --source <dir>` passes |
| 7 Judge | `node instagram/reels/kinetic/shot.cjs <folder> audit` | `LAYOUT PASS` |
| 8 Look | `shot.cjs <folder> prev <times>` and inspect every still | zero overlaps, real assets only |
| 9 Sound | quiet instrumental bed (Openverse / Music Inbox), `mix.py` | `<slug>_mix.wav` |
| 10 Render | `render.cjs <folder> <slug>_silent.mp4`, mux, `master.py ... vo` | 1080x1920, 30 fps, -16 LUFS |
| 11 Check | `npm run reel:check -- <final.mp4> caption.txt vo --source <folder>` + watch MP4 | `PASS` |
| 12 Texts | `caption.txt`, `alt.txt`, `youtube.txt`, `tiktok.txt`, `pinterest.txt` (NO X) | same unique CTA across all |
| 13 Ship | owner says yes -> add to board, log motifs + CTA in `USED.md` and row in `RESULTS.csv` | board check passes |

## Hard rules (break one = the reel does not ship)
- **NO Shadab face in reels.**
- Watermark = `@shadabdoai` from `brand/video-brand.js` (IG ONLY, never a website).
- One unique CTA per video, never reused.
- Real assets only: no stand-in logos, no emoji cards, no invented numbers.
- No em/en dashes anywhere. Global audience (never PK/desi).
- Agents never post. The owner posts and ticks the board.

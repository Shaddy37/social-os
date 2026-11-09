# Reels: START HERE (every agent, every new owner)

This OS is built to be sold. Everything an agent or a new owner needs to make reels lives in this repo. Nothing depends on one chat, one PC or one person's memory. Personal details live in `brand/` only.

## The map (read in this order)
1. `STYLES.md` : the named styles. **Kinetic is the default for every voiceover reel.** Classic and the other old voiceover formats are on hold until the owner names them.
2. `PLAYBOOK.md` : the rules (voice, length, layout, facts, captions, CTA, watermark, real assets).
3. `../../DISTRIBUTION.md` : where every reel goes after it is made (YouTube Shorts, TikTok, Pinterest) and the board + reminders.
4. `../USED.md` : props, jokes, cards and CTAs already used. Nothing repeats.
5. `LEARNED.md` : every yes and no from the owner, newest first.
6. The gold folders named in `STYLES.md`. Copy, never start from zero.
7. Run `/reel` (`.agent/workflows/reel.md`).

## The pipeline (Kinetic, the default)
| step | do | proof it worked |
|---|---|---|
| 1 Pick | topic that builds authority + is trending today (not only news). Check `USED.md` | owner picks or swaps |
| 2 Facts | every number with source + date read, in `facts.md` | each on-screen number has a source line |
| 3 Plan | real assets first: where to find them is in `kinetic/COMPONENTS.md`. Beat sheet: scene, seconds, picture, exact asset file, where it comes from. **3+ real assets** (repo demo GIF, product screenshot, blog post card, study figure, verified photo, real logo) | missing asset = STOP and ask the owner with a list |
| 4 Start | `node scripts/new-reel.mjs <date> <slug>` | folder with template, engine snapshot, brand.js, face, logos |
| 5 Voice | fixed Puck note (PLAYBOOK 2), transcript of the script. Transcribe with tenth-second timestamps. Re-record if a line drops | `work/audio/<slug>_vo.wav` + transcript |
| 6 Build | `reel.js`: `DUR`, `SCN` (from the VO silences), pictures with `add()`, `CAPS` with `word@time`, `scenes(t)`. CTA = a line written for this reel only | |
| 7 Judge | `node instagram/reels/kinetic/shot.cjs <folder> audit` | `LAYOUT PASS` |
| 8 Look | `shot.cjs <folder> prev <one time per scene>` and look at every still | corner logos never sit on a label, numbers match facts.md |
| 9 Sound | fresh bed (`<slug>_bed.mp3`), edit `mix.py`, run it | `<slug>_mix.wav` |
| 10 Render | `render.cjs <folder> <slug>_silent.mp4`, mux, `master.py ... vo` | |
| 11 Check | `check.py <final.mp4> caption.txt vo`, then watch the MP4 (video analysis). Never crossfade two screenshots that both carry text: cut or wipe | `PASS`, captions in sync |
| 12 Texts | caption.txt, alt.txt, youtube.txt, tiktok.txt, pinterest.txt (DISTRIBUTION.md) | same CTA in all of them |
| 13 Ship | owner says yes. Add the block to the board, motifs + CTA to `USED.md`, a row to `RESULTS.csv` | every platform box exists |

Memes skip 5 and 9 (no voice) and use the Python engine: copy a meme from `library/2026-11-09/`, then `REELS_AUDIT=1 python <meme>.py audit`, `render`, `master.py ... text`.

## Hard rules (break one = the reel does not ship)
- Watermark and end card = the owner's handle from `brand/video-brand.js`. Never a website.
- One CTA per video, never reused, never "Follow for one AI tool update a day".
- Real assets only: no stand-in logos, no generated faces, no invented numbers.
- No em dashes anywhere. The audience is the world.
- Agents never post. The owner posts and ticks the board.

## New owner, first day
See `../../OWNER-SETUP.md`. In short: edit `brand/video-brand.js`, put your photo at `brand/assets/face.png`, add logos to `brand/assets/logos/`, run the setup lines in `kinetic/README.md` and `README.md`, then make the demo reel: `node scripts/new-reel.mjs 2026-01-01 demo_kinetic` and run step 7.

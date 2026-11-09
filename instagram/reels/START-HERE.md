# Reels: START HERE (every agent, every new owner)

## Every reel is made fresh. The library is never a template (Shadab, Nov 9, 10:47)
His words: "we are not adding simply templates to use them again a proper system why would i post same tv reel again make sure that new agent add assets proper animations like you".

The folders in `library/` are finished, posted (or parked) reels. Open them to study HOW they were made. Never re-post one, never re-skin one with a new title, never reuse its cards, photos, screenshots, numbers, jokes or CTA (check `../USED.md`). What repeats is only the engine (`kinetic/`), the voice (PLAYBOOK 2), the brand (`brand/`) and the building blocks in `kinetic/COMPONENTS.md`, which you restyle for the new story.

The director loop, the way Brain makes a reel (do every step, in order):
1. **Find the story.** A real AI-tool event from the last 7 days. Read the primary source (the repo README, the docs, the vendor blog, the paper), then 2 or more press articles. Write `facts.md`: every number with its source and the date you read it.
2. **Hunt the real assets.** At least 3, from the source itself (PLAYBOOK 13 and 17): the repo's own screenshots and GIFs, before / after images, the product UI, the blog card, the study figure, the person's verified avatar, the badge the project shows. Look at every image before using it. Crop only the screen. Missing one? Stop and ask the owner with a list.
3. **Plan the beats.** Write the hook FIRST with `HOOKS.md` (frame 0 rules, 5 line variants, the voice, the hook check), then what happened, how it works, the proof numbers, the do-it-yourself steps, the limits and the safety step, a CTA written only for this reel. Every scene names its picture and the exact asset file.
4. **Design new cards for this story.** Start from a component, then change it so the picture tells THIS topic through its own tool (a TV frame for a TV story, a terminal for code, a settings list for settings). If the last 5 reels used the same layout, pick another.
5. **Animate every asset.** Nothing sits still: wipes, highlight boxes on the word that names them, counters, typing, switches flipping, a dot moving along a line. A new picture every 2 to 4 s, timed to the word.
6. **Voice, judge, look, render, watch.** Puck with the fixed note, transcribe, `audit` = LAYOUT PASS, look at a still of every scene, render, master, `check.py`, then watch the MP4 (video analysis) and fix what it finds. Re-render until clean.
7. **Ship and teach the OS.** Texts for every platform, the board block, `USED.md`, `RESULTS.csv`, and a lesson in `LEARNED.md` for anything new you learned or he corrected.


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

## Owner records the voice?
Follow OWN-VOICE.md (clean, probe, caption per phrase). Example: library/2026-11-10/mirofish_kinetic.

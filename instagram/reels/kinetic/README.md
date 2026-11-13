# F11 kinetic reels: the once-a-day style

Shadab, Nov 8, 19:06: "holy cow this was amazing ... this style we will make once a day". The rules are in `../PLAYBOOK.md` section 12, the beat sheet in `../FORMATS.md` F11, the gold reels in `../library/2026-11-10/harness_kinetic/` (newest) and `../library/2026-11-08/gstack_kinetic/`. Kinetic is the DEFAULT style for every voiceover reel again from Nov 13 (gold: library/2026-11-13/r47_kinetic) (`../STYLES.md`).

**How it works.** Each reel is one page (`reel.html` + `reel.js`). `R(t)` draws any moment `t` of the reel. A browser renders it frame by frame on a fake clock (30 fps), so every frame is exact and repeatable, and the layout judge can check any moment.

## Setup once (Windows)

```
npm i playwright
npx playwright install chromium
python instagram/reels/engine/setup.py      (fonts into instagram/reels/work/fonts)
```

Optional: set `CHROME_PATH` to use another Chrome or Chromium.

## Make one (every step, in order)

1. **Plan first.** A beat sheet: scene, seconds, the picture, the exact asset file for it and where it comes from. Anything you cannot find (a logo, a photo, a screenshot, a chart): **STOP and ask Shadab for it** with a list. Never a stand-in logo, a generated face or a placeholder avatar. Pitch the plan, he picks.
2. **Facts the same day.** Every number with its source and the date read, in the reel's README.
3. **Voice.** The fixed Puck prompt (PLAYBOOK 2) with the new transcript. Brain makes the take and a tenth-second transcript. Save it as `work/audio/<slug>_vo.wav`. Re-record if a line is missing or a name is wrong.
4. **Timing.** `ffmpeg -i work/audio/<slug>_vo.wav -af silencedetect=noise=-32dB:d=0.12 -f null -` prints the pauses. Each caption group gets `[start, end]` from the speech between pauses; words that start after a pause get an anchor `word@time`.
5. **Build.** `node scripts/new-reel.mjs <date> <slug>` copies `template/`, a snapshot of `core_a.js` + `core_b.js`, `brand/video-brand.js` (as `brand.js`), the face and the logos. Put the assets in `as/` (logos from `brand/assets/logos/`, the rest from the sources in the plan). Change `SCN` (scene starts), the scenes inside `R(t)`, `CAPS` and `DUR`.
6. **Judge.** `node instagram/reels/kinetic/shot.cjs <folder> audit` must print `LAYOUT PASS` (the only allowed flag is an overlap during a planned fly-in, like a photo flying into a card). Stills: `node instagram/reels/kinetic/shot.cjs <folder> prev 2.9 7.9 21.0 ...` and look at one moment inside every scene.
7. **Sound.** Brain makes a fresh instrumental bed (about 60 s, lo-fi electronic, 86 to 92 BPM, intensity 3/10) into `work/audio/<slug>_bed.mp3`. Edit the times in the reel's `mix.py`, run it.
8. **Render.** `node instagram/reels/kinetic/render.cjs <folder> instagram/reels/work/out/<slug>_silent.mp4`, then
   `ffmpeg -i <slug>_silent.mp4 -i work/audio/<slug>_mix.wav -c:v copy -c:a aac -b:a 192k -shortest <slug>_muxed.mp4`,
   `python instagram/reels/engine/master.py <slug>_muxed.mp4 <slug>.mp4 vo`,
   `python instagram/reels/engine/check.py <slug>.mp4 <folder>/caption.txt vo` (must PASS).
9. **QA.** Brain watches the final MP4 (video analysis): caption sync, cut-off text, glitches, music level.
10. **Deliver** the MP4, caption .txt and alt text. On his yes: `library/<date>/<slug>/README.md`, `instagram/USED.md`, `RESULTS.csv`, and every note into `LEARNED.md`.

## The building blocks in reel.js

| piece | what it does |
|---|---|
| `K(t, keys)` | keyframes `[[time, {x, y, s, o, b, r}], ...]` with ease-in-out (position, scale, opacity, blur, rotation) |
| `cardV(t, in, out, y)` | a card rises in (80px, blur to sharp) and drops out |
| `popV(t, in, out, x, y)` | a tile pops in with a soft spring |
| `labV(t, in, out, x, y)` | a scene label fades up |
| `drawStars(t)` | the corner logos (the topic's own logo), half off the frame, turning, switching corners every scene (`SCN`, `SP`) |
| `CAPS` | caption groups `[start, end, [[size, text], ...]]`. Sizes: `s` 54px, `m` 78px, `b` 100px, `p` black pill. `*word` = gradient (ONE phrase per group), `word@12.3` = this word starts at 12.3 s |
| `audit()` | the judge: inside the frame, no overlaps, no clipped text, every 0.2 s |

## The files (Nov 9)
| file | what |
|---|---|
| `core_a.js` | helpers, keyframes, card / pop / label motion |
| `core_b.js` | corner logos, kinetic captions, the layout judge `audit()`, boot (`R`, `READY`) |
| `template/reel.html` | every component style (cards, docs quote, terminal, paper, bars, chart, logo tiles, checklist, end row, source line) + fonts |
| `template/reel.js` | the skeleton: `DUR`, `SCN`, pictures, `CAPS`, `scenes(t)` |
| `template/stars.js` | keeps the corner logos small |
| `template/mix.py` | the sound skeleton |
| `../../../brand/video-brand.js` | the owner's handle, name and face: the watermark and end card come from here |

Load order inside reel.html: `brand.js`, `core_a.js`, `reel.js`, `core_b.js`, `stars.js`. Each reel keeps its own copy of the engine so an engine change never breaks an old reel.

## Components
Every card, frame and animation already built, and the reel to copy it from: `COMPONENTS.md`. Re-cutting an old reel's CTA: `../engine/splice_cta.py` (PLAYBOOK 16).

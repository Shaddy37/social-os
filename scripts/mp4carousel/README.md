# MP4 carousel engine (Nov 20, 2026)

Rules, motion styles, pipeline and rejections: `instagram/carousels/MP4-CAROUSELS.md`. Read it first.

| File | What it does |
|---|---|
| `plug-switch.py` | Plug & Switch style: Claude core + cables into a logo grid (cover), Claude port wired to 5 rows with toggles (groups), start-with-3 slide, comment-trigger slide. Reads `data.json` (see `instagram/carousels/2026-11-21-20-mcps/data.json`). |
| `team-list.py` | Orbit Dial style: clock hand + 30 avatars on an orbit (cover), 6-row team lists with a stepping highlight, start-with-5, comment trigger. Reads `data.json` + `av/<owner>.png` (see `instagram/carousels/2026-11-20-30-things/`). |
| `rec.cjs` | Renders one slide to 30 fps JPEG frames with headless Chromium (playwright-core). `LI=1` for the LinkedIn footer. |
| `pdf.cjs` | Builds the LinkedIn PDF from the `?t=99&li=1` stills. |
| `fetch-logos.sh` | Template for the runner mission that pulls live stars, GitHub avatars and simple-icons SVGs and uploads them to the ClickUp Music Inbox. |
| `ig.svg.frag` | Instagram glyph used in the footer. |

Run from the carousel folder (the one with `data.json`, `lg/` or `av/`):
```
python3 ../../../scripts/mp4carousel/plug-switch.py
for s in s01 s02 s03 s04 s05 s06 s07; do node ../../../scripts/mp4carousel/rec.cjs . $s 30 8 && ffmpeg -v error -y -framerate 30 -i fr_$s/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart mp4/$s.mp4 && rm -rf fr_$s; done
# stills: screenshot s0N.html?t=99 ; LinkedIn: s0N.html?t=99&li=1 into linkedin/, then node pdf.cjs linkedin linkedin/<slug>.pdf
```
Env: `FONTS` (folder with inter/ and jetbrainsmono/), `CLAUDE_SVG` (defaults to brand/assets/logos/claude.svg), `CHROME`, `PW`.

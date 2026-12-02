# linkedin/kit: start every LinkedIn graphic here

Added Dec 2, 2026 after Shadab said: "add assets to linkedin os to not make bad posts again".
This kit holds the approved look, so no agent has to guess it again.

## Files

- `base.css`: the look Shadab approved on Dec 1 and 2. White 40px grid page, Inter upright, the violet-magenta-orange accent, the sticker byline (`.me .stk .ring .nm`, optional `.bub` comment bubble), the Substack footer (`.sub-cta`), the credit line (`.cred`) and app window chrome (`.win .top .brand .search`). Do not change it without Shadab.
- `start.html`: the page skeleton with header, byline, footer and `window.seek(t)`. Copy it to `_build/v1.html`.
- `shot.cjs`: renders `v1.html` to `still.png` (2x) and, with `gif`, 36 frames. It fails if something spills under the footer, an image is broken, the title runs past 2 lines or the sticker is missing. It warns on an empty gap over 120px.
- `make-gif.sh`: turns the frames into a looping 12 fps GIF.

## Steps

1. Read `linkedin/TASTE-LOG.md` (newest first) and `linkedin/GOLD.md`.
2. `mkdir linkedin/posts/YYYY-MM-DD-slug/_build` and copy in `base.css`, `start.html` (as `v1.html`), `shot.cjs`, `make-gif.sh`, `brand/assets/face.png` and the logos you need into `logos/` (always include `substack.svg`).
3. Write `brief.txt` with `layout: <name>` (pick a layout no post in the last 7 used) and `pillar: <name>`.
4. Build MAIN as the real object the topic lives in, with styles in `post.css`. Use 20 to 40 real items from `facts.txt`, plus one plain teach card with no code.
5. Run `node shot.cjs` and fix until it exits 0 with no WARN. Then run `node shot.cjs gif` and `bash make-gif.sh <slug>.gif`.
6. Run `npm run li:check -- linkedin/posts/YYYY-MM-DD-slug` until red is 0.
7. Show Shadab. Write what he says in `TASTE-LOG.md` the same day.

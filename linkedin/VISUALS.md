# LinkedIn visuals: how the good ones are made

Read this before ANY LinkedIn graphic. For LinkedIn graphics it overrides law 22, `npm run design`, `npm run variants` and `references/templates/`.

## The gate (Shadab, Dec 1, 2026: "make sure the OS never makes these mistakes again")

Before you show Shadab ANY LinkedIn graphic, run:

```
npm run li:check -- linkedin/posts/<YYYY-MM-DD-slug>
```

It fails (red) on: a code block or terminal in the image, headshot.jpg or a GitHub avatar instead of the sticker, a missing `face.png` byline, a missing Substack footer, aifloxium or @shadabdoai, dashes, emoji, italic, a dark page background, and a `brief.txt` without a `layout:` line. Fix every RED line and run it again until red 0. A graphic that fails it is never shown and never goes on the board.

## Why this file exists (Shadab, Dec 1, 2026)

In Antigravity the agent kept making the same pyramid, iceberg and tree visuals, in dark, and Shadab called them very bad. The posts he loved (Nov 14 to Nov 26, `linkedin/posts/`) were never made by filling the 6 templates in `references/templates/`. Each one was a bespoke HTML page built for that one topic. This file is that method. Filling a template is not designing.

## The gold: open these first

- `linkedin/posts/2026-12-02-lemo-opuscar/_build/` (approved Dec 1, the newest standard): a YouTube channel page with 14 REAL demo posters from the repo, real titles and run times, a 4-step "How it works" card, a "Before you start" card, the sticker byline with a Comment bubble, the Substack footer. `gen.py` writes `v1.html`, `style.css` styles it, `shot.cjs` renders PNG + GIF frames.
- `linkedin/posts/2026-11-26-claude-plugin-store/`: 36 real plugins in 3 colour bands and 6 folders inside a macOS window, a "My first hour" 5-step strip. `_build/gen3m.py` writes the HTML from a data list; `tokens.css` + `roster.css` + `mine.css` style it; `window.seek(t)` drives the GIF.
- `linkedin/posts/2026-11-24-claude-code-mode/graphic.html`
- `linkedin/posts/2026-11-19-10-repos/li-10-repos-still.png`

Copy the craft level, never the layout. Every post gets a new layout.

## The look (non-negotiable)

- Pure white `#FFFFFF` page with a faint 40px grid (`#F1F5F9`). **Never dark** unless Shadab types "dark" for that post.
- Inter, upright only: `*{font-style:normal!important}`. Title 56 to 72px, auto-fit to 1000px wide, 2 lines max, ONE accent phrase in the gradient `#6D28D9 -> #C026D3 -> #EA580C`.
- Text `#0F172A`, muted `#64748B`, thin borders, soft shadows. No glow, no neon, no navy or purple card boards.
- Real logos only (`npm run logos -- <name>`, svgl). Missing logo: a solid tile with 1 or 2 letters. Never an emoji, never an AI picture, never a fake icon.
- When the post is about a repo or tool that has its own images (demo posters, screenshots, gallery cards), USE THOSE real images. Never redraw them.
- 1080 x 1350 (4:5) or 1080 x 1080.

## Byline: ALWAYS the sticker (Shadab, Dec 1, 2026)

- ALWAYS `brand/assets/face.png`: the transparent sticker cutout with the white outline (black tee). Copy it into `_build/face.png`. Sit it on a 88px gradient ring (`#6D28D9 -> #C026D3 -> #EA580C`), the head pops out above the ring, soft drop shadow. Name next to it: "Muhammad Shadab Shams".
- NEVER `headshot.jpg`, NEVER the GitHub avatar, NEVER a plain photo in a circle, NEVER a generated face.
- If `face.png` is missing, stop and ask Shadab. Do not substitute.
- Never @shadabdoai, never aifloxium, never a website in the byline.

## No code blocks in the image (Shadab, Dec 1, 2026)

- NO terminal windows, NO monospace code blocks, NO install commands in the graphic. They look bad at feed size.
- Show the how as plain numbered steps in Inter ("Add the plugin to Claude Code", "Type one sentence"). Commands go in the post text or comment 1, not the picture.
- A short example prompt is OK as one quoted line in a soft tinted pill, in Inter, not monospace.

## CTAs inside the image

- **Substack footer, every LinkedIn graphic:** a full-width strip at the bottom with a gradient border, the Substack logo, "Get one free AI build guide every week", `shadabdoai.substack.com`, and a gradient "Subscribe free" button. This replaces "Follow for more".
- **Comment bubble, on resource posts (a repo, a list, a free tool):** a small dark speech bubble pointing at the sticker: Comment **WORD** and I will send you the link. One word, uppercase, gradient text. The same WORD goes in the post text, and the board gets a "DM to send" block with the links.
- Credits for borrowed images (licence line) go in one small grey line above the Substack footer.

## Packed, never empty

- 20 to 40 items on the canvas. Every item has a name AND a short real detail (a number, a title, a use).
- Every item is a real thing from `facts.txt`. Numbers over 12 need a source line there first.
- One "how it works" or "do this today" card (3 to 5 numbered steps). That is the teach part.

## Pick the layout from the TOPIC, not from a menu

Ask: what real object would hold this list? Then draw that object.

- a store or directory: app store shelves, folders by category
- costs: a spreadsheet with real prices
- repos: GitHub style cards with stars and owner/repo paths
- a workflow: a numbered pipeline of app cards (no terminal)
- a comparison: two real app windows side by side, or a settings page
- someone's setup: their desk, their dock, their Finder window
- a video or YouTube topic: a YouTube channel page or video grid with real thumbnails

Pyramid, iceberg, tree, hub, versus and rulesfile are allowed at most once every 10 posts, never as the default.

## No repeats

Before building, read `layout:` in the `brief.txt` of the last 7 folders in `linkedin/posts/` AND `posts/` (in progress counts, shipped or not). Write the new one as `layout: <name>` in this post's `brief.txt`. Same as any of the last 7? Pick another.

## Build steps

1. Work in `linkedin/posts/YYYY-MM-DD-slug/_build/`: copy `style.css` from the Dec 2 gold (or `tokens.css` + `mine.css` from the plugin-store gold), fetch logos into `logos/`, copy `brand/assets/face.png`, write a small generator (py or mjs) that builds `v1.html` from a data list.
2. Render the PNG with Playwright at 2x. Then the GIF: a `window.seek(t)` that reveals items one by one, 3 to 4 seconds, loops. LinkedIn is a GIF, never static only.
3. Make 3 genuinely different layouts (different objects, not recolours), put them on one sheet, show Shadab, he picks.
4. Self-check before showing: `npm run li:check` red 0, then by eye: any empty area bigger than one card? anything cut off at the bottom? does the title fit 2 lines? any meta words (law 14)? Fix, then show.
5. Facebook profile copy: the same art as a 4:5 PNG.

## Model note

These graphics need a strong design model. In Antigravity, switch the model to Claude Opus (or Claude Sonnet) for /graphic. If a step 4 check still fails after 2 tries, stop and tell Shadab.

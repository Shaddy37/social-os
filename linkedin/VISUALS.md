# LinkedIn visuals: how the good ones are made

Read this before ANY LinkedIn graphic. For LinkedIn graphics it overrides law 22, `npm run design`, `npm run variants` and `references/templates/`.

## Why this file exists (Shadab, Dec 1, 2026)

In Antigravity the agent kept making the same pyramid, iceberg and tree visuals, in dark, and Shadab called them very bad. The posts he loved (Nov 14 to Nov 26, `linkedin/posts/`) were never made by filling the 6 templates in `references/templates/`. Each one was a bespoke HTML page built for that one topic. This file is that method. Filling a template is not designing.

## The gold: open these first

- `linkedin/posts/2026-11-26-claude-plugin-store/`: 36 real plugins in 3 colour bands and 6 folders inside a macOS window, headshot byline, a "My first hour" 5-step strip. `_build/gen3m.py` writes the HTML from a data list; `tokens.css` + `roster.css` + `mine.css` style it; `window.seek(t)` drives the GIF.
- `linkedin/posts/2026-11-24-claude-code-mode/graphic.html`
- `linkedin/posts/2026-11-19-10-repos/li-10-repos-still.png`

Copy the craft level, never the layout. Every post gets a new layout.

## The look (non-negotiable)

- Pure white `#FFFFFF` page with a faint 40px grid (`#F1F5F9`). **Never dark** unless Shadab types "dark" for that post.
- Inter, upright only: `*{font-style:normal!important}`. Title 56 to 72px, auto-fit to 1000px wide, 2 lines max, ONE accent phrase in the gradient `#6D28D9 -> #C026D3 -> #EA580C`.
- Text `#0F172A`, muted `#64748B`, thin borders, soft shadows. No glow, no neon, no navy or purple card boards.
- Byline top right: the real headshot (`headshot.jpg` from the gold `_build/`, or `brand/assets/face.png`) + "Muhammad Shadab Shams". Never @shadabdoai, never aifloxium, never a website.
- Real logos only (`npm run logos -- <name>`, svgl). Missing logo: a solid tile with 1 or 2 letters. Never an emoji, never an AI picture, never a fake icon.
- 1080 x 1350 (4:5) or 1080 x 1080.

## Packed, never empty

- 20 to 40 items on the canvas. Every item has a name AND a short real detail (a number, a command, a use).
- Every item is a real thing from `facts.txt`. Numbers over 12 need a source line there first.
- One "do this today" strip at the bottom (3 to 5 numbered steps). That is the teach part.

## Pick the layout from the TOPIC, not from a menu

Ask: what real object would hold this list? Then draw that object.

- a store or directory: app store shelves, folders by category
- costs: a spreadsheet with real prices
- repos: GitHub style cards with stars and owner/repo paths
- a workflow: a terminal plus a numbered pipeline
- a comparison: two real app windows side by side, or a settings page
- someone's setup: their desk, their dock, their Finder window
- a YouTube topic: a YouTube studio page, a video grid, a channel page

Pyramid, iceberg, tree, hub, versus and rulesfile are allowed at most once every 10 posts, never as the default.

## No repeats

Before building, read `layout:` in the `brief.txt` of the last 7 folders in `linkedin/posts/` AND `posts/` (in progress counts, shipped or not). Write the new one as `layout: <name>` in this post's `brief.txt`. Same as any of the last 7? Pick another.

## Build steps

1. Work in `linkedin/posts/YYYY-MM-DD-slug/_build/`: copy `tokens.css` and `mine.css` from the plugin-store gold, fetch logos into `logos/`, write a small generator (py or mjs) that builds `v1.html` from a data list.
2. Render the PNG with Playwright at 2x. Then the GIF: a `window.seek(t)` that reveals items one by one (see `gen3m.py`), 3 to 4 seconds, loops. LinkedIn is a GIF, never static only.
3. Make 3 genuinely different layouts (different objects, not recolours), put them on one sheet, show Shadab, he picks.
4. Self-check before showing: any empty area bigger than one card? any italic? any dark background? any emoji or fake icon? does the title fit 2 lines? any meta words (law 14)? Fix, then show.
5. Facebook profile copy: the same art as a 4:5 PNG.

## Model note

These graphics need a strong design model. In Antigravity, switch the model to Claude Opus (or Claude Sonnet) for /graphic. If a step 4 check still fails after 2 tries, stop and tell Shadab.

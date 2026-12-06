# LinkedIn visuals: how the good ones are made

Read this before ANY LinkedIn graphic. For LinkedIn graphics it overrides law 22, `npm run design`, `npm run variants` and `references/templates/`.

## Step 0, every time (Shadab, Dec 2, 2026: "add assets to linkedin os to not make bad posts again")

1. Read `linkedin/TASTE-LOG.md`, newest first. It lists what Shadab approved and rejected, by date. Never repeat a rejection.
2. Read `linkedin/CHARLIE-LATEST.md` (his current loop and composition menu), then open `linkedin/GOLD.md` and look at 2 gold builds.
3. Start from `linkedin/kit/` (`base.css`, `start.html`, `shot.cjs`, `make-gif.sh`). The approved look, sticker byline and Substack footer are already in it. Never rebuild them from memory.
4. After Shadab answers, add one line to `TASTE-LOG.md`. If he rejects the same thing twice, add a check to `scripts/li-visual-check.mjs`.

## Variety: change the whole composition (Shadab, Dec 2, 2026: "dont keep repeating same thing again and again")

The Dec 3 graphic was first built with the same skeleton as Dec 2 (headline, sub, byline, one app window, a row of cards, steps, footer). Shadab rejected it. Only the BRAND is fixed: the sticker byline, the colours, Inter and the Substack footer. Everything else changes from post to post:

- `brief.txt` needs `frame: <app-ui|scene|diagram|poster|document|data>`. li:check fails if it matches the previous post's frame.
  - app-ui: a real app screen (YouTube, GitHub, Finder, a spreadsheet)
  - scene: a metaphor object or place (airport security, a kitchen line, a football tactics board, a desk)
  - diagram: Charlie's menu (org chart, iceberg, pyramid, roadmap, bento, decision tree, funnel, staircase)
  - poster: one huge number or claim with a few supporting cards
  - document: a cheat sheet, a receipt, a boarding pass, a report card
  - data: a chart, a leaderboard or a scoreboard with real numbers
- Move the headline, the byline and the teach card around too. The same top-to-bottom order two posts running is a repeat.
- Make 3 versions in 3 different frames before picking (Charlie's loop, CHARLIE-LATEST.md).

## The gate (Shadab, Dec 1, 2026: "make sure the OS never makes these mistakes again")

Before you show Shadab ANY LinkedIn graphic, run both of these:

```
node shot.cjs                                   (inside _build: layout report, exit 0, no WARN)
npm run li:check -- linkedin/posts/<YYYY-MM-DD-slug>
```

`li:check` fails (red) on: a code block or terminal in the image; headshot.jpg or a GitHub avatar instead of the sticker; a missing `face.png` byline; a missing Substack footer; aifloxium or @shadabdoai; dashes, emoji or italic; a dark page background; tiny text under 12px; a `brief.txt` with no `layout:` line or a layout that one of the last 7 post folders already used; and a `frame:` that is missing or the same as the previous post's. `shot.cjs` fails on spill under the footer, broken images, a title over 2 lines or a missing sticker, and warns on empty gaps. Fix every RED and WARN and run again. A graphic that fails is never shown and never goes on the board.

## Why this file exists (Shadab, Dec 1, 2026)

In Antigravity the agent kept making the same pyramid, iceberg and tree visuals, in dark, and Shadab called them very bad. The posts he loved were never made by filling the 6 templates in `references/templates/`. Each one was a bespoke HTML page built for that one topic. This file is that method. Filling a template is not designing.

## The look (non-negotiable, already in linkedin/kit/base.css)

- Pure white `#FFFFFF` page with a faint 40px grid (`#F1F5F9`). **Never dark** unless Shadab types "dark" for that post.
- Inter, upright only. Title 56 to 72px, auto-fit to 1000px wide, 2 lines max, ONE accent phrase in the gradient `#6D28D9 -> #C026D3 -> #EA580C`.
- Text `#0F172A`, muted `#64748B`, thin borders, soft shadows. No glow, no neon, no navy or purple card boards.
- Real logos only (`npm run logos -- <name>`, svgl, `brand/assets/logos/`). Missing logo: a solid tile with 1 or 2 letters. Never an emoji, an AI picture or a fake icon.
- When the post is about a repo or tool that has its own images (demo posters, screenshots, gallery cards), USE THOSE real images. Never redraw them.
- 1080 x 1350 (4:5) or 1080 x 1080.

## Byline: ALWAYS the sticker (Shadab, Dec 1, 2026)

- ALWAYS `brand/assets/face.png`: the transparent sticker cutout with the white outline (black tee). Copy it into `_build/face.png`. It sits on an 88px gradient ring with the head popping out above it (kit classes `.me .stk .ring .nm`). Name: "Muhammad Shadab Shams".
- NEVER `headshot.jpg`, the GitHub avatar, a plain photo in a circle, a generated face or a placeholder monogram.
- If `face.png` is missing, stop and ask Shadab. Do not substitute.

## No code blocks in the image (Shadab, Dec 1, 2026)

- NO terminal windows, NO monospace code blocks, NO install commands in the graphic.
- Show the how as plain numbered steps in Inter. Commands go in the post text or comment 1.
- A short example prompt is OK as one quoted line in Inter, not monospace.

## CTAs inside the image

- **Substack footer, every LinkedIn graphic** (kit `.sub-cta`): Substack logo, "Get one free AI build guide every week", `shadabdoai.substack.com`, "Subscribe free".
- **Comment bubble, resource posts only** (kit `.bub`): Comment **WORD** and I will send you the link. Same WORD in the post, plus a "DM to send" block on the board. Comment WORD at most 1 post in 3.
- Credits for borrowed images go in one small grey `.cred` line above the footer.

## Packed, never empty

- 20 to 40 items on the canvas. Every item has a name AND a short real detail.
- Every item is real and in `facts.txt`. Numbers over 12 need a source line there first.
- One teach card (3 to 5 plain numbered steps).

## Pick the layout from the TOPIC, not from a menu

Ask: what real object would hold this? Then draw that object.

- a store or directory: app store shelves, folders by category
- costs: a spreadsheet with real prices
- repos: GitHub style cards with stars and owner/repo paths
- a workflow or fix: a GitHub pull request checks page, a numbered pipeline of app cards
- a comparison: two real app windows side by side, or a settings page
- someone's setup: their desk, their dock, their Finder window
- a video or YouTube topic: a YouTube channel page or video grid with real thumbnails

Pyramid, iceberg, tree, hub, versus and rulesfile: at most once every 10 posts, never the default.

## Voice (Shadab, Dec 2, 2026)

- Write from his POV, in first person, from real facts about his setup. Never invent a story, a result or a number.
- Any personal line you cannot verify from the repo or the brief gets flagged to Shadab before it goes on the board.

## Build steps

1. Step 0 above, then `linkedin/kit/README.md`.
2. Render the PNG at 2x and the GIF (`window.seek(t)`, 3 to 4 seconds, loops). LinkedIn is a GIF, never static only.
3. If Shadab asks for options, make 3 genuinely different layouts (different objects, not recolours) on one sheet.
4. The gate, then a by-eye check: empty areas, cut-offs, meta words (law 14).
5. Facebook profile copy: the same art as a 4:5 PNG.

## Model note

These graphics need a strong design model. In Antigravity, use Claude Opus (or Claude Sonnet) for /graphic. If the gate still fails after 2 tries, stop and tell Shadab.

## The visual bar and story posts (Shadab, Dec 6, 2026)
- Before ANY LinkedIn visual, open references/top-creators-dec6/README.md and the 3 GIFs. Beat them: one real object that carries the content, a one-line title, content complete from frame 1, real details.
- Lara or personal story posts: the visual tells the story by itself. Sticker face.png BIG (300px or more), the real object of the moment (printout, screen, receipt) with red marker, the cost as something countable (crossed-out calendar days), the twist on a sticky note. Never a plain tool screenshot for a story.


## The pro designer pass (Shadab, Dec 6, 2026)
Before ANY LinkedIn visual is shown to Shadab, run linkedin/DESIGN-QA.md: the phone test at 390 px, the 1-second test, one left edge, no widows, no overlaps, colour contrast, faded background logos, frame 1 = thumbnail. A visual that fails one check is not shown.

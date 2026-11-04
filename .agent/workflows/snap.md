---
description: Use Antigravity's browser to screenshot Shadab's best posts (and watchlist winners) into references/.
---

# /snap: screenshots of what already worked

1. Run `npm run import` (and `npm run rank` if scraped data exists).
2. Open `data/my-top.md`. Take the top 10 rows. The URLs are in `data/my-posts.json`.
3. For each URL, in the Antigravity browser: open it, wait for the image or GIF to load, screenshot ONLY the post (text + visual). Never log in as Shadab, never click buttons, never comment.
4. Save as `references/mine/<rank>-<date>.png` (e.g. `01-2026-03-14.png`).
5. Do the same for the top 10 rows of `data/winners.md`, saved to `references/inbox/<author>-<date>.png`.
6. Write one line per screenshot in `references/mine/INDEX.md` or `references/inbox/INDEX.md`: rank, date, impressions or lift, and which world it looks like (or "NEW WORLD: <idea>").
7. Every "NEW WORLD" idea goes in a new row of `worlds/WISHLIST.md`.

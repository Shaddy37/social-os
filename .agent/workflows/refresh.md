---
description: Weekly (Sunday). Re-scrape, re-rank, refresh the proven hooks. 10 minutes.
---

# /refresh: weekly learning

1. Run `npm run scrape -- linkedin all` (skip if no APIFY_TOKEN; say so).
2. Once a month, ask Shadab for a new analytics `.xlsx`. Put it in `data/imports/`, run `npm run import`.
3. Run `npm run rank`.
4. Open `data/winners.md`. Replace the rows in `brand/HOOKS.md` section "Proven hooks (from data)" with the 5 highest-lift hooks, VERBATIM, with author and lift.
5. Open `data/top10.md`. If 5+ posts have numbers, tell Shadab one line: what is winning.
6. Run /snap for the new winners. Any post that looks like a world we don't have: add a row to `worlds/WISHLIST.md`.
7. Run /result for any post still missing numbers.

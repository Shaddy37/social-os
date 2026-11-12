# Social OS dashboard (localhost)

One page that shows every piece the OS made, where it still needs to go, and what is already live.

```
npm run dashboard        # then open http://localhost:4321
```

No install, no account, no internet needed (Node 18+). Data lives in `dashboard/board.json`, so it travels with the repo.

## What you see
- **Today's goal**: the daily plan (1 LinkedIn, 2 reels, 1 carousel, 2 singles, 2 Facebook, 3 X) as made vs goal, plus how many are fully posted. Use ‹ › to look at another day.
- **Post next**: every piece with a platform still not posted, newest first, with its file, captions, cover and pin links.
- **Platform chips**: click to move a platform along: ready → scheduled → posted (posted stamps the date and time). "All posted" ticks every platform at once.
- **Everything**: the full list, including finished pieces (faded).
- **History**: a 6-week heatmap of platform posts per day, totals per platform, and every posted piece.

## Rules for agents (DISTRIBUTION.md step 2)
1. A piece is not done until it is on this board. After every finished piece run:
   `node dashboard/add.mjs --type reel --title "47 Tool name" --made 2026-11-13 --main <mp4 link> --texts <zip link> --cover <link> --pin <link> --note "Cream Cut, 41 s"`
   Types: linkedin, reel, carousel, single, facebook, x, substack, note. Platforms come from `routing` in board.json (override with `--platforms a,b`).
2. Never mark anything posted yourself. Only Shadab ticks, or you tick exactly what he tells you he posted (with the platform).
3. Keep the ClickUp "Reels tracker" board in sync until Shadab says the dashboard replaces it.
4. A broken save keeps `board.json.bak` next to the file.
5. `seed_board.py` made the first board (reels 22 to 46 + the Nov 12 pack). It never overwrites an existing board.

# Reel lists are LOCKED until the reel is posted (Dec 5)

Every gopickstack.com/reels/<id> list is hidden until its id is in `src/lib/reels-live.ts` (repo Shaddy37/gopickstack, master). Shadab posts reels in random order, not the board schedule, so never unlock by date.

- When Shadab says "posted KEYWORD" (or names keywords he posted), add the list id to the TOP of `LIVE_REELS` on master. Keyword != id sometimes: DATABASE = dbtools, CREATOR = creator (he may type CREATORS). Check `id` + `keyword` in src/lib/reels*.ts.
- He can do it himself: GitHub > gopickstack > Actions > "Unlock reel" > Run workflow (keyword, unlock/lock). Or `node scripts/reel-unlock.mjs unlock CONNECT`.
- New lists from reel batches stay locked by default. Do NOT add them to reels-live.ts when you build them.
- Locked page shows "This list goes live with its reel", no tools.

Live as of Dec 5: aivideo, creator.

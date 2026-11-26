---
description: Make the day's Threads set for Shadab (@shadab_shams7): oss, meme, oss, with real GitHub screenshots
---

# /threads: the daily Threads set

1. Read `threads/README.md`, `threads/OPENERS.md`, `threads/USED.md`, the newest 5 entries of `threads/LEARNED.md`, the last 10 rows of `threads/RESULTS.csv`, and `brand/rules.json`.
2. Find 4 candidate repos (created or trending in the last 14 days, 500+ stars, useful for builders). GitHub search `created:>DATE stars:>500` sorted by stars, GitHub Trending, Trendshift. Drop anything in USED.md. Open every README and note the real numbers with the line they came from.
3. Pitch the 2 best oss picks + 1 meme idea (AI-industry humor, never a repo: logo-head lineup, `npm run threads:meme`), one line each (opener + hook, repo, the 3 bullet numbers). If a free post is due this week (about 2 a week), swap one oss for it. **STOP: Shadab picks.** (If the slot is due and he has seen the plan, build your recommended set and say it can be swapped.)
4. Screenshots: `npm run threads:shot -- owner/repo threads/media/<date>/<slug>.png` for each oss/free post (`--page` for the star-count view, good for memes). Open each PNG and check it shows the real repo.
5. Write `threads/THREADS-posts-<date>.txt`: post 1 oss (18:00), post 2 meme (20:30), post 3 oss (23:00). Different openers. FACTS block under every post.
6. `npm run threads:check -- threads/THREADS-posts-<date>.txt`. Fix every FAIL. Loop until PASS. After 5 loops stop and show Shadab the FAIL lines.
7. Show Shadab the 3 posts + images. **STOP: only his yes makes it final.** He posts by hand. You never post and never message anyone.
8. On his yes: add the repos to `threads/USED.md` (with today's date) and each post to the board (`node dashboard/add.mjs --type threads --platforms threads --title "..." --made <date> --note "<slot>"`). 48 hours later his numbers go in `threads/RESULTS.csv`. Anything he says goes in `threads/LEARNED.md` the same day.

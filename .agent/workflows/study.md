---
description: Shadab pastes creators he wants to post like. Pull their latest posts cheaply and study how they post.
---
# /study: learn from the creators Shadab wants to post like

Shadab, Nov 5: "if i paste some creators that i want to post like them can you scrape them at low cost see their posts how they post".

1. Put each creator in `data/study.json` under the right network, with his words for why:
   `{ "handle": "name", "why": "his words" }` for instagram and x, `{ "name": "...", "url": "https://www.linkedin.com/in/...", "why": "..." }` for linkedin.
   Public profiles only. Never a login, never a cookie.
2. Say the price before the run: `npm run scrape -- instagram study --dry` prints it (about $0.003 a creator on Instagram,
   about $0.02 a creator on LinkedIn). The budget guard caps every run at $0.25 and the month at $2 anyway.
3. Run it in the cloud: push `jobs/run.json` with `"tasks": ["scrape:instagram:study", "study:instagram"]` and a new `"at"`.
   Locally it is `npm run scrape -- instagram study` then `npm run study -- instagram`.
4. Read `data/study-instagram.md` (and `data/brain-log.md` if it failed). Tell Shadab in plain words:
   the 3 to 5 things they all do (format, slides, caption length, hook shape, call to action, rhythm), the 3 posts that beat
   their own normal and why, and what to copy into his lane. Real numbers from the file only.
5. A new rule he agrees with goes in `brand/LEARNED.md` with his words and the date.

Instagram hides some like counts from logged-out readers (since Oct 23). The study says how many were hidden and compares
those posts on comments only. Need more than 12 posts a creator? See `data/apify.json` → instagram `_deeper`. Only on his word.

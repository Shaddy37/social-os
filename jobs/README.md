# jobs/: how Brain starts a cloud run

Pushing a new `jobs/run.json` to main starts `.github/workflows/brain.yml` on GitHub. Nobody needs a PC for it.
It runs only on Shadab's call (his rule, 4 Nov). There is no schedule.

```json
{ "tasks": ["scrape:instagram:study", "study:instagram"], "why": "Shadab pasted 8 creators he wants to post like", "at": "2026-11-05T16:00:00+05:00" }
```

## The budget (Shadab, 5 Nov: "apify is costing me too much in 2 days 1 dollars")

Every paid run goes through `scripts/lib/apify.mjs`. Before a run it reads this month's real spend from Apify. At or over
**$2 a month** there is no run. Every run carries a hard bill cap of **$0.25** (or what is left of the month) on the run URL,
so Apify stops charging there whatever the actor input says. Big pulls are cut to fit. The limits live in `data/apify.json`
under `budget`. Only Shadab raises them. Each run is logged in `data/apify-spend.csv`. `spend` shows where it all went.

## Tasks, run in order

| task | what it does | Apify cost (about) |
|---|---|---|
| `spend` | this month's Apify bill, run by run and actor by actor → `data/apify-spend.md` | 0 (reads only) |
| `trends` | free sources only: Hacker News, GitHub, Reddit, Google News | 0 |
| `trends-social` | + LinkedIn post search (8 searches x 5 posts) and X search with the insider-news radar | about $0.10 |
| `scrape:instagram:study` | the creators in `data/study.json` → instagram: 1 row each with its 12 newest posts | about $0.003 a creator |
| `scrape:instagram:a,b,c` | the same for a quick list of handles (no `@` needed, no URLs: the `:` breaks the task) | about $0.003 a creator |
| `scrape:linkedin:study` | the creators in `data/study.json` → linkedin, 10 posts each | about $0.02 a creator |
| `scrape:x:study` | the creators in `data/study.json` → x, 30 posts in total | about $0.01 |
| `study:instagram` / `study:linkedin` / `study:x` | how they post: formats, slides, size, caption length, hooks, hashtags, calls to action, rhythm, top posts → `data/study-<net>.md` | 0 |
| `scrape:linkedin:me` | Shadab's latest 10 LinkedIn posts | about $0.02 |
| `scrape:linkedin:watch` / `:all` | the watchlist creators, 10 posts each (all = watchlist + Shadab) | about $0.20 |
| `scrape:x:me` / `:watch` / `:all` | the same on X | about $0.01 |
| `rank` | rebuilds data/winners.md (best posts by lift) from every raw scrape | 0 |
| `history:iampascio:100` | a creator's older Instagram posts (here 100; the 12 newest ride along). No likes on the older ones (Instagram hides them since Oct 23): it shows the styles. `history:study:100` = the 5 study creators | about $0.027 a creator for 100 posts |
| `history-study` | every post of that pull numbered (#1 = newest): formats by month, first lines, captions, comment-WORD asks → `data/study-instagram-history.md` | 0 |
| `sheets:iampascio` | draws every post's image on numbered sheets → `instagram/study/<handle>/`. Run it in the same job as the pull: the image links expire in a few days | 0 |

Add a number to a scrape task for more posts (`scrape:linkedin:me:50`). It is cut to fit $0.25 a run.
His whole LinkedIn history (250 posts) was pulled once on 4 Nov. It lives on the brain-data branch: never pull it again.

Always change `at` so the file really changes (no change = no run). Results show up in `data/brain-log.md` a few
minutes later.

The token is the `APIFY_TOKEN` secret in the repo settings. It is never written in any file.

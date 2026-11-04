# jobs/: how Brain starts a cloud run

Pushing a new `jobs/run.json` to main starts `.github/workflows/brain.yml` on GitHub. Nobody needs a PC for it.

```json
{ "tasks": ["scrape:linkedin:me", "trends-social"], "why": "fresh numbers before the 6 PM post", "at": "2026-11-04T16:00:00+05:00" }
```

Tasks, run in order:

| task | what it does | Apify cost (about) |
|---|---|---|
| `trends` | free sources only: Hacker News, GitHub, Reddit, Google News | 0 |
| `trends-social` | + LinkedIn post search and X search with the insider-news radar | under $0.50 |
| `scrape:linkedin:me` | Shadab's latest 40 LinkedIn posts with reactions and comments | under $0.10 |
| `scrape:linkedin:me:250` | add a number to pull more posts (here 250: his whole history, once) | about $0.50 |
| `scrape:linkedin:watch` / `:all` | the watchlist creators (all = watchlist + Shadab) | about $0.80 |
| `scrape:x:me` / `:watch` / `:all` | the same on X | under $0.10 |
| `rank` | rebuilds data/winners.md (best posts by lift) from every raw scrape | 0 |

Always change `at` so the file really changes (no change = no run). Results show up in `data/brain-log.md` a few
minutes later. The scheduled runs (6 AM and 6 PM Pakistan time) need nothing from here.

The token is the `APIFY_TOKEN` secret in the repo settings. It is never written in any file.

# data/: what the system learns from

| path | what | made by |
|---|---|---|
| `imports/` | YOUR LinkedIn exports: analytics `.xlsx` + `Shares.csv` (git-ignored, private) | you |
| `raw/` | raw Apify results (git-ignored) | `npm run scrape` |
| `watchlist.json` | your profile + 10 to 20 creators to learn from (public URLs only) | you |
| `apify.json` | which no-login actors to run | you (rarely) |
| `my-posts.json`, `my-top.md` | your posts with impressions, best first | `npm run import` |
| `posts.json`, `winners.md` | every scraped post, ranked by LIFT (vs that author's median) | `npm run rank` |
| `corpus/<author>.md` | every post of one author, best first (voice study) | `npm run rank` |
| `lanes.json` | what counts as YOUR lane + every trend query and source. Edit this to change topics | you |
| `trends.md`, `trends.json` | what is hot right now, scored, with numbers and links. Fresh every morning | `npm run trends` |
| `media-mix.md` | what media you posted each month (photo, document, video) | `npm run import` (needs Rich_Media.csv) |
| `top10.md` | best posts made with this repo, by world / structure / theme / pillar | `npm run result` |

Rules: no cookies, no logins, no scraping of private data. The Apify token lives only in `.env`.
Impressions for YOUR posts come only from your own LinkedIn export, never from a scraper.

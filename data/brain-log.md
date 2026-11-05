# brain log, 2026-11-05 12:51 UTC (push)

## scrape:instagram:me
```
plan  apify~instagram-profile-scraper on 1 instagram target(s), 12 newest posts each. About $0.003
cap   this run can cost at most $0.25. Month so far $0.94 of $2
wait  apify~instagram-profile-scraper RUNNING 5s   wait  apify~instagram-profile-scraper RUNNING 10s   wait  apify~instagram-profile-scraper RUNNING 15s   wait  apify~instagram-profile-scraper RUNNING 20s   wait  apify~instagram-profile-scraper SUCCEEDED 25s   
cost  about $0.003 for 1 items. Month about $0.95 of $2
saved 1 items → data/raw/2026-11-05-instagram-me.json
next  npm run rank
```

## history:me:100
```
plan  scrapegeist~instagram-profile-posts-scraper on 1 instagram-history target(s), 100 posts each (the 12 newest ride along with the profile). About $0.027
cap   this run can cost at most $0.25. Month so far $0.94 of $2
wait  scrapegeist~instagram-profile-posts-scraper RUNNING 5s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 10s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 15s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 20s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 25s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 30s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 35s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 41s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 46s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 51s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 56s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 61s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 66s   wait  scrapegeist~instagram-profile-posts-scraper SUCCEEDED 71s   
cost  about $0.025 for 101 items. Month about $0.97 of $2
saved 101 items → data/raw/2026-11-05-instagram-history-me.json
next  node scripts/history.mjs, then python3 scripts/sheets.py <handle>
```

## spend
```
month  $0.95 used (2026-11-04 to 2026-12-03), plan FREE. OS budget $2, left $1.05
   $0.500   1 runs   250 rows  harvestapi~linkedin-profile-posts
   $0.400   1 runs   200 rows  harvestapi~linkedin-post-search
   $0.052   2 runs   202 rows  scrapegeist~instagram-profile-posts-scraper
   $0.016   2 runs     6 rows  apify~instagram-profile-scraper
   $0.004   1 runs    10 rows  apidojo~tweet-scraper
  run 2026-11-05 17:51  API       SUCCEEDED  101 rows  $0.025  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 17:51  API       SUCCEEDED    1 rows  $0.003  apify~instagram-profile-scraper
  run 2026-11-05 16:53  API       SUCCEEDED  101 rows  $0.026  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 16:22  API       SUCCEEDED    5 rows  $0.013  apify~instagram-profile-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  250 rows  $0.500  harvestapi~linkedin-profile-posts
  run 2026-11-04 16:38  API       SUCCEEDED   10 rows  $0.004  apidojo~tweet-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  200 rows  $0.400  harvestapi~linkedin-post-search
wrote  data/apify-spend.md
```

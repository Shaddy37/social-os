# brain log, 2026-11-08 10:29 UTC (push)

## scrape:facebook-groups:study:8
```
plan  apify~facebook-groups-scraper on 4 groups target(s), 32 posts. About $0.161
cap   this run can cost at most $0.25. Month so far $1.49 of $2
wait  apify~facebook-groups-scraper RUNNING 5s   wait  apify~facebook-groups-scraper RUNNING 10s   wait  apify~facebook-groups-scraper SUCCEEDED 16s   
cost  about $0.146 for 31 items. Month about $1.63 of $2
saved 31 items → data/raw/2026-11-08-facebook-groups.json
next  scrape:facebook-report:study
```

## scrape:facebook-pages:study:10
```
plan  apify~facebook-posts-scraper on 2 pages target(s), 20 posts. About $0.101
cap   this run can cost at most $0.25. Month so far $1.49 of $2
wait  apify~facebook-posts-scraper RUNNING 5s   wait  apify~facebook-posts-scraper RUNNING 10s   wait  apify~facebook-posts-scraper SUCCEEDED 16s   
cost  about $0.096 for 20 items. Month about $1.58 of $2
saved 20 items → data/raw/2026-11-08-facebook-pages.json
next  scrape:facebook-report:study
```

## scrape:facebook-report:study
```
report 87 posts → data/study-facebook.md + data/study-facebook.json. Top author: Kanji Low AI
```

## spend
```
month  $1.63 used (2026-11-04 to 2026-12-03), plan FREE. OS budget $2, left $0.37
   $0.500   1 runs   250 rows  harvestapi~linkedin-profile-posts
   $0.400   1 runs   200 rows  harvestapi~linkedin-post-search
   $0.257   2 runs    51 rows  apify~facebook-groups-scraper
   $0.247   2 runs    46 rows  apify~facebook-posts-scraper
   $0.241   1 runs    40 rows  apify~facebook-search-scraper
   $0.053   2 runs   202 rows  scrapegeist~instagram-profile-posts-scraper
   $0.019   1 runs     7 rows  apify~instagram-scraper
   $0.016   2 runs     6 rows  apify~instagram-profile-scraper
  run 2026-11-08 15:29  API       SUCCEEDED   16 rows  $0.096  apify~facebook-posts-scraper
  run 2026-11-08 15:29  API       SUCCEEDED   31 rows  $0.156  apify~facebook-groups-scraper
  run 2026-11-08 15:24  API       SUCCEEDED   20 rows  $0.101  apify~facebook-groups-scraper
  run 2026-11-08 15:23  API       SUCCEEDED   30 rows  $0.151  apify~facebook-posts-scraper
  run 2026-11-08 15:23  API       SUCCEEDED   40 rows  $0.241  apify~facebook-search-scraper
  run 2026-11-05 23:45  API       SUCCEEDED    7 rows  $0.019  apify~instagram-scraper
  run 2026-11-05 17:51  API       SUCCEEDED  101 rows  $0.026  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 17:51  API       SUCCEEDED    1 rows  $0.003  apify~instagram-profile-scraper
  run 2026-11-05 16:53  API       SUCCEEDED  101 rows  $0.026  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 16:22  API       SUCCEEDED    5 rows  $0.013  apify~instagram-profile-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  250 rows  $0.500  harvestapi~linkedin-profile-posts
  run 2026-11-04 16:38  API       SUCCEEDED   10 rows  $0.004  apidojo~tweet-scraper
wrote  data/apify-spend.md
```

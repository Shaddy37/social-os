# brain log, 2026-11-08 10:23 UTC (push)

## spend
```
month  $0.99 used (2026-11-04 to 2026-12-03), plan FREE. OS budget $2, left $1.01
   $0.500   1 runs   250 rows  harvestapi~linkedin-profile-posts
   $0.400   1 runs   200 rows  harvestapi~linkedin-post-search
   $0.053   2 runs   202 rows  scrapegeist~instagram-profile-posts-scraper
   $0.019   1 runs     7 rows  apify~instagram-scraper
   $0.016   2 runs     6 rows  apify~instagram-profile-scraper
   $0.004   1 runs    10 rows  apidojo~tweet-scraper
  run 2026-11-05 23:45  API       SUCCEEDED    7 rows  $0.019  apify~instagram-scraper
  run 2026-11-05 17:51  API       SUCCEEDED  101 rows  $0.026  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 17:51  API       SUCCEEDED    1 rows  $0.003  apify~instagram-profile-scraper
  run 2026-11-05 16:53  API       SUCCEEDED  101 rows  $0.026  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 16:22  API       SUCCEEDED    5 rows  $0.013  apify~instagram-profile-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  250 rows  $0.500  harvestapi~linkedin-profile-posts
  run 2026-11-04 16:38  API       SUCCEEDED   10 rows  $0.004  apidojo~tweet-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  200 rows  $0.400  harvestapi~linkedin-post-search
wrote  data/apify-spend.md
```

## scrape:facebook-search:study:40
```
plan  apify~facebook-search-scraper on 5 search target(s), 40 posts. About $0.241
cap   this run can cost at most $0.25. Month so far $0.99 of $2
wait  apify~facebook-search-scraper RUNNING 5s   wait  apify~facebook-search-scraper RUNNING 10s   wait  apify~facebook-search-scraper SUCCEEDED 16s   
cost  about $0.241 for 40 items. Month about $1.23 of $2
saved 40 items → data/raw/2026-11-08-facebook-search.json
next  scrape:facebook-report:study
```

## scrape:facebook-pages:study:15
```
plan  apify~facebook-posts-scraper on 2 pages target(s), 30 posts. About $0.151
cap   this run can cost at most $0.25. Month so far $0.99 of $2
wait  apify~facebook-posts-scraper RUNNING 5s   wait  apify~facebook-posts-scraper RUNNING 10s   wait  apify~facebook-posts-scraper SUCCEEDED 16s   
cost  about $0.121 for 30 items. Month about $1.11 of $2
saved 30 items → data/raw/2026-11-08-facebook-pages.json
next  scrape:facebook-report:study
```

## scrape:facebook-groups:study:20
```
plan  apify~facebook-groups-scraper on 1 groups target(s), 20 posts. About $0.101
cap   this run can cost at most $0.25. Month so far $1.26 of $2
wait  apify~facebook-groups-scraper RUNNING 5s   wait  apify~facebook-groups-scraper RUNNING 10s   wait  apify~facebook-groups-scraper RUNNING 16s   wait  apify~facebook-groups-scraper SUCCEEDED 21s   
cost  about $0.101 for 20 items. Month about $1.37 of $2
saved 20 items → data/raw/2026-11-08-facebook-groups.json
next  scrape:facebook-report:study
```

## scrape:facebook-report:study
```
report 90 posts → data/study-facebook.md + data/study-facebook.json. Top author: Galactic AI Explorers
```

## spend
```
month  $1.39 used (2026-11-04 to 2026-12-03), plan FREE. OS budget $2, left $0.61
   $0.500   1 runs   250 rows  harvestapi~linkedin-profile-posts
   $0.400   1 runs   200 rows  harvestapi~linkedin-post-search
   $0.241   1 runs    40 rows  apify~facebook-search-scraper
   $0.151   1 runs    30 rows  apify~facebook-posts-scraper
   $0.101   1 runs    20 rows  apify~facebook-groups-scraper
   $0.053   2 runs   202 rows  scrapegeist~instagram-profile-posts-scraper
   $0.019   1 runs     7 rows  apify~instagram-scraper
   $0.016   2 runs     6 rows  apify~instagram-profile-scraper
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
  run 2026-11-04 16:38  API       SUCCEEDED  200 rows  $0.400  harvestapi~linkedin-post-search
wrote  data/apify-spend.md
```

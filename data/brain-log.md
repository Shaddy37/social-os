# brain log, 2026-11-05 11:53 UTC (push)

## history:iampascio:100
```
plan  scrapegeist~instagram-profile-posts-scraper on 1 instagram-history target(s), 100 posts each (the 12 newest ride along with the profile). About $0.027
cap   this run can cost at most $0.25. Month so far $0.92 of $2
wait  scrapegeist~instagram-profile-posts-scraper RUNNING 5s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 10s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 16s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 21s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 26s   wait  scrapegeist~instagram-profile-posts-scraper RUNNING 31s   wait  scrapegeist~instagram-profile-posts-scraper SUCCEEDED 36s   
cost  about $0.025 for 101 items. Month about $0.94 of $2
saved 101 items → data/raw/2026-11-05-instagram-history-study.json
next  node scripts/history.mjs, then python3 scripts/sheets.py <handle>
```

## history-study
```
studied @iampascio: 100 posts, 2026-07-25 to 2026-11-04, 6.8 a week. 47% images, 53% carousels, 0% reels. Asks: STANLEY, QUESTS, SPONSOR, AGI, LAZY
wrote data/study-instagram-history.md + .json
next  python3 scripts/sheets.py <handle> (draws every post's image, numbered)
```

## sheets:iampascio
```
drew  @iampascio: 100 posts on 9 sheets (100 images, 0 missing) → instagram/study/iampascio/
```

## spend
```
month  $0.94 used (2026-11-04 to 2026-12-03), plan FREE. OS budget $2, left $1.06
   $0.500   1 runs   250 rows  harvestapi~linkedin-profile-posts
   $0.400   1 runs   200 rows  harvestapi~linkedin-post-search
   $0.026   1 runs   101 rows  scrapegeist~instagram-profile-posts-scraper
   $0.013   1 runs     5 rows  apify~instagram-profile-scraper
   $0.004   1 runs    10 rows  apidojo~tweet-scraper
  run 2026-11-05 16:53  API       SUCCEEDED  101 rows  $0.026  scrapegeist~instagram-profile-posts-scraper
  run 2026-11-05 16:22  API       SUCCEEDED    5 rows  $0.013  apify~instagram-profile-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  250 rows  $0.500  harvestapi~linkedin-profile-posts
  run 2026-11-04 16:38  API       SUCCEEDED   10 rows  $0.004  apidojo~tweet-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  200 rows  $0.400  harvestapi~linkedin-post-search
wrote  data/apify-spend.md
```

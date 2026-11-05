# brain log, 2026-11-05 11:22 UTC (push)

## scrape:instagram:study
```
plan  apify~instagram-profile-scraper on 5 instagram target(s), 12 newest posts each. About $0.013
cap   this run can cost at most $0.25. Month so far $0.90 of $2
wait  apify~instagram-profile-scraper RUNNING 5s   wait  apify~instagram-profile-scraper RUNNING 11s   wait  apify~instagram-profile-scraper RUNNING 16s   wait  apify~instagram-profile-scraper SUCCEEDED 21s   
cost  about $0.008 for 5 items. Month about $0.91 of $2
saved 5 items → data/raw/2026-11-05-instagram-study.json
next  npm run study -- instagram
```

## study:instagram
```
studied 60 Instagram posts from 5 creator(s)
  Formats: 63% single images, 18% carousels, 18% reels. Best median lift: single images (1.4x their normal).
  Carousels: median 6 slides.
  Size: 73% 4:5 portrait, 18% 9:16 tall, 7% 1:1 square.
  Caption: median 197 characters, 24 words, 3 lines. First line (the hook) median 59 characters.
  Hashtags: median 5 a post. Most used: #digitalmarketing (11), #metaads (9), #performancemarketing (9), #facebookads (7), #instagramads (6), #chatgpt (5), #aitools (4), #techmeme (4).
  Emoji: median 1 a post.
  Calls to action: follow 23%, save 20%, comment WORD 10%, share 8%, comment / tell me 5%, DM 2%. Ends with a question: 13%.
  Rhythm: median 7 posts a week a creator. Busiest: Wed, Mon, Tue, around 16:00, 19:00, 20:00 Pakistan time.
wrote  data/study-instagram.md + .json
```

## spend
```
month  $0.90 used (2026-11-04 to 2026-12-03), plan FREE. OS budget $2, left $1.10
   $0.500   1 runs   250 rows  harvestapi~linkedin-profile-posts
   $0.400   1 runs   200 rows  harvestapi~linkedin-post-search
   $0.008   1 runs     3 rows  apify~instagram-profile-scraper
   $0.004   1 runs    10 rows  apidojo~tweet-scraper
  run 2026-11-05 16:22  API       SUCCEEDED    3 rows  $0.008  apify~instagram-profile-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  250 rows  $0.500  harvestapi~linkedin-profile-posts
  run 2026-11-04 16:38  API       SUCCEEDED   10 rows  $0.004  apidojo~tweet-scraper
  run 2026-11-04 16:38  API       SUCCEEDED  200 rows  $0.400  harvestapi~linkedin-post-search
wrote  data/apify-spend.md
```

# brain log, 2026-11-12 17:40 UTC (push)

## scrape:linkedin:me:15
```
FAILED
plan  harvestapi~linkedin-profile-posts on 1 linkedin target(s), 15 posts each. About $0.030
FAIL  budget guard: could not read this month's Apify spend, so no run. Apify said 401 on /users/me/limits: {
  "error": {
    "type": "user-or-token-not-found",
    "message": "User was not found or authentication token is not valid"
  }
}
```

## scrape:x:me:40
```
FAILED
plan  apidojo~tweet-scraper on 1 x target(s), 40 posts in total. About $0.016
FAIL  budget guard: could not read this month's Apify spend, so no run. Apify said 401 on /users/me/limits: {
  "error": {
    "type": "user-or-token-not-found",
    "message": "User was not found or authentication token is not valid"
  }
}
```

## scrape:instagram:me
```
FAILED
plan  apify~instagram-profile-scraper on 1 instagram target(s), 12 newest posts each. About $0.003
FAIL  budget guard: could not read this month's Apify spend, so no run. Apify said 401 on /users/me/limits: {
  "error": {
    "type": "user-or-token-not-found",
    "message": "User was not found or authentication token is not valid"
  }
}
```

## study-me:linkedin
```
studied 250 LinkedIn posts from 1 creator(s)
  Formats: 72% single images, 17% carousels, 4% videos, 3% multi-image posts, 2% text posts, 1% articles. Best median lift: carousels (2.1x their normal).
  Carousels: median 9 slides.
  Caption: median 1,846 characters, 293 words, 23 lines. First line (the hook) median 65 characters.
  Hashtags: median 5 a post. Most used: #aiautomation (115), #claudecode (85), #aifloxium (77), #agenticai (48), #buildwithai (46), #n8n (44), #ai (25), #automation (25).
  Emoji: median 0 a post.
  Calls to action: save 26%, P.S. 22%, comment / tell me 20%, comment WORD 17%, follow 11%, repost 7%, share 5%, DM 4%. Ends with a question: 54%.
  Rhythm: median 4 posts a week a creator. Busiest: Thu, Tue, Wed, around 11:00, 12:00, 13:00 Pakistan time.
wrote  data/me/study-linkedin.md + .json
```

## study-me:x
```
FAILED
FAIL  none is missing or broken
```

## study-me:instagram
```
studied 12 Instagram posts from 1 creator(s)
  Formats: 83% single images, 17% reels. Best median lift: single images (0x their normal).
  Size: 92% 4:5 portrait, 8% 9:16 tall.
  Caption: median 1,052 characters, 154 words, 15 lines. First line (the hook) median 60 characters.
  Hashtags: median 5 a post. Most used: #buildinpublic (5), #claudecode (3), #softwareengineering (3), #solopreneur (3), #artificialintelligence (3), #claudeai (2), #anthropic (2), #webdev (2).
  Emoji: median 1 a post.
  Calls to action: save 67%, comment WORD 33%, comment / tell me 33%, follow 25%. Ends with a question: 17%.
  Rhythm: median 2 posts a week a creator. Busiest: Thu, Tue, Sun, around 10:00, 12:00, 18:00 Pakistan time.
wrote  data/me/study-instagram.md + .json
```

## spend
```
FAILED
FAIL  Apify said 401 on /users/me/limits: {
  "error": {
    "type": "user-or-token-not-found",
    "message": "User was not found or authentication token is not valid"
  }
}
```

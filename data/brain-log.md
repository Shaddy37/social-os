# brain log, 2026-11-04 11:38 UTC (push)

## trends-social
```
wait  apidojo~tweet-scraper SUCCEEDED 5s   
LIVE  365 items → 30 topics in your lane
  hackernews 77
  github-new-repos 50
  tool-releases 12
  reddit skipped (HTTP 403)
  news 101
  watchlist 0
  linkedin-search 200
  x-search 3

TOP 5
  T1   35.1  XiaoyeCodes/code-animation-prompts: 341 种代码动画风格提示词、196 张参考静帧与离线挑选器，封装为 Claude Co  (1h, hn+github+linkedin+news)
  T2   25.4  AI Can Write More of the Code. We Still Have to Engineer the System  (<1h, x+hn+linkedin+news)
  T3     16  Excited to release our new Cheminformatics skills for Google Antigravity!  (<1h, linkedin+news)
  T4   15.8  Friday was my last day at Anthropic. Two years ago, when Claude Code was a small  (13h, x+linkedin)
  T5   12.7  Goldman Sachs just ended their vibe coding experiment.  (16h, linkedin+news)

wrote data/trends.md + data/trends.json
next  /idea  (it picks from these, never from memory)
```

## scrape:linkedin:me:250
```
run   harvestapi~linkedin-profile-posts on 1 linkedin target(s)
wait  harvestapi~linkedin-profile-posts RUNNING 5s   wait  harvestapi~linkedin-profile-posts RUNNING 10s   wait  harvestapi~linkedin-profile-posts RUNNING 15s   wait  harvestapi~linkedin-profile-posts RUNNING 20s   wait  harvestapi~linkedin-profile-posts SUCCEEDED 25s   
saved 250 items → data/raw/2026-11-04-linkedin-me.json
next  npm run rank
```

## rank
```
ranked 301 posts from 2 authors
wrote  data/winners.md, data/posts.json, data/corpus/*.md
next   /idea reads data/winners.md
```

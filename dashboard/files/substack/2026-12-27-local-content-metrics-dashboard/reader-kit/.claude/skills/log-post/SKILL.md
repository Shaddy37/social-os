---
name: log-post
description: Append a published post or update 48-hour metrics in data/posts.json and regenerate the weekly retro summary.
---

# /log-post Workflow
1. Read `data/posts.json` and check for duplicate IDs or identical titles.
2. Add or update the target entry with `date`, `platform`, `title`, `hookPattern`, `visualType`, `metrics` (`impressions`, `saves`, `comments`, `subscribers`), and a 1-sentence `lesson`.
3. Write valid formatted JSON back to `data/posts.json`.
4. Run `node scripts/weekly-report.mjs` and report the top-performing hook pattern and visual format to the user.

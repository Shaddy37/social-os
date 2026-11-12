# X lane (@ShadabLoveAi): 3 posts a day (started Nov 12, 2026)

Owner's words (Nov 10): "gave a meme version without tweeter card style to post on x means simple image like why would i post tweeter card on tweeter". Nov 12: the 3 X posts were made after the reels ("move to x").

## The daily 3
1. **The LinkedIn post, rewritten for X** (DISTRIBUTION.md: LinkedIn goes to X as one of the 3). Same hook, shorter body, same visual (GIF or PNG).
2. **Reel 1** as a native video post (upload the MP4, never a link).
3. **Reel 2** as a native video post, or a meme (plain image, `facebook/library/x/`).
Default slots (Asia/Karachi): 19:00, 21:00, 23:00, or the free slots of the day. Space the two reel posts at least 2 hours apart.

## Rules
- Main post under 280 characters (count a link as 23, an emoji as 2). Hook in line 1: direct challenge or contrarian (HOOKS #1). Short lines, `→` for lists.
- **No links in the main post.** Links, install commands and sources go in replies posted right after the main post.
- The honest catch goes in the post or the first reply (5 agents on Opus, 98.3% only on original files).
- Last reply of the day can point to the Substack (month-1 focus): `https://shadabdoai.substack.com`.
- Media: plain image, GIF or native video. **Never an X-style tweet card on X.**
- Credit the maker by name (and their real handle when known). Never claim he built someone else's tool.
- Banned words and no dashes, same as every lane (brand/rules.json).

## Files
Every day: one `X-posts-<date>.txt` (UTF-8 BOM, CRLF, blank lines as ⠀) with MAIN POST + REPLY 1..n per post, the time and the media file. Gold: Nov 12 pack (certificates, rea-video, Claude SEO). Add each post to the dashboard: `node dashboard/add.mjs --type x --title "..." --made <date> --note "21:00 · reel 46"`.

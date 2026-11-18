# X lane (@ShadabLoveAi): 3 posts a day (started Nov 12, 2026)

Owner's words (Nov 10): "gave a meme version without tweeter card style to post on x means simple image like why would i post tweeter card on tweeter". Nov 17: "i am not posting reels to the x anymore".

## The daily 3 (from Nov 17: NO reels on X)
1. **The LinkedIn post, rewritten for X** (DISTRIBUTION.md: LinkedIn goes to X as one of the 3). Same hook, shorter body, same visual (GIF or PNG).
2. **The IG singles** of the day, same image, an X caption (owner, Nov 17: "the same ig single images i will post that to x too").
3. If a slot is still free: a meme (plain image, `facebook/library/x/`), a carousel's strongest slide, or a short take on big AI news.
Default slots (Asia/Karachi): 19:00, 21:00, 23:00, or the free slots of the day.

## X Radar (Nov 17)
News and new-model posts come from the dashboard's X Radar (`/assets/radar.html`): it finds what is breaking, pings you, and drafts posts under 280 characters. Posting one there logs it on the board.

## Rules
- Main post under 280 characters (count a link as 23, an emoji as 2). Hook in line 1: 8 to 10 words with a number (HOOKS #1). Short lines, `→` for lists.
- **No links in the main post.** Links, install commands and sources go in replies posted right after the main post.
- The honest catch goes in the post or the first reply.
- Last reply of the day can point to the Substack (month-1 focus): `https://shadabdoai.substack.com`.
- Media: plain image or GIF. **Never an X-style tweet card on X. No reels.**
- Credit the maker by name (and their real handle when known). Never claim he built someone else's tool.
- Banned words and no dashes, same as every lane (brand/rules.json).

## Files
Every day: one `X-posts-<date>.txt` (UTF-8 BOM, CRLF, blank lines as ⠀) with MAIN POST + REPLY 1..n per post, the time and the media file. On the board, an X post is an `x` tab on its source piece (LinkedIn, single) or its own piece: `node dashboard/add.mjs --type x --title "..." --made <date> --note "21:00"`.

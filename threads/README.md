# Threads lane (@shadabdoai on Threads, by Meta): 3 posts a day (started Nov 26, 2026)

Owner's words (Nov 25): "i want same thing for thread app ... be ready for threa os too like we have for other platform".

Threads uses the Instagram account, so the handle is **@shadabdoai** (the IG handle). The @shadabdoai watermark on IG images is correct here too.

## Why Threads is its own lane (not an X copy)
Facts checked Nov 25, 2026 (sources at the bottom):
- A post holds **500 characters**. A **text attachment** holds up to **10,000 characters** with formatting and **1 link**.
- **One topic tag per post** (1 to 50 chars, no #). Topics with a Community show a badge on the tag, so the right tag drops the post into that Community.
- Meta: **replies are almost half of all views** on Threads. Ranking predicts likes, replies, profile taps, time spent and scroll-past, and reads replies from the last hour and last 6 hours. Translation: the first hour after posting decides the post.
- Most distribution happens **within a few hours**, so timely beats evergreen (head of Threads, Oct 2024).
- Extras worth using: carousels (photos), GIFs, polls, spoilers, **ghost posts** (text only, auto-archive after 24 hours).

## The daily 3 (+ replies)
1. **Native take** (text only, the conversation starter). Under 300 chars. A specific question, a hot take, a "which one do you use" roll call or a tiny receipt. Ends on one concrete ask Shadab can answer in the replies. This is the one Threads rewards most.
2. **IG single or carousel, reposted natively.** Same image (or up to 10 carousel stills), a Threads caption, its own tag. Upload the file, never the IG "share to Threads" button (the caption needs rewriting anyway).
3. **The LinkedIn post, compressed.** Same hook, MAIN POST under 500, the meat in CHAIN 2 and 3 (max 3 parts), or the full LinkedIn text as the ATTACHMENT. On a slow day: a meme from `facebook/library/x/` or a take on AI news under 48 hours old.
- **Plus 10 replies a day** on bigger AI/dev accounts (Claude, OpenAI, Cursor, Vercel, indie hackers). A real opinion or a useful detail, never "great post". These grow the account as much as his own posts.
- Optional: 1 **ghost post** a week for an unfiltered take that should not live forever.

Default slots (Asia/Karachi, global audience): **13:00** (UK/EU morning), **18:00** (US East 08:00), **22:00** (US East 12:00). Block 30 minutes after each to answer replies: every answer is a reply to a reply, the signal the ranker reads in the first hour.

## Rules
- MAIN POST: hook in line 1, under 100 chars, a number or a named tool. Short lines, `→` for lists. Aim under 300 chars; 500 is the hard cap for every MAIN, CHAIN and REPLY.
- **Exactly 1 topic tag** in the header (`tag: Vibe Coding`). Never hashtags in the text. Pick from `threads/TOPICS.md`; before posting check the tag shows a Community badge.
- **No links in MAIN POST or CHAIN.** Links go in REPLY 1 or the ATTACHMENT (an attachment holds 1 link).
- One ask per post. A specific ask ("which agent do you open first?") is fine; "What do you think?" stays banned.
- Last REPLY of the day can point to the Substack: `https://shadabdoai.substack.com`.
- Credit the maker by name and real handle. Never claim he built someone else's tool. Every number has a source (brand/rules.json, AGENTS laws).
- Teach, no pitch (option C). Banned words, phrases, claims, dashes and local words: same as every lane.
- Reels: NOT by default (Threads is text-first). Only when Shadab says so, uploaded natively.

## Files
Every day: one `threads/THREADS-posts-<date>.txt` (UTF-8, blank lines as ⠀). Block format:

```
===== THREADS POST 1 · 13:00 PKT · tag: Vibe Coding · media: none =====
MAIN POST
...
CHAIN 2            (optional, a self-reply that continues the post, max 3 CHAIN parts)
...
REPLY 1            (optional, links, sources, the honest catch)
...
ATTACHMENT         (optional, up to 10,000 chars, 1 link)
...
```

Then `npm run threads:check -- threads/THREADS-posts-<date>.txt` until PASS. Validator self-test: `npm run threads:selftest`.

Board: `node dashboard/add.mjs --type threads --platforms threads --title "..." --made <date> --note "18:00"`. A repost of a LinkedIn or IG piece gets a `threads` tab on that piece instead.

Learning: anything Shadab says goes in `threads/LEARNED.md` the same day (date, his words, the rule, where it lives). 48 hours after posting, numbers (views, replies, reposts, follows) go in `threads/RESULTS.csv`.

## Sources (checked Nov 25, 2026)
- Meta for Developers, "What's new in the Threads API" (Apr 14, 2026): text attachments 10,000 chars, ghost posts, spoilers, GIFs.
- Threads API docs via postnext.io (Oct 29, 2026): 500 chars per post, 1 topic tag of 1 to 50 chars, up to 5 links per post.
- Meta, "Find your community with new Threads insights" (Oct 21, 2024): replies are almost half of views.
- Meta Transparency Center, Threads Feed AI system card: predicted actions, 1 hour and 6 hour reply signals.
- Business Insider (Oct 15, 2024), Emily Dalton Smith: most distribution happens within a few hours.
- Digital Trends (Jun 17, 2026): Communities out of beta, 500 million monthly users.

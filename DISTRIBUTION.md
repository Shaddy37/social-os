# DISTRIBUTION.md: make one, ship everywhere (Shadab, Nov 9; updated Nov 12; Threads added Nov 25)

Every agent reads this after making ANY piece. A piece is not done until every version below exists and is on the dashboard.

## 1. Routing
| made for | also goes to | files to make next to it |
|---|---|---|
| Instagram reel | YouTube Shorts, TikTok, Facebook profile, Pinterest, X (one of the 3 daily X posts) | caption.txt, youtube.txt (TITLE + DESCRIPTION + AI label), tiktok.txt, pinterest.txt (TITLE, DESCRIPTION, LINK, BOARD), facebook-profile.txt (links in the first comment), alt.txt |
| Instagram carousel | TikTok (photo mode), Pinterest, Threads (stills as a carousel) | caption.txt, tiktok.txt, pinterest.txt, threads.txt, alt.txt |
| Instagram single | Facebook, Pinterest, Threads | caption.txt, facebook.txt, pinterest.txt, threads.txt, alt.txt |
| LinkedIn post | Facebook profile (PNG), Substack Note, Pinterest, X (one of the 3), Threads (one of the 3) | linkedin.txt, facebook.txt, substack-note.txt, pinterest.txt, x.txt, threads.txt |
| Facebook-system post (facebook/) | nothing else | facebook.txt only (3 caption versions for groups) |
| X post | nothing else | `x/README.md` |
| Threads native take | nothing else | `threads/README.md` |
| Substack article (only when Shadab asks) | a Substack Note teaser | the SHIPPING.md kit |

Pinterest gets everything except Facebook-system posts and Threads native takes. LINK: the tool's own page or https://aifloxium.online. Boards: AI Tools for Developers, AI Explained, AI Coding Memes, AI Tools for Builders.

## 2. The dashboard + the board
- **The dashboard is the board** (Nov 12, Shadab: "the dashbaord built me one and push all things to os"). `npm run dashboard`, then http://localhost:4321. Every finished piece goes in with `node dashboard/add.mjs` (see `dashboard/README.md`). Shadab clicks each platform: ready, scheduled, posted. Never mark anything posted yourself.
- Keep the ClickUp doc "Reels tracker: Instagram, YouTube, TikTok" (section "Distribution board") in sync until Shadab says the dashboard replaces it: number, name, format, length, AI label, MP4/image link, one checkbox per platform, YouTube title.
- Default slots (Asia/Karachi): 11:00, 14:00, 17:00, 20:00, 23:00. Never two reels of the same format back to back. Instagram first, the other platforms within the hour.
- Brain reminds him until every box is ticked.

## 3. Reel rules
- **Watermark is always @shadabdoai.** Never aifloxium.online on a video.
- **Every video gets its own CTA**, written for its topic, spoken AND in every caption. BANNED: "Follow for one AI tool update a day" and any follow-for-daily line. Check the last 10 CTAs on the board first. Nov 12 CTAs (used): "Send this to the friend who still pays an agency for SEO." / "Send this to the friend who keeps asking... is this AI?"
- **Real-world assets, at least 2 to 3 per info reel**, each from the source itself (repo card, README result, docs line, the project's own demo), labeled honestly.
- Style: Cream Cut by default (`instagram/reels/STYLES.md`).

## 4. Per-platform notes
- YouTube Shorts: title under 100 characters, keywords first. AI label ON for voiceover reels, OFF for text memes.
- TikTok: short caption, 3 to 5 hashtags, AI-generated toggle same rule as YouTube.
- Pinterest: title under 100 characters, description under 500, ends with a save line, never a follow line.
- Facebook profile: links in the first comment, not in the post.
- X: `x/README.md` (links only in replies, native video, never a tweet card).
- Threads: `threads/README.md` (500 chars, exactly 1 topic tag, no hashtags, links only in replies or the text attachment, no reels unless Shadab asks). Rewrite the caption for Threads; never the IG share button.
- Upload the original MP4, never one saved back from Instagram.

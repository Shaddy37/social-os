# GROWTH.md: how posts get reach in 2026 (LinkedIn + X)

Read this with `brand/WINNERS.md` before /idea and before Shadab posts. Each rule says how strong its evidence is:
**official** (the platform said it), **study** (a large dataset), **his data** (his own export), **practice** (creators
say it, not proven). Do not upgrade a practice rule into a fact.

## LinkedIn

| rule | strength |
|---|---|
| The feed reads the post's meaning and the member's profile and history (LinkedIn's March 2026 feed architecture). Stay in one lane so the system knows who to show him to: AI building with Claude Code and agents. | official |
| Long reading time helps, a quick skip hurts (LinkedIn engineering on dwell time). The first screen must pay off on its own. | official |
| Pods, automated comments and engagement swaps can get reach limited or the account restricted (LinkedIn policy, March 2026). Never. | official |
| 4 to 5 posts a week beat daily posting. AuthoredUp's 3M-post personal-profile study found the best median engagement at 4 to 5 a week and a drop at 8 or more. | study |
| Native documents (carousels) and images do well for personal profiles; studies disagree on links and video. Test, do not assume. | study |
| Ending with a real question: in all 15 of his best posts, 11 of his 15 weakest. | his data |
| Comment-a-word gates: in 0 of his best 15, 5 of his weakest 15. Only use one for a real file, and send it fast. | his data |
| Monday posts: median 8,737 impressions vs about 2,000 to 2,600 other days (March skews it, keep testing). | his data |
| His readers: about 25% Pakistan (Lahore 11%), most viewers in India, then the US and UK. Mostly founders and software engineers. | his data |
| The first 60 to 90 minutes matter most. | practice |
| 0 to 3 hashtags. No mass tagging: tag 0 to 2 people only when the post is about their work. | practice |

## X

| rule | strength |
|---|---|
| The open-sourced 2026 ranker (Thunder for people you follow, Phoenix for everyone else, a Grok-based transformer) predicts replies, reposts, shares, clicks, follows, dwell and video watches. Negative feedback (mute, "not interested") subtracts. | official |
| It spreads the same author out, so 1 strong post beats 5 quick ones. | official |
| Replies are the growth engine for small accounts: 8 to 12 real replies a day on fresh posts by bigger accounts in his lane. | practice |
| Links: large studies say link posts reach less; the open ranker also scores link clicks. Keep 4 of 5 posts link-free, test the 5th. | study, contested |
| Premium may lift replies. Test it for 14 days before paying for it as a fix. | practice |

## The daily routine (Shadab does this, it takes 30 minutes)

1. **Before posting (10 min):** leave 5 to 8 real comments on fresh posts by creators and builders in his lane
   (data/watchlist.json). A real comment adds a fact or a question, never "great post".
2. **Post** in the slot `npm run today` gives (2 windows tested for 2 weeks: 9 to 11 AM Pakistan time for South Asia,
   6 to 8 PM Pakistan time for the UK and US East Coast).
3. **First 90 minutes:** reply to every real comment with a specific follow-up. Post C1 (the link) right away and C2
   (the repost ask) at about 45 minutes.
4. **Do not** edit the hook, delete or repost a weak post. Fix facts only.
5. **X:** 1 strong native post, then 8 to 12 real replies.

## Cadence

- LinkedIn: 5 posts a week (Monday to Friday). Weekends: comment only.
- X: daily. The LinkedIn post becomes the X post, rewritten under 250 characters.

## Recovery plan (from 4 Nov 2026)

1. Days 1 to 7: only W1 to W4 topics from WINNERS.md, 70% Claude Code and agents. No self-focused or meta-LinkedIn posts.
2. Measure every post at 2 hours, 24 hours and 48 hours with `/result`. Judge by the median of the last 5, never by
   one post, and never against March.
3. Days 8 to 30: turn the 2 best topics into 3-part series with a new example each time.
4. If posts stay under 200 impressions after 10 clean posts, check the account for restrictions and contact LinkedIn
   support before changing anything else.

Sources: LinkedIn Engineering blog (feed architecture, March 2026; dwell time, 2024), LinkedIn Professional Community
Policies (March 2026), AuthoredUp personal-profile study (3M posts), X's open-sourced ranking (January 2026).

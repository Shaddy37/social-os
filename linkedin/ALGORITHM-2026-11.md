# LinkedIn in Nov 2026: how it works and how we escape the 100-impression trap

Written Nov 15, 2026. Only 2026 sources. The always-on short version is `.agent/rules/02-linkedin-2026.md`.

## The verdict in 5 lines

1. There is no 100-impression wall and no shadowban switch. LinkedIn shows a new post to a slice of your network, then decides whether to recommend it to strangers.
2. The stranger path now needs two things: the post must be clearly about one professional topic (LLM reads the text, matches it to profiles), and at least ONE person outside your network must like, comment or share it. That is in LinkedIn's own engineering post (Nov 9, 2026, verified).
3. Generic AI-sounding posts are being cut. LinkedIn says views of content classified as AI slop fell 40% and 1M+ members used the "Seems like AI slop" button (Sep 15, 2026, verified). Same-author data: AI-sounding posts get 21% less engagement (Ligo, 134,522 posts, verified).
4. Our own data says the drop is topic drift + generic hooks + links in the body + evening posting, not the image format.
5. Fix = one pillar (Claude Code + agents from my own builds), story-first posts, one ask, a fixed midday slot, and real comments on other people's posts every day.

## 1. How the feed works now (official, 2026)

- Retrieval: since March 2026 LinkedIn uses LLM embeddings to find candidate posts by meaning, not hashtags. It reads post text, titles, video transcripts and author metadata like country. [LinkedIn Engineering, Mar 12](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed)
- Ranking: a sequential model reads each viewer's last ~1,000 impressions and what they did on them, and predicts click, skip, long dwell, like, comment, share. Skips count against you. Weights differ per viewer. [Feed SR paper, Feb 2026](https://arxiv.org/html/2602.12354v1), [Tim Jurka interview, Aug 18](https://softwareengineeringdaily.com/wp-content/uploads/2026/08/SED1949-LinkedIn.txt)
- Hidden signals: reading time, saves and private sends can push a post even with few likes (LinkedIn staff, Mar 18). Analytics now show saves and sends.
- Strangers: "Unconnected Content" is a formal path. Profile Relevance matches post text to viewers' headline, skills, work history and education. A post needs 1 viral action from an unconnected member before this path recommends it. Author country is added to the match, so viewers in your own country are favoured on this path. [Profile Relevance, Nov 9](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin)
- Network still matters: connected content is still over 70% of feed impressions (LinkedIn research, Sep 18). A dead or off-topic network starves the first test.
- Cut on purpose: pods, automated comments, "comment to agree" bait, recycled thought-leadership, unrelated video attached for reach, generic AI content. [Newsroom Mar 12](https://news.linkedin.com/2026/ImprovingTheFeed), [Mar 13](https://news.linkedin.com/2026/authentic-content-and-conversations), [Sep 15](https://news.linkedin.com/2026/how-linkedin-is-tackling-ai-slop)
- If a post gets enough slop reports, a tip shows in its post analytics. Check every post.
- 360Brew is NOT the live algorithm. LinkedIn's VP of Engineering said so on Apr 14, 2026. Ignore posts built on it.
- LinkedIn reps (Mar and Oct 2026): links are not penalised just for being external, approved scheduling does not cut reach, hashtags are not needed for topic matching, profile headline and About should match what you post.

## 2. What the 2026 data says

| Lever | Best 2026 evidence |
|---|---|
| Baseline | Under 1K followers: median 165 impressions, p75 433, p90 1,118 (TheShieldIndex, Mar). 1K to 5K: median 470. |
| Story vs advice | Story posts +38%, story opening +31% vs bold claim, first-hand experience +41%, concrete specifics +19% (Ligo, same author) |
| Topic | AI/tech posts -13% vs the same author's average (Ligo). AI tools posts 72 reactions vs personal 132 (GTM Brigade). "AI" alone does not travel; my own build does. |
| AI tells | Writers dropped "delve" but kept the structures: "Here's why" 1.3% to 9.6%, arrow bullets 0.6% to 12.3% of posts (Ligo). The em dash itself is not punished. |
| Hooks | First line under 40 characters 1.13x, over 140 0.76x. 4 to 7 words 1.11x. Question openers -6% to -17%. |
| Format | Images +36% vs text (Ligo). Portrait images beat square (1,204 vs 831 median impressions, AuthoredUp). Documents only win past 10 pages. GIF / motion infographics are rising (Charlie Hills, Nov). |
| Length | Under 300 characters is weak everywhere. Reach peaks near 150 to 175 words (Shield, LinkedIn AMA); engagement keeps rising with length (Ligo +24% at 2,400+). Split evidence, so we test. |
| Links | The preview card is the penalty (-15%). Typed URL -4%. Link in first comment: no real difference (NBK 0.97). |
| Hashtags | Harmless, not magic. Studies disagree in both directions. 0 to 3. |
| Asks | "What do you think?" endings: +5% comments, -7% total. Keyword triggers: Ligo +22%, Flypost -24% after July. Contested. |
| Tags | Tagging people really involved: +35% (1) to +76% (2 to 3). Under 1K followers: +98%. Never strangers. |
| Cadence | Within 24h of the last post: -10%. Under 6h: 0.80x. 20 to 30h gap: 1.13x. Daily still wins on weekly total. People posting in 75%+ of weeks grew 2.7%/month vs 1.0%. |
| Timing | Weak lever. Sunday +9% (Ligo). Buffer favours weekday 3 to 8 pm local. Our own data: 11:00 to 13:00 PKT best, 19:00 to 21:00 PKT weakest. |
| Replies | Comments arrive early (75% in the first 12 to 24h). Threads with author replies lift reach (AuthoredUp +29%, vendor). |

Caveat: most studies are vendor data and observational. Ligo, NBK, Postiv and Flypost compare posts by the same author, so they are the strongest.

## 3. What top creators do now (2026 posts)

- Charlie Hills: 178 of 215 posts are infographics. Single image 79K avg views vs carousel 42K. Tool named in the first 3 lines = 1.85x. Makes the visual first, writes the caption second, publishes by hand, logs a lesson after every post. Motion infographics are his new thing.
- Ruben Hassid: one topic (Claude), one format (single image, 78.7%), about 2 posts a day. Contrarian hooks like "You're using Claude wrong." Feeds Claude his old posts as a voice file, then edits by hand.
- Muhammad Ayan: Claude drafts, he picks the angle, hook and story. 10 hook variants per post. Exports top 20 posts monthly to find patterns.
- Lara Acosta: one transformation story a week, fixed topic set, 60 min of commenting a day, adds ~100 relevant people to her network a week.
- Jasmin Alic: one post, one topic, one message. Never post and disappear. Turns his best comments into posts.
- Justin Welsh: trailer (lines before "see more"), meat, one CTA. Share useful things from real work.
- Ethan Mollick (Nov 14): AI-slop replies and cliches ("the real question is", "what most people miss") are what readers now mute.

What they all agree on: narrow topic, profile matches the posts, first-hand specifics, one idea per post, a visual, AI for production not judgment, real comments, study your own outliers.

## 4. Diagnosis: why my posts sit at ~100

From `data/me/study-linkedin.json` (250 posts, 431 days, last post Nov 4; impressions and follower count are NOT in the data, so numbers below are likes/comments):

- Median post: 6 likes, 1 comment, 1,846 characters, 5 hashtags.
- All 10 best posts are Claude Code / Anthropic, with a named authority and a concrete number. #1: "The creator of Claude Code just shared how his team trains AI agents at Anthropic" (722 likes).
- Recent posts drifted to SEO, YouTube channel lists, Obsidian, design takes. Those got 0 to 2 likes.
- Recent hooks reuse templates ("Most people...", "Stop...", "99% of..."). With the ✦/↳ caption shape, these now read as the AI pattern LinkedIn and readers are cutting.
- Links in the body on several Aug to Oct posts (GitHub, YouTube, short links).
- Weak posts cluster at 19:00 to 21:00 PKT. Wins at 11:00 to 14:52 PKT.
- Stacked asks: footer Follow/Share/Repost + save CTA + P.S. question + C2 repost sticker.
- Format is NOT the culprit: single image holds every top-10 winner. An off-topic carousel did 0.2x.
- Author country is attached to every post on the stranger path, so global reach depends even more on a network of global AI builders engaging early.

## 5. The 30-day escape plan (daily posting)

Day 0 (Mon Nov 16), 30 minutes:
- Headline + About + Skills say the same thing as the posts: Claude Code, AI agents, shipping apps solo. Featured: best post + Substack.
- Post visibility: Anyone. Verify identity if offered.
- Pull the last 20 posts from the Creator Dashboard: impressions, members reached, out-of-network %, saves, sends, profile viewers, followers gained. That is the baseline.

Every day (about 1h15):
- 20 min before posting: 5 real comments (2+ sentences, adds a number or example) on posts by bigger AI builder creators. This is how strangers find you and give the first outside action.
- 5 to 10 connection requests to relevant builders (AI engineers, dev tool founders, devrel). Relevance over volume.
- Post 12:00 to 13:00 PKT, 20+ hours after the last one.
- 60 min after: reply to every real comment with something new.

Week 1 (Nov 16 to 22): one pillar only, Claude Code + agents from my builds. 7 posts, all build stories with a portrait image or GIF.
Week 2 (Nov 23 to 29): same pillar, format test: 3 images, 2 GIFs, 1 document of 12+ pages, 1 text story of 2,000+ characters.
Week 3 (Nov 30 to Dec 6): take the best topic + format from weeks 1 and 2 and make 3 versions (checklist, worked example with numbers, short video). Never reuse wording.
Week 4 (Dec 7 to 13): one collaboration post with a real person (credit or interview, tag them), one Sunday post, repurpose the winner to Substack.

Score posts on out-of-network %, saves, sends, profile viewers and followers gained. Likes come last.
Day-30 goal: median post 2x my Nov baseline, and 3+ posts past 1,118 impressions (the p90 for under-1K accounts).

## 6. Myths, do not build on them

Fixed test audience size, a 60-minute golden hour, "a comment = 5 likes", universal link penalty, "first comment link always wins", hashtag counts, "carousels always win", edit penalty, scheduling penalty, "AI use gets you banned", 360Brew as the live algorithm.

## Sources (all 2026)

LinkedIn: Engineering Mar 12, Profile Relevance Nov 9, Newsroom Mar 12 / Mar 13 / Jun 4 / Sep 15, Tim Jurka Apr 14 + Aug 18, Sam Corrao Clanon Jun 3, Nick Ghotbi Mar 18 + Jun 5, Connected Content Retriever Sep 18.
Data: [Ligo State of LinkedIn 2026](https://ligosocial.com/research/state-of-linkedin-2026) (Sep 25), [TheShieldIndex](https://theshieldindex.beehiiv.com/p/march-2026-linkedin-reach-benchmarks-by-follower-size) (Apr), [NBK](https://www.nbksocial.com/research/what-works-on-linkedin/) (Oct 9), [Flypost](https://www.flypost.io/press/linkedin-study-2026/flypost-linkedin-study-release-C.pdf) (Oct 13), [Postiv](https://postiv.ai/blog/linkedin-post-study-2026) (Oct 22), [GTM Brigade](https://gtmbrigade.com/blog/what-gets-comments-on-linkedin/) (Nov 12), [Buffer](https://buffer.com/resources/best-time-to-post-on-linkedin/) (Sep 9), [AuthoredUp](https://authoredup.com/blog/linkedin-post-statistics) (Aug 26), Metricool (Apr 14).
Creators: Charlie Hills (Jul 30, Oct 10, Nov 6), Ruben Hassid (Jan 13, Jun 21, Nov 8), Muhammad Ayan (Jun 17), Lara Acosta (Feb 5, Oct 23), Jasmin Alic (May 7, Oct 13), Justin Welsh (Feb 11, Oct 30), Ethan Mollick (Mar 11, Nov 14), Lucy Quick AMA notes (Oct 27).

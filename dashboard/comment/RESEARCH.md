# LinkedIn comment-writing research (research cut-off: 16 Nov 2026)

**Audience/use case.** Shadab Shams is a solo builder writing comments on *other people’s* LinkedIn posts for a global audience of AI builders. The goal is human-sounding discovery, profile appearances, profile views, impressions, and relevant followers—not maximum raw comment volume.

**Evidence key.** “Official” means LinkedIn Help/Newsroom/Legal. “Creator observation” means a creator’s own post or experiment (useful directional evidence, not a platform guarantee). “Unverified” means I could not find a primary dataset/methodology behind the claim. Quoted examples below are copied from public source text; where a source is an instructional template rather than a reply posted under a post, it is labelled **published example/template** rather than represented as a field observation.

---

## (A) LinkedIn official rules on comments

### A1. Comments are measurable distribution surfaces—not invisible activity

* LinkedIn’s current Help page for comment analytics says a comment impression is counted each time someone views a comment (non-unique; the commenter’s own view counts too), and that impressions appear with the comment in the Feed or a Group. LinkedIn warns that “a wide range of factors can affect distribution and reach of your comments.” [LinkedIn Help, “View analytics for your comments,” last updated 2024 (accessed 2026-11-16)](https://www.linkedin.com/help/linkedin/answer/a7436043)
* LinkedIn explicitly defines **profile appearances** as places a name/headline appears. Its list includes “Comments: When your comments on the posts are visible to others.” It distinguishes this from a **profile view**, which is a visit to the profile. This establishes the mechanism for discovery, but does **not** promise that any individual comment will create a profile view. [LinkedIn Help, “Differences between profile appearances and profile views,” last updated 2 weeks before access](https://www.linkedin.com/help/linkedin/answer/a7105642)
* LinkedIn’s older but still-live “Visibility and impact of your social activity” page says its systems track actions including “commenting on another member’s posts or articles” and use this data in feed algorithms to provide relevant content. [LinkedIn Help, “Visibility and impact of your social activity on the LinkedIn feed,” last updated 3 years before access](https://www.linkedin.com/help/linkedin/answer/a523397)
* Visibility depends on the post’s audience. For an “Anyone” post, LinkedIn says engagement/activity can appear to 1st-degree connections, 2nd/3rd-degree members when reshared/commented/liked by 1st-degree connections, followers’ feeds, the activity page, public profile, and off-LinkedIn sites (subject to settings). [LinkedIn Help, “Visibility of shared posts,”](https://www.linkedin.com/help/linkedin/answer/a523141) This is the strongest official support for the practical claim that a comment can be seen outside the author’s immediate audience. It is **not** a promise that every commenter’s network gets a dedicated feed item.
* On LinkedIn’s 2026 Help page for profile appearances, “more frequently your profile appears” means more discovery opportunities. Track comment impressions and profile appearances separately from profile views; they answer different questions.

### A2. Feed ranking: LinkedIn publishes principles, not a comment-by-comment formula

* LinkedIn says Feed ranking uses “hundreds of signals,” including post context and signals from a member’s profile, network, and activity, to personalize what appears. It does not publish a deterministic score for a comment’s words, length, or position. [LinkedIn Help, “How the Feed ranks content,” last updated 1 year before access](https://www.linkedin.com/help/linkedin/answer/a9554004)
* In its **12 March 2026** Newsroom update, LinkedIn says it is rolling out Generative Recommenders and LLMs to understand what a post is about and how member interests change over time. It also says it is taking action against comment automation, engagement pods, and unauthorized third-party tools that create fake conversations. [LinkedIn Newsroom, “How LinkedIn Is Improving the Feed to Show More Relevant, Authentic Professional Content,” 2026-03-12](https://news.linkedin.com/2026/ImprovingTheFeed)
* The same announcement says LinkedIn is reducing repetitive/low-substance posts and engagement bait, explicitly including **“comment to agree” prompts** and videos whose content does not match the text. This is an official distribution-quality statement, not a published word blacklist.
* No official LinkedIn 2025–2026 source located in this research publishes the exact ordering formula behind the UI’s “Most relevant” comment sort, nor says that “15 words,” an em dash, or a question automatically causes a penalty. Treat those as experiments/creator observations, not platform rules. The UI’s “Most relevant” ordering should be assumed personalized and dynamic.

### A3. Automation, excessive creation, and fake engagement

* LinkedIn Help says it may limit the number of comments a member/Page can make in a time period, considering interactions, blocks, and verification. If LinkedIn detects excessive comment creation or an automation tool, it may limit comment visibility. [LinkedIn Help, “Comment on posts and reply to a comment,” last updated 2 weeks before access](https://www.linkedin.com/help/linkedin/answer/a524166)
* LinkedIn’s **12 March 2026** Newsroom article says people come for real professionals and real points of view; it specifically names comment automation, engagement pods, and unauthorized third-party tools as inauthentic engagement to stop. It says the aim is not to discourage participation, but to ensure engagement comes from real people.
* LinkedIn’s **15 September 2026** Newsroom article says the “Seems Like AI Slop” feedback option applies to **posts and comments**, and defines AI slop as low-effort, likely AI-generated content that may sound polished but lacks clear point of view, unique perspective, or substance; generic, repetitive, recycled, or attention-gaming content also qualifies. [LinkedIn Newsroom, “How LinkedIn is Continuing to Tackle AI Slop,” 2026-09-15](https://news.linkedin.com/2026/how-linkedin-is-tackling-ai-slop)
* The same September announcement reports more than one million member uses of the feedback button in its first two weeks, a 40% reduction in views of content classified as AI slop, and hundreds of thousands of automated comment attempts caught daily. These are LinkedIn’s aggregate claims; LinkedIn does not disclose the classifier features or a per-comment probability threshold.
* LinkedIn’s **3 November 2025** User Agreement says generative-AI output may be inaccurate/incomplete/misleading and asks users to review and edit before sharing; users remain responsible for compliance. [LinkedIn User Agreement, effective 2025-11-03](https://www.linkedin.com/legal/user-agreement) The agreement’s principle is assisted writing with human review, not unattended posting.
* LinkedIn’s **6 August 2026** Service Terms prohibit unauthorized automated means/scraping. [LinkedIn Service Terms, 2026-08-06](https://www.linkedin.com/legal/l/service-terms) Do not build a tool that logs in, clicks, or publishes comments automatically. A drafting assistant that requires Shadab to read, edit, and manually post is materially safer.

### A4. What LinkedIn does *not* say (important guardrails)

* I found no official 2026 promise that commenting on a large creator’s post always yields more reach than commenting on a same-size peer.
* I found no official “ideal comment length,” guaranteed reply-rate, daily quota, or universal “golden hour” for comments.
* I found no official claim that LinkedIn detects AI by a visible phrase list (for example, em dashes). LinkedIn describes classifiers and community feedback at a high level; phrase heuristics below are reader/creator anti-patterns, not confirmed detection rules.
* “A comment appears in your network’s feed” is a useful shorthand but overbroad. Official Help supports visibility of engagement/activity depending on audience and network distribution, and supports comment impressions/profile appearances. It does not promise one feed impression per connection or a specific profile-view conversion rate.

---

## (B) Data and numbers (with confidence labels)

### B1. Strongest platform/academic evidence

| Source and sample | Finding | Confidence/implication |
|---|---|---|
| **Usera & Durham, “What Predicts Engagement on LinkedIn?” (2025), random sample of 991 LinkedIn posts; negative-binomial regression** | Tags increased expected comments by **8.4%** in the article’s discussion; post age had a negative relationship with comments; follower count and reactions had slight positive relationships. Comments were the least frequent engagement form; at least 50% of sampled posts received no comment. | **Peer-reviewed/open-access, but about engagement *received by posts*, not the performance of outbound comments.** Useful reason to write specific responses and arrive while a post is alive; does not prove tags in a comment help. [SAGE, 2025-05-16](https://journals.sagepub.com/doi/10.1177/23294906251336710) |
| **LinkedIn comment analytics (official)** | Impressions are non-unique; own views count; LinkedIn says distribution varies widely. | **Strong official measurement definition.** A raw comment-impression total is not unique reach. [Help](https://www.linkedin.com/help/linkedin/answer/a7436043) |
| **LinkedIn profile-appearance definition (official)** | Comments are one location where a name/headline can appear; profile views are separate visits. | **Strong official mechanism.** Measure appearances → views, not impressions alone. [Help](https://www.linkedin.com/help/linkedin/answer/a7105642) |

### B2. Direct comment experiments and creator datasets (directional, not causal)

1. **Hootsuite/Michelle Martin, two-week 2024 experiment (late source; relevant benchmark).** Forty short/generic comments in week 1 vs 40 longer/personalized comments in week 2, on non-connections’ posts, with other activity held roughly constant. Longer comments produced **24 vs 14 profile views**, **14 vs 6 replies**, and **10 vs 8 connection requests**; short comments produced **20 vs 12 reactions**. The author explicitly says this is a small experiment and not proof of causality. [Hootsuite, 2024-01-02](https://blog.hootsuite.com/long-vs-short-linkedin-comments/)
2. **Collin Strachan, 2025 community experiment.** He reports a creative-writing community replacing “1,000 dumb, short comments per day” with **five quality comments/day**. Among participating creators, **70%** saw increased reach, average reach was **+35%**, **52% of profile appearances** came from comments, and **70% of reach from comments** occurred when the comment became a meaningful conversation. He says smaller accounts benefited more. No sample size, control group, or raw logs are provided: **unverified creator-reported evidence**, not a general benchmark. [LinkedIn post, 2025-08-26](https://www.linkedin.com/posts/collinstrachan_even-with-246-followers-you-can-reach-10000-activity-7366068453721501696-HiaF)
3. **Richard van der Blom / Just Connecting, 2025 algorithm research claim.** A post tied to the 1.8M+ post report claims a “good comment” averaged **15× more impressions than commenting on one’s own post**, with an illustrative comment at **37 engagements / 21,715 impressions** versus a post at **433 engagements / 20,761 impressions**. It recommends **20+ words**, insight/value, and storytelling, and says links, AI fluff, “Great Post,” and (controversially) formulaic questions hurt. This is an important directional source, but the post does not expose the underlying sample selection or regression; **do not encode 20 words or “no questions” as laws**. [Richard van der Blom, 2025-04-11](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)
4. **Richard van der Blom, 2025 report teaser.** A 2025-02-18 teaser says comments from 2nd-degree members had **2.6×** the impact of comments from connections, and comments after the first 90 minutes had **1.8×** the impact. It also warns AI comments can kill growth. The underlying report is independently produced and the exact definition of “impact” is not shown in the post: **unverified/needs primary report inspection**. [LinkedIn post, 2025-02-18](https://www.linkedin.com/posts/richardvanderblom_8-new-findings-about-linkedin-algorithm-activity-7297521619319570432-ZbYC)
5. **MJ Jaindl, individual 2026 case.** One comment reportedly got **12,736 views** while his post that day got 5,008; he says it took 20 seconds, was on a large creator’s post, was early, additive, and included his story. No denominator, post URL, or controlled comparison: **case study, not expected value**. [LinkedIn post, 2026-08-03](https://www.linkedin.com/posts/jaindl_i-received-12736-views-on-a-comment-my-activity-7490012346321399809--cn1)
6. **Josh S. / Chris Donnelly accounts, 2026 observational dataset.** Josh says he analysed **3,000+ comments** and derived S.T.A.R.: Specific Observation → Tie to Experience → Add Unique Insight → Relevant Question. His post claims the system generates replies, profile visits, and DMs, but provides no treatment/control or distribution table. Use it as a practical framework, not a causal study. [LinkedIn post, 2026-03-25](https://www.linkedin.com/posts/joshejsanders_after-analysing-3000-comments-across-the-activity-7442548315684171776-SXIu)
7. **ContentLab “5+ comments/day for 30 days” claim.** A 2025 LinkedIn post by Linda Brubaker says a ContentLab study found **+78% profile views** and **+42% connection requests** for professionals commenting on 5+ posts daily for 30 days versus posting three times/week. The post provides no linked report, sample size, assignment method, or raw data. **Unverified—do not present as established fact.** [Linda Brubaker, 2025-08-22](https://www.linkedin.com/posts/lindabrubaker-jobsearchcoach_subjectmatterexpert-enagement-commentsrule-activity-7364722675857969154-4tZQ)
8. **“4× profile views” claim.** The same Linda Brubaker post says LinkedIn says meaningful comments can drive 4× the profile views of most posts. No official LinkedIn URL or methodology is supplied; **unverified attribution**. Keep only as a hypothesis to test in Shadab’s own analytics.
9. **Creator routine guidance (2026).** Serge Bulaev recommends 10–15 substantive comments/day, first 10–15 minutes for priority creators, 2–5 sentences, and replying to author/other commenters; this is a playbook, not a study. [LinkedIn Pulse, 2026-05-12](https://www.linkedin.com/pulse/linkedin-commenting-strategy-2026-serge-bulaev-0lbge)

### B3. Timing, account size, and volume: practical synthesis

* **Early is a visibility advantage, not a magic cutoff.** MJ Jaindl says “right after” publication; Megha Sharma recommends the first two hours; Richard’s teaser claims comments after 90 minutes can have more impact. These disagree on the exact window. Use a priority queue: aim for the first 10–60 minutes when you genuinely have something to say, then comment later if you can add more than applause.
* **Big creators offer more potential impressions, but smaller/same-size creators offer a higher conversation probability.** MJ’s single case favors big audiences; Strachan reports smaller accounts saw greater impact; Fisnik Mehmedi documents Lara Acosta, Chris Do, and Jasmin Alić replying to lower-follower accounts when the content adds value. There is no controlled 2026 study settling big vs same-size. For Shadab: use a portfolio (roughly 1/3 large relevant creators, 1/3 peers, 1/3 high-fit builders/prospects), optimizing for relevance and replies rather than fame alone.
* **Volume should be constrained by quality and anti-automation risk.** LinkedIn publishes no safe daily number. Creator recommendations range from 3/day (Josh S.) to 5+/day (Strachan) to 10–15/day (Bulaev) and 20–50/day for Jasmin Alić (reported by a 2026 observer, not verified directly). Start with 3–8 manual, high-fit comments/day; increase only when each is distinct, specific, and personally reviewed. Never let a tool auto-post.
* **Comment length:** Hootsuite’s controlled-ish test favors longer comments for profile views/replies but short comments for reactions; Richard recommends 20+ words; Josh says 1–2 lines for experience; creator playbooks range 50–200 characters to 2–5 sentences. There is no universal optimum. Use one-line sharpness for a complete insight; otherwise 2–4 sentences, usually 25–90 words, with one idea.

---

## (C) The commenter playbook: 14 rules ranked by likely impact

1. **Say something only you could say.** Add a lived detail, a test result, a concrete tool choice, or a bounded opinion. If the sentence could be pasted under 100 unrelated posts, delete it.
2. **Anchor to one precise detail.** Name the post’s specific tool, number, constraint, sentence, or trade-off. This demonstrates reading and prevents generic AI praise.
3. **Add, don’t applaud.** The minimum useful comment adds one missing step, caveat, example, or implication. “Great post” is not a comment strategy.
4. **Use the S.T.A.R. check when stuck:** Specific Observation → Tie to Experience → Add Unique Insight → Relevant Question. The question is optional; fake curiosity is worse than no question. [Josh S., 2026](https://www.linkedin.com/posts/joshejsanders_after-analysing-3000-comments-across-the-activity-7442548315684171776-SXIu)
5. **Match the post, not a template.** A build log deserves a build detail; a career story deserves empathy or a parallel story; a tactical list deserves a missing step; a hot take may merit a measured counterpoint.
6. **Treat the comment as micro-content for the post’s readers.** Jasmin Alić’s rule: “Never comment for the author only”; write for everyone scanning the thread. [Jasmin Alić, 2024](https://www.linkedin.com/posts/alicjasmin_my-commenting-strategy-on-linkedin-is-untouchable-activity-7213488939574149120-TtWH)
7. **Prefer honest specifics to status-signalling.** “I ran Claude Code on a 14-file refactor and the failure was in tests, not generation” beats “AI is transforming software development.” Use real numbers only when Shadab actually knows them.
8. **Push back with respect and a reason.** “I’d separate X from Y…” is stronger than “This is wrong.” State the condition under which the author may be right.
9. **Ask one answerable, post-specific question only when you truly want the answer.** Avoid “What are your thoughts?” and leading questions designed to force a reply.
10. **Comment early when early is natural.** Prioritize the first 10–60 minutes for high-fit posts, but do not race to publish a hollow line. A late, genuinely useful addition can still start a thread.
11. **Reply to the reply.** The public value is in the back-and-forth. Continue the exact thread rather than adding a second top-level comment that repeats yourself. LinkedIn says commenting is visible and measurable; creators repeatedly report profile/DM value from conversation depth.
12. **Use a target list, not an endless feed.** Include AI builders, agents/tool authors, potential collaborators, and high-quality peers. Engage where Shadab can plausibly be recognized.
13. **Spend comment effort asymmetrically.** Most comments can be 10–20 seconds when there is a clear small addition; reserve 1–3 minutes for the 5–10% of posts that strongly fit and deserve a mini-post. [Alex Boyd’s three-bucket method, 2025](https://www.linkedin.com/posts/alexcboyd_the-3-bucket-approach-to-writing-linkedin-7300545147476299779-GuZP)
14. **Measure outcomes, not vanity.** Log post author/follower band, post age, comment word count, comment impressions, profile appearances, profile views, replies, follows, and DMs for 30 days. Compare by archetype and author-size band. Do not infer causality from one viral comment.

### Named creator playbooks (primary posts where available)

* **Justin Welsh — CEA / value-add commenter.** In his public essay, Welsh recommends 5–10 thoughtful comments/day and a “CEA” shape: **Compliment → Expand on one point with your insight → Ask a thought-provoking question**. He says a comment should be valuable enough to stand alone and that a clear headline/tagline matters because it travels with the comment. This is creator advice, not LinkedIn’s ranking formula. [Justin Welsh, 2024-07-20](https://justinwelsh.me/essays/4-unconventional-tactics-to-skyrocket-linkedin-growth)
* Welsh’s 2025 post gives a useful human motive: after criticism, he “leave[s] a thoughtful comment on someone else’s post,” redirecting energy into “one small, useful comment in someone else’s world.” [Justin Welsh, 2025-08-13](https://www.linkedin.com/posts/justinwelsh_people-on-the-internet-say-wild-things-activity-7361362880258088960-Wz1N)
* **Ruben Hassid — voice before speed.** Hassid’s 26 June 2026 post says he receives 12,000 comments/month and estimates 80% are AI; he says the tells are “No typos. No personality. No pulse,” followed by polished summaries. His solution is voice dictation/transcription so “your voice, your words, your typos” survive. The tool recommendation is commercial, but the principle is directly useful: AI can transcribe the human thought; it should not replace it. [Ruben Hassid, 2026-06-26](https://www.linkedin.com/posts/ruben-hassid_using-ai-to-comment-is-the-worst-linkedin-activity-7476137182659764224-OP0b)
* Hassid’s 2025 plan claims 100 comments/day at the 0–1,000-follower stage, while another commenter pushes back for 2–3 meaningful comments. Given LinkedIn’s 2026 anti-automation enforcement, treat the 100/day number as a historical creator experiment—not a recommendation for this tool. [Hassid, 2025-10-20](https://www.linkedin.com/posts/ruben-hassid_i-gained-331689-followers-this-year-or-activity-7385902677341278208-Q6yB)
* **Muhammad Ayan — AI drafts, human angle.** His 17 January 2026 playbook says to “draft fast with AI → then humanise”: rewrite the intro, add a story, tighten the hook; for engagement, prepare thoughtful replies and keep them non-generic. His 17 June 2026 playbook’s governing rule is “Claude drafts. You pick the angle. Claude hooks. You pick what feels real.” [Ayan, 2026-01-17](https://www.linkedin.com/posts/ai-ayan_it-took-me-18-months-to-figure-out-how-to-activity-7418230314407387136-ZcSs) and [Ayan, 2026-06-17](https://www.linkedin.com/posts/ai-ayan_the-claude-playbook-for-linkedin-growth-in-activity-7472968851593474048-AE7T)
* **Matt Barker — consultant in the comments.** Barker reports two comments receiving 97,338 and 30,360 impressions; the larger attracted CMOs, CEOs, COOs, founders, and VPs. His stated routine is: find niche posts, read/form an opinion, and share the opinion “honestly and directly.” He explicitly says not to use AI copy-paste. [Barker, 2025-08-24](https://www.linkedin.com/posts/mattjbarker1_97338-impressions-30360-impressions-activity-7365276089008533504-17_H)
* Barker’s 2026 routine recommends commenting on 5–20 posts/day with “a joke / real thought” and replying to comments, especially in the first hour. His 2025 poll (538 votes) found 47% engage “most times,” 20% “always,” 31% “sometimes,” 3% “never” when they enjoy a post—useful reminder that silent readers are common and raw engagement undercounts interest. [Barker, 2026-03-25](https://www.linkedin.com/posts/mattjbarker1_i-wish-someone-told-me-this-years-before-activity-7442555508160598016-Cusi) and [Barker poll, 2025-07-10](https://www.linkedin.com/posts/mattjbarker1_sometimes-ill-read-a-post-i-enjoy-but-i-7348923513644163073-f37W)
* **Adam Robinson — comment-led relationship building.** Robinson says that, if he did not already have 150,000 followers, he would spend 80% of his LinkedIn time commenting; he describes comments as public 1:1 awareness before an ask and emphasizes a clear, ICP-specific profile. The cited post includes a client claim (299 meetings/$2m pipeline) but does not provide an independent audit. [Robinson, 2026-05-09](https://www.linkedin.com/posts/retentionadam_stop-overcomplicating-linkedin-if-i-didnt-activity-7458931857800380417-iTd7)
* **Chris Donnelly / Creator Accelerator — authority beats raw count.** Their January 2026 analysis says “Comments that count” are not about maximizing count; comments from authority figures have the most impact. The team’s 2026 content list says create a 10–20-person target list and engage to build a relevant community. Josh S.’s 3,000+ comment dataset and S.T.A.R. system (above) is the most concrete comment-specific artifact found from this group. [Donnelly, 2026-01-05](https://www.linkedin.com/posts/donnellychris_2025-linkedin-vs-2026-linkedin-activity-7413926556948926464-xpf2) and [Donnelly, 2026-01-18](https://www.linkedin.com/posts/donnellychris_ive-posted-on-linkedin-every-day-for-3-years-activity-7418637642159931392-nIbr)
* **Sam Browne — optimize the profile that travels with the comment.** Browne says the first 5–6 headline words are shown every time someone sees a post/comment; his September 2026 update recommends a custom feed of high-engagement creators and profile optimization so comment impressions convert into follows. This is a conversion hypothesis, not proof that a new Follow button is universal; verify in-product before shipping copy around it. [Browne, 2026-09-02](https://www.linkedin.com/posts/sam-browne_linkedin-update-sept-2026-use-this-new-activity-7500718207930982400-piFo)
* **Lara Acosta — stories and collaboration, not comment mechanics.** Her September 2026 growth retrospective prioritizes turning education into stories and collaborating with people who share the ideal audience. It is relevant to what Shadab should add in a comment—specific build stories beat generic advice—but it is not a comment experiment. [Acosta, 2026-09-03](https://www.linkedin.com/posts/laraacostar_if-i-had-to-grow-my-following-to-356k-all-activity-7501241973626994688-TjfH)
* **Charlie Hills — community layer.** Hills says the “Connect” stage means replying to every comment, treating DMs as conversations, spotlighting others, and leaving thoughtful comments on posts admired. It is a broad community rule, not a length/ranking study. [Hills, 2025-06-01](https://www.linkedin.com/posts/charlie-hills_most-people-overcomplicate-linkedin-growth-activity-7334881419334234112-CBgk)
* **Jasmin Alić — write for the whole reader set.** Alić explicitly says never comment for the author only; comment for everyone reading, ask “What can I add here?”, add 2–3 natural replies to other comments, keep a daily list of ICPs/peers/influencers/competitors, and never post-and-ghost. [Alić, 2024-07-01](https://www.linkedin.com/posts/alicjasmin_my-commenting-strategy-on-linkedin-is-untouchable-activity-7213488939574149120-TtWH)
* **Ethan Mollick — the anti-pattern authority.** His November 2026 post ranks AI-slop replies from repeating the post, to fake expertise, lame semi-jokes/emoji, “X is the part I would keep,” random AI art, automated objections, and finally questions that fake curiosity. This is the clearest recent public description of what sophisticated readers perceive as AI comments. [Mollick, 2026-11-14](https://www.linkedin.com/posts/emollick_ai-slop-replies-on-linkedin-ranked-by-annoyingness-activity-7527453654686089216-dqYL)

**Creator-specific operating plan for Shadab.** 3–8 manual comments/day; 1–2 “deep” comments/day; one-third large relevant accounts, one-third peers, one-third smaller high-fit builders. No links in the comment. Use Claude/Codex/OpenCode/Hermes details only when true. Drafting AI may propose options, but Shadab must supply the observation/experience, edit in his voice, and manually post.

---

## (D) Comment archetypes (when, recipe, real examples)

> **How to read examples.** The examples are public, attributable text. “Actual reply” means the source displays it under a LinkedIn post. “Published example/template” means the author printed it as a model in an instructional post; it is still real source text, but not evidence that it was a spontaneous reply. Do not copy these verbatim; use their shape and replace the details with Shadab’s truth.

### 1. Specific delight / genuine surprise
**Use when:** a detail genuinely changes your understanding. **Recipe:** “I didn’t know [specific detail]. I’m going to [concrete implication].”

* “One shift changed everything for me: I stopped asking, 'What should I reply?' And started asking, 'If this comment were a standalone post, would it still be valuable?'” — **Preeti Gureja, actual reply (2026)** [source](https://www.linkedin.com/posts/jaindl_i-received-12736-views-on-a-comment-my-activity-7490012346321399809--cn1)
* “Most people see the glory, not the full story. The full story is: Spending HOURS on the platform for YEARS. Writing. Iterating. Failing. Commenting. DMing others. Optimizing. Failing. Winning.” — **Jasmin Alić, actual reply under Maryam Farrukh’s post (2024-09-01)** [source](https://www.linkedin.com/posts/maryam-khan-130046319_does-jasmin-ali%C4%87-lara-acosta-or-luke-matthews-activity-7235787645979648001-FHyE)

### 2. Add a personal experience with a number
**Use when:** your own test adds evidence. **Recipe:** “[Post point] matches my [context]. We saw/tested [number]; the surprising variable was [detail].”

* “My best-performing comment tied a post on leadership to my own experience managing a tough project, added a fresh angle on trust-building, and closed with a question about handling setbacks. That single comment led to two DMs and a new client call.” — **Dr. Olugbenga Saaka, actual reply (2026)** [source](https://www.linkedin.com/posts/joshejsanders_after-analysing-3000-comments-across-the-activity-7442548315684171776-SXIu)
* “We tested [approach] with a [team/customer count] team. The result was [number], but the hard part was [specific constraint].” — **published example/template, Kerry Milne (2025)** [source](https://www.linkedin.com/posts/kerrymilne_6-ways-to-comment-like-you-mean-it-ok-its-activity-7376031453542981632-KXM2)
* “The 20 seconds vs. 1 hour stat really puts it in perspective.” — **Safwan Umair, actual reply (2026)** [source](https://www.linkedin.com/posts/jaindl_i-received-12736-views-on-a-comment-my-activity-7490012346321399809--cn1)

### 3. Respectful pushback / contrarian condition
**Use when:** one claim is too broad and you can name a condition or alternative. **Recipe:** “I’d push back on [specific point] in [context]. My experience is [evidence]; I’d expect [condition].”

* “I see it slightly differently. In my experience [X] works better than [Y]—but would love to know if you’ve tested it that way.” — **published example/template, Kerry Milne (2025)** [source](https://www.linkedin.com/posts/kerrymilne_6-ways-to-comment-like-you-mean-it-ok-its-activity-7376031453542981632-KXM2)
* “I’d push back slightly on point #3. In B2B SaaS, I’ve seen the opposite—shorter follow-up sequences (3 touches, not 7) outperform because buyers in this space are more time-sensitive. Would love to see the data behind the 7-touch recommendation.” — **published example/template, Simular.ai (2026)** [source](https://www.simular.ai/use-cases/linkedin-auto-comment)
* “My belief that it’s just a ‘random’ number. A vanity metric from LinkedIn to get people to be more active on the platform… strategic commenting… [is] a great tool… but don’t get hung up on the numbers.” — **Giovanni Niese, actual reply (2025)** [source](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)

### 4. Missing tip / next step
**Use when:** the post’s framework omits an implementation detail. **Recipe:** “One step I’d add is [step], because [failure mode].”

* “One additional factor we discovered: timing your ads to run when your organic posts are performing well creates a multiplier effect. We saw 40% better conversion rates when we synced ad campaigns with viral organic content. The key was using the same messaging across both.” — **published example/template, Teract.ai (2026)** [source](https://www.teract.ai/resources/linkedin-comment-strategy-2026)
* “The best comments on LinkedIn: Share personal thoughts related to the post. While adding something new to the post. It connects you + the author.” — **Craig Davis’s published rule (2025)** [source](https://www.linkedin.com/posts/craig~davis_craignotes-activity-7368623730475864067-1IR1)
* “When you’re actually interested in the post you read, commenting isn’t as difficult as people think… Everyone knows stuff, and can add intel or their experience… it’s not about volume… it’s about quality.” — **Baljit Kaur, actual reply (2025)** [source](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)

### 5. Smart, narrow question
**Use when:** the author has real expertise and the answer would help readers. **Recipe:** cite one point → state your context → ask one answerable question.

* “How did you handle the pushback when you first rolled this out?” — **published example/template, Kerry Milne (2025)** [source](https://www.linkedin.com/posts/kerrymilne_6-ways-to-comment-like-you-mean-it-ok-its-activity-7376031453542981632-KXM2)
* “If you had to start over tomorrow, what would you do differently?” — **published example/template, Kerry Milne (2025)** [same source](https://www.linkedin.com/posts/kerrymilne_6-ways-to-comment-like-you-mean-it-ok-its-activity-7376031453542981632-KXM2)
* “When scaling this across multiple operator accounts, do you rely purely on manual engagement tracking, or have you integrated intent-driven automation to catch high-reach threads early?” — **Shaimaa F., actual reply (2026)** [source](https://www.linkedin.com/posts/jaindl_i-received-12736-views-on-a-comment-my-activity-7490012346321399809--cn1)

### 6. Funny / witty one-liner
**Use when:** the post itself is playful and the joke adds recognition, not noise. **Recipe:** mirror the post’s specific tension; no emoji pile-on; stop after the line.

* “Yes. This. Everyone wants the shiny outcome, no one wants the unsexy process.” — **published example/template, Kerry Milne (2025)** [source](https://www.linkedin.com/posts/kerrymilne_6-ways-to-comment-like-you-mean-it-ok-its-activity-7376031453542981632-KXM2)
* “And yes, it’s finally getting the algorithm love it deserves.” — **Richard van der Blom, published post language (2025), not a reply** [source](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)
* “Lame semi-joke, often followed an emoji” — **Ethan Mollick’s description of an AI-slop pattern, not an endorsement; 2026-11-14** [source](https://www.linkedin.com/posts/emollick_ai-slop-replies-on-linkedin-ranked-by-annoyingness-activity-7527453654686089216-dqYL)

### 7. Two-line story / micro-scene
**Use when:** a lived moment makes the abstract point memorable. **Recipe:** concrete scene → lesson tied to the post; avoid turning the thread into your autobiography.

* “I used to think growing on LinkedIn was all about posting daily, perfecting headlines, and nailing the right time to publish. But real growth didn’t come from what I posted. It came from what I commented.” — **Jeroen Beltman, actual reply (2025)** [source](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)
* “I remember once meeting in real life a person whose posts I used to engage with occasionally. It was incredible—no awkward intros, no ice to break. It felt like we were already friends, because the connection had already been built here, through our comments and conversations.” — **Jekaterina Šime, actual reply (2025)** [same source](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)
* “In hospitality, the little touches (updating guest folders or following up with co-workers) show care and effort. On LinkedIn, commenting works the same way.” — **Craig Davis, published example/story (2025)** [source](https://www.linkedin.com/posts/craig~davis_craignotes-activity-7368623730475864067-1IR1)

### 8. Tried it—here’s what happened
**Use when:** you actually ran the method. **Recipe:** what you tried + duration/sample → result → one caveat.

* “I actually tried this approach a while back. I’ve had a few of my comments hit 40k+ impressions. I extracted the patterns on what may have worked in the comments and built that into a reusable skill.” — **Joe Prasen, actual reply (2026)** [source](https://www.linkedin.com/posts/jaindl_i-received-12736-views-on-a-comment-my-activity-7490012346321399809--cn1)
* “I stopped posting everyday and went to 2-3 times per week with deeper comments. Engagement on those posts have gone up and conversations in the DMs have been better.” — **Luke Netti, actual reply (2025)** [source](https://www.linkedin.com/posts/collinstrachan_even-with-246-followers-you-can-reach-10000-activity-7366068453721501696-HiaF)
* “We ran a two-week comparison: 40 short/generic comments in week one, 40 longer/personalized comments in week two. Longer comments produced 24 vs 14 profile views and 14 vs 6 replies.” — **Michelle Martin/Hootsuite experiment (2024; published results)** [source](https://blog.hootsuite.com/long-vs-short-linkedin-comments/)

### 9. Supportive agreement with a reason
**Use when:** you genuinely agree but can explain why. **Recipe:** “The part I’d underline is [specific line], because [reason/observed consequence].”

* “This makes so much sense. I’ve always found that real conversations—not quick likes—are what create meaningful connections.” — **Colin F. Megaro, actual reply (2025)** [source](https://www.linkedin.com/posts/collinstrachan_even-with-246-followers-you-can-reach-10000-activity-7366068453721501696-HiaF)
* “Comments are actually your opinion and the experience you have that you deliver in just 2-3 lines.” — **Eman Zafar, actual reply (2026)** [source](https://www.linkedin.com/posts/joshejsanders_after-analysing-3000-comments-across-the-activity-7442548315684171776-SXIu)
* “There’s a clear difference between adding something and just showing up. People notice it straight away.” — **Connor Heaney, actual reply (2026)** [same source](https://www.linkedin.com/posts/joshejsanders_after-analysing-3000-comments-across-the-activity-7442548315684171776-SXIu)

### 10. Tag-a-friend/resource handoff (rare; only when genuinely useful)
**Use when:** a specific person would benefit and the tag is a real relationship, not reach bait. **Recipe:** “@Name, this connects to the exact [problem] you mentioned; [specific reason].” Do not tag strangers, five people, or use tags to manufacture comments.

* “@Ali, this might be useful for you” — **published example/template, Arslan Iqbal (2024)** [source](https://www.linkedin.com/posts/thearslaniqbal_do-you-think-just-leaving-a-comment-on-someone-activity-7264895144968028160-0qCy)
* “When LinkedIn added the impressions metric, it only confirmed how powerful a thoughtful comment can be.” — **Jekaterina Šime, actual reply; a useful non-tag handoff to the thread’s readers (2025)** [source](https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW)
* **Bad version (published template, avoid):** “Tag five people who need to see this” or “Comment YES and I’ll send the link.” LinkedIn’s 2026 Newsroom explicitly identifies engagement-bait patterns such as “comment to agree” as the type of distribution gaming it is reducing. [Newsroom](https://news.linkedin.com/2026/ImprovingTheFeed)

---

## (E) Kill list: 70 banned phrases/patterns for the drafting tool

“Banned” here means **reject or force a rewrite in Shadab’s personal-comment tool**, not that LinkedIn has published a literal forbidden-word list. Some are fine in a genuinely personal context; the problem is repetition, genericity, or mismatch. LinkedIn’s official concern is low-substance/inauthentic content, not punctuation in isolation.

### Generic praise / agreement
1. “Great post!”  2. “Great insights!”  3. “Great share!”  4. “Great content!”  5. “Well said!”  6. “So true.”  7. “Exactly!”  8. “Absolutely!”  9. “100%!”  10. “Couldn’t agree more.”  11. “This resonates.”  12. “This is so important.”  13. “Spot on.”  14. “Love this.”  15. “Brilliant.”  16. “Amazing.”  17. “Powerful reminder.”  18. “Thanks for sharing.”  19. “Thank you for sharing this.”  20. “Appreciate you sharing.”

### Buzzwords and empty superlatives
21. “game-changer”  22. “absolute game-changer”  23. “must-read”  24. “must-read for anyone…”  25. “unlock your potential”  26. “transformative”  27. “revolutionary”  28. “actionable insights” without an action  29. “valuable insights” without a detail  30. “invaluable”  31. “eye-opening”  32. “next level”  33. “paradigm shift”  34. “at the end of the day”  35. “in today’s fast-paced world”  36. “navigate the ever-changing landscape”  37. “embrace the journey”  38. “foster meaningful connections”  39. “drive impactful results”  40. “unlock new possibilities”

### Fake curiosity / engagement bait
41. “What are your thoughts?”  42. “Would love to hear your thoughts.”  43. “How does this resonate with you?”  44. “Who else agrees?”  45. “Agree?”  46. “Thoughts?”  47. “What would you add?” with no reason  48. “Have you experienced this too?” with no specific detail  49. “Comment below.”  50. “Drop a [keyword] below.”  51. “Tag someone who needs this.”  52. “Save this post.”  53. “DM me for more.”  54. “Let’s connect!”  55. “Curious to hear your perspective” when curiosity is not real

### AI-shaped structure and style
56. Starting every comment with the author’s name (“[Name], …”)  57. “This is a masterclass in…”  58. “The part that stood out to me most…” followed by a restatement  59. “Here’s the thing:” used as a universal opener  60. “The real takeaway is…”  61. “And that’s the key.”  62. “The more I think about this…”  63. “This couldn’t be more timely.”  64. “Not enough people are talking about…”  65. “X is the part I would keep/everyone misses/sticks with me…” unless genuinely specific (Mollick’s ranked AI-slop pattern)  66. “As a [marketer/builder/dentist/etc.], I see this in my own…” unless the lived detail follows (Mollick’s pattern)  67. Restating the entire post in polished synonyms  68. Three parallel abstract adjectives (“clear, concise, and compelling”)  69. Em-dash-heavy polished prose (not forbidden; reject when it repeats across drafts)  70. Emoji sandwich: “🔥 [generic praise] 🚀”  71. Emoji-only response  72. Paragraph made entirely of bullet-like fragments with no human point  73. Grammatically perfect, overlong mini-essay to a one-line post  74. “In conclusion…”

### Self-promotion / unsafe automation patterns
75. Dropping a link in a comment with no direct reason  76. “Check out my post/product/course”  77. “I built something similar—DM me”  78. “We help founders…”  79. pitching a service before answering the post  80. copy-pasting the same comment under multiple posts  81. posting dozens of near-identical comments in a burst  82. using a browser bot/API/session cookie to publish  83. replying to every post by the same author regardless of fit  84. tagging strangers or multiple people for reach  85. automated “Thanks!” replies  86. fake case-study numbers  87. invented personal experience  88. question whose only purpose is to trigger the author  89. argument/objection that ignores the post  90. random AI-generated image as a reply

**Why the kill list is conservative.** Ethan Mollick’s **14 November 2026** ranking calls out: repeating the post with slight variations; the LLM “knows more than the person it is emulating”; lame semi-jokes often followed by an emoji; “X is the part I would keep/everyone misses/sticks with me”; fake “As a marketer/builder/dentist…” experiences; automated arguments/objections that did not read the content; random AI art; and questions faking curiosity. His follow-up says his objection is not AI assistance in writing but “letting AI do all the intellectual work,” which drowns out real human replies. [Mollick, 2026-11-14](https://www.linkedin.com/posts/emollick_ai-slop-replies-on-linkedin-ranked-by-annoyingness-activity-7527453654686089216-dqYL)

---

## (F) Human-voice rules for short text

1. **Start with the observation, not applause.** “The failure mode here is…” beats “Absolutely!”
2. **Use a fragment sometimes.** “The boring part is the whole advantage.” Human comments do not need every sentence to be a formal essay.
3. **Lowercase can be natural, not a gimmick.** “honestly, the 3rd step is where I got stuck” can fit Shadab’s voice; do not lowercase every comment.
4. **Use contractions.** “I’ve,” “didn’t,” “can’t,” “it’s.”
5. **Name concrete nouns.** Claude Code, a 14-file refactor, a flaky test, a 2-minute deploy—not “the ecosystem” or “the process.”
6. **Uneven rhythm is good.** Mix a short sentence with a longer one. One fragment or parenthetical can sound more human than three balanced clauses.
7. **One idea only.** A comment is not a second post. One observation + one addition + optional question.
8. **Use honest hedges.** “In my small sample,” “I might be wrong,” “I’d separate these two cases,” “the trade-off I noticed…” Hedges signal epistemic honesty, not weakness.
9. **Include a concrete post detail.** Quote a short phrase or mention a tool/number from the post, then move to your contribution.
10. **Allow harmless imperfection.** A casual fragment, contraction, or slightly informal phrase is fine. Typos in tool names, people’s names, numbers, or code terms hurt credibility and should be fixed.
11. **Do not manufacture vulnerability.** “I struggled too” only if true. AI-generated personal history is worse than a concise neutral observation.
12. **Avoid uniform punctuation.** Do not force every comment to end with a question, use a colon, or use an em dash. Normal commas, periods, parentheses, and occasional ellipses are enough.
13. **Keep global English clear.** Shadab’s audience is international: prefer plain words and concrete verbs over idioms, sarcasm, or region-specific slang unless the post invites it.
14. **Read aloud once.** If Shadab would not say it to the author in a room, do not post it. If it sounds like a polished corporate memo, roughen it by restoring his actual words and details—not by inserting random typos.
15. **AI may edit mechanics, not invent the mind.** The workflow should require an input field for “what I actually noticed / tried / believe”; the model can compress or proofread, but must not invent a number, experience, disagreement, or question.

### Emoji, mentions, links

* **Emojis:** one can be natural when the post’s tone warrants it. Never use an emoji as the substance, and never use an “emoji sandwich” around generic praise. Ethan Mollick specifically identifies lame semi-jokes followed by an emoji as a recognizable slop pattern.
* **Mentions:** mention the author only when you are replying to them or genuinely need their attention; mention a friend only when the friend is relevant and would appreciate it. Tagging strangers or a list of people is spammy and can resemble bait.
* **Links:** default to **none** in a discovery comment. A link competes with the thread and may look promotional. Richard van der Blom reports links as a reach killer, and LinkedIn’s official materials emphasize authentic conversation rather than off-platform diversion; this is creator evidence, not an official universal link penalty. If the author asks for a resource, answer first and add a link only when essential and allowed.

---

## (G) Length/format table

| Format | Target | When it wins | Recipe / warning |
|---|---:|---|---|
| Sharp one-liner | 8–20 words | The insight is complete in one sentence; witty or precise post | Specific observation + a twist. Never “Great post!” alone. |
| One sentence + proof | 15–35 words | A detail or number makes the point credible | “The [detail] matters because [specific consequence].” |
| Normal 2-sentence comment | 25–60 words | Default for Shadab; one addition plus lived context | Detail from post → what Shadab saw/tried → stop. |
| 3–4 sentence mini-story | 50–100 words | Build logs, experiments, respectful pushback, meaningful advice | Scene/result → lesson → caveat or question. Use one paragraph or two short line breaks. |
| Deep mini-post | 100–180 words | Only for a high-fit, high-audience post where Shadab has uncommon evidence | Hook/detail → 2–3 useful points → no CTA/link. Avoid hijacking the author’s post. |
| Author reply | 1–3 sentences | The author answers; keep the thread alive | Directly answer their point, add one follow-up detail; don’t restart the pitch. |
| Line breaks | 0–2 breaks | A 3–4 sentence story benefits from scanability | Break before the result or question; do not create a poem of every sentence. |
| Emoji | 0–1 typically | Tone/relationship genuinely calls for it | Never use as filler or sandwich. |
| Mentions | 0–1 | Real person is relevant and will value the handoff | No mass tags, no strangers, no bait. |
| Links | 0 by default | Only when directly requested/essential | Give the useful answer in text first. |

The Hootsuite experiment found longer/personalized comments increased replies and profile views but not reactions; Richard’s independent report recommends 20+ words; other 2026 playbooks recommend 50–200 characters or 2–5 sentences. Treat **25–90 words / 2–4 sentences** as a starting hypothesis for Shadab, then test by archetype. Do not optimize for length without substance.

---

## (H) Sources list with URLs and dates

### Official LinkedIn (primary)

1. LinkedIn Newsroom — **How LinkedIn Is Improving the Feed to Show More Relevant, Authentic Professional Content**, **2026-03-12**. https://news.linkedin.com/2026/ImprovingTheFeed
2. LinkedIn Newsroom — **How LinkedIn is Continuing to Tackle AI Slop**, **2026-09-15**. https://news.linkedin.com/2026/how-linkedin-is-tackling-ai-slop
3. LinkedIn Help — **Comment on posts and reply to a comment**, last updated **~2026-11** (page says 2 weeks before access). https://www.linkedin.com/help/linkedin/answer/a524166
4. LinkedIn Help — **View analytics for your comments**, last updated **~2024** (page says 2 years before access). https://www.linkedin.com/help/linkedin/answer/a7436043
5. LinkedIn Help — **Differences between profile appearances and profile views**, last updated **~2026-11** (page says 2 weeks before access). https://www.linkedin.com/help/linkedin/answer/a7105642
6. LinkedIn Help — **How the Feed ranks content**, last updated **~2025** (page says 1 year before access). https://www.linkedin.com/help/linkedin/answer/a9554004
7. LinkedIn Help — **Visibility and impact of your social activity on the LinkedIn feed**, last updated **~2023**. https://www.linkedin.com/help/linkedin/answer/a523397
8. LinkedIn Help — **Visibility of shared posts**, date not surfaced on page. https://www.linkedin.com/help/linkedin/answer/a523141
9. LinkedIn User Agreement, effective **2025-11-03**. https://www.linkedin.com/legal/user-agreement
10. LinkedIn Service Terms, **2026-08-06**. https://www.linkedin.com/legal/l/service-terms

### Academic / measurement sources

11. Daniel Usera & Natalie Durham — **What Predicts Engagement on LinkedIn? Engagement-Boosting Strategies for Professionals**, first published **2025-05-16**, random sample **991 posts**. https://journals.sagepub.com/doi/10.1177/23294906251336710
12. Michelle Martin / Hootsuite — **Experiment: Do Longer LinkedIn Comments Drive More Connection Requests?**, **2024-01-02**, **40 short vs 40 long comments**. https://blog.hootsuite.com/long-vs-short-linkedin-comments/

### Creator studies / playbooks / source examples

13. Richard van der Blom — **The most overlooked LinkedIn feature for exploding your reach?**, **2025-04-11**, claims 1.8M+ post research. https://www.linkedin.com/posts/richardvanderblom_the-%F0%9D%98%AE%F0%9D%98%B0%F0%9D%98%B4%F0%9D%98%B5-overlooked-linkedin-feature-activity-7316363050628841473-qlTW
14. Richard van der Blom — **8 new findings about LinkedIn algorithm**, **2025-02-18**. https://www.linkedin.com/posts/richardvanderblom_8-new-findings-about-linkedin-algorithm-activity-7297521619319570432-ZbYC
15. Richard van der Blom — **Update Algorithm Report dropping! 600,000 posts analyzed**, **2025-10-13**. https://www.linkedin.com/posts/richardvanderblom_update-algorithm-report-dropping-600000-activity-7383391215611744256-Mfh7
16. Collin Strachan — **Even with 246 followers, you can reach 10,000+ people per week by commenting DEEP**, **2025-08-26**. https://www.linkedin.com/posts/collinstrachan_even-with-246-followers-you-can-reach-10000-activity-7366068453721501696-HiaF
17. Josh S. — **After analysing 3,000+ comments… S.T.A.R. framework**, **2026-03-25**. https://www.linkedin.com/posts/joshejsanders_after-analysing-3000-comments-across-the-activity-7442548315684171776-SXIu
18. MJ Jaindl — **I received 12,736 views on a comment**, **2026-08-03**. https://www.linkedin.com/posts/jaindl_i-received-12736-views-on-a-comment-my-activity-7490012346321399809--cn1
19. Ethan Mollick — **AI slop replies on LinkedIn, ranked by annoyingness**, **2026-11-14**. https://www.linkedin.com/posts/emollick_ai-slop-replies-on-linkedin-ranked-by-annoyingness-activity-7527453654686089216-dqYL
20. Ethan Mollick — **Each of my posts has many obvious and numbing AI slop replies**, **2026-11-01**. https://www.linkedin.com/posts/emollick_each-of-my-posts-has-many-obvious-and-numbing-activity-7522684684191813633-orkv
21. Jasmin Alić — **My commenting strategy on LinkedIn is untouchable**, **2024-07-01**. https://www.linkedin.com/posts/alicjasmin_my-commenting-strategy-on-linkedin-is-untouchable-activity-7213488939574149120-TtWH
22. Jasmin Alić — **How to REALLY Comment on LinkedIn**, **2023-05-19**. https://www.linkedin.com/posts/alicjasmin_how-to-really-comment-on-linkedin-activity-7065272460958457856-kChG
23. Alex Boyd — **The 3 Bucket approach to writing LinkedIn comments**, **2025-02-26**. https://www.linkedin.com/posts/alexcboyd_the-3-bucket-approach-to-writing-linkedin-7300545147476299779-GuZP
24. Craig Davis — **How to comment on LinkedIn like a pro**, **2025-09-02**. https://www.linkedin.com/posts/craig~davis_craignotes-activity-7368623730475864067-1IR1
25. Kerry Milne — **6 ways to comment like you mean it**, **2025-09-22**. https://www.linkedin.com/posts/kerrymilne_6-ways-to-comment-like-you-mean-it-ok-its-activity-7376031453542981632-KXM2
26. Megha Sharma — **Strategic Commenting on LinkedIn Boosts Engagement and Leads**, **2025-12-28**. https://www.linkedin.com/posts/meghanify_linkedin-comments-are-getting-more-impressions-activity-7410951907084664832-vbla
27. Linda Brubaker — **Why commenting on LinkedIn posts can boost your profile views**, **2025-08-22** (contains the unverified ContentLab and 4× claims). https://www.linkedin.com/posts/lindabrubaker-jobsearchcoach_subjectmatterexpert-enagement-commentsrule-activity-7364722675857969154-4tZQ
28. Serge Bulaev — **LinkedIn Commenting Strategy 2026**, **2026-05-12**. https://www.linkedin.com/pulse/linkedin-commenting-strategy-2026-serge-bulaev-0lbge
29. Teract.ai — **LinkedIn Comment Strategy 2026**, **2026-03-14**. https://www.teract.ai/resources/linkedin-comment-strategy-2026
30. Simular.ai — **How to Automate LinkedIn Comments Without Getting…**, **2026-04-15**. https://www.simular.ai/use-cases/linkedin-auto-comment
31. Lara Acosta — **If I had to grow my following to 356k all over again**, **2026-09-03** (creator-growth context; not a comment study). https://www.linkedin.com/posts/laraacostar_if-i-had-to-grow-my-following-to-356k-all-activity-7501241973626994688-TjfH
32. Charlie Hills — **Most people overcomplicate LinkedIn growth**, **2025-06-01**. https://www.linkedin.com/posts/charlie-hills_most-people-overcomplicate-linkedin-growth-activity-7334881419334234112-CBgk
33. Meenal Mehndiratta — **My first real conversation on LinkedIn started with a comment**, **2026-08-24**. https://www.linkedin.com/posts/meenalmehndiratta_my-first-real-conversation-on-linkedin-started-activity-7497610654820913152-j0PK
34. Nicholas Van Slooten — **Build a LinkedIn Comment Manager with Claude Code in 1 hour**, **2026-02-26** (automation example; not endorsed). https://www.linkedin.com/posts/nicholas-van-slooten_i-built-a-linkedin-comment-manager-with-claude-activity-7432830954789867520-nwoO
35. Maryam Farrukh — **Does Jasmin Alić, Lara Acosta, or Luke Matthews have a secret ingredient?**, **2024-08-31**, actual Jasmin/Lara replies quoted in archetypes. https://www.linkedin.com/posts/maryam-khan-130046319_does-jasmin-ali%C4%87-lara-acosta-or-luke-matthews-activity-7235787645979648001-FHyE

36. Justin Welsh — **4 unconventional tactics to skyrocket LinkedIn growth**, **2024-07-20** (CEA/value-add commenter). https://justinwelsh.me/essays/4-unconventional-tactics-to-skyrocket-linkedin-growth
37. Justin Welsh — **People on the internet say wild things**, **2025-08-13** (comment as redirecting energy). https://www.linkedin.com/posts/justinwelsh_people-on-the-internet-say-wild-things-activity-7361362880258088960-Wz1N
38. Ruben Hassid — **Using AI to comment is the worst LinkedIn advice**, **2026-06-26** (voice dictation, anti-slop). https://www.linkedin.com/posts/ruben-hassid_using-ai-to-comment-is-the-worst-linkedin-activity-7476137182659764224-OP0b
39. Ruben Hassid — **I gained 331,689 followers this year**, **2025-10-20** (historical volume claim; not a safe quota). https://www.linkedin.com/posts/ruben-hassid_i-gained-331689-followers-this-year-or-activity-7385902677341278208-Q6yB
40. Muhammad Ayan — **It took me 18 months to figure out how to grow on LinkedIn with AI**, **2026-01-17**. https://www.linkedin.com/posts/ai-ayan_it-took-me-18-months-to-figure-out-how-to-activity-7418230314407387136-ZcSs
41. Muhammad Ayan — **The Claude playbook for LinkedIn growth in 2026**, **2026-06-17**. https://www.linkedin.com/posts/ai-ayan_the-claude-playbook-for-linkedin-growth-in-activity-7472968851593474048-AE7T
42. Matt Barker — **97,338 impressions. 30,360 impressions. No, not from posts. But from comments**, **2025-08-24**. https://www.linkedin.com/posts/mattjbarker1_97338-impressions-30360-impressions-activity-7365276089008533504-17_H
43. Matt Barker — **I wish someone told me this YEARS before…**, **2026-03-25**. https://www.linkedin.com/posts/mattjbarker1_i-wish-someone-told-me-this-years-before-activity-7442555508160598016-Cusi
44. Matt Barker — **Sometimes I’ll read a post I enjoy…**, **2025-07-10**, poll n=538. https://www.linkedin.com/posts/mattjbarker1_sometimes-ill-read-a-post-i-enjoy-but-i-activity-7348923513644163073-f37W
45. Adam Robinson — **Stop overcomplicating LinkedIn**, **2026-05-09**. https://www.linkedin.com/posts/retentionadam_stop-overcomplicating-linkedin-if-i-didnt-activity-7458931857800380417-iTd7
46. Chris Donnelly — **We analysed over 1m LinkedIn posts in 2025**, **2026-01-05**. https://www.linkedin.com/posts/donnellychris_2025-linkedin-vs-2026-linkedin-activity-7413926556948926464-xpf2
47. Chris Donnelly — **I’ve posted on LinkedIn every day for 3 years**, **2026-01-18**. https://www.linkedin.com/posts/donnellychris_ive-posted-on-linkedin-every-day-for-3-years-activity-7418637642159931392-nIbr
48. Sam Browne — **LinkedIn Update [SEPT 2026]**, **2026-09-02**. https://www.linkedin.com/posts/sam-browne_linkedin-update-sept-2026-use-this-new-activity-7500718207930982400-piFo

### Limitations / unresolved items

* I found no transparent, peer-reviewed 2026 dataset measuring outbound-comment profile-view conversion, author-size treatment effects, or an optimal number of comments/day.
* The reported ContentLab 78%/42% and Linda Brubaker 4× claims lack a primary report in the accessible source; they remain unverified.
* Richard van der Blom’s large-sample claims are valuable creator research but the accessible posts do not expose the full methods or model; report them as directional.
* The requested named creators (Justin Welsh, Ruben Hassid, Muhammad Ayan, Matt Barker, Adam Robinson, Chris Donnelly, Sam Browne, Ethan Mollick) do not all publish accessible, attributable comment examples in the search results. I included verifiable material for Chris Donnelly’s account team, Ethan Mollick, and the other named creators where a primary post was found; I did not fabricate missing quotes. The tool should treat creator names as inspiration sources, not as evidence that every named person endorses a particular framework.

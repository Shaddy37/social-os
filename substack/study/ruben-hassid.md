# Ruben Hassid / How to AI: evidence-based study

**Research date:** 2026-11-06. **Scope note:** “VERIFIED” means I opened the linked page/API record on that date. “INFERRED” is my analysis. I did not use paywalled text beyond the public preview; paid status is reported from the API.

## 1. FIRST POSTS + BREAKOUT

### The first Substack post

- **VERIFIED:** The earliest post returned by the post record is **“How fast AI moves.”**, published **May 25, 2025**, URL: [ruben.substack.com/p/past](https://ruben.substack.com/p/past). The API record has `previous_post_slug: null`, title, date, audience `everyone`, 142 reactions, 20 comments, 7 restacks, and 787 words. Source opened: [post API](https://ruben.substack.com/api/v1/posts/past), seen 2026-11-06.
- **VERIFIED:** Ruben calls it “my first Substack” and says he migrated a previous list of **56,000+ subscribers**. He asks readers to forward it to a friend. Same post/source.
- **VERIFIED:** The next earliest posts are **“How Socrates prompts ChatGPT.”** (June 1, 2025; [URL](https://ruben.substack.com/p/socrates-and-ai)), **“How to not prompt.”** (June 8, 2025; [URL](https://ruben.substack.com/p/prompt-maker)), and **“How to make AI battle for you.”** (June 15, 2025; [URL](https://ruben.substack.com/p/fight)). Their opened API records show `previous_post_slug` links forming this exact chain. Sources: [Socrates API](https://ruben.substack.com/api/v1/posts/socrates-and-ai), [Prompt Maker API](https://ruben.substack.com/api/v1/posts/prompt-maker), [Battle API](https://ruben.substack.com/api/v1/posts/fight), seen 2026-11-06.

### “Use AI before it uses you” memory

- **DISPROVED as a first-post title:** No opened archive source gives that title. The closest verified wording is the publication tagline **“Master AI before it masters you.”** The About page explicitly says the tagline “kind of suggests” fear of replacement, while the first post ends with the same idea in different wording. Sources: [About](https://ruben.substack.com/about) and [first post](https://ruben.substack.com/p/past), seen 2026-11-06.
- **INFERRED:** The memory likely blends the tagline with the first post’s “AI of the past” argument; it is not evidence that a launch article had that title.

### Why the launch post worked (free post, fully opened)

- **VERIFIED structure:** It opens with a relatable correction: a friend believes ChatGPT cannot search the web. It then explains that readers are using an outdated mental model, runs an **old-versus-new** tour of ChatGPT, Claude, Gemini, Perplexity, Midjourney, Synthesia, Gamma and Opus Clip, and ends with a direct “forward this to a friend” CTA. [Full free post](https://ruben.substack.com/p/past), seen 2026-11-06.
- **VERIFIED promise:** The subtitle is “People think they know AI, but they are talking about an AI of the past.” The implied payoff is a current, practical reset of familiar tools.
- **VERIFIED opening lines:** “I was talking to a friend the other day…” followed by her claim that “ChatGPT can’t search the web.” These are short, conversational, and immediately establish a problem.
- **VERIFIED length:** 787 words in API metadata; free; 142 reactions, 20 comments, 7 restacks. [API](https://ruben.substack.com/api/v1/posts/past), seen 2026-11-06.
- **INFERRED why it worked:** It combined a mass-audience misconception, a broad comparative scan, concrete before/after bullets, and a low-friction sharing request. It was not a personal origin story or a technical tutorial; it was a useful “catch up now” briefing.

## 2. TOP POSTS

### Engagement table

**VERIFIED limitation:** The requested archive JSON URLs with `limit`/`offset` returned HTTP 400 in this research environment. The bare [top endpoint](https://ruben.substack.com/api/v1/archive?sort=top) did return top-ranked records, but its long response was truncated by the web reader. I therefore opened individual API records for the strongest visible candidates. The table below is **not claimed to be a complete top 25**; it is the largest reliable, individually verified set I could assemble from the public records.

| Date | Title | Subtitle | Reactions | Comments | Restacks | Words | Access |
|---|---|---|---:|---:|---:|---:|---|
| 2026-04-19 | [Claude For Dummies.](https://ruben.substack.com/p/claude-for-dummies) | If you never opened Claude, start here: | 2,604 | 157 | 295 | 3,550 | Free |
| 2026-04-09 | [Cowork.](https://ruben.substack.com/p/claude-cowork-20) | If you don’t code, you must know Claude Cowork: | 2,563 | 3,405 | 262 | 3,877 | Free |
| 2026-02-18 | [Claude.](https://ruben.substack.com/p/claude) | How to set up Claude the right way (so you actually stop going back to ChatGPT). | 2,247 | (API record not fully visible) | 224 | 2,575 | Free |
| 2026-01-21 | [I am just a text file.](https://ruben.substack.com/p/i-am-just-a-text-file) | Or on “How AI is better at being me than me.” | 1,328 | 49 | 128 | 2,859 | Paid preview; remainder paywalled |
| 2026-07-29 | [27 Claude tips after 1,800 hours.](https://ruben.substack.com/p/1800-hours-of-claude) | My 27 Claude tips that aren’t in any tutorial. | 1,235 | 8 | 103 | 2,218 | Paid preview; remainder paywalled |
| 2026-02-04 | [Quit ChatGPT.](https://ruben.substack.com/p/quit-chatgpt) | I haven’t opened ChatGPT in the last 30 days because of Claude Cowork: | 673 | 162 | 59 | 1,506 | Free |
| 2026-07-01 | [How to set up Claude Cowork.](https://ruben.substack.com/p/learn-80-of-claude-cowork-in-20-minutes) | Forget the other Claude. Focus on this one: | 807 | (API record not fully visible) | 91 | (record opened; long post) | Free |
| 2025-12-24 | [10,000 followers in 17 days.](https://ruben.substack.com/p/from-49-to-10000-followers-in-17) | Linkedin is easy. So easy I grew this account to 10,000 followers in 17 days, with AI. | 780 | 187 | 81 | 2,978 | Paid preview; remainder paywalled |
| 2025-10-12 | [Anything.](https://ruben.substack.com/p/master) | How I master 80% of (virtually) anything. Using AI. | 444 | 32 | 47 | 964 | Paid preview; remainder paywalled |
| 2026-10-30 | [Clauned.](https://ruben.substack.com/p/claude-jacking) | How to reverse engineer anything in one Claude prompt: | 398 | 44 | 34 | 1,786 | Paid preview; remainder paywalled |
| 2026-10-23 | [One Claude.](https://ruben.substack.com/p/one) | How to use the new Claude, from beginner to pro: | 380 | (not individually opened) | 36 | (not individually opened) | Paid preview |
| 2025-07-06 | [How to prompt ChatGPT with context engineering.](https://ruben.substack.com/p/context) | The right context beats the right prompt. | 380 | 59 | 49 | 2,194 | Free |
| 2026-01-04 | [Replaced.](https://ruben.substack.com/p/replaced) | 47 jobs AI will replace. And the psychology of who survives. | (not individually opened) |: |: |: | Paid |
| 2025-07-27 | [How to (actually) set up your ChatGPT.](https://ruben.substack.com/p/settings) | No one gave you the correct settings before using ChatGPT. So I will. | 245 | 7 | 26 | 1,244 | Paid preview |
| 2025-06-08 | [How to not prompt.](https://ruben.substack.com/p/prompt-maker) | But use the Prompt Maker instead. | 234 | 16 | 25 | 555 | Free |
| 2025-08-03 | [How much should you spend on AI?](https://ruben.substack.com/p/spend) | $20? $200? $2,000? October 2025 benchmark. | 227 | 9 | 26 | 1,378 | Paid preview |
| 2026-10-16 | [777](https://ruben.substack.com/p/taste) | Never ask AI for taste. | not individually opened |: |: |: | Paid |
| 2025-06-22 | [How ChatGPT makes you dumb.](https://ruben.substack.com/p/how-chatgpt-makes-you-dumb) | But only if you make this mistake (& how to avoid it). | 171 | 34 | 24 | 2,194 | Free |
| 2025-10-05 | [Search.](https://ruben.substack.com/p/search) | How to (best) search with AI. PS: it’s not with ChatGPT. | 156 | 10 | 19 | 2,015 | Paid preview |
| 2025-07-20 | [16 chatgpt myths.](https://ruben.substack.com/p/16-chatgpt-myths) | No, ChatGPT does not “read” the entire internet. | 152 | 114 | 22 | 1,309 | Free |
| 2025-05-25 | [How fast AI moves.](https://ruben.substack.com/p/past) | People think they know AI, but they are talking about an AI of the past. | 142 | 20 | 7 | 787 | Free |
| 2025-06-15 | [How to make AI battle for you.](https://ruben.substack.com/p/fight) | A step-by-step guide to make ChatGPT & Claude fight for truth. | 126 | 27 | 12 | 1,214 | Free |
| 2025-06-01 | [How Socrates prompts ChatGPT.](https://ruben.substack.com/p/socrates-and-ai) | Self-Ask Prompting: or the Socratic way of prompting ChatGPT. | 127 | 5 | 4 | 850 | Free |
| 2025-09-07 | [Image.](https://ruben.substack.com/p/imagine) | AI make images. But only one AI is right for you. | 100 | 11 | 10 | 1,102 | Free |

**Source for all individually loaded metrics:** each linked post’s public `/api/v1/posts/{slug}` record, opened 2026-11-06. `audience: everyone` is reported as Free; `only_paid` as paid/preview. “-” means not available from the opened record, not zero.

### Six strong free posts, read from the public body

1. **[How fast AI moves.](https://ruben.substack.com/p/past): 787 words, free.** Title pattern: plain declarative thesis. Subtitle states the misconception. Opening: a friend says ChatGPT cannot search; Ruben says he was shocked; then reframes the reader as stuck in the past. Structure: old/new comparisons across eight tools. Visuals: the API body contains no visible image descriptions, but the About page explicitly defines the format as screenshots and arrows. Ending: forward it to a friend and subscribe. [Opened post/API and About, 2026-11-06.]
2. **[How Socrates prompts ChatGPT.](https://ruben.substack.com/p/socrates-and-ai): 850 words, free.** Title pattern: recognizable person + tool/action. Opening invokes a Steve Jobs quote, then moves into a technical paper. Structure: define Self-Ask; give a copyable prompt; demonstrate three examples; end with a mission/share CTA. Visual/prompt role: the prompt itself is the product; examples make an abstract method concrete. Ending asks readers to forward/subscribe. [Opened post/API, 2026-11-06.]
3. **[How to not prompt.](https://ruben.substack.com/p/prompt-maker): 555 words, free.** Title pattern: negation/contrarian “How to…”. Opening challenges the premise that readers should learn prompting; offers his free Prompt Maker instead. Structure: explain tool, UI steps, LinkedIn-hook example, newsletter example, marketing interlude. Visuals: screenshots of GPT/model outputs are referenced in the body; the prompt is paired with copy/paste instructions. Ending uses a deliberately self-aware “annoying marketing” paragraph and subscribe CTA. [Opened post/API, 2026-11-06.]
4. **[How to make AI battle for you.](https://ruben.substack.com/p/fight): 1,214 words, free.** Title pattern: vivid metaphor + reader benefit. Opening positions ChatGPT and Claude as competing “friends”; explains confirmation bias. Structure: use case boundaries, ChatGPT first, Claude critique, head-to-head, evergreen three-step framework, hallucination explanation, copyable prompts. Visuals: screenshots/side-by-side outputs are explicitly narrated in the body. Ending: share/subscribe with humorous personal aside. [Opened post/API, 2026-11-06.]
5. **[How ChatGPT makes you dumb.](https://ruben.substack.com/p/how-chatgpt-makes-you-dumb): 2,194 words, free.** Title pattern: alarming contrarian claim softened by “only if…”. Opening cites an MIT study and gives a striking recall statistic; then admits study limitations. Structure: problem → caveats → “delay then augment” thesis → productivity evidence → six workflows → meta reveal that ChatGPT wrote part of it → ChatGPT co-author sign-off. Visuals: research figures/screenshots are referenced; workflows are prompt-centered. Ending is a transparent human/AI collaboration and subscribe/share CTA. [Opened post/API, 2026-11-06.]
6. **[Claude For Dummies.](https://ruben.substack.com/p/claude-for-dummies): 3,550 words, free.** Title pattern: familiar “For Dummies” promise. Opening quantifies the gap (“98.75%” have not tried Claude), tells experienced users to skip, and asks beginners to save/share. Structure: what Claude is; Claude vs ChatGPT; pricing; three Claudes; how to talk; strengths/weaknesses; three terms; 10 first-week actions; test drive. Visuals: dozens of UI screenshots/steps are embedded in the rendered article; API body explicitly references screenshots of Tesla analysis, Excel, menus and artifacts. Ending offers free/paid paths and more guides. [Opened article/API, 2026-11-06.]

## 3. TITLE + SUBTITLE PATTERNS

**VERIFIED source corpus:** [2025 sitemap](https://ruben.substack.com/sitemap/2025) and [2026 sitemap](https://ruben.substack.com/sitemap/2026), opened 2026-11-06; individual API records above confirm dates/engagement. The sitemap route lists titles but not dates or metrics, so pattern counts below are a **manual count of the visible title lists, not a claim about every post ever**.

| Pattern | Visible examples | Manual count / engagement signal |
|---|---|---|
| One-word / short word ending in a period | “Opus.”, “Detection.”, “Diagram.”, “Generic.”, “Restore.”, “Rude.”, “Motion.”, “Certified.”, “Limits.”, “Privacy.” | Common in visible 2025-26 lists (roughly 15+). Mixed results: “Claude.” is 2,247 reactions; “Anything.” 444; “Image.” 100. **INFERRED:** a strong visual brand device, not inherently high engagement. |
| Emoji / symbol title | “🪞 Mirror.”, “🍌 Pro.”, “🎙️ Flow.”, “777” | At least three emoji-led examples plus symbol title. Engagement varies; API top feed contains “777” but metric not individually loaded. |
| “How to…” | “How to prompt ChatGPT with context engineering.”, “How to train your own ChatGPT.”, “How to (actually) set up your ChatGPT.”, “How to set up Claude Cowork.” | One of the most recurrent forms. Verified examples range 260-807 reactions; “How to set up Claude Cowork” is 807 and “context engineering” 380. |
| Number / quantified promise | “16 chatgpt myths.”, “10,000 followers in 17 days.”, “27 Claude tips after 1,800 hours.”, “5.”, “777” | Fewer visible titles but often strong promise: 10,000 followers = 780 reactions; 27 tips = 1,235. |
| Contrarian / reversal | “How ChatGPT makes you dumb.”, “I hate agents.”, “Quit ChatGPT.”, “Replaced.”, “Stop paying for AI courses.”, “Bubble-Burst.” | Repeated across both sitemaps. Verified high performers include Quit ChatGPT (673), while “How ChatGPT makes you dumb” has unusually high comments (34 reactions-to-comments mix; 114 comments for “16 myths”). |
| Tool + beginner framing | “Claude For Dummies.”, “Claude.”, “Cowork.”, “How to set up Claude.” | The strongest visible titles tend to pair a simple tool name with a very specific subtitle. **INFERRED:** title simplicity is compensated by subtitle precision. |

**INFERRED:** The clearest engagement association in this sample is not a title category alone; it is a concrete, urgent promise tied to a current tool/job (“Claude For Dummies,” “Cowork,” “Quit ChatGPT”) and/or a measurable outcome (“27…1,800 hours,” “10,000…17 days”). Causality is not established.

## 4. BRANDING + VISUALS

- **VERIFIED name/tagline:** Publication: **How to AI**. Current homepage hero: “Stop feeling behind on AI. I test the tools on my own screen, then show you exactly where to click. Copy it, and be the one at work everyone asks about AI.” Profile bio in API: “Master AI before it masters you.” Sources: [homepage](https://ruben.substack.com/), [About](https://ruben.substack.com/about), post API metadata, seen 2026-11-06.
- **VERIFIED colours/type:** API publication theme uses orange `#FF6719` as accent/background-pop, white web background, and serif presets (`Lora` headings, `Spectral` body). Source: any opened post API record (themeVariables), e.g. [Claude For Dummies API](https://ruben.substack.com/api/v1/posts/claude-for-dummies), seen 2026-11-06.
- **VERIFIED logo:** Publication logo URL in API: `https://substack-post-media.s3.amazonaws.com/public/images/9a3613a3-5ea8-47b5-b97f-2d9b50848e99_900x900.png`. The API identifies it as the How to AI logo; image fetch itself was refused by the text reader, so I do not invent a visual description. Seen 2026-11-06.
- **VERIFIED cover method:** Ruben says “All of my blog covers are made with Midjourney”; for a sample he starts from a polished mirror-column image, uses a style reference, runs about 40 generations, then uses Canva to change orange to his own HEX pink. Source: [Image.](https://ruben.substack.com/p/imagine), opened 2026-11-06.
- **VERIFIED cover style evidence:** Covers are 16:9 image assets, mostly generated/edited visual art rather than screenshots or text-heavy thumbnails. The opened Image post gives “grandmother knitting” as an earlier cover prompt and a mirror column as the current cover concept. API cover palettes repeatedly show saturated pink/orange/blue accents. **INFERRED:** consistency comes mainly from aspect ratio, colour treatment and AI-art editorial illustration, not a fixed repeated subject.
- **VERIFIED in-post visuals:** About says the newsletter is “step-by-step instructions, with screenshots and arrows.” Opened posts repeatedly narrate UI screenshots, side-by-side model outputs, prompt boxes, videos and screen recordings. The Claude/Cowork article explicitly uses screenshots of menus, folders, files, Excel, artifacts and outputs. Sources: [About](https://ruben.substack.com/about), [Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies), [Cowork](https://ruben.substack.com/p/claude-cowork-20), seen 2026-11-06.
- **VERIFIED code/prompts:** Code blocks and copy/paste prompt blocks are central in “Socrates,” “Battle,” “Context,” and “Claude For Dummies.” GIF use was not established in the opened sources; do not state that he regularly uses GIFs.

### Cover-image references (15 URLs from opened API records)

1. `https://substack-post-media.s3.amazonaws.com/public/images/373870e3-955e-48bf-af98-cd209ebb5193_1600x900.png`: first post
2. `https://substack-post-media.s3.amazonaws.com/public/images/91bbbcbd-0ea2-41bf-a3ea-4234aaa949e9_1600x900.png`: Socrates
3. `https://substack-post-media.s3.amazonaws.com/public/images/f1f53a5f-cb33-4053-b722-a76fad5032cf_1600x900.png`: Prompt Maker
4. `https://substack-post-media.s3.amazonaws.com/public/images/de4a1c83-4f19-4e99-8a61-c93503e38aa3_1260x900.png`: Battle
5. `https://substack-post-media.s3.amazonaws.com/public/images/82c4002e-507f-422d-b363-387f9e7e4c90_1600x900.png`: ChatGPT makes you dumb
6. `https://substack-post-media.s3.amazonaws.com/public/images/a1ffe683-815a-49f7-8661-adcf25170fef_1600x900.png`: Custom GPT
7. `https://substack-post-media.s3.amazonaws.com/public/images/15a55b9a-1ad7-451b-9081-0db14c7fd25d_1600x900.png`: Context
8. `https://substack-post-media.s3.amazonaws.com/public/images/d96fb46b-ae21-4378-a9ac-e2f21199619e_1600x900.png`: 16 myths
9. `https://substack-post-media.s3.amazonaws.com/public/images/dc36588e-378c-41a4-b6ab-ed184cfdbc80_2400x1260.png`: settings
10. `https://substack-post-media.s3.amazonaws.com/public/images/59c4077d-b6cc-45e9-a108-e805bc5414e1_2400x1260.png`: spend
11. `https://substack-post-media.s3.amazonaws.com/public/images/d045d8b3-0f5b-4d53-a08e-667eb156fb72_2400x1260.png`: ChatGPT 5
12. `https://substack-post-media.s3.amazonaws.com/public/images/7400072a-e372-4bc6-8766-7a741013584e_1600x900.png`: Image
13. `https://substack-post-media.s3.amazonaws.com/public/images/10e2bcdf-3b4c-4564-b80b-bd5546263c99_2400x1260.png`: Quit ChatGPT
14. `https://substack-post-media.s3.amazonaws.com/public/images/dbc34beb-4173-483e-99d0-827616ed95ab_2400x1260.png`: Claude
15. `https://substack-post-media.s3.amazonaws.com/public/images/6de3f1c4-a150-4f8e-ba74-04d6b6d85d9d_2400x1260.png`: Claude For Dummies

## 5. ABOUT PAGE, WELCOME, OFFER

- **VERIFIED audience/description:** About calls it a **free weekly newsletter on the “how” of “AI”**, aimed at people who feel AI is something only others are good at. It promises step-by-step instructions with screenshots/arrows and says two emails per week can keep readers ahead. Source: [About](https://ruben.substack.com/about), seen 2026-11-06.
- **VERIFIED subscribe promise:** The About page says the goal is to help readers “master AI before it masters you”; individual free articles ask readers to save/apply/share and subscribe. The first post explicitly says the newsletter remains free. Sources: [About](https://ruben.substack.com/about), [first post](https://ruben.substack.com/p/past), seen 2026-11-06.
- **VERIFIED paid offer/price:** The public paid page says **$200/year**. Benefits listed in the opened [How to start](https://ruben.substack.com/p/upgrade): Monday 23-minute AI 101 live course; Wednesday/Friday deeper live cohorts; recordings; a Circle community with 4,500+ members; a direct LinkedIn connection; and $17,000+ of negotiated AI-tool discounts. It is a paid page; only the public text/preview was used. Seen 2026-11-06.
- **VERIFIED subscriber counts:** Homepage showed **“Over 1,000,000 subscribers”** when opened 2026-11-06: [homepage](https://ruben.substack.com/). Historical counts in opened posts: 57,000+ in June 2025 ([Socrates](https://ruben.substack.com/p/socrates-and-ai)); 238,000+ in January 2026 ([I am just a text file](https://ruben.substack.com/p/i-am-just-a-text-file)); 290,000+ in February 2026 ([Claude](https://ruben.substack.com/p/claude)); 950,000 free subscribers in the paid offer ([How to start](https://ruben.substack.com/p/upgrade)). These are snapshots, not a time series.
- **Welcome email:** No public welcome-email body was found. The closest verified offer is the July 2026 Cowork post, which says new subscribers receive a free library of his Claude Skills; source [Cowork setup](https://ruben.substack.com/p/learn-80-of-claude-cowork-in-20-minutes), seen 2026-11-06. Marked as evidence of a stated welcome gift, not the full email text.

## 6. CADENCE + FORMAT

- **VERIFIED cadence claim:** About says “free weekly newsletter,” while several newer posts say “twice a week”; the February Claude article says “290,000+ people read this twice a week.” Sources: [About](https://ruben.substack.com/about), [Claude](https://ruben.substack.com/p/claude), seen 2026-11-06. **INFERRED:** the operating cadence evolved from weekly at launch to approximately twice weekly by 2026.
- **VERIFIED schedule pattern:** The archive shows posts on varying weekdays (for example, June 1 Sunday, June 8 Sunday, June 15 Sunday; later posts include Feb 4 Wednesday, Feb 18 Wednesday, Apr 9 Thursday, Apr 19 Sunday). No single day is guaranteed. Sources: the linked post APIs, seen 2026-11-06.
- **Last six calendar months count:** **NOT ESTABLISHED.** The sitemap lists titles but not dates, and the archive JSON pagination routes (`offset`/`limit`) returned HTTP 400; the archive page reader exposed only a partial current window. I will not invent monthly counts. What is verified is a dense 2026 stream and the twice-weekly description above. Source failures observed 2026-11-06: [archive JSON with offset](https://ruben.substack.com/api/v1/archive?sort=new&offset=0&limit=50) and [archive old view](https://ruben.substack.com/archive?sort=old).
- **Recurring formats:** VERIFED repeated formats include beginner guides (“For Dummies,” “Start”), tool setup, model/tool comparisons, numbered myths/tips, contrarian essays, and creator-growth case studies. Sources: [2025 sitemap](https://ruben.substack.com/sitemap/2025), [2026 sitemap](https://ruben.substack.com/sitemap/2026), opened 2026-11-06.
- **Notes:** A public Notes profile exists; opened search result shows Notes used for short practical warnings and links. Source: [Substack Notes profile](https://substack.com/@ruben/notes), seen 2026-11-06. Exact posting frequency was not established.
- **Chat/podcasts:** The paid offer includes a member chat/community; post APIs show completed text-to-speech audio on several free posts and “podcast” fields, but no evidence that an independent podcast is a primary recurring format. Sources: [paid offer](https://ruben.substack.com/p/upgrade), [post API](https://ruben.substack.com/api/v1/posts/past), seen 2026-11-06.

## 7. GROWTH STORY

- **VERIFIED pre-Substack engine:** About says Ruben’s first LinkedIn ChatGPT post was Dec 7, 2022, reached 1.5M impressions, 7,000+ likes and 1,000+ comments; he then posted twice daily, going from 8,000 to 800,000+ LinkedIn followers and over 1B online reach. [About](https://ruben.substack.com/about), seen 2026-11-06.
- **VERIFIED newsletter launch:** He launched Substack with a migrated 56,000+ list on May 25, 2025 and asked readers to forward the first post. [First post](https://ruben.substack.com/p/past), seen 2026-11-06.
- **VERIFIED sharing/referral loop:** The launch post asks forwarding to a friend; later posts repeatedly say sharing is the newsletter’s growth engine and report 1,000+ shares. Sources: [launch](https://ruben.substack.com/p/past), [Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies), [You can’t beat AI](https://ruben.substack.com/p/how-to-beat-ai-once-it-inevitably), seen 2026-11-06.
- **VERIFIED recommendation/word-of-mouth claim:** In the Claude article he says some readers came from LinkedIn but “most” subscribed because someone they trusted sent them an article. [Claude](https://ruben.substack.com/p/claude), seen 2026-11-06.
- **VERIFIED milestone:** A LinkedIn post says he went from **56,000 to 126,000 email subscribers in 90 days (+125%)**, while focusing on being useful to a selected few. [LinkedIn post](https://www.linkedin.com/posts/ruben-hassid_i-went-from-56000-to-126000-email-subscribers-activity-7363238275718742016-PAFS), seen 2026-11-06.
- **VERIFIED LinkedIn acquisition:** In 2024 he publicly promoted a free newsletter to 37,385 subscribers from LinkedIn. [LinkedIn post](https://www.linkedin.com/posts/ruben-hassid_your-favorite-creators-repurpose-their-content-activity-7205877208727318531-IN8I), seen 2026-11-06.
- **VERIFIED EasyGen connection:** Ruben describes EasyGen as an AI SaaS/“ghostwriter” for LinkedIn posts, built from the system he used to grow his own account. External interview sources say he grew from a few hundred to 400,000 followers using it and that LinkedIn was the main source of business/community. Sources: [Networkist interview](https://www.thenetworkist.io/p/ruben-hassid), [Net Influencer interview](https://www.netinfluencer.com/ruben-hassid-easygen-ai-meets-linkedin/), [AI Tool Report podcast summary](https://www.theaireport.ai/articles/how-to-use-ai-to-grow-on-linked-in-with-ruben-hassid), seen 2026-11-06.
- **VERIFIED content testing:** In the Networkist interview he says 80% of LinkedIn content uses winning concepts and 20% is experimentation (“spaghetti theory”), and he checks LinkedIn analytics for highest-engagement posts. [Interview](https://www.thenetworkist.io/p/ruben-hassid), seen 2026-11-06.
- **INFERRED growth model:** LinkedIn attention → free, practical how-to article → forwarding/recommendation → paid community/tools/discounts, with EasyGen as a related product and proof of his distribution expertise. The funnel is supported by the sources above; the causal contribution of any one tactic is not isolated.

## 8. VOICE MECHANICS (for learning, never copying)

Short quotations below are each under 25 words; total is under 10 quotes. Sources opened 2026-11-06.

1. **VERIFIED opening rhythm:** “I was shocked.”: [launch post](https://ruben.substack.com/p/past). Short standalone reaction after a reader-recognizable problem.
2. **VERIFIED reader directness:** “Save this guide.”: [Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies). Imperative plus time-boxed action.
3. **VERIFIED compression:** “A chatbot answers. An agent does.”: [I hate agents](https://ruben.substack.com/p/what-the-f-is-an-agent). Parallel two-sentence definition.
4. **VERIFIED arrow mechanic:** “→ Claude working for you.”: [Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies). Arrows turn abstract categories into scan-friendly takeaways.
5. **VERIFIED self-aware CTA:** “That’s it. I finished the annoying marketing snippet.”: [Prompt Maker](https://ruben.substack.com/p/prompt-maker). Names the sales interruption instead of hiding it.
6. **VERIFIED lower-case/parenthetical looseness:** “How to not prompt.”: [Prompt Maker](https://ruben.substack.com/p/prompt-maker). Lowercase title and parentheses make a formal tutorial feel conversational.
7. **VERIFIED reader framing:** “You and I don’t know what’s best between ChatGPT & Claude.”: [Battle](https://ruben.substack.com/p/fight). Puts author and reader on the same side.
8. **VERIFIED ending signature:** “Humanly yours, Ruben.”: [first post](https://ruben.substack.com/p/past). A recurring human stamp after AI/tool-heavy content.

**INFERRED mechanics:** very short paragraphs; frequent one-line pivots; direct “you”; parenthetical asides; arrows/checkmarks; numbered sections; copyable prompts; explicit “save/share/subscribe” interruptions; and a recurring human-vs-machine contrast. The lesson is the underlying reader clarity and evidence-to-action sequence, not the surface punctuation or phrases.

## 9. LESSONS FOR SHADAB

1. **Start with the reader’s current misconception, not your biography.** Ruben’s first post opens with a friend’s wrong belief and immediately fixes it ([launch](https://ruben.substack.com/p/past)).
2. **Make the promise measurable or operational.** “27 tips after 1,800 hours,” “10,000 followers in 17 days,” and “For Dummies” tell the reader what they will get ([top posts/API records](https://ruben.substack.com/api/v1/archive?sort=top)).
3. **Use a subtitle to remove ambiguity.** A simple title like “Claude.” is paired with a precise setup promise and reached 2,247 reactions ([Claude API](https://ruben.substack.com/api/v1/posts/claude)).
4. **Teach through a sequence, not a pile of tips.** Strong free posts repeatedly use problem → explanation → numbered steps → examples → test drive/CTA ([Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies); [Battle](https://ruben.substack.com/p/fight)).
5. **Give the reader an artifact to use immediately.** Prompts, templates, checklists and UI click paths are the payload ([Socrates](https://ruben.substack.com/p/socrates-and-ai); [Context](https://ruben.substack.com/p/context)).
6. **Show the actual work and limits.** Ruben says he tests on his screen and includes screenshots/arrows; he also admits when a model is weak ([About](https://ruben.substack.com/about); [Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies)).
7. **Build distribution into the article.** Ask for one concrete share/forward after delivering value; Ruben did this from post one and repeats it ([launch](https://ruben.substack.com/p/past); [Claude For Dummies](https://ruben.substack.com/p/claude-for-dummies)).
8. **Use a consistent visual system, not identical images.** Ruben’s covers vary in subject but share 16:9 AI-art production, orange/pink treatment and a consistent publication theme ([Image](https://ruben.substack.com/p/imagine); API theme metadata).
9. **Let the newsletter be free enough to spread and paid enough to deepen.** Ruben’s public offer keeps written guides free while charging for live courses, chat and discounts ([How to start](https://ruben.substack.com/p/upgrade)).
10. **Test formats against actual engagement, but do not confuse correlation with causation.** His interview describes an 80/20 split between winning concepts and experiments ([Networkist](https://www.thenetworkist.io/p/ruben-hassid)); Shadab should track reactions/comments/restacks over a meaningful sample.
11. **Distribution can precede the newsletter.** Ruben’s LinkedIn audience and migrated list were established before Substack ([About](https://ruben.substack.com/about); [launch](https://ruben.substack.com/p/past)). Shadab can use daily Notes and his product-building footprint to create demand before publishing a long article.
12. **Be transparent about AI’s role without outsourcing taste.** Ruben openly says ChatGPT co-wrote parts of “How ChatGPT makes you dumb” and then explains his human review ([post](https://ruben.substack.com/p/how-chatgpt-makes-you-dumb)).

### Do not copy Ruben’s signature

- Do not copy “Master AI before it masters you,” “Humanly yours,” his exact arrow/checkmark habits, or his lowercase/period title look.
- Do not recreate his cover prompts, pink/orange visual treatment, or “Claude For Dummies” framing as a disguise.
- Do not reproduce his personal anecdotes, claims, exact prompts, or paid-offer language word-for-word.
- Do not present Ruben’s current model/tool opinions as timeless; his archive itself shows rapid revisions and reversals (for example, the Cowork setup changing from files/folders to Skills/Projects).
- Do not infer that one viral article caused growth; the evidence shows a multi-year LinkedIn, list migration, sharing and product ecosystem.

## 10. Seen in a browser (Brain, Nov 6, 2026)
- Archive (top): white site, serif headlines, orange Subscribe button. Every cover is text-free on black: an old engraving-style figure (a child reading a book, a chimp next to an old TV, a girl holding a flower, a figure on a chair) tinted orange-red, with the topic's logo inside the scene (the Claude starburst as the flower and on the TV screen; AI logos as pearls in a shell). A few break the pattern (a pixel-art gold coin) but keep black + orange.
- "Can you detect AI?" (Jul 22): 743 likes, 11 comments, 63 restacks.
- Inside "Claude For Dummies.": no cover image at the top, the text starts at once ("98.75% of all humans have never tried Claude. / Not even once."), then an orange-bar callout for pros, a bullet list, then full-width real Claude screenshots with a centred one-line caption under each. A table-of-contents rail on the left.
- The mid-scroll subscribe pop-up shows his face, the one-liner and "Over 1,000,000 subscribers".
- Latest posts (archive data, Nov 6): Money. (Nov 6), Stop sending slop. (Nov 3), Clauned. (Oct 30), Who writes this? (Oct 27, how he writes the newsletter with Claude Code and GitHub), One Claude. (Oct 23). About 2 a week, at 03:55 UTC, each with a 1-hour headline test on 20% of readers.

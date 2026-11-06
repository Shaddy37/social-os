# Charlie Hills / MarTech AI: Substack study

**Research date:** 6 November 2026. **Scope:** public Substack pages, Substack’s public archive JSON, Charlie’s own archive/site, and public interviews/Notes. `VERIFIED` means I opened the linked source on the research date. `INFERRED` means a reading of the verified evidence, not a claim Charlie made. I read only the publicly visible/free portions of posts marked Paid.

## 1. FIRST POSTS + BREAKOUT

### Earliest posts I could verify

The 2023 sitemap route returned HTTP 404. The 2024 sitemap opened and lists the early titles, but does not expose dates or links in its extracted text ([2024 sitemap](https://charliehills.substack.com/sitemap/2024), verified). I therefore resolved the earliest titles to their individual pages where possible:

| Date | Exact title | URL | Access / evidence |
|---|---|---|---|
| 18 Feb 2024 | **Coming soon** | [post](https://charliehills.substack.com/p/coming-soon) | VERIFIED: page says “Feb 18, 2024” and “This is MarTech AI”; Paid label. |
| 17 Apr 2024 | **Free vs. Paid AI Marketing Tools** | [post](https://charliehills.substack.com/p/free-vs-paid-ai-marketing-tools) | VERIFIED: public search result opened and page metadata says Apr 17, 2024. |
| 30 Apr 2024 | **AI writes my newsletter for me...** | [post](https://charliehills.substack.com/p/ai-writes-my-newsletter-for-me) | VERIFIED: page metadata says Apr 30, 2024; subtitle “I cut my writing time by 80% with Perplexity.” |
| 19 Jun 2024 | **How I write viral LinkedIn posts...** | [post](https://charliehills.substack.com/p/how-i-write-viral-linkedin-posts) | VERIFIED: page metadata says Jun 19, 2024. |
| 29 Aug 2024 | **How I create infographics with AI...** | [post](https://charliehills.substack.com/p/how-i-create-infographics-with-ai) | VERIFIED: page metadata says Aug 29, 2024. |
| 13 Oct 2024 | **LinkedIn newsletters aren't worth it...** | [post](https://charliehills.substack.com/p/linkedin-newsletters-arent-worth) | VERIFIED: page metadata says Oct 13, 2024; subtitle “Why I stopped writing mine with 16k+ subscribers.” |
| 3 Nov 2024 | **Want more reach?** | [post](https://charliehills.substack.com/p/want-more-reach-1e0) | VERIFIED: page metadata says Nov 03, 2024; 6 reactions and 1 comment shown. |
| 16 Nov 2024 | **44,742 followers in under 11 months…** | [post](https://charliehills.substack.com/p/44742-followers-in-under-11-months) | VERIFIED: page metadata says Nov 16, 2024; a $15/month community CTA is visible. |
| 29 Dec 2024 | **Your LinkedIn Banner.** | [post](https://charliehills.substack.com/p/your-linkedin-banner) | VERIFIED: page metadata says Dec 29, 2024. |

**Breakout evidence.** There is no opened source that attributes a single Substack post as *the* breakout post. The strongest defensible timeline is a milestone acceleration:

* VERIFIED ([growth Note, 17 Nov 2025](https://substack.com/@charliehills/note/c-178270073)): Charlie reported 15,839+ subscribers and $8,497 revenue; he said 48% of subscribers came from Notes, one repurposed LinkedIn Note drove 1,910 subscribers, he published weekly, and he paywalled content older than two weeks.
* VERIFIED ([newsletter-signups post, 2 Mar 2025](https://charliehills.substack.com/p/how-i-get-20-newsletter-signups-every)): he reported 3,600+ subscribers and 20+ signups/day, driven by Sunday LinkedIn lead-magnet posts, a custom LinkedIn profile link, and CTAs.
* VERIFIED ([growth Note, 25 Apr 2026](https://substack.com/@charliehills/note/c-248271662)): he reported going from 0 to 50k+ with Notes, iteration, deleting fluff and repeating for a year. This is a self-report, not independently audited.
* VERIFIED ([Charlie’s About page](https://charliehills.ai/about)): it records 75k newsletter readers on 27 Sep 2026 and says he began posting daily on LinkedIn on Christmas Day 2023.

**INFERRED:** the clearest Substack takeoff was between the 15,839 reported in Nov 2025 and 50k+ reported in Apr 2026, not a demonstrably viral long-form article. The evidence points to a distribution system (Notes + LinkedIn + lead magnets + recommendations) rather than one article causing the step-change.

## 2. TOP POSTS

### Top 25 by the opened `sort=top` archive

The endpoint returned a JSON object with `posts`, not the bare array described in the brief. The requested `offset` form returned HTTP 400, but cursor pagination worked by following the API’s returned `nextCursor` (the cursor query key had to be URL-encoded as `c%75rsor` for the web fetcher). I opened the first 25 records in that ranked stream on 6 Nov 2026. Counts are the API’s `reaction_count` and `comment_count`; word counts are API `wordcount`; `everyone` is shown as **Free**, `only_paid` as **Paid**. Source: [top API page](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6), [top page 7-12](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6&c%75rsor=eyJvZmZzZXQiOjZ9), [top page 13-18](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6&c%75rsor=eyJvZmZzZXQiOjEyfQ==), [top page 19-24](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6&c%75rsor=eyJvZmZzZXQiOjE4fQ==), and [rank 25](https://charliehills.substack.com/api/v1/archive?sort=top&limit=1&c%75rsor=eyJvZmZzZXQiOjI0fQ==) (all VERIFIED).

| Rank | Date | Title | Subtitle | Reactions | Comments | Words | Free / paid | URL |
|---:|---|---|---|---:|---:|---:|---|---|
| 1 | 22 Mar 2026 | Claude Code (Beginner → Advanced) | The non-developer’s guide to Claude Code | 316 | 21 | 5,745 | Paid | [post](https://charliehills.substack.com/p/claude-code-beginner-advanced) |
| 2 | 22 Feb 2026 | The 9 prompts behind my 200k LinkedIn system | My complete AI system for LinkedIn content | 230 | 15 | 5,983 | Paid | [post](https://charliehills.substack.com/p/the-9-prompts-behind-my-linkedin) |
| 3 | 18 Jan 2026 | How 3 “ugly” graphics got me 480k impressions | Copy my exact process before this gets saturated. | 235 | 23 | 1,986 | Paid | [post](https://charliehills.substack.com/p/the-ai-image-hack-taking-over-linkedin) |
| 4 | 8 Feb 2026 | I fired my team and hired Claude Opus 4.6 | The complete guide to Skills, Cowork, and Plugins. | 169 | 29 | 2,621 | Paid | [post](https://charliehills.substack.com/p/i-fired-my-team-and-hired-claude) |
| 5 | 10 May 2026 | Claude Code (for normal people) | It’s f*cking easy. I’m not even a developer. | 160 | 5 | 1,412 | Paid | [post](https://charliehills.substack.com/p/claude-code-for-normal-people) |
| 6 | 30 May 2026 | The Free AI Resource Vault (100+ prompts, skills, workflows & guides) | Everything I’ve ever made, free. Subscribe and it unlocks below. | 213 | 368 | 352 | Free | [post](https://charliehills.substack.com/p/resource) |
| 7 | 27 Sep 2026 | Claude Opus 5.5 = your motion designer | How to create studio-quality motion from one prompt | 105 | 3 | 2,366 | Paid | [post](https://charliehills.substack.com/p/claude-code-motion-graphics) |
| 8 | 28 Jun 2026 | NotebookLM + Claude Code | How to clone your mentors and the skills they teach. | 155 | 10 | 2,694 | Paid | [post](https://charliehills.substack.com/p/notebooklm-claude-code) |
| 9 | 8 Mar 2026 | How to quit ChatGPT | (and take everything with you) | 143 | 11 | 1,858 | Paid | [post](https://charliehills.substack.com/p/claude-code-cowork-the-complete-guide) |
| 10 | 11 Jan 2026 | AI slop | The internet split in two. Which side are you publishing to? | 102 | 41 | 2,766 | Paid | [post](https://charliehills.substack.com/p/ai-slop) |
| 11 | 25 Jan 2026 | I broke up with ChatGPT (it’s over) | The AI stack you built in 2025 is already obsolete. | 156 | 61 | 3,225 | Paid | [post](https://charliehills.substack.com/p/i-broke-up-with-chatgpt) |
| 12 | 26 Apr 2026 | The 17 Claude skills behind 350k followers | Clone all of them in 60 seconds | 130 | 9 | 2,396 | Paid | [post](https://charliehills.substack.com/p/the-simple-350k-follower-ai-content) |
| 13 | 5 Apr 2026 | How I use every Claude feature (and how to set them up) | The complete breakdown across Chat, Cowork, and Code. | 127 | 2 | 8,468 | Paid | [post](https://charliehills.substack.com/p/how-i-use-every-claude-feature-and) |
| 14 | 21 Jun 2026 | How to run Claude Code (for free) | The 8-step system to run AI on your own machine | 93 | 8 | 2,035 | Paid | [post](https://charliehills.substack.com/p/how-to-run-claude-code-for-free) |
| 15 | 12 Apr 2026 | Design in Claude Code (not Canva or Figma) | Most people stop at Gemini. There are three more levels above it. | 125 | 12 | 2,317 | Paid | [post](https://charliehills.substack.com/p/design-in-claude-code-not-canva-or) |
| 16 | 23 Aug 2026 | Give me 10 minutes. I’ll teach you 80% of Claude Code. | Everything I’ve learned in 173 days. | 100 | 13 | 4,791 | Paid | [post](https://charliehills.substack.com/p/give-me-10-minutes-ill-teach-you) |
| 17 | 16 Aug 2026 | HTML > MD | Ask Claude to show you. | 67 | 19 | 2,281 | Paid | [post](https://charliehills.substack.com/p/html-md) |
| 18 | 31 May 2026 | Claude (actually) replaced my video editor | How I edit every YouTube video with Claude Code | 109 | 18 | 1,616 | Paid | [post](https://charliehills.substack.com/p/claude-code-killed-video-editors) |
| 19 | 15 Mar 2026 | Claude + Cowork | The full setup guide | 112 | 13 | 3,314 | Paid | [post](https://charliehills.substack.com/p/claude-cowork) |
| 20 | 18 Apr 2026 | Anthropic just dropped Claude Design | Is it a Lovable killer? | 111 | 6 | 1,395 | Paid | [post](https://charliehills.substack.com/p/anthropic-just-dropped-claude-design) |
| 21 | 9 Aug 2026 | Delete your CLAUDE.md | Anthropic deleted 80% of their own instructions. | 192 | 31 | 2,508 | Free | [post](https://charliehills.substack.com/p/delete-your-claudemd) |
| 22 | 2 Aug 2026 | 100% humanised text (with AI) | How I (ethically) hacked Substack’s AI detector | 94 | 25 | 1,631 | Paid | [post](https://charliehills.substack.com/p/i-hacked-substacks-ai-detector) |
| 23 | 17 May 2026 | Build your 1st AI agent in Claude Code (10 minutes) | 6 steps for non-developers (no coding required) | 100 | 1 | 956 | Paid | [post](https://charliehills.substack.com/p/build-your-1st-ai-agent-in-claude) |
| 24 | 19 Apr 2026 | How I built a 2nd brain with AI | Full system: Obsidian + Claude Code + iMessage. | 95 | 4 | 2,452 | Paid | [post](https://charliehills.substack.com/p/how-i-built-a-2nd-brain-with-ai) |
| 25 | 26 Jul 2026 | Hermes Agent (Beginner → Advanced) | How I run my business from WhatsApp with Hermes. | 79 | 9 | 3,357 | Paid | [post](https://charliehills.substack.com/p/hermes-agent-beginner-advanced) |

**Important reading of the ranking (INFERRED):** this is Substack’s `sort=top` stream, not a claim that reaction count alone determines rank. For example, the free Resource Vault ranks above some higher-reaction items because comments/restacks and Substack’s ranking logic likely matter. Do not treat this as a causal performance model.

### Six strong free/public portions read

All six below were opened. “Free portion” means the text returned before the paywall; I did not bypass a paywall.

1. **[Claude Code (for normal people)](https://charliehills.substack.com/p/claude-code-for-normal-people)**: VERIFIED, 10 May 2026, 1,412 words, Paid. Title uses an audience-reassuring parenthetical and blunt profanity; subtitle makes a contrarian ease claim. Opening: “6 weeks ago, I co-wrote a newsletter about Claude Code. / I called it ‘Beginner to Advanced’. / I was the beginner…” Structure: personal status change → plain-English definition → six-feature promise → video alternative → “1. Setup” with four ways to run Claude. It ends the free preview with “You’ve read the first two parts. The rest is in my archive” and a “Ways we can work together” list. Visuals: video embed/YouTube alternative is explicitly offered; no image/table is visible in the opened free text. Approx length: short-to-medium, with 1,412-word API total.

2. **[NotebookLM + Claude Code](https://charliehills.substack.com/p/notebooklm-claude-code)**: VERIFIED, 28 Jun 2026, 2,694 words, Paid. Title is tool-pair + promise; subtitle is a transformation (“clone your mentors and the skills they teach”). Opening three lines: “I fed 300 Steven Bartlett episodes into Claude Code and NotebookLM. / It interviewed me on my business and my content. / Every answer cited the exact episode it came from.” Structure: dramatic result → reader problem (“You already follow the right people”) → why generic advice fails → two modes (mentor and skill) → numbered steps and “Ways we can work together.” A reader-supported publication sentence appears before the paywall; preview ends with a complete “Here’s what’s below” outline. Visual/table evidence is not present in the opened text; the post is operational and prompt-led rather than table-led.

3. **[Claude (actually) replaced my video editor](https://charliehills.substack.com/p/claude-code-killed-video-editors)**: VERIFIED, 31 May 2026, 1,616 words, Paid. Title uses parenthetical intensifier and a provocative replacement claim; subtitle states the practical job. Opening three lines: “Last week I asked if you wanted my Claude Code video editing workflow. / 102 of you voted. 91% said yes. / To the 9% who said no or wanted a different topic, sorry.” Structure: audience poll → result proof (zero-to-3k YouTube subscribers/350k+ views) → six-step workflow → tool explanation → install commands → paywall. The visible portion includes a numbered list and fenced shell commands, a video offer, a poll, and a “Ways we can work together” ending. It has a clearly designed conversion logic: proof first, then copyable setup, then archive upsell.

4. **[How AI infographics generated 7.5M+ impressions](https://charliehills.substack.com/p/how-ai-infographics-generated-75m)**: VERIFIED, 29 Mar 2026, Paid. Title is quantified outcome + mechanism; subtitle says “The SaaS behind them launches today.” Opening three lines: “A few months ago, I wrote a newsletter called ‘How 3 ‘ugly’ graphics got me 480k impressions.’ / I shared three methods… / Thousands of you tried them.” Structure: links back to prior issue → saturation diagnosis → 7.5M/2.2M reach proof → Vislo product launch → five-step workflow; visible preview gives Step 1 in detail and three creation approaches (describe, paste a post, upload reference image). It uses real metrics, a product name, step-by-step lists, and a feature matrix-like set of approaches. Ends with “You’ve read the first two parts. The rest is in my archive,” followed by a below-the-paywall outline and founding pricing.

5. **[HTML > MD](https://charliehills.substack.com/p/html-md)**: VERIFIED, 16 Aug 2026, 2,281 words, Paid. Title is a compact technical contrast; subtitle is a direct command. Opening three lines: “I say the same two words to Claude 12+ times in one day. / ‘Show me.’ / The work existed. I just couldn’t see it…” Structure: quantified personal audit → explanation of “Claudish” wall-of-text output → Markdown-in/HTML-out rule → linked prior issue → two concrete HTML prompts → free live-event CTA → paywall. Visual use is intrinsic to the argument: he says “Show me,” asks Claude to render/open HTML, and describes a calendar grid, coloured chips, legend and timed table. The opened text references screenshots/outputs but the fetcher did not expose their image pixels; do not infer their exact design.

6. **[I hacked Substack’s AI detector](https://charliehills.substack.com/p/i-hacked-substacks-ai-detector)**: VERIFIED, 2 Aug 2026, 1,631 words, Paid. Title is an ethically framed hack; subtitle repeats the detector angle. Opening three lines: “I’m quite nervous about publishing this edition. / Building in public opens you up to a lot of potential criticism and AI has been my shield this entire time. / I’m writing this newsletter (without AI).” Structure visible before paywall: vulnerability and disclosure → AI’s role in his career → promise of a workflow that gets “100% human generated text with AI” → welcome. The visible portion does not expose his tests/results/workflow because those are below the paywall; see section 4 for the verified platform facts and the boundary of Charlie’s claim.

**Cross-post structure (INFERRED from these six):** recurring pattern is a result-led hook, a personal confession or proof point, a numbered operating system, a concrete example/prompt/command, then either a reader-supported sentence and/or a hard archive/paywall boundary. At 1,400-8,468 API words, “long-form” varies substantially; the promise stays narrow even when the implementation is long.

## 3. THE GIFS AND VISUALS

### What is verified

* The API explicitly labels many cover assets as `.gif`, including the covers for [Claude = your graphic designer](https://charliehills.substack.com/api/v1/archive?sort=new&limit=1), [LinkedIn + Claude](https://charliehills.substack.com/api/v1/archive?sort=new&limit=6), [Claude Opus 5.5 = your motion designer](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6&c%75rsor=eyJvZmZzZXQiOjZ9), [Give me 10 minutes](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6&c%75rsor=eyJvZmZzZXQiOjEyfQ==), [HTML > MD](https://charliehills.substack.com/api/v1/archive?sort=top&limit=1&c%75rsor=eyJvZmZzZXQiOjE2fQ==), and [Delete your CLAUDE.md](https://charliehills.substack.com/api/v1/archive?sort=top&limit=6&c%75rsor=eyJvZmZzZXQiOjE4fQ==). In the API these are `cover_image` fields, so the verified placement is the post cover/thumbnail-not an assertion that every GIF is also inline.
* Charlie’s [23-edition archive](https://charliehills.ai/newsletter) describes a weekly visual/AI-systems publication and shows a simple card/list archive. His [“Record a skill” issue](https://charliehills.substack.com/p/record-a-skill-in-claude) explicitly says the system builds every AI infographic on his profile, “GIFs and all.”
* The API’s `coverImagePalette` repeatedly reports dark navy/blue plus warm orange/terracotta and pale peach for older/high-performing covers; recent blue-dominant covers include `Vibrant [23,75,208]` and older visual covers include orange/blue mixes. **INFERRED:** the visual system is highly consistent in warm orange/terracotta against dark navy/blue, with occasional bright blue/yellow accents. The palettes are machine-reported; I did not claim exact on-image font/layout from palette data.
* The publication API record exposes the logo image, author image, `hero_text: “Weekly AI content strategy that (actually) works.”`, and brand background `#009B50`: [API record](https://charliehills.substack.com/api/v1/archive?sort=new&limit=1). The public [Substack chat page](https://charliehills.substack.com/chat) also exposes the logo and Charlie avatar image URLs. The wordmark displayed in the page text is **MarTech AI**. Exact logo lettering/font was not separately verified from the image pixels.

### Cover-image URLs collected from the opened API

These are direct public `cover_image` values, not invented CDN links (VERIFIED, 6 Nov 2026). Save them as references if desired:

1. `https://substack-post-media.s3.amazonaws.com/public/images/db3ff4e4-b40a-42b5-81c2-9d729e1b958c_1456x1040.png`: Claude Code Beginner → Advanced
2. `https://substack-post-media.s3.amazonaws.com/public/images/cade2842-5a0c-40f3-bf2d-a17c4271a3d6_1456x1040.png`: 9 prompts
3. `https://substack-post-media.s3.amazonaws.com/public/images/1ebdd56e-038c-4ad2-bae0-f3f5ae934e1c_1456x1040.png`: ugly graphics
4. `https://substack-post-media.s3.amazonaws.com/public/images/bb7ffaa8-cfd5-41d2-9fd5-69735f51c4e0_1456x1040.png`: fired team
5. `https://substack-post-media.s3.amazonaws.com/public/images/3dc2c4bf-60a3-4437-b6d5-5e0fa62b769d_1456x1040.png`: Claude Code normal people
6. `https://substack-post-media.s3.amazonaws.com/public/images/ab60843c-6702-4b5b-9ae1-deb882955d72_1456x1040.png`: Resource Vault
7. `https://substack-post-media.s3.amazonaws.com/public/images/afc04e64-e7dc-4fc7-8794-48084d693381_896x640.gif`: Opus motion designer
8. `https://substack-post-media.s3.amazonaws.com/public/images/920e72dd-9a4d-4dff-87f5-21c39afbf0f0_1456x1040.png`: NotebookLM + Claude Code
9. `https://substack-post-media.s3.amazonaws.com/public/images/16cb9c4b-5084-4f78-b2f8-f4f24c3c6759_1456x1040.png`: How to quit ChatGPT
10. `https://substack-post-media.s3.amazonaws.com/public/images/f9f8f5db-a045-474a-85af-fd766b5e45dc_1456x1040.png`: AI slop
11. `https://substack-post-media.s3.amazonaws.com/public/images/bd6576be-8b5a-4959-a2af-94a8c6f77f2d_1456x1040.png`: I broke up with ChatGPT
12. `https://substack-post-media.s3.amazonaws.com/public/images/94e98e8b-5a58-40c3-b7bd-1c345b3afc98_1456x1040.png`: 17 Claude skills
13. `https://substack-post-media.s3.amazonaws.com/public/images/cb3b5875-4701-4b79-b031-715fa5798f47_1456x1040.png`: every Claude feature
14. `https://substack-post-media.s3.amazonaws.com/public/images/9f7e850c-7cdd-4be6-a894-037d4186b57b_1456x1040.png`: run Claude Code for free
15. `https://substack-post-media.s3.amazonaws.com/public/images/5d364503-7cfc-4ac2-8bc9-c4903553abde_896x640.gif`: Give me 10 minutes

**Visual limitation:** the web fetcher exposed API metadata and text but could not render the binary GIF/PNG pixels. Therefore “GIF cover exists,” dimensions, URL, palette and placement are VERIFIED; exact frame-by-frame GIF content, typography, logo placement, and whether Charlie’s face appears in each asset are not claimed as verified here.

## 4. MUST READ: “100% humanised text (with AI)”

### What Charlie claims (VERIFIED as a claim; free portion only)

The page is [I hacked Substack’s AI detector](https://charliehills.substack.com/p/i-hacked-substacks-ai-detector), whose API title is **100% humanised text (with AI)** and subtitle is **How I (ethically) hacked Substack’s AI detector**. It is dated 2 Aug 2026, marked Paid, 1,631 words, 94 reactions and 25 comments in the API. The free portion says:

* he is nervous because AI has been his shield;
* this particular newsletter is written “without AI,” which he says is unusual;
* AI helped him share his thoughts and may be why he is where he is;
* he says he found a way that “generates 100% human generated text with AI,” with the workflow “at the bottom of this issue.”

The complete test design, prompts, measured outputs and workflow are below the public paywall and were not opened. Thus there is no verified evidence in the opened free portion for exactly what text variants he tested, what score each received, or how many runs were done.

### Is there a real Substack detector? **Yes: independently verified**

* VERIFIED [Substack Help, updated 26 Oct 2026](https://support.substack.com/hc/en-us/articles/50891130623508-How-can-I-detect-AI-on-Substack): Substack’s **Scan for AI text** uses Pangram to assign a percentage estimate of human-written versus AI-assisted text. It applies to posts/Notes published on or after 21 Jul 2026, and is available in Substack Reader web, iOS, Notes, comments and replies (with some surface limitations). It is not a binary proof of authorship.
* VERIFIED [Substack founder Chris Best, 21 Jul 2026](https://post.substack.com/p/against-claudefishing): the feature is an estimate and Pangram can detect whether AI was used to make text, not whether a human exercised care or whether AI was merely used as a source; Substack says it is imperfect. Publishers can scan drafts, add a “How I make this” statement, and report/remove mistaken scans.
* VERIFIED [Substack’s follow-up](https://on.substack.com/p/how-writers-are-reacting-to-substacks) and [The Verge](https://www.theverge.com/ai-artificial-intelligence/968855/substack-pangram-ai-detecting-tool): the tool launched via Pangram and was controversial because detector labels can produce false positives/over-simplify mixed human/AI work.

### Practical conclusion for Shadab

**VERIFIED:** a real Substack/Pangram scan exists. **NOT VERIFIED:** Charlie’s full experiment or his “100%” result, because the crucial section is paywalled and the detector is probabilistic. **INFERRED:** a human-first workflow with original experiences, dictation, concrete edits and transparent process is safer than trying to “beat” a percentage; no detector score can certify that writing “reads fully human.”

## 5. ABOUT PAGE, OFFER, MONEY

### Positioning and reader

VERIFIED [Substack About](https://charliehills.substack.com/about): “I help creators and marketers get more done with AI.” MarTech AI shares the actual prompts, tools and workflows he uses “every week, for free.” A free subscription unlocks a **Free Resource Vault** with 100+ prompts, guides, cheat sheets and tool stacks, updated most days. VERIFIED [Charlie’s newer About](https://charliehills.ai/about): he describes the publication as a weekly newsletter on practical AI marketing systems, for marketers and founders, and says everything taught comes from systems he runs.

### Subscriber count

* VERIFIED **75,000**: [Charlie’s About page](https://charliehills.ai/about), seen 6 Nov 2026, says “75,000 subscribers” and its timeline says 75,000 read MarTech AI on 27 Sep 2026.
* VERIFIED **over 78,000**: the [Substack home](https://charliehills.substack.com/), seen 6 Nov 2026, displays “Over 78,000 subscribers.”
* VERIFIED **75,000** also appears on [Work With Me](https://charliehills.ai/work-with-me), seen 6 Nov 2026.

These are different live counters/roundings and dates; do not flatten them into one historically exact count. For a current screenshot-level answer, the Substack home is the strongest direct source: **over 78,000**.

### Free vs paid

VERIFIED API records show many `audience: only_paid` posts, but the direct public [subscribe page](https://charliehills.substack.com/subscribe) did not expose a public price in the opened text. I therefore do **not** invent a newsletter price. Free benefits are explicit: weekly public/free posts in the About copy and the Resource Vault. Paid posts promise full archives, complete prompts, workflows, and “Ways we can work together” sections; the free preview frequently stops after the first two parts.

The Nov 2024 post [44,742 followers in under 11 months](https://charliehills.substack.com/p/44742-followers-in-under-11-months) advertises a separate community at **$15/month** (templates/prompts, live Q&A, WhatsApp support); this is not evidence of the current MarTech AI subscription price.

### Sponsors / Work With Me

VERIFIED [Work With Me](https://charliehills.ai/work-with-me): sponsors can place products in the newsletter or partner across LinkedIn, Instagram, X and YouTube. Reader description: marketers/founders who use AI daily and want practical systems. Listed partners include Claude, Perplexity, Zapier, Notion, Airtable, Stan, Teachable and Higgsfield. The process is form → proposal/price/contract/payment link → sign and book; usage is fixed-period, not perpetual.

I did not find a clearly labeled sponsor block in the six post bodies opened. Do not assume every post has one. One 2025 teaching post ([How to master LinkedIn in 2025](https://charliehills.substack.com/p/how-to-master-linkedin-in-2025)) explains sponsored content as a monetisation method and gives a generic $200-$2k+ range, but that is advice in the article, not Charlie’s current rate card.

### Work with me / cohort

VERIFIED [AI OS for LinkedIn](https://charliehills.ai/aios), seen 6 Nov 2026: a six-week live cohort, two weeks installing his system into a participant’s Claude Code/Codex, then a 30-Day Posting Challenge; it promises voice/brand files, 120+ graphic templates, six recorded weekly calls, lifetime system ownership and three months of updates. Public price is **$1,500 over six weeks**; January 2027 is stated as $3,000. His Note says the founding cohort starts 9 Nov and doors close 8 Nov ([Note](https://substack.com/@charliehills/note/c-376590543)).

## 6. CADENCE + FORMAT

### Last six complete calendar months (May-October 2026)

The opened individual pages/API establish this Sunday cadence (all VERIFIED):

| Month | Verified dated editions found | Count |
|---|---|---:|
| May | 3, 10, 17, 24, 31 May | 5 |
| June | 7, 14, 21, 28 Jun | 4 |
| July | 5, 12, 19, 26 Jul | 4 |
| August | 2, 9, 16, 23, 30 Aug | 5 |
| September | 6, 13, 20, 27 Sep | 4 |
| October | 4, 11, 18, 25 Oct | 4 |

Total: **26 weekly newsletter editions** located for May-October. The Resource Vault landing post on 30 May is a separate free lead-magnet/pinned resource page, so it is not counted as an additional Sunday edition. **INFERRED:** the operating cadence is weekly, usually Sunday morning around 09:58 UTC in the API timestamps; exact local send time is not claimed.

The [Charlie Hills archive](https://charliehills.substack.com/archive) and [charliehills.ai/newsletter](https://charliehills.ai/newsletter) confirm weekly grouping, with 23 editions in the redesigned archive view as of 6 Nov; that page’s visible “all 23” set is a curated/current archive and does not include every older 2026 API record, so the API + individual pages are the basis for the six-month count.

### Recurring format

VERIFIED recurring elements across opened posts:

* result-led title + one-line subtitle;
* personal first-person proof (“I fed…”, “I asked…”, “I built…”);
* a narrow workflow or system, normally numbered;
* copyable prompts, commands, setup steps and tool names;
* a “If you’re new here…” welcome paragraph;
* a reader-supported publication sentence in some issues;
* a hard archive/paywall transition: “You’ve read the first two parts. The rest is in my archive.”;
* “Here’s what’s below” section map;
* “Ways we can work together” or a cohort/product CTA.

### Notes and the conversion design

VERIFIED [17 Nov 2025 Note](https://substack.com/@charliehills/note/c-178270073): Charlie says 48% of subscribers came from Notes; Notes are treated as discovery and repurposed LinkedIn posts can convert strongly (one reported 1,910 subscribers). VERIFIED [16 Jan 2026 LinkedIn post](https://www.linkedin.com/posts/charlie-hills_i-run-multi-6-figure-creator-business-these-activity-7417883329833623552-1z73): he positions LinkedIn as daily visibility and Substack as weekly depth, and says he gained 11,000+ subscribers from Substack discovery.

The free part is designed to convert by giving a useful result and enough implementation to make the reader want the rest: exact prompts, a command, a miniature workflow, proof metrics, video alternative, and then archive access. **INFERRED:** the conversion unit is not a generic “subscribe for more”; it is “try this now, then unlock the rest/archive.”

## 7. GROWTH STORY

### Verified milestones and explanations

* VERIFIED [Charlie’s About timeline](https://charliehills.ai/about): first AI LinkedIn post on 25 Dec 2023; daily at 5am before work; 10k followers in May 2024 after AI-avatar carousel covers; quit job at 30k in Sep 2024; 100k LinkedIn followers in 466 days in Apr 2025; 250k LinkedIn in Aug 2026; 75k newsletter readers by 27 Sep 2026.
* VERIFIED [MarTech AI growth Note](https://substack.com/@charliehills/note/c-178270073): weekly publication, Notes discovery, a 1,910-subscriber viral Note, paywalling posts older than two weeks, recommendations, and LinkedIn↔Substack cross-pollination; self-reported 15,839 subscribers and $8,497 revenue.
* VERIFIED [20+ signups/day post](https://charliehills.substack.com/p/how-i-get-20-newsletter-signups-every): Sunday LinkedIn lead magnets (prompts/workflows/checklists), comment CTA, LinkedIn Premium custom profile link to newsletter, and a “lead magnet” system.
* VERIFIED [recommendations page](https://charliehills.substack.com/recommendations): Charlie recommends Produced Newsletter, Bunsho, Savvy Snack and Era of the Research Bots. This confirms recommendations were enabled; it does not prove how many subscribers they generated.
* VERIFIED [LinkedIn + Claude post](https://charliehills.substack.com/p/linkedin-claude-my-whole-process): Charlie describes long-form newsletter depth as distinct from his LinkedIn distribution and links the six-week AI OS.
* VERIFIED [Produced Newsletter interview, 29 Jul 2024](https://producednewsletter.substack.com/p/from-a-failed-tech-startup-to-viral-130): interview says he gained 9,643 LinkedIn followers in 128 days and had a weekly newsletter/coaching offer. This is a third-party interview’s account, not a Substack analytics export.
* VERIFIED [Impact of AI Explored podcast, 3 Nov 2026](https://impactofaiexplored.com/blogs/ep53-keeping-up-with-ai-isnt-the-same-as-learning-it): says he started daily LinkedIn posting after frustration in a B2B marketing role, posted on Christmas Day 2023, left employment after nine months, and grew from ~30k to 100k in four/five months after focusing full time.
* VERIFIED [Marketing & AI podcast, 27 Apr 2026](https://themarketingandaipodcast.alitu.com/episode/7ff5971e-0921-4f26-b4f5-5bfaf7877ac9): reports 218k+ LinkedIn followers, 7.5M+ infographic impressions and 50k+ Substack followers at that episode date.

**INFERRED:** Charlie’s acquisition loop is: LinkedIn post/Note or lead magnet → Substack signup → free vault/weekly depth → Notes/discovery/recommendations → paywalled archive and sponsorship/cohort. The loop is directly described in his Note, but the arrow-by-arrow conversion rate is not independently verified.

## 8. VOICE MECHANICS ON SUBSTACK

### Short verified quotes (each ≤25 words)

1. “The fear is the only thing in your way.”: [Claude Code for normal people](https://charliehills.substack.com/p/claude-code-for-normal-people)
2. “You already follow the right people.”: [NotebookLM + Claude Code](https://charliehills.substack.com/p/notebooklm-claude-code)
3. “Every second post has the same whiteboard aesthetic.”: [7.5M infographics](https://charliehills.substack.com/p/how-ai-infographics-generated-75m)
4. “The window to be early is closing.”: [480k graphics](https://charliehills.substack.com/p/the-ai-image-hack-taking-over-linkedin)
5. “Show me.”: [HTML > MD](https://charliehills.substack.com/p/html-md)
6. “Markdown is what goes IN to the model.”: [HTML > MD](https://charliehills.substack.com/p/html-md)
7. “HTML is what should come OUT of it, for you.”: [HTML > MD](https://charliehills.substack.com/p/html-md)
8. “I’m not a developer.”: [Give me 10 minutes](https://charliehills.substack.com/p/give-me-10-minutes-ill-teach-you)
9. “AI slop is a failure of judgment, not a failure of tooling.”: [AI slop](https://charliehills.substack.com/p/ai-slop)
10. “The founder doing every task is the ceiling.”: [I made myself replaceable](https://charliehills.substack.com/p/i-made-myself-replaceable-and-hired)

### Mechanics (INFERRED from the opened posts)

* **Short-line pacing:** a claim gets its own line, often followed by a one-line reversal (“The fear is the only thing in your way”). This creates scrollable beats rather than essay paragraphs.
* **Specificity as credibility:** dates, counts, tools, commands and personal audits appear before advice. The writing says “I ran this” before saying “you should do this.”
* **Friendly bluntness:** parentheticals (“actually”), profanity, emoji and conversational asides reduce the distance between expert and beginner.
* **Escalation:** personal result → diagnosis of the reader’s problem → operating system → exact implementation → test/check → CTA.
* **Visual thinking:** even text-first issues ask the reader to see an output, follow a video, inspect a screenshot, or render an HTML page; this differs from a LinkedIn post’s feed-first hook/slide choreography.
* **Long-form vs LinkedIn:** his Substack keeps the same short, punchy sentence rhythm but adds context, experiments, numbered systems, commands, screenshots/video alternatives and archive maps. His LinkedIn funnel is shorter and distribution-led; his Substack turns a winning topic into a teachable system. The distinction is supported by his own statement that LinkedIn is “daily visibility” and Substack is “weekly depth” ([LinkedIn post](https://www.linkedin.com/posts/charlie-hills_i-run-multi-6-figure-creator-business-these-activity-7417883329833623552-1z73)).

## 9. LESSONS FOR SHADAB

1. **Make the newsletter promise one practical system per issue.** Charlie’s own site states “one AI marketing system every week,” and his About says prompts/tools/workflows used in his business ([home](https://charliehills.ai/), [About](https://charliehills.substack.com/about)). Shadab can make each edition one shippable agent workflow, not a broad AI roundup.
2. **Lead with a measured result or a concrete before/after.** The top stream repeatedly uses outcomes (“480k impressions,” “350k followers,” “7.5M+ impressions”); the post bodies then explain the method. Use Shadab’s own shipping evidence, not Charlie’s numbers.
3. **Give away a complete first win before the paywall.** Charlie’s public previews include real commands, a setup step, a short prompt, or a complete diagnosis, then archive the deeper parts ([video workflow](https://charliehills.substack.com/p/claude-code-killed-video-editors), [HTML > MD](https://charliehills.substack.com/p/html-md)). The reader should succeed before being asked to subscribe.
4. **Use a consistent free-preview boundary.** The recurring “first two parts / rest in archive” pattern is a clear editorial and conversion unit. Label the boundary honestly; never imply the free preview is the whole article.
5. **Build a visual cover system, not a random thumbnail habit.** API covers are often GIFs or 1456×1040 images, with recurring navy/blue and orange/terracotta palette signals. Shadab should define dimensions, type scale, colors and logo rules once, then vary the subject.
6. **Separate Notes from articles.** Charlie’s own funnel says Notes are discovery and weekly newsletters are depth ([growth Note](https://substack.com/@charliehills/note/c-178270073); [LinkedIn distribution post](https://www.linkedin.com/posts/charlie-hills_i-run-multi-6-figure-creator-business-these-activity-7417883329833623552-1z73)). Shadab can keep daily Notes as tests and turn the strongest idea into a weekly article.
7. **Use lead magnets that match the article.** Charlie reported Sunday LinkedIn posts offering prompts, workflows, checklists and guides, plus a profile link to signup ([20+ signups/day](https://charliehills.substack.com/p/how-i-get-20-newsletter-signups-every)). Shadab can attach a repo template, agent checklist or prompt pack to a relevant article.
8. **Show the workflow, not just the conclusion.** Charlie repeatedly includes commands, files, folder trees, steps, tool choices and checks. For AI-agent writing, include the brief, agent plan, tool calls, failure, human review and shipped result.
9. **Use first-person evidence without copying Charlie’s persona.** “I ran this,” “I counted this,” and “here is what broke” create trust. Do not copy his “actually,” flamingo/king-of-orange identity, profanity patterns, orange/navy visual signature or provocative “I fired/replaced” framing-those are his signatures.
10. **Disclose AI use rather than optimize for a detector score.** Substack’s real Pangram tool is probabilistic and Charlie’s full “100%” test is paywalled ([Charlie’s post](https://charliehills.substack.com/p/i-hacked-substacks-ai-detector); [Substack Help](https://support.substack.com/hc/en-us/articles/50891130623508-How-can-I-detect-AI-on-Substack)). Shadab should preserve his own voice through dictation, examples and edits, and add a “How I make this” note if useful.
11. **Create a resource vault only if it can stay useful.** Charlie’s vault is a free signup incentive with 100+ assets and frequent updates ([Resource Vault](https://charliehills.substack.com/p/resource)). Shadab can start smaller-one maintained starter kit beats an unmaintained library.
12. **Treat monetization as a portfolio, not just paid posts.** Verified offers include free vault, archive/paywall, sponsors, recommendations and a six-week $1,500 cohort ([Work With Me](https://charliehills.ai/work-with-me); [AI OS](https://charliehills.ai/aios)). Shadab should choose an offer that matches his build capacity; do not copy Charlie’s prices or cohort promise without comparable proof.

**Bottom line (INFERRED):** The transferable system is not Charlie’s wording or GIF aesthetic. It is the combination of a narrow weekly promise, first-person experiments, useful free proof, explicit implementation, a repeatable visual template, and a Notes/LinkedIn-to-email distribution loop.

## 10. Seen in a browser (Brain, Nov 6, 2026)
- Archive (top): pale blue site, "MarTech AI" wordmark top left, slab-serif headlines, light blue Subscribe button. Covers are text-free painterly scenes in navy and blue with an orange Claude starburst at the centre (a cosmos, a fan of cards, swirling waves, a boardroom), rounded corners.
- His #1 (Claude Code Beginner to Advanced) is co-written with Sabahudin Mrtic and Walid Boulanouar; #4 (I fired my team and hired Claude Opus 4.6) with Sabahudin Mrtic.
- Inside "Give me 10 minutes. I'll teach you 80% of Claude Code.": opens on a dated personal moment ("On the 3rd of March 2026, I opened the terminal, typed "claude", and had no idea what I was doing. 173 days later, it runs (almost) 100% of my content business."), then "I'm not a developer", then a hand-drawn meme (the bell-curve "just tell it what you want" joke) in the first screen.

# What Shadab taught the OS (newest first)

The OS exists to keep learning him (Shadab, Nov 5: "this is what I am building this OS for: to keep improving, to keep understanding me better").
Every agent reads this file before /idea, /design and /caption. When he teaches a new rule, add it here first: the date, his words, the rule, where it is enforced.
Where the last chat stopped: substack/README.md (reusable Substack system; shared identity, voice, native research, assets and scoped learning), with article continuation in substack/HANDOFF-2026-11-06-mvp-v2.md. Instagram remains in instagram/HANDOFF-2026-11-06.md.

## 2026-11-08 (14:29) · Facebook gets its own lane: groups first
- His words: "i wanna target fb more i share a lots in groups and from these groups i get a traffic i am top contributor in many groups ... the views i was getting was from twitter cards they get me 100k views ... i want something like people follows me from groups".
- The rules: Facebook is a groups lane (AGENTS.md law 29). Group pieces are Facebook-native: the X-style card is the gold (about 100,000 views), memes done properly (the Claude limit costume is the bar), facts, experience, knowledge, newsjacking, humor, contrarian max 1 a day and 3 a week. Instagram reels and LinkedIn stills go to his profile only, never into a group; LinkedIn posts in groups did not do well. The full entry and every Facebook lesson from now on: facebook/LEARNED.md.
- Enforced: AGENTS.md law 29, GEMINI.md law 13, facebook/PLAYBOOK.md, facebook/engine/check.mjs, /fb.

## 2026-11-08 (00:11) · The visual tells the topic through its own tool, never the same headline over cards
- His words: "The second post seven setting that turn cloud into your best friend is actually good. But the my cloud knows me better than my friends ... The visuals actually feels like I have already posted some same thing again and again ... if someone go to my profile ... it will look like exactly the same the heading and the same cards. The visuals should convey the real message of the topic ... The visuals should be telling lesson or topic through its visual tool, not just some kind of cards ... the seven setting post, they are different because it is using dark theme and there is a settings toggle button. They are actually looking good. I will post them."
- What went wrong: Nov 6 (spreadsheet), Nov 7 (GIF cards) and the first Nov 8 version (friend card + memory card + prompt list) all used the same frame: a big headline top left, a subline, then cards. Animating the same frame does not make it new.
- The rules: (1) Before /design, ask: what real-world thing IS this topic? Build that thing. Settings post = a settings panel with switches. "Who knows me better" = a TV game show with podiums, LED scores and a flip board. (2) The headline may live inside the scene (a marquee, a screen, a sign) or come at the end as the verdict, not always top left. (3) The layout counts as a repeat (instagram/USED.md rule 7): check the last 5 posts' frames, and never run headline-over-cards again until he asks. (4) The lesson sits in the mechanics: the score (Claude wins how-I-think, the friend wins birthday and haircut) teaches "it only knows what you told it" without a paragraph. (5) A joke format is fine when every "fact" in it is real or plainly a joke: Claude's answers came from his real rules and his Nov 6 correction "stop repeating things"; the friend's lines are jokes; the score is not presented as data.
- Files: posts/2026-11-08-claude-knows-me/src/quiz.html (v3, 20 s, GIF 4.5 MB, starts on the full frame); the card version is in src/retired/. His ClickUp task "Post on LinkedIn: My Claude knows me better than my friends do (Sun Nov 8)" carries the -v3 media.
- Approved as is: posts/2026-11-09-claude-7-settings.
- Enforced: this file, instagram/USED.md rule 7 and the "layouts used up" line.

## 2026-11-07 (night) · A topic he picks is for everyone: research it, don't default to his repo
- His words: "Man, you are not getting it. The topic of these two posts are very very good. My cloud knows me better than my friends do. Cloud setting that turns it into your best friend ... We are choosing common ground. We are not actually talking about my repo only. So go and search what it what these are ... We will talk only when I say it. But for these two posts we have to do a research, we have to do what things we should add. The content. The content is very very important. What should be within the visuals and what should be our hook, what should be our captions. So these are very important things, not just visuals." Then, while Brain waited for his go: "why stopped?"
- What went wrong: he picked the headline "My Claude knows me better than my friends do" and Brain built it as a post about his own OS files (Claude forgets you. 6 files fix it.). He wanted the headline's topic, written for every Claude user.
- The rules: (1) A headline he picks is a topic for everyone. His repo, files and system appear only when he asks for them. (2) Research first, every time: real numbers from polls and studies (each with a source in facts.json), what is true in the product today (help center, checked the day of writing), and what is trending around the topic (viral prompts, news). (3) Content before visuals: 3 hooks with a pick and why, the full post, what goes on the visual, the comment stack, X and Facebook, in one ClickUp doc. (4) When the post is due and he has seen the plan, keep going: "why stopped?" means build it, do not wait on a button. (5) Participation beats information: give copy-paste prompts readers can run and comment on. (6) Two posts on one topic run as a series: the first one's P.S. teases the second. (7) Check the copy against instagram/USED.md too, not only the props: "the story you tell at every wedding" was caught and swapped for "your worst haircut ever".
- Files: posts/2026-11-08-claude-knows-me (now the v3 game show, see the entry above), posts/2026-11-09-claude-7-settings (Claude-style settings panel, 7 switches with real menu paths and FREE/PAID tags, friend meter; dark; GIF 2.2 MB), posts/2026-11-08-claude-6-files-shelved. Media arrive through the robot import (fetch-library, dest posts). ClickUp: the plan doc "2 Claude posts (Sun Nov 8 + Mon Nov 9): research, hooks, visuals, copy" and his tasks "Post on LinkedIn: My Claude knows me better than my friends do (Sun Nov 8)" and "Post on LinkedIn: 7 settings turn Claude into your best friend (Mon Nov 9)".
- Facts worth keeping (checked Nov 7): Elon University, May 2026: 39% of AI companion users say AI understands them better than most people, 31% call it a friend, 27% of US adults online talk to AI about personal things. SMF + Opinium UK, Oct 2026: 1 in 5 use AI for personal advice, 54% of them found it more helpful than friends and family. Anthropic, Apr 2026: about 6% of 1M Claude chats are personal guidance (health 27%, career 26%, relationships 12%, money 11%). Claude: memory on by default on Free and every topic can be edited; monthly recap at Settings > Wellbeing > Reflect (beta); import memory on all plans; search past chats is paid only; Skills on Free with code execution on; free gets 5 Projects; Instructions for Claude apply to every chat; incognito never goes into memory.
- Enforced: this file, instagram/USED.md (rule 6 and the Nov 8 + Nov 9 rows).

## 2026-11-07 · Authority posts too, not only news
- His words: "instead of news make some authority psot some thing like tihs is just an example make claude you best friend like sharing etc like using obsidian something like it i am unable to explain". He picked "My Claude knows me better than my friends do": "2 is looking awesome 3 is also great no worry we will also make the substack aarticle post in mid week".
- The rules: (1) When he asks for an authority post, the topic may be evergreen (a setup, a system, a how-to) instead of a trend under 4 days old. It still has to pass "simple", "his angle" and "formula" in /idea, and W2 (you are using it wrong, here is the system) is the natural fit. (2) NARROWED the same night (entry above): his own OS is valid proof only when he asks for a post about his system. When he does, use real file names, real counts, real quotes from LEARNED.md and REJECTED.md, all in facts.json. Never invent a count. (3) Lead with the reader's habit, his system second: "about me" posts flopped (89 and 136 impressions), while "Most people use Claude like a search bar. Five features turn it into a system that already knows you" got 10,743 (brand/WINNERS.md). (4) Idea 3, "7 Claude settings that turn it into your best friend", was built the same night as posts/2026-11-09-claude-7-settings, with a researched list (Memory, Instructions, Import, Projects, Skills, Search past chats, Wellbeing; CLAUDE.md moved to the builder comment). (5) The Substack OS article moves mid-week, so the same angle never runs on two channels the same day. (6) When he does not answer a hook pick and the post is due, build his recommended hook and say it can be swapped.
- Facts worth keeping: Claude Code can read an AGENTS.md in place of CLAUDE.md (code.claude.com/docs/en/memory), keep CLAUDE.md under 200 lines, free Claude accounts get 5 Projects, Claude memory saves topics as you chat and every topic can be opened and fixed.
- Files: posts/2026-11-08-claude-6-files-shelved (files.html: a repo window where the 6 files open and type, then Claude answers with 6 checks and the draft's first line). Shelved, never posted.
- Enforced: this file, instagram/USED.md (the shelved 6-files row).

## 2026-11-06 (19:00) · No repeats: every post gets new props, jokes and UI cards
- His words: "why using chai too much stop reppeating things please cert are looking great but things are veyr repting avoid this always".
- What went wrong: the first carousels 05 and 06 reused chai, cold chai, the 3 AM clock, the 47-file diff, Claude's limit card, the UPS and rusks, all already in his queue (days 11 to 16, carousel 02). Both were rebuilt the same evening with new things only.
- The rules: (1) A new post never reuses a prop, object, UI card, joke or number from any earlier post, on any lane. (2) instagram/USED.md lists every motif used so far: read it before /idea, add the new post's motifs after. (3) Used up for now: chai of any kind, the 47-file diff, the limit card, the 3 AM clock, the UPS, rusks, the hammock, the robot butler, the smartwatch, "All checks have passed", the 2 AM merge conflict. (4) The only things that repeat: the brand slide, the gradient, the fonts, the handle. (5) Inside a "same template, swap one thing" carousel the repeated line is the format; the swapped things must be new. (6) Carousel 07 (5 free Claude courses, real Claude Academy screenshots) is approved as is: "cert are looking great".
- Enforced: instagram/USED.md, instagram/HANDOFF-2026-11-06.md (rules that never move), this file.

## 2026-11-06 (Substack system integration)
- His correction: "I want a total system in my os for the sub stack"; a fresh agent must know his name, voice, preferences, research method and visuals without this conversation. He approved the researched build and tests: "ok go build and test".
- Implemented route: `substack/README.md`, `/substack`, repo-owned `substack-editor`, PROFILE/VOICE/RESEARCH/VISUALS, typed LEARNING/radar, clean scaffolding and a separate checker. Shared identity/proof remain canonical; no duplicate biography or forced LinkedIn daily loop.
- Scope rules: native reader evidence plus actual work and primary facts, not generic web heat; long-form voice rather than caption geometry; useful graphics with provenance; missing personal stories/screenshots do not block drafting. An MVP is not final gold, riso is not permanently picked, and saved radar data is not a live scan.
- Learning is file-backed, not automatic training. Save actual user edits, scope and approval levels; apply durable corrections to the rule/example. Read `substack/LEARNING.json` and the relevant shared learnings before the next issue. A passing checker is not proof of truth or personal voice.
- Testing record: `data/substack-os-tests.json` records the real original and Substack suite exits. Do not claim a passing old suite or finished account/paste test unless the record shows it.

## 2026-11-06 (16:05) · The OS compounds taste, corrections and proof
- His words: "this whole os is not a random things its improve learn and gets better on each thing get my preference do not hallucinate or make bad things this os is world class os and push all things to os everything so future things get better". He also said Substack is looking great and the first draft is a good MVP.
- Standing rule: this is a persistent editorial and design system, not a pile of unrelated outputs. Read the newest learnings, the lane playbook and approved examples before each new piece. Preserve preferences, corrections, rejected directions, research, sources, finished assets, editable/render source and actual QA results in the repo. When a correction changes a rule, update the relevant playbook and mark the old rule superseded. Never invent facts, screenshots, personal experiences or completed tests.
- What is approved: the current Substack work as a good first MVP, not every untested step or a permanent cover style. Keep improving from that baseline. Personal answers and screenshots are not drafting blockers; genuine screenshots and account testing finish the proof later. Riso remains a working layout choice, with dark photo retained.
- Sunday topic: explain this OS and how Shadab makes the LinkedIn graphics with it, using the actual workflow, files, approved graphics and QA rather than a generic AI-design tutorial. Topic recorded only; no draft, scheduling or assumed Sunday calendar date authorized now.
- Enforced through this file's required reading and substack/HANDOFF-2026-11-06-mvp-v2.md. Success means an artifact and its lessons are recoverable from the repo; a queued import is not a verified push.

## 2026-11-06 (14:20) · Never the same call to action twice, and the Substack wears HIS brand
- His words: "first of all do not repeat same cta always like free ai guides etc". Then, after Brain logged Substack's defaults as his choice: "man you are not getting it make sure to use the my accent color and use proper font of me these are existing as default".
- What went wrong: he listed the theme he saw (SF Pro, white, Substack orange) and Brain wrote it down as his pick. Those were the defaults.
- The rules: (1) No stock ending repeated across pieces ("free AI guides" on every slide or issue is dead). Every ending comes from that piece and never matches the one before. (2) Every surface of the Substack uses his brand: accent magenta #C026D3 (from his gradient #6D28D9 to #C026D3 to #EA580C), Space Grotesk titles and name, DM Sans body, white background, the gradient in the wordmark and banner images, profile-sticker.png as the logo. (3) When he describes what he sees, check whether it is a default before treating it as a decision.
- Files: substack/brand/ (wordmark and email banner, black and white versions).
- Enforced: substack/PLAYBOOK.md sections 3 and 6b.

## 2026-11-06 (afternoon) · Substack: teach the reader, research before writing, the words come from his real life
- His words: "instead of focusing more on myself for substack I am focusing on delivering something valuable to the audience, to the viewers ... something for beginners ... I want them to follow me a reason". Then: "before delivering me anything i dont just want to rely on you i want to read top substack cretors latest top guides ... as we did charlis hills for linkedin impascio for ig ... Do not just hallucinate and guess things." And: "Substack is not what we did previously ... We are focusing on content ... perfect wording ... no AI. It should look like perfectly human".
- Facts he gave: shadabdoai.substack.com is live (named "Shadab Do Ai"), one Note a day for about a week (the same LinkedIn post and GIF), 0 articles. Free until 1,000 to 2,000+ subscribers. 2 articles a week: Wednesday and Sunday. His own build stories 1 or 2 a month. No YouTube: he explains in writing. The goal: authority, a top voice in AI, later sponsorships.
- The rules: (1) Every Substack piece starts from substack/STUDY.md (the sourced research) and substack/PLAYBOOK.md (the rules). (2) Research before writing, every claim with a source, the way Charlie was studied for LinkedIn and Pascio for Instagram. (3) The raw material of an issue is his own words (voice notes or typed answers) plus sourced facts. Never an invented story, feeling or result. (4) He reads every draft out loud before it goes out, and he publishes, never an agent. (5) The Instagram brand-slide promise ("what I built, what broke, what I'd use again") and the bio link title "Free weekly notes" no longer match: new carousels use the new promise (free AI guides, twice a week); existing posts stay as they are.
- Correction: Ruben Hassid's first post was "How fast AI moves." (May 25, 2025, 787 words, 142 likes, launched to 56,000 migrated subscribers). "Use AI before it uses you" was his tagline: "Master AI before it masters you."
- Enforced: substack/PLAYBOOK.md, substack/HANDOFF-2026-11-06-pm.md.

## 2026-11-06 (12:00) · His profile picture is the real-photo sticker, on every social
- His words: "btw a quick thing i choose this profile no need to update existing one but from now on keep this [profile-sticker.png] and i like this profile soo much its now on every social".
- The rules: (1) His profile picture on Instagram, LinkedIn, X, Facebook, Substack and every other social = instagram/library/profile/profile-sticker.png (his real photo, white sticker border, violet to magenta to orange gradient). (2) Every NEW graphic that shows his face (Instagram brand slides, LinkedIn and X bylines, Facebook images, the Substack byline or header) uses this photo, cropped round on the face. (3) Existing posts are NOT re-rendered ("no need to update existing one"). (4) The cartoon (profile-cartoon.png) is retired as profile picture and headshot; it stays only as his character inside comics. (5) Never generate his face: this file is the face.
- Render note: the head.png files in instagram/library/source/car2, car3 and car4 are the old cartoon. Make a new head.png from the sticker for the next carousel. Check any LinkedIn byline photo (headc.png) the same way before reuse.
- Enforced: instagram/PLAYBOOK.md section 2 and 3b, instagram/PROFILE.md, instagram/HANDOFF-2026-11-06.md.

## 2026-11-06 (noon) · Instagram captions are written for search, not Pascio-short
- His words: "one thing i want to modify the caption for ig the captions are impascio style i get it it uses 2 hashtags but hashtags are not important any more i also get it but we need to add keywords in the caption as this is my growing account i need everything to target new accounts in search everywhere ... i dont have followers so caption should be soo soo much optimized for seo keywords, search related keywords proper things each and everything proper set".
- The rule: every Instagram caption follows instagram/PLAYBOOK.md section 5. Line 1 (under 125 characters) names the topic in plain search words plus the hook. The body names everything in the picture (every tool, object, label, number). One context line adds more keywords (solo developers, indie hackers, vibe coders, software developers). Then a save line or a question, then 3 to 5 specific hashtags (Instagram's cap is 5; no numbers-only tags). Plus one alt-text sentence per image. His punchline stays; no keyword stuffing.
- Why: Instagram search matches the words people type against usernames, profile names, captions and hashtags. Adam Mosseri, Dec 18, 2025: hashtags help search but "don't increase your reach", and posts are capped at 5 hashtags (The Verge, Social Media Today).
- Dead: the "1 or 2 short lines + 2 hashtags" caption rule in the Nov 5 entries below and in older copies of PLAYBOOK and /ig.
- Files: instagram/CAPTIONS.md (carousels 02, 03, 04 and days 10 to 18, each with alt text) and library/carousels/CAPTIONS.txt. Copy-ready .txt + ALT-TEXT .txt for each post are on his ClickUp posting task. Days 1 to 8 still wait for his answer on which are bad.
- Enforced: PLAYBOOK.md section 5, .agent/workflows/ig.md step 7.

## 2026-11-06 (midday) · Copy-paste that survives LinkedIn, no artifacts, Facebook as a still
- His words: "can you please make it copy paste ready actully when i paste into to the linkedin it got veyr bad make sure thw way i copy and paste exactly there", then "ok good but from now on avoid making artifacts it costs me money", then "ok need a fb post in png".
- The rules: (1) Never hand him post text to copy out of a chat or a task description: that carries formatting and LinkedIn mangles it. Give plain .txt files, one per piece, numbered in posting order: 1-linkedin-post, 2-first-comment-60s, 3-repost-ask-45min, 4-bonus-comment-3h, 5-x-post, 6-facebook-post, 7-facebook-first-comment. Blank lines in LinkedIn and Facebook files carry U+2800 (an invisible character) so the spacing survives the paste; X files keep normal blank lines. He opens the file, Ctrl+A, Ctrl+C, pastes. (2) No ClickUp artifacts (interactive pages) unless he asks for one: they cost him money. The copy desk made today stays, no more. (3) Facebook gets a static PNG, 4:5, 2160x2700: the final frame of the LinkedIn visual with every motion-only prop (keyboard, cursor) swapped for a DO-style strip (here: 3 steps to the badge plus the honest line). Links go in the first comment, and the image points there.
- Files: posts/2026-11-06-claude-certificates/ and posts/2026-11-07-chatgpt-gifs/, each with copy/, media/ and src/ (robot task fetch-library, which may unzip into posts/ since today), plus facebook.md.
- Next lane: Substack, in a new chat: substack/HANDOFF-2026-11-06.md.

## 2026-11-06 · LinkedIn GIFs: typing, lots happening, like the unslop post
- His words: "for gif my recommedation is in excel style a course name and about course with all links in posts and but animation should be perfect a keyborad style typing for courses name about courses and more animation the animations we put in the unslop posts that was best lots happeing i want same thing for it to". Then: "use claude cert but stop this moving angel" and "make post for chatgpt now make gifs and add uses cases for it or any good thing that people will love".
- The rules: (1) his favourite motion is the unslop one (claudecode world, type-run): things type themselves and many small things move at once. (2) For lists of resources: a real-looking spreadsheet that types every cell (caret, formula bar mirrors it, selection box walks cell to cell, data bars grow, checkboxes tick, links paste with cmd+V, status bar counts, =SUM lands at the end) with a keyboard under it that lights every key pressed. (3) When he asks for links in the post, put them in the body (one link per line) and keep C1 for the extra links. (4) Use-case posts: give the exact prompt for every use case, grouped for fun / for work / for builders, plus the prompt shape that works.
- Files: posts/2026-11-06-claude-certificates (12 free Claude certificates, 31.5 hours, light) and posts/2026-11-07-chatgpt-gifs (8 GIF ideas with prompts, dark, every tile moves in 6 stepped frames). GIF, MP4, posters and the render source (certs.html, gifs.html, frames.mjs) are on his ClickUp task "Post the Claude certificates (Fri) and ChatGPT GIFs (Sat) on LinkedIn".
- Enforced: next LinkedIn GIF starts from these two before any world.

## 2026-11-06 (later) · The gradient is HIS style: one gradient phrase on singles and carousels
- His words: "actually i was meant that as impascio use black and i use gradient liek in single images we made earlier so we should do that for carosuesls too vtw this carousels is great just add logo to macbook do same my theme gradient one for bad and good agetns habits means they are black it looks like impascio so why not use own style like you were doing in 18 single images".
- What went wrong: "forgetting the gradient" (entry below) meant "you FORGOT my gradient", not "forget it". Brain misread it and pushed a "no gradient" rule for a few hours. That rule is dead.
- The rules: (1) every Instagram slide carries ONE violet to magenta to orange gradient phrase, singles AND carousels (class .gr; on a dark photo cover the light .grl version with a soft shadow). (2) No Pascio black highlight bars or black-only labels: black = Pascio, the gradient = Shadab. (3) Carousel 04 "5 tools I use to ship apps solo" is approved. (4) Real objects keep their real logo: the MacBook on the 04 cover got the Apple logo on its lid. (5) The profile-picture headshot rule in the entry below still holds (the picture itself is the sticker photo since Nov 6, 12:00).
- Files: carousels 02, 03 and 04 re-rendered with the gradient, in instagram/library/carousels/ (render files in library/source/car2, car3, car4). His ClickUp posting task has the final- files, the captions and a zip.
- Enforced: instagram/PLAYBOOK.md sections 2 and 3b, AGENTS.md law 27, GEMINI.md law 12, /ig, instagram/HANDOFF-2026-11-06.md.

## 2026-11-06 · His profile picture as the headshot, tool carousels with real screenshots (the "no gradient" part was a misread, REVERSED the same night)
- His words: "ok this is good forgetting the gradient and use profile image in headshot avoid these laying off images we need a lot to work on carousels make and see where laptop was holding abouts apps".
- The rules: (1) carousels 02 "meanwhile, me:" and 03 "Bad / Good agent habits" are approved. (2) REVERSED: Brain read this as "no gradient on Instagram". He meant the gradient had been forgotten. See the entry above. (3) His face on a brand slide = his profile picture as a round headshot (was profile-cartoon.png; since Nov 6, 12:00 it is profile-sticker.png, see the newest entry). Never the leaning-back, lounging picture. (4) Many more carousels, starting with Pascio's tool-list shape: a photo cover of a hand holding a laptop with the real app icons, then one tool a slide with its real homepage screenshot.
- First one: carousel 04 "5 tools I use to ship apps solo" (OpenRouter, Supabase, Tavily, Apify, GitHub), approved later the same night.
- Screenshots: taken in a fresh cloud browser with popups closed and no cursor. The robot task shots: (Playwright on GitHub) was added too; its first run had not finished on Nov 6, so read data/brain-log.md before relying on it.
- Enforced: instagram/PLAYBOOK.md sections 2 and 3b, AGENTS.md law 27, GEMINI.md law 12, /ig.

## 2026-11-05 · 3 posts a day, and carousels must reach Pascio's level
- His words: "the firs few poats are bad and i am posting 3 times a day remmeber this and we need to wrok a lot on carousels the carousels of pascio are way better ... the single images are also way better" (with 7 Pascio posts and 3 singles).
- The rules: 3 Instagram posts a day, about 3 hours apart (for example 17:00, 20:00, 23:00 PKT): 1 carousel + 2 singles a day. Carousels follow instagram/study/iampascio/CAROUSELS.md (all 7 pulled slide by slide, $0.019): the cover carries the whole idea, one object a slide, deadpan 3-beat lines, lots of white, the same brand slide last. Never data-card slides (our carousel 1 read like documentation).
- Singles: lead with a feeling (ambition, money, identity, self-roast), big objects, few words, UI that looks 100% real.
- "The first few posts are bad": which ones = waiting for his answer. Day 9 ("In a world full of chatbots") is too close to Pascio's De9wE6GFoFr carousel: never post it.
- Enforced: instagram/PLAYBOOK.md sections 1, 3, 3b, 6. Carousels: instagram/library/carousels/.

## 2026-11-05 · The approved Instagram set is the gold
- His words: "ok this is great ... these are greats for now keep making me like this ... make sure all agents follow this".
- The rule: the 18 posts, carousel 1 and the 2 profile pictures in instagram/library/ are the standard. Every new Instagram post must look like it belongs in that grid (instagram/PLAYBOOK.md). Captions follow instagram/CAPTIONS.md (since Nov 6 noon: the search shape, see the newer entry).
- Enforced for every agent: AGENTS.md law 27, GEMINI.md law 12, the /ig workflow (.agent/workflows/ig.md).
- Delivery: ClickUp attachment links did not download in his browser ("they are not downloading in browser some kind of error"). Give him a zip and a ClickUp task with every file attached, and keep every image in the repo (instagram/library/, robot task fetch-library).
- His part from here: he deletes the old reels and unfollows in small batches every day. Brain and the agents make the posts.

## 2026-11-05 · Target the world: no Pakistan, no desi
- His words: "stop please mentioing pk i want to target the world".
- The rule: his audience is global. Never write Pakistan, Pakistani, PK, desi, Ammi, beta, load-shedding, pakhi, Peshawari, any local slang, or the flag emoji in a headline, label, caption, bio or hashtag. Use the world word: power cut, hand fan, mom, sandals, family wedding.
- Objects can stay when a stranger anywhere gets them in 2 seconds (chai glass, steel kettle, UPS, sandals, rusks). They are never labelled as local.
- History posts are world history: dial-up, the internet café, GitHub (2008), Stack Overflow (2008), ChatGPT (2022), Claude Code (2025).
- PKT is only his clock for posting times. It never appears in post text.
- Enforced: posts 10, 12, 13, 16 and 17 re-made (instagram/IDEAS.md, instagram/posts-13-17/README.md), bio A rewritten (instagram/PROFILE.md). The first Pakistan-worded versions are retired, never post them.

## 2026-11-05 · Instagram look: the references, never "paper and orange" cards
- His words, on the first 3 Instagram look tests (instagram/drafts/look-test/): "this is very very bad looking the posts styles are very bad ... we keep that gradient feels all over my socials instead of this paper and orange ... see reference and this slop".
- REJECTED (never again on Instagram): flat cards with hard black offset shadows, bone/paper backgrounds, big orange blocks, mono UPPERCASE labels, fake UIs drawn from boxes, emoji as the picture, empty half-canvas.
- The rule, from the references (@iampascio, @software.engineer.tn, @krishanu.builds, @jaozolins, @thrivestech):
  1. Pure white canvas (#FFFFFF). One heavy black headline (Inter Tight 800), centered. Small plain labels under objects (Inter 500).
  2. The picture does the work: real-looking cut-out objects (photo props on white, no borders, no boxes), real app logos big, or a full cartoon comic with a character. Never a text card pretending to be a picture.
  3. Colour comes from the logos and objects, plus ONE gradient phrase in the headline: his violet to orange gradient, the thing that runs across all his socials (confirmed for singles and carousels on Nov 6, see the newest entry).
  4. Comics: the cartoon character is him (curly black hair, short beard, black t-shirt), from his real photo. Real logos go on screens or objects inside the comic.
  5. The Pascio layouts: picture sum (object + tool = result rows), this vs that, pick one, tier list, meme panels with labels on the left.
  6. The big faded background logos (rule below) stay a LinkedIn thing for now: Pascio's white look stays clean. Card and object logos stay on every Instagram post.
- First two in this look: "Where your Claude limit goes" (picture sum, 64,887 tokens / 16.4% / about 20x, do-today: claude update then /context) and the "*2023 / *2025 / *2026" comic (him sleeping while Claude Code and Codex run, "merge only on green"). Approved Nov 5 (now day 1 and day 2 in instagram/library/posts/).

## 2026-11-05 · Logos on every graphic (a standing rule)
- His words: "start adding logos, logos get better understanding of posts, some bigger size logos in bg moving, for deepseek use deepseek logo", then "this is actually a rule that you have to follow again and again".
- The rule:
  1. Every tool, model or company the graphic names gets its REAL logo: crisp, full colour, on its card, chip or header.
  2. Every graphic also carries 2 to 4 BIG faded logos in the background (opacity 0.05 to 0.16, 300 to 520 px, partly off the edge, never behind body text). In the GIF and the MP4 they drift slowly: references/brain-src/2026-11-05/deco.js, DECO() + decoAt(t), one loop = the clip length.
  3. The post's main company leads: the DeepSeek post gets the DeepSeek whale, a Claude post gets the Claude starburst and the Claude Code mascot.
  4. Real files only, from brand/assets/logos/. Missing one? Take it from github.com/lobehub/lobe-icons (packages/static-svg/icons, MIT) and add it there. Never draw or AI-generate a logo. Dark canvas: the -w (white) file. Light canvas: the -k file or the colour file.
- Enforced: the 3 Nov 5 posts. To wire in: every template in references/templates, brand/DESIGN.md and check.mjs (with Mission 03).

## 2026-11-05 · A different layout per post, the best fit for the topic
- His words: "please choose different design for them that suits best".
- Charlie Hills' 10 layouts: cheatsheet, roadmap, steps, pyramid, iceberg, bento, orgchart, toolkit, versus, decision. Pick by the topic's shape: what's hidden under = iceberg, who controls which layer = pyramid, old way vs new way = versus. Never the same layout 2 posts in a row.
- First 3: posts/2026-11-05-claude-limit-iceberg, posts/2026-11-06-deepseek-superagent-versus, posts/2026-11-07-claude-six-layers-pyramid. He called all 3 "great looking".

## 2026-11-05 · Topics he loves
- His words: "you understand my preferences for the topic, what kind of topics I like".
- Simple AI-tool news under 4 days old with a step the reader can do today: where your Claude limit goes (claude update, /context), Claude's hidden rules (2.1.317), DeepSeek's agent that joins the team chat (observe mode).
- The pattern: a famous AI name + a surprising number or a quiet change + one 10-second action. A real source for every number (facts.json).

## 2026-11-05 · Instagram and Facebook are on
- His words: "I am also upload them on the ig and facebook make caption for them too".
- Facebook is back (it was on hold since Nov 4). Set rules.json caption.facebook.on_hold to false when Mission 03 is applied. Shape: brand/VOICE.md "Facebook shape", with option C: no "DM me BUILD", no price. Plain words, 3 numbered points, end with a question.
- Instagram is new: `## Instagram` in caption.md. First line under 125 characters, short lines, 3 numbered points, one do-this-today step, a save line, a question, 5 hashtags at the end, no links. (Replaced for the Instagram lane on Nov 5 by instagram/PLAYBOOK.md, and on Nov 6 noon by the search shape in PLAYBOOK section 5.)
- Motion on Instagram and Facebook = MP4, not GIF (1080x1350, H.264, 30 fps, made from the same frames as the GIF).

- Nov 5: Charlie's 10 Claude Code graphics are references r17 to r26 (cards hold the recipe). iceberg, pyramid, versus are approved templates (ref-r21-iceberg, ref-r20-pyramid, ref-r25-versus). The other 7 get built the first time a post needs their shape.

- Nov 5: the judge skips deco (background logo layout is never a claim). Facebook is back ON; a (bracket) line in a caption section is a note to Shadab, not post text.

- Nov 5: the judge knows his taste now: "picked" in post.json = his one design is final; the logo rule is checked (2+ card logos, 2 to 4 faded background logos); never the same layout 2 posts in a row; "spare": true posts are skipped.

- Nov 5: Apify on a budget. His words: "apify is costing me too much in 2 days 1 dollars it is too much try going for less". The guard reads the real month from Apify before every paid run: $2 a month, $0.25 a run, big pulls cut to fit. Cheapest actor per job (Instagram: 12 posts a creator for about $0.003). His history pull (250 posts) is done once, never again. npm run spend shows where it went. Creators he wants to post like go in data/study.json, then npm run study. Nov 5: slides:<handle>:<codes> pulls every slide of chosen posts (7 posts = $0.019).

## Nov 9, 10:29: the Charlie-style LinkedIn posts were not good
- His words: "charlie post was not good this system needs a lot of work".
- Rule: do not ship another Charlie-style post (the Charlie Hills OS comparison lane) as it is. Before the next one, Brain asks what was off and rebuilds that system from his answer.

- Nov 9 · Own voice works: a phone memo cleaned with engine/own_voice.py passed QA (voice clear over bed at 0.085). Map phrases with the probe trick before writing captions; phone takes split phrases in odd places. See instagram/reels/OWN-VOICE.md.
- Nov 9 · One cursor, one cursorTo per frame: two calls in the same frame and the later one hides the first. Gate by time.
- Nov 9 · Owner said his own phone voice was "way bad". Default VO = Gemini 3.8 TTS Puck through the mission pipe (VOICE-GEMINI.md). Tags from the list only, none were read aloud; the take came out 48.4 s for a 52 s own-voice script. Bed: free CC0 from Openverse, ducked with sidechaincompress (MUSIC.md).

## Nov 9, 2026 · real screenshots only (owner: "never ever make these mistakes again")
- Drawn cards, chips, fake posts and fake UI were called AI slop. Every reel visual is now a real screenshot with highlight / outline / source label only. Rule + capture method: instagram/reels/REAL-ASSETS.md. Camera: instagram/reels/kinetic/shot.js.
- Yellow highlight vanishes on dark pages (multiply blend): use the purple outline box there.
- Trim the voice so the first word lands by 0.15 s and no pause runs past 0.6 s.

## Nov 9, 2026 · sprint batch 1
- Owner approved TWO formats: highlight (real screenshots) AND gstack (cards with real data, photos, logos, typed real commands). The ban is on fake content, not on designed cards.
- OCR can match the wrong cell in price tables (several "$0.20" on one page): box by row + column x, then check the QA watch.
- The flap counter is big: give the stars tile its own row (gk.css .tile.hi 100%).
- A Puck voice under 40 s fails check.py: hold the end card to 40.2 s.

## Nov 9, 2026 · gstack-light (reels 30-31)
- Owner: reels 25/26 had small browser screenshots and small corner logos. From reel 30 every VO reel is gstack-light (instagram/reels/kinetic/GSTACK-LIGHT.md): real photos, big repo cards, typed real commands, big corner logos, links in every caption, 2 per turn, quality over quantity.
- position:relative on a reel element (.photo, .ba) pushes it into normal flow: force position:absolute.
- SVG logos can't be imported from outside; use the brand's GitHub org avatar PNG (api.github.com/users/<org> > avatar_url).

## Nov 9, 2026 · reels 32-33
- Owner: every reel needs a perfect thumbnail. Make a cover (1080x1920, all text and faces inside the centre 1080x1440 so the 3:4 profile grid never cuts it) and a 1000x1500 pin. Hook text huge, real assets only.
- Gemini TTS once SPOKE the tag "<short pause>" out loud when it opened the final sentence of a body part. Transcribe every voice and cut any spoken tag before mixing; prefer putting <short pause> mid-sentence or at the start of the CTA part.
- Org repos without a person (Vercel Labs, Lemomo): fly the org avatar into the repo card instead of a face.
- A wall of real frames from the README cover image makes a strong frame-0 hook (check the licence: CC BY needs a credit in the caption).

## Nov 9, 2026 · reels 34-35
- Gemini TTS free tier: gemini-3.8-flash-tts allows 10 requests a day (each voice part is a request, so about 3 reels). After the cap the fallback gemini-3.8-flash-lite-tts runs, and on r35 it silently DROPPED the CTA part. Always transcribe and check every part is present; retake a missing part as its own job and splice it on (0.55 s gap, match loudness).
- Plan voices around the cap: batch the day's scripts early, or add a paid key / second project.

## Nov 9, 2026 · reel 36
- Voice from the owner's own Gemini Pro (AI Studio, Puck, one take with one style block covering hook, body and CTA) came back clean: 51.8 s, no spoken tags, no dropped parts. Preferred over the free-tier mission when the cap is hit.
- News reels: rumors are not news. GPT-6.2 Sol was only a quota-page leak on Nov 9, so it waits for OpenAI's own announcement.
- Check counts "#1" in line 1 as a hashtag: write "No. 1" in the Instagram caption.

## Nov 10, 2026 · reel 37: the scroll problem
- Shadab saw people scroll away immediately (Instagram insights, very low views). Cause: slow hooks (the r37 raw voice took 6.8 s to say the hook), still white first frames, sleepy lofi beds. Fix and rule: instagram/reels/RETENTION.md (motion + hook text on frame 0, dark pattern-interrupt opening, payoff slam inside 4 s, voice gaps cut to 0.18 s + 1.06x, punch/shake/hits, punchy bed at 1.08x and less ducking).
- The sandbox gets wiped between days: the engine now lives in instagram/reels/gstack-light/ so nothing is lost again.
- Music generation needs AI credits in the workspace; when out, use the punchiest Music Inbox bed + synthesized hits.

## Nov 10, 2026 · reel 38: first Highlight reel
- Real pages are captured in the cloud browser at 1080 wide, then cropped and upscaled with an unsharp mask. Text lines (about 17 px on the page) are too small even at 1.1x: zoom the card to about 1.5x and pan to the highlighted words, or crop the single card (36, $0.14) and show it at 1.6x.
- Retention adds that cost nothing: a thin gradient progress bar on top, an open-loop chip in the hook that the reel pays off later ("+ the one test Haiku still wins" closes at THE CATCH), a stamp on every key number.
- Voice tightened from 42.6 s to 36.0 s (gaps to 0.17 s, 1.05x).

## Nov 12, 2026 · reel 45: the CREAM style (Shadab's reference reel, creator excluded)
- Cream background #F4F2EE, terracotta #D97757 accent, dark cards #1C1B1A, white macOS-style window cards with 3 dots and a small title, soft shadows.
- Captions word by word, Inter Bold ~86 px centered at about 59% height; keywords in a serif bold italic.
- One object in the upper middle per beat (emoji prop, logo tile, window card, real screenshot in a window), a new beat every 1 to 2 s, slide-up entrance with a slight overshoot, hard cuts, static camera.
- Sound is foley matched to the action: clicks on buttons, coins, ticks on counters, whistle on drops, typing on terminals, soft whoosh per beat.

## 2026-11-14 · four new reel styles + no dead air
- Shadab, Nov 14: "there is too much silence and it feels boring". Every VO goes through instagram/reels/four-styles/engine/tighten.py: pauses cut to 0.30 s max (0.12 s padding each side). Build visuals in original VO time and remap with useMap(). Reels land at 33-42 s.
- Person cutouts never end in a hard edge or crop the face: soft side and bottom fade, full head in frame, orbit and logos stay below the chin (Sundar "face half cut", Nov 14).
- Puck (gemini-3.8-flash-tts) for EVERY reel, same voice across all styles.
- Swiss style means the AFTER card only, full screen. The before/after frame was just a portfolio demo.
- Four styles approved: Paper Halftone, Glass Fintech, Orbit Dial, Swiss Editorial (instagram/reels/four-styles/README.md).

## 2026-11-15 · reels 52-53 (Orbit Dial v2, Paper Halftone v2)
- Named styles are guides, not templates: 52 kept the Orbit Dial DNA (BW person, gradient orbit, dial) but every prop and move was new (age dial, orbit carousel, odometer, nested zoom). Do the same every time.
- Gradient text breaks when a .grad parent is split into word spans. Put .grad on the span itself.
- Proof screenshots must be readable on a phone: crop to the 2-3 lines that matter (OCR the boxes), never a full paragraph at 1000 px wide.
- Zoom-outs through nested layers: strip text from the outer layers or it shows up huge at the screen edges.

## 2026-11-16 (10:40) · IG singles: WHITE background, real cutouts and UI cards (instagram/SINGLES-STYLE.md)
- His words: "single images you generated are very very bad ... never ever use creame bg my color is white ... i want something like these for ig" + 5 references (iampascio, theconsumptions, linkme, alexandernhorner) + @rammonfrost. Then: "good learn from it and make sure never do mistake again".
- The rules: (1) white #FFFFFF only, never cream. (2) Real logos, photoreal cut-outs, real-looking UI cards, his face; no flat drawings. (3) Formats: object collage, UI-card grid with italic serif headline, labelled photo. (4) One idea per image; when he asks for many things at once, make them one at a time and show each before moving on.
- Enforced: instagram/SINGLES-STYLE.md, gold examples in instagram/library/singles/2026-11-16/.

## Nov 16 evening (Shadab): "why you are suddenly shifting to the italic font. Make sure to use the default font."
- Never italics on any visual. Default font = Inter. Tools carousels use the carousel 04 format with real homepage screenshots.

## Nov 17 morning (Shadab): periodic table rejected ("not a perfect thing"). Headline must say what the post is in his words ("27 Claude Code use cases"). Use a grouped use-case sheet, not a gimmick structure.

## 2026-11-16 · reels 54-55 (Kinetic repo reels)
- Owner: "avoid these emojis cards they look bad use real assets". Replace every emoji tile with a crop of the product's own UI (r54 used the Make screen's buttons and Clean room / Deep cards) or a real logo (simple-icons via raw.githubusercontent.com; cdn.simpleicons.org is blocked from Actions).
- Watermark stays @shadabdoai (owner, Nov 16).
- Any class with position:relative on an animated .abs element knocks it back into page flow. .abs uses position:absolute!important.
- Visual repos: run the repo's own tools in the mission (render.mjs --sheet, act.mjs) and animate the real sprite sheets by time. Real, crisp and nothing to fake.
- README paragraph shots flash too fast in a 1-2 s beat. Crop to the one line and box it, or skip it.

## Nov 17 (Shadab): "why your hooks are always bad". Hook = 8 to 10 words WITH a number. Never mention "a video" or the source in the hook. Line 2 must rehook (a twist, cost or surprise). Body gives the reader something to copy, keeps them to the last line.

## Nov 17 evening (Shadab): "i am not satisfied with this topic for linkedin". A fact-check of someone else's viral list did not land. LinkedIn topics come from his own builds (rule 2), not other creators' videos, unless he asks.

## Nov 17 evening (Shadab), REPLACES the note above: "linkedin topics comes from anywhere from anywhere no need to focus on myself anymore". Topics can be news, other builders, tools, research or viral demos. Credit the source in C1, never in the hook. And "i am not posting reels to the x anymore": X = LinkedIn rewrite + IG singles + memes/news.
- Nov 18: Reels 54-55 got almost no views. Owner: tiny corner logos looked odd, remove Glass Fintech, research hooks, then "stop adding myself there", "keep curiosity so people stay till end". Done: REEL-HOOKS.md (Trender 231k, Aubrium 240k, Refluenced, OpusClip), Glass Fintech retired, logos big or none, no face in reels, sealed-card open loop (r57). Owner liked the new hooks.

## Nov 19 (Shadab): Instagram showed "we detected bot activity". No Apify Instagram scraping until 2026-12-19 (jobs/pause.json). Rejected the Gemini Neon card-grid single; replaced with "what AI quietly replaced".
- Nov 19: follow-up news reel the morning after a big event works as a sequel (r57 fine print, r59 record + side deal). Open loop prop must be new each reel: r57 sealed card, r59 redacted file (receipts are banned with Glass Fintech).
- Nov 19: owner asked for "the Jensen Huang style animation" on a new topic. Editorial Poster now has 2 builds (r58 Jensen, r60 Lisa Su); engine copy in library/2026-11-19/r60_lisa_su_editorial/engine. Wikimedia Commons rate-limits fast downloads (HTTP 429): sleep 4-5 s between files.
- Nov 19: owner: "SKIP AND NEVER USE WHO IS SHE NAME AT END AND FOCUS ON MORE ANIMATION, TEXT IS ON THE CARDS". Rule: no "who is he/she, name at the end" pill in any reel, ever. Editorial Poster text now lives on white cards that slide in, tilt and float (r60 v2 engine TCard).

## Nov 19 (Shadab): carousel end slide = the approved free-notes card (ship-solo-2 s07: avatar.png + sig.png), never an old headshot. Reuse it unchanged on every carousel.

## Nov 20 (Shadab): carousels. Rejected: "red flags your app was vibe coded" (UI card per slide), "Claude is one dev. Hire the other 25." (slop hook, letter tiles instead of real logos), then a straight copy of his reference (grid paper, blue highlighter, fuel gauge): "cmon man you litrealittly copy pasted all things use my color and my look". Approved: "30 things to install in Claude Code" in his look (white, Inter, violet to magenta to orange on one phrase, Orbit Dial cover with a full clock-hand turn, real GitHub avatars). RULE: every carousel = MP4 + still PNG + LinkedIn PDF, number-first hook, real logos, and ALWAYS ends on a comment trigger (Comment AGENT, follow first, Shadab DMs the gift file). References give the idea, never the look.
## Nov 20: singles. Screen time: Terminal swapped for Codex. "stop typing make it better" rejected as looking the same as the list singles; replaced with "my AI wrapped" (3 tilted Wrapped-style story cards).

## Nov 20 (Shadab): carousels
- "make mp4 carousels like this ... make still version ... i will upload carousels on linkedin too". "use my color and my look" (never the reference look). "always always use comment trigger ... i need them to foloow me". "ADD THIS THING IN OS FOR MP4 CAROUSELS" -> instagram/carousels/MP4-CAROUSELS.md + scripts/mp4carousel/.
- Rejected: red-flags UI-card carousel, monogram letters instead of logos, riddle hook "Claude is one dev", the copied light-grid blue-highlighter look.

## Nov 21 (Shadab): singles never repeat a skeleton 2 days running; NO real-photo scenes ("not my niche"); full-bleed app UI jokes + pick-one grids approved ("unique and humor and cool"). See instagram/SINGLES-STYLE.md.

## Nov 21, 2026 LinkedIn rules (Shadab)
- LinkedIn visuals = animated GIF in the certificates gold style (light grid, Space Grotesk headline + gradient phrase, headshot byline "Muhammad Shadab Shams", real logos, MY TAKE bar, Follow for more). NEVER static infographics on LinkedIn. Built from a worlds/ world (Nov 21: metro, roadmaps).
- Links go INSIDE the post body, right under the item they belong to (full https URLs).
- C1 (right after posting) = Substack CTA: https://shadabdoai.substack.com
- C2 (about 45 min) = repost ask + a repost sticker of Shadab (stickers/photos r1 to r4, rotate, never the same as the last post).

# Instagram playbook: every agent reads this before any Instagram idea, graphic or caption

Shadab, Nov 5, 2026, on the 18 posts + carousel in `instagram/library/`: "ok this is great ... these are greats for now
keep making me like this ... make sure all agents follow this". AGENTS.md law 27 points here.
Later the same night: "the first few posts are bad and i am posting 3 times a day remember this and we need to work a
lot on carousels the carousels of pascio are way better ... the single images are also way better".
Nov 6, on carousels 02 and 03: "use profile image in headshot avoid these laying off images we need a lot to work on
carousels make and see where laptop was holding abouts apps".
Nov 6, later: "impascio use black and i use gradient like in single images we made earlier so we should do that for
carousels too ... why not use own style like you were doing in 18 single images". So: ONE gradient phrase, everywhere.
Nov 6, noon: "hashtags are not important any more ... we need to add keywords in the caption as this is my growing
account ... caption should be soo soo much optimized for seo keywords". So: captions are written for search (section 5).
Nov 6, 12:00: "i choose this profile no need to update existing one but from now on keep this" (profile-sticker.png).
So: the sticker photo is his face on every new headshot (section 2).

**Open `instagram/library/posts/` and `instagram/library/carousels/` first and look at every image,** then
`instagram/study/iampascio/CAROUSELS.md`. The bar is Pascio's level. Copy the feel and the shape, never a post, and
never his black look: the gradient phrase is what makes it ours. Where we stopped: `instagram/HANDOFF-2026-11-06.md`.

## 1. Who it is for
- The world: builders, devs and curious people anywhere. Never write Pakistan, Pakistani, PK, desi, Ammi, beta,
  load-shedding, pakhi, Peshawari, local slang or a flag (brand/LEARNED.md, Nov 5).
- A stranger gets the joke or the lesson in 2 seconds. One contrast, one idea.
- Pascio's singles win on feeling: ambition, money, identity, the builder roasting himself. Tool tips come second.

## 2. The look (brand/LEARNED.md "Instagram look" and the Nov 6 gradient entry)
- 1080x1350 PNG, pure white `#FFFFFF`, nothing else in the background (photo covers for tool carousels are the one
  exception, see 3b).
- Headline: Inter Tight 800, near black `#0A0A0A`, 3 to 7 words, 1 or 2 lines.
- **ONE gradient phrase on every slide, singles AND carousels** (his style, Nov 6): 1 to 3 words of the headline (or
  of the main line on a tool or brand slide) in `linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C)`, clipped to the
  text (class `.gr` in every base.css). On a dark photo cover use the light version
  `linear-gradient(90deg,#A78BFA,#E879F9 55%,#FB923C)` with a soft drop shadow (class `.grl`, the carousel 04 cover).
  Never two gradient phrases on one slide, never a gradient background, never on body lines.
- Pascio's black highlight bars and black-only labels are HIS look (Nov 6: "they are black it looks like impascio").
  Use the gradient phrase instead. Day 13 keeps the bar it was approved with; new posts never use one.
- Labels: Inter 500, small, under the object. JetBrains Mono only inside terminals and code.
- The picture does the work: BIG real-looking photo objects cut out on white (no borders, no boxes), real logos, UI
  cards that look 100% real (iOS notification, Stripe, GitHub PR, "All checks have passed", Vercel "Ready", the Claude
  limit card), real website screenshots, or a comic with his cartoon self. Fewer words than you think.
- Real objects keep their real logo: a MacBook shows the Apple logo on the lid (Nov 6: "just add logo to macbook").
- His face on a brand slide = his profile picture `library/profile/profile-sticker.png` (his real photo on the
  gradient, chosen Nov 6 noon, on every social), cropped round on the face. Posts made before Nov 6 noon keep their
  cartoon headshot: no re-renders. The cartoon stays only as his comic character. Never a lounging, leaning-back or
  lying-down picture of him (Nov 6: "avoid these laying off images"). Never generate his face.
- Footer: `@shadabdoai`, small grey, centered. Nothing else at the bottom.
- Never: paper or bone backgrounds, hard black offset shadows, orange blocks, mono UPPERCASE labels, fake UIs built
  from boxes, emoji as the picture, dense text, LinkedIn infographics, big faded background logos, data-card slides,
  Pascio's black highlight bars.

## 3. The single-image families (look at the file before you use one)
| family | gold file |
|---|---|
| picture sum (object + tool = result) | day-01-claude-limit |
| same guy, 3 years (comic panels) | day-02-comic-2023-2026 |
| teaching list with one object a line | day-03-claude-code-commands |
| chart joke | day-04-chai-chart, day-12-heart-rate |
| UI mockup, then vs now | day-05-pull-requests |
| pick your combo (A/B/C, 1/2/3, X/Y/Z) | day-06-dev-combo |
| tier list | day-07-agent-tier-list |
| comic story with timestamps | day-08-quick-fix-comic |
| normal people vs me | day-11-power-goes-out |
| object collage (new ones: gradient phrase, not a black bar) | day-13-builder-maxxing |
| chat bubbles | day-14-family-wedding |
| givers vs takers | day-15-energy-givers-takers |
| expectation vs reality | day-16-expectation-vs-reality |
| timeline | day-17-dev-history |
| what X thinks I do vs what I actually do | day-18-mom-was-right |
| one huge object vs a cluster (as a kid / as an adult) | Pascio single, see CAROUSELS.md "singles" |
| self-roast mind map (character + quotes around it) | Pascio single, use his cartoon, never a meme character |
| aspiration grid of real UI (3x3, labels under) | Pascio single |
Never the same family two posts in a row. Day 9 ("In a world full of chatbots, I still open the terminal") is too close
to Pascio's carousel De9wE6GFoFr: do not post it, replace it. The gradient phrase in the 18 singles is the look: keep
it, never re-render it away.

## 3b. Carousels (the priority, rules in study/iampascio/CAROUSELS.md)
| shape | gold (all in `library/carousels/`) |
|---|---|
| cover = the whole list as objects, then one object a slide | 02-meanwhile-me "meanwhile, me:" (approved Nov 6) |
| panorama across the swipe | 03-agent-habits "Bad / Good agent habits" (approved Nov 6, Bad and Good in the gradient) |
| tool list with REAL screenshots, photo cover of a hand holding a laptop | 04-5-tools "5 tools I use to ship apps solo" (approved Nov 6: "this carousels is great") |
| same template, swap one thing | none yet |
- The cover carries the hook and the whole picture. Inner slides share ONE layout: object big in the top half, a
  2-line bold headline with the gradient on line 2 (or on the key words), 1 to 3 deadpan lines (setup, setup, twist).
  Lots of white.
- Tool carousels: the cover is a real-looking photo (a hand holding a closed MacBook with the Apple logo on a dark
  desk, white headline with the `.grl` gradient phrase, the real app icons in a glass dock with a cursor). Each tool
  slide: icon tile, name, the tool's real homepage screenshot in a browser frame, 1 plain line on what it does with
  its gradient phrase, 1 grey line on how HE uses it (true only). Screenshots: taken the same week in a fresh browser,
  popups closed, no cursor in shot.
- Last slide = the same brand slide every time: his profile-picture headshot (the sticker photo since Nov 6 noon),
  "Every week I send free notes on" with "free notes" in the gradient, "(link in bio)", the Caveat "Shadab" sign-off.
  Never a price.
- 3 to 12 slides, about 6 is the sweet spot. Never data cards (our carousel 1 read like documentation).
- Files: `library/carousels/<nn-name>/slide-N.png`. Render files: `library/source/car2`, `car3`, `car4` (their head.png
  is the old cartoon: make a new one from the sticker photo for new carousels).

## 4. Ideas
- About 7 in 10 posts: the builder's life and feelings (waiting on agents, the limit hitting mid-task, 47-file diffs,
  family who don't get the job, ambition vs reality). About 3 in 10: a tool ranking or AI news with one step to do today.
- His prop library (files in `library/source/*/props/`): chai glass, steel kettle, the Claude Code mascot, the Claude
  limit card, the UPS, a hand fan, sandals, rusks, hoodie, keyboard, laptop, phone, hammock, his cartoon self, terminals
  running his 4 agents (Claude Code, Codex, OpenCode, Hermes Agent). Bring them back again and again.
- His real tool stack for tool carousels (true, he uses them): Claude Code, Codex, OpenCode, Hermes Agent, OpenRouter,
  Supabase, Tavily, Apify, GitHub, Vercel, Cloudflare Workers.
- Never copy a @iampascio post (check `instagram/study/iampascio/` sheets and carousels/). "my parents at 25" (#66),
  "sorry, I have plans" (#39) and "In a world full of X, I will always choose you" are his, never ours.
- Pitch 3 ideas in one line each. Shadab picks. Nothing gets made without his pick.
- Real numbers only, with a source, checked the same day (GitHub stars, homepage counts move daily). Joke numbers live
  only inside obvious jokes (47 files, 11% battery).

## 5. Captions: written for search (`instagram/CAPTIONS.md` is the gold)
Why (Nov 6): he is a growing account with few followers, so new people must find him through search. Instagram search
matches the words people type against usernames, profile names, captions and hashtags. Hashtags help search but
"don't increase your reach" (Adam Mosseri, Dec 18, 2025), and Instagram caps them at 5 per post since then.
1. **Line 1 (under 125 characters, it shows before "more"):** the topic in plain search words plus the hook. Name the
   main keyword in words ("AI coding agent", "vibe coding", "tech stack", "Claude Code", "developer"). Never a joke
   or an emoji alone.
2. **Body:** name everything in the picture in words: every tool, object, label and number. 2 to 10 short lines.
   Carousels with a list get the full list, one item a line.
3. **One context line** with 2 or 3 more keywords: who it is for (solo developers, indie hackers, vibe coders,
   software developers, AI engineers) or what it teaches.
4. **The save line or one question** (humor posts: a tag or send line is fine).
5. **3 to 5 specific hashtags at the end, never more than 5:** 1 broad topic tag + 2 to 4 that describe this exact
   post. Never #explore, #reels, #fyp or anything unrelated. No numbers-only tags (write "Number 1", not "#1").
6. **Alt text for every image** (one per slide on a carousel): one plain sentence of what is on it, with the keywords.
   He pastes it in Advanced settings, Accessibility, Write alt text.
- Keep his voice: the punchline stays, the keywords sit around it. Natural sentences, no keyword stuffing, never the
  same phrase three times.
- Keyword bank (his lane): AI agents, AI coding, AI coding agent, vibe coding, Claude Code, Codex, OpenCode, ChatGPT,
  AI tools, tech stack, build apps with AI, ship apps solo, solo developer, indie hacker, software developer,
  programmer, developer life, programmer humor, side project, SaaS, GitHub.
- No links, no pitch, no price, no "DM me". "Comment WORD" at most 2 a week, and only when the thing exists.
- No long or medium dashes. No banned words from brand/rules.json. No "What do you think?".
- Delivery: one .txt per post (blank lines carry U+2800 so Instagram keeps the spacing) + one ALT-TEXT .txt, on his
  ClickUp posting task. Never ask him to copy a caption out of a chat.
- The profile name field is searchable too: keep keywords in it (instagram/PROFILE.md).

## 6. Rhythm
- **3 posts a day** (Shadab, Nov 5: "i am posting 3 times a day remember this"), about 3 hours apart, for example
  17:00, 20:00 and 23:00 PKT. PKT is his clock, never post text.
- That is 21 posts a week. The mix each day: 1 carousel + 2 singles. Never two carousels or two of the same family
  back to back.
- He replies to every comment in the first hour.

## 7. How a new post gets made
1. Read brand/LEARNED.md, this file, instagram/IDEAS.md and study/iampascio/CAROUSELS.md. Look at `library/posts/`
   and `library/carousels/`.
2. Pitch 3 ideas. He picks 1.
3. Build the HTML next to the closest gold file in `library/source/` (same base.css, same sizes, the `.gr` class for
   the one gradient phrase), render 1080x1350. Panorama carousels: one 2160x1350 picture, cut in half.
4. Props: reuse the ones in `library/source/*/props/`. New photo props, photo covers, comics and his cartoon are made
   by Brain only. Agents never generate a face or a logo. Logos are real files (brand/assets/logos, lobe-icons,
   simple-icons, or the logo file the tool's own site serves).
5. Show him the PNG. Only his yes makes it final. He posts, agents never post.
6. Save singles in `library/posts/` with the next day number and carousels in `library/carousels/<nn-name>/`, add the
   caption (section 5 shape) and the alt text to CAPTIONS.md, add a row to `library/README.md`, and write anything he
   says about it in brand/LEARNED.md.

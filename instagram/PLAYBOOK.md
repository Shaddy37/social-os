# Instagram playbook: every agent reads this before any Instagram idea, graphic or caption

Shadab, Nov 5, 2026, on the 18 posts + carousel in `instagram/library/`: "ok this is great ... these are greats for now
keep making me like this ... make sure all agents follow this". AGENTS.md law 27 points here.

**Open `instagram/library/posts/` first and look at every image.** That set is the gold. Make new ones that sit next to
it on the grid like they were made the same day. Copy the feel and the family, never a post.

## 1. Who it is for
- The world: builders, devs and curious people anywhere. Never write Pakistan, Pakistani, PK, desi, Ammi, beta,
  load-shedding, pakhi, Peshawari, local slang or a flag (brand/LEARNED.md, Nov 5).
- A stranger gets the joke or the lesson in 2 seconds. One contrast, one idea.

## 2. The look (brand/LEARNED.md "Instagram look")
- 1080x1350 PNG, pure white `#FFFFFF`, nothing else in the background.
- Headline: Inter Tight 800, near black `#0A0A0A`, 3 to 7 words, 1 or 2 lines.
- ONE phrase in the gradient `linear-gradient(90deg,#6D28D9,#C026D3 55%,#EA580C)` (class `.gr` in `source/*/base.css`).
  Sometimes an italic serif phrase ("the art of") or a black highlight bar on one word ("maxxing") instead.
- Labels: Inter 500, small, under the object. JetBrains Mono only inside terminals and code.
- The picture does the work: real-looking photo objects cut out on white (no borders, no boxes), real logos in white
  rounded tiles with a soft shadow, real UI cards drawn true to life (GitHub PR, "All checks have passed", Vercel
  "Ready", the Claude limit card), or a comic with his cartoon self.
- Footer: `@shadabdoai`, small grey, centered. Nothing else at the bottom.
- Never: paper or bone backgrounds, hard black offset shadows, orange blocks, mono UPPERCASE labels, fake UIs built
  from boxes, emoji as the picture, dense text, LinkedIn infographics, big faded background logos.

## 3. The families that worked (look at the file before you use one)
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
| rival swap (a world full of X, I still Y) | day-09-chatbots-terminal |
| ranked tool carousel (cover, 1 tool a slide, quiet last slide) | day-10-carousel-agents-by-stars |
| normal people vs me | day-11-power-goes-out |
| object collage + black highlight bar | day-13-builder-maxxing |
| chat bubbles | day-14-family-wedding |
| givers vs takers | day-15-energy-givers-takers |
| expectation vs reality | day-16-expectation-vs-reality |
| timeline | day-17-dev-history |
| what X thinks I do vs what I actually do | day-18-mom-was-right |
Never the same family two posts in a row.

## 4. Ideas
- About 7 in 10 posts: the builder's life and feelings (waiting on agents, the limit hitting mid-task, 47-file diffs,
  family who don't get the job). About 3 in 10: a tool ranking or AI news with one step to do today.
- His prop library (files in `library/source/*/props/`): chai glass, steel kettle, the Claude Code mascot, the Claude
  limit card, the UPS, a hand fan, sandals, rusks, hoodie, keyboard, laptop, his cartoon self, terminals running his
  4 agents (Claude Code, Codex, OpenCode, Hermes Agent). Bring them back again and again.
- Never copy a @iampascio post (check `instagram/study/iampascio/` sheets). "my parents at 25" (#66) and "sorry, I
  have plans" (#39) are his, never ours.
- Pitch 3 ideas in one line each. Shadab picks. Nothing gets made without his pick.
- Real numbers only, with a source, checked the same day (GitHub stars move daily). Joke numbers live only inside
  obvious jokes (47 files, 11% battery).

## 5. Captions (`instagram/CAPTIONS.md` is the gold)
- 1 or 2 short lines, lowercase is fine. Line 1 is the punchline or the hook. Line 2 is optional: a question or a
  save line. Then 2 hashtags (never more than 3).
- No links, no pitch, no price, no "DM me". "Comment WORD" at most 2 a week, and only when the thing exists.
- No long or medium dashes. No banned words from brand/rules.json. No "What do you think?".

## 6. Rhythm
- One post a day, 20:00 to 23:00 PKT (10 AM to 1 PM New York, 3 to 6 PM London). PKT is his clock, never post text.
- He replies to every comment in the first hour.

## 7. How a new post gets made
1. Read brand/LEARNED.md, this file and instagram/IDEAS.md. Look at `library/posts/`.
2. Pitch 3 ideas. He picks 1.
3. Build the HTML next to the closest gold file in `library/source/` (same base.css, same sizes), render 1080x1350.
4. Props: reuse the ones in `library/source/*/props/`. New photo props, comics and his cartoon are made by Brain only.
   Agents never generate a face or a logo. Logos are real files (brand/assets/logos, lobe-icons, simple-icons).
5. Show him the PNG. Only his yes makes it final. He posts, agents never post.
6. Save the PNG in `library/posts/` with the next day number, add the caption to CAPTIONS.md, add a row to
   `library/README.md`, and write anything he says about it in brand/LEARNED.md.

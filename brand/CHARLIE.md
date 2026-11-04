# CHARLIE.md: what we learned from Charlie Hills, and where the OS does it

Shadab (Nov 4): "read this blog from Charlie too, understand it, save things, train this OS on these things."
Read this before /design, /graphic, /hooks and /review. Never copy Charlie's words, his brand (Apple blue, SF Pro)
or his paid skills. Copy how he THINKS.

Sources, all read on 2026-11-04:
- "Claude = your graphic designer: how to make on-brand infographics from one folder" (MarTech AI, Nov 1, 2026),
  charliehills.substack.com/p/claude-code-infographic-design-system
- "LinkedIn + Claude (my process): every step from idea to post" (Oct 25, 2026),
  charliehills.substack.com/p/linkedin-claude-my-whole-process
- "Signs of AI design: the 29 tells and the four files that fix them" (the 29 tells live in brand/REFERENCE.md)
- "27 Things to Install into Claude for LinkedIn" (his PDF; the free installs are in setup/skills.json)
- His own graphics: references/charlie/ (cards in references/cards/)

His numbers, as he states them (Nov 1): 260k+ LinkedIn followers, 15.2M+ impressions since April with this system,
44 graphics past 100,000 impressions, one graphic takes 10 to 20 minutes once the system knows the brand.

## 1. One folder holds the brand (Nov 1)

His four files, and ours:

| Charlie | what it does | ours |
|---|---|---|
| CLAUDE.md house rules | "Before anything, read REFERENCE.md in full. No inventing, every value comes from it. Ask, do not choose, if it is not covered there. Check yourself. Fix what fails, then show me." | AGENTS.md (laws 1, 2, 9, 22) |
| REFERENCE.md | every colour as hex + its job, fonts, sizes, spacing, where name and photo go, 5 things the brand must never do, one example described in full | brand/REFERENCE.md (+ "Shadab's 5 nevers") |
| examples/ | 5 graphics he is happy with. "Every winner becomes the next starting point" | approved templates (references/templates/) + examples/ (shipped posts) + references/cards/ |
| 2 design skills | infographic-lean, remove-ai-design-slop (paid, his AI OS only) | worlds/ + check.mjs + .agents/skills/impeccable + anti-slop |

The 3 rules we took word for word, because they are the whole game:
- **No inventing.** Every value comes from the brand files. (Our law 1: numbers. Law 2: his story.)
- **Ask, do not choose.** If the files do not cover it, ask Shadab. Never decide his taste for him.
- **Check yourself, fix what fails, then show.** (check.mjs, then the sheet.)

## 2. The loop he runs on every graphic (Oct 25 + Nov 1)

| # | Charlie | what we do |
|---|---|---|
| 1 | Dump the idea. Start from a topic that already worked | /idea + brand/WINNERS.md (his 4 formulas) |
| 2 | It already knows him: reads his files and his stack first | AGENTS.md "start every session", brand/ |
| 3 | One line of critique, the system fleshes it out | Shadab's one-line notes. Write every one in references/TASTE-LOG.md |
| 4 | It remembers how he did things (memory) | brand/INTERVIEW.md, TASTE.md, DESIGN.md, REJECTED.md |
| 5 | Give it a **borrowed world** | worlds/ (game 2) |
| 6 | When stuck, look at the data | /result + data/top10.md + brand/WINNERS.md |
| 7 | **Bring a reference** | /ref + references/ (game 1, the default now) |
| 8 | 3 versions, pick by eye, polish the winner, animate it | 3 variants, out/sheet.png, the GIF |
| 9 | He is the final taste critic, titles take longest | /hooks: 5 titles, Shadab picks |
| 10 | It writes the caption in his voice, he humanises it | /caption + humanizer + anti-slop |

## 3. Borrowed worlds (game 2)

- A borrowed world is a familiar interface (Finder, Apple Notes, a code editor, a whiteboard, a recipe card).
  "There's instant recall. When someone sees a familiar interface they know and love, it stops the scroll straight away."
- His proof: a Finder window post (1,072 reactions), an iceberg sketch (1,012), an Apple Notes page (624), and his best
  Claude Code graphic, 30 repos drawn as a code editor (234,564 impressions).
- **Fatigue is real.** His Gemini whiteboards did great early (best 298,847 impressions), "but then everyone cottoned on,
  and it got boring." So: rotate (the repeat guard), keep adding new worlds, and blend them with branded graphics.
- Our worlds are borrowed worlds. Shadab's rule (Nov 4): **use worlds only when he says.** References come first.

## 4. Bring a reference (game 1, our default since Nov 4)

- "I usually take screenshots of layouts I like and then drop them into Claude to mimic. Most of the time, I screenshot
  stuff simply because I like it. I don't really look at the engagement numbers."
- "Take the shape. Then fill it with your own idea, topic, example and result." Never the words.
- "AI can clone the output. It can't clone the chef." The chef = Shadab's lived experience (ApePublish, GoPickStack).
- "The reference has to come from you, because AI is probabilistic. We, the chefs, decide what layout will work."
- Ours: Shadab pastes what he likes, /ref saves it with his words and a card, the card's "My version" is the template
  in words, `npm run ref -- make` turns it into a template, and only his yes makes it usable again. Only his word
  makes it a world.

## 5. 3 versions, one-line notes, then polish

- "Build 3 genuinely different layouts of this graphic. Same words in every one. Show them side by side."
- He picks by eye in seconds, then gives ONE line. His real notes: "a bit basic... how are we going to make it more
  dense and comprehensive?", "it needs to be a layout with a real-world concept", "they just don't feel very premium",
  "still not convinced". The system works out the fix. So: when Shadab gives a short note, do not ask him to explain.
  Read TASTE.md and REJECTED.md, work out the fix, show the new version.
- Polish: "The title has to read on a phone, nothing tiny, no empty space. Then animate it as a 9-second GIF."
- Check: every word and number, real logos only, open every link. "The first version is never the post."

## 6. When stuck, the data decides

- He ranked his 25 posted graphics by impressions. 3 of his top 4 mixed the same 3 things: an install list, numbered
  steps, and the real thing on screen in every step. That became the formula for the next one.
- "What worked for you before will probably work again." Apple's motion graphics did great, so Stripe's came next.
- "You keep repeating yourself until you're personally bored of it." Being known for one thing beats variety of topic.
- Ours: brand/WINNERS.md (W1 insider news 79,217 and 72,043; W2 using it wrong 52,995), /result after 48 hours.

## 7. It asks before it writes

- "It won't write a hook until you give it the detail only you know... Without it, one prompt to a chatbot could
  write this post." Theo's close: 9 days, only 3 were accounting. That detail made the post.
- "It never hands you one answer": 3 ideas, 3 hooks, 5 titles, 4 layouts. "You're the taste critic."
- Ours: /detail asks Shadab 3 questions and waits (law 2). /hooks gives 3 hooks and 5 titles. 3 variants.

## 8. Not built yet (ideas from Charlie, on the list)

- Show the graphic next to the caption the way LinkedIn shows it, before posting.
- Read 40 of a creator's latest posts to find the idea their audience liked most (we have scrape + rank for this).

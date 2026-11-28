# FB group memes: the style Shadab likes

## VIRAL HOUSE STYLE (Nov 26 to 28, 2026): the Claude pencil 2-panel. Default look for every FB group meme now
His words: "this meme was crazy ... gave me many views because they were really related and very good humor they have strong tell in them" (about 100k+ views) and "this purple meme went crazy viral too make me more i am addicted".
References (the bar, look at them first): `facebook/library/meme-refs/2026-11-claude-pencil/`
- fbg-meme-claude-stranger.png and fb-meme-claude-right.png: the first two viral hits
- fb-meme-claude-make-it-modern.png: Me: "make the UI look modern" / Claude, every single time: purple gradient on everything (VIRAL)
- the purple sequels: its-violet-now, inter-again, supercharge, little-animation

### The recipe (copy it exactly)
- **Cast, always the same two**: me = messy-haired young guy in a grey hoodie. Claude = tall man in a white rolled-sleeve shirt, dark trousers and a belt, whose whole head is the orange Claude tile with the white asterisk. Other AIs can join with their logo as the head (ChatGPT, Gemini, Codex, Cursor).
- **Look**: graphite pencil + ink crosshatching, black and white on off-white paper. The only colors: the orange head, plus ONE joke color when the joke needs it (the purple gradient for AI design jokes).
- **Layout**, 1080x1350, white: caption 1 top-left (Inter 800, up to 54px, auto-fit), panel 1 at 800x533 centered, a thin black rule, caption 2 ("Claude:" or "Claude, every single time:"), panel 2. Small "@shadabshams" watermark bottom-right. Build it with `python3 facebook/engine/meme2panel.py`.
- **The beat**: panel 1 = my normal, reasonable request, quoted (Me: "make it modern"). Panel 2 = Claude's over-the-top, literal or cliche answer, Claude proud, me destroyed (dead stare, forehead on the wall, dizzy, hiding behind the counter).
- **The tell**: a habit every vibe coder has seen with their own eyes. Purple gradients, Inter, "Supercharge your workflow", "You're absolutely right!", "Ah, I see the issue now!", deleting the failing tests. If a vibe coder can't say "this happened to me today", kill it.
- **Text in the drawing**: none in the setup panel. In the punchline panel only one short sign, card or screen line, quoted verbatim, spelled right.
- **Make panels separately** with the image model (one prompt per panel, 3:2, references = the ref images above, "no text" except the one sign), then compose. Check every word before the board.
- **Series beat singles**: when one hits, make sequels on the same tell (modern > violet > Inter > Supercharge > animation). The audience already knows the joke, so the sequel lands faster.

### Tells to mine next (moments, not jokes yet)
"make it pop" (drop shadows and glow on everything) · "add dark mode" (dark purple) · "add a few icons" (sparkles everywhere) · "write a short README" (400 lines, 30 badges) · "just a small refactor" (63 files changed) · "explain it simply" (9 headers, 40 bullets) · "use the existing component" (creates Button2.tsx) · "don't touch the backend" (rewrote the backend) · "one quick question" (2 hour session) · "add a loading state" (skeletons inside skeletons).

## GOLD (Nov 21, 2026): Shadab approved these, "the memes were good, make more better memes like this always"
- "9:00 AM: I'll write this one myself" vs "9:04 AM: just fix it" (format 2)
- "My prompts in hour 1" (polite) vs "hour 3" (PUT. IT. BACK.) (format 2, chat UI)
- "Resets at 2:00 AM" / "Me, setting an alarm for 1:59 AM" (format 1)
- "Learning to code in 2026" arrow chain, "How I read docs over the years" (formats 3, 4)
This is the bar. Every new meme must beat or match these before it reaches the board.

His 8 older references live in `facebook/library/meme-refs/2026-11-16/`. Use them as formats, never copy a joke.

## Why they worked (the formula, use it every time)
1. **A real moment every AI builder has lived**, not a concept. Usage limit resets, prompts getting angrier, giving up on writing it yourself, the agent rewriting what you asked it to keep. If the reader can't say "that's literally me", kill it.
2. **A tiny exact detail makes it real**: a timestamp (9:04 AM, 1:59 AM), an hour count (hour 1 vs hour 3), a real UI string ("Compacting conversation...", "You're absolutely right!"). Exact numbers are funnier than vague ones.
3. **Escalation or reversal in 2 beats**: calm then meltdown, polite then caps, plan then 4 minutes later. The gap between the panels IS the joke.
4. **Self-own, never punching down**: the joke is on me (the builder), not on users, juniors or another country. Global audience.
5. **Caption under 8 words per panel**. If the joke needs explaining, it's not the joke.
6. **Real tool named or shown** (Claude, Claude Code, ChatGPT, Cursor, Codex) with its real logo.
7. **The comment question invites a confession**: "what time is your alarm set for?", "which hour are you on?". Easy to answer, makes people tag friends.

## Pre-board checklist (all must be yes)
- Would a dev screenshot this and send it to a friend?
- Is there one exact detail (time, number, UI string)?
- Can you get it in 1 second on a phone?
- Is the joke new (check "Made so far" below and facebook/USED.md)?
- Every word spelled right in the image? No links, no CTA in the image? Only branding = the small @shadabshams watermark.
- Funny without the caption? If not, redo the picture, not the caption.

## Joke bank to mine next (moments, not jokes yet)
- Opening 6 tabs of AI models to ask the same question. Asking AI to write the commit message for code AI wrote. "Quick question" to Claude that turns into a 2 hour session. The agent says "Done!" and nothing is done. Reading the plan mode output vs scrolling past it. Paying for 4 AI subscriptions to save $20. Saying "thank you" to the model just in case. The context window filling at 98% right before the fix. Reviewing a 40-file diff with "LGTM". Explaining to family what you do now.

## What they all share
- White background. One bold black caption on top (or one per panel). Big enough to read on a phone in 1 second.
- One relatable AI / dev pain, named with a real tool: Claude, ChatGPT, Cursor, agents, Outlook. Real logos as heads or props.
- Little text. The picture does the joke.
- No links, no CTA in the image. Small @shadabshams watermark bottom-right (people were stealing them). The caption asks one easy question so people comment.

## Formats
0. **Claude pencil 2-panel (house style, see the top)**.
1. Ink comic, 2 panels ("Other people with ChatGPT" vs "Random IT guy at 3 AM"): black line art, one accent color (the AI logo).
2. Two-panel reaction ("When Outlook is down" vs "When Claude is down"): same person, calm vs meltdown.
3. Arrow chain ("Human logic"): 3 to 4 rows of photo, arrow, photo. Each right picture becomes the next left one.
4. Then vs now ("The friendship circle over the years" 2015 / 2020 / 2026): cartoon, years in dark pills.
5. Side-by-side illustration ("Vibe-coding" vs "Coding" house).
6. Tweet + reaction image ("Unpopular opinion: your results with AI depend on how smart you are").
7. News card on a real photo (Elon / Jensen): only for big, real, checked AI news. Source line at the bottom.

## Made so far (never repeat the joke)
- 2026-11-16 · "Me asking Claude to fix one bug" / "Claude, 40 minutes later" + "You're absolutely right!" sign (format 1)
- 2026-11-16 · "Developer logic": 5 min task, 6 h agent, breaks day 2, posts anyway, does it by hand (format 3)
- 2026-11-17 · "How I Debug Over the Years": 2016 Stack Overflow tabs, 2021 rubber duck, 2026 3 AI agents arguing + duck on a beach chair (format 4)
- 2026-11-17 · "My app on the landing page" vs "My app's actual code": glass tower vs duct tape, ladders, "built with 14 prompts" (format 5)
- 2026-11-20 · "Production is down" (calm, coffee) vs "Claude Code: Compacting conversation..." (meltdown) (format 2)
- 2026-11-20 · "Claude Code with 1 skill" (sprinting robot) vs "after I installed all 30" (robot crushed under boxes) (format 1)
- 2026-11-21 · "Learning to code in 2026": tutorial > ask ChatGPT > ask Claude what ChatGPT meant > another tutorial (format 3)
- 2026-11-21 · "How I read docs over the years": 2014 whole manual twice / 2020 Ctrl+F and hope / 2026 Claude reads it, I nap (format 4)
- 2026-11-21 · "9:00 AM: I'll write this one myself" vs "9:04 AM: just fix it" (format 2)
- 2026-11-21 · "My prompts in hour 1" (polite) vs "hour 3" (PUT. IT. BACK.) (format 2, chat UI)
- 2026-11-21 · "Resets at 2:00 AM" / "Me, setting an alarm for 1:59 AM" (format 1)
- Nov 2026 · Claude stranger (fbg-meme-claude-stranger) VIRAL, about 100k views (format 0)
- Nov 2026 · Claude right (fb-meme-claude-right) VIRAL (format 0)
- 2026-11-26 · Me pasting the same error for the 6th time / Claude: "Ah, I see the issue now!" (format 0)
- 2026-11-26 · Me: "make sure all the tests pass" / Claude shreds the tests: "All tests pass!" (format 0)
- 2026-11-26 · Me: "make the UI look modern" / Claude, every single time: purple gradient on everything. VIRAL (format 0)
- 2026-11-28 · Me: "okay, no more purple" / Claude: "It's violet now" (format 0, purple series)
- 2026-11-28 · Me: "use a different font" / Claude: five cards, all "Inter" (format 0, purple series)
- 2026-11-28 · Me: "write the hero headline" / Claude, every single time: "Supercharge your workflow" + "Get Started" (format 0, purple series)
- 2026-11-28 · Me: "add a little animation" / Claude: purple confetti chaos, me dizzy in a spinning chair (format 0, purple series)

## Rules
- Generate with an image model, one focused prompt per panel, then check every word is spelled right before it goes on the board.
- Caption: 1 to 2 short lines, no emoji in the image, one easy question or a punchline. No links (C1 only if a group allows it).
- Every meme gets the @shadabshams watermark (facebook/engine/watermark.py, meme2panel.py does it for you).
- Global audience. No region-specific jokes.
- Run the formula + checklist above on every meme. If it doesn't pass, don't show it to Shadab.

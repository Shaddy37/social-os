# SLOP.md: the AI tells check.mjs fails

Adapted from blader/humanizer (26 patterns built on Wikipedia's "Signs of AI writing") plus Shadab's own flops.
`brand/rules.json` (`banned_phrases`, `banned_words`) holds them. check.mjs fails any match in the caption and in slot
text. This file is the why, so you can rewrite instead of swapping one tell for another.

## How to fix a draft (4 passes, in order)

1. **Mark** every tell in the whole draft, strongest first. Do not patch one phrase at a time.
2. **Rewrite** keeping every true claim. Add no new facts. If a detail is missing, ask Shadab.
3. **Read it out loud.** Check nothing was added or dropped. Scan again for the 4 strongest: not-X-but-Y, dramatic
   closers, groups of three, dashes.
4. **Final pass:** vary sentence length. Short. Then a longer line that carries the detail.

## The tells

| tell | looks like | do this instead |
|---|---|---|
| not X but Y | "not only fast but safe", "it's not a tool, it's a teammate" | say the one true thing |
| dramatic closer | "Let that sink in.", "Read that again.", "That's the real win." | cut it; the line before should land on its own |
| fake-deep saying | "at its core", "the real question is", "what really matters" | say the specific claim |
| run-up | "Here's the thing", "Let's break it down", "Real talk" | start with the point |
| arguing with no one | "Don't get me wrong", "I'm not saying" | cut the defence |
| forced groups of three | "faster, smarter, better" | keep the items that each add a different fact |
| overused AI words | additionally, showcase, testament, underscore, vibrant, groundbreaking, cutting-edge, transformative, empower | the plain word |
| is-dodge | "serves as", "stands as", "boasts" | is, are, has |
| inflated significance | "plays a key role", "evolving landscape", "exciting times ahead" | say what it does |
| borrowed authority | "experts say", "studies show" | name the person or study and the number |
| chatbot residue | "I hope this helps", "Great question" | cut it |
| vague hype | "changes everything", "mind-blowing", "nobody is talking about this" | what changed, with a number |
| dashes | the long and the medium dash | comma, colon or full stop |

## What is NOT slop (keep it)

- Short punchy lines with a number in them. "One file." "All certified." Those won him 79k and 72k.
- "Most people..." openers that correct a real habit. They are his W2 formula.
- A real question at the end. All 15 of his best posts had one.

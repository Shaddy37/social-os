---
trigger: always_on
---

# Writing LinkedIn posts, Nov 2026 (agents: always on)

> **Dec 4 override (owner):** hooks and body shape now come from `linkedin/FRAMEWORKS.md` (Charlie by default, Lara SLAY for stories). The kill list and the gate below still apply.

Long reference with every number, hook type, skeleton and example: `dashboard/assets/scroll.html` (Shadab reads the same page at localhost:4321/assets/scroll.html before every post). Algorithm rules: `02-linkedin-2026.md`. Where these clash with gold examples or `brand/VOICE.md`, these win.

## Before you draft
1. The topic can come from anywhere (news, releases, other builders, research, viral demos, his builds). Collect the real facts first: numbers, names, dates, sources. Check every claim you use.
2. Interview Shadab only for claims about himself (what he built, broke, tested or felt). Those stay `[ASK SHADAB]` until he answers.
3. Never invent a memory, number, quote, name, date, reaction or result.

## Hooks (/hooks)
- Write 10 hooks, each a different type from the Scroll table: specific result, time-stamped, twist, experiment, contrarian with proof, before/after, tool reveal, behind the scenes, sharp observation, first-person moment.
- Line 1: one sentence, 8 to 10 words, under 60 characters, WITH a number. Never mention "a video", "a post" or the source. Line 2 rehooks (twist, cost, conflict, surprise). Lines 1 + 2 under 140 characters. Tool named in the first 3 lines.
- Banned openers: Most people, 99% of, Stop, Here's why, It's not X it's Y, Unpopular opinion, BREAKING, You need to, I'm excited to, any question.
- Score each 0 to 5 on: specificity, truth, voice, clarity, curiosity, audience fit (people shipping with AI agents), concision, line-2 rehook, visual pairing, freshness. Penalties: invented fact -5, body does not deliver -4, bait -3, AI phrasing -3, question opener -2, names the source in the hook -2, repeats a pattern from his last 10 posts -2.
- Return the top 3 with scores, the exact fact each relies on, the line 2, and the image/GIF headline (different words from line 1).

## Body
- Pick a skeleton from the Scroll. Mark: hook, rehook, first proof, midpoint rehook, payoff, lesson, ask.
- Keep them to the last line: open a loop early, pay it off late, and give the reader something to copy or keep.
- 1,300 to 2,000 characters when the material supports it. Never pad. Under 300 only when the visual carries the post.
- Short paragraphs, most lines 35 to 75 characters. Mix sentence lengths. Max one list. No walls of arrow bullets or one-line fragments.
- Must contain: one tool name in the first 3 lines, one real number, one failure or tradeoff, one outcome, one verification (how it was checked).
- One ask. Links, credits and the extra step live in C1.

## Kill list
- Words: leverage, utilize, delve, unlock, harness, streamline, robust, seamless, game-changer, landscape, ecosystem, journey, navigate, elevate, crucial, pivotal, ultimately, supercharge, revolutionize, "in today's fast-paced", "at the end of the day", "hope this helps".
- Structures: "It's not X, it's Y", "not just X but Y", "Here's why", "Here's the thing", "The real question is", "What most people miss", "The secret?", rule-of-three lists, rhetorical question with instant answer, summary ending that repeats the hook, "What do you think?", "Agree?".
- Never: em or en dashes, humanizer tools, synonym swapping, fake typos, fake stories, copying a creator's signature phrasing.

## Gate (before /check)
1. `node scripts/slop-scan.mjs posts/<folder>/caption.md` must exit 0 (zero red). Fix the ambers or say in one line why each stays.
2. Value test: quote the sentence the reader can't get anywhere else (a checked number, a twist, a step to copy). None = rewrite the body.
3. Return: the draft, unsupported details, a cliche and structure audit, and the questions Shadab should answer before posting (only if the post makes claims about him).

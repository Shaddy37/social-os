---
description: 3 post ideas from what is trending TODAY. Shadab picks one. Never an idea from nowhere.
---

# /idea: 3 trending ideas, he picks 1

**The topic comes from the trend. The pillar is only the angle.**
Never pick a topic from your memory (your memory is months old). Never write "a post about X" because X sounds nice.
Shadab's rule: "we choose the best trending topics, always".

1. Run `npm run today`. Write down: pillar, funnel, format, and the `trends` line.
2. If the trends line says older than 12h, FIXTURE, or none: run `npm run trends`. Wait for it.
   On Mondays, or when every topic in the top 8 scores under 6, run `npm run trends -- --social` (LinkedIn + X, costs a few cents).
   If `npm run trends` prints FAIL no internet: **STOP.** Tell Shadab. Do not make up trends.
3. Read `data/trends.md`, top 8 only. Then read (skip missing files, never invent them):
   `brand/WINNERS.md` (his 4 winning formulas and his flops, READ IT ALL), `brand/GROWTH.md`, `data/my-top.md`, `data/winners.md` top 10 rows, `examples/INDEX.md` last 14 rows, `brand/PROOF.md`, today's pillar in `brand/VOICE.md`.
4. **Topic test.** Score each of the top 8 from 0 to 2 on seven things. Keep only 11/14 or more, and "simple" must score 1 or 2.

| test | 2 | 1 | 0 |
|---|---|---|---|
| hot | score 8+ or 2+ sources | score 5 to 8, one source | under 5 |
| lane | about a tool he uses daily (Claude Code, OpenCode, Codex, Hermes, Antigravity, Gemini) | AI building in general | anything else: DROP |
| his angle | he can DO or SHOW something real today (run it, test it, compare it with his setup, tie it to his 2 products) | only an opinion | nothing to add: DROP |
| number | the trend line has a real number (stars, points, %, $) | a number exists but needs a lookup | no number |
| fresh for him | not in his last 14 days AND LinkedIn says EARLY or unknown | LinkedIn says warming or CROWDED (needs a sharper angle) | he posted it already: DROP |
| formula | fits W1 insider news (under 48h), W2 you-are-using-it-wrong, W3 free resource with a count, or W4 money (brand/WINNERS.md) | close to one | about himself with no news or lesson, or about LinkedIn writing: DROP (those got 37 to 136 impressions) |
| simple | a stranger who has never coded gets it in 5 seconds: a free thing, a price, a ban, a famous company, a habit | technical, but you can say what changes for a normal person in one plain line | needs tech knowledge to care (APIs, tokens, protocols): DROP (REJECTED 15) |

   Before you score "simple", run `.agents/skills/plain-words` on the topic. For the top 2, if `.agents/skills/last30days` is installed, run it: what real people said this month decides close calls.
   If fewer than 3 topics pass, show the ones that pass and say "only N passed today". **Never lower the bar.**
5. Fit today's pillar onto the trend (from `npm run today`):
   - **Tool Breakdowns**: "I ran <it> on <my real thing>. Here is what changed."
   - **Honest Takes**: "Everyone says <X> about <it>. After <real use>, my take is <Y>."
   - **System Reveals**: "Where <it> sits in my setup, and what I changed because of it."
   - **Trend Commentary**: "What <it> means for solo builders, in 3 points."
   - **Screenshot Bangers**: a real screenshot of him using it. He sends the screenshot.
   - **Weekly Recap** (Sunday): "This week in AI, in 5 lines." One line per post this week. The soft link (newsletter or ApePublish waitlist) goes in C1.
   - **Client Wins**: only with a real client result Shadab gives you. Otherwise use Honest Takes.
6. Write exactly this in chat. Nothing else:

```
Trends read at <time from the data/trends.md header>.

1. T<n> · <trend title, short> · score <score>
   idea: <one sentence: his angle, with a number or a named tool>
   test: hot 2 · lane 2 · angle 2 · number 2 · fresh 1 · formula 2 · simple 2 = 13/14
   formula: W1 insider news | W2 using it wrong | W3 free resource | W4 money
   shape: catalogue | ranked | system | steps | compare | cost
   needs from you: <what Shadab must DO or TELL you first, e.g. "run unslop on the Ape dashboard (30 min), send before and after screenshots">

2. ...
3. ...

Which one? 1, 2 or 3
```

7. Make the 3 ideas 3 different topics, and 3 different shapes when you can.
8. **STOP. Wait for his number.** Then run `npm run new -- <slug> --trend T<n>` and go back to /post step 5.

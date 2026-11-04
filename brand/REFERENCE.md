# REFERENCE.md: what the target posts look like, and why

The worlds in `worlds/` already do all of this. This file exists so you understand WHY, and so you never
"improve" a graphic into AI slop. The full per-post analysis is in `references/REFERENCES.md`.

## The DNA (from 15 posts Shadab picked: 13 Charlie Hills, 1 Muhammad Ayan)

1. **One organising shape**, picked from the content. Never a generic card grid.
2. **Headline:** 2 lines, heavy grotesk, tight tracking. ONE accent phrase.
3. **Sub row:** bold clause + grey clause + round headshot + name. The byline lives in the header.
4. **Proof is the texture:** real logos, star counts with the date read, file paths, exact commands.
   Every row names a tool and carries a number.
5. **Section colours:** each section owns one hue (border, tab, faint tint). Text stays dark.
6. **Mono only for typed strings:** paths, commands, file names.
7. **Frame 1 is a complete graphic.** Motion only adds focus. One motion idea per post.
8. **Footer:** one plain line or follow pill + one button. Never a motivational band.

## Shadab's two themes (the post alternates: one day light, next day dark)

| token | light | dark |
|---|---|---|
| canvas | #F4F5F9 + faint grid | #0B1220 + faint grid |
| ink (headline) | #0B1220 | #EEF2F9 |
| body | #343D52 | #C9D3E4 |
| muted | #687187 | #93A0B8 |
| line | #E1E4EE | #1E2B45 |
| window / card | #FFFFFF | #111A2E / #16203A |
| accent gradient | #6D28D9 → #C026D3 → #EA580C | #A78BFA → #E879F9 → #FF8A50 |

Section hues (light / tint / dark): violet #7C3AED/#F4EFFF/#A78BFA · blue #2563EB/#EEF4FF/#60A5FA ·
green #059669/#E8F7F1/#34D399 · orange #EA580C/#FFF1E8/#FB923C · pink #DB2777/#FDEEF5/#F472B6 ·
teal #0D9488/#E6F7F5/#2DD4BF.

Fonts: Space Grotesk (everything) + JetBrains Mono (typed strings only). Two fonts, never a third.
Never pure black, never pure white.

## Output spec

- Still: 1080x1350 (4:5) rendered at 2x = 2160x2700 PNG.
- GIF: 10 s loop, 25 fps, even 40 ms frames, bayer dither. Motion uses translate and opacity only, never scale (scale makes text shimmer).
- Comment C1 image: the winner in the other theme.

## Charlie's 29 tells of AI design, and who stops each one

T = the world (worlds/*.html) already handles it. C = check.mjs catches it. **YOU = you must watch it.**

| # | tell | who |
|---|---|---|
| 1 | exactly one accent, used with discipline | T + C |
| 2 | the accent is the subject's colour | T (house gradient by decision, see DESIGN.md) |
| 3 | no fill or pill behind a word | T (star pills are a logged exception) |
| 4 | never two accented phrases, never on a small word | C + **YOU** (no accent on in/to/my/the) |
| 5 | never the purple-to-blue gradient | T (ours is violet → magenta → orange) |
| 6 | two typefaces max | T |
| 7 | one type scale in real numbers | T |
| 8 | mono only for typed strings | T + **YOU** (only paths/commands in `cmd` and `path` slots) |
| 9 | no italic as emphasis | T |
| 10 | no coloured strip down a card edge | T |
| 11 | no emoji in place of icons | **YOU** (never put emoji in slots) |
| 12 | no loop arrow | **YOU** (no ↻ in slots) |
| 13 | no motivational band at the bottom | T |
| 14 | no bar without a real quantity | T + C (bar values are raw numbers from facts) |
| 15 | no stock hands, no robot | **YOU** (never generate images) |
| 16 | every row on a dense list is one line | C (char limits + render report) |
| 17 | no orphan word on a last line | C (render report) + **YOU** |
| 18 | dead space = content shortage | **YOU** (use 12 cards, not 9, when you have 12 real items) |
| 19 | one full sentence per cell | **YOU** (desc slots are full sentences) |
| 20 | a device starts and finishes somewhere | T |
| 21 | arrowheads meet their line | T |
| 22 | the topic is visible in the drawing | **YOU** (real logos, real names, real paths) |
| 23 | never shrink type to fit: cut a row | T + C (limits; never edit CSS) |
| 24 | vary box sizes | T |
| 25 | people read the shape, not the small text | the headline + structure carry the claim |
| 26 | a clean checklist can pass a bad build | Shadab picks the winner, not you |
| 27 | never ship the first version | 3 variants every day |
| 28 | 4 variants = 4 ideas, not one text set 4 ways | C + **YOU** (3 headline angles) |
| 29 | one template reused for everybody looks like theirs | references first: his version of a reference he liked, a template only after his yes, worlds only when he says (law 22) + the repeat guard |

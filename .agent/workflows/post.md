---
description: The whole daily post, start to finish. Run this every day.
---

# /post: today's post, start to finish

Do these in order. Each step points to its own workflow. Never skip a STOP.

0. Run `npm run li:90`. LOCKED = stop and tell Shadab (`linkedin/FRAMEWORKS.md` step 0). Then pick the framework (step 1) and write `Framework: charlie` or `Framework: lara` in brief.txt.

1. Run `npm run today`. Read the pillar, funnel, format and theme.
2. If it lists an OPEN POST, do its "next" step and continue from there. Do not start a new post.
3. Run `npm run trends` (skip only if `today` says trends are under 12h old). Then run /idea. **STOP: Shadab picks one idea.**
4. Run `npm run new -- <slug> --trend T<n>` (slug = 2 to 4 words, lowercase, dashes, e.g. `unslop-test`; T<n> = the trend he picked).
5. Run /detail. **STOP: wait for his 3 answers.**
6. Run /hooks. **STOP: he picks 1 hook and 1 title.**
7. Run /facts.
8. Format branch (from post.json):
   - `graphic`: run /design, then `npm run variants -- posts/<folder>`, then /graphic, then /caption, then /check.
   - `text`: run /caption, then /check. No graphic.
   - `screenshot`: ask Shadab for the real screenshot file. Put it in the post folder. Run /caption, then /check. Never make or edit a screenshot.
9. **STOP: graphic days: show `out/sheet.png`, ask "Which one wins: <world A>, <world B> or <world C>?"**
10. Graphic days: run `npm run gif -- posts/<folder> --only <winner>`, then the other theme for comment C1:
    `npm run render -- posts/<folder> --only <winner> --theme <the other theme>`
11. Hand Shadab: the GIF, the other-theme PNG (C1) and caption.md (Facebook is on hold). If a variant was a new "my version", ask him yes or no on it and run `npm run ref -- yes|no`. Run /ship once he says he posted.

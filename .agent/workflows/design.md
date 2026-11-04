---
description: The THINK step. References first (law 22): pick the shape, get the menu of templates and references that fit, write 3 concepts. Worlds only when Shadab says.
---

# /design: think before you build

**References first (AGENTS law 22).** `npm run design` lists APPROVED templates, then studied references with no template yet (`make=` lines: build them with `npm run ref -- make rNN <name>`, a strong-model job, see references/templates/README.md). Read brand/TASTE.md and brand/CHARLIE.md, OPEN every reference you pick. Add `--worlds` ONLY when Shadab asked for worlds; then the steps below apply as before.

You are choosing WHERE this post lives. 3 concepts = 3 different worlds = 3 different ideas.

1. Read `posts/<folder>/brief.md` and `hooks.md` (the PICKED title).
2. Pick the content **shape**. Exactly one of:
   - `catalogue` 9 to 12 tools/repos/resources, each with a real number
   - `ranked` 6 to 12 things ranked by one real number
   - `system` Shadab at the top, groups of things under him
   - `steps` a process in order
   - `compare` two sides: before/after, A vs B, what people think vs what I did
   - `cost` what something took: money, time, tools, people
3. Run `npm run design -- posts/<folder> --shape <shape>`.
   It writes `design.md` with suggested concepts A, B, C and a menu of OPEN and BLOCKED worlds.
4. Open `design.md`. Fill every `<<FILL>>` above the Menu line:
   - **one-second read**: what a scroller understands without reading (e.g. "12 tools, 1 person, 2 products")
   - **hero**: the one biggest thing on the canvas
   - **why** under A, B and C: one line each, why that world fits THIS post
5. You MAY swap a suggestion, but only for another world, structure or motion listed as OPEN in the menu. Keep:
   - 3 different worlds
   - at least 2 different structures
   - nothing from "structures to avoid" or "motion to avoid"
6. Each concept gets its own headline angle later (tell 28). Write the angle in its "why" line. Examples:
   - orgchart: how it is organised · terminal: how I actually run it · receipt: what it took · split: belief vs reality · leaderboard: who wins on the number
7. Run `npm run variants -- posts/<folder>`. It creates the 3 empty world files.
8. Next: /graphic.

Look at `examples/_gold/design.md` for a finished one.

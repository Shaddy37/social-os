# Four famous Claude Code setups, one task, one scorecard

Same small app (linkbox, a bookmarks CLI with one real bug and two features to add), same task words, same answers to every question, five setups:

- 00 Vanilla Claude Code (the control)
- 01 Boris Cherny, creator of Claude Code (recreated from his public thread)
- 02 Garry Tan, gstack
- 03 Matt Pocock, mattpocock/skills
- 04 Addy Osmani, agent-skills
- 05 My blend of what all four share

Each run is scored by 14 hidden acceptance tests the agent never sees (bug fixed, features right, data file contract kept, no dependencies, no stray files), its own tests, the size and scope of the change, and what you log yourself: minutes, cost and how many messages you had to type.

Requirements: Claude Code, Node 18+, Git. Bun only for gstack.

Start: read setups/00-vanilla/RUN.md and do that one first. Then the rest in order. Run `node bench/check-clean.mjs` before every run.
When you have scored at least two: `node bench/compare.mjs`.

I tested the bench itself. The untouched app scores 5/14 (the tests for things that already work and must keep working). A careful hand-written solution scores 14/14 with nothing outside the task; a deliberately sloppy one scores 4/14 and gets flagged for changing the data file, store.js and package.json.

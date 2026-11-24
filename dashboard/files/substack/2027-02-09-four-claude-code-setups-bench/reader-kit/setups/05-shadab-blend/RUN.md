# 05 My blend: the habits all four share, in one small project setup

After reading all four setups, the same five habits show up in every one of them, in different clothes. This setup keeps only those, in about 60 lines, project-level, nothing global.
1. Align before building (Matt's grilling, Garry's office hours, Addy's /spec, Boris's plan mode).
2. A plan you approve before code.
3. Scope discipline: touch only what the task needs (Addy's rule, Boris's team CLAUDE.md).
4. Verification as the exit: tests plus a real run of the thing (Boris's tip 13, Addy's principle 3, Matt's TDD, Garry's /qa).
5. Every mistake becomes a rule (Boris's CLAUDE.md, Matt's /retro, gstack's /learn).

Install: `node bench/new-run.mjs 05-blend`, copy setups/05-shadab-blend/files/. into the run, commit, `git tag -f start` (same as 01).
Run: start `claude`, `/align` and paste TASK.md, answer from ANSWERS.md, approve the plan, then `/done-check`. Log and score with the name 05-blend.

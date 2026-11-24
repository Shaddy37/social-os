# 03 Matt Pocock (Total TypeScript, AI Hero): small composable skills, grill first

Source: github.com/mattpocock/skills (MIT), read on 24 November 2026: "My agent skills that I use every day to do real engineering - not vibe coding." His diagnosis: agents fail from misalignment, verbosity, code that does not work, and a ball of mud. His fix: a grilling session before any code, a shared glossary, red-green-refactor TDD, and caring about design.

Install (official Claude Code marketplace):
  claude plugin install mattpocock-skills@claude-plugins-official

Run:
1. `node bench/new-run.mjs 03-matt`, `cd runs/03-matt/linkbox`, start `claude`.
2. `/setup-matt-pocock-skills`. Answers: issue tracker = local files; triage labels = bug, feature; docs = docs/.
3. `/grill-with-docs` then paste TASK.md. Answer every question from ANSWERS.md. (Count each answer as a message.)
4. `/to-spec`, then `/implement` (it drives /tdd and closes with /code-review).
5. Exit, log and score with the name 03-matt. The glossary, ADRs and spec it writes show up under "Extra documents": that is the point of his approach, not a penalty.

Remove after the run: `claude plugin uninstall mattpocock-skills@claude-plugins-official` (or /plugin, Installed, uninstall), then `node bench/check-clean.mjs`.

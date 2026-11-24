# 04 Addy Osmani (Google): senior-engineer lifecycle as skills

Source: github.com/addyosmani/agent-skills (MIT) and his post "Agent Skills" (addyosmani.com, 3 May 2026). Six phases, each a command: /spec, /plan, /build, /test, /review, /ship, plus /code-simplify. The ideas he most wants you to steal: process over prose, anti-rationalization tables ("I'll write tests later" -> "There is no later"), verification as the exit criterion, progressive disclosure, scope discipline ("touch only what you're asked to touch").

Install (inside Claude Code):
  /plugin marketplace add addyosmani/agent-skills
  /plugin install agent-skills@addy-agent-skills

Run:
1. `node bench/new-run.mjs 04-addy`, `cd runs/04-addy/linkbox`, start `claude`.
2. `/spec` then paste TASK.md. Answer from ANSWERS.md.
3. `/plan`, then `/build`, then `/test`, then `/review` (each one message). Skip /ship.
4. Exit, log and score with the name 04-addy.

Remove after the run: /plugin, Installed, uninstall agent-skills (and remove the marketplace), then `node bench/check-clean.mjs`.

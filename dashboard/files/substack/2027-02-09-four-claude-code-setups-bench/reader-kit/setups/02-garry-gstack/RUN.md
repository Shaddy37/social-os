# 02 Garry Tan (Y Combinator): gstack, a virtual engineering team in slash commands

Source: github.com/garrytan/gstack (MIT), read on 24 November 2026. "This is the open source software factory I use every day." Roles as commands: /office-hours, /plan-ceo-review, /plan-eng-review, /review, /qa, /ship, plus safety guards like /careful and /freeze.

Read this before you judge it: the gstack README itself reports a November 2026 test on 100 everyday GitHub bugs and features where Claude Opus 5.5 fixed 58 with gstack and 61 of 99 without it, and says to use gstack "for the workflow, the reviews, the shipping steps and the safety guards, not for a higher fix rate." Our bench measures exactly those other things.

Needs: Git and Bun 1.4.2 or newer (bun.sh). Node.js on Windows.

What install changes on your machine (it is global, so remove it after this run):
- Clones into ~/.claude/skills/gstack and links its skills there.
- Registers hooks in ~/.claude/settings.json: skill routing (UserPromptSubmit), skill contracts (Stop), a destructive-command check (PreToolUse), a session timeline Stop hook.
- Adds a "gstack" section to your global CLAUDE.md if you paste the README prompt.
Run `node bench/check-clean.mjs` after install: you should see these. That is expected for this run only.

Install (paste into Claude Code, from the README, 24 Nov 2026):
  Install gstack: run git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup

Run:
1. `node bench/new-run.mjs 02-gstack`, `cd runs/02-gstack/linkbox`, start `claude`.
2. `/plan-eng-review` then paste TASK.md. Answer from ANSWERS.md. Approve the plan and let it build.
3. `/review` (one message).
4. `/qa` and say: "This is a CLI, test it on a temp copy of the data file." (one message)
5. Skip /ship and /land-and-deploy: there is no remote and no PR in this bench.
6. Exit, log and score with the name 02-gstack. Note in --notes how many questions it asked and anything it pushed back on.

Remove after the run (official): `~/.claude/skills/gstack/bin/gstack-uninstall`, then delete the gstack section from ~/.claude/CLAUDE.md, then `node bench/check-clean.mjs`.

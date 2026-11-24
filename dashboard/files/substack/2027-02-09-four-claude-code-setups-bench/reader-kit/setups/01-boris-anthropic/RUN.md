# 01 Boris Cherny (Anthropic, creator of Claude Code): vanilla plus a few sharp habits

Source: his public 15-post thread of 2 January 2026 (threadreaderapp.com/thread/2007179832300581177). His real files are not public, so the files in files/ are my recreation of exactly what he describes, adapted to this repo. Nothing here is invented beyond that.

What he does, and what this setup copies:
- A team CLAUDE.md in git, where every mistake Claude makes becomes a line ("Anytime we see Claude do something incorrectly we add it to the CLAUDE.md"). Theirs is about 2.5k tokens. Ours starts small, on purpose.
- Most sessions start in plan mode (Shift+Tab twice). Go back and forth until the plan is good, then switch to auto-accept edits. "A good plan is really important!"
- Slash commands for every inner-loop job, checked into .claude/commands/. His famous one is /commit-push-pr, which pre-computes git status with inline bash. Ours is /commit (this repo has no remote).
- Subagents: code-simplifier (cleans up after Claude is done) and verify-app (tests end to end).
- A PostToolUse hook that formats code after every edit. This repo has no formatter and no dependencies are allowed, so our hook runs a syntax check on the edited file in the same slot.
- No --dangerously-skip-permissions. Safe commands are pre-allowed in .claude/settings.json.
- His most important tip: "give Claude a way to verify its work. If Claude has that feedback loop, it will 2-3x the quality of the final result."

Install (project only, nothing global):
1. `node bench/new-run.mjs 01-boris`
2. Copy everything inside setups/01-boris-anthropic/files/ into runs/01-boris/linkbox/ (it includes the hidden .claude folder: on a Mac press Cmd+Shift+. in Finder to see it, or run `cp -R setups/01-boris-anthropic/files/. runs/01-boris/linkbox/`).
3. In the run folder: `git add -A && git commit -qm "boris setup"` so the setup files do not count as the agent's work. Then `git tag -f start`.

Run:
1. `cd runs/01-boris/linkbox`, start `claude`, press Shift+Tab twice to enter plan mode.
2. Paste TASK.md. Answer from ANSWERS.md. When the plan is good, approve it and choose auto-accept edits.
3. When it is done: `/simplify-and-verify` (one message).
4. Then `/commit`.
5. Exit, log and score as in 00-vanilla, with the name 01-boris.

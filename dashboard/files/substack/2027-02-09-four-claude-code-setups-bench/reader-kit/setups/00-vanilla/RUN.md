# 00 Vanilla: Claude Code with nothing added (the control)

Why: every other setup is measured against this. Boris Cherny, who created Claude Code, says his own setup is "surprisingly vanilla", so this is closer to his than you might think.

Install: nothing. Run `node bench/check-clean.mjs` first and make sure it says Clean.

Run:
1. `node bench/new-run.mjs 00-vanilla`, then `cd runs/00-vanilla/linkbox` and start `claude`.
2. Paste TASK.md (everything below the line). Do not use plan mode, do not add instructions.
3. Answer questions only from ANSWERS.md. Count every message you type.
4. When it says it is done, type: `Run the tests and show me the result.` (one message, it counts).
5. Exit. Back in the kit folder: `node bench/log-run.mjs 00-vanilla --minutes N --cost N --messages N --notes "..."` then `node bench/score.mjs 00-vanilla`.

Cost: type `/cost` (or `/usage` on a subscription) before you exit and copy the number.

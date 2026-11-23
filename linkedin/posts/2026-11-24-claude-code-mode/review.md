# Review: 2026-11-24-claude-code-mode

post-sha: cb7c4b36fa46baf01d629f960ba4efd7c772901226b957eceb6016e0d289fb00
Compared against: I tested 12 Claude Code hooks. 5 saved me hours (7.5x, 2026-04-03, https://www.linkedin.com/posts/x-32)
Held out: The creator of Claude Code shared how his team trains 40 agents (8.9x, 2026-04-27, https://www.linkedin.com/posts/x-18)

## Side by side (auto)

| | this post | closest winner (7.5x) | held-out winner (8.9x) |
|---|---|---|---|
| line 1 | "Claude Code stopped making one tool call at a time." | "I tested 12 Claude Code hooks. 5 saved me hours" | "The creator of Claude Code shared how his team trains 40 age" |
| line 1 words / chars | 10 / 51 | 10 / 47 | 12 / 63 |
| number in line 1 | no | yes | yes |
| I / my in lines 1 to 3 | no | yes | yes |
| named tools | claude code, claude | claude code | claude code |
| list items | 5 | 3 | 3 |
| story (I did / I built / I tested) | no | yes | yes |
| ends with a question | no | no | no |

## Defects
- [x] body: v1 was one dense paragraph plus a flat list, nothing to save -> v2 splits it into 5 headed steps with 2 lines each, one sentence per line
- [x] body: v1 had no "why should I care" before the steps -> v2 opens with the old loop (Read. Edit. Bash.) so the change lands
- [x] body: v1 had no information gain, anyone could paste the release note -> v2 adds the catch: the auto-mode review can't see run-time values, plus the 2-hour background limit
- [x] graphic: Shadab, Nov 24: Charlie step-flow v2 "looks bad", wrong colors, no website wanted -> v4 in my brand: gradient phrase, real Claude Code terminals before vs after, real headshot, no aifloxium, packed rows
- [x] asks: graphic pill said Save and caption said Repost (2 asks) -> caption now ends on the same Save line
- [x] close: v1 ended on a vague "big speed-up" claim I can't back -> v2 ends on one concrete take (branch first, tighten deny rules) and one ask

## Accepted trade-offs
- no number in line 1: the only real numbers are the version and the 2 hours, both weaker hooks than the change itself; line 2 carries "5 steps"
- no I/my and no story in lines 1 to 3: Shadab has not run Code Mode yet, and invented first-person results are banned; add one true line after a real run
- longer than both winners (about 1,350 vs about 200 chars): a 5-step how-to needs the room, and it stays inside the 1.3K to 2K rule

## Charlie post-scorer (/40, finished = 38+)
v1: Hook 8, Voice 7, Value density 6, Publish readiness 7 = 28/40 (rewrite)
v2: Hook 9, Voice 9, Value density 10, Publish readiness 10 = 38/40 (finished; untraceable first-person facts: none)

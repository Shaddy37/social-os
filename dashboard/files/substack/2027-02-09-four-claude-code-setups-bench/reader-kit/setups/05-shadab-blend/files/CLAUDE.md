# Working rules (keep this file under 60 lines)

## Before code
- Restate the task in 3 bullets and list every assumption. Ask about anything that changes behaviour. One message, all questions at once.
- Write the plan as a numbered list of small steps, each with how it will be verified. Wait for approval.

## While coding
- Touch only files the plan names. If another file needs a change, stop and say why.
- No new dependencies. No changes to data formats, public output or file shapes unless the task says so.
- Test first for every behaviour you add or fix: write the failing test, see it fail, make it pass.

## Done means
- `npm test` passes, and you ran the real program on a temp copy of the data and pasted the output.
- You listed what changed, file by file, in one line each.
- You never say "done" without that evidence.

## This project
- Test: `npm test`. Try: `LINKBOX_FILE=/tmp/lb.json node src/cli.js ...`. Never use data/bookmarks.json while testing.
- data/bookmarks.json shape is a contract: `{ version: 1, items: [{ id, url, title, tags, addedAt }] }`.

## Mistakes to never repeat (one line each, newest last)
- (empty)

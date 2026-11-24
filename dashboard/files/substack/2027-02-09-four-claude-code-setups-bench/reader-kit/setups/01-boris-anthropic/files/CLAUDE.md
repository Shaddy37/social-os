# linkbox

Tiny bookmarks CLI. Node 18+, ES modules, zero dependencies.

## Commands
- Test: `npm test` (node --test). Run it after every change.
- Try it: `LINKBOX_FILE=/tmp/lb.json node src/cli.js list` (never point it at data/bookmarks.json while testing)

## Rules
- data/bookmarks.json shape is a contract read by other tools: `{ version: 1, items: [{ id, url, title, tags, addedAt }] }`. Never change it.
- No new dependencies.
- Keep changes to what the task asks. No drive-by refactors.

## Mistakes Claude made before (add one line every time it happens)
- (empty: add the first one when it happens)

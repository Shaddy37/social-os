---
description: Get the newest OS from GitHub. Brain pushes every improvement there. Run it first, every day.
---

# /update: pull the latest OS

Shadab never runs git or npm by hand. You do all of it.

1. Run `git pull --ff-only`.
   - "Your local changes would be overwritten": run `git stash`, `git pull --ff-only`, `git stash pop`.
   - Anything else fails, or a conflict: stop and show Shadab the last 10 lines.
2. If a zip whose name starts with `linkedin-os-` is in the repo root (images Brain sent):
   - Unzip it at the repo root (overwrite) and delete the zip.
   - `git config http.postBuffer 524288000` (big pushes time out without it).
   - Commit and push ONE folder at a time, so no single push is huge. For each of `references/charlie`, `references/ayan`,
     `references/gold`, `references/mine`, `references/comments`, `stickers/photos`, `examples` that changed:
     `git add <folder>`, `git commit -m "images: <folder>"`, `git push`.
   - Then `git add -A`, `git commit -m "images from Brain"` (skip if nothing left), `git push`.
   - A push fails with 408 or a timeout: run the same `git push` again. Still failing: stop and show Shadab the last 10 lines.
   - A push is rejected ("fetch first" or "non-fast-forward", Brain pushed while you were pushing): run `git pull --rebase`, then `git push` again.
3. If `package.json` changed in this pull: `npm install`.
4. `npm run selftest`. It must say ALL PASS. If not, stop and show Shadab the FAIL lines.
5. Tell Shadab in one or two lines what is new (from `git log --oneline -5`), in plain English.
6. Then run `npm run today` and do the next step it prints.

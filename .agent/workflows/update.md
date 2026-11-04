---
description: Get the newest OS from GitHub. Brain pushes every improvement there. Run it first, every day.
---

# /update: pull the latest OS

Shadab never runs git or npm by hand. You do all of it.

1. Run `git pull --ff-only`.
   - "Your local changes would be overwritten": run `git stash`, `git pull --ff-only`, `git stash pop`.
   - Anything else fails, or a conflict: stop and show Shadab the last 10 lines.
2. If a zip whose name starts with `linkedin-os-` is in the repo root (images Brain sent):
   unzip it at the repo root (overwrite), delete the zip, then `git add -A`, `git commit -m "images from Brain"`, `git push`.
3. If `package.json` changed in this pull: `npm install`.
4. `npm run selftest`. It must say ALL PASS. If not, stop and show Shadab the FAIL lines.
5. Tell Shadab in one or two lines what is new (from `git log --oneline -5`), in plain English.
6. Then run `npm run today` and do the next step it prints.

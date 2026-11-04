# Mission 02: references first, Facebook on hold, the Goldman post

Written by Brain on 4 Nov 2026. Antigravity runs it in the linkedin-os folder, one step at a time.
Every command works in PowerShell and in a bash terminal. Show the output of every command.
**STOP** means: stop, tell Shadab what you saw, wait for his answer.

## What changed (read this once, so you understand the new rules)

Shadab, 4 Nov evening, in his words: "keep fb on hold", "use worlds only when i say", "see them understand them and
then make my version for it, if i approve it then you will create worlds for that too", "reference is very important,
do not forget them", "you will make templates for references too".

- **Facebook is ON HOLD.** A post ships 4 things: the LinkedIn post, the X post, C1 + C2, the DM. No Facebook post,
  no facebook.png, until Shadab says it is back. (`brand/rules.json` caption.facebook.on_hold = true)
- **References first.** Every new design starts from a reference in `references/` (cards in `references/cards/`).
  Brain or you make "my version" of it as a template in `references/templates/` (ids start with `ref-`).
  Shadab says yes or no. Only a yes can become a world, and only when he asks. The world menu (`npm run design -- --worlds`)
  is for when Shadab says "use a world".
- **Every reference he pastes gets saved the same day** with `/ref` (see `.agent/workflows/ref.md`).
  At month end `/review` reads them all (see `.agent/workflows/review.md`). Laws 22 and 23 in AGENTS.md.
- **Brain already pushed** the new files: `scripts/ref.mjs`, the cards, the templates, `brand/CHARLIE.md` (what Charlie's
  blog teaches), `brand/TASTE.md`, `references/TASTE-LOG.md`, and the Goldman post. This mission brings the 19 old files
  up to date so the scripts understand all of that.

## Step 1. Nothing local gets lost

Run: `git status --short`

- Nothing printed: go to step 2.
- Anything printed: **STOP.** Show Shadab the list and ask: "Keep these (I commit them first) or throw them away?"
  Do what he says, then go on.

## Step 2. Get the latest repo

Run: `git pull --rebase origin main`

It must finish without the word CONFLICT. On a conflict: run `git rebase --abort`, then **STOP** and paste the output.

## Step 3. Apply Brain's update (19 files)

Run: `git apply --3way --whitespace=nowarn setup/missions/02-os-update.patch`

- No error: go to step 4.
- An error: run `git reset --hard` (safe: step 1 made sure there was nothing of yours to lose), then try once more:
  `git -c core.autocrlf=false apply --3way --ignore-whitespace setup/missions/02-os-update.patch`
- Still an error: run `git reset --hard`, then **STOP** and paste the error. Never edit those files by hand. Brain fixes the patch.

## Step 4. Prove the update arrived exactly

Run: `node setup/verify.mjs 02`

It must end with `ALL 19 MATCH`. Anything else: **STOP**, paste the output.

## Step 5. Prove the judges still work

Run: `npm run selftest`

It must end with `ALL PASS` (26 passed). Anything else: **STOP**, paste the last 30 lines.

## Step 6. Prove the reference library is whole

Run: `npm run ref -- check`

It must print `references OK: 15 references, 3 templates`. Anything else: **STOP**, paste the output.

Then run: `npm run ref -- list`
Write the list in the report (it shows each reference and its status).

## Step 7. Render the Goldman post on this computer

Run: `npm run render -- posts/2026-11-04-goldman-claude-code`

- If it says a browser is missing: run `npx playwright install chromium`, then run the render again.
- Still an error: **STOP**, paste the last 20 lines.

Then run: `npm run render -- posts/2026-11-04-goldman-claude-code --only ref-r13-hub --theme light`
Then run: `npm run gif -- posts/2026-11-04-goldman-claude-code --only ref-r13-hub`
Then run: `npm run sticker -- --post posts/2026-11-04-goldman-claude-code`

## Step 8. Check the post

Run: `npm run check -- posts/2026-11-04-goldman-claude-code`

It must end with `READY` and `SCORE 100/100`. The 3 WARN lines ("has not said yes to it yet") are expected:
Shadab has not picked yet. Anything that FAILS: **STOP**, paste the output. Never change the post to make it pass.

Open `posts/2026-11-04-goldman-claude-code/out/sheet.png` and show it to Shadab.

## Step 9. Mark it done and push

Add this line at the end of `setup/missions/DONE.md`:
`02 · <today's date> · references first + Facebook on hold + Goldman post rendered`

Then run:

```
git add -A
git commit -m "mission 02: references first, Facebook on hold, links are not number claims"
git push origin main
```

(`out/` folders are ignored by git. The PNGs and the GIF stay on this computer for Shadab to post.)

## Step 10. The REPORT (paste it to Shadab, filled in)

```
MISSION 02 REPORT
pull:      ok | <error>
patch:     applied | <error>
verify:    ALL 19 MATCH | <the DIFF lines>
selftest:  ALL PASS (<N> passed) | <the FAIL lines>
refs:      references OK: <N> references, <N> templates | <error>
render:    sheet.png, ref-r13-hub-light.png, ref-r13-hub.gif, repost.jpg made | <error>
check:     READY <score> | <the FAIL lines>
pushed:    <output of: git log --oneline -1>
```

## After this mission (how Antigravity works from now on)

- Shadab pastes an image and says he likes it: run `/ref`. Save it, ask him what he likes about it, write the card.
- Shadab says yes or no to a template: `npm run ref -- yes <ref-id> "<his words>"` or `npm run ref -- no <ref-id> "<his words>"`.
- A new post: `/post`. The design step is references first. A world only when Shadab says "use a world".
- Month end: `/review`.

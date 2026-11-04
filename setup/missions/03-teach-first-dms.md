# Mission 03: teach first, the DM desk, one post a day

Written by Brain on 4 Nov 2026, night. Antigravity runs it in the linkedin-os folder, one step at a time.
Every command works in PowerShell and in a bash terminal. Show the output of every command.
**STOP** means: stop, tell Shadab what you saw, wait for his answer.

## What changed (read this once)

Shadab, 4 Nov night, in his words: "ok this plan is great", "i want to post daily no day off",
"stop claim of those 2 tools and build from we are professional", "apepublish as it is in waitlist for now",
"if i ask os hy this person commneted Build it gave me a response... i dont do anything or remmeebr i will use agent within os and handle all".

- **Posts teach, the money sits behind the profile** (AGENTS law 24, `brand/POSITIONING.md`). No "DM me BUILD", no price,
  no "want one built" in any post, graphic or comment. check.mjs now FAILS them. A post ends with
  "Save this for your next build." or a trigger ("Comment WORD and I'll send it", max 2 a week, the thing must exist).
- **Behind the profile:** the newsletter on Substack (link still to come), the ApePublish waitlist, and two offers
  by application: **SaaS build** and **AI consultancy**, through the Work With Me form in his Featured section.
- **The DM desk** (AGENTS law 25, `/dm`, `brand/DMS.json`, `scripts/dm.mjs`, `data/dm-log.csv`).
  Shadab says "Ali commented BUILD" and you run `npm run dm -- BUILD "Ali"`, then paste him the COPY THIS block.
  It picks a version Ali has not seen, remembers everything, refuses to stack DMs, and `npm run dm -- due` says who needs a follow up.
- **One post a day, no days off** (AGENTS law 26, `calendar/plan.json`): Mon AI news explained, Tue a tool, Wed costs,
  Thu my real setup, Fri an honest take, Sat a quick win, Sun the recap. `npm run today` also names 5 creators to comment on first.
- **ApePublish is on a waitlist.** "2 live SaaS" and "both live" are banned claims now. The golds say "2 products".
- **The Goldman post** now teaches: people comment BUILD and get the 5 rules by DM (`gift.md`). Rule 3 is "A second agent checks".
- **Brain already pushed** the new files (`scripts/dm.mjs`, `scripts/lib/csv.mjs`, `brand/DMS.json`, `brand/POSITIONING.md`,
  `brand/PROFILE.md`, `brand/profile/`, `scripts/render-profile.mjs`, `.agent/workflows/dm.md`, `data/dm-log.csv`, the Goldman `gift.md`).
  This mission brings the 56 old files up to date so everything agrees.

## Step 0. Mission 02 first

Open `setup/missions/DONE.md`. It should already say 02 is done (it did on 4 Nov). If it has no line starting with `02`, do `setup/missions/02-references-first.md` first, all of it.
This patch is written on top of Mission 02. Then come back here.

## Step 1. Nothing local gets lost

Run: `git status --short`

- Nothing printed: go to step 2.
- Anything printed: **STOP.** Show Shadab the list and ask: "Keep these (I commit them first) or throw them away?"
  Do what he says, then go on.

## Step 2. Get the latest repo

Run: `git pull --rebase origin main`

It must finish without the word CONFLICT. On a conflict: run `git rebase --abort`, then **STOP** and paste the output.

## Step 3. Apply Brain's update (56 files)

Run: `git apply --3way --whitespace=nowarn setup/missions/03-os-update-1.patch setup/missions/03-os-update-2.patch setup/missions/03-os-update-3.patch`

- No error: go to step 4.
- An error: run `git reset --hard` (safe: step 1 made sure there was nothing of yours to lose), then try once more:
  `git -c core.autocrlf=false apply --3way --ignore-whitespace setup/missions/03-os-update-1.patch setup/missions/03-os-update-2.patch setup/missions/03-os-update-3.patch`
- Still an error: run `git reset --hard`, then **STOP** and paste the error. Never edit those files by hand. Brain fixes the patch.

## Step 4. Prove the update arrived exactly

Run: `node setup/verify.mjs 03`

It must end with `ALL 71 MATCH` (the 56 patched files plus the 15 new files Brain pushed). Anything else: **STOP**, paste the output.

## Step 5. Prove the judges still work

Run: `npm run selftest`

It must end with `ALL PASS` (35 passed). Anything else: **STOP**, paste the last 30 lines.

## Step 6. Prove the DM desk works

Run: `npm run dm -- check`
It must print `PASS  brand/DMS.json: 10 situations`.

Run: `npm run dm -- BUILD "Test Person" --dry`
It must print a COPY THIS block that starts with "Hey Test, thanks for the BUILD" and contains the 5 rules.
`--dry` means nothing is logged. Anything else: **STOP**, paste the output.

## Step 7. Render and check the Goldman post

```
npm run render -- posts/2026-11-04-goldman-claude-code
npm run sticker -- --post posts/2026-11-04-goldman-claude-code
npm run gif -- posts/2026-11-04-goldman-claude-code --only ref-r13-hub
npm run check -- posts/2026-11-04-goldman-claude-code
```

The check must end with `READY` and `SCORE 100/100`, with the line `PASS  trigger BUILD: /dm delivers my 5 agent rules, ready to paste`.
The 3 WARN lines ("has not said yes to it yet") are expected. Anything that FAILS: **STOP**, paste the output.
If a browser is missing: `npx playwright install chromium`, then run the render again.

## Step 8. The morning screen

Run: `npm run today`

It must show a `comment before you post` block with 5 names and a `dms` line. Paste it in the report.

## Step 9. Mark it done and push

Add this line at the end of `setup/missions/DONE.md`:
`03 · <today's date> · teach first, DM desk, one post a day, two offers`

Then run:

```
git add -A
git commit -m "mission 03: teach first, DM desk, 7 day week, ApePublish waitlist"
git push origin main
```

## Step 10. The REPORT (paste it to Shadab, filled in)

```
MISSION 03 REPORT
02 first:  already done | done now
pull:      ok | <error>
patch:     applied | <error>
verify:    ALL 71 MATCH | <the DIFF lines>
selftest:  ALL PASS (<N> passed) | <the FAIL lines>
dm desk:   PASS 10 situations, BUILD dry run ok | <error>
check:     READY <score> | <the FAIL lines>
today:     <the 5 names>
pushed:    <output of: git log --oneline -1>
```

## After this mission (how you work from now on)

- Someone commented, viewed, connected, asked or replied: `/dm` (`.agent/workflows/dm.md`). Shadab never remembers who got what. You never send anything.
- Every morning: `npm run today`. Remind Shadab of the 5 comments and anyone due a follow up.
- Every post: teach. The ending is "Save this for your next build." or a trigger with a real `gift.md` behind it.
- He shares his Substack link: put it in `brand/DMS.json` → `links.newsletter` (that edit is allowed), then `npm run dm -- check`.

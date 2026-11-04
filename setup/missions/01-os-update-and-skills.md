# Mission 01: the OS update + the skills from Charlie's guide

Written by Brain on 4 Nov 2026. Antigravity runs it in the linkedin-os folder, one step at a time.
Every command works in PowerShell and in a bash terminal. Show the output of every command.
**STOP** means: stop, tell Shadab what you saw, wait for his answer.

## Step 1. Nothing local gets lost

Run: `git status --short`

- Nothing printed: go to step 2.
- Anything printed: **STOP.** Show Shadab the list and ask: "Keep these (I commit them first) or throw them away?"
  Do what he says, then go on.

## Step 2. Get the latest repo

Run: `git pull --rebase origin main`

It must finish without the word CONFLICT. On a conflict: run `git rebase --abort`, then **STOP** and paste the output.

## Step 3. Apply Brain's OS update (19 files)

Run: `git apply --3way --whitespace=nowarn setup/missions/01-os-update.patch`

- No error: go to step 4.
- An error: run `git reset --hard` (safe: step 1 made sure there was nothing of yours to lose), then try once more:
  `git -c core.autocrlf=false apply --3way --ignore-whitespace setup/missions/01-os-update.patch`
- Still an error: run `git reset --hard`, then **STOP** and paste the error. Never edit those files by hand. Brain fixes the patch.

## Step 4. Prove the update arrived exactly

Run: `node setup/verify.mjs 01`

It must end with `ALL 19 MATCH`. Anything else: **STOP**, paste the output.

## Step 5. Prove the judges still work

Run: `npm run selftest`

It must end with `ALL PASS`. Anything else: **STOP**, paste the last 30 lines.

## Step 6. Install the skills

Run: `node setup/install-skills.mjs`

It clones each repo into a temp folder (outside this repo), copies each skill into `.agents/skills/<name>/`, keeps
its license, adds a SOURCE.md, and writes `.agents/skills/INSTALLED.json`. The list is in `setup/skills.json`.

It must end with `13 installed, 0 failed`. A FAIL line: **STOP**, paste it. A WARN line: write it in the report and go on.

## Step 7. last30days needs Python 3.12

Run: `python --version` (on a Mac: `python3 --version`).

- 3.12 or newer: go on.
- Older, or not found: **STOP.** Ask Shadab: "last30days needs Python 3.12. Install it now (`winget install Python.Python.3.12`)
  or skip it for now?" Install only if he says yes. Skipping is fine: the files stay, the skill just can't run yet.

## Step 8. Antigravity sees the skills

Start a new agent conversation, then open Customizations in the agent panel (or type `/` in the chat).
You should see 15 skills: anti-slop, plain-words, humanizer, last30days, impeccable, skill-creator, voice-builder,
hook-generator, post-writer, post-formatter, post-scorer, niche-research, content-matrix, profile-optimizer, pinned-comment.
Write the ones you see in the report.

## Step 9. Mark it done and push

Add this line at the end of `setup/missions/DONE.md`:
`01 · <today's date> · OS update + 13 skills`

Then run:

```
git add -A
git commit -m "mission 01: OS update (proper Facebook, plain words, X radar) + 13 skills"
git push origin main
```

## Step 10. The REPORT (paste it to Shadab, filled in)

```
MISSION 01 REPORT
pull:      ok | <error>
patch:     applied | <error>
verify:    ALL 19 MATCH | <the DIFF lines>
selftest:  ALL PASS | <the FAIL lines>
skills:    <N> installed, <N> failed, warnings: <none | the WARN lines>
python:    <version> | last30days skipped
seen:      <skill names Antigravity shows>
pushed:    <output of: git log --oneline -1>
```

Then tell Shadab: "Mission 01 is pushed. Ask Brain to verify it."

## Never in this mission

- No `/plugin` commands and no `npx impeccable install` from Charlie's PDF. Those are Claude Code commands. This
  mission installs the same skills the Antigravity way.
- Nothing that is not in setup/skills.json. No MCP servers.
- No hand edits in brand/, scripts/, worlds/ or examples/.

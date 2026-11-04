# setup/: how Brain and Antigravity work together

Brain (Shadab's ClickUp AI) designs the OS. Antigravity runs things on Shadab's PC that only a command line can do
(cloning repos, installing skills, Python, pushing). Shadab never types git or npm himself.

## The loop

1. Brain writes a mission in `setup/missions/NN-<name>.md` (plus any patch or expected file it needs) and pushes it.
2. Shadab pastes `setup/PROMPT.md` into Antigravity, with that mission's file name.
3. Antigravity pulls, does every step, stops at every STOP, runs the self-test, pushes, and pastes the REPORT.
4. Brain checks the push on GitHub: the fingerprints of the files, the self-test, `.agents/skills/INSTALLED.json`.
5. The mission's line goes into `setup/missions/DONE.md`. Next mission.

## Files

| file | what it is |
|---|---|
| `PROMPT.md` | the one prompt Shadab pastes into Antigravity |
| `missions/NN-*.md` | a mission: numbered steps, STOPs, a REPORT block |
| `missions/NN-*.patch` | Brain's exact edits to existing files, applied with `git apply` |
| `missions/NN-expected.json` | the fingerprint of every file the patch touches (checked by `verify.mjs`) |
| `missions/DONE.md` | every finished mission, one line each |
| `skills.json` | every skill this OS installs: where from, which step uses it |
| `install-skills.mjs` | installs or updates the skills into `.agents/skills/` |
| `verify.mjs` | `node setup/verify.mjs NN` proves a mission's files arrived exactly |

## Rules

- A mission never asks Antigravity to invent anything. Every edit is in the patch or spelled out word for word.
- Antigravity never edits brand/, scripts/, worlds/ or examples/ by hand during a mission.
- The self-test must say ALL PASS before any push.

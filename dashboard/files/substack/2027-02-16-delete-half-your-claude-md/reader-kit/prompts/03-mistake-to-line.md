# Keep it short after the diet: one mistake, one line

Boris Cherny (who created Claude Code) says his team adds a line to CLAUDE.md every time Claude does something wrong, and their shared file is about 2.5k tokens. Short, and every line earned.

After you correct Claude, paste:
---
Add ONE line to the "Mistakes Claude made before" section of CLAUDE.md so this does not happen again. Make it concrete enough to verify. If the rule can never have exceptions, tell me to make it a deny rule or a hook instead, and do not add the line.
---

Once a month: `node bin/diet.mjs .` again and read only the FIX-STALE and CONFLICTS sections.

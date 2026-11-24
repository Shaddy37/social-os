# Install Graphify without handing it your whole machine

Graphify (github.com/Graphify-Labs/graphify, Apache-2.0) is a Python CLI plus a Claude Code skill. Facts below are from its README (v8 branch, checked Nov 24, 2026).

1. Get the right package. The official PyPI package is `graphifyy` with a double y. The README warns that other graphify* packages on PyPI are not affiliated. A typo here installs someone else's code.
       uv tool install graphifyy        (or: pipx install graphifyy)
   Needs Python 3.11.5 to 3.14. If `graphify` is not found afterwards: `uv tool update-shell`, then open a new terminal.

2. Install it into ONE project, not your whole account. The bare `graphify install` copies the skill to ~/.claude/skills and registers it in ~/.claude/CLAUDE.md, which every project then loads. Start scoped instead, from inside the repo:
       graphify claude install --project
   That writes the skill under .claude/skills/graphify/, a CLAUDE.md section and PreToolUse hooks for this repo only, and prints a git add hint. Commit those files or add them to .gitignore on purpose.

3. Check what it added before the first session. Run last month's scanner (issue "Your Claude Skills Folder Might Be a Security Hole") on the skill folder, and look at the hooks:
       node ~/skill-check/bin/skill-check.mjs scan .claude/skills/graphify
       cat .claude/settings.json
   Expect REVIEW lines for the hooks: that is what Graphify uses to nudge Claude toward the graph before Grep and Read. Read each hook command and make sure it only calls `graphify`.

4. Build the graph:
       In Claude Code:  /graphify .
   Output lands in graphify-out/: graph.html (open in a browser), GRAPH_REPORT.md (the summary), graph.json (the graph Claude queries). Code is parsed locally with tree-sitter. Docs, PDFs, images and video go through your assistant's model for a semantic pass, so leave those out if they are private: point it at the code folder (for example /graphify src) on the first run.

5. Leave strict mode off for now. `--strict` makes Read and Grep get denied until Claude has queried the graph. Try the normal nudges first, and run the map quiz (README) to see if the graph earns that power on your repo.

6. Remove it cleanly when you want:
       graphify uninstall            (add --purge to also delete graphify-out/)
   or per platform: graphify claude uninstall

Also note: graphify-out/ can get large and holds a full map of your code. Add it to .gitignore unless your team wants it in the repo.

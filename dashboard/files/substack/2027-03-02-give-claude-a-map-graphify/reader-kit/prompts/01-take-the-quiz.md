# Take the map quiz (run it twice: once without the graph, once with it)

Rules for a fair test:
- Fresh Claude Code session each time (/clear or a new terminal). Same model both times.
- Run A first, before Graphify is installed or with it removed (graphify uninstall), so nothing nudges the agent.
- Then install (SAFE-INSTALL.md), build the graph, open a fresh session and run B.
- Write down the minutes and, at the end, the tokens shown by /cost (or /context).

Paste this, word for word, both times:

---
Read mapquiz/QUIZ.md and answer every question about this repository. Work from the code, not from memory or guesses. Do not search for an answer key and do not run any mapquiz command. Put the final answers in a new file mapquiz/answers-<A or B>.md, one line per question in the form A1: ..., and then stop.
---

For run B, add one line at the start: "Use the graphify graph (graphify query / path / explain) wherever it helps."

Then grade both (key path is printed by mapquiz make):
    node bin/mapquiz.mjs grade <repo>/mapquiz/answers-A.md --key <key> --label plain --minutes <m> --tokens <t>
    node bin/mapquiz.mjs grade <repo>/mapquiz/answers-B.md --key <key> --label graphify --minutes <m> --tokens <t>
    node bin/mapquiz.mjs compare <repo>/mapquiz/result-plain.json <repo>/mapquiz/result-graphify.json

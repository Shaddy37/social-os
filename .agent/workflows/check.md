---
description: Render and judge the post in a loop until check prints READY.
---

# /check: the judge loop

You do not decide if it is good. The script does.

1. Run `npm run render -- posts/<folder>` (skip on text and screenshot days).
2. Run `npm run check -- posts/<folder>`.
3. Read every `FAIL` and the `FIX` line under it.
4. Apply each FIX exactly. Change only the slot or line it names. Do not rewrite anything else.
5. Go back to step 1.
6. Stop the loop when it prints `READY`, or after 5 loops. After 5 loops: show Shadab the remaining FAIL lines and ask what to do.
7. If the SAME fail comes back 3 times: the content does not fit that world. Pick another OPEN world in design.md, run `npm run variants -- posts/<folder>`, fill it, go back to step 1.
8. A repeat-guard FAIL means a world or structure was used too recently. Do what its FIX says (it lists the fresh options).
9. On READY (graphic day): show Shadab `posts/<folder>/out/sheet.png` and ask "Which one wins: <world A>, <world B> or <world C>?" **STOP.**
10. After his pick: back to /post step 10.

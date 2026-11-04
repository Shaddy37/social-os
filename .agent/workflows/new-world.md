---
description: Add one new world to the kit. ONLY with a strong model (Claude Code, Codex, Gemini Pro). Never with Flash.
---

# /new-world: grow the kit without touching the OS

Adding a world never changes the rest of the system. It is one HTML file + one WORLDS.json entry + 2 example files.

1. If you are Gemini Flash: STOP. Tell Shadab "this one needs a strong model (Claude Code or Gemini Pro)".
2. Pick the next ★ row in `worlds/WISHLIST.md` (or the world Shadab names). Open its reference in `references/`.
3. Write a 5-line spec in chat: what it looks like, shapes, structures, motion, what makes it NOT look like the other worlds. Ask Shadab "Build this?" and wait.
4. `npm run new-world -- <id> --like <closest existing world>`
5. Rebuild `worlds/<id>.html` following the contract in `worlds/README.md` (reads SLOTS, at/DURATION/FINAL, calm motion, data-fit, L.header, two fonts).
6. Fill `WORLDS.json` (label, look, inspired_by, shapes, structures, motions, limits), the skeleton, and `examples/_gold/<id>.json` with real facts.
7. `npm run test-world -- <id> --gif` until PASS. Every structure, light and dark, GIF under 5 MB. Then `npm run selftest`: ALL PASS (your gold file must be clean too).
8. Show Shadab `posts/_test-<id>/out/sheet.png` and one GIF. Fix what he says.
9. When he approves: remove `"draft": true` from the WORLDS.json entry, mark the row "done" in WISHLIST.md, add a dated line to `brand/DESIGN.md`.

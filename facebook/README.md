# Facebook: the groups lane (updated Nov 24, 2026)

"i wanna target fb more i share a lots in groups and from these groups i get a traffic i am top contributor in many groups"

## Current Daily Cadence (Nov 20+ update)
- **5 group memes/day** (2-panel AI-logo-head pencil/comic style like the Nov 20 "Claude fix one bug" winner) covering Claude, ChatGPT, Gemini, vibe coding, and open source.
- Also supports X-style cards (`x-card`), fact cards (`fact-card`), and list cards (`list-card`) via `facebook/engine/`.
- **Two streams, never mixed:** Facebook-native pieces go to **groups** (3 rotated caption versions, no links in post text, 30+ min apart, by hand). Instagram reels and LinkedIn stills go to **his Facebook profile only**, never into groups.

**Start here:** `PLAYBOOK.md`, `MEMES.md`, `GROUPS.md`, `USED.md` + `instagram/USED.md` (`npm run ig:used`), `LEARNED.md` (newest first), and `RESULTS.csv`.

## Commands (the agent runs them, Shadab never types npm)

- `npm run fb:new -- <slug> --look meme --angle humor` makes `facebook/posts/<date>-<slug>/` (clean, no inherited facts).
- `npm run fb:render -- facebook/posts/<folder>` renders `out/card.png` (2160x2700, 4:5) and `out/layout.json`. Add `--theme dark` for dark copy, or `--bare` for plain image (`out/x.png`, also accepted by `fb:pack`).
- `npm run fb:check -- facebook/posts/<folder>` the judge: PASS/FAIL, a FIX for every FAIL, READY at the end.
- `npm run fb:selftest` proves the judge + packer still catch every rule (including `--bare` renders). Run it after any edit to `facebook/engine/` (also runs inside `npm run os:verify`).
- `npm run fb:pack -- facebook/posts/<folder>` after his yes: builds `library/posts/<folder>/` (`card.png`, `v1.txt` to `v3.txt` and `comment.txt` with `⠀` U+2800 blank lines, `POST.md`) plus logs `USED.md` and `RESULTS.csv`. Refuses anything the judge does not call READY.

## Files

| file | what |
|---|---|
| `PLAYBOOK.md` | the rulebook: funnel, angles, group safety, captions, learning |
| `MEMES.md` | meme bar & 2-panel AI-logo-head meme guidelines |
| `STUDY.md` | what wins in his topics, from 177 counted posts |
| `GROUPS.md` | his group topics and group rules |
| `USED.md` | repeat ledger (checked alongside `instagram/USED.md` via `npm run ig:used`) |
| `LEARNED.md` | every yes and no from Shadab about Facebook |
| `RESULTS.csv` | numbers 48 hours after posting, one row per group |
| `engine/` | `card.html`, `meme.html`, `render.mjs`, `check.mjs`, `new.mjs`, `pack.mjs`, `selftest.mjs` |
| `library/` + `posts/` | approved posting folders and WIP posts |

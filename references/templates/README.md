# references/templates/: Shadab's "my versions" of references

A template is a graphic layout made FROM a reference he liked, in HIS brand, for HIS content. It works exactly like a
world (reads `window.SLOTS`, renders with `npm run render`, judged by `npm run check`), but it lives here, its id starts
with `ref-`, and it is only used again after Shadab says yes.

Building or rebuilding a template is a job for a STRONG model (Claude, Codex, Gemini Pro). Never Flash.
Flash only FILLS a finished template's slots (like a world).

## Files (written by `npm run ref -- make rNN <name>`)

| file | what |
|---|---|
| `ref-rNN-<name>.html` | the layout. Starts as a copy of `_starter.html` (or `--like <world or template>`) |
| `ref-rNN-<name>.skeleton.json` | the empty `<<FILL>>` slots, copied into a post by `npm run variants` |
| `ref-rNN-<name>.gold.json` | one finished real example (the first post that used it). /graphic copies its shape |
| `TEMPLATES.json` | the list: label, look, from, shapes, structures, motions, limits, status, his_words |

## The contract (same as worlds/README.md, plus 3 path rules)

1. Links `../../worlds/base.css`, sets `<script>window.ASSETS = "../../brand/assets/";</script>`, then loads
   `../../worlds/lib.js`. Never copy base.css or lib.js into this folder.
2. Reads only `window.SLOTS` and `window.THEME`. No hardcoded words or numbers.
3. Exposes `window.at(t)`, `window.DURATION` (10) and `window.FINAL` (the complete frame, at most 9.2).
4. Calm motion: translate and opacity only. The frame at FINAL is the whole readable graphic. GIF under 5 MB.
5. `data-fit` / `data-maxlines` + `data-slot` on fit-critical text. Decorative movers get `data-decor`.
6. `L.header()` for the headline, sub and headshot byline. Two fonts. Colours from `L.col()` / `L.tint()`.
7. Every text slot has a limit in TEMPLATES.json. Packed, never empty (REJECTED 14): every panel holds real detail.
8. `npm run ref -- test <id>` must print PASS (light and dark) before Shadab sees it.

## How to make "my version" well (read brand/CHARLIE.md 4 and 5)

1. Open the reference file and its card. Look at it properly: every frame if it moves.
2. Keep its SHAPE: the organising idea, the parts, the density, the one motion idea.
3. Change everything else: Shadab's tokens (brand/REFERENCE.md), his accent, his fonts, his headshot, his topic,
   his proof. Never the reference's words, names, numbers or brand colour.
4. Read brand/TASTE.md and brand/REJECTED.md. Nothing in them may come back.
5. Render, then compare side by side with the reference: is it as dense? Does it read in one second? Fix, then show.

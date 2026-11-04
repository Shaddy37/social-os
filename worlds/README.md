# worlds/: the kit (the design lives here, not in the model)

There are no templates. A **world** is a real-looking place a post can live in: a terminal, a receipt, an org chart.
Each world takes several **structures** and **motions**, and the repeat guard stops any world, structure or motion
from coming back too soon. 3 variants per post = 3 different worlds.

| world | looks like | fits shapes | structures | motion |
|---|---|---|---|---|
| library | app window, shelves, card grid (r12 Ayan) | catalogue | grid | cursor-tour |
| orgchart | you on top, rails into 3 coloured columns (r09 Charlie) | system, catalogue | tree | pulse |
| leaderboard | live bars, callouts, proof cards (r05/r03) | ranked, catalogue | ranked | bars-grow |
| terminal | a real terminal, one command, output prints | catalogue, ranked, system, steps | list, tree, ranked | typewriter |
| receipt | a till receipt with totals, a stamp, ticket stubs | catalogue, cost, ranked | list | print |
| split | messy side jiggles, calm side ticks (r10 Charlie) | compare | compare | chaos-calm |
| circuit | harness hub + 6 wired cards, pixel invader, SAVE THE MAP (Charlie's graphic for Shadab) | system, steps, catalogue | six, four | pulse-type |
| claudecode | a real Claude Code CLI: welcome box, prompt typed in the input box, ⏺ tool calls, todos tick off | steps, system, catalogue | session | type-run |
| scorecard | boxing tale of the tape: 2 corners, stat rows, the winner lit, rounds tally, a WINNER stamp lands | compare | tape | stamp |
| finder | a macOS Finder list view: favorites sidebar, coloured folders open one by one, tags, a status bar (r04 Charlie) | catalogue, system | tree | expand |
| pipeline | stages on a rail, numbered passes, a yes/no branch, a result strip with proof (r07 Charlie) | steps, system | linear, branch | focus-walk |

Files:
- `WORLDS.json` the catalogue: label, shapes, structures, motions, every slot limit (check.mjs enforces them)
- `base.css` shared tokens (both themes) · `lib.js` shared helpers (slot markdown, counters, the render report)
- `skeletons/` the empty `<<FILL>>` file for each world, copied by `npm run variants`

## How variety stays high

- **Many worlds.** 11 today. `WISHLIST.md` lists 50+ more, the road to 500+ looks. Every new world multiplies the looks.
- **Structures inside worlds.** The terminal alone is a grouped list, a `tree`, or a ranking with block bars.
- **The repeat guard** (`brand/rules.json` freshness): no world from the last N graphic posts (N = half the kit, max 10), no structure from the last 2, never the same motion twice in a row.
- **Two themes**, alternating daily, and per-post section colours.
- **Learning:** /refresh pulls new winning posts from the watchlist into `references/`, and their ideas go on the wishlist.

## Contract for adding a world (job for Claude Code, Codex or Gemini Pro, never Flash)

Start with `npm run new-world -- <id> --like <closest>`, finish with `npm run test-world -- <id> --gif`. See `.agent/workflows/new-world.md`.
Draft worlds (`"draft": true`) are invisible to /design until Shadab approves them.

1. One HTML file `worlds/<id>.html` that reads only `window.SLOTS` and `window.THEME`. No hardcoded content.
2. Supports every structure it declares, through `SLOTS.structure`.
3. Exposes `window.at(t)`, `window.DURATION` (10) and `window.FINAL` (time of the complete frame, at most 9.2).
4. Calm motion: translate and opacity only, never animated scale. The frame at `FINAL` is the full readable graphic. GIF under 5 MB.
5. Marks fit-critical text with `data-fit` / `data-maxlines` + `data-slot`. Decorative movers get `data-decor`.
6. Uses `L.header()` (headline, sub, headshot byline) and the house footer. Two fonts only. Colours from `L.col()` / `L.tint()`.
7. An entry in `WORLDS.json` (label, look, shapes, structures, motions, limits), a skeleton in `skeletons/`, a finished `examples/_gold/<id>.json`, and a dated line in `brand/DESIGN.md`.
8. Render it in light and dark, and run `npm run check` on a test post until READY.

## Wishlist

See `WISHLIST.md`.

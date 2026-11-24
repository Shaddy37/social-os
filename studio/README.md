# Content Studio (Instagram + Ramon set)

Everything Brain used on Nov 24, 2026 to make the Instagram board (Nov 24 to Jan 12) and the Ramon Frost extras. Point any coding agent (Claude Code, Codex, OpenCode, Antigravity) at this folder to keep making posts in the same style.

## Setup (once)
```
cd studio
npm install            # installs playwright (renders HTML to PNG)
npx playwright install chromium
export STUDIO=$(pwd)   # every script reads this
```

## Folders
| Folder | What it is |
|---|---|
| `engine/px.py` | The layout kit: `page`, `ob` (object cutout), `tile` (real app icon), `notif`, `stat`, `toggle`, `deploy`, `contrib`, `term`, `chat`, `note`, `keys`, `H1`, `step`, `cover`, `end`, `bar` (gradient accent) |
| `engine/logos.py` + `logos/` | Real brand logos (Simple Icons + repo SVGs) used by `tile()` |
| `engine/rec.cjs` | Renders a jobs JSON `[{html, still}]` to 1080x1350 PNGs |
| `objects/` | 74 real-object cutouts (transparent PNG): laptop, phone, AirPods, latte, hoodie, grass, Mac mini, receipts, cash, card, passport, router, kitchen items, plus mascots (monkey, chimp, dog, cat, pug) and the black-and-white age strip |
| `ig-weeks/` | Source of every Instagram post Dec 15 to Jan 12 (`wk4`..`wk7`), `common.py` = shared helpers (`S()` single, `C()` carousel, `ring6`, `split`, `collage`, `grid`, `ages`, `we`, `thennow`, `hero`) |
| `ramon/` | Ramon Frost style kit (`rk.py`, `rk2.py`: Claude pixel mascot, iMessage bubbles, Claude chat, MRR, usage, blocked contact, empty IG profile, search bar, org chart, diff, neon) and the 20 posts (`set1`..`set4`) |
| `tools/` | `pack.py` (build a board bundle), `apply.cjs` (add pieces to `dashboard/board.json`), `swap.cjs` (replace a date range), `qa.py` (contact sheets) |
| `fonts/` | Inter + JetBrains Mono |

## Make a new week
1. Copy `ig-weeks/wk7a.py` as a template. Each `S(day, slug, title, format, html, ig, fb, pin_title, pin_desc, alt, used)` is one single; `C(...)` is a carousel.
2. Build: `cat ig-weeks/common.py my-week.py > run.py && echo "build('o8')" >> run.py && python3 run.py && node engine/rec.cjs /tmp/o8.json`
3. QA: `python3 tools/qa.py o8` and look at the sheets. Fix overlaps (tall objects: keep width small).
4. Board: `python3 tools/pack.py o8meta.json o8 <mission> <tag>` makes the bundle with `pieces-<tag>.json`, then `node tools/apply.cjs pieces-<tag>.json` inside the repo.

## Rules (from Shadab)
See `STYLE-PASCIO.md`, `STYLE-RAMON.md`, `MEMES.md`. Short version: white background, real products and real app screens, big upright Inter, NO italics, NO emojis inside images, NO rubber duck, NO cartoon characters on IG, gradient (violet #6D28D9 → magenta #DB2777 → orange #EA580C) only as a small accent, one unique idea per post, topics wider than Claude, every number true.

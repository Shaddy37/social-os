# social-os

Shadab's AI Social OS across LinkedIn, X, Threads, Instagram (Reels, MP4 Carousels, Singles), Facebook Groups, Substack, and the Pantheon Dashboard.

## Canonical Daily Cadence (Nov 24, 2026)

| Channel | Daily target | Engine / Entrypoint |
|---|---|---|
| LinkedIn | 1 post/day | `linkedin/`, `posts/`, `/post` (untouched LinkedIn OS lane) |
| Instagram Reels | 2 reels/day (faceless, 38-45s, Puck VO) | `instagram/reels/kinetic/` (r47 HTML Kinetic only; **NO Cream Cut**, **NO Shadab face**) |
| Instagram Carousels | 1 MP4 carousel/day (ends on comment trigger) | `instagram/carousels/MP4-CAROUSELS.md`, `scripts/mp4carousel/` |
| Instagram Singles | 2 singles/day (@iampascio white bg, upright Inter, cutouts + UI cards) | `instagram/PLAYBOOK.md`, `instagram/SINGLES-STYLE.md` |
| Facebook Groups | 5 memes/day (2-panel AI-logo-head style, 3 rotated captions) | `facebook/README.md`, `facebook/engine/`, `/fb` |
| X (@ShadabLoveAi) | 3 posts/day (NO reels, NO tweet cards on X, links in replies only) | `x/README.md`, `npm run x:check`, X Radar |
| Threads (@shadab_shams7) | 3 posts/day: open-source repo, meme, open-source repo (real GitHub screenshots, Repo link in the post, free-stuff post about 2x/week) | `threads/README.md`, `/threads`, `npm run threads:shot`, `npm run threads:check` |
| Substack | Long-form articles + Notes (Riso art, violet/magenta/orange, real logos, no mockups/banners) | `substack/README.md`, `/substack` |

Run **`npm run os:verify`** any time to verify all non-LinkedIn lanes end-to-end (syntax, Reels judge + faceless template, Facebook selftest, X validator selftest, Substack selftest, IG/FB USED ledgers, MP4 carousel gate, Dashboard board check, and live Dashboard HTTP smoke test).

---

## Substack: a reusable editorial system

For a Substack article, Notes, research or revisions, type `/substack` and describe the job. New agents start at `substack/README.md`, not the LinkedIn daily loop. The lane shares Shadab's identity and proof, with its own long-form voice, Substack-native research, headline decisions, asset guide and scoped learning history.

Commands (the agent runs them): `npm run substack -- status`, `npm run substack -- topics`, `npm run substack -- new <slug> --title "Title"`, `npm run substack:check -- substack/issues/<slug>` and `npm run substack:selftest`. The topics command reads saved observations, not a hidden live crawler. The agent collects live sources when asked using authorized reading tools. No background schedule or publication is enabled.

See `substack/LEARNING.json` and `npm run substack:selftest` for current test status. A mechanical pass does not certify factual truth, personal voice, account walkthrough or Substack paste behavior.

## Facebook: the groups lane

For a Facebook group piece type `/fb`. New agents start at `facebook/README.md`. Groups are where his Facebook followers come from: 5 memes/day (2-panel AI-logo-head style) plus X-style cards, fact cards, experience, knowledge, newsjacking and humor, with contrarian takes capped at 1 a day and 3 a week. Instagram reels and LinkedIn stills go to his profile only, never into a group.

Commands (the agent runs them): `npm run fb:new -- <slug> --look x-card --angle humor`, `npm run fb:render -- facebook/posts/<folder>`, `npm run fb:check -- facebook/posts/<folder>`, `npm run fb:pack -- facebook/posts/<folder>`, and `npm run fb:selftest`. Shadab posts every piece by hand, one group at a time, rotating its 3 caption versions.

## Instagram & Reels

- **Reels:** `instagram/reels/START-HERE.md` and `instagram/reels/STYLES.md`. Built on the **r47 HTML Kinetic engine** (`instagram/reels/kinetic/`), plus Orbit Dial, Paper Halftone, Swiss/Editorial Poster, and Comment Magnet. Cream Cut and Glass Fintech are retired. **NO Shadab face in reels.** Commands: `npm run reel:new -- <YYYY-MM-DD> <slug>`, `npm run reel:check -- <final.mp4> <caption.txt> vo --source <dir>`, `npm run reel:selftest`.
- **MP4 Carousels:** `instagram/carousels/MP4-CAROUSELS.md` and `scripts/mp4carousel/`. Judge: `npm run car:check -- instagram/carousels/<folder>`.
- **Singles & Repeat Guard:** `instagram/SINGLES-STYLE.md`, `instagram/USED.md`. Repeat check across IG + FB: `npm run ig:used -- "motif 1" "motif 2"`.

## X (@ShadabLoveAi)

- 3 posts/day in `x/X-posts-YYYY-MM-DD.txt` (UTF-8 BOM, CRLF, blank lines as `⠀`). No links in `MAIN POST`, no reels, no tweet cards.
- Commands: `npm run x:check` (all files or pass a file path), `npm run x:selftest`.

## Threads (@shadab_shams7, by Meta)

- 3 posts/day in `threads/THREADS-posts-YYYY-MM-DD.txt`: oss (18:00 PKT), meme (20:30), oss (23:00). A free-stuff post swaps in for one oss about 2x/week.
- oss format: `OPENER...` hook, what it is, exactly 3 `•` bullets, `Repo: github.com/owner/repo`. FACTS block under every post (never posted). No repeats (`threads/USED.md`).
- Images are real repo screenshots: `npm run threads:shot -- owner/repo <out.png>` (README top, dark theme, framed like the 857-like Obscura post; `--page` for the repo page).
- Commands: `npm run threads:check` (all files or pass a file path), `npm run threads:selftest`. A GPT/Codex agent can run the whole day from `threads/AGENT-PROMPT.md`.

## Setup (once, about 10 minutes)

1. Install **Node.js LTS** (nodejs.org), **Python 3.10+**, and **ffmpeg**:
   - Windows (yours): open PowerShell and run `winget install Gyan.FFmpeg`
   - Mac: `brew install ffmpeg`
   Then open a NEW terminal.
2. Clone and install:
   ```
   git clone https://github.com/Shaddy37/social-os
   cd social-os
   npm run setup
   pip install -r instagram/reels/engine/requirements.txt pypdf
   ```
3. Copy the binary files git doesn't carry (see "Files to copy in" below).
4. Run `npm run doctor` and `npm run os:verify` until everything says PASS.
5. Open the folder in Antigravity. Type `/onboard`.

## Every day (in Antigravity)

Type **`/post`** for LinkedIn, **`/reel`** for Reels, **`/ig`** for IG singles/carousels, **`/fb`** for Facebook Groups, **`/threads`** for Threads, or **`/substack`** for Substack. Start the Pantheon dashboard any time with `npm run dashboard` (`http://127.0.0.1:4321`).

## Missions from Brain (setup/missions)

Brain (in ClickUp) writes a mission file and pushes it. You paste one prompt into Antigravity (`setup/PROMPT.md`) or trigger `.github/workflows/mission.yml`.
Skills Antigravity installs live in `.agents/skills/` (`.agents/skills/README.md`). Your interview answers live in `brand/INTERVIEW.md`.

## Commands

| command | what it does |
|---|---|
| `npm run doctor` | checks Node, Playwright, Chromium, ffmpeg, ffprobe, Python, Pillow, assets, and script targets |
| `npm run os:verify` | runs all non-LinkedIn syntax checks, selftests (Reels, FB, X, Substack), USED/board/carousel checks, and Dashboard live HTTP smoke test |
| `npm run dashboard` | starts Pantheon Dashboard on `http://127.0.0.1:4321` (board, comments, X Radar) |
| `npm run board:check` | validates `dashboard/board.json` schema, unique IDs, placeholder links, and local files |
| `npm run reel:new -- <date> <slug>` | scaffolds a new faceless r47 HTML Kinetic reel |
| `npm run reel:check -- <mp4> <cap> vo` | judges a reel MP4 + caption (+ `--source <dir>` for faceless check) |
| `npm run reel:selftest` | self-tests the reel judge (ffmpeg, LUFS, 39.2s r47 length, no-face check) |
| `npm run car:check -- <carousel dir>` | judges an MP4 carousel (stills, PDF, picture audit, OCR keyword, H.264 MP4s) |
| `npm run ig:used -- [motifs...]` | checks `instagram/USED.md` + `facebook/USED.md` integrity and tests candidate motifs |
| `npm run x:check -- [file]` | judges saved `x/X-posts-*.txt` files (280 chars, no links in main, no slop/dashes, U+2800, no reels) |
| `npm run x:selftest` | self-tests the X validator |
| `npm run threads:shot -- <owner/repo> <out.png> [--page] [--light]` | real GitHub screenshot (Playwright), framed for Threads |
| `npm run threads:frame -- <in.png> <out.png> [--crop x,y,w,h]` | frames an existing real screenshot the same way |
| `npm run threads:check -- [file]` | judges `threads/THREADS-posts-*.txt` (type, opener, 3 bullets, Repo line, FACTS, no repeats, 500 chars, no slop/dashes) |
| `npm run threads:selftest` | self-tests the Threads checker (19 cases) |
| `npm run fb:new` / `fb:render` / `fb:check` / `fb:pack` / `fb:selftest` | Facebook groups lane generator, renderer, judge, packer (supports `--bare`), and selftest |
| `npm run substack` / `substack:check` / `substack:selftest` | Substack lane CLI, checker, and isolated 35-test fixture suite |
| `npm run today` / `li:today` / `trends` / `new` / `design` / `render` / `gif` / `check` / `gate` / `ship` / `result` / `selftest` | LinkedIn OS lane commands |

## Workflows (type these in Antigravity)

`/update` · `/help` · `/post` · `/ig` · `/reel` · `/fb` · `/threads` · `/substack` · `/idea` · `/detail` · `/hooks` · `/facts` · `/design` · `/graphic` · `/caption` · `/check` · `/ship` · `/result` · `/onboard` · `/refresh` · `/snap` · `/new-world` · `/sticker` · `/dm`

## Files to copy in (git can't carry these from ClickUp)

- `brand/assets/headshot.jpg`: your real headshot (used for LinkedIn visuals; never used in Reels)
- Logos are in `brand/assets/logos/`. New ones: `npm run logos -- <name>`.
- Every `posts/*/out/` folder: renders. Git ignores them. `npm run render -- posts/<folder>` rebuilds them in seconds.

## Rules that never bend

No invented numbers (every number has a source). No em/en dashes. No banned words or claims (`brand/rules.json`). No Shadab face in reels. Global audience (never PK/desi). The model never posts autonomously.

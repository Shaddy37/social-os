# linkedin-os

Shadab's AI OS for LinkedIn and X. One post a day, 3 graphic variants in 3 different worlds, light and dark on alternate days. No templates.

Built so a small, cheap model (Gemini Flash in Antigravity) gives big-model output:
**the files hold the taste, the model thinks from menus and builds from a kit, the scripts judge.**
Every post is designed fresh: a design step picks 3 different worlds (terminal, receipt, org chart, split screen...),
a repeat guard blocks anything used recently, and `check` grades with a FIX line for every failure.

Inspired by Charlie Hills' AI OS (CLAUDE.md + REFERENCE.md + examples/ + DESIGN.md). Built from scratch for Shadab.

---

## Substack: a reusable editorial system

For a Substack article, Notes, research or revisions, type `/substack` and describe the job. New agents start at `substack/README.md`, not the LinkedIn daily loop. The lane shares Shadab's identity and proof, with its own long-form voice, Substack-native research, headline decisions, asset guide and scoped learning history.

Commands (the agent runs them): `npm run substack -- status`, `npm run substack -- topics`, `npm run substack -- new <slug> --title "Title"`, `npm run substack:check -- substack/issues/<slug>` and `npm run substack:selftest`. The topics command reads saved observations, not a hidden live crawler. The agent collects live sources when asked using authorized reading tools. No background schedule or publication is enabled.

See `data/substack-os-tests.json` for actual original/new-suite exits. A mechanical pass does not certify factual truth, personal voice, account walkthrough or Substack paste behavior. The existing issue 1 is an approved MVP, not final publishing gold. Root `/post` and the daily loop below still serve LinkedIn/X; Instagram keeps `/ig`.

## Facebook: the groups lane

For a Facebook group piece type `/fb`. New agents start at `facebook/README.md`. Groups are where his Facebook followers come from: X-style cards (the gold card got about 100,000 views), memes, fact cards, experience, knowledge, newsjacking and humor, with contrarian takes capped at 1 a day and 3 a week. Instagram reels and LinkedIn stills go to his profile only, never into a group.

Commands (the agent runs them): `npm run fb:new -- <slug> --look x-card --angle humor`, `npm run fb:render -- facebook/posts/<folder>`, `npm run fb:check -- facebook/posts/<folder>` and `npm run fb:selftest`. Shadab posts every piece by hand, one group at a time, rotating its 3 caption versions. What wins in his topics: `data/study-facebook.md` (the paid study, `scripts/fb-study.mjs`).

## Setup (once, about 10 minutes)

1. Install **Node.js LTS** (nodejs.org) and **ffmpeg**:
   - Windows (yours): open PowerShell and run `winget install Gyan.FFmpeg`
   - Mac: `brew install ffmpeg`
   Then open a NEW terminal.
2. Clone and install:
   ```
   git clone https://github.com/Shaddy37/linkedin-os
   cd linkedin-os
   npm run setup
   ```
3. Copy the binary files git doesn't carry (see "Files to copy in" below).
4. `npm run doctor` until everything says PASS.
5. Test the machine: `npm run render -- posts/_hold-12-repos` (3 PNGs + sheet.png in its out/ folder), then `npm run trends` (should print TOP 5 with LIVE). The 12-repos post is parked on purpose (folders starting with `_` are ignored by the daily loop).
6. Open the folder in Antigravity. Type `/onboard`.

## Every day (in Antigravity)

Type **`/post`**. It walks the whole thing and stops when it needs you:

1. picks today's pillar and theme (`npm run today`)
2. scans what is trending right now (`npm run trends`: Hacker News, GitHub, Reddit, news, and LinkedIn + X with `--social`), runs a topic test, gives you 3 ideas that pass, **you pick one**
3. asks you 3 questions only you can answer, **you answer**
4. gives you 3 hooks + 5 titles, **you pick**
5. thinks: picks the content shape and 3 fresh worlds (`npm run design`), then fills them
6. writes the caption, X thread and 3 comments
7. renders and checks in a loop until READY
8. shows you the 3 variants side by side, **you pick the winner**
9. makes the GIF + the other-theme PNG for comment C1
10. after you post: `/ship`. 48 hours later: `/result` with your numbers

## Missions from Brain (setup/missions)

Brain (in ClickUp) writes a mission file and pushes it. You paste one prompt into Antigravity (`setup/PROMPT.md`).
Antigravity pulls, does every step, runs the self-test, pushes, and pastes a report. Brain checks the push.
Skills Antigravity installs live in `.agents/skills/` (which step uses which, and the licenses: `.agents/skills/README.md`).
Your interview answers live in `brand/INTERVIEW.md`.

## Commands

| command | what it does |
|---|---|
| `npm run today` | today's pillar, theme, and the one next step |
| `npm run trends` | what is hot in your lane right now: `data/trends.md` (free sources) |
| `npm run trends -- --social` | + LinkedIn and X search through Apify (a few cents, needs APIFY_TOKEN) |
| `npm run new -- <slug> --trend T<n>` | new post folder from the trend you picked, today's theme (`--format text` or `screenshot` on those days) |
| `npm run design -- posts/<folder> --shape <shape>` | the THINK step: menu of fresh worlds + 3 suggested concepts in design.md |
| `npm run variants -- posts/<folder>` | creates the 3 picked world files |
| `npm run logos -- <name> ...` | real logos from svgl.app (free API); `--github Org:name` as a fallback |
| `npm run new-world -- <id> --like <world>` | starts a new world (strong model only) without touching the OS |
| `npm run test-world -- <id> --gif` | proves a world works: every structure, light + dark, GIF size |
| `npm run render -- posts/<folder>` | PNGs at 2x + `out/sheet.png` side by side |
| `npm run render -- posts/<folder> --only <t> --theme dark` | the other-theme copy for C1 |
| `npm run gif -- posts/<folder> --only <winner>` | the 10 s GIF |
| `npm run render -- posts/<folder> --only <winner> --facebook` | the PNG for his Facebook profile (`out/facebook.png`; groups have their own lane: `/fb`) |
| `npm run check -- posts/<folder>` | the judge: PASS/FAIL + FIX + SCORE /100 |
| `npm run ship -- posts/<folder> <winner>` | saves to examples/, logs it, flips tomorrow's theme |
| `npm run result -- <folder> <imp> <reactions> <comments> <reposts> [dms]` | real numbers in, `data/top10.md` out |
| `npm run import` | reads your LinkedIn exports in `data/imports/` |
| `npm run scrape -- linkedin all` | Apify, no-login, your profile + watchlist |
| `npm run rank` | `data/winners.md`: what works, by lift |
| `npm run sticker -- --post posts/<folder>` | the 2 comment images this post needs (`out/repost.jpg`, `out/trigger.jpg` on trigger posts) |
| `npm run sticker -- --lint` | checks every comment image against the sticker laws |
| `npm run selftest` | tests the judges: proves check still catches everything in brand/REJECTED.md. Run after any system edit |
| `npm run doctor` | checks the install |

## Workflows (type these in Antigravity)

`/update` · `/help` · `/post` · `/idea` · `/detail` · `/hooks` · `/facts` · `/design` · `/graphic` · `/caption` · `/check` · `/ship` · `/result` · `/onboard` · `/refresh` · `/snap` · `/new-world` · `/sticker` · `/fb`

## Files to copy in (git can't carry these from ClickUp)

- `brand/assets/headshot.jpg`: your real headshot (from personal-social-system/linkedin-infographic/assets/shadab_official_headshot.jpg)
- Logos are already in (12 real ones from svgl.app + Nous Research). New ones: `npm run logos -- <name>`.
- Images (reference GIFs, sticker photos, comment images): Brain sends one zip. Drop it in the repo folder and type `/update`: Antigravity unzips it, commits and pushes it. Brain cannot push images itself (its GitHub connection carries text only).
- Every `posts/*/out/` folder: renders. Git ignores them. `npm run render -- posts/<folder>` rebuilds them in seconds.

## Where things live

```
AGENTS.md            the model reads this first (GEMINI.md points here)
.agent/rules/        always-on rules for Antigravity
.agent/workflows/    the slash commands, as numbered checklists
brand/               VOICE, HOOKS, PROOF, REFERENCE, DESIGN (decision log), REJECTED (every "no"), rules.json, assets/
worlds/              the kit: 13 worlds (HTML), WORLDS.json, WISHLIST.md (the next 50+), skeletons
examples/_gold/      one perfect file per world the model copies
examples/            every shipped winner + INDEX.md
posts/               work in progress, one folder per day
calendar/            weekly rotation (plan.json) + log of everything shipped
data/                exports, scrapes, winners, top10
references/          the 15 target posts, analysed + COMMENTS.md and comments/ (the comment images)
stickers/            the comment image maker: photos, jobs.json, card.html, COPY.md
scripts/             render, check, selftest, sticker, trends, today, new, ship, result, import, scrape, rank, doctor
```

## Rules that never bend

No invented numbers (every number has a source in facts.json). No dashes. No banned words or claims
(brand/rules.json). Headline: 2 lines, one gradient phrase. 3 variants = 3 different worlds = 3 ideas. No world from the last few posts. The model never posts.

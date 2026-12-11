## LinkedIn graphics routing (Dec 1, 2026: read this before any LinkedIn visual)

<!-- caption-default-dec11 -->
## LinkedIn captions: default system (Shadab, Dec 11 2026)
Every LinkedIn caption is written and scored with **linkedin/COACH.md** (Chris Donnelly's coach system, adapted to Shadab's own data) and **linkedin/TONE-OF-VOICE.md**: hook, pain, value, dream picture, one question, one CTA; the merged anti-AI rules; a score out of 60 in a fresh pass (ship at 48+, no part under 7). Post types (drop, charlie, lara) still set the format and the board gate.
Charlie Hills captions **only** when Shadab says "make me charlie hills version": then use linkedin/SYSTEM-CHARLIE.md and the charlie--os post-writer.


For any LinkedIn graphic, read `linkedin/VISUALS.md` first. It overrides law 22, `npm run design`, `npm run variants` and `references/templates/` for LinkedIn. Build a bespoke page per post like `linkedin/posts/2026-11-26-claude-plugin-store/_build/` and `linkedin/posts/2026-12-02-lemo-opuscar/_build/`. Never refill the pyramid, iceberg, tree, hub, versus or rulesfile templates by default. White `#FFFFFF` only (never dark unless Shadab types "dark"), upright Inter, real logos, 20 to 40 packed items, no layout from the last 7 posts.

Hard rules (Shadab, Dec 1): the byline is ALWAYS the sticker `brand/assets/face.png` (never headshot.jpg, never a GitHub avatar). NO code blocks or terminals in the image. Every LinkedIn graphic ends on the Substack footer (shadabdoai.substack.com). Resource posts get the small Comment WORD bubble by the sticker. Before you show Shadab ANY LinkedIn graphic, run `npm run li:check -- linkedin/posts/<folder>` until it says red 0. A graphic that fails it is never shown.

## Substack request routing

For Substack or newsletter requests, start at `substack/README.md` and `.agent/workflows/substack.md`. This channel route takes precedence over the LinkedIn-only numbered defaults below, including `npm run today`, caption geometry and graphic variants. Load shared identity/proof and Substack voice/research/visual/learning modules. Run `npm run substack -- status`. Do not invent personal experience or publication. Other channel workflows remain unchanged.

# GEMINI.md

Read `AGENTS.md` now. It is the full instruction set for this repo (`Shaddy37/social-os`). This file only repeats the laws that matter most.

1. First command of every session: `/update`, then `npm run today` (for LinkedIn) or the requested lane's start command. Run `npm run os:verify` after any non-LinkedIn system edit.
2. Never invent a number or a story. Numbers go in facts.json with a source first. Story comes from Shadab's answers.
3. LinkedIn graphics: `linkedin/VISUALS.md` (bespoke build, white, packed, new layout every post, sticker byline, no code blocks, Substack footer) and `npm run li:check` before showing. Templates and worlds only when Shadab names one. Never a BLOCKED one.
4. Copy the craft level of the gold in `linkedin/posts/` (and `examples/_gold/<world>.json` when he asks for a world). Never reuse a layout from the last 7 posts.
5. Never edit `worlds/`, `scripts/` or `brand/rules.json` unless Shadab says "edit the system".
6. `npm run check` is the LinkedIn judge. Apply its FIX lines exactly until it says READY.
7. A graphic never explains itself: no "stars read", dates, "GitHub API", "mock", "session" or "README" on it. The footer is the Substack CTA, with a small credit line above it when images are borrowed.
8. Every LinkedIn post: LinkedIn + X post (under 280) + DM reply (Facebook profile only; groups are law 13), and 2 comments (C1 the link or the trigger, C2 the repost with out/repost.jpg). Paste both comments in chat. Posts teach, never pitch: no "DM me BUILD", no price (law 24).
9. Read `brand/REJECTED.md` before every graphic and caption. Shadab already said no to everything in it. Never bring one back.
10. After any system edit: run `npm run os:verify` (and `npm run selftest` for LinkedIn edits) until PASS before pushing.
11. Someone commented, viewed, connected or replied? `/dm`: `npm run dm -- BUILD "Ali Khan"`. Paste the COPY THIS block to Shadab. You never send anything.
12. **Instagram & Reels** (laws 27 & 28): daily mix is **2 reels + 1 MP4 carousel + 2 singles**. Singles/carousels: pure white `#FFFFFF`, BIG upright Inter (NEVER italic), small violet-magenta-orange gradient accent, real cutouts + real UI cards + real logos, `@shadabdoai` footer (IG ONLY), check `npm run ig:used`. Reels: **r47 HTML Kinetic engine only** (NO Cream Cut, NO Glass Fintech, **NO Shadab face**), 38-45s, Puck voice, judged by `npm run reel:check`. Global audience: never Pakistan/desi. Workflows: `/ig`, `/reel`.
13. **Facebook Groups** (law 29): **5 memes/day** (2-panel AI-logo-head style) plus X-cards/fact-cards/list-cards. Read `facebook/README.md`, `facebook/PLAYBOOK.md`, `facebook/USED.md` and `instagram/USED.md`. Reels and LinkedIn posts never go into groups as they are. 3 rotated caption versions, no links in captions, `npm run fb:check` is the judge, `npm run fb:pack` prepares the folder. Workflow: `/fb`.
14. **X (@ShadabLoveAi)**: **3 posts/day** (`x/X-posts-YYYY-MM-DD.txt`), under 280 chars, no links in main post, no reels, no tweet cards, blank lines as `⠀`. Validate with `npm run x:check`.


LinkedIn (Dec 4, 2026): follow `linkedin/FRAMEWORKS.md` (two frameworks) and run `npm run li:90` before writing any post (`linkedin/DAILY-90.md`).

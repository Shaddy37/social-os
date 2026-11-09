"""Mission 19 edits (Nov 9): Kinetic = default voiceover style, Classic on hold, watermark = handle, one CTA per video,
real-asset rule, START-HERE + STYLES + OWNER-SETUP wired in, Nov 9 reels logged. Prints OK/MISS per edit."""
import io, os
ok = miss = 0
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
def rep(p, a, b):
    global ok, miss
    s = rd(p)
    if a in s: wr(p, s.replace(a, b, 1)); ok += 1; print('OK  ', p, '|', a[:60])
    else: miss += 1; print('MISS', p, '|', a[:60])
def app(p, txt):
    global ok
    s = rd(p) if os.path.exists(p) else ''
    if txt.strip()[:50] in s: print('SKIP', p); return
    wr(p, s.rstrip('\n') + '\n\n' + txt.strip('\n') + '\n'); ok += 1; print('OK  ', p, '| appended')
def ins_before(p, anchor, txt):
    global ok, miss
    s = rd(p)
    if txt.strip()[:50] in s: print('SKIP', p); return
    if anchor in s: wr(p, s.replace(anchor, txt + anchor, 1)); ok += 1; print('OK  ', p, '| inserted')
    else: app(p, txt)

P = 'instagram/reels/PLAYBOOK.md'
rep(P, '# Reels playbook: every agent reads this before any reel (AGENTS.md law 28)\n',
 '# Reels playbook: every agent reads this before any reel (AGENTS.md law 28)\n\n> Start at `START-HERE.md` (the full map). Styles and defaults: `STYLES.md`. Nov 9: **Kinetic is the default for every voiceover reel**, Classic is on hold.\n')
rep(P, '- **One reel every day is F11, the kinetic explainer** (Shadab, Nov 8, 19:06: "this style we will make once a day"). Section 12.',
 '- **Every voiceover reel is Kinetic (F11)** (Shadab, Nov 9, 9:23: "make the default style for voiceovers reel the gstack"). Classic (F1) and the other old voiceover formats are on hold until he names them (`STYLES.md`). Section 12.')
rep(P, 'Hook first, last line = save, send or a real question.',
 'Hook first, last line = a CTA written for this reel only (save, send or a real question). Never reuse one, never "Follow for one AI tool update a day" (section 14).')
rep(P, 'watermark aifloxium.online at y 1705 in `#E6E6EA`',
 'watermark = the owner\'s handle from `brand/video-brand.js` (@shadabdoai) at y 1705 in `#E6E6EA`, never a website (Nov 9)')
rep(P, 'Gold: `library/2026-11-08/gstack_kinetic/`.',
 'Gold: `library/2026-11-10/harness_kinetic/` (newest) and `library/2026-11-08/gstack_kinetic/`. Start every one with `node scripts/new-reel.mjs <date> <slug>`.')
app(P, '''## 13. Real-world assets with motion (Shadab, Nov 9, 8:59: "try to add more real world assets with their proper structure and animations")
- Every voiceover reel shows **3 or more real assets from the source itself**, each with a small source line, each moving:
  - the repo's own demo GIF, played frame by frame inside a terminal card, tied to the clock (caveman: `as/dm/`, `DFR` in reel.js)
  - the product's own screenshot as a card (Caveman Learn report)
  - the vendor's blog post as a card with its real title, date, authors and counters counting up (Cloudflare)
  - the study's own figure (harness: Fig. 1a), the paper card (arXiv id, title, authors), the press line
  - verified photos (the person's own GitHub avatar, account id checked), real logos, real docs quotes with the docs URL
- Corner logos stay small (`stars.js`, scale 0.66) so they never sit on a label.

## 14. The CTA (Shadab, Nov 9, 8:59: "do not use follow for one ai update daily chaneg cta for each videos")
- Every video ends with its own CTA, written for its topic, spoken in the VO and repeated in the caption, YouTube, TikTok and Pinterest texts.
- Banned: "Follow for one AI tool update a day" and any follow-for-daily line. Check the CTA list in `../USED.md` first.
- Good shapes: send this to the person it fits ("the friend whose Claude bill keeps going up"), save it for the moment it is needed ("run it before your next launch"), a real question.

## 15. After the render
- Every reel ships with youtube.txt, tiktok.txt and pinterest.txt next to the caption (`../../DISTRIBUTION.md`), and gets a block with one box per platform on the distribution board.
''')

W = '.agent/workflows/reel.md'
rep(W, '1. Run /update. Read `instagram/reels/PLAYBOOK.md`', '1. Run /update. Read `instagram/reels/START-HERE.md` and `instagram/reels/STYLES.md`, then `instagram/reels/PLAYBOOK.md`')
rep(W, '**One reel every day is F11, the kinetic explainer** (light by default).',
 '**Every voiceover reel is Kinetic (F11)**, light by default. Classic and the other held styles only when the owner names them (STYLES.md).')
rep(W, 'F11: copy `library/2026-11-08/gstack_kinetic/`.',
 'Kinetic: `node scripts/new-reel.mjs <date> <slug>` (template + engine snapshot + brand), then borrow scenes from `library/2026-11-10/harness_kinetic/`.')
rep(W, 'Brain watches the final MP4 for caption sync and glitches.',
 'Brain watches the final MP4 for caption sync and glitches. Then youtube.txt, tiktok.txt and pinterest.txt per `DISTRIBUTION.md`, all ending with the same reel-only CTA.')
rep(W, 'rows to `RESULTS.csv`.', 'rows to `RESULTS.csv`, the CTA to the CTA list in USED.md, and a block with one box per platform on the distribution board.')

K = 'instagram/reels/kinetic/README.md'
rep(K, 'the gold reel in `../library/2026-11-08/gstack_kinetic/`.',
 'the gold reels in `../library/2026-11-10/harness_kinetic/` (newest) and `../library/2026-11-08/gstack_kinetic/`. Kinetic is the default style for every voiceover reel (`../STYLES.md`).')
rep(K, '5. **Build.** Copy the gold folder.',
 '5. **Build.** `node scripts/new-reel.mjs <date> <slug>` copies `template/`, a snapshot of `core_a.js` + `core_b.js`, `brand/video-brand.js` (as `brand.js`), the face and the logos.')
app(K, '''## The files (Nov 9)
| file | what |
|---|---|
| `core_a.js` | helpers, keyframes, card / pop / label motion |
| `core_b.js` | corner logos, kinetic captions, the layout judge `audit()`, boot (`R`, `READY`) |
| `template/reel.html` | every component style (cards, docs quote, terminal, paper, bars, chart, logo tiles, checklist, end row, source line) + fonts |
| `template/reel.js` | the skeleton: `DUR`, `SCN`, pictures, `CAPS`, `scenes(t)` |
| `template/stars.js` | keeps the corner logos small |
| `template/mix.py` | the sound skeleton |
| `../../../brand/video-brand.js` | the owner's handle, name and face: the watermark and end card come from here |

Load order inside reel.html: `brand.js`, `core_a.js`, `reel.js`, `core_b.js`, `stars.js`. Each reel keeps its own copy of the engine so an engine change never breaks an old reel.''')

R = 'instagram/reels/README.md'
rep(R, '**Start here, in this order:** `PLAYBOOK.md` (the rules)', '**Start here:** `START-HERE.md` (the full map), `STYLES.md` (Kinetic is the default for voiceover), then `PLAYBOOK.md` (the rules)')

ins_before('instagram/USED.md', '\nThe first 05 and 06', '''| reel Nov 9, caveman (Kinetic, VO) | caveman logo banner, pixel rock corners, Julius Brussee photo flying into the repo card (118,397 stars), star-history chart, normal 63 vs caveman 20 tokens cards, real caveman demo GIF terminal (compress orders.json, 16,098 to 1,091 tokens) + black token pill, logs / JSON / test output table, 33.2% hero, Auto table $7.83 vs $3.59, Adobe + JetBrains proof cards, npx install terminal, Caveman Learn report (855k / 21.7M) end card |
| reel Nov 9, Cloudflare security-audit (Kinetic, VO) | Cloudflare Blog post card "Build your own vulnerability harness" (Jun 18, 2026, ~450 / 128 / 13,841 counters), SKILL.md chip, 3 host tiles to Security auditor, repo card 66,945 stars, 6 phase cards, agent A finds / agent B checks + README quote, verdict chips, one run vs repeated runs bars + 128 repos / 13,841 findings tiles, npx skills add card, "security audit this codebase" typing |
| reel Nov 9, model vs harness (Kinetic, VO; replaces the Classic build) | MODEL / HARNESS logo cards + "$ sets the bill", Text in / Text out bubbles + "then it stops", docs quote "Without tools, Claude can only respond with text", hub with Context / Tools / Runs them / Results back + "agentic harness" docs quote, the agentic loop ring with an orbiting dot, Claude Code permission modes card (Auto / Manual / Accept edits / Plan) + Shift + Tab keycaps, arXiv paper card (5 / 3 / 8,032), tokens-before-any-work bars (16,581 / 7,025 / 829), "up to 3x" hero, the study's Fig. 1a, VentureBeat line, 4 harness logo tiles incl. DeepSeek Harness, model + harness checklist, struck "just use a better model" |
| reel Nov 9, meme quick question (text) | "quick question" chat escalating (regex in 14 files, rewrite the parser, lexer, Rust), session timer 3h 12m, "still don't know what the regex does" |
| reel Nov 9, meme auto-compact (text, dark) | explaining the project (3 services, JWT, billing.ts, staging, /e2e), context meter to 0%, "Compacting conversation...", "Hi! What are we working on today?" |

CTAs used (never repeat one): "Save this so you don't forget it." / "Send this to a friend who still hasn't tried ChatGPT." / "Tag the dev whose phone looks like this." / "Save this for the next time your agent goes rogue." / "Send this to the person who pays the bills at your company." / "Save this for your next build." / "Send this to someone who argues with ChatGPT." / "Tag a dev whose AI goes on side quests." / "Send this to the friend whose Claude bill keeps going up." / "Save this, and run it before your next launch." / "Save this for the next time someone says, just use a better model." / "Tag the dev who asks quick questions." / "Send this to the teammate with no CLAUDE.md." BANNED: "Follow for one AI tool update a day".
''')

app('instagram/reels/LEARNED.md', '''## Nov 9, 2026
- 8:59 "always use shadabdoai as watermark nor aifloxium.online and cta do not use follow for one ai update daily chaneg cta for each videos try to add more real world assets with their proper structure and animations". Rule: PLAYBOOK 12 (watermark), 13 (real assets), 14 (CTA); `brand/video-brand.js`.
- 9:23 "convert this to gstack reel style and hold this style make it a name ... make the default style for voiceovers reel the gstack". Rule: `STYLES.md` (Kinetic default, Classic on hold), PLAYBOOK 1, reel.md 2 and 8. The harness reel was rebuilt in Kinetic: `library/2026-11-10/harness_kinetic/`.
- 9:23 "in future i will sell this os to peoples so everything should be in the os for each users to get this os started". Rule: `OWNER-SETUP.md`, `instagram/reels/START-HERE.md`, `scripts/new-reel.mjs`, personal details only in `brand/`.''')

app('instagram/reels/FORMATS.md', '''## Names and defaults (Nov 9)
F11 is now called **Kinetic** and is the default for every voiceover reel. F1 is **Classic** (on hold). F2, F3, F9, F10 are on hold. Memes stay active. Full table: `STYLES.md`.''')

app('AGENTS.md', '''## This OS is a product (Shadab, Nov 9, 2026)
"in future i will sell this os to peoples so everything should be in the os for each users to get this os started". Every rule, engine, template and checklist lives in this repo. Personal details live only in `brand/` (and `brand/video-brand.js` for video). New owners start at `OWNER-SETUP.md`. Reels start at `instagram/reels/START-HERE.md`; distribution at `DISTRIBUTION.md`. Never leave a step that only works in one chat or on one PC.''')

rep('instagram/reels/library/2026-11-10/memes_texts/05_meme_auto_compact_platforms.txt', 'Tip: rules that must survive go in CLAUDE.md.\n\n#claudecode',
 'Tip: rules that must survive go in CLAUDE.md.\n\nSend this to the teammate with no CLAUDE.md.\n\n#claudecode')

print(f'EDITS ok={ok} miss={miss}')

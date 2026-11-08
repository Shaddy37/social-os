# Facebook: the groups lane (Shadab, Nov 8)

"i wanna target fb more i share a lots in groups and from these groups i get a traffic i am top contributor in many groups"

**Start here: PLAYBOOK.md** (the rulebook every agent follows, AGENTS.md law 29). Then GROUPS.md, USED.md together with
instagram/USED.md, LEARNED.md (newest first), the last rows of RESULTS.csv, data/study-facebook.md (what wins in his topics),
and every image in library/gold/.

## What Facebook is for

Followers from groups. Shadab is a top contributor in many AI groups and that is where his Facebook traffic comes from.
Every group piece is made so a stranger in that group taps his name and follows him.

## Two streams, never mixed

| stream | what goes there | made by |
|---|---|---|
| **Groups** (the main job) | Facebook-native pieces: X-style cards, memes, fact cards, experience, knowledge, newsjacking, humor, contrarian with facts. 3 caption versions each, rotated across his groups | /fb |
| **His profile** | Instagram reels (MP4) and LinkedIn stills (4:5 PNG), each with a Facebook caption | /reel, /ig and /post, plus the Facebook caption |

Two hard lines (Nov 8): reels never go into groups, and a LinkedIn post never goes into a group as it is (he tried, it did not do well).

## The gold and the references

- **His X-style card** (library/gold/shadab-viral-card-4.png): about 100,000 views (his number, Nov 8). DeepSeek V4.1 Flash price vs Claude Opus 5.5 and GPT-6 Astra, the numbers in bold, a bold punchline, the two real logos split below. The engine rebuilds this look: posts/_gold-card-4 is the replica.
- **The meme bar**: the Claude "Daily limit reached" costume (Claude Ai Community group, Oct 28, by Galactic AI Explorers: 934 reactions, 28 comments, 87 shares, from his screenshot). A real photo, one setup line, a real-looking UI card as the punchline. Not his post: a reference, never a template to copy. The limit card itself is used up (instagram/USED.md).
- **Main model: Kanji Low** (facebook.com/kanji.low), plus the competitors the study finds in his topics: data/study-facebook.md. Nothing about anyone's style is assumed before the counts.

## Commands (the agent runs them, Shadab never types npm)

- `npm run fb:new -- <slug> --look x-card --angle humor` makes facebook/posts/<date>-<slug>/ (clean, no inherited facts).
- `npm run fb:render -- facebook/posts/<folder>` renders out/card.png (2160x2700, 4:5) and out/layout.json. `--theme dark` for the dark copy.
- `npm run fb:check -- facebook/posts/<folder>` the judge: PASS/FAIL, a FIX for every FAIL, READY at the end.
- `npm run fb:selftest` proves the judge still catches every rule. Run it after any edit to engine/.
- `npm run fb:pack -- facebook/posts/<folder>` after his yes: library/posts/<folder>/ (card.png, v1 to v3 and comment.txt with U+2800 blank lines, POST.md) plus the USED.md and RESULTS.csv rows. It refuses anything the judge does not call READY.
- The study (paid, through the $2 a month guard): brain tasks `scrape:facebook-search:study`, `scrape:facebook-pages:study`, `scrape:facebook-groups:study`, then `scrape:facebook-report:study` (free). Targets: study/targets.json.

## Files

| file | what |
|---|---|
| PLAYBOOK.md | the rulebook: the funnel, angles and looks, the daily mix, group safety, captions, the look, learning |
| STUDY.md | what wins in his topics, from 177 counted posts (Nov 8): short, a question or a number first, no link, list posts pull comments |
| GROUPS.md | his group topics (vibe coding, Claude Code, Hermes Agent, OpenClaw, open source, ChatGPT Codex) and any group rule he mentions |
| RESEARCH.md | what is known (with sources) and the studies still to run |
| USED.md | every motif used on Facebook. Read with instagram/USED.md: a repeat on any lane is a repeat |
| LEARNED.md | every yes and no from Shadab about Facebook, his words, the rule, where it lives |
| RESULTS.csv | numbers 48 hours after posting, one row per group |
| library/ | gold/ (the 100K card + the engine replica), references/ (the costume meme), posts/ (every approved piece, the folder he posts from), looks/ (one render per look), drafts/ |
| engine/ | card.html (x-card, fact-card, list-card), render.mjs, check.mjs (the judge), new.mjs, pack.mjs (the posting folder), selftest.mjs |
| posts/ | work in progress, one folder per piece. _gold-card-4 is the replica of the gold |
| study/ | targets.json (who the study pulls). The results: data/study-facebook.md + .json |

## Status, Nov 8 (evening)

Lane built (mission 12), 3 caption versions and the study (mission 14), STUDY.md (177 posts), the list card, fb:pack and the
study archive (mission 16). Post 1 has his yes: library/posts/2026-11-08-claude-dont-ask-again/ is what he posts from, his numbers
are due Nov 10. Still held on his side: the gold PNG, the costume screenshot, his profile setup. Nothing is posted by an agent,
ever. He posts every piece by hand, one group at a time.

# Facebook: the groups lane (Shadab, Nov 8)

"i wanna target fb more i share a lots in groups and from these groups i get a traffic i am top contributor in many groups"

**Start here: PLAYBOOK.md** (the rulebook every agent follows, AGENTS.md law 29). Then GROUPS.md, USED.md together with
instagram/USED.md, LEARNED.md (newest first), the last rows of RESULTS.csv, and every image in library/gold/.

## What Facebook is for

Followers from groups. Shadab is a top contributor in many AI groups and that is where his Facebook traffic comes from.
Every group piece is made so a stranger in that group taps his name and follows him.

## Two streams, never mixed

| stream | what goes there | made by |
|---|---|---|
| **Groups** (the main job) | Facebook-native pieces: X-style cards, memes, fact cards, experience, knowledge, newsjacking, humor, contrarian with facts | /fb |
| **His profile** | Instagram reels (MP4) and LinkedIn stills (4:5 PNG), each with a Facebook caption | /reel, /ig and /post, plus the Facebook caption |

Two hard lines (Nov 8): reels never go into groups, and a LinkedIn post never goes into a group as it is (he tried, it did not do well).

## The gold and the references

- **His X-style card** (library/gold/shadab-viral-card-4.png): about 100,000 views (his number, Nov 8). DeepSeek V4.1 Flash price vs Claude Opus 5.5 and GPT-6 Astra, the numbers in bold, a bold punchline, the two real logos split below. The engine rebuilds this look: posts/_gold-card-4 is the replica.
- **The meme bar**: the Claude "Daily limit reached" costume (Claude Ai Community group, Oct 28, by Galactic AI Explorers: 934 reactions, 28 comments, 87 shares, from his screenshot). A real photo, one setup line, a real-looking UI card as the punchline. Not his post: a reference, never a template to copy. The limit card itself is used up (instagram/USED.md).
- **Main model: Kanji Low** (facebook.com/kanji.low). Study pending, see RESEARCH.md. Until it runs, nothing about his style is assumed.

## Commands (the agent runs them, Shadab never types npm)

- `npm run fb:new -- <slug> --look x-card --angle humor` makes facebook/posts/<date>-<slug>/ (clean, no inherited facts).
- `npm run fb:render -- facebook/posts/<folder>` renders out/card.png (2160x2700, 4:5) and out/layout.json. `--theme dark` for the dark copy.
- `npm run fb:check -- facebook/posts/<folder>` the judge: PASS/FAIL, a FIX for every FAIL, READY at the end.
- `npm run fb:selftest` proves the judge still catches every rule. Run it after any edit to engine/.

## Files

| file | what |
|---|---|
| PLAYBOOK.md | the rulebook: the funnel, angles and looks, the daily mix, group safety, captions, the look, learning |
| GROUPS.md | every group he posts in: audience, links, memes, promo rules, approval, his badge, what works there |
| RESEARCH.md | what is known (with sources) and the studies still to run |
| USED.md | every motif used on Facebook. Read with instagram/USED.md: a repeat on any lane is a repeat |
| LEARNED.md | every yes and no from Shadab about Facebook, his words, the rule, where it lives |
| RESULTS.csv | numbers 48 hours after posting, one row per group |
| library/ | gold/ (the 100K card + the engine replica), references/ (the costume meme), posts/ (every approved piece) |
| engine/ | card.html (the x-card), render.mjs, check.mjs (the judge), new.mjs, selftest.mjs |
| posts/ | work in progress, one folder per piece. _gold-card-4 is the replica of the gold |

## Status, Nov 8

Lane built (mission 12). Waiting on Shadab: (1) his groups in GROUPS.md, (2) the gold PNG and the costume screenshot copied
into library/ (Brain's GitHub connection carries text only: zip + /update), (3) his yes for the Kanji Low study pull.
Nothing is posted by an agent, ever. He posts every piece by hand, one group at a time.

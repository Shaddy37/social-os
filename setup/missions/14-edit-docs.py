# Mission 14, part 2: the doc edits Brain tested (PLAYBOOK, README, GROUPS, RESEARCH, LEARNED, /fb). run.sh checks every result byte for byte.
import sys
def edit(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        if s.count(a) != 1:
            print('ANCHOR', s.count(a), p, a[:70]); sys.exit(1)
        s = s.replace(a, b)
    open(p, 'w').write(s)

edit('facebook/PLAYBOOK.md', [
("- Each piece goes to the 2 or 3 groups it fits, each with its own caption: about 6 to 9 group posts a day.",
 "- Each piece ships **3 caption versions** (captions/v1, v2, v3). Shadab shares the piece into his groups and rotates the 3 versions at random (Nov 8: \"gave me three version and i will share randomly\"). About 6 to 9 group posts a day."),
("- **Every group gets its own version**: its own opening line, its own wording in the middle, its own ending. Identical text across groups is the fastest spam flag. check.mjs fails captions that share a first line or are more than half the same phrases.",
 "- **3 versions, never one text everywhere**: each version has its own opening line, its own wording in the middle, its own ending. Identical text across groups is the fastest spam flag. check.mjs fails versions that share a first line or are more than half the same phrases. Never the same version in two groups back to back."),
("- **Read the pinned rules first** and log them in GROUPS.md: links ok, memes ok, promo day, approval queue.\n- **Links**: never in a group post unless GROUPS.md says `yes`. `comment` = the link goes in comment.txt only. `no` = no link at all.",
 "- **Links never go in the post.** The versions travel to many groups and most block links, so a link goes in comment.txt (the first comment) and only where the group allows it. check.mjs fails a link inside a version.\n- A group that bans something (memes, promo days) gets a note in GROUPS.md when Shadab mentions it."),
("- One line in that group's world: a Claude group hears about Claude first, a general AI group hears what changes for them.",
 "- Written for his group topics (GROUPS.md): vibe coding, Claude Code, Hermes Agent, OpenClaw, open source, ChatGPT Codex. Name the tool in line 1 so it lands in all of them."),
("- Copy-paste delivery: one .txt per group, blank lines carry U+2800 (brand/LEARNED.md, Nov 6).",
 "- Copy-paste delivery: one .txt per version (v1, v2, v3) plus the first comment, blank lines carry U+2800 (brand/LEARNED.md, Nov 6)."),
("/fb (.agent/workflows/fb.md). In short: read, pick the slot, find the topic, pitch 3, he picks, scaffold, fill, render,\ncheck until READY, one caption per group, show him, his yes, log it.",
 "/fb (.agent/workflows/fb.md). In short: read, pick the slot, find the topic, pitch 3, he picks, scaffold, fill, render,\ncheck until READY, 3 caption versions, show him, his yes, log it."),
("- 48 hours after posting: his numbers in RESULTS.csv, one row per group (reactions, comments, shares, views if shown, new followers if he sees them).",
 "- 48 hours after posting: his numbers in RESULTS.csv, one row per group he names, or one row for the piece (reactions, comments, shares, views if shown, new followers if he sees them, which version)."),
("- When the Kanji Low study lands (RESEARCH.md), this playbook gets a section from it, with counts, never guesses.",
 "- The Facebook study (data/study-facebook.md, RESEARCH.md) feeds this playbook with counts, never guesses. Re-run it monthly or when Shadab asks."),
])
edit('facebook/README.md', [
("**Start here: PLAYBOOK.md** (the rulebook every agent follows, AGENTS.md law 29). Then GROUPS.md, USED.md together with\ninstagram/USED.md, LEARNED.md (newest first), the last rows of RESULTS.csv, and every image in library/gold/.",
 "**Start here: PLAYBOOK.md** (the rulebook every agent follows, AGENTS.md law 29). Then GROUPS.md, USED.md together with\ninstagram/USED.md, LEARNED.md (newest first), the last rows of RESULTS.csv, data/study-facebook.md (what wins in his topics),\nand every image in library/gold/."),
("| **Groups** (the main job) | Facebook-native pieces: X-style cards, memes, fact cards, experience, knowledge, newsjacking, humor, contrarian with facts | /fb |",
 "| **Groups** (the main job) | Facebook-native pieces: X-style cards, memes, fact cards, experience, knowledge, newsjacking, humor, contrarian with facts. 3 caption versions each, rotated across his groups | /fb |"),
("- **Main model: Kanji Low** (facebook.com/kanji.low). Study pending, see RESEARCH.md. Until it runs, nothing about his style is assumed.",
 "- **Main model: Kanji Low** (facebook.com/kanji.low), plus the competitors the study finds in his topics: data/study-facebook.md. Nothing about anyone's style is assumed before the counts."),
("- `npm run fb:selftest` proves the judge still catches every rule. Run it after any edit to engine/.",
 "- `npm run fb:selftest` proves the judge still catches every rule. Run it after any edit to engine/.\n- The study (paid, through the $2 a month guard): brain tasks `scrape:facebook-search:study`, `scrape:facebook-pages:study`, `scrape:facebook-groups:study`, then `scrape:facebook-report:study` (free). Targets: study/targets.json."),
("| GROUPS.md | every group he posts in: audience, links, memes, promo rules, approval, his badge, what works there |",
 "| GROUPS.md | his group topics (vibe coding, Claude Code, Hermes Agent, OpenClaw, open source, ChatGPT Codex) and any group rule he mentions |"),
("| posts/ | work in progress, one folder per piece. _gold-card-4 is the replica of the gold |",
 "| posts/ | work in progress, one folder per piece. _gold-card-4 is the replica of the gold |\n| study/ | targets.json (who the study pulls). The results: data/study-facebook.md + .json |"),
("Lane built (mission 12). Waiting on Shadab: (1) his groups in GROUPS.md, (2) the gold PNG and the costume screenshot copied\ninto library/ (Brain's GitHub connection carries text only: zip + /update), (3) his yes for the Kanji Low study pull.\nNothing is posted by an agent, ever. He posts every piece by hand, one group at a time.",
 "Lane built (mission 12), 3 caption versions and the study (mission 14). Shadab said hold: he pushes every image at once when\nthe system is done (the gold PNG, the costume screenshot). The first sample piece: posts/2026-11-08-claude-dont-ask-again (a draft,\nnot approved). Nothing is posted by an agent, ever. He posts every piece by hand, one group at a time."),
])
open('facebook/GROUPS.md','w').write('''# His Facebook groups: by topic (Shadab, Nov 8)

"groups mostly are vibe coding, claude code, hermes agens , openclaw and open source these topics and chatgpt codex so i cant gave name here for all groups long process"

So the lane does not list every group. Every group piece is written for these topics and ships 3 caption versions that he rotates.
He is a top contributor in many of them. Most are AI tool groups: the tool words are fine there (the gold card says "tokens").

| topic | tools to name | what members care about |
|---|---|---|
| vibe coding | Claude Code, Codex, Cursor, Lovable, Bolt | shipping an app without being a senior developer, limits, bills, broken builds |
| claude code | Claude Code, Opus, Sonnet, skills, hooks, MCP | settings, limits, new versions, prompts that work, leaks and bugs |
| hermes agent | Hermes Agent (Nous Research) | setup, open models, what it can do for free |
| openclaw | OpenClaw | self-hosting, skills, what people automate with it |
| open source | GitHub repos, open models, licenses | free tools, stars, what to install today |
| chatgpt codex | Codex, ChatGPT, GPT models | plans, limits, Codex vs Claude Code |

## Group rules he mentions (add a line when he says one)

- Links: assume none in the post. The link goes in the first comment, and only where the group allows it.
''')
s=open('facebook/RESEARCH.md').read()
a=s[s.index('## Pending (each needs Shadab\'s yes)'):]
s=s.replace(a,'''## The study (Shadab, Nov 8: "yes use paid scraper and also get to know top compitators and their stle and what get more views and more and more things")

Run on GitHub through the brain job, every paid run under the guard ($2 a month, $0.25 a run). Free-tier prices read Nov 8:
search $0.006 a post, page posts $0.005 a post, group posts $0.005 a post, plus $0.001 a run (apify.com pricing pages).

1. **Keyword search** of public posts: Claude Code, vibe coding, OpenAI Codex, OpenClaw, Hermes Agent (about 40 posts).
2. **Pages**: Kanji Low (facebook.com/kanji.low) and Galactic AI Explorers (the costume meme), newest posts each. The posts actor reads public pages, so a personal profile may return nothing: the log says so.
3. **Groups**: AI Fire (facebook.com/groups/aifire.co, 212K members per its own podcast page), top posts. Public groups only, never a login.
4. **Report** (free): data/study-facebook.md: top posts by score, the top authors (the competitors), which look wins, what the top quarter does differently, the text inside the images (Facebook's OCR).

Round 2, from round 1: the top authors' pages and the public groups the search finds. Results land in data/study-facebook.md and become a PLAYBOOK section with counts.
''')
open('facebook/RESEARCH.md','w').write(s)
edit('facebook/LEARNED.md', [
("Shared lessons (voice, faces, logos, no repeats, the world audience) stay in brand/LEARNED.md.\n",
 '''Shared lessons (voice, faces, logos, no repeats, the world audience) stay in brand/LEARNED.md.

## 2026-11-08 (15:06) · 3 caption versions he rotates, groups by topic, the paid study, hold until it is all done
- His words: "groups mostly are vibe coding, claude code, hermes agens , openclaw and open source these topics and chatgpt codex so i cant gave name here for all groups long process and giving captions for each group would be time taking gave me three version and i will share randomly of three captions these are enogh and yes use paid scraper and also get to know top compitators and their stle and what get more views and more and more things and make me a post too to see hold all things from my side on till all system will be done i will do all things at once like pushing the images"
- The rules: (1) Every group piece ships exactly 3 caption versions (captions/v1, v2, v3), each its own opening, middle and ending; he shares them at random across his groups. No caption per group. (2) GROUPS.md lists his topics, not every group: vibe coding, Claude Code, Hermes Agent, OpenClaw, open source, ChatGPT Codex. (3) Links never go in a version, only in the first comment. (4) The paid study runs (keyword search, Kanji Low and competitor pages, top group posts) and its counts feed the playbook. (5) A first sample piece for him to see. (6) He holds his part (pushing images) until the whole system is done: do not ask him for files before then.
- Enforced: engine/check.mjs (3 versions, no links in versions), selftest, PLAYBOOK 3 to 5, GROUPS.md, RESEARCH.md, scripts/fb-study.mjs, /fb.
'''),
])
edit('.agent/workflows/fb.md', [
("`facebook/GROUPS.md` and the last 10 rows of `facebook/RESULTS.csv`.", "`facebook/GROUPS.md` (his topics), `data/study-facebook.md` (what wins in those topics) and the last 10 rows of `facebook/RESULTS.csv`."),
("4. Pitch 3 ideas, one line each: the card or meme line, the look, the angle, which groups.", "4. Pitch 3 ideas, one line each: the card or meme line, the look, the angle, which topics."),
("Fill post.json (motifs: every prop, joke, UI card and number; groups)", "Fill post.json (motifs: every prop, joke, UI card and number; topics)"),
("7. Write one caption per group in `groups/<id>.txt` (PLAYBOOK 5): its own opening, its own middle, its own ending, in that group's words. A link only where GROUPS.md says `yes`, or in comment.txt where it says `comment`. Run check again.",
 "7. Write 3 caption versions in `captions/v1.txt`, `v2.txt`, `v3.txt` (PLAYBOOK 5): each its own opening, its own middle, its own ending. No link in any version: a link goes in comment.txt (the first comment). Run check again."),
("8. Show Shadab out/card.png (or the meme) and every caption. **STOP: only his yes makes it final.** He posts, one group at a time, at least 30 minutes apart.",
 "8. Show Shadab out/card.png (or the meme), the 3 versions and the first comment. **STOP: only his yes makes it final.** He posts, one group at a time, at least 30 minutes apart, rotating the versions."),
("give him one .txt per group (blank lines = U+2800) on his posting task. Add one RESULTS.csv row per group with the date, slug, look, angle and group (numbers empty).",
 "give him v1.txt, v2.txt, v3.txt and comment.txt (blank lines = U+2800) on his posting task. Add a RESULTS.csv row with the date, slug, look and angle (numbers empty)."),
])
print('EDIT 14: DOCS DONE')

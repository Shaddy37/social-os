# Mission 16, doc edits. Every anchor must be found exactly once, or nothing is written.
import sys
E = {}
E['facebook/PLAYBOOK.md'] = [
("| fact-card | the x-card with a big gradient number in the media block and one plain line under it | groups |\n",
 "| fact-card | the x-card with a big gradient number in the media block and one plain line under it | groups |\n"
 "| list-card | the x-card head, one short line on top, then 3 to 6 numbered rows: a **bold** name, then what to do. Max 90 words, 12 a row. The whole list is on the card (law 24), never \"comment for the rest\". Shape: posts/_look-list-card | groups |\n"),
("- **3 new group pieces a day**: 1 x-card, 1 meme, 1 rotating look (fact-card, photo-text, text-only).\n",
 "- **3 new group pieces a day**: 1 x-card, 1 meme, 1 rotating look (fact-card, list-card, photo-text, text-only).\n"
 "- The rotating slot, from the study (STUDY.md): an ask-the-group text-only (\"$100 for one AI subscription: Claude, ChatGPT or Codex?\") pulled 91 comments for the least work. Use it at least 3 days a week. List cards are the other comment engine.\n"),
("- Line 1 is the hook, under 150 characters (brand/rules.json), before \"See more\".\n",
 "- Line 1 is the hook, under 150 characters (brand/rules.json), before \"See more\".\n"
 "- Line 1 asks a question or carries a number (STUDY.md: a question in 27% of the top quarter vs 8% of the rest, a number 50% vs 31%). The whole version under about 300 characters (82% of the top quarter vs 28%): the card carries the detail. check.mjs warns on both.\n"),
("check until READY, 3 caption versions, show him, his yes, log it.",
 "check until READY, 3 caption versions, show him, his yes, then `npm run fb:pack -- facebook/posts/<folder>`: library/posts/<folder>/ is the folder\nhe posts from (card.png, v1 to v3, comment.txt, POST.md), and it logs USED.md and RESULTS.csv."),
("- The Facebook study (data/study-facebook.md, RESEARCH.md) feeds this playbook with counts, never guesses. Re-run it monthly or when Shadab asks.",
 "- The Facebook study (STUDY.md, data/study-facebook.md, RESEARCH.md) feeds this playbook with counts, never guesses. Re-run it monthly or when Shadab asks. Old rounds live in study/archive/, so every report counts every round."),
]
E['facebook/STUDY.md'] = [
("Known bug: a second pull of the same kind on the same day replaces the first raw file, so round 2's report keeps round 1's search only. Fix next: timestamped raw names.\n",
 "Fixed (mission 16): a pull now carries the time in its file name, and round 1 is kept in study/archive/round-1.json, so data/study-facebook.md counts both rounds.\n"),
("1. Every caption version: a question or a number in line 1, under about 300 characters. The card carries the detail. check.mjs warns over 500.\n",
 "1. Every caption version: a question or a number in line 1, under about 300 characters. The card carries the detail. check.mjs warns when line 1 has neither, and over 500.\n"),
("2. A new look to build next: the **list card** (\"50 Claude Code prompts\", \"100 free AI tools\"), only when the list really exists (law 24: the thing exists first).\n",
 "2. The **list card** is built (mission 16, PLAYBOOK 2): 3 to 6 numbered rows, the whole list on the card (law 24), never \"comment for the rest\". Demo render: library/looks/list-card.png.\n"),
]
E['facebook/README.md'] = [
("- `npm run fb:selftest` proves the judge still catches every rule. Run it after any edit to engine/.\n",
 "- `npm run fb:selftest` proves the judge still catches every rule. Run it after any edit to engine/.\n"
 "- `npm run fb:pack -- facebook/posts/<folder>` after his yes: library/posts/<folder>/ (card.png, v1 to v3 and comment.txt with U+2800 blank lines, POST.md) plus the USED.md and RESULTS.csv rows. It refuses anything the judge does not call READY.\n"),
("| PLAYBOOK.md | the rulebook: the funnel, angles and looks, the daily mix, group safety, captions, the look, learning |\n",
 "| PLAYBOOK.md | the rulebook: the funnel, angles and looks, the daily mix, group safety, captions, the look, learning |\n"
 "| STUDY.md | what wins in his topics, from 177 counted posts (Nov 8): short, a question or a number first, no link, list posts pull comments |\n"),
("| library/ | gold/ (the 100K card + the engine replica), references/ (the costume meme), posts/ (every approved piece) |",
 "| library/ | gold/ (the 100K card + the engine replica), references/ (the costume meme), posts/ (every approved piece, the folder he posts from), looks/ (one render per look), drafts/ |"),
("| engine/ | card.html (the x-card), render.mjs, check.mjs (the judge), new.mjs, selftest.mjs |",
 "| engine/ | card.html (x-card, fact-card, list-card), render.mjs, check.mjs (the judge), new.mjs, pack.mjs (the posting folder), selftest.mjs |"),
]
E['facebook/LEARNED.md'] = [
("## 2026-11-08 (15:06)",
 "## 2026-11-08 (17:48) · Post 1 approved to post now, keep building the lane\n"
 "- His words: \"make me one post to post on fb rn and keep working fixing and making the fb system more better\"\n"
 "- The rules: (1) Post 1 (posts/2026-11-08-claude-dont-ask-again) has his yes: packed in library/posts/, logged in USED.md and RESULTS.csv, his numbers due Nov 10. (2) Line 1 of every version carries a question or a number (v3 now opens with 1,122). (3) After a yes, `npm run fb:pack` makes the folder he posts from and logs it, nothing by hand. (4) The list card is a look. (5) Study pulls keep the time in the file name; old rounds live in study/archive/.\n"
 "- Enforced: engine/check.mjs (list-card rules, the line-1 warning), engine/pack.mjs, fb:selftest (36 cases), PLAYBOOK 2, 3, 5, 7, 8, /fb steps 1, 5, 9, scripts/fb-study.mjs.\n\n"
 "## 2026-11-08 (15:06)"),
]
E['.agent/workflows/fb.md'] = [
("`data/study-facebook.md` (what wins in those topics)",
 "`facebook/STUDY.md` and `data/study-facebook.md` (what wins in those topics)"),
("change words, never structure.",
 "change words, never structure. For a list-card copy the SHAPE of `facebook/posts/_look-list-card/card.json` (3 to 6 rows, the whole list on the card)."),
("9. On his yes: copy the image to `facebook/library/posts/<date>-<slug>.png`, add the USED.md row, and give him v1.txt, v2.txt, v3.txt and comment.txt (blank lines = U+2800) on his posting task. Add a RESULTS.csv row with the date, slug, look and angle (numbers empty).",
 "9. On his yes: `npm run fb:pack -- facebook/posts/<folder>`. It makes `facebook/library/posts/<folder>/` (card.png, v1.txt, v2.txt, v3.txt, comment.txt with blank lines = U+2800, POST.md) and adds the USED.md and RESULTS.csv rows (numbers empty). Give him those files on his posting task."),
]
out = {}
for f, eds in E.items():
    s = open(f, encoding='utf-8').read()
    for old, new in eds:
        c = s.count(old)
        if c != 1: print(f"ANCHOR {f}: found {c} times: {old[:70]!r}"); sys.exit(1)
        s = s.replace(old, new)
    out[f] = s
f = 'facebook/README.md'; s = out[f]; i = s.find('## Status, Nov 8')
if i < 0 or s.count('## Status, Nov 8') != 1: print('ANCHOR README status'); sys.exit(1)
out[f] = s[:i] + """## Status, Nov 8 (evening)

Lane built (mission 12), 3 caption versions and the study (mission 14), STUDY.md (177 posts), the list card, fb:pack and the
study archive (mission 16). Post 1 has his yes: library/posts/2026-11-08-claude-dont-ask-again/ is what he posts from, his numbers
are due Nov 10. Still held on his side: the gold PNG, the costume screenshot, his profile setup. Nothing is posted by an agent,
ever. He posts every piece by hand, one group at a time.
"""
for f, s in out.items(): open(f, 'w', encoding='utf-8').write(s)
print("EDIT 16: DOCS DONE")

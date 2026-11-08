---
description: Make one Facebook group piece for Shadab, groups first (AGENTS.md law 29)
---

# /fb: one group piece, the approved way

1. Read `facebook/README.md`, `facebook/PLAYBOOK.md`, `facebook/LEARNED.md` (newest first), the newest entries of `brand/LEARNED.md`, `brand/REJECTED.md`, `facebook/USED.md` and `instagram/USED.md`, `facebook/GROUPS.md` (his topics), `facebook/STUDY.md` and `data/study-facebook.md` (what wins in those topics) and the last 10 rows of `facebook/RESULTS.csv`. Open every image in `facebook/library/gold/` and `facebook/library/references/`.
2. Pick the slot (PLAYBOOK 3): which look is due today (1 x-card, 1 meme, 1 rotating), and an angle that is not the angle of the last piece. Contrarian only if none ran today and fewer than 3 ran this week.
3. Find the topic. newsjack and fact: a real source under 48 hours old (the company's own page, the news), written into facts.json with the date. humor, knowledge and experience can be evergreen. experience: ask Shadab the one question only he can answer and wait (law 2).
4. Pitch 3 ideas, one line each: the card or meme line, the look, the angle, which topics. **STOP: he picks 1.** (When the piece is due and he has seen the plan, build his pick or your recommended one and say it can be swapped.)
5. `npm run fb:new -- <slug> --look <look> --angle <angle>`. Fill post.json (motifs: every prop, joke, UI card and number; topics), facts.json (every number: value, claim, source, date; a joke number gets kind "joke" and a why) and card.json. For an x-card copy the SHAPE of `facebook/posts/_gold-card-4/card.json`: change words, never structure. For a list-card copy the SHAPE of `facebook/posts/_look-list-card/card.json` (3 to 6 rows, the whole list on the card). Real logos only (`npm run logos -- <name>`). Never generate a face, a logo or a screenshot (law 11).
6. `npm run fb:render -- facebook/posts/<folder>` then `npm run fb:check -- facebook/posts/<folder>`. Do every FIX exactly. Loop until READY. After 5 loops stop and show Shadab the FAIL lines.
7. Write 3 caption versions in `captions/v1.txt`, `v2.txt`, `v3.txt` (PLAYBOOK 5): each its own opening, its own middle, its own ending. No link in any version: a link goes in comment.txt (the first comment). Run check again.
8. Show Shadab out/card.png (or the meme), the 3 versions and the first comment. **STOP: only his yes makes it final.** He posts, one group at a time, at least 30 minutes apart, rotating the versions. You never post and never message anyone.
9. On his yes: `npm run fb:pack -- facebook/posts/<folder>`. It makes `facebook/library/posts/<folder>/` (card.png, v1.txt, v2.txt, v3.txt, comment.txt with blank lines = U+2800, POST.md) and adds the USED.md and RESULTS.csv rows (numbers empty). Give him those files on his posting task. 48 hours later his numbers go in those rows. Anything he says goes in `facebook/LEARNED.md` the same day: the date, his words, the rule, where it now lives.

# references/: the reference game (game 1)

Shadab (Nov 4): "reference is very important, do not forget them... I scroll LinkedIn or any platform and if I like
any style, any visuals, I will paste it. At the end of the month you will see lots of references and understand them,
learn from them how others post and what I like. Worlds will not always be there... you will make templates for
references too."

We play 2 games:
- **Game 1, references (the default):** see a reference, understand it, make Shadab's version of it. If he says yes,
  the version becomes a template every later post can use.
- **Game 2, worlds:** only when Shadab says. An approved template can become a world (`npm run ref -- world`).
  After months, both libraries are big: many templates, many worlds.

## The folders

```
references/inbox/            he pastes a screenshot or GIF here (or in chat). /ref files it. Never leave it here
references/<creator>/rNN.*   the saved originals (charlie/, ayan/, mine/, and one folder per new creator)
references/cards/rNN.md      one card per reference: what it is, why it works, and "My version" (the template in words)
references/INDEX.json        the list (written by npm run ref, never by hand). INDEX.md = the same list to read
references/templates/        "my version" templates: ref-rNN-<name>.html + skeleton + gold. TEMPLATES.json = the list
references/TASTE-LOG.md      every yes and no Shadab gave, with his words, newest at the bottom
references/reviews/YYYY-MM.md  the month-end review (/review). Its new rules go into brand/TASTE.md
references/REFERENCES.md     the first deep analysis (15 posts, Nov 3). Still true, read it for the DNA
references/comments/         the comment-image references (stickers), separate from this game
references/gold/             our own 12-repos demo, V1 to V4 (not a reference: kept for history)
```

## A reference's life

```
new  →  studied  →  made  →  approved  →  world
 /ref    card filled   my version   he said yes    only when he says
                       built        ("no" = the card stays as a lesson)
```

1. **/ref**: save it with his words (`npm run ref -- add`), LOOK at it properly, fill the card, `npm run ref -- studied`.
2. **/design** (on a post): the menu lists approved templates first, then studied references that fit the post.
3. **Make my version** (a strong-model job): `npm run ref -- make rNN <name>`, rebuild the html from the card's recipe,
   `npm run ref -- test`. It becomes one of the post's 3 variants.
4. **His verdict**: `npm run ref -- yes <id> "<his words>"` or `no`. Both go in TASTE-LOG.md.
5. **World** (only on his word): `npm run ref -- world <ref-id> <world-id>`, then /new-world from step 2.
6. **Month end**: /review.

## Never

- Never lose a reference. Every image he sends gets saved the same day, with his words.
- Never copy a reference's words, names or numbers. Take the shape. Fill it with his idea, topic, example and result.
- Never make a world without his word.

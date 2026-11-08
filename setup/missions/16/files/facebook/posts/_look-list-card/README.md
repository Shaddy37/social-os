# The list-card look (mission 16)

The study's comment engine (facebook/STUDY.md): Kanji Low AI's "50 automations" list post got 1,572 comments. This look is the honest
version: the whole list is on the card (law 24), 3 to 6 rows, a **bold** name then what to do. check.mjs enforces it.

Render: `npm run fb:render -- facebook/posts/_look-list-card` (and `--theme dark`). The renders live in facebook/library/looks/.
Copy the SHAPE of card.json for a new list card, never the words: these rows repeat post 1 (settings.local.json).

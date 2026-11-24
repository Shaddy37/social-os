# Carousel Engine Rules

- Single source of truth: `decks/<slug>/deck.json`. Never edit compiled HTML in `build/` by hand.
- Cover headline: 5 to 8 plain words, number-first, exactly one `[[accent phrase]]`.
- Inner slides: max 4 rows per slide, max 11 words per detail line.
- Slide 6 is always "The Honest Catch" (what to skip / where to start).
- Slide 7 is always the comment-trigger slide with a live resource URL in `DM-KIT.txt`.
- Zero em dashes, zero en dashes, zero filler hype words, zero italic typography.
- Always run `node scripts/build-slides.mjs` and `node scripts/render-all.mjs` before reporting done.

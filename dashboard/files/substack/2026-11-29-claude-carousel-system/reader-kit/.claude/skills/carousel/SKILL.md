---
name: carousel
description: Build a 7-slide carousel deck (HTML, PNG stills, LinkedIn PDF, optional MP4s, and DM kit) from a topic or workflow.
---

# /carousel Workflow

1. Ask the user for any missing input: topic, verified proof/links, trigger word, and live resource URL.
2. Create `decks/<YYYY-MM-DD>-<slug>/deck.json` following `decks/sample/deck.json`.
3. Verify every word constraint:
   - Cover headline <= 8 words with exactly one `[[accent phrase]]`
   - Row details <= 11 words each
   - Zero em dashes or AI hype clichés
4. Write `decks/<YYYY-MM-DD>-<slug>/DM-KIT.txt` with 2 natural human reply variants containing the live URL.
5. Run:
   - `node scripts/build-slides.mjs decks/<YYYY-MM-DD>-<slug>`
   - `node scripts/render-all.mjs decks/<YYYY-MM-DD>-<slug>`
6. Inspect the rendered stills in `decks/<YYYY-MM-DD>-<slug>/out/` and confirm zero text overflow or clipped edges.

---
description: Put every number you will use into facts.json, each with a source and a date.
---

# /facts: no source, no number

1. List every number you plan to use: on the graphic, in the caption, in X, in the comments.
2. For each one, add an entry to `posts/<folder>/facts.json`:

```json
{ "value": "260k (260,126)", "means": "NousResearch/hermes-agent GitHub stars", "source": "https://github.com/NousResearch/hermes-agent", "date": "2026-11-03" }
```

3. How to get each kind of number:
   - GitHub stars: open the repo page now, read the count. Write short + exact: `"260k (260,126)"`.
   - Prices: open the vendor's pricing page now. Never from memory.
   - Shadab's own numbers: only from `brand/PROOF.md` or his answer in brief.md. Source = `brand/PROOF.md` or `brief.md`.
   - Dates and sizes (03/11/2026, 1080x1920) still go in facts.
4. Numbers 0 to 12 are free. Everything else needs an entry.
5. Cannot verify a number? Ask Shadab or drop it. Never guess.
6. Next: /graphic (graphic days) or /caption.

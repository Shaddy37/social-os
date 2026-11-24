---
name: seo-guide
description: Research and compile a fact-checked, AI-citable SEO guide JSON plus verified facts ledger and JSON-LD validation.
---

# /seo-guide Workflow
1. Create `content/guides/<slug>.facts.json` first with primary URLs and today's ISO date for every stat, price, or limit.
2. Compile `content/guides/<slug>.json` with a 45-65 word `directAnswer`, concrete trade-offs, 5-10 valid internal links, and 6-12 real FAQs.
3. Run `node scripts/seo-gate.mjs content/guides/<slug>.json` and fix every reported issue until exit code 0.
4. Run `node scripts/seo-schema.mjs content/guides/<slug>.json` to verify clean JSON-LD output.

# SEO & AI-Search Content Engine: Starter Kit (Shadab Do AI)

Ship deep, fact-checked programmatic guide pages with unified JSON-LD `@graph` markup, an automated pre-deploy CI gate, and instant IndexNow notifications. Zero npm dependencies required (Node 20+).

## Files Included
- `scripts/seo-schema.mjs`: Generates safe, linked JSON-LD `@graph` (`Organization`, `Person`, `BreadcrumbList`, `Article`, `FAQPage`)
- `scripts/seo-gate.mjs`: Automated pre-deploy validator checking direct answer, depth, FAQs, internal links, fact-ledger freshness, and zero AI slop
- `scripts/indexnow-ping.mjs`: Batch IndexNow POST submission CLI
- `content/guides/sample-guide.json`: Full typed guide payload ready to copy
- `content/guides/sample-guide.facts.json`: Verified primary-source fact ledger
- `.claude/skills/seo-guide/SKILL.md`: Reusable Claude Code skill

## Quick Start (2 minutes)
1. Run the pre-deploy SEO gate on the included sample guide:
   ```bash
   node scripts/seo-gate.mjs content/guides/sample-guide.json
   ```
2. Generate and inspect the linked JSON-LD `@graph`:
   ```bash
   node scripts/seo-schema.mjs content/guides/sample-guide.json
   ```
3. After deploying to production, ping IndexNow:
   ```bash
   SITE_HOST=yourdomain.com INDEXNOW_KEY=your32charhexkey node scripts/indexnow-ping.mjs https://yourdomain.com/guides/sample-guide
   ```

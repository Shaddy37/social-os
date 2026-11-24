# Reverse-Engineer Visual Design: Starter Kit (Shadab Do AI)

Extract layout geometry into JSON, apply your own CSS brand tokens, render 2x Retina PNGs in real Chromium, and catch every overflow or overlap automatically.

## Files Included
- `design/tokens.css`: Your brand visual DNA (colors, fonts, radii, spacing)
- `specs/3-stack-setup.json`: Sample extracted layout geometry spec
- `templates/3-stack-setup/sample.html`: Standalone HTML graphic wired to `tokens.css` with `[data-slot]` and `[data-check-box]` QA attributes
- `scripts/render-and-qa.mjs`: Playwright 2x Retina renderer + automated DOM overflow/margin/collision auditor
- `scripts/repeat-guard.mjs`: Prevents reusing the same layout ID within your last 3 posts
- `prompts/extract-geometry.txt`: Exact Claude Vision prompt for Reference-to-JSON extraction

## Quick Start (3 minutes)
1. Run:
   ```bash
   npm init -y
   npm install playwright
   npx playwright install chromium
   ```
2. Render and run automated visual QA on the included sample:
   ```bash
   node scripts/render-and-qa.mjs templates/3-stack-setup/sample.html out/sample.png
   ```
3. Inspect `out/sample.png` and `out/sample-qa.json`.

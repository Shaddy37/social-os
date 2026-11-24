# Landing Page X-Ray & Build Spec Kit (Shadab Do AI)

Extract objective structural geometry, typography scale, section order, CTA density, and 390px mobile layout metrics from any public URL (or your own localhost build) into clean JSON using Playwright.

## Quick Start
1. Inspect `samples/sample-xray-spec.json` to see the exact output schema.
2. Install Playwright once and X-ray any URL (or your own `http://127.0.0.1:3000` preview):
   ```bash
   npm install playwright
   node scripts/xray-page.mjs https://example.com
   ```
3. Feed `output/xray-spec.json` into Claude Code with `prompts/teardown-to-build-spec.txt` to compile a 100% original `build-spec.md`.

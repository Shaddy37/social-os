# Anti-Slop Client Web Report Generator (Shadab Do AI)

Compile messy notes (`brief.json`) into a crisp, mobile-ready, passcode-locked single-file HTML executive page ready for Cloudflare Pages or Vercel. Zero npm dependencies (Node 18+).

## Quick Start (15 seconds)
1. Build the included sample Decision Memo with a passcode:
   ```bash
   node scripts/build-client-page.mjs samples/q4-migration-decision.json --passcode=client2026
   ```
2. Open `dist/index.html` in Chrome and enter `client2026` to open.
3. Deploy free to Cloudflare Pages:
   ```bash
   npx wrangler pages deploy dist --project-name=my-client-reports
   ```

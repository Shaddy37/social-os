# Zero-SaaS Content & Metrics Dashboard: Starter Kit (Shadab Do AI)

Track every post, platform, hook formula, visual format, and subscriber lift in one clean local tab for $0. Zero npm packages required (Node 18+).

## Quick Start (30 seconds)
1. Launch the local server:
   ```bash
   node server.mjs
   ```
2. Open `http://127.0.0.1:4310` in your browser.
3. Run the Sunday CLI retro report:
   ```bash
   node scripts/weekly-report.mjs
   ```

## Files Included
- `server.mjs`: 75-line zero-dependency Node HTTP server + atomic JSON persistence
- `public/index.html`: Single-file interactive dashboard (platform filters, KPI cards, hook win-rate bars, quick-add & inline 48h metric editor)
- `data/posts.json`: Sample dataset so you can test immediately
- `scripts/weekly-report.mjs`: Prints top hook patterns, top visual formats, and next-week bets
- `.claude/skills/log-post/SKILL.md`: Claude Code skill for hands-free logging

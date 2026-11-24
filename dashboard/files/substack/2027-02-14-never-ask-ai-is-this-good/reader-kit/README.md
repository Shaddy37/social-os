# Never Ask AI 'Is This Good?' : 3-Hat Hostile Review Kit (Shadab Do AI)

Run deterministic mechanical checks locally in 50ms, then unleash 3 isolated hostile critics (Security, UI/UX, Skeptical Buyer) before shipping.

## Quick Start
1. Test the local static scanner on the included intentional bug sample:
   ```bash
   node scripts/pre-ship-audit.mjs sample-app
   ```
2. Run it on your own project directory:
   ```bash
   node scripts/pre-ship-audit.mjs /path/to/your-repo
   ```
3. Paste `prompts/hat-1-appsec.txt`, `prompts/hat-2-ui-qa.txt`, and `prompts/hat-3-skeptic.txt` into fresh AI sessions (or read-only Claude Code subagents).

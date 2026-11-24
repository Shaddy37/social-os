# unslop-ui : The 1-Line Rules Repo & Static Slop Scanner (Shadab Do AI)

Fix generic AI-built websites in 10 minutes. Zero npm dependencies for the scanner (Node 18+).

## Quick Start
1. Test the static slop scanner on the included bad vs clean sample pages:
   ```bash
   node scripts/unslop-check.mjs sample-slop
   node scripts/unslop-check.mjs sample-clean
   ```
2. Open `sample-slop/index.html` and `sample-clean/index.html` side by side in Chrome.
3. Push `unslop-ui/` to your own public GitHub repo (or copy into your project) and end your next Claude prompt with:
   `Follow unslop-ui/RULES.md. Keep all real numbers and remove every AI design cliché.`

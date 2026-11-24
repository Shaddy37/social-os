# No $500 SaaS: 100% Offline CSV Leak Auditor & Local-Clone Kit (Shadab Do AI)

Audit 12 months of bank/card CSV statements completely offline on your laptop with zero npm packages and zero cloud uploads.

## Quick Start (15 seconds)
1. Test immediately on the included realistic sample statement:
   ```bash
   node scripts/audit-csv.mjs data/bank-sample.csv
   ```
2. Open `output/audit-report.html` in your browser and inspect `output/summary-redacted.md`.
3. Drop your own exported bank CSV into `private/` (gitignored!) and re-run:
   ```bash
   node scripts/audit-csv.mjs private/my-card-2026.csv
   ```

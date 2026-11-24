# 2026 Claude + Excel Playbook Starter Kit (Shadab Do AI)

Includes a live, formula-verified 2-tab SaaS Unit Economics `.xlsx` workbook, 10 tested one-prompt financial models, and a Python formula/error auditor (`openpyxl`).

## Quick Start
1. Open `samples/saas-unit-economics-model.xlsx` in Excel, Google Sheets, or LibreOffice Calc and edit any blue input cell on the `Assumptions` tab.
2. Run the automated formula auditor:
   ```bash
   python3 scripts/validate_workbook.py samples/saas-unit-economics-model.xlsx
   ```
3. Pick any of the 10 model prompts in `prompts/10-excel-models.md` to build your next workbook in Claude Code, Cowork, or Claude for Excel.

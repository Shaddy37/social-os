#!/usr/bin/env python3
"""Audit any .xlsx workbook for Excel errors (#REF!, #DIV/0!, #VALUE!, #NAME?, #N/A)
and suspicious hardcoded numbers in Total / Net / KPI rows."""
import sys, os
import openpyxl

EXCEL_ERRORS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}
TOTAL_KEYWORDS = ("total", "net profit", "gross profit", "year-1", "arr", "ltv", "ebitda", "sum")

def audit(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return 2

    wb_f = openpyxl.load_workbook(path, data_only=False)
    wb_v = openpyxl.load_workbook(path, data_only=True)

    formula_count = 0
    errors = []
    hardcoded_warnings = []

    for name in wb_f.sheetnames:
        ws_f = wb_f[name]
        ws_v = wb_v[name]
        for r in range(1, ws_f.max_row + 1):
            row_label = str(ws_f.cell(r, 1).value or "").strip().lower()
            is_total_row = any(k in row_label for k in TOTAL_KEYWORDS)
            for c in range(1, ws_f.max_column + 1):
                fv = ws_f.cell(r, c).value
                vv = ws_v.cell(r, c).value
                coord = f"{name}!{ws_f.cell(r, c).coordinate}"

                if isinstance(fv, str) and fv.startswith("="):
                    formula_count += 1
                    if vv is None:
                        errors.append(f"{coord}: formula has empty cached value (run LibreOffice recalc!)")
                if isinstance(vv, str) and any(e in vv for e in EXCEL_ERRORS):
                    errors.append(f"{coord}: Excel error {vv} (formula: {fv})")
                if isinstance(fv, str) and any(e in fv for e in EXCEL_ERRORS):
                    errors.append(f"{coord}: Error literal in cell: {fv}")
                if is_total_row and c >= 2 and isinstance(fv, (int, float)):
                    hardcoded_warnings.append(f"{coord}: numeric literal {fv} inside summary row '{ws_f.cell(r,1).value}' (expected formula)")

    print("=== EXCEL FORMULA & INTEGRITY AUDIT ===")
    print(f"Workbook : {path}")
    print(f"Sheets   : {', '.join(wb_f.sheetnames)}")
    print(f"Formulas : {formula_count} live Excel formulas verified")
    print(f"Errors   : {len(errors)}")
    print(f"Hardcoded Total/KPI warnings: {len(hardcoded_warnings)}")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in hardcoded_warnings:
        print(f"  [WARN]  {w}")

    if errors:
        print("\nSTATUS: FAIL - fix errors above before sending workbook.")
        return 1
    print("\nSTATUS: PASS (0 formula errors, live-calculated)")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/validate_workbook.py <workbook.xlsx>")
        sys.exit(2)
    sys.exit(audit(sys.argv[1]))

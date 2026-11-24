import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 05: one spreadsheet row per invoice PDF, every value really on the invoice.
# Usage: python3 check.py INVOICES_FOLDER INVOICES_CSV [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me the folder of invoice PDFs, then the CSV you made.')
src = need_dir(args[0], 'invoices'); out = args[1]
if not os.path.isfile(out): die(f'I could not find {out!r}')
r = Report('Job 05, invoice PDFs turned into a spreadsheet')
head, rows = read_dicts(out)
need = ['file', 'vendor', 'invoice_number', 'invoice_date', 'currency', 'total']
r.ok(head[:6] == need, 'columns are file, vendor, invoice_number, invoice_date, currency, total', f'columns are {head}', 'Use exactly these six columns, in this order.')
pdfs = {os.path.basename(p): p for p in files_in(src) if p.lower().endswith('.pdf')}
byf = {x.get('file'): x for x in rows}
r.ok(set(byf) == set(pdfs) and len(rows) == len(pdfs), f'exactly one row for each of the {len(pdfs)} PDFs', f'rows do not match the PDFs: missing {sorted(set(pdfs) - set(byf))[:3]}, unknown {sorted(set(byf) - set(pdfs))[:3]}', 'One row per PDF, with the exact file name in the file column.')
r.ok(all(ISO.match(x.get('invoice_date', '')) for x in rows), 'every invoice date is YYYY-MM-DD', 'some dates are not YYYY-MM-DD', 'Convert every date. 15.10.2026 and 09/11/2026 are day first on European and UK invoices.')
r.ok(all(re.match(r'^[A-Z]{3}$', x.get('currency', '')) for x in rows), 'every currency is a 3-letter code (USD, EUR, GBP)', 'some currencies are not 3-letter codes', 'Write GBP, not £.')
r.ok(all(re.match(r'^\d+(\.\d\d)$', x.get('total', '')) for x in rows), 'every total is a plain number with 2 decimals', 'some totals are not plain numbers like 1840.00', 'No currency signs or thousands separators in the total column.')
miss = []
for f, x in byf.items():
    if f not in pdfs: continue
    pages = pdf_pages(pdfs[f])
    if pages is None or not ''.join(pages).strip(): r.note(f'{f} has no readable text (probably a scan). Check its row by eye.'); continue
    t = norm(' '.join(pages)); nums = [money(m) for m in re.findall(r'[\d][\d.,]*\d', t)]
    if norm(x.get('invoice_number')) not in t: miss.append(f'{f}: invoice number {x.get("invoice_number")!r} is not on the invoice')
    if money(x.get('total')) not in nums: miss.append(f'{f}: total {x.get("total")} does not appear on the invoice')
    else:
        lines = [l for pg in pages for l in pg.splitlines()]
        tl = [l for l in lines if re.search(r'total|amount due|balance due|gesamt|montant|importe', l, re.I) and not re.search(r'sub-?total|previous|late fee|zwischensumme', l, re.I)]
        tn = [money(m) for l in tl for m in re.findall(r'[\d][\d.,]*\d', l)]
        if tl and money(x.get('total')) not in tn: miss.append(f'{f}: {x.get("total")} is on the invoice but not on a "Total" line (is it the subtotal, tax, an old balance or a fee?)')
    if norm(x.get('vendor'))[:12] not in t: miss.append(f'{f}: vendor {x.get("vendor")!r} is not on the invoice')
r.ok(not miss, 'every invoice number, vendor and total really appears on its PDF', f'{len(miss)} value(s) are not on the invoice: {miss[:3]}', 'Read the value from the PDF again. Do not round, and do not take the subtotal, tax, previous balance or late fee.')
if practice:
    k = {x['file']: x for x in kit_key('05')}
    wrong = [f'{f} {c}: got {byf[f].get(c)!r}, key {str(k[f][c]) if c != "total" else f"{k[f][c]:.2f}"!r}' for f in k if f in byf for c in need[1:] if (byf[f].get(c) or '') != (str(k[f][c]) if c != 'total' else f'{k[f][c]:.2f}')]
    r.ok(not wrong, 'practice: all 30 values match the answer key', f'practice: {len(wrong)} value(s) differ: {wrong[:3]}')
r.done()

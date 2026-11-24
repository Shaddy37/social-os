import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 09: one personalised PDF per row of a spreadsheet, every name spelled exactly right.
# Usage: python3 check.py ATTENDEES_CSV CERTIFICATES_FOLDER [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me the spreadsheet (CSV), then the folder of PDFs.')
if not os.path.isfile(args[0]): die(f'I could not find {args[0]!r}')
out = need_dir(args[1], 'certificates')
r = Report('Job 09, personalised certificates (mail merge) from a spreadsheet')
head, rows = read_dicts(args[0])
namecol = next((h for h in head if 'name' in h), head[0])
pdfs = {os.path.basename(p): p for p in files_in(out) if p.lower().endswith('.pdf')}
r.ok(len(pdfs) == len(rows), f'{len(rows)} rows, {len(pdfs)} PDFs', f'{len(rows)} rows but {len(pdfs)} PDFs', 'Make exactly one PDF per row.')
miss, wrongtxt, multi = [], [], []
import unicodedata as U
for x in rows:
    name = x[namecol]; fn = f'Certificate - {name}.pdf'
    hit = next((p for b, p in pdfs.items() if U.normalize('NFC', b) == U.normalize('NFC', fn)), None)
    if not hit: miss.append(fn); continue
    pages = pdf_pages(hit) or []
    if len(pages) != 1: multi.append(fn)
    body = U.normalize('NFC', ' '.join(pages))
    if U.normalize('NFC', name) not in body and norm(name) not in norm(body): wrongtxt.append(name)
    for h in head:
        if h != namecol and x[h] and norm(x[h]) not in norm(body) and h not in ('email',): wrongtxt.append(f'{name}: {h} {x[h]!r} missing')
r.ok(not miss, 'every file is named "Certificate - Full Name.pdf"', f'{len(miss)} file(s) missing or misnamed: {miss[:3]}', 'Name each file exactly: Certificate - José Álvarez.pdf')
r.ok(not wrongtxt, 'every certificate shows the right name (accents included) and every detail from its row', f'{len(wrongtxt)} problem(s): {wrongtxt[:3]}', 'Use a font that has accented letters (for example Noto Sans or DejaVu Sans) and copy every field from the row.')
r.ok(not multi, 'every certificate is exactly one page', f'{len(multi)} certificate(s) are not one page: {multi[:3]}', 'Shrink the text so it fits on a single page.')
if practice:
    tricky = ['Nguyễn Thị Lan', 'Elif Yılmaz', 'Søren Kierkegaard']
    r.ok(not any(t in ' '.join(wrongtxt) for t in tricky), 'practice: the tricky names (Nguyễn Thị Lan, Elif Yılmaz, Søren Kierkegaard) all came out right', 'practice: a tricky name came out wrong (usually a missing font, so letters vanish or become boxes)')
r.done()

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 06: one summary of a stack of PDFs where every quote is real and on the page it cites.
# Usage: python3 check.py PDF_FOLDER SUMMARY_MD [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me the PDF folder, then the summary file (summary.md).')
src = need_dir(args[0], 'PDF'); out = args[1]
if not os.path.isfile(out): die(f'I could not find {out!r}')
r = Report('Job 06, PDF stack summarised with page-cited quotes')
text = open(out, encoding='utf-8').read()
pdfs = {os.path.basename(p): p for p in files_in(src) if p.lower().endswith('.pdf')}
Q = re.compile(r'"([^"\n]{12,400})"\s*\(([^()\n]+?\.pdf),\s*p(?:age|\.)?\s*(\d+)\)', re.I)
quotes = Q.findall(text.replace('\u201c', '"').replace('\u201d', '"'))
r.ok(len(quotes) >= len(pdfs), f'{len(quotes)} quotes in the format "exact words" (file.pdf, p. N)', f'only {len(quotes)} quotes found in the right format for {len(pdfs)} PDFs', 'Every key point needs a quote written like: "exact words from the PDF" (report.pdf, p. 3)')
cache, bad, unknown = {}, [], []
for q, f, pg in quotes:
    f = f.strip()
    if f not in pdfs: unknown.append(f); continue
    pages = cache.setdefault(f, pdf_pages(pdfs[f]) or [])
    n = int(pg)
    if not (1 <= n <= len(pages)) or norm(q) not in norm(pages[n - 1]):
        where = [i + 1 for i, t in enumerate(pages) if norm(q) in norm(t)]
        bad.append(f'"{q[:60]}" is not on page {n} of {f}' + (f' (it is on page {where[0]})' if where else ' (not in the PDF at all)'))
r.ok(not unknown, 'every quote cites a PDF that is in the folder', f'quotes cite files that are not in the folder: {sorted(set(unknown))[:3]}', 'Use the exact file names.')
r.ok(not bad, 'every quote appears word for word on the page it cites', f'{len(bad)} quote(s) fail: {bad[:3]}', 'Copy quotes exactly from the PDF and cite the real page number. Never paraphrase inside quote marks.')
cited = {f.strip() for _, f, _ in quotes}
r.ok(cited >= set(pdfs), 'every PDF in the folder is cited at least once', f'never cited: {sorted(set(pdfs) - cited)}', 'Summarise every document, even the short or boring ones.')
r.ok(bool(re.search(r'^#+\s*(where they (agree|disagree)|across (all|the) documents|common themes|contradictions)', text, re.I | re.M)), 'there is a section comparing the documents with each other', 'no section comparing the documents', 'Add a section such as "Where they agree and disagree".')
if practice:
    r.ok(len(pdfs) == 3, 'practice: the 3 practice PDFs are present', 'practice: expected the 3 practice PDFs')
r.done()

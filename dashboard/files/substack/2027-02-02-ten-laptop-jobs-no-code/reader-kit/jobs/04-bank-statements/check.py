import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 04: every statement merged into one spending sheet that adds up to the cent.
# Usage: python3 check.py STATEMENTS_FOLDER SPENDING_CSV [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me the folder of statements, then the merged spending CSV.')
src = need_dir(args[0], 'statements'); out = args[1]
if not os.path.isfile(out): die(f'I could not find the spending file {out!r}')
r = Report('Job 04, bank and card statements merged and categorised')
head, rows = read_dicts(out)
need = ['date', 'description', 'amount', 'category', 'source_file']
r.ok(all(h in head for h in need), 'columns include date, description, amount, category, source_file', f'columns are {head}', 'Use these column names: date, description, amount, category, source_file.')
r.ok(all(ISO.match(x.get('date', '')) for x in rows), 'every date is YYYY-MM-DD', 'some dates are not YYYY-MM-DD', 'Convert every date. Watch out: US cards write month/day, UK and EU banks write day/month.')
r.ok(all(money(x.get('amount')) is not None and re.match(r'^-?\d+(\.\d{1,2})?$', x.get('amount', '')) for x in rows), 'every amount is a plain number like -12.50 (spending negative, money in positive)', 'some amounts are not plain numbers', 'Write -1234.56, not "1.234,56" or "£1,234.56". Spending is negative, income and refunds positive.')
r.ok(all(x.get('category') for x in rows), 'every row has a category', 'some rows have no category', 'Give every row one category from your list, or "Uncategorised".')
def detect(p):
    """Read a statement generically: find the header, the date column and the amount (or debit/credit) columns."""
    rows = read_csv(p); DATE = re.compile(r'^\s*(\d{1,4}[./-]\d{1,2}[./-]\d{1,4})\s*$')
    for i, h in enumerate(rows):
        low = [c.strip().lower() for c in h]
        amt = [j for j, c in enumerate(low) if re.search(r'amount|betrag|montant|importe|value|valor', c)]
        deb = [j for j, c in enumerate(low) if re.search(r'debit|soll|withdrawal|paid out', c)]
        cre = [j for j, c in enumerate(low) if re.search(r'credit|haben|deposit|paid in', c)]
        dcol = [j for j, c in enumerate(low) if re.search(r'date|datum|tag|fecha', c)]
        if dcol and (amt or (deb and cre)):
            data = [x for x in rows[i + 1:] if len(x) > dcol[0] and DATE.match(x[dcol[0]])]
            if amt: total = sum(money(x[amt[0]]) or 0 for x in data)
            else: total = sum((money(x[cre[0]]) or 0) - (money(x[deb[0]]) or 0) for x in data)
            return len(data), round(total, 2)
    return None
per = {}
for x in rows: s = os.path.basename(x.get('source_file', '')); per.setdefault(s, [0, 0.0]); per[s][0] += 1; per[s][1] += money(x.get('amount')) or 0
for p in files_in(src):
    if not p.lower().endswith('.csv'): r.note(f'{os.path.basename(p)} is not a CSV, so I cannot reconcile it automatically. Spot-check 5 rows by hand.'); continue
    b = os.path.basename(p); got = per.get(b, [0, 0.0]); d = detect(p)
    if not d: r.note(f'I could not read {b} automatically. Compare its row count and total by hand: the sheet has {got[0]} rows totalling {got[1]:.2f}.'); continue
    r.ok(got[0] == d[0], f'{b}: all {d[0]} transactions are in the sheet', f'{b}: the statement has {d[0]} transactions, the sheet has {got[0]}', 'Every transaction row must be copied once. Skip headers, opening balances and blank lines only.')
    r.ok(abs(got[1] - d[1]) < 0.005, f'{b}: the sheet adds up to {d[1]:.2f}, exactly the statement total', f'{b}: the sheet adds up to {got[1]:.2f} but the statement adds up to {d[1]:.2f}', 'Check the sign of every amount (debits negative) and how decimals were read (1.234,56 is one thousand two hundred...).')
summ = os.path.join(os.path.dirname(os.path.abspath(out)), 'summary.csv')
r.ok(os.path.isfile(summ), 'summary.csv has totals by month and category', 'no summary.csv next to the spending sheet', 'Write summary.csv: one row per month and category with the total.')
if practice:
    k = kit_key('04')
    r.ok(len(rows) == k['total_rows'], f'practice: {k["total_rows"]} transactions from 3 different statement formats', f'practice: expected {k["total_rows"]} rows, got {len(rows)}')
r.done()

import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 03: a clean contact list, one row per person.
# Usage: python3 check.py CLEAN_CSV [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if not args or not os.path.isfile(args[0]): die('give me the cleaned CSV file, for example contacts-clean.csv')
r = Report('Job 03, contact list cleaned and de-duplicated')
head, rows = read_dicts(args[0])
need = ['first_name', 'last_name', 'email', 'phone', 'country', 'signup_date']
r.ok(head[:6] == need, 'columns are exactly first_name, last_name, email, phone, country, signup_date', f'columns are {head}', 'Use exactly these six column names, in this order.')
g = lambda x, k: x.get(k, '')
em = [g(x, 'email') for x in rows]
bad_e = [e for e in em if not re.match(r'^[a-z0-9._%+\'-]+@[a-z0-9.-]+\.[a-z]{2,}$', e)]
r.ok(not bad_e, 'every email is lowercase and looks valid', f'{len(bad_e)} email(s) are not lowercase/valid, for example {bad_e[:2]}', 'Lowercase every email and trim spaces.')
from collections import Counter
d = [e for e, n in Counter(em).items() if n > 1]
r.ok(not d, f'no email appears twice ({len(rows)} people)', f'{len(d)} email(s) still appear more than once, for example {d[:2]}', 'Merge rows with the same email into one person, keeping the most complete details.')
bad_p = [g(x, 'phone') for x in rows if g(x, 'phone') and not re.match(r'^\+[1-9]\d{6,14}$', g(x, 'phone'))]
r.ok(not bad_p, 'every phone is in international format (+ country code, digits only)', f'{len(bad_p)} phone(s) are not in +44... format, for example {bad_p[:2]}', 'Write phones like +447700900123: plus sign, country code, no spaces, no brackets, no leading 00.')
bad_c = [g(x, 'country') for x in rows if not re.match(r'^[A-Z]{2}$', g(x, 'country'))]
r.ok(not bad_c, 'every country is a two-letter uppercase code', f'{len(bad_c)} country value(s) are wrong: {bad_c[:3]}', 'Use ISO two-letter codes in capitals: GB, DE, BR.')
bad_d = [g(x, 'signup_date') for x in rows if not ISO.match(g(x, 'signup_date'))]
r.ok(not bad_d, 'every date is YYYY-MM-DD', f'{len(bad_d)} date(s) are not YYYY-MM-DD: {bad_d[:3]}', 'Convert every date to YYYY-MM-DD. Ask me if a date like 03/04/2025 could mean two things.')
bad_n = [f'{g(x, "first_name")} {g(x, "last_name")}' for x in rows if not g(x, 'first_name') or not g(x, 'last_name') or g(x, 'first_name').isupper() or ',' in g(x, 'first_name') + g(x, 'last_name') or g(x, 'first_name') != g(x, 'first_name').strip()]
r.ok(not bad_n, 'every name is split into first and last, in normal capitals, no stray commas or spaces', f'{len(bad_n)} name(s) look wrong: {bad_n[:3]}', 'Turn "SMITH, Noah" into first_name Noah, last_name Smith. Keep accents and apostrophes (Müller, O\'Brien).')
log = os.path.join(os.path.dirname(os.path.abspath(args[0])), 'merge-log.csv')
r.ok(os.path.isfile(log), 'merge-log.csv lists which original rows were merged', 'no merge-log.csv next to the clean file', 'Write merge-log.csv with the original rows that were combined, so you can undo any merge.')
if practice:
    k = kit_key('03'); want = {p['email']: p for p in k['people']}
    r.ok(len(rows) == len(want), f'practice: {len(want)} people from {k["raw_rows"]} messy rows', f'practice: expected {len(want)} people, got {len(rows)}')
    wrong = [f'{x["email"]}: {f}' for x in rows if x.get('email') in want for f in need if x.get(f) != want[x['email']][f]]
    r.ok(not wrong, 'practice: every field matches the answer key exactly (accents included)', f'practice: {len(wrong)} field(s) differ from the key, for example {wrong[:3]}')
r.done()

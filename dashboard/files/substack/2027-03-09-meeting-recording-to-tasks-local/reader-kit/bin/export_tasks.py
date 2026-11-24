#!/usr/bin/env python3
"""Turn the Action items in meeting-notes.md into tasks.csv you can import into ClickUp, Asana, Trello, Notion or a spreadsheet.
Usage: python3 bin/export_tasks.py meeting-notes.md --meeting-date 2027-02-22 [--out tasks.csv]
Weekday names, today, tomorrow and ISO dates become real dates (the next such day after the meeting). Anything else stays blank and is kept in the description."""
import csv, datetime as dt, re, sys, pathlib
DAYS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
def resolve(due, base):
    d = due.lower().strip()
    if d in ('none said', 'none', 'not said', ''): return ''
    m = re.search(r'\b(\d{4}-\d{2}-\d{2})\b', d)
    if m: return m.group(1)
    if 'tomorrow' in d: return (base + dt.timedelta(days=1)).isoformat()
    if 'today' in d: return base.isoformat()
    for i, name in enumerate(DAYS):
        if re.search(r'\b' + name + r'\b', d):
            ahead = (i - base.weekday()) % 7 or 7
            if 'next ' + name in d: ahead += 7 if ahead < 7 else 0
            return (base + dt.timedelta(days=ahead)).isoformat()
    return ''
def main():
    args = sys.argv[1:]
    if not args or '--meeting-date' not in args: print(__doc__); sys.exit(2)
    notes = pathlib.Path(args[0]).read_text(encoding='utf-8'); base = dt.date.fromisoformat(args[args.index('--meeting-date') + 1])
    out = pathlib.Path(args[args.index('--out') + 1]) if '--out' in args else pathlib.Path(args[0]).with_name('tasks.csv')
    m = re.search(r'^#+\s*action items?[^\n]*\n(.*?)(?=^#+\s|\Z)', notes, re.I | re.M | re.S)
    rows = []
    for line in (m.group(1) if m else '').splitlines():
        a = re.match(r'^\s*[-*]\s*(?:\[[ xX]\]\s*)?(?P<owner>[^:]+):\s*(?P<task>.+?)\s*\(due:\s*(?P<due>[^)]+)\)\s*\[(?P<t>[\d:]+)\]\s*["\u201c](?P<q>[^"\u201d]+)["\u201d]', line)
        if not a: continue
        owner = '' if a['owner'].strip().upper() == 'UNASSIGNED' else a['owner'].strip()
        rows.append({'Task Name': a['task'].strip(), 'Assignee': owner, 'Due Date': resolve(a['due'], base),
                     'Description': f"Said at [{a['t']}] in the {base.isoformat()} meeting: \"{a['q']}\". Due as said: {a['due'].strip()}."})
    with out.open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=['Task Name', 'Assignee', 'Due Date', 'Description']); w.writeheader(); w.writerows(rows)
    print(f'Wrote {len(rows)} task(s) to {out}')
if __name__ == '__main__': main()

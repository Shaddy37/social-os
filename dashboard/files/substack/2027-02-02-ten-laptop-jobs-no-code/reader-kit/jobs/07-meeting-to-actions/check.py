import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_lib"))
from common import *
# Job 07: decisions and action items from a transcript, each tied to a real quote.
# Usage: python3 check.py TRANSCRIPT_TXT NOTES_MD [--practice]
args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
if len(args) < 2: die('give me the transcript, then the notes file you made.')
tr, out = args[0], args[1]
for p in (tr, out):
    if not os.path.isfile(p): die(f'I could not find {p!r}')
r = Report('Job 07, meeting transcript turned into decisions and action items')
T = norm(open(tr, encoding='utf-8').read()); N = open(out, encoding='utf-8').read().replace('\u201c', '"').replace('\u201d', '"')
speakers = set(re.findall(r'^\[[\d:]+\]\s*([^:]+):', open(tr, encoding='utf-8').read(), re.M)) or set(re.findall(r'^([A-Z][\w\'-]+(?: [A-Z][\w\'-]+)?):', open(tr, encoding='utf-8').read(), re.M))
def section(name):
    m = re.search(r'^#+\s*(?:' + name + r')[^\n]*\n(.*?)(?=^#+\s|\Z)', N, re.I | re.M | re.S); return m.group(1) if m else None
dec, act, opn = section('decisions?'), section('action items?'), section('open questions?|not decided|parked')
r.ok(dec is not None and act is not None and opn is not None, 'the notes have Decisions, Action items and Open questions sections', 'missing a section (need Decisions, Action items, Open questions)', 'Use exactly these three headings.')
A = re.compile(r'^\s*[-*]\s*\[ \]\s*([^:]+):\s*(.+?)\s*\(due:\s*([^)]+)\)\s*\|\s*"([^"]+)"', re.M)
acts = A.findall(act or '')
r.ok(len(acts) >= 1 and len(acts) == len(re.findall(r'^\s*[-*]\s*\[ \]', act or '', re.M)), f'{len(acts)} action items, all in the format - [ ] Owner: task (due: when) | "quote"', 'some action items are not in the format - [ ] Owner: task (due: when) | "quote"', 'Write each action item as: - [ ] Mei Chen: send pricing copy to Lucas (due: Friday) | "I\'ll send the copy to Lucas by Friday."')
badq = [q for *_, q in acts if norm(q) not in T]
r.ok(not badq, 'every action item quotes the transcript word for word', f'{len(badq)} quote(s) are not in the transcript: {badq[:2]}', 'Quote the exact line where the person agreed to do it.')
bado = [o for o, *_ in acts if o.strip() not in speakers]
r.ok(not bado, 'every owner is a real person from the meeting', f'owners not in the meeting: {sorted(set(bado))}', 'Use the full names as they appear in the transcript. If nobody owns it, put it under Open questions.')
dq = re.findall(r'"([^"]+)"', dec or '')
r.ok(dq and all(norm(q) in T for q in dq), 'every decision quotes the line where it was decided', 'decisions need a quote from the transcript', 'Add the exact words where the decision was made.')
if practice:
    k = kit_key('07'); from collections import Counter
    c = Counter(o.strip() for o, *_ in acts)
    r.ok(len(acts) >= k['actions_min'], f'practice: found at least {k["actions_min"]} action items', f'practice: expected at least {k["actions_min"]} action items, found {len(acts)}')
    r.ok(all(any(w.lower() in (dec or '').lower() for w in [d]) for d in k['decisions']), 'practice: both decisions (December 8 launch, three plans) are listed', 'practice: a decision is missing (the December 8 launch date or three plans, no lifetime deal)')
    r.ok(k['not_decided'].split()[0] in (opn or '').lower() and k['not_decided'] not in (dec or '').lower(), 'practice: the part-time support hire is an open question, not a decision', 'practice: the part-time support hire was not decided in the meeting, it belongs under Open questions')
r.done()

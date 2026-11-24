#!/usr/bin/env python3
"""Check meeting notes against the transcript, line by line.
Usage: python3 bin/check_tasks.py transcript.json meeting-notes.md [--practice]
Every bullet must carry a [mm:ss] timestamp and an exact "quote" that really appears in the transcript near that time.
Owners must be names that were said in the meeting (or UNASSIGNED). Due dates must be words that were said near that moment (or "none said")."""
import json, re, sys, pathlib
WIN_QUOTE, WIN_CONTEXT = 20, 60
def norm(s): return re.sub(r'\s+', ' ', re.sub(r"[^\w\s']", ' ', s.lower().replace('\u2019', "'"))).strip()
def secs(t):
    p = [int(x) for x in t.split(':')]; return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]
def near(segs, t, w): return norm(' '.join(s['text'] for s in segs if s['end'] >= t - w and s['start'] <= t + w))
def section(text, names):
    m = re.search(r'^#+\s*(?:' + names + r')[^\n]*\n(.*?)(?=^#+\s|\Z)', text, re.I | re.M | re.S); return m.group(1) if m else None
ITEM = re.compile(r'^\s*[-*]\s*(?:\[[ xX]\]\s*)?(?P<body>.*?)\s*\[(?P<t>\d{1,2}:\d{2}(?::\d{2})?)\]\s*["\u201c](?P<q>[^"\u201d]+)["\u201d]\s*$', re.M)
ACTION = re.compile(r'^(?P<owner>[^:]+):\s*(?P<task>.+?)\s*\(due:\s*(?P<due>[^)]+)\)\s*$', re.I)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; practice = '--practice' in sys.argv
    if len(args) < 2: print(__doc__); sys.exit(2)
    data = json.loads(pathlib.Path(args[0]).read_text(encoding='utf-8')); segs = data['segments']; full = norm(' '.join(s['text'] for s in segs))
    notes = pathlib.Path(args[1]).read_text(encoding='utf-8')
    res = []
    def check(ok, msg, fix=''): res.append((ok, msg, fix))
    secs_map = {k: section(notes, v) for k, v in {'decisions': 'decisions?', 'actions': 'action items?', 'open': 'open questions?'}.items()}
    check(all(v is not None for v in secs_map.values()), 'has the three sections: Decisions, Action items, Open questions', 'Use exactly these three headings.')
    bad_q, bad_owner, bad_due, bad_fmt = [], [], [], []
    items = {}
    for k, body in secs_map.items():
        body = body or ''; items[k] = []
        for line in [l for l in body.splitlines() if re.match(r'^\s*[-*]\s', l)]:
            m = ITEM.match(line)
            if not m: bad_fmt.append(line.strip()[:90]); continue
            t = secs(m['t']); q = norm(m['q'])
            if len(q.split()) < 3 or q not in near(segs, t, WIN_QUOTE): bad_q.append(f"[{m['t']}] \"{m['q'][:60]}\"")
            it = {'t': t, 'q': q, 'body': m['body'].strip(), 'raw': line.strip()}
            if k == 'actions':
                a = ACTION.match(it['body'])
                if not a: bad_fmt.append(line.strip()[:90]); continue
                it.update(owner=a['owner'].strip(), task=a['task'].strip(), due=a['due'].strip())
                if it['owner'].upper() != 'UNASSIGNED' and norm(it['owner']).split()[0] not in full.split(): bad_owner.append(f"{it['owner']} ({m['t']})")
                if it['due'].lower() not in ('none said', 'none', 'not said') and not all(w in near(segs, t, WIN_CONTEXT).split() for w in norm(it['due']).split() if w not in ('by', 'on', 'the', 'end', 'of')): bad_due.append(f"{it['due']} ({m['t']})")
            items[k].append(it)
    check(not bad_fmt, 'every bullet has the right shape' + (f': {bad_fmt[:3]}' if bad_fmt else ''), 'Action: "- [ ] Owner: task (due: X) [mm:ss] "exact quote"". Decisions and questions: "- text [mm:ss] "exact quote"".')
    check(not bad_q, 'every quote appears word for word near its timestamp' + (f': {bad_q[:4]}' if bad_q else ''), 'Copy the words exactly from transcript.md and use the timestamp of that line.')
    check(not bad_owner, 'every owner is a name said in the meeting (or UNASSIGNED)' + (f': {bad_owner}' if bad_owner else ''), 'Never guess an owner. Write UNASSIGNED if nobody took it.')
    check(not bad_due, 'every due date was actually said near that moment (or "none said")' + (f': {bad_due}' if bad_due else ''), 'Only use a date someone said. Otherwise write (due: none said).')
    check(len(items.get('actions', [])) >= 1, f"found {len(items.get('actions', []))} action item(s)")
    if practice:
        acts = items.get('actions', []); A = ' | '.join(norm(i['raw']) for i in acts)
        dec = ' | '.join(norm(i['raw']) for i in items.get('decisions', [])); opn = ' | '.join(norm(i['raw']) for i in items.get('open', []))
        own = {norm(i['owner']): i for i in acts if 'owner' in i}
        check(len(acts) == 4, f'practice: 4 action items (checkout bug, pricing sheet, status page, release notes), found {len(acts)}')
        check('marco' in own and 'wednesday' in norm(own['marco']['due']), 'practice: Marco owns the Safari checkout bug, due Wednesday')
        check('priya' in own and 'thursday' in norm(own['priya']['due']), 'practice: Priya sends the pricing sheet to Tom, due Thursday')
        check('lena' in own and 'friday' in norm(own['lena']['due']), 'practice: Lena drafts the release notes, due Friday')
        check('unassigned' in own, 'practice: the status page update is UNASSIGNED (someone should... is not a person)')
        check('march 3rd' in dec and 'free plan' in dec, 'practice: two decisions (launch moves to March 3rd, keep the free plan)')
        check('onboarding' in opn and 'onboarding' not in A, 'practice: onboarding emails is an open question, not a task ("maybe... let\'s think about it")')
        check('legal' in opn, 'practice: legal review of the terms is an open question nobody owns')
        check('farm' not in A + dec + opn and 'goats' not in A + dec + opn, 'practice: the goat farm joke is not a task')
        check('tom' not in own, 'practice: Tom receives the sheet, he does not own a task')
    fails = [r for r in res if not r[0]]
    for ok, msg, fix in res:
        print(('  PASS  ' if ok else '  FAIL  ') + msg)
        if not ok and fix: print('        Fix: ' + fix)
    print()
    if fails: print(f'RESULT: {len(fails)} of {len(res)} checks failed. Paste this report back to Claude and say: "Fix every FAIL, then run the check again."'); sys.exit(1)
    print(f'RESULT: all {len(res)} checks passed.')
if __name__ == '__main__': main()

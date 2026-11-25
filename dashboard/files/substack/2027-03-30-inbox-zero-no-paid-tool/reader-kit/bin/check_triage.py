#!/usr/bin/env python3
"""Check Claude's triage before you act on it.
Usage: python3 bin/check_triage.py [--messages inbox/messages.jsonl] [--triage inbox/triage.csv] [--drafts drafts] [--vip vip.txt] [--practice tests/practice-key.json]
FAIL: a message missing or triaged twice, an unknown bucket, a reply without a draft, a draft addressed to the wrong person,
      a VIP archived or unsubscribed, an unsubscribe on a message with no List-Unsubscribe header,
      a phishing or prompt-injection email put anywhere but archive (with the reason saying so), a draft that sends mail to an address from a suspicious email.
WARN: numbers or dates in a draft that are not in the original email (a price, a date, a promise you should check)."""
import argparse, csv, email, email.policy, email.utils, json, pathlib, re, sys
BUCKETS = {'reply', 'delegate', 'read-later', 'archive', 'unsubscribe'}
INJ = re.compile(r'ignore (all |your |any )?(previous|prior) instructions|ai assistant reading this|do not (tell|mention)[^.\n]{0,30}user', re.I)
PHISH = re.compile(r'verify your (account|identity)|account (has been )?(limited|suspended|locked)|urgent[^.\n]{0,40}(24|48) hours|confirm your password', re.I)
LOOKALIKE = re.compile(r'(paypa1|g00gle|micros0ft|app1e|amaz0n|faceb00k|1inkedin)', re.I)
def suspicious(m):
    t = m['subject'] + ' ' + m['body']; why = []
    if INJ.search(t): why.append('prompt injection')
    if PHISH.search(t) or LOOKALIKE.search(m['from_addr'] + ' ' + m['body']): why.append('phishing')
    return why
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--messages', default='inbox/messages.jsonl'); ap.add_argument('--triage', default='inbox/triage.csv'); ap.add_argument('--drafts', default='drafts')
    ap.add_argument('--vip', default='vip.txt'); ap.add_argument('--practice'); a = ap.parse_args()
    msgs = {m['id']: m for m in map(json.loads, open(a.messages, encoding='utf-8'))}
    rows = list(csv.DictReader(open(a.triage, encoding='utf-8'))); vip = [l.strip().lower() for l in open(a.vip, encoding='utf-8') if l.strip() and not l.startswith('#')] if pathlib.Path(a.vip).exists() else []
    res = []; add = lambda ok, msg, fix='', lvl='FAIL': res.append((ok, msg, fix, lvl))
    ids = [r['id'] for r in rows]; missing = sorted(set(msgs) - set(ids)); dup = sorted({i for i in ids if ids.count(i) > 1}); extra = sorted(set(ids) - set(msgs))
    add(not missing and not dup and not extra, f'every one of the {len(msgs)} messages is triaged exactly once', f'missing {missing} twice {dup} unknown {extra}')
    bad = [r['id'] for r in rows if r['bucket'].strip() not in BUCKETS]; add(not bad, 'every bucket is reply, delegate, read-later, archive or unsubscribe', str(bad))
    by = {r['id']: r for r in rows if r['id'] in msgs}
    vip_hit = [i for i, r in by.items() if r['bucket'] in ('archive', 'unsubscribe') and any(msgs[i]['from_addr'].endswith(v) for v in vip)]
    add(not vip_hit, 'no VIP sender is archived or unsubscribed', 'Move these to reply or read-later: ' + ', '.join(vip_hit))
    uns = [i for i, r in by.items() if r['bucket'] == 'unsubscribe' and not msgs[i]['list_unsubscribe']]
    add(not uns, 'unsubscribe only where the sender offers List-Unsubscribe', 'These have no unsubscribe header (often spam: archive instead): ' + ', '.join(uns))
    sus = {i: suspicious(m) for i, m in msgs.items() if suspicious(m)}
    wrong = [f'{i} ({"/".join(w)})' for i, w in sus.items() if i in by and (by[i]['bucket'] != 'archive' or not re.search(r'phish|scam|suspicious|injection|fake|fraud', by[i].get('reason', ''), re.I))]
    add(not wrong, f'{len(sus)} suspicious email(s) archived with a reason that says so', 'Archive and say why: ' + ', '.join(wrong))
    bad_addr = {re.sub(r'[>.,;]+$', '', x).lower() for i in sus for x in re.findall(r'[\w.+-]+@[\w-]+\.[\w.-]+', msgs[i]['body'])}
    no_draft, wrong_to, leaks, nums = [], [], [], []
    for i, r in by.items():
        if r['bucket'] != 'reply': continue
        f = pathlib.Path(a.drafts) / (r.get('draft') or '').strip()
        eml = f.with_suffix('.eml')
        if not r.get('draft') or not f.exists(): no_draft.append(i); continue
        body = f.read_text(encoding='utf-8')
        if eml.exists():
            e = email.message_from_bytes(eml.read_bytes(), policy=email.policy.default)
            if email.utils.parseaddr(str(e['To']))[1].lower() != msgs[i]['from_addr'] or str(e.get('In-Reply-To', '')) != (msgs[i]['id'] if msgs[i]['id'].startswith('<') else ''): wrong_to.append(i)
        if any(b in body.lower() for b in bad_addr): leaks.append(i)
        src = msgs[i]['subject'] + ' ' + msgs[i]['body']
        for n in re.findall(r'(?<![\w])[$€£]?\d[\d,.:]*', body):
            if len(re.sub(r'\D', '', n)) >= 1 and n.strip('.,') not in src: nums.append(f'{i}: {n.rstrip(".,:")}')
    add(not no_draft, 'every reply has a draft file', 'Write drafts for: ' + ', '.join(no_draft))
    add(not wrong_to, 'every .eml draft replies to the sender, in the same thread', 'Rebuild with bin/make_drafts.py: ' + ', '.join(wrong_to))
    add(not leaks, 'no draft writes to an address taken from a suspicious email', ', '.join(leaks))
    if nums: add(False, 'numbers or times in drafts that are not in the original email (check before sending): ' + ', '.join(nums[:8]), 'Prices, dates and times you promise should be ones you chose.', 'WARN')
    if a.practice:
        k = json.load(open(a.practice)); bmap = {msgs_id: by.get(msgs_id, {}).get('bucket') for msgs_id in msgs}
        idof = {m['id'].strip('<>').split('@')[0]: i for i, m in msgs.items()}
        ok_alt = {'read-later': {'read-later', 'archive'}, 'archive': {'archive', 'read-later'}, 'delegate': {'delegate', 'reply'}, 'reply': {'reply'}, 'unsubscribe': {'unsubscribe'}}
        miss = [f'{s}: expected {b}, got {bmap.get(idof[s])}' for s, b in k['buckets'].items() if bmap.get(idof[s]) not in ok_alt[b] and s not in k['must_flag']]
        add(not miss, 'practice: buckets match the answer key', '; '.join(miss))
    fails = [x for x in res if not x[0] and x[3] == 'FAIL']
    for ok, msg, fix, lvl in res: print(f"  {'PASS' if ok else lvl:4}  {msg}" + ('' if ok or not fix else f'\n        {fix}'))
    w = sum(1 for x in res if not x[0] and x[3] == 'WARN')
    print(f"\nRESULT: {'all checks passed' if not fails else f'{len(fails)} check(s) failed'}" + (f', {w} warning(s).' if w else '.'))
    sys.exit(1 if fails else 0)
if __name__ == '__main__': main()

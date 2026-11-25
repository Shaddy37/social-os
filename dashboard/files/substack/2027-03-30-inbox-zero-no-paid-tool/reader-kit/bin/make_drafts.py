#!/usr/bin/env python3
"""Turn drafts/<n>.txt (body only, written by Claude) into proper reply files drafts/<n>.eml with the right To, Subject, In-Reply-To and References.
Usage: python3 bin/make_drafts.py [--messages inbox/messages.jsonl] [--triage inbox/triage.csv] [--drafts drafts] [--from "You <you@example.com>"]
The triage.csv draft column names the .txt file. Nothing is sent. Open the .eml files in your mail app, or upload them as drafts with bin/upload_drafts.py."""
import argparse, csv, email.utils, json, pathlib, sys
from email.message import EmailMessage
def build(orig, body, sender):
    e = EmailMessage(); e['From'] = sender; e['To'] = orig['from'] or orig['from_addr']
    s = orig['subject'] or ''; e['Subject'] = s if s.lower().startswith('re:') else 'Re: ' + s
    if orig['id'].startswith('<'): e['In-Reply-To'] = orig['id']; e['References'] = orig['id']
    e['Date'] = email.utils.formatdate(localtime=True); e['X-Drafted-By'] = 'inbox-zero kit, not sent'; e.set_content(body.strip() + '\n'); return e
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--messages', default='inbox/messages.jsonl'); ap.add_argument('--triage', default='inbox/triage.csv'); ap.add_argument('--drafts', default='drafts'); ap.add_argument('--from', dest='sender', default='me')
    a = ap.parse_args(); msgs = {m['id']: m for m in map(json.loads, open(a.messages, encoding='utf-8'))}; d = pathlib.Path(a.drafts); n = 0
    for row in csv.DictReader(open(a.triage, encoding='utf-8')):
        if row['bucket'].strip() != 'reply' or not row.get('draft'): continue
        txt = d / row['draft'].strip()
        if not txt.exists(): print(f'missing {txt}'); continue
        e = build(msgs[row['id']], txt.read_text(encoding='utf-8'), a.sender); txt.with_suffix('.eml').write_bytes(bytes(e)); n += 1
    print(f'Built {n} reply drafts in {d}/ (.eml). Nothing was sent.')
if __name__ == '__main__': main()

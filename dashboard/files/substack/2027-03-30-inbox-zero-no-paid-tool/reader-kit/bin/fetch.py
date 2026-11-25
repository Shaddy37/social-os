#!/usr/bin/env python3
"""Read your inbox WITHOUT changing it, into inbox/messages.jsonl.
  From an export:   python3 bin/fetch.py --mbox ~/Downloads/Inbox.mbox
  Over IMAP:        python3 bin/fetch.py --imap imap.gmail.com --user you@gmail.com [--folder INBOX] [--days 7] [--max 200]
IMAP opens the folder read-only and fetches with BODY.PEEK, so nothing is marked as read, moved or deleted.
Password: the IMAP_PASSWORD environment variable, or you are asked for it. Gmail, iCloud and Fastmail need an app password."""
import argparse, datetime, email, email.policy, email.utils, getpass, html, imaplib, json, mailbox, os, pathlib, re, sys
def text_of(msg):
    if msg.is_multipart():
        parts = [p for p in msg.walk() if p.get_content_maintype() == 'text' and not p.get_filename()]
        plain = [p for p in parts if p.get_content_subtype() == 'plain']; part = (plain or parts or [None])[0]
    else: part = msg
    if part is None: return ''
    try: t = part.get_content()
    except Exception: t = (part.get_payload(decode=True) or b'').decode('utf-8', 'replace')
    if part.get_content_subtype() == 'html': t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)))
    return re.sub(r'[ \t]+', ' ', re.sub(r'\n{3,}', '\n\n', t)).strip()
def record(msg, uid=None):
    name, addr = email.utils.parseaddr(str(msg.get('From', '')))
    return {'id': str(msg.get('Message-ID', '') or f'uid-{uid}').strip(), 'uid': uid, 'from': str(msg.get('From', '')), 'from_addr': addr.lower(), 'from_name': name,
            'to': str(msg.get('To', '')), 'subject': str(msg.get('Subject', '')), 'date': str(msg.get('Date', '')), 'list_unsubscribe': str(msg.get('List-Unsubscribe', '') or ''),
            'body': text_of(msg)[:3000]}
def from_mbox(path, limit):
    box = mailbox.mbox(path, factory=lambda f: email.message_from_binary_file(f, policy=email.policy.default))
    return [record(m) for i, m in zip(range(limit), box)]
def from_imap(host, user, password, folder, days, limit, conn=None):
    c = conn or imaplib.IMAP4_SSL(host); c.login(user, password)
    typ, _ = c.select(f'"{folder}"', readonly=True)
    if typ != 'OK': sys.exit(f'Could not open {folder} read-only')
    since = (datetime.date.today() - datetime.timedelta(days=days)).strftime('%d-%b-%Y')
    typ, data = c.uid('SEARCH', None, 'SINCE', since); uids = (data[0] or b'').split()[-limit:]
    out = []
    for u in uids:
        typ, d = c.uid('FETCH', u, '(BODY.PEEK[])')
        raw = next((x[1] for x in d if isinstance(x, tuple)), None)
        if raw: out.append(record(email.message_from_bytes(raw, policy=email.policy.default), u.decode()))
    c.logout(); return out
def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True); g.add_argument('--mbox'); g.add_argument('--imap')
    ap.add_argument('--user'); ap.add_argument('--folder', default='INBOX'); ap.add_argument('--days', type=int, default=7); ap.add_argument('--max', type=int, default=200); ap.add_argument('--out', default='inbox/messages.jsonl')
    a = ap.parse_args()
    if a.mbox: rows = from_mbox(a.mbox, a.max)
    else:
        if not a.user: sys.exit('--user is required with --imap')
        rows = from_imap(a.imap, a.user, os.environ.get('IMAP_PASSWORD') or getpass.getpass('IMAP app password: '), a.folder, a.days, a.max)
    out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    print(f'Read {len(rows)} messages into {out}. Nothing in your mailbox was changed.')
if __name__ == '__main__': main()

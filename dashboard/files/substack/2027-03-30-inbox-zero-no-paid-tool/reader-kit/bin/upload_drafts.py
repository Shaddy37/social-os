#!/usr/bin/env python3
"""Optional: put the .eml drafts into your mail account's Drafts folder over IMAP, so they appear in Gmail/Outlook ready to edit and send yourself.
Usage: python3 bin/upload_drafts.py --imap imap.gmail.com --user you@gmail.com --folder "[Gmail]/Drafts" [--drafts drafts]
It only APPENDs new messages flagged \\Draft. It never sends, never deletes, never moves anything. There is no SMTP code in this kit."""
import argparse, getpass, imaplib, os, pathlib, sys, time
def upload(conn, folder, files):
    n = 0
    for f in files:
        typ, _ = conn.append(f'"{folder}"', r'(\Draft)', imaplib.Time2Internaldate(time.time()), f.read_bytes())
        if typ == 'OK': n += 1
    return n
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--imap', required=True); ap.add_argument('--user', required=True); ap.add_argument('--folder', default='Drafts'); ap.add_argument('--drafts', default='drafts')
    a = ap.parse_args(); files = sorted(pathlib.Path(a.drafts).glob('*.eml'))
    if not files: sys.exit('No .eml drafts. Run bin/make_drafts.py first.')
    c = imaplib.IMAP4_SSL(a.imap); c.login(a.user, os.environ.get('IMAP_PASSWORD') or getpass.getpass('IMAP app password: '))
    print(f'Uploaded {upload(c, a.folder, files)} of {len(files)} drafts to {a.folder}. Nothing was sent.'); c.logout()
if __name__ == '__main__': main()

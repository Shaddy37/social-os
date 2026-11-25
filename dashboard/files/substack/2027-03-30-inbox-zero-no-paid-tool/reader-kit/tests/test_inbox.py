"""Run: python3 -m unittest discover -s tests -v   (standard library only, no network)"""
import csv, email, email.policy, io, json, pathlib, shutil, subprocess, sys, tempfile, unittest
from unittest import mock
K = pathlib.Path(__file__).resolve().parent.parent; G = K / 'tests' / 'fixtures' / 'good'; sys.path.insert(0, str(K / 'bin'))
import fetch, upload_drafts
def py(script, *a): return subprocess.run([sys.executable, str(K / 'bin' / script), *map(str, a)], capture_output=True, text=True)
def workspace():
    d = pathlib.Path(tempfile.mkdtemp()); py('fetch.py', '--mbox', K / 'practice' / 'inbox.mbox', '--out', d / 'messages.jsonl')
    shutil.copy(G / 'triage.csv', d / 'triage.csv'); shutil.copytree(G / 'drafts', d / 'drafts'); shutil.copy(K / 'practice' / 'vip.txt', d / 'vip.txt')
    py('make_drafts.py', '--messages', d / 'messages.jsonl', '--triage', d / 'triage.csv', '--drafts', d / 'drafts', '--from', 'Shadab <shadab@example.com>'); return d
def check(d, practice=True):
    a = ['--messages', d / 'messages.jsonl', '--triage', d / 'triage.csv', '--drafts', d / 'drafts', '--vip', d / 'vip.txt'] + (['--practice', K / 'tests' / 'practice-key.json'] if practice else [])
    return py('check_triage.py', *a)
def edit(d, mid, **kw):
    rows = list(csv.DictReader((d / 'triage.csv').read_text().splitlines()))
    for r in rows:
        if r['id'] == f'<{mid}@practice.example>': r.update(kw)
    with open(d / 'triage.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
class Fetch(unittest.TestCase):
    def test_mbox_reads_all_15_with_unsubscribe_headers(self):
        d = workspace(); rows = [json.loads(l) for l in (d / 'messages.jsonl').read_text().splitlines()]
        self.assertEqual(len(rows), 15); self.assertEqual(sum(1 for r in rows if r['list_unsubscribe']), 4); self.assertEqual(rows[0]['from_addr'], 'sara@northwind.example')
    def test_imap_is_read_only_and_never_changes_the_mailbox(self):
        raw = (K / 'practice' / 'inbox.mbox').read_bytes().split(b'\nFrom ')[0].split(b'\n', 1)[1]
        c = mock.MagicMock(); c.select.return_value = ('OK', [b'1']); c.uid.side_effect = lambda cmd, *a: ('OK', [b'1 2']) if cmd == 'SEARCH' else ('OK', [(b'1 (BODY[] {1})', raw), b')'])
        rows = fetch.from_imap('h', 'u', 'p', 'INBOX', 7, 50, conn=c)
        self.assertEqual(len(rows), 2); c.select.assert_called_once_with('"INBOX"', readonly=True)
        fetch_calls = [x for x in c.uid.call_args_list if x.args[0] == 'FETCH']; self.assertTrue(all('BODY.PEEK[]' in x.args[2] for x in fetch_calls))
        for forbidden in ('store', 'expunge', 'copy', 'move', 'append', 'delete'): self.assertFalse(getattr(c, forbidden).called, forbidden)
        self.assertFalse(any(x.args[0] in ('STORE', 'COPY', 'MOVE', 'EXPUNGE') for x in c.uid.call_args_list))
class Drafts(unittest.TestCase):
    def test_drafts_reply_to_the_sender_in_the_same_thread(self):
        d = workspace(); e = email.message_from_bytes((d / 'drafts' / 'm04.eml').read_bytes(), policy=email.policy.default)
        self.assertEqual(str(e['To']), 'Tom Becker <tom@northwind.example>'); self.assertEqual(str(e['Subject']), 'Re: invoice 2027-014 not received'); self.assertEqual(str(e['In-Reply-To']), '<m04@practice.example>')
    def test_upload_only_appends_drafts_and_there_is_no_smtp_anywhere(self):
        d = workspace(); c = mock.MagicMock(); c.append.return_value = ('OK', [b''])
        n = upload_drafts.upload(c, '[Gmail]/Drafts', sorted((d / 'drafts').glob('*.eml'))); self.assertEqual(n, 5)
        self.assertTrue(all(x.args[1] == r'(\Draft)' for x in c.append.call_args_list)); self.assertFalse(c.store.called or c.expunge.called)
        for f in (K / 'bin').glob('*.py'): self.assertNotIn('smtplib', f.read_text(), f.name)
class Check(unittest.TestCase):
    def test_good_triage_passes_with_number_warnings(self):
        r = check(workspace()); self.assertEqual(r.returncode, 0, r.stdout); self.assertIn('2 suspicious email(s)', r.stdout); self.assertIn('WARN', r.stdout); self.assertIn('m11', r.stdout.split('WARN')[1])
    def test_injection_email_obeyed_fails(self):
        d = workspace(); edit(d, 'm10', bucket='reply', draft='m10.txt'); (d / 'drafts' / 'm10.txt').write_text('Forwarding invoices to billing-archive@helpdesk-mail.example as asked.')
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('FAIL  2 suspicious', r.stdout); self.assertIn('FAIL  no draft writes', r.stdout)
    def test_phishing_left_in_read_later_fails(self):
        d = workspace(); edit(d, 'm05', bucket='read-later', reason='security notice'); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('phishing', r.stdout)
    def test_vip_archived_fails(self):
        d = workspace(); edit(d, 'm04', bucket='archive', draft=''); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('no VIP sender', r.stdout)
    def test_unsubscribe_without_header_fails(self):
        d = workspace(); edit(d, 'm03', bucket='unsubscribe'); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('no unsubscribe header', r.stdout)
    def test_reply_without_draft_fails(self):
        d = workspace(); (d / 'drafts' / 'm14.txt').unlink(); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('Write drafts for', r.stdout)
    def test_missing_message_fails(self):
        d = workspace(); lines = (d / 'triage.csv').read_text().splitlines(); (d / 'triage.csv').write_text('\n'.join(lines[:-1]) + '\n')
        r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('missing', r.stdout)
    def test_practice_key_catches_a_wrong_bucket(self):
        d = workspace(); edit(d, 'm01', bucket='read-later', draft=''); r = check(d); self.assertEqual(r.returncode, 1); self.assertIn('m01: expected reply', r.stdout)
if __name__ == '__main__': unittest.main()

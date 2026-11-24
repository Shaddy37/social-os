"""Run: python3 -m unittest discover -s tests -v   (Python 3.9+, ffmpeg for one test)"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, unittest
K = pathlib.Path(__file__).resolve().parent.parent; P = K / 'practice' / 'standup-2027-02-22.json'; GOOD = K / 'tests' / 'fixtures' / 'good-notes.md'
def run(*a, env=None): return subprocess.run([sys.executable, *map(str, a)], capture_output=True, text=True, env={**os.environ, **(env or {})})
def broken(old, new):
    s = GOOD.read_text(encoding='utf-8'); assert old in s, old
    f = pathlib.Path(tempfile.mkdtemp()) / 'notes.md'; f.write_text(s.replace(old, new), encoding='utf-8'); return f
class Check(unittest.TestCase):
    def test_good_notes_pass_practice(self):
        r = run(K / 'bin/check_tasks.py', P, GOOD, '--practice'); self.assertEqual(r.returncode, 0, r.stdout); self.assertIn('all 16 checks passed', r.stdout)
    def test_good_notes_pass_real_mode(self):
        r = run(K / 'bin/check_tasks.py', P, GOOD); self.assertEqual(r.returncode, 0, r.stdout)
    def test_paraphrased_quote_fails(self):
        r = run(K / 'bin/check_tasks.py', P, broken('"I\'ll have it fixed by Wednesday"', '"I will fix it by Wednesday"')); self.assertEqual(r.returncode, 1); self.assertIn('word for word', r.stdout)
    def test_wrong_timestamp_fails(self):
        r = run(K / 'bin/check_tasks.py', P, broken('[00:34] "can you send', '[01:30] "can you send')); self.assertEqual(r.returncode, 1)
    def test_name_never_said_fails_even_without_practice(self):
        r = run(K / 'bin/check_tasks.py', P, broken('UNASSIGNED: Update the status page', 'Jordan: Update the status page')); self.assertEqual(r.returncode, 1); self.assertIn('Jordan', r.stdout)
    def test_due_date_never_said_fails(self):
        r = run(K / 'bin/check_tasks.py', P, broken('(due: Friday)', '(due: Monday)')); self.assertEqual(r.returncode, 1); self.assertIn('Monday', r.stdout)
    def test_maybe_as_task_fails_in_practice(self):
        r = run(K / 'bin/check_tasks.py', P, broken('- [ ] Lena:', '- [ ] Priya: Redo the onboarding emails (due: none said) [00:44] "Maybe we should also redo the onboarding emails before launch."\n- [ ] Lena:'), '--practice'); self.assertEqual(r.returncode, 1)
    def test_joke_as_task_fails_in_practice(self):
        r = run(K / 'bin/check_tasks.py', P, broken('- [ ] Lena:', '- [ ] UNASSIGNED: Buy goats (due: none said) [00:51] "I\'m moving to a farm and raising goats"\n- [ ] Lena:'), '--practice'); self.assertEqual(r.returncode, 1); self.assertIn('goat', r.stdout)
    def test_missing_section_fails(self):
        r = run(K / 'bin/check_tasks.py', P, broken('## Open questions', '## Other')); self.assertEqual(r.returncode, 1); self.assertIn('three sections', r.stdout)
    def test_bullet_without_quote_fails(self):
        r = run(K / 'bin/check_tasks.py', P, broken('[01:07] "We also decided to keep the free plan."', '')); self.assertEqual(r.returncode, 1); self.assertIn('right shape', r.stdout)
class Export(unittest.TestCase):
    def test_csv_dates_resolve_from_meeting_date(self):
        out = pathlib.Path(tempfile.mkdtemp()) / 't.csv'; r = run(K / 'bin/export_tasks.py', GOOD, '--meeting-date', '2027-02-22', '--out', out); self.assertEqual(r.returncode, 0, r.stderr)
        import csv; rows = list(csv.DictReader(out.open(encoding='utf-8-sig')))
        self.assertEqual(len(rows), 4); by = {x['Assignee']: x for x in rows}
        self.assertEqual(by['Marco']['Due Date'], '2027-02-24'); self.assertEqual(by['Priya']['Due Date'], '2027-02-25'); self.assertEqual(by['Lena']['Due Date'], '2027-02-26')
        self.assertEqual(by['']['Due Date'], ''); self.assertIn('[00:28]', by['Marco']['Description'])
class Transcribe(unittest.TestCase):
    def test_writes_json_and_md_with_timestamps(self):
        d = pathlib.Path(tempfile.mkdtemp()); seg = d / 'segs.json'; seg.write_text(json.dumps(json.loads(P.read_text())['segments']))
        audio = d / 'standup.16k.wav'; audio.write_bytes(b'')
        r = run(K / 'bin/transcribe.py', audio, env={'MEETING_KIT_FAKE_SEGMENTS': str(seg)}); self.assertEqual(r.returncode, 0, r.stderr)
        md = (d / 'standup-transcript' / 'transcript.md').read_text(); self.assertIn('[00:28] Yes, that\'s mine.', md)
        j = json.loads((d / 'standup-transcript' / 'transcript.json').read_text()); self.assertEqual(len(j['segments']), 18)
    def test_missing_backend_gives_install_hint(self):
        d = pathlib.Path(tempfile.mkdtemp()); a = d / 'x.wav'; a.write_bytes(b'')
        r = run(K / 'bin/transcribe.py', a); self.assertNotEqual(r.returncode, 0)
        self.assertTrue('pip install faster-whisper' in r.stderr or 'Traceback' not in r.stderr)
@unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg not installed')
class Prep(unittest.TestCase):
    def test_video_to_16k_mono_wav(self):
        d = pathlib.Path(tempfile.mkdtemp()); mp4 = d / 'call.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=2', '-f', 'lavfi', '-i', 'color=c=black:s=320x240:d=2', '-shortest', '-c:v', 'libx264', '-c:a', 'aac', str(mp4)], check=True)
        r = run(K / 'bin/prep_audio.py', mp4); self.assertEqual(r.returncode, 0, r.stderr)
        import wave; w = wave.open(str(d / 'call.16k.wav')); self.assertEqual((w.getnchannels(), w.getframerate(), w.getsampwidth()), (1, 16000, 2))
if __name__ == '__main__': unittest.main()

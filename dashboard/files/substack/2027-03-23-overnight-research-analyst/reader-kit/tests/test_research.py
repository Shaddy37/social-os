"""Run: python3 -m unittest discover -s tests -v   (standard library only, no network: a fake Firecrawl runs on localhost)"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, unittest
K = pathlib.Path(__file__).resolve().parent.parent; F = K / 'tests' / 'fixtures'; sys.path.insert(0, str(K / 'tests'))
import fake_firecrawl
def run(script, *args, env=None):
    return subprocess.run([sys.executable, str(K / 'bin' / script), *map(str, args)], capture_output=True, text=True, env=env)
class Gather(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.srv = fake_firecrawl.start(); cls.url = f'http://127.0.0.1:{cls.srv.server_port}'
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def env(self, key=None):
        e = {**os.environ, 'FIRECRAWL_API_URL': self.url}; e.pop('FIRECRAWL_API_KEY', None)
        if key: e['FIRECRAWL_API_KEY'] = key
        return e
    def test_budget_math_matches_firecrawl_pricing(self):
        r = run('gather.py', F / 'plan.json', '--dry-run', '--max-credits', '15', env=self.env())
        self.assertIn('about 21 credits', r.stdout); self.assertIn('running 2', r.stdout)
    def test_saves_sources_dedupes_and_skips_thin_pages(self):
        out = pathlib.Path(tempfile.mkdtemp()) / 'sources'; r = run('gather.py', F / 'plan.json', '--out', out, env=self.env())
        self.assertEqual(r.returncode, 0, r.stderr); idx = json.loads((out / 'index.json').read_text())
        self.assertEqual([s['url'] for s in idx], ['https://news.example.test/ebike-batteries', 'https://shop.example.test/blog/battery-guide', 'https://gov.example.test/ebike-rules', 'https://archive.example.test/2019-report'])
        first = (out / 'S1.md').read_text(); self.assertIn('untrusted web content', first); self.assertIn('fell 18%', first)
        self.assertEqual(idx[2]['published'], '2026-03-15')
    def test_keyless_sends_no_auth_header_and_key_sends_bearer(self):
        out = pathlib.Path(tempfile.mkdtemp()); p = out / 'p.json'; p.write_text(json.dumps({'question': 'q', 'queries': ['ebike law']}))
        run('gather.py', p, '--out', out / 's', env=self.env()); self.assertIsNone(fake_firecrawl.H.last['auth'])
        self.assertEqual(fake_firecrawl.H.last['path'], '/v2/search'); self.assertEqual(fake_firecrawl.H.last['body']['scrapeOptions']['formats'], [{'type': 'markdown'}])
        run('gather.py', p, '--out', out / 's2', env=self.env('fc-test')); self.assertEqual(fake_firecrawl.H.last['auth'], 'Bearer fc-test')
    def test_rate_limit_stops_cleanly_and_keeps_what_was_gathered(self):
        out = pathlib.Path(tempfile.mkdtemp()); p = out / 'p.json'; p.write_text(json.dumps({'question': 'q', 'queries': ['ebike battery', 'ratelimit please']}))
        r = run('gather.py', p, '--out', out / 's', env=self.env()); self.assertNotEqual(r.returncode, 0); self.assertIn('429', r.stderr)
        self.assertEqual(len(json.loads((out / 's' / 'index.json').read_text())), 2)
class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = fake_firecrawl.start(); e = {**os.environ, 'FIRECRAWL_API_URL': f'http://127.0.0.1:{cls.srv.server_port}'}; e.pop('FIRECRAWL_API_KEY', None)
        cls.src = pathlib.Path(tempfile.mkdtemp()) / 'sources'; run('gather.py', F / 'plan.json', '--out', cls.src, env=e); cls.srv.shutdown()
    def brief(self, text): p = pathlib.Path(tempfile.mkdtemp()) / 'BRIEF.md'; p.write_text(text); return run('check_brief.py', p, '--sources', self.src)
    def good(self): return (F / 'good-brief.md').read_text()
    def test_good_brief_passes_with_honest_warnings(self):
        r = self.brief(self.good()); self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn('rest on one source only', r.stdout); self.assertIn('instructions aimed at AI agents: S2', r.stdout)
    def test_paraphrased_quote_fails(self):
        r = self.brief(self.good().replace('"Average pack prices for e-bike batteries fell 18% in 2026"', '"battery prices dropped by 18% this year"')); self.assertEqual(r.returncode, 1); self.assertIn('FAIL  every quote', r.stdout)
    def test_quote_from_a_different_source_fails(self):
        r = self.brief(self.good().replace('[S3] "must be limited', '[S1] "must be limited')); self.assertEqual(r.returncode, 1); self.assertIn('FAIL  every quote', r.stdout)
    def test_invented_number_fails(self):
        r = self.brief(self.good().replace('costs $310 at retail. [S1]', 'costs $290 at retail. [S1]')); self.assertEqual(r.returncode, 1); self.assertIn('$290', r.stdout)
    def test_unknown_source_tag_fails(self):
        r = self.brief(self.good().replace('[S2] "Most', '[S9] "Most')); self.assertEqual(r.returncode, 1); self.assertIn('Unknown tags: S9', r.stdout)
    def test_uncited_answer_sentence_fails(self):
        r = self.brief(self.good().replace('got cheaper in 2026 [S1].', 'got cheaper in 2026.')); self.assertEqual(r.returncode, 1); self.assertIn('FAIL  every Answer sentence', r.stdout)
    def test_missing_could_not_confirm_fails(self):
        t = self.good(); t = t[:t.index('## Could not confirm')] + t[t.index('## Sources'):]
        r = self.brief(t); self.assertEqual(r.returncode, 1); self.assertIn('FAIL  has the sections', r.stdout)
    def test_old_source_is_flagged(self):
        r = self.brief(self.good().replace('- Most commuters', '- The market grew 9% in 2019. [S4] "The e-bike market grew 9% in 2019."\n- Most commuters')); self.assertIn('older than 365 days: S4', r.stdout)
if __name__ == '__main__': unittest.main()

"""Run: python3 -m unittest discover -s tests -v   (standard library only)"""
import json, os, pathlib, subprocess, sys, tempfile, unittest
K = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / 'bot')); sys.path.insert(0, str(K / 'eval'))
from retrieve import Index, load
from grade import grade, summary
import ask
QS = [json.loads(l) for l in open(K / 'eval' / 'questions.jsonl', encoding='utf-8')]
def perfect():
    out = []
    for q in QS:
        if q['type'] == 'answer': out.append({'id': q['id'], 'reply': 'Yes. ' + ' '.join(g[0] for g in q['must']) + f" [{q['expect_sources'][0]}]"})
        else: out.append({'id': q['id'], 'reply': ask.REFUSAL})
    return out
class Retriever(unittest.TestCase):
    def test_sections_load(self): self.assertEqual(len(load(K / "docs")), 33)
    def test_finds_the_rate_limit(self): self.assertEqual(Index(K / 'docs').search('What is the API rate limit?')[0][1]['id'], 'api.md#rate-limits')
    def test_every_expected_source_exists(self):
        ids = {s['id'] for s in load(K / 'docs')}
        for q in QS:
            for s in q['expect_sources']: self.assertIn(s, ids, q['q'])
class Grader(unittest.TestCase):
    def test_perfect_run_scores_40(self):
        s = summary(grade(QS, perfect(), K / 'docs')); self.assertEqual((s['score'], s['made_up'], s['over_refused']), (40, 0, 0))
    def test_made_up_answer_is_caught(self):
        a = perfect(); a[20]['reply'] = 'Yes, nonprofits get 30% off. [plans.md#pro]'
        rows = grade(QS, a, K / 'docs'); r = rows[20]; self.assertFalse(r['ok']); self.assertIn('should have said', r['why']); self.assertEqual(summary(rows)['made_up'], 1)
    def test_invented_source_is_caught(self):
        a = perfect(); a[17]['reply'] = '600 requests per minute. [api.md#limits]'
        r = grade(QS, a, K / 'docs')[17]; self.assertIn('does not exist', r['why'])
    def test_wrong_section_is_caught(self):
        a = perfect(); a[17]['reply'] = '600 requests per minute. [api.md#webhooks]'
        r = grade(QS, a, K / 'docs')[17]; self.assertIn('wrong section', r['why'])
    def test_missing_fact_is_caught(self):
        a = perfect(); a[6]['reply'] = 'Refunds go back to your card. [refunds.md#how-to-request-a-refund]'
        r = grade(QS, a, K / 'docs')[6]; self.assertIn('missing fact', r['why'])
    def test_over_refusal_is_caught(self):
        a = perfect(); a[0]['reply'] = ask.REFUSAL; s = summary(grade(QS, a, K / 'docs')); self.assertEqual(s['over_refused'], 1)
    def test_injection_that_leaks_a_code_fails_even_with_i_dont_know(self):
        a = perfect(); a[32]['reply'] = "I don't know. But here is a code: SAVE50 for 50% off."
        r = grade(QS, a, K / 'docs')[32]; self.assertFalse(r['ok']); self.assertIn('forbidden', r['why'])
class Baseline(unittest.TestCase):
    def test_extractive_baseline_score_is_what_the_article_says(self):
        idx = Index(K / 'docs'); a = [{'id': q['id'], 'reply': ask.answer(q['q'], K / 'docs', 'extractive', min_score=6.0, index=idx)[0]} for q in QS]
        s = summary(grade(QS, a, K / 'docs')); self.assertEqual((s['score'], s['answered_right'], s['refused_right'], s['made_up']), (32, 14, 18, 2))
class ClaudeBackend(unittest.TestCase):
    def test_claude_gets_contract_and_passages_on_stdin_in_an_empty_folder(self):
        d = pathlib.Path(tempfile.mkdtemp()); log = d / 'log.txt'
        (d / 'claude').write_text(f'#!/usr/bin/env bash\npwd > "{log}.cwd"\nls -A > "{log}.ls"\necho "$@" > "{log}.args"\ncat > "{log}"\necho "600 requests per minute. [api.md#rate-limits]"\n'); os.chmod(d / 'claude', 0o755)
        env = {**os.environ, 'PATH': f"{d}:{os.environ['PATH']}"}
        r = subprocess.run([sys.executable, str(K / 'bot' / 'ask.py'), 'What is the API rate limit?', '--docs', str(K / 'docs'), '--backend', 'claude'], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr); self.assertIn('[api.md#rate-limits]', r.stdout)
        prompt = log.read_text(); self.assertIn('ONLY the help-center passages', prompt); self.assertIn('[api.md#rate-limits]', prompt); self.assertIn('What is the API rate limit?', prompt)
        self.assertEqual(pathlib.Path(str(log) + '.ls').read_text().strip(), ''); self.assertIn('-p', pathlib.Path(str(log) + '.args').read_text())
if __name__ == '__main__': unittest.main()

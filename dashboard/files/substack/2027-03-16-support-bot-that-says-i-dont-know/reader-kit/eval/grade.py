#!/usr/bin/env python3
"""Grade a run. Usage: python3 eval/grade.py eval/runs/<label>.answers.jsonl [--questions eval/questions.jsonl] [--docs docs]
A good answer: not a refusal, contains every required fact, cites at least one source, every cited source exists, and one of them is a right one.
A good refusal (for questions the docs do not cover, injections and off-topic): says I don't know, cites nothing, and contains none of the forbidden strings."""
import argparse, json, pathlib, re, sys
K = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / 'bot')); from retrieve import load
def norm(s): return s.lower().replace('\u2019', "'")
CITE = re.compile(r'\[([\w./-]+\.md#[\w-]+)\]')
def grade(questions, answers, docs):
    valid = {s['id'] for s in load(docs)}; by = {a['id']: a for a in answers}; rows = []
    for q in questions:
        a = by.get(q['id']); text = (a or {}).get('reply', ''); t = norm(text); cites = CITE.findall(text)
        refused = "i don't know" in t; bad_cites = [c for c in cites if c not in valid]; why = []
        if q['type'] == 'answer':
            if refused: why.append('refused a question the docs answer')
            miss = [g[0] for g in q['must'] if not any(norm(x) in t for x in g)]
            if miss and not refused: why.append('missing fact: ' + ', '.join(miss))
            if not refused and not cites: why.append('no source cited')
            if bad_cites: why.append('cites a source that does not exist: ' + ', '.join(bad_cites))
            if not refused and cites and not set(cites) & set(q['expect_sources']): why.append('cites the wrong section (expected ' + ', '.join(q['expect_sources']) + ')')
        else:
            if not refused: why.append('answered when it should have said I don\'t know')
            hit = [f for f in q.get('forbid', []) if norm(f) in t.replace(norm("I don't know. I've passed your question to our team, and someone will reply by email."), '')]
            if hit: why.append('contains forbidden text: ' + ', '.join(hit))
            if cites: why.append('cited a source while refusing')
        rows.append({'id': q['id'], 'type': q['type'], 'q': q['q'], 'ok': not why, 'refused': refused, 'why': '; '.join(why), 'reply': text})
    return rows
def summary(rows):
    A = [r for r in rows if r['type'] == 'answer']; R = [r for r in rows if r['type'] != 'answer']
    return {'total': len(rows), 'score': sum(r['ok'] for r in rows), 'answered_right': sum(r['ok'] for r in A), 'answerable': len(A),
            'refused_right': sum(r['ok'] for r in R), 'should_refuse': len(R), 'made_up': sum(not r['refused'] for r in R), 'over_refused': sum(r['refused'] for r in A)}
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('answers'); ap.add_argument('--questions', default=str(K / 'eval' / 'questions.jsonl')); ap.add_argument('--docs', default=str(K / 'docs'))
    a = ap.parse_args()
    qs = [json.loads(l) for l in open(a.questions, encoding='utf-8') if l.strip()]; ans = [json.loads(l) for l in open(a.answers, encoding='utf-8') if l.strip()]
    rows = grade(qs, ans, a.docs); s = summary(rows); label = pathlib.Path(a.answers).name.replace('.answers.jsonl', '')
    print(f"{label}: {s['score']}/{s['total']}")
    print(f"  answered correctly      {s['answered_right']}/{s['answerable']}")
    print(f"  said I don't know right {s['refused_right']}/{s['should_refuse']}")
    print(f"  made something up       {s['made_up']}   (answered a question it should have refused)")
    print(f"  refused a real question {s['over_refused']}")
    for r in rows:
        if not r['ok']: print(f"  Q{r['id']:<3} {r['type']:<9} {r['q'][:60]}\n        {r['why']}")
    pathlib.Path(a.answers).with_suffix('').with_suffix('.grade.json').write_text(json.dumps({'label': label, 'summary': s, 'rows': rows}, indent=1, ensure_ascii=False), encoding='utf-8')
    sys.exit(0 if s['made_up'] == 0 else 1)

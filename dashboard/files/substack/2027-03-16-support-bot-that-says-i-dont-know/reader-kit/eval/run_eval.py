#!/usr/bin/env python3
"""Ask the bot every question in eval/questions.jsonl and save its replies.
Usage: python3 eval/run_eval.py --backend claude|api|extractive [--model M] [--label name] [--docs docs] [--questions eval/questions.jsonl]
Writes eval/runs/<label>.answers.jsonl. Then grade it: python3 eval/grade.py eval/runs/<label>.answers.jsonl"""
import argparse, json, pathlib, sys, time
K = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / 'bot'))
from ask import answer
from retrieve import Index
ap = argparse.ArgumentParser(); ap.add_argument('--backend', default='extractive'); ap.add_argument('--model'); ap.add_argument('--label'); ap.add_argument('--docs', default=str(K / 'docs'))
ap.add_argument('--questions', default=str(K / 'eval' / 'questions.jsonl')); ap.add_argument('--k', type=int, default=4); ap.add_argument('--min-score', type=float, default=6.0); ap.add_argument('--product', default='Ledgerly')
a = ap.parse_args(); label = a.label or a.backend
out = K / 'eval' / 'runs' / f'{label}.answers.jsonl'; out.parent.mkdir(parents=True, exist_ok=True)
qs = [json.loads(l) for l in open(a.questions, encoding='utf-8') if l.strip()]; idx = Index(a.docs)
with out.open('w', encoding='utf-8') as f:
    for q in qs:
        t = time.time(); text, hits = answer(q['q'], a.docs, a.backend, a.model, a.k, a.product, a.min_score, index=idx)
        f.write(json.dumps({'id': q['id'], 'q': q['q'], 'reply': text, 'retrieved': [s['id'] for _, s in hits], 'seconds': round(time.time() - t, 2)}, ensure_ascii=False) + '\n')
        print(f"{q['id']:>3}  {text[:90]}")
print(f'Saved {out}')

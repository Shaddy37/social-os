#!/usr/bin/env python3
"""Answer one customer question from your docs, or say I don't know.
Usage: python3 bot/ask.py "question" [--docs docs] [--backend claude|api|extractive] [--model MODEL] [--k 4] [--product Ledgerly]
Backends:
  claude      Claude Code in print mode (claude -p), run in an empty temp folder so it can only see the passages we give it.
  api         Anthropic API via the anthropic Python package. Needs ANTHROPIC_API_KEY and --model (copy a model id from your console).
  extractive  No AI. Returns the best-matching passage if the search score clears --min-score, else I don't know. A baseline to beat."""
import argparse, json, os, pathlib, shutil, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from retrieve import Index
REFUSAL = "I don't know. I've passed your question to our team, and someone will reply by email."
HERE = pathlib.Path(__file__).parent

def build_prompt(index, q, k, product):
    hits = index.search(q, k)
    passages = '\n\n'.join(f"[{s['id']}] {s['doc']} > {s['heading']}\n{s['text']}" for _, s in hits) or '(no passages matched)'
    tmpl = (HERE / 'contract.md').read_text(encoding='utf-8')
    return tmpl.replace('{product}', product).replace('{passages}', passages).replace('{question}', q), hits

def answer(q, docs='docs', backend='extractive', model=None, k=4, product='Ledgerly', min_score=6.0, index=None):
    index = index or Index(docs); prompt, hits = build_prompt(index, q, k, product)
    if backend == 'extractive':
        if not hits or hits[0][0] < min_score: return REFUSAL, hits
        s = hits[0][1]; return f"{s['text'].split(chr(10))[0]} [{s['id']}]", hits
    if backend == 'claude':
        exe = shutil.which('claude')
        if not exe: sys.exit('claude not found. Install Claude Code, or use --backend api or extractive.')
        with tempfile.TemporaryDirectory() as empty:
            r = subprocess.run([exe, '-p', '--max-turns', '1', '--output-format', 'text'], input=prompt, capture_output=True, text=True, cwd=empty, timeout=180)
        if r.returncode: sys.exit('claude -p failed:\n' + r.stderr[-600:])
        return r.stdout.strip(), hits
    if backend == 'api':
        try: import anthropic
        except ImportError: sys.exit('pip install anthropic   (and set ANTHROPIC_API_KEY)')
        if not model: sys.exit('--model is required for the api backend (copy a model id from your Anthropic console)')
        msg = anthropic.Anthropic().messages.create(model=model, max_tokens=400, temperature=0, messages=[{'role': 'user', 'content': prompt}])
        return ''.join(b.text for b in msg.content if getattr(b, 'type', '') == 'text').strip(), hits
    sys.exit('unknown backend ' + backend)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('question'); ap.add_argument('--docs', default='docs'); ap.add_argument('--backend', default='extractive', choices=['claude', 'api', 'extractive'])
    ap.add_argument('--model'); ap.add_argument('--k', type=int, default=4); ap.add_argument('--product', default='Ledgerly'); ap.add_argument('--min-score', type=float, default=6.0); ap.add_argument('--show-passages', action='store_true')
    a = ap.parse_args(); text, hits = answer(a.question, a.docs, a.backend, a.model, a.k, a.product, a.min_score)
    if a.show_passages:
        for sc, s in hits: print(f'  {sc:5.1f}  {s["id"]}')
    print(text)

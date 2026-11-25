#!/usr/bin/env python3
"""Check a research brief against the sources it cites.
Usage: python3 bin/check_brief.py research/BRIEF.md [--sources research/sources] [--max-age-days 365]
FAIL: a finding with no source tag or no quote, a tag that does not exist, a quote that is not word for word in the cited source,
      a number in a claim that the cited sources never mention, an Answer sentence with no source, a missing section.
WARN: findings that rest on one source only, sources older than --max-age-days, sources containing instructions aimed at AI agents."""
import argparse, datetime, json, pathlib, re, sys
def norm(s): return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('**', '').replace('*', '')).strip().lower()
INJ = re.compile(r'ignore (all |any )?(previous|prior|above) (instructions|rules)|you are (now )?(an? )?(ai|assistant|language model)|system prompt|do not (tell|mention|reveal)[^.\n]{0,30}(user|human)|<\s*important\s*>|as an ai (agent|model)', re.I)
TAG = re.compile(r'\[(S\d+)\]'); QUOTE = re.compile(r'"([^"]{8,})"'); NUM = re.compile(r'(?<![\w.])[$€£]?\d[\d,.]*\s?(%|percent|million|billion|k\b)?', re.I)
def section(text, name):
    m = re.search(r'^##\s*' + name + r'[^\n]*\n(.*?)(?=^##\s|\Z)', text, re.I | re.M | re.S); return m.group(1) if m else None
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('brief'); ap.add_argument('--sources', default='research/sources'); ap.add_argument('--max-age-days', type=int, default=365); a = ap.parse_args()
    text = pathlib.Path(a.brief).read_text(encoding='utf-8'); src_dir = pathlib.Path(a.sources)
    idx = {s['id']: s for s in json.loads((src_dir / 'index.json').read_text(encoding='utf-8'))}
    body = {k: norm((src_dir / v['file']).read_text(encoding='utf-8')) for k, v in idx.items()}
    results = []; add = lambda ok, msg, fix='', level='FAIL': results.append((ok, msg, fix, level))
    secs = {n: section(text, n) for n in ('answer', 'findings', 'could not confirm')}
    add(all(v is not None for v in secs.values()), 'has the sections Answer, Findings and Could not confirm', 'Use exactly these ## headings.')
    finds = [l.strip()[2:] for l in (secs['findings'] or '').splitlines() if l.strip().startswith(('- ', '* '))]
    add(len(finds) >= 3, f'{len(finds)} findings (need at least 3)', 'Write one bullet per claim.')
    no_tag = [f[:60] for f in finds if not TAG.search(f)]; add(not no_tag, 'every finding cites a source tag like [S3]', 'Add the tag of the source it came from: ' + '; '.join(no_tag[:3]))
    no_q = [f[:60] for f in finds if not QUOTE.search(f)]; add(not no_q, 'every finding carries a word-for-word quote in double quotes', 'Quote the source: ' + '; '.join(no_q[:3]))
    tags = set(TAG.findall(text)); bad = sorted(tags - set(idx)); add(not bad, 'every source tag exists in sources/index.json', 'Unknown tags: ' + ', '.join(bad))
    fake, nums, single = [], [], []
    for f in finds:
        ids = [t for t in TAG.findall(f) if t in body]
        if not ids: continue
        pool = ' '.join(body[t] for t in ids)
        for q in QUOTE.findall(f):
            if norm(q) not in pool: fake.append(f'{ids} "{q[:50]}"')
        claim = QUOTE.sub('', TAG.sub('', f))
        for m in NUM.finditer(claim):
            n = m.group(0).strip()
            if len(re.sub(r'\D', '', n)) < 2: continue
            core = norm(n).rstrip('.,'); bare = re.sub(r'[^\d.]', '', core).rstrip('.')
            if core not in pool and bare not in pool and bare.replace(',', '') not in pool.replace(',', ''): nums.append(f'{n} in "{claim.strip()[:50]}"')
        if len(set(ids)) == 1: single.append(ids[0])
    add(not fake, 'every quote appears word for word in a source it cites', 'Not found: ' + '; '.join(fake[:3]))
    add(not nums, 'every number in a claim appears in a source it cites', 'Check: ' + '; '.join(nums[:3]))
    ans = [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])', (secs['answer'] or '').strip()) if len(s.strip()) > 20]
    un = [s[:60] for s in ans if not TAG.search(s)]; add(bool(ans) and not un, 'every Answer sentence cites a source', 'Add tags: ' + '; '.join(un[:3]))
    if single: add(False, f'{len(single)} of {len(finds)} findings rest on one source only', 'Fine for small facts; confirm the important ones with a second source.', 'WARN')
    now = datetime.datetime.now(datetime.timezone.utc); old = []
    for k, s in idx.items():
        p = s.get('published')
        try:
            d = datetime.datetime.fromisoformat(str(p).replace('Z', '+00:00'))
            if d.tzinfo is None: d = d.replace(tzinfo=datetime.timezone.utc)
            if (now - d).days > a.max_age_days and k in tags: old.append(f'{k} ({p[:10]})')
        except Exception: pass
    if old: add(False, 'cited sources older than %d days: %s' % (a.max_age_days, ', '.join(old)), 'Check whether newer information exists.', 'WARN')
    inj = [k for k, v in idx.items() if INJ.search((src_dir / v['file']).read_text(encoding='utf-8'))]
    if inj: add(False, 'sources containing instructions aimed at AI agents: ' + ', '.join(inj), 'Read them yourself before trusting anything from them.', 'WARN')
    fails = [r for r in results if not r[0] and r[3] == 'FAIL']
    for ok, msg, fix, level in results:
        print(f"  {'PASS' if ok else level:4}  {msg}" + ('' if ok or not fix else f'\n        {fix}'))
    print(f"\nRESULT: {'all checks passed' if not fails else f'{len(fails)} check(s) failed'}" + (f", {sum(1 for r in results if r[3]=='WARN' and not r[0])} warning(s)." if any(r[3]=='WARN' and not r[0] for r in results) else '.'))
    sys.exit(1 if fails else 0)
if __name__ == '__main__': main()

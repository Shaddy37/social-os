"""BM25 search over your help docs, split by ## headings. Standard library only."""
import math, pathlib, re
STOP = set('a an and are as at be but by can do does for from how i if in is it its me my of on or our so that the this to was we what when where which who why will with you your'.split())
def stem(w):
    for suf in ('ing', 'ed', 'es', 's'):
        if len(w) > len(suf) + 3 and w.endswith(suf): return w[:-len(suf)]
    return w
def tokens(s): return [stem(w) for w in re.findall(r"[a-z0-9$]+(?:'[a-z]+)?", s.lower()) if w not in STOP]
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def load(docs_dir):
    out = []
    for f in sorted(pathlib.Path(docs_dir).glob('**/*.md')):
        text = f.read_text(encoding='utf-8'); title = (re.search(r'^#\s+(.+)$', text, re.M) or [None, f.stem])[1]
        parts = re.split(r'^##\s+(.+)$', text, flags=re.M)
        for i in range(1, len(parts), 2):
            body = parts[i + 1].strip()
            out.append({'id': f'{f.relative_to(docs_dir).as_posix()}#{slug(parts[i])}', 'doc': title, 'heading': parts[i].strip(), 'text': body, 'tok': tokens(title + ' ' + parts[i] + ' ' + body)})
    return out
class Index:
    def __init__(self, docs_dir, k1=1.4, b=0.75):
        self.sec = load(docs_dir); self.k1, self.b = k1, b; N = len(self.sec) or 1
        self.avg = sum(len(s['tok']) for s in self.sec) / N; df = {}
        for s in self.sec:
            for t in set(s['tok']): df[t] = df.get(t, 0) + 1
        self.idf = {t: math.log(1 + (N - n + 0.5) / (n + 0.5)) for t, n in df.items()}
    def search(self, q, k=4):
        qt = tokens(q); res = []
        for s in self.sec:
            tf = {}
            for t in s['tok']: tf[t] = tf.get(t, 0) + 1
            sc = sum(self.idf.get(t, 0) * tf[t] * (self.k1 + 1) / (tf[t] + self.k1 * (1 - self.b + self.b * len(s['tok']) / self.avg)) for t in set(qt) if t in tf)
            if sc > 0: res.append((sc, s))
        res.sort(key=lambda x: -x[0]); return res[:k]

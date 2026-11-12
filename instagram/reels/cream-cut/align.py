"""Time the captions to the voice without a transcript. script.txt has one caption chunk per line: "display|spoken".
A line starting with / opens a new sentence. *word* = keyword (serif italic); *a span* with two stars = a keyword span.
Sentences are matched to the voice's real pauses (dynamic programming), chunks share their sentence's speech by length.
Usage: python align.py script.txt segs.json caps.json"""
import sys, json, re, functools
def weight(s):
    s=re.sub(r'[^A-Za-z0-9 \-]','',s); return sum(len(w)+1.5 for w in s.split())+(2.5 if s else 0)
def parse(src):
    sents=[]
    for line in src.strip().split('\n'):
        new=line.startswith('/') or not sents; line=line.lstrip('/'); d,sp=line.split('|')
        if new: sents.append([])
        sents[-1].append(dict(d=d,sp=sp,w=weight(sp)))
    return sents
def align(src,segs):
    if segs[0][1]-segs[0][0]<0.3: segs=segs[1:]
    sents=parse(src); N=len(sents); M=len(segs); W=[sum(c['w'] for c in s) for s in sents]
    vd=[b-a for a,b in segs]; rate=sum(vd)/sum(W); gap=[segs[i][0]-segs[i-1][1] for i in range(1,M)]
    @functools.lru_cache(None)
    def f(k,i):
        if k==N-1: d=sum(vd[i:]); return ((d-W[k]*rate)**2/(W[k]*rate),())
        best=(1e9,())
        for j in range(i+1,M-(N-k-2)):
            d=sum(vd[i:j]); c=(d-W[k]*rate)**2/(W[k]*rate)-1.5*gap[j-1]; sub=f(k+1,j)
            if c+sub[0]<best[0]: best=(c+sub[0],(j,)+sub[1])
        return best
    _,path=f(0,0); bounds=[0]+list(path)+[M]; out=[]
    for k,s in enumerate(sents):
        ss=segs[bounds[k]:bounds[k+1]]; v=sum(b-a for a,b in ss); tw=sum(c['w'] for c in s); st=[a for a,b in ss]
        def v2t(x):
            for a,b in ss:
                if x<=b-a+1e-9: return a+x
                x-=b-a
            return ss[-1][1]
        acc=0
        for n,c in enumerate(s):
            c['s']=v2t(acc*v/tw)+(0.02 if acc else 0); acc+=c['w']; c['sent']=k; c['new']=(n==0)
            near=min(st,key=lambda q:abs(q-c['s']))
            if abs(near-c['s'])<0.3: c['s']=near
            out.append(c)
        s[0]['s']=ss[0][0]
    for i in range(len(out)-1): out[i]['e']=out[i+1]['s']
    out[-1]['e']=segs[-1][1]+1.2
    return out
if __name__=='__main__':
    caps=align(open(sys.argv[1],encoding='utf-8').read(),json.load(open(sys.argv[2])))
    json.dump(caps,open(sys.argv[3],'w'),indent=0)
    for c in caps:
        if c['new']: print(f"{c['s']:6.2f}  {c['sp']}")

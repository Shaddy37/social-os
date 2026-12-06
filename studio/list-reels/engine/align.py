# align.py: cut a one-take voice into sentences (longest pauses that fit the expected sentence lengths), pin comma pauses, and re-time the gaps.
# Tokens joined with "_" (A_P_I) are one caption word. Writes <name>_vo.wav and <name>_segs.json ([{t0,t1,text,anc:[[word_index,time]]}]).
import sys, json, re, numpy as np, soundfile as sf
def weights(s):
    toks=s.split(); return toks,[len(re.sub(r'[^A-Za-z0-9]','',w))+2.5 for w in toks]
def fake(sents,out,rate=0.062,pause=0.38):
    t=0.15; segs=[]
    for s in sents: d=sum(weights(s)[1])*rate; segs.append(dict(t0=round(t,3),t1=round(t+d,3),text=s,anc=[])); t+=d+pause
    json.dump(segs,open(out,'w'),indent=1)
def align(wav,sents,scenes,mins,out_wav,out_json,pause=0.36,lead=0.12):
    x,sr=sf.read(wav)
    if x.ndim>1: x=x.mean(1)
    w=int(sr*0.01); n=len(x)//w; db=20*np.log10(np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)+1e-12)); sil=db<-40; runs=[]; i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            runs.append((i,j)); i=j
        else: i+=1
    first=runs[0][1] if sil[0] else 0; last=runs[-1][0] if sil[-1] else n; voiced=np.concatenate([[0],np.cumsum(~sil)])
    N=len(sents); W_=[sum(weights(s)[1]) for s in sents]; rate=(voiced[last]-voiced[first])/sum(W_)
    cand=[(a,b) for a,b in runs if a>first and b<last and b-a>=18]
    if len(cand)<N-1: cand=[(a,b) for a,b in runs if a>first and b<last and b-a>=8]
    assert len(cand)>=N-1,(len(cand),N); C=len(cand); INF=1e18
    def cost(i,a,b): v=voiced[b]-voiced[a]; e=W_[i]*rate; return ((v-e)/e)**2
    bon=lambda j: 0.003*min(90,cand[j][1]-cand[j][0])
    best=[[INF]*C for _ in range(N-1)]; prev=[[-1]*C for _ in range(N-1)]
    for j in range(C): best[0][j]=cost(0,first,cand[j][0])-bon(j)
    for i in range(1,N-1):
        for j in range(i,C):
            for k in range(i-1,j):
                if best[i-1][k]<INF:
                    c_=best[i-1][k]+cost(i,cand[k][1],cand[j][0])-bon(j)
                    if c_<best[i][j]: best[i][j]=c_; prev[i][j]=k
    bj=min(range(N-2,C),key=lambda j: best[N-2][j]+cost(N-1,cand[j][1],last)); path=[bj]
    for i in range(N-2,0,-1): path.append(prev[i][path[-1]])
    path=path[::-1]; seg=[]; a=first
    for j in path: seg.append((a,cand[j][0])); a=cand[j][1]
    seg.append((a,last)); gaps=[cand[j][1]-cand[j][0] for j in path]
    # comma anchors
    ancs=[]
    for i,(a,b) in enumerate(seg):
        toks,wt_=weights(sents[i]); cum=np.concatenate([[0],np.cumsum(wt_)]); tot=cum[-1]; vs=voiced[b]-voiced[a]; inner=[(p,q) for p,q in runs if p>a and q<b and q-p>=7]; an=[]; lo=0
        for c,tk in enumerate(toks[:-1]):
            if tk[-1] in ',:;?':
                ev=cum[c+1]/tot*vs; bestk=None
                for k in range(lo,len(inner)):
                    d=abs((voiced[inner[k][0]]-voiced[a])-ev)
                    if d<=45 and (bestk is None or d<bestk[1]): bestk=(k,d)
                if bestk: an.append((c+1,inner[bestk[0]][1])); lo=bestk[0]+1
        ancs.append(an)
    # scene minimum lengths decide the pause after each sentence
    dur=[(b-a)*0.01 for a,b in seg]; pz=[pause]*N; pz[-1]=0.0
    for sc,mn in zip(scenes,mins):
        tot=sum(dur[i]+pz[i] for i in sc)
        if mn and tot<mn: pz[sc[-1]]+=mn-tot
    out=[np.zeros(int(lead*sr))]; segs=[]; cur=lead; fd=int(sr*0.006)
    for i,(a,b) in enumerate(seg):
        s0=max(0,a*w-int(0.02*sr)); s1=min(len(x),b*w+int(0.04*sr)); piece=x[s0:s1].copy(); piece[:fd]*=np.linspace(0,1,fd); piece[-fd:]*=np.linspace(1,0,fd)
        off=cur-s0/sr; t0=cur+0.02; t1=cur+len(piece)/sr-0.04
        segs.append(dict(t0=round(t0,3),t1=round(t1,3),text=sents[i],anc=[[int(c),round(q*0.01+off,3)] for c,q in ancs[i]])); out.append(piece); cur+=len(piece)/sr
        g=max(0.0,pz[i]-0.06); out.append(np.zeros(int(g*sr))); cur+=int(g*sr)/sr
    y=np.concatenate(out+[np.zeros(int(0.3*sr))]); sf.write(out_wav,y,sr); json.dump(segs,open(out_json,'w'),indent=1)
    for i,g in enumerate(segs): print(i,round((seg[i][0])*0.01,2),round(seg[i][1]*0.01,2),'gap',(gaps[i]*10 if i<len(gaps) else 0),'->',g['t0'],g['t1'],len(g['anc']),g['text'][:44])
    print('total',round(len(y)/sr,2)); return segs

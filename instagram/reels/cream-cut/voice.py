"""Tighten a Gemini voiceover for a reel: every pause over 0.18 s becomes 0.18 s, the last long pause (before the CTA) keeps 0.30 s,
then 1.06x speed. Writes the tightened WAV (48 kHz) and the speech segments JSON that align.py needs.
Usage: python voice.py r47_vo.wav r47_tight.wav r47_segs.json [--gap 0.18] [--tempo 1.06]"""
import sys, json, subprocess, numpy as np, scipy.io.wavfile as w
a=sys.argv[1:]; src,out,segf=a[0],a[1],a[2]
gap=float(a[a.index('--gap')+1]) if '--gap' in a else 0.18; tempo=float(a[a.index('--tempo')+1]) if '--tempo' in a else 1.06
sr,x=w.read(src); x=x.astype(np.float32)/32768
if x.ndim>1: x=x.mean(1)
hop=int(sr*0.01); n=len(x)//hop
db=20*np.log10(np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)+1e-12) for i in range(n)])); sil=db<-38
runs=[];i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
longs=[r for r in runs if r[1]-r[0]>=15 and r[0]>0 and r[1]<n]; last=longs[-1] if longs else None
o=[];segs=[];t=0.0;pos=0
for a_,b_ in runs:
    if a_>pos: s=x[pos*hop:a_*hop]; segs.append((t,t+len(s)/sr)); o.append(s); t+=len(s)/sr
    L=(b_-a_)*0.01; cap=0.0 if a_==0 else (0.15 if b_>=n else (0.30 if (a_,b_)==last else min(L,gap)))
    k=int(cap*sr); s=x[a_*hop:a_*hop+k]; o.append(s); t+=len(s)/sr; pos=b_
if pos<n: s=x[pos*hop:]; segs.append((t,t+len(s)/sr)); o.append(s)
w.write('/tmp/_vo_pre.wav',sr,(np.concatenate(o)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/_vo_pre.wav','-af',f'atempo={tempo}','-ar','48000',out],check=True)
segs=[(p/tempo,q/tempo) for p,q in segs if q-p>0.05]; m=[]
for p,q in segs:
    if m and p-m[-1][1]<0.12: m[-1]=(m[-1][0],q)
    else: m.append((p,q))
json.dump(m,open(segf,'w')); print('VOICE TIGHT',round(m[-1][1],2),'s,',len(m),'segments')
